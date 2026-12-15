const assert = require('node:assert/strict');
const fs = require('node:fs');
const { JSDOM } = require('jsdom');
const html = fs.readFileSync('src/index.template.html', 'utf8');
const dom = new JSDOM(html, { url: 'https://orbit.example', runScripts: 'outside-only' });
const { window: w } = dom;
let user = 'user-one', listener, uploads = 0, deletes = 0;
let files = [{ key: 'key', name: '<img src=x onerror=alert(1)>.pdf', size: 42, uploadedAt: 1 }];
w.ORBIT_CONFIG = { supabaseUrl: 'https://auth.example', supabaseKey: 'anon' };
w.ORBIT_AUTH = {
  snapshot: () => ({ session: user ? { user: { id: user } } : null }),
  subscribe: (fn) => { listener = fn; },
  client: () => ({ auth: { getSession: async () => ({ data: { session: { user: { id: user }, access_token: 'access' } } }) } }),
};
w.confirm = () => true;
w.fetch = async (url, options) => {
  assert.equal(options.headers.Authorization, 'Bearer access');
  if (url.endsWith('action=list')) return { ok: true, json: async () => ({ files }) };
  if (url.endsWith('action=upload')) { uploads++; return { ok: true, json: async () => ({ ok: true }) }; }
  if (url.endsWith('action=delete')) { deletes++; files = []; return { ok: true, json: async () => ({ ok: true }) }; }
  throw new Error('unexpected URL');
};
w.eval(fs.readFileSync('src/private-files.js', 'utf8'));
const tick = () => new Promise((resolve) => setTimeout(resolve, 10));
(async () => {
  const panel = w.document.querySelector('#profile-files'); panel.open = true;
  panel.dispatchEvent(new w.Event('toggle')); await tick();
  assert.equal(w.document.querySelectorAll('#files-list li').length, 1);
  assert.equal(w.document.querySelectorAll('#files-list img').length, 0, 'filename must be text');
  const input = w.document.querySelector('#files-input');
  Object.defineProperty(input, 'files', { configurable: true, value: [new w.File(['%PDF-a'], 'notes.pdf', { type: 'application/pdf' })] });
  w.document.querySelector('#files-form').dispatchEvent(new w.Event('submit', { cancelable: true })); await tick();
  assert.equal(uploads, 1);
  [...w.document.querySelectorAll('#files-list button')].find((b) => b.textContent === 'Delete').click(); await tick();
  assert.equal(deletes, 1);
  assert.match(w.document.querySelector('#files-status').textContent, /No files/);
  user = null; listener();
  assert.equal(panel.open, false); assert.equal(w.document.querySelector('#files-list').children.length, 0);
  console.log('Private files UI: listing, safe names, upload, deletion and sign-out checks passed.');
  w.close();
})().catch((err) => { console.error(err); w.close(); process.exitCode = 1; });
