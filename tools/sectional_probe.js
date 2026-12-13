/**
 * Practice shelf and Mock -> Sectional regression probe.
 *
 *   node tools/sectional_probe.js [path/to/index.html]
 *
 * Asserts the shape the app now ships: Practice is a grouped shelf of papers and
 * drills, and Mock's Sectional tab offers the three exam
 * sections — QA, VARC, LRDI — with QA split into its two real blocks, short
 * answer and multiple choice. RC is not a section of the paper (it belongs to
 * VARC), so it has no tab of its own.
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs=require('fs');const path=require('path');const {JSDOM}=require('jsdom');
let html=fs.readFileSync(process.argv[2]||path.join(__dirname,'..','index.html'),'utf8');
// Attempts need an account now — a guest may browse but not start a paper —
// so the probe boots as a signed-in user and tests the shelf, not the gate.
// (tools/gate_flow_probe.js covers what a guest is refused.)
const s0=html.indexOf('<script>var supabase=');
const e0=html.indexOf('</script>',s0)+'</script>'.length;
if(s0<0)throw new Error('vendored client block not found');
const fake=`<script>
var supabase={createClient:function(){var s={access_token:'t',refresh_token:'r',
  user:{id:'u1',email:'probe@example.test',user_metadata:{user_name:'probe'},
    app_metadata:{provider:'email',providers:['email']}}};
 return {auth:new Proxy({},{get:function(t,k){
   if(k==='getSession')return async()=>({data:{session:s}});
   if(k==='onAuthStateChange')return()=>({data:{subscription:{unsubscribe:function(){}}}});
   if(k==='getUser')return async()=>({data:{user:s.user},error:null});
   return async()=>({data:{},error:null});}}),
  from:function(){return {select:function(){return this;},eq:function(){return this;},
   order:function(){return this;},limit:function(){return this;},
   maybeSingle:async()=>({data:null,error:null}),upsert:async()=>({error:null}),
   then:function(r){return Promise.resolve({data:[],error:null}).then(r);}};}};
}};
</script>`;
html=html.slice(0,s0)+fake+html.slice(e0);
const dom=new JSDOM(html,{runScripts:'dangerously',url:'https://example.test/',pretendToBeVisual:true,
 beforeParse(w){w.HTMLMediaElement.prototype.play=()=>Promise.resolve();
  w.speechSynthesis={getVoices:()=>[],speak(){},cancel(){}};
  w.SpeechSynthesisUtterance=function(){};
  w.fetch=async()=>({ok:true,status:200,json:async()=>({}),text:async()=>''});}});
const w=dom.window;
w.HTMLDialogElement.prototype.showModal=function(){this.setAttribute('open','');};
w.HTMLDialogElement.prototype.close=function(){this.removeAttribute('open');};
const fail=[];const ok=(n,c,g)=>{console.log((c?'PASS ':'FAIL ')+n+(c?'':'   got: '+JSON.stringify(g)));if(!c)fail.push(n);};
setTimeout(()=>{
 try{
  const d=w.document,$=s=>d.querySelector(s),t=s=>($(s)?$(s).textContent.trim():'<missing>');
  console.log('bank', Object.keys(w.ORBIT_MOCK_DATA.bank).length,
    '| papers', w.ORBIT_MOCK_DATA.papers.length,
    '| topics(sectional)', w.ORBIT_MOCK_DATA.topics.length);

  // ---- Practice card ----
  ok('practice note counts sets', /^\d+ practice sets · \d+ questions$/.test(t('#practice-note')), t('#practice-note'));
  console.log('   practice note:', t('#practice-note'));

  // ---- Practice QA: the area chart -> topic chips -> papers ----
  d.querySelector('[data-mode=practice][data-subject=QA]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const mbody=$('#mock-dialog-body');
  ok('practice opens in the exam-style dialog', /PRACTICE \/ QA/.test(t('#mock-dialog-eyebrow')), t('#mock-dialog-eyebrow'));
  const tiles=[...mbody.querySelectorAll('.mx-area-tile')];
  const areas=tiles.map(x=>x.querySelector('.mx-area-tile-name').textContent.trim());
  console.log('   QA areas:', areas);
  // Six areas. The DI shelf is NOT one of them: data interpretation is an LRDI
  // topic, so those papers are filed under LRDI where a student looks for them.
  // Topic Mocks is also not one: the previous-year topic sets moved to
  // Mock -> Previous Year -> Topic Wise, where they are asked for.
  ok('QA shows its five topic areas plus Sectional Mocks', tiles.length===6, areas);
  ok('Topic Mocks is not on the practice shelf', !areas.includes('Topic Mocks'), areas);
  ok('areas are the named ones',
     ['Arithmetic','Algebra','Geometry','Number System','Modern Maths'].every(a=>areas.includes(a)), areas);
  ok('QA carries no DI shelf', !areas.some(a=>/Data Interpretation/i.test(a)), areas);
  ok('each tile states its topic count',
     tiles.every(x=>/\d+ topics?/.test(x.textContent)), tiles[0].textContent.slice(0,60));
  // The SA sectionals must NOT be on the practice shelf (request: keep them out).
  ok('SA sectionals are not in practice', !/SA Sectional/i.test(mbody.textContent));

  // Open Arithmetic and check the topic chips.
  const arith=tiles.find(x=>/Arithmetic/.test(x.textContent));
  arith.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const chips=[...mbody.querySelectorAll('.mx-topic-chips .mx-filter')];
  console.log('   Arithmetic topics:', chips.map(c=>c.textContent));
  ok('Arithmetic lists its topics as chips', chips.length>=6, String(chips.length));
  ok('topic chips name real subtopics',
     chips.some(c=>/Profit & Loss/.test(c.textContent)) && chips.some(c=>/Time & Work/.test(c.textContent)),
     chips.map(c=>c.textContent).join(' | '));
  ok('the All chip opens the whole area', mbody.querySelectorAll('.mx-pc-card').length===17,
     String(mbody.querySelectorAll('.mx-pc-card').length));
  const profitChip=chips.find(c=>/^Profit & Loss/.test(c.textContent));
  profitChip.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('one topic is expanded at a time', mbody.querySelectorAll('.mx-pc-card').length===2,
     String(mbody.querySelectorAll('.mx-pc-card').length));

  // A different chip swaps the papers.
  const plChip=chips.find(c=>/Profit & Loss/.test(c.textContent));
  plChip.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const shown=[...mbody.querySelectorAll('.mx-pc-title')].map(x=>x.textContent);
  console.log('   Profit & Loss papers:', shown);
  ok('clicking a chip shows only that topic', shown.length===2 && shown.every(t=>/Profit & Loss/.test(t)), shown);

  // Start a paper: it must open the exam shell, not the old inline runner.
  const startPractice=[...mbody.querySelectorAll('.mx-pc-card button')].find(b=>/Start paper/i.test(b.textContent));
  ok('paper card has a start button', !!startPractice);
  startPractice.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('practice reaches the instructions screen', /INSTRUCTIONS/i.test(t('#mock-dialog-eyebrow')), t('#mock-dialog-eyebrow'));
  const agree=$('#mx-agree'); agree.checked=true; agree.dispatchEvent(new w.Event('change',{bubbles:true}));
  const begin=[...mbody.querySelectorAll('button')].find(x=>/Begin test/i.test(x.textContent));
  begin.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('practice runs in the exam shell', !!$('.mx-exam'));
  ok('practice question palette is present', $('.mx-palette-item')!==null, String(d.querySelectorAll('.mx-palette-item').length));
  const acts=[...d.querySelectorAll('.mx-actions button')].map(b=>b.textContent);
  console.log('   action bar:', acts);
  ok('mark for review offered', acts.some(x=>/Mark for review/i.test(x)), acts.join(' | '));
  ok('save and next offered', acts.some(x=>/Save & next/i.test(x)), acts.join(' | '));
  ok('clear response offered', acts.some(x=>/Clear response/i.test(x)), acts.join(' | '));
  ok('a timer is running', /\d\d:\d\d/.test(t('#mx-total-timer')), t('#mx-total-timer'));
  ok('no candidate name in the practice exam', !/Rajat|Orbit Candidate/i.test($('.mx-exam').textContent));

  // VARC + LRDI use the same chart.
  d.querySelector('[data-mode=practice][data-subject=VARC]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const varcTiles=[...$('#mock-dialog-body').querySelectorAll('.mx-area-tile')];
  const varcAreas=varcTiles.map(x=>x.querySelector('.mx-area-tile-name').textContent.trim());
  // Six areas: the four topic groups plus two sectional shelves. The papers are
  // split by difficulty — exam-standard and starter — because they are different
  // products and a student should be able to choose rather than discover halfway
  // through that a paper was a warm-up. The Sectional tab reads the same sets
  // through the same ids.
  // Eight areas now. The 12-question RC exam block shelf replaced the old
  // Reading comprehension shelf, which was retired: 22 questions on passages of
  // 215-278 words is not a smaller version of a two-passage block at ~500 words,
  // it is a different and easier exercise, and offering it as the same thing
  // calibrated students against the wrong standard. Advanced RC is a second,
  // deliberately different RC product (two passages of six, pitched harder) and sits beneath it.
  // Nine areas. The Fill in the Blanks shelf is a third product on the same
  // analysis as the RC shelves: the paper's blank items are decided by a signal
  // in the sentence rather than by which word sounds appropriate, so they are
  // drilled as their own shelf instead of being folded into Vocabulary.
  // Ten areas. Cloze Passages is the passage-level version of the same skill:
  // three gaps inside one ~100-word passage, where a later word can decide an
  // earlier gap. That is not testable on a single sentence, so it is its own
  // shelf rather than more items on the blank shelf.
  // Eleven areas. Para Jumbles (typed) is the eleven-set shelf of the 2026
  // type-in items, which the paper places among the standalone verbal blocks;
  // it is its own shelf because the answer is a typed ORDER, not an option.
  // Twelve areas. Critical Reasoning (exam sets) is ten sets of twenty at
  // +4/-1: the argument work the paper spreads across the verbal section, but
  // drilled as its own product because twenty arguments in one sitting is a
  // different exercise from a mixed paper.
  ok('VARC shows three topic areas plus ten shelves', varcTiles.length===13, varcAreas);
  ok('the RC block shelf is first, Advanced RC second, the rest after',
     varcAreas[0]==='Reading Comprehension \u2014 12-Question Exam Blocks' &&
     varcAreas[1]==='Advanced RC' &&
     ['Grammar & usage','Vocabulary & idioms','Verbal logic',
      'IPMAT Indore VARC \u2014 Exam Standard','VARC Easy Practice \u2014 Warm-up',
      'VARC Sectionals \u2014 Starter','Cloze Passages',
      'Fill in the Blanks','Para Jumbles (typed)',
      'Critical Reasoning (exam sets)',
      'IPMAT Indore VARC \u2014 2025\u201326 pattern'].every(a=>varcAreas.includes(a)),
     varcAreas);
  ok('the retired Reading comprehension shelf is gone', !varcAreas.includes('Reading comprehension'), varcAreas);
  ok('VARC topic areas are the named ones',
     ['Grammar & usage','Vocabulary & idioms','Verbal logic'].every(a=>varcAreas.includes(a)),
     varcAreas);
  ok('VARC sectionals have their own areas',
     varcAreas.includes('IPMAT Indore VARC \u2014 Exam Standard') &&
     varcAreas.includes('VARC Easy Practice \u2014 Warm-up') &&
     varcAreas.includes('VARC Sectionals \u2014 Starter'),
     varcAreas);
  d.querySelector('[data-mode=practice][data-subject=LRDI]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  // Five now: the three LRDI topic areas, the DI sectional shelf, and the
  // 25-question LR sectional shelf. Asserting a count alone would have hidden
  // which shelf was missing, so name them.
  const lrdiAreas=[...$('#mock-dialog-body').querySelectorAll('.mx-area-tile')]
    .map(x=>x.querySelector('.mx-area-tile-name').textContent.trim());
  console.log('   LRDI areas:', lrdiAreas);
  // The shelf count grew every time a topic shelf was added, so asserting the
  // number meant this probe had to be edited by whoever added content -- and the
  // last time it was not, CI failed on a shelf that was working perfectly. The
  // list that matters is the named one: the three topic areas, the two DI
  // shelves, the LR sectionals, and one shelf per Practice -> LRDI topic.
  const TOPIC_SHELVES = ['Calendar', 'Clock', 'Blood Relations', 'Directions',
    'Ranking & Sequence', 'Coding\u2013Decoding', 'Dice & Cubes',
    'Matrix / Attribute', 'Seating Arrangement'];
  ok('LRDI shows every shelf it is meant to show',
     lrdiAreas.length === 6 + TOPIC_SHELVES.length, lrdiAreas);
  TOPIC_SHELVES.forEach(t => ok('LRDI carries the ' + t + ' topic shelf',
    lrdiAreas.some(a => a.indexOf(t + ' \u2014 2 sets of 25') === 0), lrdiAreas));
  ok('LRDI keeps its three topic areas',
     ['Data interpretation','Arrangements & ranking','Logical reasoning'].every(a=>lrdiAreas.includes(a)),
     lrdiAreas);
  ok('LRDI carries the 18-question DI shelf',
     lrdiAreas.some(a=>/Data Interpretation .{0,3} 18-Question Sets/.test(a)), lrdiAreas);
  ok('LRDI carries the 6-question DI drills',
     lrdiAreas.some(a=>/Data Interpretation .{0,3} 6-Question Drills/.test(a)), lrdiAreas);
  ok('LRDI carries the 25-question LR sectional shelf',
     lrdiAreas.some(a=>/Logical Reasoning .{0,3} 25-Question Sectional Sets/.test(a)), lrdiAreas);
  ok('the withdrawn 12-question DI shelf is gone',
     !lrdiAreas.some(a=>/12-Question/.test(a)), lrdiAreas);

  // ---- Mock Sectional ----
  $('#content-dialog').close();
  // The card's three rows replaced the single option, so the sectional summary
  // is the shelf's own header rather than a #mock-description line.
  $('#tab-section').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const sectionSummary = t('#mock-dialog-title') + ' ' + t('#mock-dialog-eyebrow');
  console.log('   sectional header:', sectionSummary, '| note:', t('#mock-note'));
  ok('sectional shelf opens', /Sectional/i.test(sectionSummary), sectionSummary);
  // \bRC\b, not /RC/: "VARC" contains those two letters.
  ok('RC is not offered as a section', !/\bRC\b/.test(sectionSummary), sectionSummary);
  // The Sectional row already opened the shelf above; clicking #mock-option now
  // would jump to Full Length and lose it.
  const mockBody=$('#mock-dialog-body');
  const tabs=[...mockBody.querySelectorAll('.mx-stream-tab')].map(b=>b.textContent.trim());
  console.log('   section tabs:', tabs);
  ok('3 section tabs', tabs.length===3, tabs);
  ok('tabs are QA/VARC/LRDI', /QA/.test(tabs[0])&&/VARC/.test(tabs[1])&&/LRDI/.test(tabs[2]), tabs);
  // QA is examined in two blocks; the MCQ block is where the six 30-question
  // sectionals live, and it has to be reachable from this tab.
  const blocks=[...mockBody.querySelectorAll('.mx-block-tab')].map(b=>b.textContent.trim());
  ok('QA offers its two blocks', blocks.length===2, blocks);
  ok('blocks are short answer and MCQ', /SA/.test(blocks[0])&&/MCQ/.test(blocks[1]), blocks);
  // QA now has real papers, so it renders the intro card plus one card per paper.
  ok('section card rendered', mockBody.querySelectorAll('.mx-card-section').length===1);
  const cardText=mockBody.querySelector('.mx-card-section').textContent.replace(/\s+/g,' ');
  console.log('   card:', cardText.slice(0,150));
  ok('card announces the SA block', /short-answer block/i.test(cardText), cardText.slice(0,150));
  // Switching to MCQ must show exactly the published sectional papers, and they
  // must be startable from here — this is the regression that shipped in PR #40.
  const mcqTab=[...mockBody.querySelectorAll('.mx-block-tab')].find(b=>/MCQ/.test(b.textContent));
  mcqTab.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  // `0\d` only ever matched papers 01-09; paper 10 has no leading zero.
  const mcqCards=[...mockBody.querySelectorAll('.mx-card')].filter(c=>/Sectional QA \d\d/.test(c.textContent));
  const publishedMCQ = (w.ORBIT_MOCK_DATA.practice || [])
    .find(p => p.stream === 'QA').groups
    .find(g => g.group === 'Sectional Mocks').items.length;
  ok('the MCQ block lists every sectional', mcqCards.length === publishedMCQ,
     `${mcqCards.length} cards vs ${publishedMCQ} published`);
  ok('each MCQ card offers Start paper',
     mcqCards.length>0 && mcqCards.every(c=>[...c.querySelectorAll('button')].some(b=>/Start paper/.test(b.textContent))));
  ok('MCQ cards are 30 questions at 40 minutes',
     mcqCards.every(c=>/30 questions/.test(c.textContent)&&/40 min/.test(c.textContent)));
  // back to SA for the rest of the probe
  [...mockBody.querySelectorAll('.mx-block-tab')].find(b=>/SA/.test(b.textContent))
    .dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const papers=[...mockBody.querySelectorAll('.mx-card')].filter(c=>/SA SECTIONAL|SA Sectional/i.test(c.textContent));
  // Counted against the published data, not against a number written here.
  // These assertions used to hardcode eight and went red the moment a ninth
  // sectional existed, which is a fact about the content, not about the UI.
  const publishedSA = (w.ORBIT_MOCK_DATA.topics || []).filter(t => t && t.kind === 'sectional'
    && t.subject === 'QA'
    && (t.sections || []).some(sec => String(sec.qtype).toLowerCase() === 'sa')).length;
  ok('every SA sectional listed', papers.length === publishedSA,
     `${papers.length} cards vs ${publishedSA} published`);
  // Papers 01-06 carry the flat three-per-family blueprint; 07 onwards carry
  // the mix measured off the real short-answer block instead, so the card check
  // accepts either rather than demanding one shape of all of them.
  const flat = papers.filter(c=>/Number System 3/.test(c.textContent));
  const measured = papers.filter(c=>/Number System 1/.test(c.textContent));
  ok('the flat-blueprint papers still say so', flat.length === publishedSA - measured.length,
     String(flat.length));
  // Every measured paper holds one number-system question and five algebra, and
  // its card has to say so -- it used to print the flat line for all of them.
  ok('the measured papers say what their mix is', measured.length >= 2,
     String(measured.length));
  ok('no card claims three number-system questions it does not hold',
     !/Number System 3.*Arithmetic 3/.test(measured.map(c=>c.textContent).join(' ')));
  ok('paper cards say no negative marking',
     papers.every(c=>/no negative/i.test(c.textContent)));

  // Starting one reaches the instructions screen with the 15-question table.
  const startBtn=[...papers[0].querySelectorAll('button')].find(b=>/Start paper/i.test(b.textContent));
  ok('paper has a start button', !!startBtn);
  startBtn.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('instructions shown', /INSTRUCTIONS/i.test(t('#mock-dialog-eyebrow')), t('#mock-dialog-eyebrow'));
  const rows=[...mbody.querySelectorAll('.mx-table tbody tr')];
  ok('instructions list one SA section', rows.length===1, String(rows.length));
  ok('section is 15 short answers', /15/.test(rows[0].textContent)&&/Short answer/i.test(rows[0].textContent), rows[0].textContent);
  ok('section is worth 60 marks', /60/.test(rows[0].textContent), rows[0].textContent);

  console.log('\n'+(fail.length?'FAILURES: '+fail.join(', '):'ALL CHECKS PASSED'));
  process.exit(fail.length?1:0);
 }catch(e){console.log('ERROR',e.stack);process.exit(1);}
},700);
