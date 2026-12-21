const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM,VirtualConsole}=require('jsdom');const {webcrypto,createHash}=require('crypto');const {TextDecoder}=require('util');
const ROOT=path.resolve(__dirname,'..'),stage=path.resolve(process.argv[2]||path.join(ROOT,'b2-staging','cat-topic-wise'));
const manifest=JSON.parse(fs.readFileSync(path.join(stage,'publish-manifest.json'),'utf8'));
const rows=manifest.filter(x=>x.kind==='mock').map(x=>({asset:x.asset,metadata:x.metadata,raw:fs.readFileSync(x.file)}));
assert.equal(rows.length,55);assert.equal(rows.reduce((n,r)=>n+r.metadata.questionCount,0),315);
const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});const w=dom.window;
w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
w.fetch=async url=>{
 if(url.includes('rest/v1/orbit_site_catalog'))return {ok:true,json:async()=>rows};
 const asset=new URL(url).searchParams.get('asset');const row=rows.find(x=>x.asset===asset);if(!row)throw Error('missing staged asset '+asset);
 return {ok:true,arrayBuffer:async()=>row.raw.buffer.slice(row.raw.byteOffset,row.raw.byteOffset+row.raw.byteLength)};
};
for(const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js'])w.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
w.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
(async()=>{
 const data=w.ORBIT_MOCK_DATA,all=data.papers.slice(),api=w.initOrbitB2Mocks(data,all);await api.prepare();
 const cat=Object.values(data.topicMocks.shelves).flatMap(s=>s.cat||[]);
 const published=cat.filter(s=>s.id.startsWith('b2-cat-'));
 const localUnscored=cat.filter(s=>!s.id.startsWith('b2-cat-'));
 assert.equal(published.length,55,'all scoreable CAT catalog sets installed');
 assert.equal(localUnscored.length,30,'unscored local CAT records remain available');
 assert(localUnscored.every(s=>s.sections.flatMap(sec=>sec.questionIds).every(id=>data.bank[id]?.void)),
   'only void/unscored local records remain outside the B2 scoreable catalog');
 assert.equal(new Set(published.map(s=>s.id)).size,55,'unique published paper IDs');
 assert.equal(published.reduce((n,s)=>n+s.questionCount,0),315,'the full scoreable question count is retained');
 for(const set of published)await api.ensure(set._orbitB2Paper);
 const qids=published.flatMap(s=>s.sections.flatMap(sec=>sec.questionIds));
 assert.equal(qids.length,315);assert.equal(new Set(qids).size,315);assert(qids.every(id=>data.bank[id]));
 assert(qids.every(id=>!data.bank[id].void));
 assert(published.every(s=>Object.keys(s._orbitB2Paper.sourceByQuestion).length===s.questionCount));
 assert(published.every(s=>/secondary/i.test(s.note)&&/not official IIM response sheets/i.test(s.note)));
 const figs=qids.flatMap(id=>data.bank[id].figures||[]);assert(figs.some(f=>f.kind==='data-table'));assert(figs.some(f=>f.kind==='b2-image'));
 console.log(`CAT B2 payloads valid: ${published.length} published sets, ${localUnscored.length} local unscored sets retained, ${qids.length} scoreable questions, ${figs.length} figures; provenance and integrity checks passed`);
 dom.window.close();
})().catch(e=>{console.error(e);process.exitCode=1;dom.window.close();});
