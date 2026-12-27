// Trusted, resumable Daily VARC image import. It prefers real photographs from
// Wikimedia Commons under reusable licenses, then uses configured image models
// for words without a clear photo match, with a locally drawn card illustration as a final fallback.
// The publisher token is verified server-side; B2 and image-provider credentials
// never leave Supabase. Images are published only through the explicit catalog.
const LIMIT = 3 * 1024 * 1024;
const BATCH = 2;
const MAX_INPUT = 1024 * 1024;
const MANIFEST_URL = 'https://raw.githubusercontent.com/randomthingstodo009-netizen/IPMAT-orbit/0472302806f0541afe2c799786b0f08d29fe318f/assets/daily/daily-varc-image-manifest.json.gz';
const imageTypes: Record<string, string> = { 'image/jpeg': 'jpg', 'image/png': 'png' };
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'content-type, x-orbit-site-publisher-token, x-orbit-worker-key',
  'X-Content-Type-Options': 'nosniff' };
const reply = (body: unknown, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { ...cors, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }
});
const clean = (value: unknown, max: number, required = false): value is string =>
  typeof value === 'string' && value.trim().length > (required ? 0 : -1) && value.length <= max &&
  !/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(value);
const keyFor = (term: string) => term.normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
  .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 120);
const stop = new Set(('a an the to of in on at by for from with as or and is are be being it this that something someone ' +
  'which who whose their its one typically usually often may might can could would should will when where how what').split(/\s+/));
const tokens = (s: string) => (s.toLowerCase().match(/[a-z0-9]{3,}/g) || []).filter(x => !stop.has(x));
const htmlText = (s: unknown) => typeof s === 'string' ? s.replace(/<[^>]*>/g, ' ').replace(/&nbsp;/gi, ' ')
  .replace(/&amp;/gi, '&').replace(/&quot;/gi, '"').replace(/&#39;|&apos;/gi, "'").replace(/\s+/g, ' ').trim() : '';
const hex = (a: Uint8Array) => Array.from(a, x => x.toString(16).padStart(2, '0')).join('');

interface Word { term: string; meaning: string; usage?: string; synonyms?: string[]; pos?: string; }
interface Candidate { bytes: Uint8Array; mime: string; sourcePage: string; sourceId: string; creator: string; license: string; licenseUrl: string; description: string; }
interface JobItem extends Word { term_key: string; }

// This confirmed Pexels photo is a high-quality, relevant onus illustration.
// Pexels' page records the creator and Free license; it is rehosted unchanged.
const curated: Record<string, Candidate & { url: string }> = {
  relevance: {
    url: 'https://images.pexels.com/photos/32662455/pexels-photo-32662455.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/male-student-searching-books-in-university-library-32662455/',
    sourceId: 'pexels:32662455', creator: 'Jatin Chaudhary', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'A student searches library shelves for books and research resources relevant to his work.'
  },
  hoax: {
    url: 'https://images.pexels.com/photos/20457109/pexels-photo-20457109.jpeg?cs=srgb&dl=pexels-insaanustudio-20457109.jpg&fm=jpg',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/hoax-robot-3d-render-20457109/',
    sourceId: 'pexels:20457109', creator: 'Insaanu Studio', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'A 3D-rendered concept image labeled HOAX, illustrating deliberate false information.'
  },
  undulate: {
    url: 'https://images.pexels.com/photos/26728043/pexels-photo-26728043.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/rippling-ocean-surface-26728043/',
    sourceId: 'pexels:26728043', creator: 'Junpire Nguyen', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'A close-up of ocean water rippling in smooth, wave-like motion.'
  },
  cooper: {
    url: 'https://upload.wikimedia.org/wikipedia/commons/4/4d/Cooper1.jpg',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://commons.wikimedia.org/wiki/File:Cooper1.jpg',
    sourceId: 'commons:File:Cooper1.jpg', creator: 'Dewet (photographer); brightness and crop by Soerfm',
    license: 'CC BY-SA 2.0', licenseUrl: 'https://creativecommons.org/licenses/by-sa/2.0/',
    description: 'A cooper uses a hand adze to round the end of a wooden barrel at a South African brandy cellar.'
  },
  onus: {
    url: 'https://images.pexels.com/photos/6646869/pexels-photo-6646869.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/men-volunteers-carrying-boxes-with-relief-goods-6646869/',
    sourceId: 'pexels:6646869', creator: 'RDNE Stock project', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'Two volunteers distributing food aid boxes for community relief outdoors.'
  }
};

function validItem(x: unknown): x is Word {
  if (!x || typeof x !== 'object' || Array.isArray(x)) return false;
  const v = x as Record<string, unknown>;
  return clean(v.term, 160, true) && clean(v.meaning, 1200, true) &&
    (v.usage === undefined || clean(v.usage, 1200)) &&
    (v.pos === undefined || clean(v.pos, 80)) &&
    (v.synonyms === undefined || (Array.isArray(v.synonyms) && v.synonyms.length <= 12 && v.synonyms.every(s => clean(s, 100, true))));
}
async function decodeInput(req: Request): Promise<unknown> {
  const len = Number(req.headers.get('content-length') || 0);
  if (len > MAX_INPUT || !req.body) throw Error('input');
  const reader = req.body.getReader(), chunks: Uint8Array[] = []; let size = 0;
  while (true) {
    const part = await reader.read(); if (part.done) break;
    size += part.value.length; if (size > MAX_INPUT) { await reader.cancel(); throw Error('input'); }
    chunks.push(part.value);
  }
  const bytes = new Uint8Array(size); let at = 0;
  for (const chunk of chunks) { bytes.set(chunk, at); at += chunk.length; }
  const parsed = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes));
  if (parsed && typeof parsed === 'object' && typeof parsed.gzip === 'string') {
    if (parsed.gzip.length > 800_000 || !/^[A-Za-z0-9+/]+=*$/.test(parsed.gzip)) throw Error('input');
    const raw = atob(parsed.gzip); const compressed = Uint8Array.from(raw, c => c.charCodeAt(0));
    const stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream('gzip'));
    const out = new Uint8Array(await new Response(stream).arrayBuffer());
    if (out.byteLength > 2_000_000) throw Error('input');
    return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(out));
  }
  return parsed;
}

async function loadPinnedManifest(): Promise<unknown> {
  const res = await fetch(MANIFEST_URL, { signal: AbortSignal.timeout(20_000) });
  const declared = Number(res.headers.get('content-length') || 0);
  if (!res.ok || declared > 800_000 || !res.body) throw Error('manifest');
  const reader = res.body.getReader(), chunks: Uint8Array[] = []; let size = 0;
  while (true) {
    const part = await reader.read(); if (part.done) break;
    size += part.value.length;
    if (size > 800_000) { await reader.cancel(); throw Error('manifest'); }
    chunks.push(part.value);
  }
  const compressed = new Uint8Array(size); let offset = 0;
  for (const chunk of chunks) { compressed.set(chunk, offset); offset += chunk.length; }
  const stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream('gzip'));
  const out = new Uint8Array(await new Response(stream).arrayBuffer());
  if (out.byteLength > 2_000_000) throw Error('manifest');
  return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(out));
}

async function fetchJson(url: string, init?: RequestInit, timeout = 25_000) {
  const res = await fetch(url, { ...init, signal: AbortSignal.timeout(timeout) });
  if (!res.ok) throw Error('provider:' + res.status);
  return await res.json();
}
async function verifyPublisher(base: string, service: string, token: string) {
  const res = await fetch(base + '/rest/v1/rpc/orbit_verify_site_publisher', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json' },
    body: JSON.stringify({ p_token: token }), signal: AbortSignal.timeout(10_000)
  });
  return res.ok && await res.json() === true;
}

function allowedLicense(name: string) {
  const n = name.trim().toLowerCase();
  return n === 'cc0' || n === 'public domain' || n === 'public domain mark' ||
    /^cc by(?:-sa)?(?:\s|$)/.test(n);
}
function scoreCandidate(word: JobItem, title: string, description: string) {
  const query = new Set([...tokens(word.term), ...tokens(word.meaning), ...(word.synonyms || []).flatMap(tokens)]);
  const text = new Set(tokens(title + ' ' + description));
  if (!query.size || !text.size) return 0;
  let overlap = 0; for (const term of query) if (text.has(term)) overlap++;
  const titleTokens = new Set(tokens(title));
  let titleHits = 0; for (const term of query) if (titleTokens.has(term)) titleHits++;
  const termTokens = tokens(word.term);
  const exactWord = termTokens.length && termTokens.every(t => text.has(t));
  return Math.min(1, overlap / Math.max(2, Math.min(6, query.size)) * 0.75 + (titleHits ? 0.12 : 0) + (exactWord ? 0.13 : 0));
}

async function commonsPhoto(word: JobItem): Promise<Candidate | null> {
  const all = [...new Set([word.term, [...tokens(word.meaning), ...(word.synonyms || []).flatMap(tokens)].slice(0, 5).join(' ')])].filter(Boolean);
  let best: (Candidate & { score: number }) | null = null;
  for (const query of all) {
    const url = new URL('https://commons.wikimedia.org/w/api.php');
    url.search = new URLSearchParams({ action: 'query', generator: 'search', gsrnamespace: '6', gsrsearch: query,
      gsrlimit: '12', prop: 'imageinfo', iiprop: 'url|extmetadata|size|mime', iiurlwidth: '1200', format: 'json' }).toString();
    const data = await fetchJson(url.toString(), { headers: { 'User-Agent': 'OrbitDailyVARC/1.0 (educational vocabulary cards)' } });
    const pages = Object.values(data?.query?.pages || {}) as any[];
    for (const page of pages) {
      const info = page?.imageinfo?.[0], meta = info?.extmetadata || {};
      if (!info || !allowedLicense(htmlText(meta.LicenseShortName?.value)) ||
          !Number.isFinite(info.width) || !Number.isFinite(info.height) || info.width < 600 || info.height < 400 ||
          !['image/jpeg', 'image/png'].includes(info.mime)) continue;
      const title = htmlText(page.title).replace(/^File:/, '');
      const desc = htmlText(meta.ImageDescription?.value || meta.ObjectName?.value || '');
      if (/(diagram|illustration|drawing|map|logo|icon|chart|screenshot|poster|painting|sculpture|coat of arms)/i.test(title + ' ' + desc)) continue;
      const score = scoreCandidate(word, title, desc);
      // Keep the semantic bar strict: never put an unrelated photo on a card.
      if (score < 0.20 || !info.thumburl || !/^https:\/\/upload\.wikimedia\.org\//.test(info.thumburl)) continue;
      const candidate = { score, mime: info.thumbmime || info.mime, url: info.thumburl,
        sourcePage: info.descriptionurl, sourceId: info.descriptionurl, creator: htmlText(meta.Artist?.value || meta.Credit?.value || 'Wikimedia Commons contributor'),
        license: htmlText(meta.LicenseShortName?.value), licenseUrl: meta.LicenseUrl?.value || 'https://commons.wikimedia.org/wiki/Commons:Licensing',
        description: desc || title };
      if (!['image/jpeg','image/png'].includes(candidate.mime) || !/^https:\/\/commons\.wikimedia\.org\//.test(candidate.sourcePage) ||
          !/^https:\/\//.test(candidate.licenseUrl)) continue;
      if (!best || candidate.score > best.score) best = candidate as Candidate & { score: number };
    }
    if (best && best.score >= 0.42) break;
  }
  if (!best) return null;
  const response = await fetch(best.url, { signal: AbortSignal.timeout(30_000), headers: { 'User-Agent': 'OrbitDailyVARC/1.0' } });
  if (!response.ok) throw Error('image-download');
  const mime = (response.headers.get('content-type') || '').split(';')[0].toLowerCase();
  if (!['image/jpeg','image/png'].includes(mime)) throw Error('image-type');
  const bytes = new Uint8Array(await response.arrayBuffer());
  if (!bytes.length || bytes.length > LIMIT || (mime === 'image/jpeg' && !(bytes[0]===255&&bytes[1]===216&&bytes[2]===255)) ||
      (mime === 'image/png' && ![137,80,78,71,13,10,26,10].every((x,i)=>bytes[i]===x))) throw Error('image-size');
  return { ...best, bytes, mime };
}

const CARD_W = 800, CARD_H = 600;
const FONT: Record<string, string[]> = {
  A:['01110','10001','10001','11111','10001','10001','10001'], B:['11110','10001','10001','11110','10001','10001','11110'],
  C:['01111','10000','10000','10000','10000','10000','01111'], D:['11110','10001','10001','10001','10001','10001','11110'],
  E:['11111','10000','10000','11110','10000','10000','11111'], F:['11111','10000','10000','11110','10000','10000','10000'],
  G:['01111','10000','10000','10111','10001','10001','01111'], H:['10001','10001','10001','11111','10001','10001','10001'],
  I:['11111','00100','00100','00100','00100','00100','11111'], J:['00111','00010','00010','00010','10010','10010','01100'],
  K:['10001','10010','10100','11000','10100','10010','10001'], L:['10000','10000','10000','10000','10000','10000','11111'],
  M:['10001','11011','10101','10101','10001','10001','10001'], N:['10001','11001','10101','10011','10001','10001','10001'],
  O:['01110','10001','10001','10001','10001','10001','01110'], P:['11110','10001','10001','11110','10000','10000','10000'],
  Q:['01110','10001','10001','10001','10101','10010','01101'], R:['11110','10001','10001','11110','10100','10010','10001'],
  S:['01111','10000','10000','01110','00001','00001','11110'], T:['11111','00100','00100','00100','00100','00100','00100'],
  U:['10001','10001','10001','10001','10001','10001','01110'], V:['10001','10001','10001','10001','10001','01010','00100'],
  W:['10001','10001','10001','10101','10101','10101','01010'], X:['10001','10001','01010','00100','01010','10001','10001'],
  Y:['10001','10001','01010','00100','00100','00100','00100'], Z:['11111','00001','00010','00100','01000','10000','11111'],
  ' ':['00000','00000','00000','00000','00000','00000','00000'], '-':['00000','00000','00000','11111','00000','00000','00000'],
  '.':['00000','00000','00000','00000','00000','00110','00110'], ',':['00000','00000','00000','00000','00110','00110','00100'],
  ':':['00000','00110','00110','00000','00110','00110','00000'], '/':['00001','00010','00010','00100','01000','01000','10000'],
  "'":['00100','00100','00010','00000','00000','00000','00000'], '?':['01110','10001','00001','00010','00100','00000','00100']
};
const pngCrcTable = (() => { const table = new Uint32Array(256); for (let n=0;n<256;n++) { let c=n; for (let k=0;k<8;k++) c=c&1?0xedb88320^(c>>>1):c>>>1; table[n]=c>>>0; } return table; })();
function crc32(bytes: Uint8Array) { let c=0xffffffff; for (const byte of bytes) c=pngCrcTable[(c^byte)&255]^(c>>>8); return (c^0xffffffff)>>>0; }
function pngChunk(type: string, data: Uint8Array) {
  const name = new TextEncoder().encode(type), body = new Uint8Array(name.length + data.length); body.set(name); body.set(data,name.length);
  const out = new Uint8Array(12+data.length), view=new DataView(out.buffer); view.setUint32(0,data.length); out.set(body,4); view.setUint32(8+data.length,crc32(body)); return out;
}
async function drawCardPng(word: JobItem): Promise<Uint8Array> {
  const pixels = new Uint8Array(CARD_W*CARD_H*4);
  const hashText = word.term + ' ' + word.meaning;
  let hash=2166136261; for (const ch of hashText) hash=Math.imul(hash^ch.charCodeAt(0),16777619)>>>0;
  const hues = [[43,108,176],[109,73,185],[14,125,130],[196,92,55],[68,133,83],[167,89,125]];
  const color = hues[hash%hues.length], pale=[246,248,252], accent=color;
  for (let y=0;y<CARD_H;y++) for (let x=0;x<CARD_W;x++) {
    const t=(x/CARD_W*.35+y/CARD_H*.65), i=(y*CARD_W+x)*4;
    pixels[i]=Math.round(pale[0]*(1-t)+accent[0]*t*.11); pixels[i+1]=Math.round(pale[1]*(1-t)+accent[1]*t*.11);
    pixels[i+2]=Math.round(pale[2]*(1-t)+accent[2]*t*.11); pixels[i+3]=255;
  }
  const put=(x:number,y:number,r:number,g:number,b:number)=>{if(x<0||x>=CARD_W||y<0||y>=CARD_H)return;const i=(y*CARD_W+x)*4;pixels[i]=r;pixels[i+1]=g;pixels[i+2]=b;pixels[i+3]=255;};
  const rect=(x:number,y:number,w:number,h:number,c:number[])=>{for(let yy=Math.max(0,y);yy<Math.min(CARD_H,y+h);yy++)for(let xx=Math.max(0,x);xx<Math.min(CARD_W,x+w);xx++)put(xx,yy,c[0],c[1],c[2]);};
  const circle=(cx:number,cy:number,r:number,c:number[])=>{for(let y=-r;y<=r;y++)for(let x=-r;x<=r;x++)if(x*x+y*y<=r*r)put(cx+x,cy+y,c[0],c[1],c[2]);};
  const line=(x1:number,y1:number,x2:number,y2:number,thick:number,c:number[])=>{const steps=Math.max(Math.abs(x2-x1),Math.abs(y2-y1));for(let i=0;i<=steps;i++){const x=Math.round(x1+(x2-x1)*i/steps),y=Math.round(y1+(y2-y1)*i/steps);circle(x,y,thick,c);}};
  const text=(s:string,x:number,y:number,scale:number,c:number[],maxChars=32)=>{let cursor=x;for(const ch of s.toUpperCase().slice(0,maxChars)){const glyph=FONT[ch]||FONT['?'];for(let gy=0;gy<7;gy++)for(let gx=0;gx<5;gx++)if(glyph[gy][gx]==='1')rect(cursor+gx*scale,y+gy*scale,scale,scale,c);cursor+=6*scale;}};
  // Shared quiet geometry gives each card a crisp editorial frame.
  rect(32,30,736,8,accent); circle(720,110,38,[accent[0],accent[1],accent[2]]); circle(720,110,18,[255,255,255]);
  const meaning=(word.meaning+' '+(word.synonyms||[]).join(' ')).toLowerCase();
  const iconColor=[accent[0],accent[1],accent[2]], dark=[34,44,61], white=[255,255,255];
  const centerX=400, centerY=278;
  if (/(water|wave|sea|ocean|river|rain|flow|undulat|ripple)/.test(meaning)) {
    for(let row=0;row<4;row++)for(let x=185;x<615;x+=28){const yy=centerY+row*28+Math.sin((x+row*24)/34)*11;circle(x,Math.round(yy),8,iconColor);}
    circle(400,170,35,[255,255,255]); circle(400,170,20,iconColor);
  } else if (/(fire|flame|burn|heat|ardent|fervor)/.test(meaning)) {
    circle(centerX,centerY+8,112,[255,211,142]); circle(centerX,centerY+25,72,[235,105,55]); circle(centerX,centerY+42,39,[255,203,75]);
    line(400,130,400,205,18,iconColor); line(400,352,400,430,18,iconColor);
  } else if (/(plant|tree|leaf|flower|grow|forest|root|herb)/.test(meaning)) {
    rect(382,260,36,155,[112,76,53]); circle(400,214,80,[96,153,101]); circle(342,245,53,[115,173,111]); circle(458,245,53,[75,143,94]);
    line(400,400,340,455,10,iconColor); line(400,400,460,455,10,iconColor);
  } else if (/(law|legal|justice|judge|court|rule|right|claim|verdict)/.test(meaning)) {
    line(400,155,400,390,12,dark); line(300,205,500,205,12,dark); line(320,205,280,300,7,iconColor); line(320,205,360,300,7,iconColor);
    line(480,205,440,300,7,iconColor); line(480,205,520,300,7,iconColor); line(335,390,465,390,14,dark);
    rect(255,300,130,15,iconColor); rect(415,300,130,15,iconColor); circle(400,160,18,iconColor);
  } else if (/(deceiv|false|fraud|hoax|lie|trick|mislead|rumor|fiction)/.test(meaning)) {
    circle(400,270,112,white); circle(400,270,72,[232,238,246]); circle(400,270,38,iconColor); circle(414,258,14,white);
    line(310,350,490,190,12,dark); line(322,190,478,350,12,dark); circle(400,270,125,iconColor);
  } else if (/(book|read|learn|knowledge|study|teach|wisdom|scholar|text)/.test(meaning)) {
    rect(245,180,145,215,white); rect(410,180,145,215,white); rect(390,180,20,230,iconColor);
    for(let y=220;y<360;y+=34){rect(270,y,95,7,[171,184,202]);rect(435,y,90,7,[171,184,202]);}
    circle(400,150,22,iconColor);
  } else if (/(money|wealth|rich|poor|cost|price|trade|commerce|pay|profit|debt)/.test(meaning)) {
    circle(400,270,128,[242,190,75]); circle(400,270,100,[255,229,160]); circle(400,270,72,iconColor);
    text('$',370,238,8,white,1); circle(292,370,26,[242,190,75]); circle(508,370,26,[242,190,75]);
  } else if (/(burden|onus|duty|obligation|responsib|support|aid|help|carry|weight)/.test(meaning)) {
    circle(400,195,38,[230,174,132]); line(400,235,400,360,25,iconColor); line(400,270,320,315,17,dark); line(400,270,480,315,17,dark);
    line(400,350,345,430,18,dark); line(400,350,455,430,18,dark); rect(300,292,70,65,[210,145,78]); rect(430,292,70,65,[210,145,78]);
  } else if (/(king|queen|royal|monarch|rule|power|authority|prince|throne)/.test(meaning)) {
    rect(270,285,260,115,[245,194,74]); line(270,285,300,180,34,iconColor); line(300,180,355,250,34,iconColor); line(355,250,400,160,34,iconColor);
    line(400,160,445,250,34,iconColor); line(445,250,500,180,34,iconColor); line(500,180,530,285,34,iconColor); rect(285,320,230,25,[255,255,255]);
  } else if (/(journey|travel|move|go|leave|arriv|depart|path|way|route|advance)/.test(meaning)) {
    line(245,365,315,315,13,iconColor); line(315,315,385,335,13,iconColor); line(385,335,455,255,13,iconColor); line(455,255,535,220,13,iconColor);
    line(500,220,540,215,12,dark); line(535,220,530,260,12,dark); circle(245,365,22,iconColor); circle(535,220,24,iconColor);
  } else if (/(sound|voice|speak|talk|shout|sing|noise|audible|hear)/.test(meaning)) {
    circle(330,278,46,iconColor); for(const r of [82,118,154]){for(let a=-1.1;a<=1.1;a+=.08){const x=330+Math.cos(a)*r,y=centerY+Math.sin(a)*r;circle(Math.round(x),Math.round(y),5,dark);}}
  } else if (/(heart|love|kind|compassion|emotion|feeling|affection|grief|joy|anger)/.test(meaning)) {
    circle(350,250,63,[220,88,106]); circle(450,250,63,[220,88,106]); line(300,270,400,385,18,[220,88,106]); line(500,270,400,385,18,[220,88,106]);
    circle(400,280,72,[220,88,106]);
  } else if (/(person|people|human|friend|enemy|crowd|society|community|someone|someone)/.test(meaning)) {
    for(const [x,y,c] of [[320,220,[226,163,124]],[400,190,[194,132,103]],[480,220,[240,193,149]]]){circle(x,y,36,c);circle(x,y+105,58,iconColor);rect(x-42,y+105,84,95,iconColor);}
  } else if (/(light|bright|clear|shine|glow|vision|see|reveal|expose)/.test(meaning)) {
    circle(400,278,80,[255,214,108]); circle(400,278,45,[255,247,205]);
    for(let a=0;a<16;a++){const angle=a*Math.PI/8,x1=400+Math.cos(angle)*110,y1=278+Math.sin(angle)*110,x2=400+Math.cos(angle)*160,y2=278+Math.sin(angle)*160;line(x1,y1,x2,y2,6,iconColor);}
  } else {
    circle(400,278,126,iconColor); circle(400,278,82,white); circle(400,278,44,[accent[0],accent[1],accent[2]]);
    line(300,360,500,196,12,dark); circle(320,220,18,[255,211,142]); circle(480,335,16,[255,211,142]);
  }
  const term=word.term.toUpperCase().replace(/[^A-Z0-9 ?.,:'/-]/g,' '), scale=term.length>14?5:term.length>10?6:7;
  const titleWidth=Math.min(term.length,25)*6*scale, titleX=Math.max(48,Math.floor((CARD_W-titleWidth)/2));
  text(term,titleX,468,scale,[26,36,53],25);
  const shortMeaning=word.meaning.replace(/\([^)]*\)/g,'').replace(/[;,.].*$/,'').trim();
  const lineOne=shortMeaning.toUpperCase().slice(0,38);
  text(lineOne,72,536,3,[74,85,104],38);
  const raw=new Uint8Array((CARD_W*4+1)*CARD_H);
  for(let y=0;y<CARD_H;y++)raw.set(pixels.subarray(y*CARD_W*4,(y+1)*CARD_W*4),y*(CARD_W*4+1)+1);
  const compressed = new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new CompressionStream('deflate'))).arrayBuffer());
  const ihdr=new Uint8Array(13),view=new DataView(ihdr.buffer);view.setUint32(0,CARD_W);view.setUint32(4,CARD_H);ihdr.set([8,6,0,0,0],8);
  const sig=new Uint8Array([137,80,78,71,13,10,26,10]),parts=[sig,pngChunk('IHDR',ihdr),pngChunk('IDAT',compressed),pngChunk('IEND',new Uint8Array())];
  const length=parts.reduce((sum,p)=>sum+p.length,0),png=new Uint8Array(length);let offset=0;for(const part of parts){png.set(part,offset);offset+=part.length;}return png;
}

async function generatedPhoto(word: JobItem, openRouterKey: string, geminiKey: string): Promise<Candidate> {
  const prompt = `Create a realistic editorial photograph for an English vocabulary learning card. The headword is “${word.term}”. Its meaning is: “${word.meaning}”. ` +
    `Show one clear, everyday scene that makes this exact meaning understandable at a glance. Be literal and topic-specific; use a plausible real-world situation rather than a generic symbolic icon. ` +
    `Natural documentary photography, realistic people and objects, uncluttered composition, centered subject, soft natural light, landscape 4:3 crop. ` +
    `No text, lettering, labels, logos, diagrams, collage, illustration, or watermark.`;
  if (openRouterKey) {
    try {
      const result = await fetchJson('https://openrouter.ai/api/v1/images', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + openRouterKey },
        body: JSON.stringify({ model: 'google/gemini-2.5-flash-image', prompt, aspect_ratio: '4:3', response_format: 'b64_json' })
      }, 120_000);
      const image = result?.data?.[0];
      if (!image?.b64_json) throw Error('image-model');
      const binary = atob(image.b64_json), bytes = Uint8Array.from(binary, c => c.charCodeAt(0));
      const signatureMime = bytes[0] === 255 && bytes[1] === 216 && bytes[2] === 255 ? 'image/jpeg' :
        [137,80,78,71,13,10,26,10].every((x,i) => bytes[i] === x) ? 'image/png' : '';
      const mime = image.media_type === 'image/png' ? 'image/png' : image.media_type === 'image/jpeg' ? 'image/jpeg' : signatureMime;
      if (!mime || mime !== signatureMime || bytes.length > LIMIT) throw Error('image-model');
      return { bytes, mime, sourcePage: 'https://openrouter.ai/docs/guides/overview/multimodal/image-generation',
        sourceId: 'ai-generated:' + word.term_key, creator: 'AI-generated with Google Gemini via OpenRouter',
        license: 'AI-generated; provider terms apply', licenseUrl: 'https://openrouter.ai/terms',
        description: `AI-generated photo illustrating ${word.term}: ${word.meaning}` };
    } catch { /* Use the next configured provider, then the original vector fallback. */ }
  }
  if (geminiKey) {
    try {
      const result = await fetchJson('https://generativelanguage.googleapis.com/v1beta/interactions', {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'x-goog-api-key': geminiKey },
        body: JSON.stringify({ model: 'gemini-3.1-flash-lite-image', input: prompt, store: false,
          response_format: [{ type: 'image', mime_type: 'image/jpeg', aspect_ratio: '4:3', image_size: '1K' }] })
      }, 120_000);
      let image = result?.output_image;
      if (!image?.data && Array.isArray(result?.output)) image = result.output.find((x: any) => x?.type === 'image' && x?.data);
      if (!image?.data || image.mime_type && image.mime_type !== 'image/jpeg') throw Error('image-model');
      const binary = atob(image.data), bytes = Uint8Array.from(binary, c => c.charCodeAt(0));
      if (!bytes.length || bytes.length > LIMIT || !(bytes[0]===255&&bytes[1]===216&&bytes[2]===255)) throw Error('image-model');
      return { bytes, mime: 'image/jpeg', sourcePage: 'https://ai.google.dev/gemini-api/docs/image-generation',
        sourceId: 'ai-generated:' + word.term_key, creator: 'AI-generated with Google Gemini',
        license: 'AI-generated; see Gemini API terms', licenseUrl: 'https://ai.google.dev/gemini-api/terms',
        description: `AI-generated photo illustrating ${word.term}: ${word.meaning}` };
    } catch { /* Fall through to an original, provider-independent illustration. */ }
  }
  const bytes = await drawCardPng(word);
  if (!bytes.length || bytes.length > LIMIT || ![137,80,78,71,13,10,26,10].every((x,i) => bytes[i] === x)) throw Error('illustration-generation');
  return { bytes, mime: 'image/png', sourcePage: 'https://github.com/randomthingstodo009-netizen/IPMAT-orbit',
    sourceId: 'orbit-illustration:' + word.term_key, creator: 'Original Orbit vocabulary illustration',
    license: 'Original generated artwork', licenseUrl: 'https://github.com/randomthingstodo009-netizen/IPMAT-orbit',
    description: `Original illustrated vocabulary card for ${word.term}: ${word.meaning}` };
}

async function b2Credentials(base: string, service: string) {
  const res = await fetch(base + '/rest/v1/rpc/orbit_site_content_credentials', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json' },
    body: '{}', signal: AbortSignal.timeout(10_000)
  });
  if (!res.ok) throw Error('storage-credentials');
  return await res.json();
}
async function uploadB2(candidate: Candidate, creds: any, studentBucket: string) {
  const mime = candidate.mime, ext = imageTypes[mime];
  if (!ext || !creds?.orbit_site_b2_bucket_id || creds.orbit_site_b2_bucket_id === studentBucket ||
      !creds?.orbit_site_b2_key_id || !creds?.orbit_site_b2_application_key) throw Error('storage-config');
  const auth = await fetchJson('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', {
    headers: { Authorization: 'Basic ' + btoa(creds.orbit_site_b2_key_id + ':' + creds.orbit_site_b2_application_key) }
  });
  const storage = auth?.apiInfo?.storageApi;
  if (!storage?.apiUrl || storage.bucketId !== creds.orbit_site_b2_bucket_id) throw Error('storage-scope');
  const api = storage.apiUrl + '/b2api/v3/';
  const headers = { Authorization: auth.authorizationToken, 'Content-Type': 'application/json' };
  async function apiJson(op: string, body: unknown) {
    return await fetchJson(api + op, { method: 'POST', headers, body: JSON.stringify(body) });
  }
  const buckets = await apiJson('b2_list_buckets', { accountId: auth.accountId, bucketId: creds.orbit_site_b2_bucket_id });
  if (!(buckets.buckets || []).some((b: any) => b.bucketId === creds.orbit_site_b2_bucket_id && b.bucketType === 'allPrivate')) throw Error('storage-bucket');
  const digest = hex(new Uint8Array(await crypto.subtle.digest('SHA-256', candidate.bytes)));
  const name = `site-assets/sha256-${digest}.${ext}`;
  const upload = await apiJson('b2_get_upload_url', { bucketId: creds.orbit_site_b2_bucket_id });
  const sha1 = hex(new Uint8Array(await crypto.subtle.digest('SHA-1', candidate.bytes)));
  const res = await fetch(upload.uploadUrl, { method: 'POST', signal: AbortSignal.timeout(45_000), body: candidate.bytes,
    headers: { Authorization: upload.authorizationToken, 'X-Bz-File-Name': encodeURIComponent(name), 'Content-Type': mime,
      'X-Bz-Content-Sha1': sha1 } });
  if (!res.ok) throw Error('storage-upload');
  const saved = await res.json();
  if (saved.fileName !== name || saved.bucketId !== creds.orbit_site_b2_bucket_id) throw Error('storage-response');
  return { name, digest };
}

async function register(base: string, service: string, word: JobItem, photo: Candidate, stored: {name:string}) {
  const metadata = { term_key: word.term_key, term: word.term, meaning: word.meaning,
    alt: photo.description.slice(0, 480), source_page: photo.sourcePage, source_id: photo.sourceId,
    creator: photo.creator.slice(0, 280),
    license: photo.license.slice(0, 90), license_url: photo.licenseUrl };
  const res = await fetch(base + '/rest/v1/orbit_site_catalog', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify({ asset: stored.name, title: `Daily VARC photo: ${word.term}`.slice(0, 120),
      description: `Daily VARC learning image for ${word.term}; source and attribution are in catalog metadata.`, kind: 'daily-image', metadata }),
    signal: AbortSignal.timeout(15_000)
  });
  if (res.status === 409) throw Error('catalog-conflict');
  if (!res.ok) throw Error('catalog');
}

async function catalogKeys(base: string, service: string) {
  const res = await fetch(base + '/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=metadata&limit=1000', {
    headers: { Authorization: 'Bearer ' + service, apikey: service }, signal: AbortSignal.timeout(15_000) });
  if (!res.ok) throw Error('catalog');
  const rows = await res.json();
  const terms = new Set<string>(), sources = new Set<string>();
  for (const row of Array.isArray(rows) ? rows : []) {
    if (typeof row?.metadata?.term_key === 'string') terms.add(row.metadata.term_key);
    if (typeof row?.metadata?.source_id === 'string') sources.add(row.metadata.source_id);
  }
  return { terms, sources };
}
async function patchJob(base: string, service: string, id: string, data: Record<string, unknown>) {
  const res = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id), {
    method: 'PATCH', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify(data), signal: AbortSignal.timeout(10_000) });
  if (!res.ok) throw Error('job');
}

async function runBatch(base: string, service: string, studentBucket: string, openRouterKey: string, geminiKey: string, jobId: string,
  items: JobItem[], remaining: JobItem[]) {
  await patchJob(base, service, jobId, { status: 'running' });
  const existing = await catalogKeys(base, service);
  const creds = await b2Credentials(base, service);
  async function importOne(word: JobItem) {
    if (existing.terms.has(word.term_key)) return { ok: true };
    try {
      let photo: Candidate | null = null;
      const seed = curated[word.term_key];
      if (seed) {
        const r = await fetch(seed.url, { signal: AbortSignal.timeout(30_000) });
        if (!r.ok) throw Error('source');
        const bytes = new Uint8Array(await r.arrayBuffer());
        if (!bytes.length || bytes.length > LIMIT || !(bytes[0]===255&&bytes[1]===216&&bytes[2]===255) || !/^image\//.test(r.headers.get('content-type') || '')) throw Error('source');
        photo = { ...seed, bytes, mime: 'image/jpeg' };
      } else {
        try { photo = await commonsPhoto(word); } catch { photo = null; }
        if (photo && existing.sources.has(photo.sourceId)) photo = null;
      }
      if (!photo) photo = await generatedPhoto(word, openRouterKey, geminiKey);
      try {
        const stored = await uploadB2(photo, creds, studentBucket);
        await register(base, service, word, photo, stored);
      } catch (e) {
        // A concurrent task may select the same Commons file; never reuse it.
        if (!photo.sourceId.startsWith('http') || !(e instanceof Error) || e.message !== 'catalog-conflict') throw e;
        photo = await generatedPhoto(word, openRouterKey, geminiKey);
        const stored = await uploadB2(photo, creds, studentBucket);
        await register(base, service, word, photo, stored);
      }
      existing.terms.add(word.term_key); existing.sources.add(photo.sourceId);
      return { ok: true };
    } catch (e) { return { ok: false, error: e instanceof Error ? e.message : 'image-import' }; }
  }
  const outcomes = await Promise.all(items.map(importOne));
  const done = outcomes.filter(x => x.ok).length;
  const failed = outcomes.length - done;
  const lastError = outcomes.find(x => !x.ok)?.error || '';
  const counts = await jobCounts(base, service, jobId);
  await patchJob(base, service, jobId, { completed: counts.completed + done,
    failed: counts.failed + failed, last_error: lastError || null });
  if (remaining.length) {
    const next = await fetch(base + '/functions/v1/daily-varc-image-worker', {
      method: 'POST', signal: AbortSignal.timeout(20_000),
      headers: { 'Content-Type': 'application/json', 'x-orbit-worker-key': service },
      body: JSON.stringify({ job_id: jobId, items: remaining.slice(0, BATCH), remaining: remaining.slice(BATCH) })
    });
    if (!next.ok) await patchJob(base, service, jobId, { status: 'partial', last_error: 'Worker continuation could not be scheduled.' });
  } else {
    const counts = await jobCounts(base, service, jobId);
    await patchJob(base, service, jobId, { status: counts.failed ? 'partial' : 'complete' });
  }
}
async function jobCounts(base: string, service: string, id: string) {
  const res = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id) + '&select=completed,failed', {
    headers: { Authorization: 'Bearer ' + service, apikey: service }, signal: AbortSignal.timeout(10_000) });
  if (!res.ok) throw Error('job');
  const rows = await res.json(); return rows?.[0] || { completed: 0, failed: 0 };
}

Deno.serve(async req => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return reply({ error: 'Method not allowed' }, 405);
  const env = (k: string) => Deno.env.get(k) || '';
  const service = env('SUPABASE_SERVICE_ROLE_KEY'), base = env('SUPABASE_URL'), student = env('B2_BUCKET_ID');
  const openRouter = env('OPENROUTER_API_KEY'), gemini = env('GEMINI_API_KEY');
  if (!service || !base || !student) return reply({ error: 'Worker is not configured' }, 503);
  let body: any;
  try { body = await decodeInput(req); } catch { return reply({ error: 'Invalid request' }, 400); }
  const internal = req.headers.get('x-orbit-worker-key') === service;
  let jobId: string, items: JobItem[], remaining: JobItem[];
  if (internal) {
    if (!/^[0-9a-f-]{36}$/.test(body?.job_id || '') || !Array.isArray(body.items) || body.items.length > BATCH || !Array.isArray(body.remaining)) return reply({ error: 'Invalid continuation' }, 400);
    jobId = body.job_id; items = body.items; remaining = body.remaining;
  } else {
    const token = req.headers.get('x-orbit-site-publisher-token') || '';
    if (!await verifyPublisher(base, service, token)) return reply({ error: 'Unauthorized' }, 401);
    const validateOnly = body?.validate_only === true;
    if (body?.manifest_url === 'daily-varc-v1') {
      try { body = await loadPinnedManifest(); } catch { return reply({ error: 'Pinned manifest unavailable' }, 503); }
    }
    const rawItems = Array.isArray(body) ? body : body?.items;
    if (validateOnly) {
      const invalid = Array.isArray(rawItems) ? rawItems.map((item, index) => validItem(item) ? -1 : index).filter(index => index >= 0).slice(0, 20) : [];
      return reply({ ok: Array.isArray(rawItems) && rawItems.length > 0 && rawItems.length <= 1000 && invalid.length === 0,
        count: Array.isArray(rawItems) ? rawItems.length : 0, invalid_indices: invalid });
    }
    if (!Array.isArray(rawItems) || !rawItems.length || rawItems.length > 1000 || !rawItems.every(validItem)) return reply({ error: 'Invalid word manifest' }, 400);
    const unique = new Map<string, JobItem>();
    for (const raw of rawItems as Word[]) {
      const termKey = keyFor(raw.term);
      if (!termKey || !/^[a-z0-9]+(-[a-z0-9]+)*$/.test(termKey)) return reply({ error: 'Invalid word key' }, 400);
      if (!unique.has(termKey)) unique.set(termKey, { ...raw, term_key: termKey });
    }
    const input = [...unique.values()];
    if (input.length > 1000) return reply({ error: 'Too many words' }, 413);
    const created = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs', {
      method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json', Prefer: 'return=representation' },
      body: JSON.stringify({ total: input.length, status: 'queued' }), signal: AbortSignal.timeout(10_000)
    });
    if (!created.ok) return reply({ error: 'Could not create import job' }, 503);
    const rows = await created.json(); jobId = rows?.[0]?.id;
    if (!jobId) return reply({ error: 'Could not create import job' }, 503);
    items = input.slice(0, BATCH); remaining = input.slice(BATCH);
  }
  const task = runBatch(base, service, student, openRouter, gemini, jobId, items, remaining).catch(async () => {
    try { await patchJob(base, service, jobId, { status: 'partial', last_error: 'Batch stopped; safely retry the same manifest.' }); } catch {}
  });
  const runtime = (globalThis as any).EdgeRuntime;
  if (runtime?.waitUntil) { runtime.waitUntil(task); return reply({ ok: true, job_id: jobId, queued: !internal }, 202); }
  await task;
  return reply({ ok: true, job_id: jobId }, 202);
});
