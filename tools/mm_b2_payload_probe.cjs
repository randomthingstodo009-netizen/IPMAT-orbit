/* Validate all exported Modern Maths B2 packs through the actual lazy loader. */
const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM,VirtualConsole}=require('jsdom');
const {webcrypto,createHash}=require('crypto');
const {TextDecoder}=require('util');
const ROOT=path.resolve(__dirname,'..');
const stage=path.resolve(process.argv[2]||path.join('/tmp','mm-topic-b2'));
const manifest=JSON.parse(fs.readFileSync(path.join(stage,'publish-manifest.json'),'utf8'));
const rows=manifest.filter(x=>x.kind==='mock').map(x=>({asset:x.asset,metadata:x.metadata,raw:fs.readFileSync(x.file)}));
assert.equal(rows.length,21,'21 B2 paper assets');
assert.equal(rows.reduce((n,r)=>n+r.metadata.questionCount,0),525,'525 paper questions');
assert.equal(new Set(rows.map(r=>r.metadata.id)).size,21,'unique B2 paper IDs');
for(const row of rows){
  const p=row.metadata;
  assert.equal(p.kind,'practice');assert.equal(p.subject,'QA');assert.equal(p.area,'Modern Maths');
  assert.equal(p.questionCount,25);assert.equal(p.durationMin,40);
  const bytes=row.raw,hash=createHash('sha256').update(bytes).digest('hex');
  assert.equal(row.asset,`site-assets/sha256-${hash}.json`,'content-addressed asset');
  const payload=JSON.parse(bytes.toString('utf8'));
  assert.deepEqual(payload.paper,p);
  const ids=p.sections.flatMap(s=>s.questionIds);
  const types=ids.map(id=>payload.bank[id].qtype);
  assert.equal(types.filter(t=>t==='mcq').length,20);
  assert.equal(types.filter(t=>t==='sa').length,5);
}
const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});
const w=dom.window;w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
w.fetch=async url=>{
  if(String(url).includes('rest/v1/orbit_site_catalog'))return {ok:true,json:async()=>rows};
  const asset=new URL(url).searchParams.get('asset');const row=rows.find(x=>x.asset===asset);
  if(!row)throw Error('missing staged asset '+asset);
  return {ok:true,arrayBuffer:async()=>row.raw.buffer.slice(row.raw.byteOffset,row.raw.byteOffset+row.raw.byteLength)};
};
w.eval(fs.readFileSync(path.join(ROOT,'src/mock-data.js'),'utf8'));
w.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
(async()=>{
 const data=w.ORBIT_MOCK_DATA,all=data.papers.slice(),api=w.initOrbitB2Mocks(data,all);
 await api.prepare();
 const group=data.practice.find(p=>p.stream==='QA').groups.find(g=>g.group==='Modern Maths');
 const remote=group.items.filter(s=>s.id.startsWith('b2-mm-'));
 assert.equal(remote.length,21,'all B2 papers discovered in the Modern Maths shelf');
 assert.equal(remote.reduce((n,s)=>n+s.questionCount,0),525);
 for(const set of remote)await api.ensure(set._orbitB2Paper);
 const qids=remote.flatMap(s=>s.sections.flatMap(sec=>sec.questionIds));
 assert.equal(qids.length,525);assert.equal(new Set(qids).size,525);
 assert(qids.every(id=>data.bank[id]),'all keys loaded into the runtime bank');
 const tables=qids.flatMap(id=>data.bank[id].figures||[]).filter(f=>f.kind==='data-table');
 assert.equal(tables.length,75,'five table-caselet questions per each of three DI papers');
 assert(remote.every(s=>s._orbitB2Paper._orbitB2Asset));
 console.log('Modern Maths B2 payloads pass: 21 sets, 525 questions, 20 MCQ + 5 SA each, all 75 DI table exhibits validated and lazy-loaded.');
 dom.window.close();
})().catch(e=>{console.error(e);process.exitCode=1;dom.window.close();});
