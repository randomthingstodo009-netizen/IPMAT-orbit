// Public-surface privacy regression probe.
// Sign-in troubleshooting details (backend URL, session state, raw provider
// errors, and a credential test action) must not be exposed in the student UI.
const fs = require('fs');
const path = require('path');
const { JSDOM } = require(require.resolve('jsdom'));

const html = fs.readFileSync(path.resolve(__dirname, '..', 'index.html'), 'utf8');
const dom = new JSDOM(html, { runScripts: 'dangerously', url: 'https://probe.test/' });
const { document } = dom.window;
const dialog = document.querySelector('#auth-dialog');
const forbidden = [
  '#auth-diag', '#auth-diag-out', '#auth-diag-toggle', '#auth-diag-copy', '#auth-diag-test',
];
const leaked = forbidden.filter((selector) => document.querySelector(selector));
const messages = [...(dialog ? dialog.querySelectorAll('.form-error, .auth-notice') : [])]
  .map((node) => node.textContent || '')
  .join(' ');
const rawDetail = /BACKEND|LAST SIGN-IN ERROR|invalid_credentials|supabase\.co/i.test(messages);
console.log(`public diagnostics privacy probe — ${forbidden.length - leaked.length + Number(!rawDetail)}/${forbidden.length + 1} checks passed`);
if (leaked.length) console.log('  FAIL  public diagnostic controls: ' + leaked.join(', '));
if (rawDetail) console.log('  FAIL  raw backend/provider detail appears in auth copy');
dom.window.close();
process.exit(leaked.length || rawDetail ? 1 : 0);
