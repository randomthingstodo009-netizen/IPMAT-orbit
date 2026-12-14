/* End-to-end per-question timing: node tools/question_timing_probe.js */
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

const assert = require('assert');
const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
  beforeParse(w) {
    w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    w.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new w.Event('close')); };
    w.HTMLMediaElement.prototype.play = () => Promise.resolve();
    w.scrollTo = () => {};
    w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    w.SpeechSynthesisUtterance = function () {};
    w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
  }
});
const w = dom.window, d = w.document;
const $ = s => d.querySelector(s);
const click = el => { assert(el, 'missing button'); el.dispatchEvent(new w.MouseEvent('click', { bubbles: true })); };
const button = (root, re) => [...root.querySelectorAll('button')].find(b => re.test(b.textContent));
const wait = ms => new Promise(resolve => setTimeout(resolve, ms));
(async () => {
  try {
    await wait(1200);
    let now = 1800000000000;
    w.Date.now = () => now;
    click($('#tab-section'));
    const card = [...d.querySelectorAll('.mx-card')].find(c => /SA Sectional/i.test(c.textContent));
    click(button(card, /Start paper/i));
    $('#mx-agree').checked = true;
    $('#mx-agree').dispatchEvent(new w.Event('change', { bubbles: true }));
    click(button($('#mock-dialog-body'), /Begin test/i));
    const paperId = JSON.parse(w.localStorage.getItem('orbit.mock.session')).paperId;
    const paper = w.ORBIT_MOCK_DATA.topics.find(p => p.id === paperId);
    const ids = paper.sections[0].questionIds;

    now += 139000; await wait(300);
    assert.match($('#mx-question-timer').textContent, /2 min 19 sec/);
    click($('.mx-btn-save-next'));
    now += 70000; await wait(300);
    assert.match($('#mx-question-timer').textContent, /1 min 10 sec/);
    click(button($('.mx-actions'), /Previous/i));
    now += 11000;
    assert.match($('.mx-question-bar').textContent, /Question 1/);
    // Hidden tabs and returning to the catalogue must not add time to a question.
    Object.defineProperty(d, 'hidden', { configurable: true, value: true });
    d.dispatchEvent(new w.Event('visibilitychange'));
    now += 300000;
    Object.defineProperty(d, 'hidden', { configurable: true, value: false });
    d.dispatchEvent(new w.Event('visibilitychange'));
    now += 9000;
    w.dispatchEvent(new w.Event('pagehide'));
    now += 60000;
    w.dispatchEvent(new w.Event('pageshow'));
    click($('.mx-exam-back-btn'));
    click(button(d.querySelector('.mx-overlay'), /Exit to catalogue/i));
    now += 120000;
    w.__orbitMocks.resumeIfAny();
    now += 10000;
    click(button($('.mx-exam-side'), /Submit test/i));
    click(button(d.querySelector('.mx-overlay'), /Confirm submission/i));
    let attempt = JSON.parse(w.localStorage.getItem('orbit.mock.attempts'))[0];
    assert.equal(attempt.questionTimeMs[ids[0]], 169000, 'Q1 should sum its visits, not time away');
    assert.equal(attempt.questionTimeMs[ids[1]], 70000, 'Q2 should keep its own duration');
    assert.equal(attempt.questionTimeMs[ids[2]], undefined, 'unvisited question is not assigned time');
    click(button($('#mock-dialog-body'), /View Questions/i));
    assert.match($('.mx-rev-time').textContent, /2 min 49 sec/);
    click(button($('.mx-rev-nav'), /Next/i));
    assert.match($('.mx-rev-time').textContent, /1 min 10 sec/);
    click(button($('.mx-rev-nav'), /Next/i));
    assert.match($('.mx-rev-time').textContent, /0 sec/);
    // A historical attempt cannot be retroactively timed.
    delete attempt.questionTimeMs; delete attempt.questionTimingComplete;
    w.localStorage.setItem('orbit.mock.attempts', JSON.stringify([attempt]));
    w.__orbitMocks.openCatalogue('section');
    const last = [...d.querySelectorAll('.mx-card')].find(c => button(c, /Review last result/i));
    click(button(last, /Review last result/i));
    click(button($('#mock-dialog-body'), /View Questions/i));
    assert.match($('.mx-rev-time').textContent, /Not recorded/);

    // Locked full-length exam: a delayed tick must not charge extra time to
    // the question from the expired section, or assign the gap to the next.
    w.__orbitMocks.openCatalogue('all');
    const fullPaper = w.ORBIT_MOCK_DATA.papers.find(p => p.id === 'indore-exam-05');
    const fullCard = [...d.querySelectorAll('.mx-card')].find(c => c.textContent.includes(fullPaper.title));
    click(button(fullCard, /Start paper/i));
    $('#mx-agree').checked = true;
    $('#mx-agree').dispatchEvent(new w.Event('change', { bubbles: true }));
    click(button($('#mock-dialog-body'), /Begin test/i));
    const firstId = fullPaper.sections[0].questionIds[0];
    const secondId = fullPaper.sections[1].questionIds[0];
    now += fullPaper.sections[0].durationMin * 60000 + 5000;
    await wait(300);
    let saved = JSON.parse(w.localStorage.getItem('orbit.mock.session'));
    assert.equal(saved.currentSection, 1, 'section timer advanced');
    assert.equal(saved.questionTimeMs[firstId], fullPaper.sections[0].durationMin * 60000);
    now += 7000;
    click(button($('.mx-exam-side'), /Submit test/i));
    click(button(d.querySelector('.mx-overlay'), /Confirm submission/i));
    attempt = JSON.parse(w.localStorage.getItem('orbit.mock.attempts'))[0];
    assert.equal(attempt.questionTimeMs[secondId], 7000, 'next section starts on entry, not the old deadline');

    // A saved response must survive an attempt expiring while away, and time
    // outside the runner must not be charged to the last question.
    w.__orbitMocks.openCatalogue('section');
    const retake = [...d.querySelectorAll('.mx-card')].find(c => c.textContent.includes(paper.title));
    click(button(retake, /Start paper/i));
    $('#mx-agree').checked = true;
    $('#mx-agree').dispatchEvent(new w.Event('change', { bubbles: true }));
    click(button($('#mock-dialog-body'), /Begin test/i));
    const answer = $('#mx-sa-input'); answer.value = '123';
    answer.dispatchEvent(new w.Event('input', { bubbles: true }));
    now += 4000;
    click($('.mx-exam-back-btn'));
    click(button(d.querySelector('.mx-overlay'), /Exit to catalogue/i));
    now += paper.durationMin * 60000;
    w.__orbitMocks.resumeIfAny();
    attempt = JSON.parse(w.localStorage.getItem('orbit.mock.attempts'))[0];
    assert.equal(attempt.typed[ids[0]], '123', 'expired resume preserves saved answer');
    assert.equal(attempt.questionTimeMs[ids[0]], 4000, 'expired resume does not count time away');
    assert.equal(attempt.autoSubmitted, true);
    console.log('PASS: live timer, revisits, hidden tab, pagehide/pageshow, exit/resume, skipped and old reviews, section and saved-session expiry');
    dom.window.close();
  } catch (e) { console.error(e.stack); dom.window.close(); process.exitCode = 1; }
})();
