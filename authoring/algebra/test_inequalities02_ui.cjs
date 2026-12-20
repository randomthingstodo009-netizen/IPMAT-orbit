/* Local-only mocked catalog/asset UI integration test for the provisional paper. */
const {JSDOM,VirtualConsole}=require('jsdom');
const {webcrypto,createHash}=require('crypto'),{TextDecoder}=require('util');
const assert=require('assert'),fs=require('fs');
const bytes=fs.readFileSync('authoring/algebra/inequalities02-provisional.json');
const payload=JSON.parse(bytes),paper=payload.paper;
const asset='site-assets/sha256-'+createHash('sha256').update(bytes).digest('hex')+'.json';
let html=fs.readFileSync('index.html','utf8');
const signed=`<script>var supabase={createClient:function(){var s={access_token:'t',refresh_token:'r',user:{id:'u1',email:'test@example.test',user_metadata:{user_name:'test'},app_metadata:{provider:'email',providers:['email']}}};return {auth:new Proxy({},{get:function(t,k){if(k==='getSession')return async()=>({data:{session:s}});if(k==='onAuthStateChange')return ()=>({data:{subscription:{unsubscribe:function(){}}}});if(k==='getUser')return async()=>({data:{user:s.user},error:null});return async()=>({data:{},error:null});}}),from:function(){return {select:function(){return this},eq:function(){return this},order:function(){return this},limit:function(){return this},maybeSingle:async()=>({data:null,error:null}),upsert:async()=>({error:null}),then:function(r){return Promise.resolve({data:[],error:null}).then(r)}}}}}};</script>`;
const i=html.indexOf('<script>var supabase='),j=html.indexOf('</script>',i)+9;assert(i>=0);html=html.slice(0,i)+signed+html.slice(j);
const wait=ms=>new Promise(r=>setTimeout(r,ms));let errors=[];
const dom=new JSDOM(html,{url:'https://orbit.test/',runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:(()=>{const v=new VirtualConsole();v.on('jsdomError',e=>errors.push(e.message));v.on('error',e=>errors.push(String(e)));return v;})(),beforeParse(w){
 Object.defineProperty(w,'crypto',{value:webcrypto});w.TextDecoder=TextDecoder;
 w.fetch=async url=>{url=String(url);if(url.includes('orbit_site_catalog'))return {ok:true,json:async()=>url.includes('kind=eq.mock')?[{asset,metadata:paper}]:[]};if(!url.includes(encodeURIComponent(asset)))throw Error('unexpected fetch '+url);return {ok:true,arrayBuffer:async()=>bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)};};
 w.HTMLDialogElement.prototype.showModal=function(){this.setAttribute('open','')};w.HTMLDialogElement.prototype.show=w.HTMLDialogElement.prototype.showModal;w.HTMLDialogElement.prototype.close=function(){this.removeAttribute('open');this.dispatchEvent(new w.Event('close'));};w.matchMedia=()=>({matches:false,addEventListener(){},removeEventListener(){}});w.Element.prototype.scrollIntoView=function(){};
}});
const {window:w}=dom,d=w.document;
const click=(root,re)=>{const b=[...root.querySelectorAll('button')].find(x=>re.test(x.textContent));assert(b,`missing button ${re}; text: ${(root.textContent || "").slice(0,700)}`);b.click()};
(async()=>{
 await wait(200);d.querySelector('[data-mode="practice"][data-subject="QA"]').click();await wait(150);
 const area=[...d.querySelectorAll('.mx-area-tile')].find(x=>x.textContent.includes('Algebra'));assert(area,'missing Algebra tile');area.click();await wait(50);
 let card=[...d.querySelectorAll('.mx-card')].find(x=>x.textContent.includes(paper.title));
 if(!card){const shelf=[...d.querySelectorAll('button,.mx-area-tile')].find(x=>x.textContent.includes('Inequalities & Modulus'));assert(shelf,'missing Inequalities shelf');shelf.click();await wait(50);card=[...d.querySelectorAll('.mx-card')].find(x=>x.textContent.includes(paper.title));}
 assert(card,'missing provisional paper');click(card,/Start paper/);await wait(50);
 const cb=d.querySelector('#mx-agree');assert(cb);cb.checked=true;cb.dispatchEvent(new w.Event('change',{bubbles:true}));click(d,/Begin test/);await wait(50);
 const ids=paper.sections.flatMap(s=>s.questionIds);assert.equal(ids.length,25);
 for(let n=0;n<ids.length;n++){
  const q=payload.bank[ids[n]];assert(d.querySelector('.mx-prompt').textContent.includes(q.prompt),`incorrect prompt ${n+1}`);
  if(q.qtype==='mcq'){const options=d.querySelectorAll('.mx-option input');assert.equal(options.length,4);options[q.answer].click();}
  else {const input=d.querySelector('.mx-sa-input');assert(input);input.value=q.answerText;input.dispatchEvent(new w.Event('input',{bubbles:true}));}
  if(n<ids.length-1){click(d,/Save & next/);await wait(10);}
 }
 click(d,/Submit test/);click(d,/Confirm submission/);await wait(50);
 const attempts=JSON.parse(w.localStorage.getItem('orbit.mock.attempts'));assert.equal(attempts[0].correct,25);assert.equal(attempts[0].score,100);
 assert.deepEqual(errors,[]);dom.window.close();console.log('Provisional Inequalities 02 practice: mocked catalog discovery, load, all 25 items, sections, and 100-point scoring passed.');
})().catch(e=>{console.error(e);console.error(errors);dom.window.close();process.exitCode=1});
