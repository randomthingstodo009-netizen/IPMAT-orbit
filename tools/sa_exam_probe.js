/*
 * Probe for the short-answer exam interface.
 *
 * Asserts what the user asked for: the eight SA sectionals open in the real exam
 * shell, answers go in on an on-screen number pad, there is no candidate name
 * anywhere, and scoring follows the Indore SA rules (+4, no negative marking).
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

/* Attempts need an account now (a guest may browse but start nothing), so these
   probes boot signed in. The session has to exist before the app reads it, which
   means replacing the vendored client in the HTML text rather than patching the
   window afterwards. */
const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: s } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
function withSession(source) {
  const s0 = source.indexOf('<script>var supabase=');
  const e0 = source.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  return source.slice(0, s0) + SIGNED_IN + source.slice(e0);
}
html = withSession(html);

const fail = [];
function ok(name, cond, detail) {
  if (cond) console.log('PASS', name, detail !== undefined ? `(${detail})` : '');
  else { console.log('FAIL', name, detail !== undefined ? `(${detail})` : ''); fail.push(name); }
}

// jsdom has no dialog API or media playback. Starting a paper needs an account
// now, and the app opens a dialog during boot, so both are stubbed here.
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
  beforeParse(win) {
    win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    win.HTMLDialogElement.prototype.close = function () { this.open = false; };
    win.HTMLMediaElement.prototype.play = () => Promise.resolve();
    win.scrollTo = () => {};
    win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    win.SpeechSynthesisUtterance = function () {};
    win.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  },
});
const w = dom.window;
const d = w.document;
const $ = (s) => d.querySelector(s);
const $$ = (s) => [...d.querySelectorAll(s)];
const t = (s) => ($(s) ? $(s).textContent.trim() : '<missing>');
const click = (el) => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

setTimeout(() => {
  try {
    // ---- 1. the bank really carries the six papers -----------------------
    const DATA = w.ORBIT_MOCK_DATA;
    const sa = (DATA.topics || []).filter(p => p.id.startsWith('indore-sa-'));
    // A floor, not an equality: the shelf grows as papers are added, and what
    // this probe is for is that the SA shape holds for whatever is published.
    // Pinning the exact count made it fail on content changes instead of on
    // regressions.
    ok('the SA sectionals are all present in the data', sa.length >= 8, String(sa.length));
    ok('every SA sectional is 15 questions', sa.every(p => p.questionCount === 15 && p.sections[0].count === 15));
    ok('every SA answer is a plain positive integer', sa.every(p =>
      p.sections[0].questionIds.every(id => /^[1-9]\d*$/.test(DATA.bank[id].answerText))));
    ok('SA items are all qtype sa', sa.every(p =>
      p.sections[0].questionIds.every(id => DATA.bank[id].qtype === 'sa')));
    ok('SA scoring is +4 with no negative', sa.every(p => p.correct === 4 && p.negative === 0));
    ok('45-minute papers', sa.every(p => p.durationMin === 45));

    // ---- 2. no candidate name anywhere -----------------------------------
    const all = d.body.textContent;
    ok('no "Rajat Agrawal" in the page', !/Rajat\s+Agrawal/i.test(all));
    ok('no "Orbit Candidate" in the page', !/Orbit\s+Candidate/i.test(all));
    ok('no candidate-name block in the runner', $$('.mx-candidate-card').length === 0);

    // ---- 3. open the Sectional tab and start a paper ---------------------
    // The Sectional row opens the sectional shelf on its own click.
    click($('#tab-section'));
    const mbody = $('#mock-dialog-body');
    const cards = [...mbody.querySelectorAll('.mx-card')].filter(c => /SA Sectional/i.test(c.textContent));
    ok('sectional tab lists every SA paper', cards.length === sa.length,
       `${cards.length} cards vs ${sa.length} in the data`);

    const start = [...cards[0].querySelectorAll('button')].find(b => /Start paper/i.test(b.textContent));
    click(start);
    ok('instructions rendered', /INSTRUCTIONS/i.test(t('#mock-dialog-eyebrow')));

    // Agree and begin.
    const cb = $('#mx-agree');
    cb.checked = true;
    cb.dispatchEvent(new w.Event('change', { bubbles: true }));
    const begin = [...mbody.querySelectorAll('button')].find(b => /Begin test/i.test(b.textContent));
    ok('begin button enabled after agreeing', begin && !begin.disabled);
    click(begin);

    // ---- 4. the exam shell ----------------------------------------------
    ok('exam shell entered', !!$('.mx-exam'));
    ok('no candidate card in the exam shell', $$('.mx-candidate-card').length === 0);
    ok('sidebar has no name text', !/Rajat|Orbit Candidate/i.test($('.mx-exam-side').textContent));
    ok('question bar shows the item', /Question 1 of 15/.test(t('.mx-question-bar')), t('.mx-question-bar'));
    ok('marks badge says no negative', /no negative/i.test(t('.mx-question-bar')), t('.mx-question-bar'));
    ok('palette has 15 items', $$('.mx-palette-item').length === 15, String($$('.mx-palette-item').length));
    ok('section tab is labelled SA', /SA/.test(t('.mx-section-tab')), t('.mx-section-tab'));
    // A sectional paper has one section, and the header now renders its tabs
    // twice — once for the laptop row, once for the phone's — so the count of
    // tab elements is 2 while the count of SECTIONS is still 1.
    ok('section tabs still present',
      new Set($$('.mx-section-tab').map((x) => x.textContent.trim())).size === 1,
      String(new Set($$('.mx-section-tab').map((x) => x.textContent.trim())).size));
    ok('Prev / Next controls present',
      [...$('.mx-actions').querySelectorAll('button')].some(b => /Save & next/i.test(b.textContent)));

    // ---- 5. the number pad ----------------------------------------------
    const pad = $('.mx-numpad');
    ok('number pad rendered', !!pad);
    const keys = $$('.mx-numpad-key').map(k => k.textContent);
    ok('pad has 12 keys', keys.length === 12, keys.join(''));
    ok('pad has digits 0-9', ['0','1','2','3','4','5','6','7','8','9'].every(k => keys.includes(k)), keys.join(' '));
    ok('integer question has no fraction key', !keys.includes('/') && !keys.includes('.'),
      keys.join(' '));
    const input = $('#mx-sa-input');
    ok('answer field is empty at the start', input.value === '');

    // Type 87 on the pad (paper 1, question 1).
    const expected = DATA.bank['sa-p1-q01'].answerText;
    [...expected].forEach(ch => {
      const key = $$('.mx-numpad-key').find(k => k.textContent === ch);
      click(key);
    });
    ok('pad types the digits', input.value === expected, `${input.value} vs ${expected}`);

    // Backspace then retype.
    click($$('.mx-numpad-key').find(k => k.textContent === '⌫'));
    ok('backspace removes a digit', input.value === expected.slice(0, -1), input.value);
    click($$('.mx-numpad-key').find(k => k.textContent === expected.slice(-1)));
    ok('retyped digit restored', input.value === expected, input.value);

    // Clear. The exam labels this key "Clear All", and it sits on the top row
    // beside the backspace rather than at the foot of the pad.
    click($$('.mx-numpad-key').find(k => k.textContent === 'Clear All'));
    ok('clear empties the field', input.value === '', input.value);

    // The pad is laid out the way the centre lays it out: Clear All and the
    // backspace on the top row, the digits descending below them.
    ok('the pad opens with Clear All and backspace',
      keys[0] === 'Clear All' && keys[1] === '⌫', keys.slice(0, 2).join(' '));
    ok('the digits run 7-8-9 down to 1-2-3 with 0 last',
      keys.slice(2).join('') === '7894561230', keys.slice(2).join(''));

    // Letters must never get in.
    input.value = '12a3';
    input.dispatchEvent(new w.Event('input', { bubbles: true }));
    ok('letters are stripped from the field', input.value === '123', input.value);

    // Retype the right answer and save it.
    input.value = '';
    input.dispatchEvent(new w.Event('input', { bubbles: true }));
    [...expected].forEach(ch => click($$('.mx-numpad-key').find(k => k.textContent === ch)));
    click([...$('.mx-actions').querySelectorAll('button')].find(b => /Save & next/i.test(b.textContent)));
    ok('answered question turns the palette green',
      $$('.mx-palette-item')[0].classList.contains('answered'),
      $$('.mx-palette-item')[0].className);

    // ---- 6. Submit and check the marking is +4 / no negative -------------
    // Answer the rest correctly so the score is checkable, then submit.
    const paper = sa[0];
    const ids = paper.sections[0].questionIds;
    for (let i = 1; i < ids.length; i++) {
      const ans = DATA.bank[ids[i]].answerText;
      // jump via the palette, which is the same path a student uses
      click($$('.mx-palette-item')[i]);
      const field = $('#mx-sa-input');
      field.value = ans;
      field.dispatchEvent(new w.Event('input', { bubbles: true }));
      // The last question has no "Save & next"; saving is done by the submit
      // path, so only press it when it exists.
      const saveNext = [...$('.mx-actions').querySelectorAll('button')]
        .find(b => /Save & next/i.test(b.textContent));
      if (saveNext) click(saveNext);
    }
    // The palette only re-renders on navigation, so the final question still
    // reads as "current". The submit confirmation is the authoritative count,
    // checked below.
    const answeredSoFar = $$('.mx-palette-item').filter(b => /answered/.test(b.className)).length;
    ok('fourteen palette items already marked answered',
      answeredSoFar === 14, String(answeredSoFar));

    const submit = [...mbody.querySelectorAll('button')].find(b => /Submit test/i.test(b.textContent));
    click(submit);
    const overlay = $('.mx-overlay');
    ok('submit asks for confirmation', !!overlay && /Submit test\?/.test(overlay.textContent));
    const summaryRow = overlay.querySelector('.mx-table tbody tr');
    ok('confirmation counts 15 answered', /15/.test(summaryRow.textContent), summaryRow.textContent);
    const confirmBtn = [...overlay.querySelectorAll('button')].find(b => /Confirm submission/i.test(b.textContent));
    click(confirmBtn);

    const resultText = $('#mock-dialog-body').textContent.replace(/\s+/g, ' ');
    console.log('   result:', resultText.slice(0, 200));
    ok('result screen shown', /Score|Correct/i.test(resultText));
    ok('perfect attempt scores 60/60', /60\s*\/\s*60/.test(resultText), resultText.match(/\d+\s*\/\s*\d+/)?.[0]);

    // ---- 7. question review renders solutions, still with no name --------
    const reviewBtn = [...$('#mock-dialog-body').querySelectorAll('button')]
      .find(b => /View Questions/i.test(b.textContent));
    ok('review is reachable from the result', !!reviewBtn);
    click(reviewBtn);
    const revBox = $('#mock-dialog-body');
    const revText = revBox.textContent.replace(/\s+/g, ' ');
    ok('review shows the question', /Question 1/.test(revText), revText.slice(0, 80));
    ok('review has no candidate name', !/Rajat|Orbit Candidate/i.test(revBox.textContent));
    ok('review badge says no negative', /no negative/i.test(revText));
    const solBtn = [...revBox.querySelectorAll('button')].find(b => /View Solution/i.test(b.textContent));
    ok('review offers the worked solution', !!solBtn);
    if (solBtn) {
      click(solBtn);
      const withSol = revBox.textContent;
      const tiers = ['Key Concept', 'Step-by-Step Solution', 'Shortcut', 'Exam Trap']
        .filter(k => withSol.includes(k));
      ok('solution carries all four tiers', tiers.length === 4, tiers.join(', '));
    }

    console.log('\n' + (fail.length ? 'FAILURES: ' + fail.join(', ') : 'ALL CHECKS PASSED'));
    process.exit(fail.length ? 1 : 0);
  } catch (e) {
    console.log('ERROR', e.stack);
    process.exit(1);
  }
}, 900);
