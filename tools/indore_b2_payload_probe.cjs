/* Validate the complete staged Indore collection through Orbit's real B2 loader. */
const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM,VirtualConsole}=require('jsdom');
const {webcrypto,createHash}=require('crypto');
const {TextDecoder}=require('util');
const ROOT=path.resolve(__dirname,'..'),stage=path.resolve(process.argv[2]||path.join('/tmp','indore-topic-wise-b2'));
const manifest=JSON.parse(fs.readFileSync(path.join(stage,'publish-manifest.json'),'utf8'));
const rows=manifest.filter(x=>x.kind==='mock').map(x=>({asset:x.asset,metadata:x.metadata,raw:fs.readFileSync(x.file)}));
function expectedFigures(q){return [].concat(q.figures||[]).map(f=>({kind:'data-table',caption:f.caption||f.spec.caption||'',spec:{
  columns:f.spec.columns.slice(),rows:f.spec.rows.map(r=>r.map(String)),caption:f.spec.caption||'',alt:f.spec.alt||''}}));}
assert.equal(rows.length,47,'all Indore topic set assets staged');
assert.equal(rows.reduce((n,r)=>n+r.metadata.questionCount,0),682,'682 topic placements retained');
assert.equal(new Set(rows.map(r=>r.metadata.id)).size,47,'unique paper IDs');
const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});
const w=dom.window;w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
w.fetch=async url=>{
  if(String(url).includes('rest/v1/orbit_site_catalog'))return {ok:true,json:async()=>rows};
  const asset=new URL(url).searchParams.get('asset'),row=rows.find(x=>x.asset===asset);
  if(!row)throw Error('missing staged asset '+asset);
  return {ok:true,arrayBuffer:async()=>row.raw.buffer.slice(row.raw.byteOffset,row.raw.byteOffset+row.raw.byteLength)};
};
w.eval(fs.readFileSync(path.join(ROOT,'src/mock-data.js'),'utf8'));
w.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
(async()=>{
 const data=w.ORBIT_MOCK_DATA,local=Object.values(data.topicMocks.shelves).flatMap(s=>s.indore||[]);
 assert.equal(local.length,47);const byLocal=new Map(local.map(s=>[s.id,s]));
 const all=data.papers.slice(),api=w.initOrbitB2Mocks(data,all);await api.prepare();
 const remote=Object.values(data.topicMocks.shelves).flatMap(s=>s.indore||[]);
 assert.equal(remote.length,47,'all local Indore cards replaced by corresponding B2 entries');
 assert(remote.every(s=>s.id.startsWith('b2-indore-')));
 assert.equal(new Set(remote.map(s=>s._orbitB2Paper.sourceSetId)).size,47);
 assert(remote.every(s=>s.subtopicGroup),'topic grouping retained');
 for(const set of remote)await api.ensure(set._orbitB2Paper);
 let qcount=0,figureCount=0;const allIds=[];
 for(const set of remote){
   const paper=set._orbitB2Paper,source=byLocal.get(paper.sourceSetId);
   assert(source,`source set exists: ${paper.sourceSetId}`);
   assert.equal(set.subtopicGroup,source.subtopicGroup);
   assert.equal(set.questionCount,source.questionCount);
   assert.equal(paper.institute,'indore');assert.equal(paper.kind,'previous-topic');
   assert.match(paper.exam,/IPMAT Indore previous year/);
   assert.match(paper.note,/Mock 10–12 practice banks are not represented as previous-year papers/);
   const expectedIds=source.sections.flatMap(s=>s.questionIds),remoteIds=paper.sections.flatMap(s=>s.questionIds);
   assert.equal(remoteIds.length,expectedIds.length);
   assert.equal(Object.keys(paper.sourceByQuestion).length,remoteIds.length);
   for(let i=0;i<expectedIds.length;i++){
     const originalId=expectedIds[i],original=data.bank[originalId],remoteId=remoteIds[i],loaded=data.bank[remoteId];
     assert(loaded,`lazy-loaded ${remoteId}`);assert.equal(loaded.prompt,original.prompt);assert.equal(loaded.explanation,original.explanation);
     assert.equal(loaded.passage,original.passage||'');assert.equal(loaded.shortcut,original.shortcut||'');assert.equal(loaded.trap,original.trap||'');
     assert.equal(loaded.topic,original.topic||source.subtopicGroup);assert.equal(loaded.qtype,original.qtype);
     assert.deepEqual(JSON.parse(JSON.stringify(loaded.figures||[])),expectedFigures(original),'all exhibits preserved');
     assert.equal(paper.sourceByQuestion[remoteId],source.sourceByQuestion[originalId]);
     if(original.qtype==='mcq'){assert.deepEqual(Array.from(loaded.options),Array.from(original.options));assert.equal(loaded.answer,original.answer);}
     else assert.equal(loaded.answerText,original.answerText);
     figureCount+=(loaded.figures||[]).length;allIds.push(originalId);qcount++;
   }
 }
 assert.equal(qcount,682);assert.equal(new Set(allIds).size,670,'all unique held Indore paper records covered');
 for(const row of rows){
   const digest=createHash('sha256').update(row.raw).digest('hex');
   assert.equal(row.asset,`site-assets/sha256-${digest}.json`,'content-addressed JSON');
   assert(row.raw.length<3*1024*1024,'site-publisher asset limit');
 }
 console.log(`Indore B2 payloads valid: 47 sets, ${qcount} topic placements, ${new Set(allIds).size} unique held-paper questions, ${figureCount} exhibits; provenance, fallback replacement and lazy loading passed.`);
 dom.window.close();
})().catch(e=>{console.error(e);process.exitCode=1;dom.window.close();});
