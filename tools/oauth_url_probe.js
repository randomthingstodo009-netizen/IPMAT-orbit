/* The URL belongs to the Supabase client until it has read it.

   Bug this guards against (shipped, then caught): Orbit read the return URL
   before creating the Supabase client and rewrote the address bar. The client
   exchanges `?code=` during creation, so the code was gone by the time it
   looked — Google and GitHub sign-in would silently do nothing, which is the
   original bug all over again. Recovery detection must be read-only.

   The fake client here records the URL at the moment createClient runs, which
   is the only moment that matters. */

const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
let html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

const swapStart = html.indexOf('<script>var supabase=');
const swapEnd = html.indexOf('</script>', swapStart) + '</script>'.length;
if (swapStart < 0) throw new Error('could not find the vendored client block');
html = html.slice(0, swapStart)
  + '<script>var supabase={createClient:function(){window.__urlAtCreate = window.location.href; return window.__orbitFakeClient;}};</script>'
  + html.slice(swapEnd);
html = html
  .replace(/'__SUPABASE_URL__'/g, "'https://probe.supabase.co'")
  .replace(/'__SUPABASE_PUBLISHABLE_KEY__'/g, "'sb_publishable_probe_key_0123456789abcdef'");

function boot(url) {
  const events = [];
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url,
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
          maybeSingle: async () => ({ data: null, error: null }),
          upsert: async () => ({ error: null }),
          then(res) { return Promise.resolve({ data: [], error: null }).then(res); },
        }),
      };
    }
  });
  return { dom, events };
}

const results = [];
const check = (name, ok, detail) => results.push({ name, ok, detail });

(async () => {
  // ---------- 1. a PKCE code survives until the client is created ----------
  const codeUrl = 'https://orbit.test/index.html?code=7d1f5c2a-aaaa-bbbb-cccc-1234567890ab';
  const a = boot(codeUrl);
  await sleep(400);
  const atCreate = a.dom.window.__urlAtCreate || '';
  check('the client is created at all', !!atCreate, atCreate);
  check('the ?code= is still in the URL when the client starts',
    /[?&]code=7d1f5c2a/.test(atCreate), atCreate);
  check('the code is not consumed before the client can exchange it',
    /code=/.test(a.dom.window.location.search) || /code=/.test(atCreate), atCreate);

  // ---------- 2. an OAuth error is still detected AND left intact ----------
  const errUrl = 'https://orbit.test/index.html?error=access_denied&error_description=Nope&error_code=otp_expired';
  const b = boot(errUrl);
  await sleep(400);
  const errAtCreate = b.dom.window.__urlAtCreate || '';
  check('with an error present, the client still sees the original URL',
    /error=access_denied/.test(errAtCreate), errAtCreate);
  check('the error is still reported to the student',
    !!b.dom.window.ORBIT_AUTH.takeOAuthError().length
      || /Nope|denied/i.test((b.dom.window.document.querySelector('#auth-notice') || {}).textContent || ''),
    (b.dom.window.document.querySelector('#auth-notice') || {}).textContent);

  // ---------- 3. a hash-style recovery is recognised without being stripped ----------
  const recUrl = 'https://orbit.test/index.html#access_token=abc&refresh_token=def&type=recovery';
  const c = boot(recUrl);
  await sleep(400);
  check('a type=recovery hash is recognised',
    c.dom.window.ORBIT_AUTH.isRecoveryPending() === true);
  check('the recovery hash is left for the client to read',
    /type=recovery/.test(c.dom.window.__urlAtCreate || ''), c.dom.window.__urlAtCreate);

  // ---------- 4. a plain load stays plain ----------
  const d = boot('https://orbit.test/index.html');
  await sleep(400);
  check('a normal load is not treated as a recovery',
    d.dom.window.ORBIT_AUTH.isRecoveryPending() === false);
  check('a normal load reports no OAuth error',
    d.dom.window.ORBIT_AUTH.takeOAuthError() === '');

  const failed = results.filter(r => !r.ok);
  console.log(`OAuth URL probe — ${results.length - failed.length}/${results.length} checks passed`);
  failed.forEach(f => console.log('  FAIL  ' + f.name + (f.detail !== undefined ? '  ->  ' + f.detail : '')));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.log('PROBE ERROR:', e.message, '\n', e.stack); process.exit(1); });
