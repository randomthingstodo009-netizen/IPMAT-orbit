/**
 * Practice shelf and Mock -> Sectional regression probe.
 *
 *   node tools/sectional_probe.js [path/to/index.html]
 *
 * Asserts the shape the app now ships: Practice is a grouped shelf of 80 sets
 * (59 sectional papers + 11 drills), and Mock's Sectional tab offers four exam
 * sections as cards that point at Practice.
 *
 * Requires jsdom:  npm i --no-save jsdom   (dev-only, not needed to run the app)
 */
const fs=require('fs');const path=require('path');const {JSDOM}=require('jsdom');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'..','index.html'),'utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',url:'https://example.test/',pretendToBeVisual:true});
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

  // ---- Practice QA: grouped ----
  d.querySelector('[data-mode=practice][data-subject=QA]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const body=$('#content-dialog-body');
  const heads=[...body.querySelectorAll('.practice-group-head h3')].map(h=>h.textContent.trim());
  console.log('   QA groups:', heads);
  ok('QA shows 6 groups (5 areas + SA sectionals)', heads.length===6, heads);
  ok('groups are the named areas', ['Arithmetic','Algebra','Geometry','Number System','Modern Maths'].every(a=>heads.includes(a)), heads);
  ok('SA sectionals group is present', heads.includes('SA sectionals'), heads);
  const cards=[...body.querySelectorAll('.practice-set')];
  console.log('   QA set cards:', cards.length);
  ok('QA has 69 set cards', cards.length===69, cards.length);
  // The six SA sectionals must be reachable from the Practice shelf too.
  const saCards=cards.filter(c=>/SA Sectional/i.test(c.textContent));
  ok('six SA sectional cards on the shelf', saCards.length===6, String(saCards.length));
  ok('sectional cards labelled', body.textContent.includes('Sectional'));
  // the twelve new topic sets must behave exactly like the older ones
  const newCard = [...body.querySelectorAll('.practice-set')]
    .find(c => (c.textContent || '').includes('Permutations'));
  ok('new Modern Maths card present', !!newCard);
  if (newCard) {
    newCard.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const ctr = t('.content-counter');
    ok('new set runs 25 questions', /of 25$/.test(ctr), ctr);
    const opts = [...$('#content-dialog-body').querySelectorAll('.question-options button, .question-options label')];
    ok('new set renders four options', opts.length === 4, opts.length);
    const txt = $('#content-dialog-body').textContent;
    ok('new set shows a real prompt', txt.length > 120, txt.length);
    // grade the first question: the correct option must light up as correct
    const set = w.ORBIT_MOCK_DATA.practice.find(p => p.id === 'practice-QA')
      .groups.flatMap(g => g.items).find(x => (x.title || '').includes('Permutations'));
    const first = w.ORBIT_MOCK_DATA.bank[set.sections[0].questionIds[0]];
    const correctBtn = opts[first.answer];
    correctBtn.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    const check = [...$('#content-dialog-body').querySelectorAll('button')]
      .find(b => /Check answer/i.test(b.textContent));
    if (check) check.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    ok('new set grades the keyed answer as correct',
       /that.s right|correct/i.test(t('#content-dialog-body .answer-feedback')),
       t('#content-dialog-body .answer-feedback').slice(0, 120));

    const backNew = [...$('#content-dialog-body').querySelectorAll('button')]
      .find(b => /All QA practice/.test(b.textContent));
    if (backNew) backNew.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  }
  ok('drill cards labelled', body.textContent.includes('Drill'));

  // open a sectional set (the 30-question MCQ+SA papers, not the new SA block)
  const secCard=[...body.querySelectorAll('.practice-set')]
    .find(c=>/Sectional/.test(c.textContent) && !/SA Sectional/i.test(c.textContent));
  console.log('   opening:', secCard.querySelector('.practice-set-title').textContent);
  secCard.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('runner opened', !!$('#content-dialog-body .question-options'));
  console.log('   counter:', t('.content-counter'));
  ok('30-question sectional', /of 30$/.test(t('.content-counter')), t('.content-counter'));
  ok('eyebrow shows area', /PRACTICE \/ QA \//.test(t('#content-dialog-eyebrow')), t('#content-dialog-eyebrow'));
  const back=[...$('#content-dialog-body').querySelectorAll('button')].find(b=>/All QA practice/.test(b.textContent));
  ok('back link present', !!back);
  back.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  // 63 topic drills + the 6 new SA sectionals, which sit in their own group.
  ok('back returns to shelf', $('#content-dialog-body').querySelectorAll('.practice-set').length===69,
     $('#content-dialog-body').querySelectorAll('.practice-set').length);
  ok('shelf has the SA sectional group',
     [...$('#content-dialog-body').querySelectorAll('.practice-group-head h3')]
       .some(h => /SA sectionals/i.test(h.textContent)),
     [...$('#content-dialog-body').querySelectorAll('.practice-group-head h3')].map(h=>h.textContent));

  // VARC + LRDI still work
  d.querySelector('[data-mode=practice][data-subject=VARC]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('VARC shelf has 10 sets', $('#content-dialog-body').querySelectorAll('.practice-set').length===10,
     $('#content-dialog-body').querySelectorAll('.practice-set').length);
  d.querySelector('[data-mode=practice][data-subject=LRDI]').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  ok('LRDI shelf has 7 sets', $('#content-dialog-body').querySelectorAll('.practice-set').length===7,
     $('#content-dialog-body').querySelectorAll('.practice-set').length);

  // ---- Mock Sectional ----
  $('#content-dialog').close();
  $('#tab-section').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  console.log('   mock desc:', t('#mock-description'), '| note:', t('#mock-note'));
  ok('sectional desc lists sections', /QA · VARC · RC · LRDI/.test(t('#mock-description')), t('#mock-description'));
  $('#mock-option').dispatchEvent(new w.MouseEvent('click',{bubbles:true}));
  const mbody=$('#mock-dialog-body');
  const tabs=[...mbody.querySelectorAll('.mx-stream-tab')].map(b=>b.textContent.trim());
  console.log('   section tabs:', tabs);
  ok('4 section tabs', tabs.length===4, tabs);
  ok('tabs are QA/VARC/RC/LRDI', /QA/.test(tabs[0])&&/VARC/.test(tabs[1])&&/RC/.test(tabs[2])&&/LRDI/.test(tabs[3]), tabs);
  // QA now has real papers, so it renders the intro card plus one card per paper.
  ok('section card rendered', mbody.querySelectorAll('.mx-card-section').length===1);
  const cardText=mbody.querySelector('.mx-card-section').textContent.replace(/\s+/g,' ');
  console.log('   card:', cardText.slice(0,150));
  ok('card announces the SA block', /short-answer block/i.test(cardText), cardText.slice(0,150));
  const papers=[...mbody.querySelectorAll('.mx-card')].filter(c=>/SA SECTIONAL|SA Sectional/i.test(c.textContent));
  ok('six SA sectionals listed', papers.length===6, String(papers.length));
  ok('each paper card shows the fixed mix',
     papers.every(c=>/Number System 3.*Algebra 3.*Geometry 3.*Arithmetic 3.*Modern Maths 3/.test(c.textContent)));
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
