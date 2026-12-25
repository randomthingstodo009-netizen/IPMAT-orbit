const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM,VirtualConsole}=require('jsdom');const {webcrypto}=require('crypto');const {TextDecoder}=require('util');
const ROOT=path.resolve(__dirname,'..'),stage=path.resolve(process.argv[2]||path.join(ROOT,'b2-staging','cat-topic-wise'));
const manifest=JSON.parse(fs.readFileSync(path.join(stage,'publish-manifest.json'),'utf8'));
const rows=manifest.filter(x=>x.kind==='mock').map(x=>({asset:x.asset,metadata:x.metadata,raw:fs.readFileSync(x.file)}));
assert.equal(rows.length,239);
assert.equal(rows.reduce((n,r)=>n+r.metadata.questionCount,0),1629);
assert.equal(rows.reduce((n,r)=>n+r.metadata.unscoredCount,0),1344);
const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});const w=dom.window;
w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
w.fetch=async url=>{
 const parsed=new URL(url);
 if(url.includes('rest/v1/orbit_site_catalog')){
   const offset=Number(parsed.searchParams.get('offset')||0),limit=Number(parsed.searchParams.get('limit')||100);
   return {ok:true,json:async()=>rows.slice(offset,offset+limit).map(({asset,metadata})=>({asset,metadata}))};
 }
 const asset=parsed.searchParams.get('asset');const row=rows.find(x=>x.asset===asset);if(!row)throw Error('missing staged asset '+asset);
 return {ok:true,arrayBuffer:async()=>row.raw.buffer.slice(row.raw.byteOffset,row.raw.byteOffset+row.raw.byteLength)};
};
for(const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js','src/cat-pyq-archive.js'])w.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
w.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
(async()=>{
 const data=w.ORBIT_MOCK_DATA;
 const localCatSets=Object.values(data.topicMocks.shelves).flatMap(section=>section.cat||[]);
 const sourcePlacements=localCatSets.flatMap(set=>set.sections.flatMap(sec=>sec.questionIds));
 const distinctUnscoredSourceIds=new Set(sourcePlacements.filter(id=>data.bank[id]?.void));
 const unscoredSourcePlacements=sourcePlacements.filter(id=>data.bank[id]?.void);
 assert.equal(distinctUnscoredSourceIds.size,1343,'distinct void/unscored source questions');
 assert.equal(unscoredSourcePlacements.length,1344,'void/unscored topic placements');
 assert.equal(unscoredSourcePlacements.length-distinctUnscoredSourceIds.size,1,'exactly one void question is cross-listed');
 // Exercise B2 shelf installation independently of the bundled local fallback.
 for(const section of Object.values(data.topicMocks.shelves)) delete section.cat;
 const all=data.papers.slice(),api=w.initOrbitB2Mocks(data,all);await api.prepare();
 const cat=Object.values(data.topicMocks.shelves).flatMap(s=>s.cat||[]);
 const published=cat.filter(s=>s.id.startsWith('b2-cat-'));
 const local=cat.filter(s=>!s.id.startsWith('b2-cat-'));
 assert.equal(published.length,239,'all reconstructable CAT sets installed');
 assert.equal(local.length,0,'all source sets replaced by B2-backed copies');
 assert.equal(new Set(published.map(s=>s.id)).size,239,'unique published paper IDs');
 assert.equal(published.reduce((n,s)=>n+s.questionCount,0),1629,'all topic inclusions retained');
 assert.equal(published.reduce((n,s)=>n+s.unscoredCount,0),1344,'unscored source records disclosed before start');
 for(const set of published)await api.ensure(set._orbitB2Paper);
 const qids=published.flatMap(s=>s.sections.flatMap(sec=>sec.questionIds));
 assert.equal(qids.length,1629);assert.equal(new Set(qids).size,1629);assert(qids.every(id=>data.bank[id]));
 assert.equal(qids.filter(id=>data.bank[id].void).length,1344,'void flags survive the B2 round-trip');
 assert(qids.filter(id=>!data.bank[id].void).every(id=>data.bank[id].answer!==undefined||data.bank[id].answerText!==undefined),
   'scored records retain their independently reconciled key');
 assert(qids.filter(id=>data.bank[id].void).every(id=>data.bank[id].answer===undefined&&data.bank[id].answerText===undefined),
   'void records never leak candidate keys into B2 assets');
 assert(published.every(s=>s.unscoredCount===s.sections.flatMap(sec=>sec.questionIds).filter(id=>data.bank[id].void).length),
   'each card accurately discloses its unscored count');
 assert(published.every(s=>Object.keys(s._orbitB2Paper.sourceByQuestion).length===s.questionCount));
 assert(published.every(s=>/secondary/i.test(s.note)&&/not official IIM response sheets/i.test(s.note)));
 const figs=qids.flatMap(id=>data.bank[id].figures||[]);assert(figs.some(f=>f.kind==='data-table'));assert(figs.some(f=>f.kind==='b2-image'));
 const housing=Object.values(data.bank).find(q=>q?.id?.includes('2023-dilr-07'));
 assert(housing&&Array.isArray(housing.answer)&&housing.answer.length===2,'multi-key CAT MCQ survives the B2 loader');
 console.log(`CAT B2 payloads valid: ${published.length} sets, ${qids.length} topic inclusions; source records contain ${distinctUnscoredSourceIds.size} distinct void/unscored questions across ${unscoredSourcePlacements.length} placements, with exactly one cross-listed; ${figs.length} question figures; all keys, void flags, provenance, and integrity checks passed`);
 dom.window.close();
})().catch(e=>{console.error(e);process.exitCode=1;dom.window.close();});
