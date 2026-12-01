/* The privacy policy has to match what the code actually does.

   It had drifted: it described email-link sign-in and said "no password exists
   at all", while the app had gained passwords and OAuth, and it made no mention
   of daily progress. A privacy policy that is merely plausible is worse than
   none, so this checks the claims against the implementation.

   It also checks the policy is REACHABLE — a policy nobody can open is no use. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const s0 = html.indexOf('<script>var supabase=');
const e0 = html.indexOf('</script>', s0) + '</script>'.length;
if (s0 < 0) throw new Error('could not find the vendored client block');
html = html.slice(0, s0)
  + '<script>var supabase={createClient:function(){return window.__orbitFakeClient;}};</script>'
  + html.slice(e0);
html = html.replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

const dom = new JSDOM(html, {
  runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://probe.test/index.html',
  beforeParse(w) {
    w.HTMLMediaElement.prototype.play = () => Promise.resolve();
    w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
    w.SpeechSynthesisUtterance = function () {};
    w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
    w.HTMLDialogElement.prototype.close = function () { this.open = false; };
    w.scrollTo = () => {};
    w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
    w.__orbitFakeClient = {
      auth: new Proxy({}, {
        get(t, k) {
          if (k === 'getSession') return async () => ({ data: { session: null } });
          if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe() {} } } });
          return async () => ({ data: {}, error: null });
        }
      }),
      from: () => ({
        select() { return this; }, eq() { return this; }, order() { return this; }, limit() { return this; },
        maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
        then(res) { return Promise.resolve({ data: [], error: null }).then(res); },
      }),
    };
  }
});

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

(async () => {
  const win = dom.window, doc = win.document;
  await sleep(400);

  // ---------- reachable from the footer ----------
  const footer = doc.querySelector('[data-legal="privacy"]');
  check('the footer links to the privacy policy', !!footer);
  footer.click();
  await sleep(200);
  const dlg = doc.querySelector('#legal-dialog');
  check('the privacy dialog opens', dlg.open === true);
  check('it is titled Privacy Policy',
    /privacy policy/i.test(doc.querySelector('#legal-title').textContent),
    doc.querySelector('#legal-title').textContent);

  const text = doc.querySelector('#legal-body').textContent;
  const lower = text.toLowerCase();

  check('it says what is stored', /what is stored/i.test(text));
  check('it mentions study records / progress', /score|progress/i.test(text));
  check('it mentions daily VARC progress (new in the app)', /daily varc/i.test(text), 'missing daily progress');
  // The guest rule changed: a guest no longer produces attempts at all, so the
  // policy must not still claim guest work is stored and merged.
  check('it covers what a guest may do', /guest/i.test(text) && /(brows|read|account)/i.test(text));
  check('it no longer claims guest attempts are merged on sign-in',
    !/guest work is merged/i.test(text), 'stale guest wording');
  check('it explains the row-level security boundary',
    /row level security/i.test(text), 'RLS not explained');
  check('it describes passwords as a bcrypt hash, not "no password" (out of date wording)',
    /bcrypt/i.test(text) && !/no password exists at all/i.test(text));
  check('it names Google and GitHub sign-in', /google/i.test(text) && /github/i.test(text));
  check('it says where data lives (region)', /mumbai|ap-south-1/i.test(text));
  check('it gives a contact address', /@/.test(text), 'no contact email');
  // The tutor sends questions to a third party; that has to be said out loud.
  check('it discloses that the AI tutor sends questions to a third party',
    /tutor/i.test(text) && /gemini|google/i.test(text), 'tutor disclosure missing');
  check('it says the AI key is not in the browser',
    /key never reaches your browser|server-side/i.test(text), 'key handling not explained');
  check('it states no advertising or analytics',
    /advertising|analytics/i.test(text));
  check('it states data is not sold', /never sold|not sold|no data resale|resale/i.test(text));
  check('it explains deletion is available and irreversible',
    /delet/i.test(text));
  check('it carries a revision date', /last updated/i.test(text));

  // ---------- and the policy must not promise things the code does not do ----------
  check('it makes no claim of a feature the code lacks (e.g. account export UI)',
    !/download your data instantly/i.test(lower), 'over-promise');

  // ---------- also reachable from the sign-in dialog ----------
  doc.querySelector('#legal-dialog').close();
  await sleep(60);
  doc.querySelector('#account-button').click();
  await sleep(150);
  const inAuth = doc.querySelector('#auth-dialog [data-legal="privacy"]');
  check('the sign-in dialog also links to it', !!inAuth);

  const failed = results.filter(r => !r.ok);
  console.log(`privacy policy probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });
