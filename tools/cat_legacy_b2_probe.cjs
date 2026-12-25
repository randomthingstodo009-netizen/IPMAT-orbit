const fs=require('fs'),path=require('path'),assert=require('assert');
const {JSDOM,VirtualConsole}=require('jsdom');
const {webcrypto,createHash}=require('crypto');
const {TextDecoder}=require('util');
const ROOT=path.resolve(__dirname,'..');
const manifest=JSON.parse(fs.readFileSync(path.join(ROOT,'b2-staging/cat-topic-wise/publish-manifest.json'),'utf8'));
const legacy=manifest.find(x=>x.kind==='mock'&&x.metadata.institute==='cat');
assert(legacy,'CAT topic fixture exists');
const v2Raw=fs.readFileSync(legacy.file);
const v2Asset=legacy.asset;
const legacyPayload=JSON.parse(v2Raw);delete legacyPayload.paper.archiveVersion;
const raw=Buffer.from(JSON.stringify(legacyPayload));
const legacyMetadata=legacyPayload.paper;
const asset=`site-assets/sha256-${createHash('sha256').update(raw).digest('hex')}.json`;
const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});
const w=dom.window;
w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
w.fetch=async url=>{
 const parsed=new URL(url);
 if(url.includes('rest/v1/orbit_site_catalog'))return {ok:true,json:async()=>[{asset,metadata:legacyMetadata}]};
 if(parsed.searchParams.get('asset')!==asset)throw Error('unexpected asset '+url);
 return {ok:true,arrayBuffer:async()=>raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)};
};
for(const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js','src/cat-pyq-archive.js'])w.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
w.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
(async()=>{
 const data=w.ORBIT_MOCK_DATA;
 const source=legacyMetadata.sourceSetId;
 const section=data.topicMocks.shelves[legacyMetadata.previousSection];
 const localBefore=section.cat.find(set=>set.id===source);
 assert(localBefore,'full archive-backed local set exists');
 const all=data.papers.slice(),api=w.initOrbitB2Mocks(data,all);
 await api.prepare();
 const cats=section.cat.filter(set=>set.id===source);
 assert.equal(cats.length,1,'legacy B2 row must not replace or duplicate the local archive-backed set');
 assert.equal(cats[0],localBefore,'local set remains the visible Topic Wise card');
 const paper=all.find(item=>item.id===legacyMetadata.id);
 assert(paper,'legacy B2 descriptor remains available for saved sessions');
 await api.ensure(paper);
 assert(legacyMetadata.sections.flatMap(s=>s.questionIds).every(id=>data.bank[id]),'legacy saved-session questions remain loadable');
 dom.window.close();

 // A versioned release must replace the local set without colliding with the
 // immutable legacy IDs, so its full B2 question bank can become active.
 const currentDom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only',virtualConsole:new VirtualConsole()});
 const current=currentDom.window;
 current.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
 Object.defineProperty(current,'crypto',{value:webcrypto});current.TextDecoder=TextDecoder;
 current.fetch=async url=>{
  const parsed=new URL(url);
  if(url.includes('rest/v1/orbit_site_catalog'))return {ok:true,json:async()=>[{asset:v2Asset,metadata:legacy.metadata}]};
  if(parsed.searchParams.get('asset')!==v2Asset)throw Error('unexpected asset '+url);
  return {ok:true,arrayBuffer:async()=>v2Raw.buffer.slice(v2Raw.byteOffset,v2Raw.byteOffset+v2Raw.byteLength)};
 };
 for(const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js','src/cat-pyq-archive.js'])current.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
 current.eval(fs.readFileSync(path.join(ROOT,'src/b2-mocks.js'),'utf8'));
 const currentData=current.ORBIT_MOCK_DATA, currentAll=currentData.papers.slice();
 const currentApi=current.initOrbitB2Mocks(currentData,currentAll);await currentApi.prepare();
 const currentShelf=currentData.topicMocks.shelves[legacy.metadata.previousSection].cat;
 const installed=currentShelf.find(set=>set.id===legacy.metadata.id);
 assert(installed&&installed._orbitB2Paper.archiveVersion===2,'versioned complete release supersedes local set');
 assert(!currentShelf.some(set=>set.id===source),'source topic is replaced exactly once');
 await currentApi.ensure(installed._orbitB2Paper);
 assert(legacy.metadata.sections.flatMap(s=>s.questionIds).every(id=>currentData.bank[id]),'versioned B2 questions load under their separate IDs');
 console.log('CAT B2 versions: prior descriptors remain resumable; v2 cleanly replaces the bundled CAT shelf');
 currentDom.window.close();
})().catch(error=>{console.error(error);process.exitCode=1;dom.window.close();});
