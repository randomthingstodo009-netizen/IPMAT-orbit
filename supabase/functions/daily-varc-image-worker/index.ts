// Trusted, resumable Daily VARC image import. It prefers real photographs from
// Wikimedia Commons under reusable licenses, then uses configured image models
// for words without a clear photo match. Generated scenes are labeled in catalog metadata and on the lesson card.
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
interface Candidate { bytes: Uint8Array; mime: string; sourcePage: string; sourceId: string; creator: string; license: string; licenseUrl: string; description: string; imageType: 'licensed-photo' | 'ai-generated-scene'; }
interface JobItem extends Word { term_key: string; }

// This confirmed Pexels photo is a high-quality, relevant onus illustration.
// Pexels' page records the creator and Free license; it is rehosted unchanged.
const curated: Record<string, Candidate & { url: string }> = {
  relevance: {
    url: 'https://images.pexels.com/photos/32662455/pexels-photo-32662455.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/male-student-searching-books-in-university-library-32662455/',
    sourceId: 'pexels:32662455', creator: 'Jatin Chaudhary', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'A student searches library shelves for books and research resources relevant to his work.', imageType: 'licensed-photo'
  },
  undulate: {
    url: 'https://images.pexels.com/photos/26728043/pexels-photo-26728043.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/rippling-ocean-surface-26728043/',
    sourceId: 'pexels:26728043', creator: 'Junpire Nguyen', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'A close-up of ocean water rippling in smooth, wave-like motion.', imageType: 'licensed-photo'
  },
  cooper: {
    url: 'https://upload.wikimedia.org/wikipedia/commons/4/4d/Cooper1.jpg',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://commons.wikimedia.org/wiki/File:Cooper1.jpg',
    sourceId: 'commons:File:Cooper1.jpg', creator: 'Dewet (photographer); brightness and crop by Soerfm',
    license: 'CC BY-SA 2.0', licenseUrl: 'https://creativecommons.org/licenses/by-sa/2.0/',
    description: 'A cooper uses a hand adze to round the end of a wooden barrel at a South African brandy cellar.', imageType: 'licensed-photo'
  },
  onus: {
    url: 'https://images.pexels.com/photos/6646869/pexels-photo-6646869.jpeg?auto=compress&w=1280',
    bytes: new Uint8Array(), mime: 'image/jpeg',
    sourcePage: 'https://www.pexels.com/photo/men-volunteers-carrying-boxes-with-relief-goods-6646869/',
    sourceId: 'pexels:6646869', creator: 'RDNE Stock project', license: 'Pexels License (free use)', licenseUrl: 'https://www.pexels.com/license/',
    description: 'Two volunteers distributing food aid boxes for community relief outdoors.', imageType: 'licensed-photo'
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
  for (let attempt = 0; attempt < 3; attempt++) {
    const res = await fetch(url, { ...init, signal: AbortSignal.timeout(timeout) });
    if (res.status === 429 && attempt < 2) {
      const raw = res.headers.get('retry-after') || '';
      const parsed = /^\d+(?:\.\d+)?$/.test(raw) ? Number(raw) * 1000 : Date.parse(raw) - Date.now();
      const wait = Number.isFinite(parsed) && parsed > 0 ? parsed : 5000;
      await new Promise(resolve => setTimeout(resolve, Math.min(30_000, Math.max(1000, wait))));
      continue;
    }
    if (!res.ok) throw Error('provider:' + res.status);
    return await res.json();
  }
  throw Error('provider:429');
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
  return ['cc0', 'cc0 1.0', 'public domain', 'public domain mark', 'pdm', 'by', 'by-sa'].includes(n) ||
    /^cc by(?:-sa)?(?:\s|$)/.test(n);
}
function tokenRoot(token: string) {
  if (token.length > 7 && token.endsWith('ment')) return token.slice(0, -4);
  if (token.length > 6 && token.endsWith('ing')) return token.slice(0, -3);
  if (token.length > 5 && token.endsWith('ed')) return token.slice(0, -2);
  if (token.length > 5 && token.endsWith('ies')) return token.slice(0, -3) + 'y';
  if (token.length > 5 && token.endsWith('ance')) return token.slice(0, -4) + 'ant';
  if (token.length > 5 && token.endsWith('ence')) return token.slice(0, -4) + 'ent';
  if (token.length > 5 && token.endsWith('es')) return token.slice(0, -2);
  if (token.length > 4 && token.endsWith('s')) return token.slice(0, -1);
  return token;
}
function scoreCandidate(word: JobItem, title: string, description: string) {
  const head = tokens(word.term);
  const meaning = [...new Set([...tokens(word.meaning), ...(word.synonyms || []).flatMap(tokens)])]
    .filter(token => !head.includes(token));
  const usage = tokens(word.usage || '').filter(token => !head.includes(token));
  const evidence = new Set(tokens(title + ' ' + description));
  const roots = new Set([...evidence].map(tokenRoot));
  const plentifulConcept = new Set(['large', 'many', 'numerous', 'plentiful', 'abundant', 'abundance', 'ample', 'copious', 'lots', 'plenty', 'quantity', 'quantities']);
  const contains = (token: string) => evidence.has(token) || roots.has(tokenRoot(token)) ||
    plentifulConcept.has(token) && [...plentifulConcept].some(alias => evidence.has(alias) || roots.has(tokenRoot(alias)));
  const exactHead = head.length > 0 && head.every(contains);
  const meaningHits = meaning.filter(contains).length;
  const usageHits = usage.filter(contains).length;
  // A lexical/headword match alone is not enough: e.g. “abandoned building”
  // is not the requested sense of abandoning a person. Require meaning or use
  // evidence even when the result was returned by a word-specific query.
  if (!(meaningHits >= 2 || (meaningHits >= 1 && (exactHead || usageHits >= 1)))) return 0;
  const titleEvidence = new Set(tokens(title));
  const titleHits = meaning.filter(token => [...titleEvidence].some(hit => tokenRoot(hit) === tokenRoot(token))).length +
    (exactHead ? head.length : 0);
  return Math.min(1, meaningHits / Math.max(2, Math.min(5, meaning.length)) * 0.72 +
    (exactHead ? 0.30 : 0) + (usageHits ? 0.06 : 0) + Math.min(0.04, titleHits * 0.01));
}

async function commonsPhoto(word: JobItem): Promise<Candidate | null> {
  const usageTerms = tokens(word.usage || '').filter(token => !tokens(word.term).includes(token));
  const discovery = [...(word.synonyms || []).slice(0, 3), ...usageTerms.slice(0, 3)];
  const all = [...new Set([word.term, discovery.join(' ')])].filter(Boolean);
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
      if (/(diagram|illustration|drawing|engraving|woodcut|lithograph|map|logo|icon|chart|screenshot|poster|painting|sculpture|coat of arms|3d[- ]render|computer[- ]generated|digital art|book cover|album cover)/i.test(title + ' ' + desc)) continue;
      const score = scoreCandidate(word, title, desc);
      // Keep the semantic bar strict: never put an unrelated photo on a card.
      if (score < 0.30 || !info.thumburl || !/^https:\/\/upload\.wikimedia\.org\//.test(info.thumburl)) continue;
      const candidate = { score, mime: info.thumbmime || info.mime, url: info.thumburl,
        sourcePage: info.descriptionurl, sourceId: info.descriptionurl, creator: htmlText(meta.Artist?.value || meta.Credit?.value || 'Wikimedia Commons contributor'),
        license: htmlText(meta.LicenseShortName?.value), licenseUrl: meta.LicenseUrl?.value || 'https://commons.wikimedia.org/wiki/Commons:Licensing',
        description: desc || title, imageType: 'licensed-photo' as const };
      if (!['image/jpeg','image/png'].includes(candidate.mime) || !/^https:\/\/commons\.wikimedia\.org\//.test(candidate.sourcePage) ||
          !/^https:\/\//.test(candidate.licenseUrl)) continue;
      if (!best || candidate.score > best.score) best = candidate as Candidate & { score: number };
    }
    if (best && best.score >= 0.62) break;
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

let openverseRateLimited = false;
async function searchOpenverse(url: string) {
  if (openverseRateLimited) return { results: [] };
  const response = await fetch(url, { signal: AbortSignal.timeout(25_000),
    headers: { 'User-Agent': 'OrbitDailyVARC/1.0 (educational vocabulary cards)' } });
  if (response.status === 429) { openverseRateLimited = true; return { results: [] }; }
  if (!response.ok) throw Error('provider:' + response.status);
  if (Number(response.headers.get('x-ratelimit-available-anon_search')) === 0) openverseRateLimited = true;
  return await response.json();
}

async function openversePhoto(word: JobItem): Promise<Candidate | null> {
  const usageTerms = tokens(word.usage || '').filter(token => !tokens(word.term).includes(token));
  const discovery = [...(word.synonyms || []).slice(0, 3), ...usageTerms.slice(0, 3)];
  const queries = [...new Set([word.term, discovery.join(' ')])].filter(Boolean);
  let best: (Candidate & { score: number; url: string }) | null = null;
  for (const query of queries) {
    if (openverseRateLimited) break;
    const url = new URL('https://api.openverse.org/v1/images/');
    url.search = new URLSearchParams({ q: query, license_type: 'commercial', page_size: '20', page: '1' }).toString();
    const data = await searchOpenverse(url.toString());
    for (const image of Array.isArray(data?.results) ? data.results : []) {
      const licenseName = String(image.license || '').toLowerCase();
      if (!allowedLicense(licenseName) || !Number.isFinite(image.width) || !Number.isFinite(image.height) ||
          image.width < 600 || image.height < 400 || (image.filetype && !['jpg', 'jpeg', 'png'].includes(String(image.filetype).toLowerCase()))) continue;
      const title = htmlText(image.title || '');
      const tags = Array.isArray(image.tags) ? image.tags.map((tag: any) => htmlText(tag?.name || '')).filter(Boolean).join(' ') : '';
      const description = htmlText(image.description || tags);
      if (/(diagram|illustration|drawing|engraving|woodcut|lithograph|map|logo|icon|chart|screenshot|poster|painting|sculpture|coat of arms|3d[- ]render|computer[- ]generated|digital art|book cover|album cover)/i.test(title + ' ' + description)) continue;
      const score = scoreCandidate(word, title, description);
      const downloadUrl = typeof image.thumbnail === 'string' ? image.thumbnail : image.url;
      const sourcePage = typeof image.foreign_landing_url === 'string' ? image.foreign_landing_url : '';
      const licenseUrl = typeof image.license_url === 'string' ? image.license_url : '';
      if (score < 0.30 || !/^https:\/\//.test(downloadUrl || '') || !/^https:\/\//.test(sourcePage) || !/^https:\/\//.test(licenseUrl)) continue;
      const version = typeof image.license_version === 'string' ? ` ${image.license_version}` : '';
      const fileType = String(image.filetype || '').toLowerCase();
      const candidate = { score, url: downloadUrl, mime: fileType === 'png' ? 'image/png' : fileType === 'jpg' || fileType === 'jpeg' ? 'image/jpeg' : '',
        sourcePage, sourceId: `openverse:${String(image.id || sourcePage)}`, creator: htmlText(image.creator || image.attribution || 'Creator not identified by Openverse'),
        license: licenseName === 'cc0' ? 'CC0 1.0' : licenseName === 'pdm' ? 'Public Domain Mark' : `CC ${licenseName.toUpperCase()}${version}`,
        licenseUrl, description: description || title, imageType: 'licensed-photo' as const };
      if (!best || candidate.score > best.score) best = candidate;
    }
    if (best && best.score >= 0.62) break;
  }
  if (!best) return null;
  const response = await fetch(best.url, { signal: AbortSignal.timeout(30_000), headers: { 'User-Agent': 'OrbitDailyVARC/1.0' } });
  if (!response.ok) throw Error('image-download');
  const mime = (response.headers.get('content-type') || '').split(';')[0].toLowerCase();
  if (!['image/jpeg', 'image/png'].includes(mime) || (best.mime && mime !== best.mime)) throw Error('image-type');
  const bytes = new Uint8Array(await response.arrayBuffer());
  if (!bytes.length || bytes.length > LIMIT || (mime === 'image/jpeg' && !(bytes[0]===255&&bytes[1]===216&&bytes[2]===255)) ||
      (mime === 'image/png' && ![137,80,78,71,13,10,26,10].every((x,i)=>bytes[i]===x))) throw Error('image-size');
  return { ...best, bytes, mime };
}

async function generatedPhoto(word: JobItem, openRouterKey: string, geminiKey: string): Promise<Candidate> {
  if (!openRouterKey && !geminiKey) throw Error('image-provider-not-configured');
  const prompt = `Create a photorealistic editorial scene for an English vocabulary learning card. Headword: “${word.term}”. Exact meaning: “${word.meaning}”. ` +
    `Show a realistic, specific, everyday situation that makes this exact meaning clear at a glance. Make the visible subject matter literal and topic-specific, not a generic metaphor, symbol, icon, or stock-photo cliché. ` +
    `Natural documentary photography, believable people and objects, uncluttered composition, soft natural light, landscape 4:3 crop. No text, lettering, labels, logos, diagrams, collage, illustration, 3D render, or watermark.`;
  const failures: string[] = [];
  if (openRouterKey) {
    try {
      const result = await fetchJson('https://openrouter.ai/api/v1/images', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + openRouterKey },
        body: JSON.stringify({ model: 'google/gemini-3.1-flash-lite-image', prompt, aspect_ratio: '4:3', response_format: 'b64_json' })
      }, 120_000);
      const image = result?.data?.[0];
      if (!image?.b64_json) throw Error('image-model');
      const binary = atob(image.b64_json), bytes = Uint8Array.from(binary, c => c.charCodeAt(0));
      const signatureMime = bytes[0] === 255 && bytes[1] === 216 && bytes[2] === 255 ? 'image/jpeg' :
        [137,80,78,71,13,10,26,10].every((x,i) => bytes[i] === x) ? 'image/png' : '';
      const mime = image.media_type === 'image/png' ? 'image/png' : image.media_type === 'image/jpeg' ? 'image/jpeg' : signatureMime;
      if (!mime || mime !== signatureMime || bytes.length < 5000 || bytes.length > LIMIT) throw Error('image-model');
      return { bytes, mime, sourcePage: 'https://openrouter.ai/docs/guides/overview/multimodal/image-generation',
        sourceId: 'ai-generated:' + word.term_key, creator: 'AI-generated scene with Google Gemini via OpenRouter',
        license: 'AI-generated; provider terms apply', licenseUrl: 'https://openrouter.ai/terms',
        description: `AI-generated realistic scene illustrating ${word.term}: ${word.meaning}`, imageType: 'ai-generated-scene' };
    } catch (e) { failures.push('openrouter:' + (e instanceof Error ? e.message : 'image-error')); }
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
      if (bytes.length < 5000 || bytes.length > LIMIT || !(bytes[0]===255&&bytes[1]===216&&bytes[2]===255)) throw Error('image-model');
      return { bytes, mime: 'image/jpeg', sourcePage: 'https://ai.google.dev/gemini-api/docs/image-generation',
        sourceId: 'ai-generated:' + word.term_key, creator: 'AI-generated scene with Google Gemini',
        license: 'AI-generated; see Gemini API terms', licenseUrl: 'https://ai.google.dev/gemini-api/terms',
        description: `AI-generated realistic scene illustrating ${word.term}: ${word.meaning}`, imageType: 'ai-generated-scene' };
    } catch (e) { failures.push('gemini:' + (e instanceof Error ? e.message : 'image-error')); }
  }
  throw Error('image-generation-failed' + (failures.length ? ':' + failures.join('|') : ''));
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
    license: photo.license.slice(0, 90), license_url: photo.licenseUrl, image_type: photo.imageType };
  const res = await fetch(base + '/rest/v1/orbit_site_catalog', {
    method: 'POST', headers: { Authorization: 'Bearer ' + service, apikey: service, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify({ asset: stored.name, title: `Daily VARC photo: ${word.term}`.slice(0, 120),
      description: `${photo.imageType === 'ai-generated-scene' ? 'Clearly labeled AI-generated scene' : 'Topic-matched licensed photograph'} for Daily VARC ${word.term}; source and attribution are in catalog metadata.`, kind: 'daily-image', metadata }),
    signal: AbortSignal.timeout(15_000)
  });
  if (res.status === 409) throw Error('catalog-conflict');
  if (!res.ok) throw Error('catalog');
}

async function catalogKeys(base: string, service: string) {
  const res = await fetch(base + '/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=asset,metadata&limit=1000', {
    headers: { Authorization: 'Bearer ' + service, apikey: service }, signal: AbortSignal.timeout(15_000) });
  if (!res.ok) throw Error('catalog');
  const rows = await res.json();
  const terms = new Set<string>(), sources = new Set<string>();
  const rejectedLegacy = new Set(['epitome', 'equivocal', 'exorcise', 'flaccid', 'fluctuate']);
  for (const row of Array.isArray(rows) ? rows : []) {
    const metadata = row?.metadata || {}, term = metadata.term_key;
    // These legacy rows were audited as weak/illustrative or inappropriate.
    // Remove only their Daily VARC catalog pointers so the term can receive a
    // topic-specific photo or an explicitly labeled generated scene.
    if (rejectedLegacy.has(term) && !metadata.image_type) {
      const drop = await fetch(base + '/rest/v1/orbit_site_catalog?asset=eq.' + encodeURIComponent(row.asset), {
        method: 'DELETE', headers: { Authorization: 'Bearer ' + service, apikey: service, Prefer: 'return=minimal' },
        signal: AbortSignal.timeout(10_000) });
      if (!drop.ok) throw Error('catalog-prune');
      continue;
    }
    if (typeof term === 'string') terms.add(term);
    if (typeof metadata.source_id === 'string') sources.add(metadata.source_id);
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
        try { photo = await openversePhoto(word); } catch { photo = null; }
        if (!photo) try { photo = await commonsPhoto(word); } catch { photo = null; }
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
    let nextOk = false, lastStatus = 0;
    for (let attempt = 0; attempt < 3 && !nextOk; attempt++) {
      if (attempt) await new Promise(resolve => setTimeout(resolve, attempt * 2500));
      try {
        const next = await fetch(base + '/functions/v1/daily-varc-image-worker', {
          method: 'POST', signal: AbortSignal.timeout(25_000),
          headers: { 'Content-Type': 'application/json', 'x-orbit-worker-key': service },
          body: JSON.stringify({ job_id: jobId, items: remaining.slice(0, BATCH), remaining: remaining.slice(BATCH) })
        });
        lastStatus = next.status;
        nextOk = next.ok;
      } catch { /* Retry the same idempotent continuation. */ }
    }
    if (!nextOk) await patchJob(base, service, jobId, { status: 'partial', last_error: `Worker continuation could not be scheduled (HTTP ${lastStatus || 'network'}).` });
  } else {
    const counts = await jobCounts(base, service, jobId);
    await patchJob(base, service, jobId, { status: counts.failed ? 'partial' : 'complete' });
  }
}
async function jobCounts(base: string, service: string, id: string) {
  const res = await fetch(base + '/rest/v1/orbit_daily_varc_image_jobs?id=eq.' + encodeURIComponent(id) + '&select=completed,failed,last_error', {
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
