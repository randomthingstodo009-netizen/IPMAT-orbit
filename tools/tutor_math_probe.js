/* The tutor's maths.

   The tutor is told to answer without LaTeX, but a model that slips must not be
   able to put \sqrt on screen in front of a student. So three things are
   asserted here, in increasing order of how much they can be trusted:

   * the instruction not to use LaTeX is in the edge function's prompt;
   * a reply written in $…$ is typeset with the same engine the formula key uses;
   * a reply written in bare LaTeX — no dollars at all — still reaches the screen
     as something readable, never as a backslash command.

   Run: NODE_PATH=/tmp/np/node_modules node tools/tutor_math_probe.js
*/
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const EDGE = fs.readFileSync(path.join(ROOT, 'supabase/functions/tutor/index.ts'), 'utf8');

function boot(reply) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 'tok-123', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: s } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: { session: s }, error: null });
    } }),
    from: function () {
      var q = { select: function () { return this; }, eq: function () { return this; },
        order: function () { return this; }, limit: function () { return this; },
        single: async () => ({ data: { id: 'chat-1' }, error: null }),
        maybeSingle: async () => ({ data: null, error: null }),
        upsert: async () => ({ error: null }),
        insert: () => ({ select: function () { return this; },
                         single: async () => ({ data: { id: 'chat-1' }, error: null }) }),
        delete: function () { return this; },
        then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } };
      return q;
    } };
} };</script>` + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    url: 'https://orbit.test/',
    pretendToBeVisual: true,
    beforeParse(win) {
      win.HTMLMediaElement.prototype.play = () => Promise.resolve();
      win.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      win.SpeechSynthesisUtterance = function () {};
      win.scrollTo = () => {};
      win.fetch = async (url) => {
        if (/tutor-ping/.test(String(url))) {
          return { ok: true, status: 200, text: async () => JSON.stringify({ ok: true }) };
        }
        return { ok: true, status: 200, json: async () => ({ reply, chatId: 'chat-1', remaining: 79 }) };
      };
      win.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      win.HTMLDialogElement.prototype.close = function () { this.open = false; this.dispatchEvent(new win.Event('close')); };
    },
  });
  return dom;
}

async function askAndRead(reply, question) {
  const dom = boot(reply);
  await sleep(1400);
  const win = dom.window;
  const d = win.document;
  win.ORBIT_TUTOR.open({ fresh: true });
  await sleep(120);
  d.querySelector('#tutor-input').value = question;
  d.querySelector('#tutor-send').click();
  await sleep(600);
  const panel = d.getElementById('tutor-panel');
  return { win, panel, text: panel ? panel.textContent : '' };
}

const results = [];
function check(name, ok, detail) {
  results.push({ name, ok: !!ok });
  console.log((ok ? '  ok   ' : '  FAIL ') + name + (ok || detail === undefined ? '' : ' :: ' + JSON.stringify(detail).slice(0, 160)));
}

(async () => {
  check('the prompt forbids LaTeX', /Never use LaTeX/.test(EDGE));
  check('the prompt forbids dollar signs', /never put maths between dollar signs/i.test(EDGE));
  check('the prompt names plain notation', /√/.test(EDGE));

  /* Dollars: the reply should become a typeset formula, not the literal text. */
  const withDollars = '1. Height = $a\\sqrt{3}/2$.\n2. Put a = 10: $5\\sqrt{3}$.';
  let run = await askAndRead(withDollars, 'How do I find the altitude?');
  check('a dollar formula is not shown as LaTeX', run.text.indexOf('\\sqrt') === -1, run.text.slice(-120));
  check('a dollar formula is typeset', !!run.panel && run.panel.querySelectorAll('.katex').length >= 2,
    run.panel ? run.panel.querySelectorAll('.katex').length : 'no panel');
  run.win.close();

  /* No dollars at all: the model has ignored the instruction. The student must
     still see maths, not a backslash. */
  const bare = '1. Height = \\frac{a\\sqrt{3}}{2}.\n2. So height is \\sqrt{3} times 5.';
  run = await askAndRead(bare, 'again please');
  check('bare LaTeX never reaches the screen as a backslash',
    run.text.indexOf('\\frac') === -1 && run.text.indexOf('\\sqrt') === -1, run.text.slice(-120));
  check('bare LaTeX is still readable', run.text.indexOf('\u221a') !== -1 || run.panel.querySelectorAll('.katex').length > 0,
    run.text.slice(-140));
  run.win.close();

  const failures = results.filter(r => !r.ok).length;
  console.log('\n' + (results.length - failures) + '/' + results.length + ' tutor maths checks passed');
  if (failures) process.exit(1);
})();
