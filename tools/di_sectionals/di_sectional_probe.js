/**
 * DI sectional probe: the six 12-question data-interpretation sets.
 *
 *   node tools/di_sectionals/di_sectional_probe.js [path/to/index.html]
 *
 * Locks the shape the student asked for: six sets of twelve, each set being
 * TWO data sets -- the first carrying all six short-answer items and the second
 * all six multiple-choice items -- at 19 minutes, on the Practice -> LRDI shelf.
 * Also locks the two routes a student uses to reach them: the LRDI area tile on
 * the Practice shelf, and the DI block of Mock -> Sectional -> LRDI. The DI
 * block once did not exist there, which is the bug that made the papers look
 * missing even though they were registered all along.
 * Also checks that the exam shell really opens a number pad on question 1 and
 * four options on question 7, because that per-question split is the thing a
 * single-qtype collapse would silently destroy.
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const {JSDOM}=require('jsdom');const fs=require('fs');
const path=process.argv[2]||'index.html';
let html=fs.readFileSync(path,'utf8');
const s0=html.indexOf('<script>var supabase=');const e0=html.indexOf('</script>',s0)+9;
const fake=`<script>var supabase={createClient:function(){var s={access_token:'t',refresh_token:'r',user:{id:'u1',email:'p@e.test',user_metadata:{user_name:'p'},app_metadata:{provider:'email',providers:['email']}}};return {auth:new Proxy({},{get:function(t,k){if(k==='getSession')return async()=>({data:{session:s}});if(k==='onAuthStateChange')return()=>({data:{subscription:{unsubscribe:function(){}}}});if(k==='getUser')return async()=>({data:{user:s.user},error:null});return async()=>({data:{},error:null});}}),from:function(){return {select:function(){return this;},eq:function(){return this;},order:function(){return this;},limit:function(){return this;},maybeSingle:async()=>({data:null,error:null}),upsert:async()=>({error:null}),then:function(r){return Promise.resolve({data:[],error:null}).then(r);}};}};}};</script>`;
html=html.slice(0,s0)+fake+html.slice(e0);
const dom=new JSDOM(html,{runScripts:'dangerously',url:'https://e.test/',pretendToBeVisual:true,
 beforeParse(w){w.HTMLMediaElement.prototype.play=()=>Promise.resolve();
  w.speechSynthesis={getVoices:()=>[],speak(){},cancel(){}};w.SpeechSynthesisUtterance=function(){};
  w.fetch=async()=>({ok:true,status:200,json:async()=>({}),text:async()=>''});}});
const w=dom.window;
w.HTMLDialogElement.prototype.showModal=function(){this.setAttribute('open','');};
w.HTMLDialogElement.prototype.close=function(){this.removeAttribute('open');};
const fail=[];const ok=(n,c,g)=>{console.log((c?'PASS ':'FAIL ')+n+(c?'':'   got: '+JSON.stringify(g)));if(!c)fail.push(n);};
setTimeout(()=>{
 try{
  const d=w.document,$=s=>d.querySelector(s),t=s=>($(s)?$(s).textContent.trim():'<missing>');
  const D=w.ORBIT_MOCK_DATA;
  ok('DI module registered', w.ORBIT_DI_SECTIONALS && w.ORBIT_DI_SECTIONALS.sets===6 &&
      w.ORBIT_DI_SECTIONALS.questions===72, w.ORBIT_DI_SECTIONALS);
  const lrdi=D.practice.find(p=>p.stream==='LRDI');
  const shelf=lrdi.groups.find(g=>/^Data Interpretation/.test(g.group));
  ok('shelf exists on LRDI practice', !!shelf, lrdi.groups.map(g=>g.group));
  ok('shelf holds six sets', shelf.items.length===6, shelf.items.length);
  ok('each set is 12 questions at 19 minutes',
     shelf.items.every(i=>i.questionCount===12 && i.durationMin===19),
     shelf.items.map(i=>i.questionCount+'/'+i.durationMin));
  ok('each set is 6 SA then 6 MCQ',
     shelf.items.every(i=>i.sections.length===2 &&
        i.sections[0].qtype==='sa' && i.sections[0].questionIds.length===6 &&
        i.sections[1].qtype==='mcq' && i.sections[1].questionIds.length===6),
     shelf.items.map(i=>i.sections.map(s=>s.qtype+':'+s.questionIds.length)));
  // every declared id resolves with the matching qtype
  let bad=[];
  shelf.items.forEach(set=>set.sections.forEach(sec=>sec.questionIds.forEach(id=>{
    const q=D.bank[id];
    if(!q) bad.push(id+':missing');
    else if(q.qtype!==sec.qtype) bad.push(id+':'+q.qtype+'!='+sec.qtype);
  })));
  ok('all 72 ids resolve with matching qtype', bad.length===0, bad.slice(0,5));

  // ---- open Practice -> LRDI and find the shelf
  d.querySelector('[data-mode=practice][data-subject=LRDI]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const mbody=$('#mock-dialog-body');
  const tiles=[...mbody.querySelectorAll('.mx-area-tile')];
  const areas=tiles.map(x=>x.querySelector('.mx-area-tile-name').textContent.trim());
  console.log('   LRDI areas:',areas);
  ok('the DI shelf appears as an LRDI area', areas.some(a=>/^Data Interpretation/.test(a)), areas);
  const diTile=tiles.find(x=>/^Data Interpretation/.test(x.querySelector('.mx-area-tile-name').textContent));
  diTile.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const cards=[...mbody.querySelectorAll('.mx-pc-card')];
  ok('shelf shows six paper cards', cards.length===6, cards.length);
  const titles=[...mbody.querySelectorAll('.mx-pc-title')].map(x=>x.textContent);
  console.log('   papers:',titles);
  ok('cards say 12q and 19m', /12q · 19m/.test(mbody.textContent),
     (mbody.textContent.match(/\d+q · \d+m/g)||[]).slice(0,3));

  // ---- start a set and check the instructions screen renders both blocks
  const start=[...mbody.querySelectorAll('.mx-pc-card button')].find(b=>/Start paper/i.test(b.textContent));
  start.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('reaches the instructions screen', /INSTRUCTIONS/i.test(t('#mock-dialog-eyebrow')), t('#mock-dialog-eyebrow'));
  const bodyTxt=$('#mock-dialog-body').textContent;
  console.log('   instructions text:', bodyTxt.replace(/\s+/g,' ').slice(0,420));
  ok('instructions show a short-answer block', /Short answer/i.test(bodyTxt), 'no SA text');
  ok('instructions show a multiple-choice block', /Multiple Choice|MCQ/i.test(bodyTxt), 'no MCQ text');
  ok('the paper is NOT described as short-answer only',
     !/Mixed \(MCQ \+ Short Answer\)/.test(bodyTxt) || /Multiple Choice/.test(bodyTxt));

  const agree=$('#mx-agree'); agree.checked=true; agree.dispatchEvent(new w.Event('change',{bubbles:true}));
  const begin=[...$('#mock-dialog-body').querySelectorAll('button')].find(x=>/Begin test/i.test(x.textContent));
  begin.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('exam shell opens', !!$('.mx-exam'));
  // The palette is per section -- six items per block, as in the real exam.
  ok('palette shows the six SA questions', d.querySelectorAll('.mx-palette-item').length===6,
     d.querySelectorAll('.mx-palette-item').length);
  ok('a number pad is on screen for the first (SA) question', !!$('.mx-numpad'), 'no pad');
  ok('the section pill reads SA', /SA/.test(t('.mx-sec-pill')), t('.mx-sec-pill'));
  ok('the SA half offers no options', d.querySelectorAll('.mx-option').length===0,
     d.querySelectorAll('.mx-option').length);

  // Advance through the SA block with Save & next until the section flips.
  const clickNext=()=>{
    const b=[...d.querySelectorAll('.mx-actions button')].find(x=>/Save & next/i.test(x.textContent));
    if(b) b.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  };
  for(let i=0;i<6;i++) clickNext();
  ok('after the sixth SA question the paper moves to the MCQ block',
     /MCQ/.test(t('.mx-sec-pill')), t('.mx-sec-pill'));
  ok('the MCQ block shows four options', d.querySelectorAll('.mx-option').length===4,
     d.querySelectorAll('.mx-option').length);
  ok('the MCQ block shows no number pad', !$('.mx-numpad'), 'pad still present');
  ok('the MCQ palette is six questions', d.querySelectorAll('.mx-palette-item').length===6,
     d.querySelectorAll('.mx-palette-item').length);

  // The multiple-choice item must be graded as an MCQ: the result screen counts it
  // in the negative-marking pool and the SA items carry no penalty.
  const bank=w.ORBIT_MOCK_DATA.bank;
  const set=w.ORBIT_MOCK_DATA.practice.find(p=>p.stream==='LRDI')
    .groups.find(g=>/^Data Interpretation/.test(g.group)).items[0];
  ok('the six typed keys are plain numbers',
     set.sections[0].questionIds.every(id=>/^-?\d+(\.\d+)?$/.test(String(bank[id].answerText||'').trim())),
     set.sections[0].questionIds.map(id=>bank[id].answerText));
  ok('the six choice keys are valid option indexes',
     set.sections[1].questionIds.every(id=>{
        const q=bank[id];
        return q.options && q.options.length===4 && Number.isInteger(q.answer) && q.answer>=0 && q.answer<4;
     }),
     set.sections[1].questionIds.map(id=>[bank[id].answer, (bank[id].options||[]).length]));

  // ---- the Sectional tab must also list them, under LRDI -> DI
  // These are sectionals, so Mock -> Sectional -> LRDI -> DI has to show them.
  // They are 12 questions, under the tab's 25-question floor, so they would be
  // dropped without the shortSectional opt-in.
  try{d.querySelector('#mock-dialog').close();}catch(e){}
  d.querySelector('#tab-section').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  d.querySelector('#mock-option').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const lrdiTab=[...d.querySelectorAll('.mx-stream-tab')].find(b=>b.textContent.trim().startsWith('LRDI'));
  ok('the sectional tab offers an LRDI section', !!lrdiTab, [...d.querySelectorAll('.mx-stream-tab')].map(b=>b.textContent.trim()));
  lrdiTab.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const blockNames=[...d.querySelectorAll('.mx-block-tab')].map(b=>b.textContent.trim());
  ok('LRDI offers a DI block', blockNames.some(n=>/^DI ·/.test(n)), blockNames);
  const diBlock=[...d.querySelectorAll('.mx-block-tab')].find(b=>/^DI ·/.test(b.textContent.trim()));
  diBlock.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const secCards=[...$('#mock-dialog-body').querySelectorAll('.mx-card')]
    .filter(c=>!/mx-card-section/.test(c.className));
  ok('the DI block lists the six papers', secCards.length===6, secCards.length);
  ok('the DI block lists nothing else',
     secCards.every(c=>/DI Sectional/.test(c.textContent)),
     secCards.map(c=>c.textContent.slice(0,40)));

  console.log('\n'+(fail.length?'FAILURES: '+fail.join(', '):'ALL CHECKS PASSED'));
  process.exit(fail.length?1:0);
 }catch(e){console.log('ERROR',e && e.stack || e);process.exit(1);}
},1500);
