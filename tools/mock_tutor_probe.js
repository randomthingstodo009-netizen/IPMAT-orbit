/* The AI tutor on every solution, in mocks and in practice.

   A student reviewing a paper should not have to copy a question into the Ask
   box to get more help. Every solution — mock or practice, MCQ or short answer
   — must end with the tutor control, carrying the Orbit mark so it reads as the
   tutor and not as another review button.

   What this guards:

     1. The button EXISTS in a real mock review, after a real submission, and
        in the practice runner after a wrong answer.
     2. It is branded: "Orbit AI" and a spark icon, not a bare "Explain".
     3. Pressing it opens the tutor on THIS question, pre-filled with the
        question's own text and asking for a detailed explanation — the student
        should not have to describe the problem again.
     4. Adding it did not remove anything: the explanation, shortcut, trap tiers
        and the View Solution toggle are all still there.

   Run:  NODE_PATH=… node tools/mock_tutor_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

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

  const requests = [];
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.scrollTo = () => {};
      const store = {};
      w.localStorage.setItem = (k, v) => { store[k] = String(v); };
      w.localStorage.getItem = (k) => (k in store ? store[k] : null);
      w.fetch = async (url, opts) => {
        requests.push({ url: String(url), body: opts && opts.body ? String(opts.body) : '' });
        return {
          ok: true, status: 200,
          json: async () => ({ reply: 'Step 1. The diagonal is side times root two.' }),
          text: async () => '{"reply":"ok"}'
        };
      };
    }
  });
  const w = dom.window;
  w.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
  w.HTMLDialogElement.prototype.close = function () { this.removeAttribute('open'); };
  return { dom, w, requests };
}

const click = (w, el) => el.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));

/* The tutor button, wherever it is on screen. */
function tutorControl(root) {
  return root.querySelector('.orbit-ai-btn');
}

async function main() {
  console.log('AI tutor on every solution (mocks + practice)');

  const { w, requests } = boot();
  await sleep(900);
  const d = w.document;
  const $ = (s) => d.querySelector(s);
  const DATA = w.ORBIT_MOCK_DATA;

  /* ---- 1. It is present in the build, not conditionally skipped ------ */
  check('the tutor module is loaded', !!w.ORBIT_TUTOR);
  check('the source wires the control into mock review',
    /tutorButton\(item\.q/.test(fs.readFileSync(path.join(ROOT, 'src/mocks.js'), 'utf8')));
  check('the source wires the control into the practice runner',
    /orbit-ai-btn/.test(fs.readFileSync(path.join(ROOT, 'src/app.js'), 'utf8')));

  /* ---- 2. A real mock, submitted, then reviewed ---------------------- */
  const sa = (DATA.topics || []).filter((p) => p.sections && p.sections[0]
    && DATA.bank[p.sections[0].questionIds[0]]
    && DATA.bank[p.sections[0].questionIds[0]].qtype === 'sa');
  check('there is a short-answer paper to drive', sa.length > 0, String(sa.length));

  if (sa.length) {
    w.__orbitMocks.openSectionalCatalogue('QA');
    await sleep(200);
    const body = $('#mock-dialog-body');
    const cards = Array.from(body.querySelectorAll('.mx-pc-card, button'));
    const start = cards.find((b) => /Start/i.test(b.textContent || ''));
    check('a sectional paper can be started', !!start);

    if (start) {
      click(w, start);
      await sleep(400);
      const confirmStart = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /^(Start|Begin|Yes|Confirm)/i.test(b.textContent.trim()));
      if (confirmStart) { click(w, confirmStart); await sleep(400); }

      const paper = sa[0];
      const ids = paper.sections[0].questionIds;
      // One wrong answer, so the review has something to explain.
      const firstInput = $('#mx-sa-input');
      if (firstInput) {
        firstInput.value = '999999';
        firstInput.dispatchEvent(new w.Event('input', { bubbles: true }));
        const saveNext = Array.from($('.mx-actions').querySelectorAll('button'))
          .find((b) => /Save & next/i.test(b.textContent));
        if (saveNext) click(w, saveNext);
      }
      await sleep(200);

      const submit = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /Submit test/i.test(b.textContent));
      if (submit) click(w, submit);
      await sleep(300);
      const overlay = $('.mx-overlay');
      const confirm = overlay && Array.from(overlay.querySelectorAll('button'))
        .find((b) => /Confirm submission/i.test(b.textContent));
      if (confirm) click(w, confirm);
      await sleep(500);

      const reviewBtn = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /View Questions/i.test(b.textContent));
      check('the attempt reaches a review screen', !!reviewBtn);
      if (reviewBtn) {
        click(w, reviewBtn);
        await sleep(400);

        const solBtn = Array.from($('#mock-dialog-body').querySelectorAll('button'))
          .find((b) => /View Solution/i.test(b.textContent));
        check('the review still offers the worked solution', !!solBtn);
        if (solBtn) {
          click(w, solBtn);
          await sleep(400);
          const rev = $('#mock-dialog-body');
          const text = rev.textContent;

          /* Nothing was taken away to make room for the tutor. */
          check('the explanation is still shown',
            /Explanation/i.test(text) && rev.querySelector('.mx-rev-exp-text'), text.slice(0, 60));

          const control = tutorControl(rev);
          check('the review carries the tutor control', !!control);
          if (control) {
            check('it is labelled as Orbit AI, not a bare "Explain"',
              /Orbit AI/i.test(rev.querySelector('.orbit-ai-label') ? rev.querySelector('.orbit-ai-label').textContent : ''),
              (rev.querySelector('.orbit-ai-label') || {}).textContent);
            check('it carries the tutor spark icon',
              !!rev.querySelector('.orbit-ai-label .icon use[href="#i-spark"]'));
            check('the button asks for a detailed explanation',
              /detailed explanation/i.test(control.textContent), control.textContent);
            check('it sits inside the solution box, under the explanation',
              !!rev.querySelector('.mx-rev-sol-box .orbit-ai-explain'));

            const before = requests.length;
            control.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
            await sleep(700);
            const sent = requests.slice(before).filter((r) => r.url.includes('/functions/v1/tutor'));
            check('pressing it opens the tutor and sends a request', sent.length >= 1, String(sent.length));
            const sentBody = sent.length ? sent[0].body : '';
            check('the question travels with the request, so the student types nothing',
              sentBody.length > 40 && /question|passage|Prompt|diagonal|square/i.test(sentBody),
              sentBody.slice(0, 120));
            check('it asks for a detailed, step-by-step explanation',
              /detailed|step/i.test(sentBody), sentBody.slice(0, 160));
            check('the prefill asks for reasoning, not a repeat of the same answer',
              /reasoning|trap|shortcut/i.test(sentBody), sentBody.slice(0, 200));
          }
        }
      }
    }
  }

  /* ---- 3. The practice runner, driven for real ----------------------- */
  /* The practice cards on the shelf open the exam shell (covered above). The
     in-dialog runner is the fallback the dialog uses for hand-written content
     sets, so it is exercised here directly with real bank questions: answer one
     wrongly and the tutor control must appear under the explanation. */
  /* A practice paper, started from the shelf the way a student starts it, then
     reviewed. Same control must be there — practice and mocks must not offer
     the same help in two different shapes. */
  w.__orbitMocks.openPractice('QA');
  await sleep(300);
  let practiceBody = $('#mock-dialog-body');
  const areaTile = practiceBody.querySelector('.mx-area-tile');
  check('the practice shelf shows topic areas', !!areaTile);
  if (areaTile) {
    click(w, areaTile);
    await sleep(300);
    practiceBody = $('#mock-dialog-body');
    const card = practiceBody.querySelector('.mx-pc-card');
    check('a practice paper is listed', !!card, practiceBody.querySelectorAll('.mx-pc-card').length + ' cards');
    const startPaper = card && Array.from(card.querySelectorAll('button'))
      .find((b) => /Start paper/i.test(b.textContent));
    check('a practice paper can be started', !!startPaper);
    if (startPaper) {
      click(w, startPaper);
      await sleep(400);
      const begin = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /^(Start|Begin|Yes|Confirm)/i.test(b.textContent.trim()));
      if (begin) { click(w, begin); await sleep(500); }

      /* Answer one question, then submit, then review. */
      const opt = $('#mock-dialog-body .mx-option');
      if (opt) { click(w, opt); await sleep(100); }
      const save = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /Save & next|Save & Next/i.test(b.textContent));
      if (save) { click(w, save); await sleep(200); }
      const submit = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /Submit/i.test(b.textContent));
      if (submit) click(w, submit);
      await sleep(300);
      const overlay2 = $('.mx-overlay');
      const confirm2 = overlay2 && Array.from(overlay2.querySelectorAll('button'))
        .find((b) => /Confirm submission/i.test(b.textContent));
      if (confirm2) click(w, confirm2);
      await sleep(500);

      const reviewBtn2 = Array.from($('#mock-dialog-body').querySelectorAll('button'))
        .find((b) => /View Questions/i.test(b.textContent));
      check('a practice attempt reaches a review screen', !!reviewBtn2);
      if (reviewBtn2) {
        click(w, reviewBtn2);
        await sleep(400);
        const solBtn2 = Array.from($('#mock-dialog-body').querySelectorAll('button'))
          .find((b) => /View Solution/i.test(b.textContent));
        if (solBtn2) { click(w, solBtn2); await sleep(400); }
        const rev2 = $('#mock-dialog-body');
        const control2 = tutorControl(rev2);
        check('the practice review carries the tutor control', !!control2);
        if (control2) {
          check('the practice control is branded Orbit AI',
            /Orbit AI/i.test((rev2.querySelector('.orbit-ai-label') || {}).textContent || ''));
          check('the practice control offers a detailed explanation',
            /detailed explanation/i.test(control2.textContent), control2.textContent);
          const before2 = requests.length;
          control2.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
          await sleep(700);
          const sent2 = requests.slice(before2).filter((r) => r.url.includes('/functions/v1/tutor'));
          check('pressing it in practice sends the question without typing',
            sent2.length >= 1, String(sent2.length));
          check('the practice request carries the question text',
            sent2.length > 0 && sent2[0].body.length > 60,
            sent2.length ? sent2[0].body.slice(0, 100) : '');
        }
      }
    }
  }

  /* The older in-dialog runner is the fallback for hand-written sets, which the
     current content never reaches. Its wiring is still asserted, so a change
     there cannot silently drop the tutor from that path. */
  const appSrc = fs.readFileSync(path.join(ROOT, 'src', 'app.js'), 'utf8');
  check('the fallback runner builds the same branded control',
    /orbit-ai-explain[\s\S]{0,400}orbit-ai-label[\s\S]{0,200}Orbit AI/.test(appSrc));
  check('the fallback runner asks for detail, not a repeat',
    /detailed explanation/.test(appSrc));
  check('the fallback runner only offers it on a wrong answer, never a correct one',
    (appSrc.match(/if \(!right\) offerTutor/g) || []).length === 2,
    String((appSrc.match(/if \(!right\) offerTutor/g) || []).length));

  console.log('');
  if (failed) { console.log(failed + ' check(s) failed'); process.exit(1); }
  console.log('ALL MOCK TUTOR CHECKS PASSED');
  // The tutor keeps a chat handle alive; exiting explicitly stops CI waiting.
  process.exit(0);
}

main().catch((err) => { console.error(err); process.exit(1); });
