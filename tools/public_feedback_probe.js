const fs = require('fs');
const path = require('path');
const assert = require('assert');
const { JSDOM } = require('jsdom');

const root = path.join(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'src/public-feedback.js'), 'utf8');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const { JSDOM: DOM } = require('jsdom');
const page = new DOM(html);
assert(page.window.document.querySelector('#feedback'), 'public feedback section is in the built website');
assert(page.window.document.querySelector('#public-feedback-form [name="consent"][required]'), 'public-display consent is required');
assert(page.window.document.querySelector('#feedback-list[aria-live="polite"]'), 'public wall is announced accessibly');
page.window.close();

const dom = new JSDOM(`<!doctype html><body><section id="feedback">
  <form id="public-feedback-form">
    <input name="display_name"><textarea name="message" required minlength="8"></textarea>
    <input type="checkbox" name="consent" required><input name="website">
    <button type="submit">Post</button>
  </form><p id="feedback-status"></p><span id="feedback-count"></span><div id="feedback-list"></div>
</section></body>`, { url: 'https://orbit.test/', runScripts: 'outside-only' });
const w = dom.window, d = w.document;
w.ORBIT_CONFIG = { supabaseUrl: 'https://demo.supabase.co', supabaseKey: 'a'.repeat(40) };
const calls = [];
w.fetch = async (url, options = {}) => {
  calls.push({ url, options });
  if (options.method === 'GET') return { ok: true, json: async () => ({ items: [
    { id: 'old', display_name: 'Reader', message: '<img src=x onerror=alert(1)> Nice site', created_at: '2026-12-01T00:00:00.000Z' },
  ] }) };
  return { ok: true, status: 201, json: async () => ({ ok: true, item: {
    id: 'new', display_name: 'Student', message: 'More worked examples, please.', created_at: '2026-12-02T00:00:00.000Z',
  } }) };
};
w.HTMLFormElement.prototype.reportValidity = () => true;
w.IntersectionObserver = class {
  constructor(callback) { this.callback = callback; }
  observe(target) { queueMicrotask(() => this.callback([{ target, isIntersecting: true }])); }
  disconnect() {}
};
w.eval(source);
const wait = ms => new Promise(resolve => setTimeout(resolve, ms));
(async () => {
  await wait(0);
  assert.strictEqual(d.querySelectorAll('.feedback-card').length, 1, 'initial public feedback renders');
  assert.strictEqual(d.querySelector('.feedback-card p').textContent, '<img src=x onerror=alert(1)> Nice site', 'feedback is inserted as text, not markup');
  assert.strictEqual(d.querySelector('.feedback-card img'), null, 'user text cannot create HTML elements');

  d.querySelector('[name="display_name"]').value = 'Student';
  d.querySelector('[name="message"]').value = 'More worked examples, please.';
  d.querySelector('[name="consent"]').checked = true;
  d.querySelector('#public-feedback-form').dispatchEvent(new w.Event('submit', { bubbles: true, cancelable: true }));
  await wait(0);
  assert.strictEqual(calls.length, 2, 'loads and posts through the public endpoint');
  const sent = JSON.parse(calls[1].options.body);
  assert.strictEqual(sent.consent, true, 'consent is sent with the submission');
  assert.strictEqual(sent.message, 'More worked examples, please.', 'feedback text is sent');
  assert.strictEqual(d.querySelectorAll('.feedback-card').length, 2, 'new submission appears in the public wall immediately');
  assert.strictEqual(d.querySelector('#feedback-status').textContent, 'Thanks — your note is now public.');
  assert.strictEqual(d.querySelector('.feedback-card strong').textContent, 'Student', 'author is shown publicly');
  console.log('Public feedback probe — 12 checks passed');
  dom.window.close();
})().catch(error => { console.error(error); process.exitCode = 1; });
