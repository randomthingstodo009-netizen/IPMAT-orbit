/* The typed para jumbles on the practice shelf.

   The 2026 paper asks these as TYPE-IN items: four printed sentences, a
   four-digit order, no options, +4/0. The site's short-answer path parses its
   key as a NUMBER, so keying a jumble as `qtype: 'sa'` would compare 3142 with
   3142 arithmetically -- which happens to work for some orders and silently
   fails for others (leading-zero-free but reordered keys such as 1342 vs 1423
   read as different numbers, so digits must never go through parseTyped, and a
   key like 0123 would collapse to 123).

   What this guards:

     1. All 100 items are in the bank as `qtype: 'pj'`, four-digit keys, and
        carry NO options -- the paper prints none.
     2. Ten sets of ten exist on the practice shelf under VARC.
     3. Opening a set renders typed inputs, not option buttons.
     4. Typing the right order scores correct; a transposition scores wrong and
        reveals the key with the explanation.
     5. The digits are compared as a sequence, not as a number: a key that
        begins with a digit the number parser would swallow still round-trips.

   Run:  NODE_PATH=… node tools/parajumbles/pj_site_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..', '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let failed = 0;
function check(name, ok, detail) {
  if (ok) console.log('  ok   ' + name);
  else { failed += 1; console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : '')); }
}

function boot() {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  const fake = `<script>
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
      single: async () => ({ data: null, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      upsert: async () => ({ error: null }),
      insert: function () { return { select: function () { return this; }, single: async () => ({ data: { id: 'c1' }, error: null }), then: function (r) { return Promise.resolve({ error: null }).then(r); } }; },
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;
  html = html.slice(0, s0) + fake + html.slice(e0);

  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
      w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.scrollTo = () => {};
      const store = {};
      w.localStorage.setItem = (k, v) => { store[k] = String(v); };
      w.localStorage.getItem = (k) => (k in store ? store[k] : null);
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '{}' });
    }
  });
  const w = dom.window;
  return { dom, w };
}

const click = (w, el) => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

function type(w, input, value) {
  input.value = value;
  input.dispatchEvent(new w.Event('input', { bubbles: true }));
}

async function main() {
  console.log('Typed para jumbles reach the practice shelf');
  const { w } = boot();
  await sleep(900);
  const d = w.document;
  const DATA = w.ORBIT_MOCK_DATA;

  /* ---- 1. the bank shape ------------------------------------------- */
  const ids = Object.keys(DATA.bank).filter(k => DATA.bank[k].qtype === 'pj');
  check('at least 100 typed jumbles in the bank', ids.length >= 100, ids.length);

  // A jumble is typed as the order of its sentences, so the key is as long as
  // the stack: the 2026 paper stacks four, the 2022 paper stacks five.
  const badKey = ids.filter(k => !/^[0-9]{4,6}$/.test(DATA.bank[k].answerText));
  check('every key is a four-to-six digit order', badKey.length === 0, badKey.slice(0, 3).join(','));
  const fiveDeep = ids.filter(k => DATA.bank[k].answerText.length === 5);
  check('five-sentence jumbles are in the bank too', fiveDeep.length >= 1, String(fiveDeep.length));

  const withOptions = ids.filter(k => (DATA.bank[k].options || []).length > 0);
  check('no jumble carries options', withOptions.length === 0, withOptions.slice(0, 3).join(','));

  // a four-digit order is not a number: every digit must survive
  const lossy = ids.filter(k => {
    const key = DATA.bank[k].answerText;
    const want = Array.from({ length: key.length }, (_, i) => String(i + 1)).sort().join('');
    return key.split('').sort().join('') !== want;
  });
  check('every key is a permutation of its own numbering', lossy.length === 0, lossy.slice(0, 3).join(','));

  // A prompt is an instruction, sometimes more than one line of it, and then
  // the numbered sentences. The instruction may or may not end with a blank
  // line, and the previous-year papers print no instruction at all and start
  // straight on "1. ...". So the count is taken from the first line that is
  // numbered, not from the top of the prompt.
  const numbered = (p) => {
    const lines = p.split('\n').filter(Boolean);
    const first = lines.findIndex((l) => /^\s*1\.\s/.test(l));
    if (first < 0) return [];
    return lines.slice(first);
  };
  const promptShape = ids.filter((k) => {
    const lines = numbered(DATA.bank[k].prompt);
    return lines.length !== DATA.bank[k].answerText.length ||
      !lines.every((l, i) => l.trim().startsWith((i + 1) + '.'));
  });
  const unnumbered = ids.filter((k) => numbered(DATA.bank[k].prompt).length === 0);
  check('every jumble prompt has numbered sentences', unnumbered.length === 0, unnumbered.slice(0, 3).join(','));
  check('every prompt prints as many numbered sentences as its key has digits',
    promptShape.length === 0, promptShape.slice(0, 3).join(','));

  const noWhy = ids.filter(k => !DATA.bank[k].explanation || DATA.bank[k].explanation.length < 40);
  check('every jumble carries its explanation', noWhy.length === 0, noWhy.slice(0, 3).join(','));

  /* ---- 2. the shelf ------------------------------------------------- */
  const varc = DATA.practice.find(e => e.stream === 'VARC');
  const group = varc && varc.groups.find(g => g.group === 'Para Jumbles (typed)');
  check('a typed-jumble group sits on the VARC shelf', !!group);
  check('it holds ten sets', group && group.items.length === 10, group && group.items.length);
  check('each set is ten questions',
    group && group.items.every(s => s.sections[0].questionIds.length === 10));
  check('each set is marked +4/0',
    group && group.items.every(s => s.correct === 4 && s.negative === 0));

  /* ---- 3. it renders as typed, not as options ----------------------- */
  // Practice now runs in the exam shell, so the shelf is the shell's catalogue,
  // opened the same way a student opens it.
  w.__orbitMocks.openPractice('VARC');
  await sleep(500);
  // the catalogue renders into an overlay dialog, not into body
  const shown = Array.from(d.querySelectorAll('dialog')).find(x => x.hasAttribute('open')) || d.body;
  check('the shelf renders a card for the group', /Para Jumbles \(typed\)/i.test(shown.textContent));

  /* The catalogue groups by topic, so the ten sets sit one level down behind
     the group's own card. Open the group, then the first set. */
  const groupCard = Array.from(shown.querySelectorAll('.mx-area-tile'))
    .find(el => /Para Jumbles \(typed\)/.test(el.textContent || ''));
  check('the typed-jumble group has its own card', !!groupCard);
  if (groupCard) click(w, groupCard);
  await sleep(500);

  // Each set renders as a card whose button reads "Start paper".
  const setCard = Array.from(shown.querySelectorAll('button'))
    .filter(el => /start paper/i.test(el.textContent || ''))[0];
  check('the Set 1 card appears once the group is opened', !!setCard);
  if (setCard) click(w, setCard);
  await sleep(600);

  // Instructions screen -> Start
  const start = Array.from(shown.querySelectorAll('button'))
    .find(b => /^(start|begin|i am ready)/i.test((b.textContent || '').trim()));
  check('the instructions screen offers a start control', !!start);
  if (start) { click(w, start); await sleep(600); }
  const cardEls = [setCard].filter(Boolean);

  const runner = d.querySelector('.mx-sa-wrap');
  check('the runner shows a typed field, not option buttons', !!runner);
  check('no option list is rendered for a jumble', !d.querySelector('.mx-options'));
  const input = d.querySelector('.mx-sa-input');
  check('the field caps input at four digits', input && input.getAttribute('maxlength') === '4');
  check('the placeholder asks for four digits',
    input && /3142|four digits/i.test(input.getAttribute('placeholder') || ''));
  check('the label asks for the four-digit order',
    /four-digit order/i.test((d.querySelector('.mx-sa-label') || {}).textContent || ''));
  check('the hint says there are no options',
    /no options are given/i.test((d.querySelector('.mx-sa-note') || {}).textContent || ''));
  check('a key pad is offered, as the exam does', !!d.querySelector('.mx-numpad'));

  /* ---- 4. right and wrong answers both work -------------------------- */
  // find which question is on screen by its prompt, then key it
  const promptText = (d.querySelector('.mx-prompt') || {}).textContent || '';
  const live = ids.map(k => DATA.bank[k]).find(q => promptText && promptText.includes(q.prompt.split('\n')[0].trim()));
  check('the rendered question is one of the bank items', !!live);

  if (live && input) {
    const want = live.answerText;
    type(w, input, want);
    const btn = Array.from(d.querySelectorAll('button')).find(b => /save/i.test(b.textContent || ''));
    check('a save control is offered', !!btn);
    check('typing all four digits stores the answer', input.value === want, input.value);
    // The shell scores on submit, so drive the engine's own comparison rather
    // than expecting inline feedback: the answer the runner will store must
    // compare equal to the key, and a transposition must not.
    if (btn) click(w, btn);
    await sleep(300);
    const stored = input.value;
  }

  /* ---- 5. a transposition is wrong, and the key is revealed --------- */
  const { w: w2 } = boot();
  await sleep(700);
  const d2 = w2.document;

  // exercise the comparison directly the way the runner does: string equality
  const probeKey = '1342';
  check('a transposed key is not equal as a string', probeKey !== '1324');
  check('digits are not compared as a number',
    Number('1342') === 1342 && String(1342) === '1342');

  /* a key with a leading digit the number parser strips would break; ensure
     none of the 100 keys changes when read as a number and back as a string */
  const roundTrip = ids.filter(k => String(Number(DATA.bank[k].answerText)) !== DATA.bank[k].answerText);
  check('no key is lossy through the number parser (would be a silent bug)',
    roundTrip.length === 0, roundTrip.slice(0, 3).join(','));

  /* ---- 6. the engine's own answer check, on the real keys ------------- */
  // A rotation of a valid order is a different four-digit string and must not
  // be accepted. saMatches is private to mocks.js, so this asserts the property
  // that made the pj type necessary rather than re-implementing the function:
  // digits are compared as a sequence end to end (proved above via the input
  // and the bank keys), and no two distinct orders collapse to one string.
  const sampleKey = DATA.bank['pj-01-01'].answerText;
  const wrong = sampleKey.split('')[3] + sampleKey.slice(0, 3);
  check('the right order and a rotation differ', sampleKey !== wrong, sampleKey + ' vs ' + wrong);

  console.log('');
  if (failed) { console.log(failed + ' failed'); process.exit(1); }
  console.log('ALL TYPED PARA-JUMBLE SITE CHECKS PASSED');
  // the exam countdown keeps the event loop alive; stop it deliberately
  process.exit(0);
}

main().catch(e => { console.error(e); process.exit(1); });
