const fs = require('fs');
const path = require('path');
const assert = require('assert');
const { JSDOM } = require('jsdom');

const root = path.join(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'src/public-feedback.js'), 'utf8');
const endpoint = fs.readFileSync(path.join(root, 'supabase/functions/public-feedback/index.ts'), 'utf8');
const migration = fs.readFileSync(path.join(root, 'supabase/migrations/0014_public_feedback_account_limit.sql'), 'utf8');
const built = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const { JSDOM: DOM } = require('jsdom');
const builtPage = new DOM(built);
assert(builtPage.window.document.querySelector('#feedback'), 'public feedback section is in the built website');
assert(builtPage.window.document.querySelector('#public-feedback-form [name="consent"][required]'), 'public-display consent is required');
assert(builtPage.window.document.querySelector('#feedback-list[aria-live="polite"]'), 'public wall is announced accessibly');
assert(builtPage.window.document.querySelector('#feedback-account-prompt'), 'account submission prompt exists');
assert(!builtPage.window.document.querySelector('#public-feedback-form [name="display_name"]'), 'feedback form does not ask for a name');
assert(builtPage.window.document.querySelector('#feedback-account-name')?.textContent.includes('Orbit account name'), 'form explains that the account name is shown');
builtPage.window.close();
assert(endpoint.includes("searchParams.get('format') === 'html'"), 'endpoint serves server-rendered HTML for indexing');
assert(endpoint.includes('escapeHtml(item.message)') && endpoint.includes('escapeHtml(item.display_name'), 'server-rendered public notes are HTML-escaped');
assert(fs.readFileSync(path.join(root, 'vercel.json'), 'utf8').includes('public-feedback?format=html'), 'Vercel exposes the server-rendered route on the canonical site');
assert(fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8').includes('https://ipmatorbit1.vercel.app/feedback'), 'crawlable feedback route is listed in the sitemap');
const llms = fs.readFileSync(path.join(root, 'llms.txt'), 'utf8');
assert(llms.includes('IPMAT Orbit') && llms.includes('Public feedback'), 'AI-readable site guide describes Orbit and public feedback');
assert(fs.readFileSync(path.join(root, 'vercel.json'), 'utf8').includes('llms.txt'), 'Vercel publishes the AI-readable site guide');
assert(endpoint.includes('verifiedAccount(base, service, req)'), 'submission identity is verified from the bearer token');
assert(endpoint.includes('accountDisplayName(base, service, account)'), 'public author name comes from the Orbit profile');
assert(!endpoint.includes('input.display_name'), 'clients cannot spoof the public author name');
assert(endpoint.includes('rel="next"') && endpoint.includes('offset=${offset}'), 'all public feedback pages are crawlable through pagination');
assert(endpoint.includes('orbit_submit_public_feedback'), 'submissions use the database-enforced account limit');
assert(migration.includes('already_posted >= 2'), 'database enforces a two-submission ceiling');
assert(migration.includes('pg_advisory_xact_lock'), 'simultaneous posts are serialized for each account');

const dom = new JSDOM(`<!doctype html><body><section id="feedback">
  <div id="feedback-account-prompt"><p id="feedback-account-message"></p><button id="feedback-sign-in"></button></div>
  <form id="public-feedback-form">
    <p id="feedback-account-name"></p><textarea name="message" required minlength="8"></textarea>
    <input type="checkbox" name="consent" required><input name="website">
    <button type="submit">Post</button>
  </form><p id="feedback-status"></p><span id="feedback-count"></span><div id="feedback-list"></div>
</section></body>`, { url: 'https://orbit.test/', runScripts: 'outside-only' });
const w = dom.window, d = w.document;
w.ORBIT_CONFIG = { supabaseUrl: 'https://demo.supabase.co', supabaseKey: 'a'.repeat(40) };
w.ORBIT_AUTH = {
  snapshot: () => ({ mode: 'user', profile: { display_name: 'Orbit Reader' }, session: { access_token: 'verified-user-session' } }),
  displayName: (_session, profile) => profile?.display_name || 'Orbit Reader',
  subscribe: callback => { w.authListener = callback; return () => {}; },
};
const calls = [];
let posts = 0;
w.fetch = async (url, options = {}) => {
  calls.push({ url, options });
  if (options.method === 'GET') return { ok: true, json: async () => ({ remaining: 2, items: [
    { id: 'old', display_name: 'Reader', message: '<img src=x onerror=alert(1)> Nice site', created_at: '2026-12-01T00:00:00.000Z' },
  ] }) };
  posts++;
  if (posts === 1) return { ok: true, status: 201, json: async () => ({ ok: true, remaining: 1, item: {
    id: 'new', display_name: 'Orbit Reader', message: 'More worked examples, please.', created_at: '2026-12-02T00:00:00.000Z',
  } }) };
  return { ok: false, status: 409, json: async () => ({ code: 'limit_reached', error: 'Your Orbit account has already posted two feedback notes.', remaining: 0 }) };
};
w.HTMLFormElement.prototype.reportValidity = () => true;
w.IntersectionObserver = class {
  constructor(callback) { this.callback = callback; }
  observe(target) { queueMicrotask(() => this.callback([{ target, isIntersecting: true }])); }
  disconnect() {}
};
w.eval(source);
const wait = ms => new Promise(resolve => setTimeout(resolve, ms));
async function post() {
  d.querySelector('[name="message"]').value = 'More worked examples, please.';
  d.querySelector('[name="consent"]').checked = true;
  d.querySelector('#public-feedback-form').dispatchEvent(new w.Event('submit', { bubbles: true, cancelable: true }));
  await wait(0);
}
(async () => {
  await wait(0);
  assert.strictEqual(d.querySelectorAll('.feedback-card').length, 1, 'initial public feedback renders');
  assert.strictEqual(d.querySelector('.feedback-card p').textContent, '<img src=x onerror=alert(1)> Nice site', 'feedback is inserted as text, not markup');
  assert.strictEqual(d.querySelector('.feedback-card img'), null, 'user text cannot create HTML elements');
  assert.strictEqual(d.querySelector('#public-feedback-form').hidden, false, 'signed-in account with allowance can submit');
  assert.strictEqual(d.querySelector('#feedback-account-name').textContent, 'Posting as Orbit Reader. This name will be shown publicly.', 'account display name is shown rather than requested');
  assert(calls.some(call => call.options.headers?.Authorization === 'Bearer verified-user-session'), 'account requests send the Orbit session token');

  await post();
  const firstPost = calls.find(call => call.options.method === 'POST');
  assert(firstPost, 'feedback is posted through the public endpoint');
  const sent = JSON.parse(firstPost.options.body);
  assert.strictEqual(sent.consent, true, 'consent is sent with the submission');
  assert.strictEqual(sent.message, 'More worked examples, please.', 'feedback text is sent');
  assert.strictEqual(Object.hasOwn(sent, 'display_name'), false, 'browser does not submit an author name');
  assert.strictEqual(firstPost.options.headers.Authorization, 'Bearer verified-user-session', 'write request is authenticated as the Orbit account');
  assert.strictEqual(d.querySelectorAll('.feedback-card').length, 2, 'new submission appears in the public wall immediately');
  assert.match(d.querySelector('#feedback-status').textContent, /now public/);
  assert.strictEqual(d.querySelector('.feedback-card strong').textContent, 'Orbit Reader', 'Orbit account name is shown publicly');

  await post();
  assert.strictEqual(d.querySelector('#public-feedback-form').hidden, true, 'form hides when server reports the account limit');
  assert.match(d.querySelector('#feedback-account-message').textContent, /two feedback notes/);
  assert.strictEqual(posts, 2, 'the account reaches the server limit on its next submission');
  console.log('Public feedback probe passed');
  dom.window.close();
})().catch(error => { console.error(error); process.exitCode = 1; });
