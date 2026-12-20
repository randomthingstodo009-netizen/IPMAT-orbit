const {JSDOM, VirtualConsole} = require('jsdom');
const {webcrypto,createHash} = require('crypto');
const {TextDecoder} = require('util');
const fs=require('fs'), assert=require('assert');
const source=fs.readFileSync('src/b2-mocks.js','utf8');
const paper={id:'b2-test',kind:'full',patternKey:'indore',exam:'Indore pattern',title:'B2 integration test',durationMin:2,questionCount:2,sections:[{key:'main',short:'QA',label:'QA',qtype:'mixed',count:2,durationMin:2,questionIds:['b2-test-q1','b2-test-q2']}]};
const bank={'b2-test-q1':{id:'b2-test-q1',qtype:'mcq',prompt:'What is 2 + 2?',options:['3','4'],answer:1,explanation:'Four.'},'b2-test-q2':{id:'b2-test-q2',qtype:'sa',prompt:'What is 1 + 1?',answerText:'2',explanation:'Two.'}};
function fixture(p=paper,b=bank) { const raw=Buffer.from(JSON.stringify({version:1,paper:p,bank:b})); const hash=createHash('sha256').update(raw).digest('hex'); return {raw,asset:`site-assets/sha256-${hash}.json`,metadata:p}; }
function boot(rows, opts={}) {
 const dom=new JSDOM('',{url:'https://orbit.test/',runScripts:'outside-only'});const w=dom.window;
 w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
 Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
 w.fetch=async url=>{ if(opts.offline) throw Error('offline'); if(url.includes('rest/v1')) return {ok:true,json:async()=>rows};
   let item=rows.find(r=>url.includes(encodeURIComponent(r.asset))); if(!item) throw Error('missing'); let b=opts.tamper?Buffer.from('{}'):item.raw;return {ok:true,arrayBuffer:async()=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)}; };
 w.eval(source);
 const d={papers:[{id:'existing'}],topics:[],bank:{'existing-question':{}},patterns:{indore:{locked:true,correct:4,negative:1,negativeSA:0}}};const all=d.papers.slice();
 return {dom,d,all,api:w.initOrbitB2Mocks(d,all)};
}
(async()=>{
 const row=fixture();let x=boot([row]);await x.api.prepare();assert.equal(x.d.papers.length,2);assert.equal(x.all.length,2);assert.equal(x.d.bank['b2-test-q1'],undefined);await x.api.ensure(x.all[1]);assert.equal(x.d.bank['b2-test-q1'].answer,1);assert.equal(x.d.bank['b2-test-q2'].answerText,'2');x.dom.window.close();
 x=boot([row],{tamper:true});await x.api.prepare();await assert.rejects(x.api.ensure(x.all[1]));assert.equal(x.d.bank['b2-test-q1'],undefined);x.dom.window.close();
 const bad=fixture(paper,{...bank,'b2-test-q2':{...bank['b2-test-q2'],imageAsset:'https://evil.invalid/x.png',imageAlt:'bad'}});x=boot([bad]);await x.api.prepare();await assert.rejects(x.api.ensure(x.all[1]));assert.equal(x.d.bank['b2-test-q1'],undefined);x.dom.window.close();
 x=boot([fixture({...paper,title:'<img src=x>'}),row,row]);await x.api.prepare();assert.equal(x.d.papers.length,2);x.dom.window.close();
 const sectional={...paper,id:'b2-sec',kind:'sectional',patternKey:'',subject:'QA',area:'Arithmetic',sections:[{...paper.sections[0],questionIds:['b2-sec-q1','b2-sec-q2']}]};
 const sb={'b2-sec-q1':{...bank['b2-test-q1'],id:'b2-sec-q1',void:true},'b2-sec-q2':{...bank['b2-test-q2'],id:'b2-sec-q2'}};
 x=boot([fixture(sectional,sb)]);await x.api.prepare();assert.equal(x.d.practice[0].groups[0].items[0]._orbitB2Paper.id,'b2-sec');await x.api.ensure(x.all[1]);assert.equal(x.d.bank['b2-sec-q1'].void,true);x.dom.window.close();
 x=boot([fixture({...sectional,id:'b2-bad-sec',block:'di'},sb)]);await x.api.prepare();assert.equal(x.all.length,1);x.dom.window.close();
 x=boot([row],{offline:true});await assert.rejects(x.api.prepare());assert.equal(x.d.papers.length,1);x.dom.window.close();
 const localId='topic-mock-arithmetic-cat-fixture';
 const catPaper={id:'b2-cat-fixture',kind:'previous-topic',sourceSetId:localId,institute:'cat',previousSection:'arithmetic',subject:'QA',exam:'CAT previous year',title:'CAT Arithmetic fixture',subtitle:'CAT topic practice',note:'Secondary-source transcription; not official IIM response sheets.',durationMin:5,questionCount:1,sourceByQuestion:{'b2-cat-q-fixture':'CAT 2024'},sections:[{key:'main',short:'QA',label:'Arithmetic',qtype:'mixed',count:1,durationMin:5,questionIds:['b2-cat-q-fixture']}]};
 const catBank={'b2-cat-q-fixture':{id:'b2-cat-q-fixture',qtype:'mcq',prompt:'Read the exhibit.',options:['A','B'],answer:0,explanation:'The key is A.',figureSpecs:[{kind:'data-table',caption:'Values',spec:{columns:['Item','Value'],rows:[['A','2']],caption:'Values',alt:'A table of values.'}},{kind:'b2-image',asset:'site-assets/sha256-'+ 'a'.repeat(64)+'.png',alt:'CAT exhibit',caption:'Source chart'}]}};
 const catRow=fixture(catPaper,catBank);x=boot([catRow]);
 x.d.topicMocks={sections:[{id:'arithmetic'}],shelves:{arithmetic:{cat:[{id:localId,title:'Local shelf copy'}]}}};
 await x.api.prepare();const catSets=x.d.topicMocks.shelves.arithmetic.cat;assert.equal(catSets.length,1);assert.equal(catSets[0]._orbitB2Paper.id,'b2-cat-fixture');assert.equal(x.d.bank['b2-cat-q-fixture'],undefined);
 await x.api.ensure(catSets[0]._orbitB2Paper);assert.equal(x.d.bank['b2-cat-q-fixture'].figures.length,2);assert.equal(x.d.bank['b2-cat-q-fixture'].figures[0].kind,'data-table');assert.equal(x.d.bank['b2-cat-q-fixture'].figures[1].kind,'b2-image');x.dom.window.close();
 console.log('B2 mock validation, lazy loading, collisions, integrity, atomicity, offline and CAT topic checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
