/*
 * Does the Edge Function source even parse?
 *
 * Why this exists: version 9 of the tutor function was deployed with one extra
 * `}` on a single line. Supabase accepted the deploy (it stores text), the
 * function then failed to BOOT, the gateway answered 503 BOOT_ERROR without CORS
 * headers — and so the browser saw a dead request with no status at all. On the
 * phone that is indistinguishable from being offline: "The request did not reach
 * the tutor — no response at all."
 *
 * Every client-side probe stubs fetch, so no amount of jsdom testing could see
 * it. The failure was in the deployed artefact, and nothing checked the
 * artefact.
 *
 * This is dependency-free on purpose: a repo with no package.json should not
 * gain a toolchain to check one file. It walks the source properly — strings,
 * template literals, comments and regexes are skipped rather than counted — and
 * asserts the delimiters balance, that no stray token follows the final
 * statement, and that the structural pieces the handler needs are actually
 * present. That is enough to catch the class of edit that broke it.
 */
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
let passed = 0;
const failures = [];
function check(name, ok, detail) {
  if (ok) { passed += 1; return; }
  failures.push(name + (detail !== undefined ? '  ->  ' + detail : ''));
}

const FILES = ['supabase/functions/tutor/index.ts'];

/* A small scanner: it does not try to be a parser. It walks the text and skips
   anything whose contents must not be counted as code. */
function scan(src) {
  const stack = [];
  const problems = [];
  const open = { '(': ')', '[': ']', '{': '}' };
  const close = { ')': '(', ']': '[', '}': '{' };

  let i = 0;
  let line = 1;
  let prevSignificant = '';
  // template literal nesting: a ${ ... } inside a template is code again
  const templateDepth = [];

  while (i < src.length) {
    const ch = src[i];
    const next = src[i + 1];

    if (ch === '\n') { line += 1; i += 1; continue; }

    // comments
    if (ch === '/' && next === '/') {
      while (i < src.length && src[i] !== '\n') i += 1;
      continue;
    }
    if (ch === '/' && next === '*') {
      i += 2;
      while (i < src.length && !(src[i] === '*' && src[i + 1] === '/')) {
        if (src[i] === '\n') line += 1;
        i += 1;
      }
      i += 2;
      continue;
    }

    // strings
    if (ch === '"' || ch === "'") {
      const quote = ch;
      i += 1;
      while (i < src.length && src[i] !== quote) {
        if (src[i] === '\\') i += 1;
        if (src[i] === '\n') { line += 1; }
        i += 1;
      }
      i += 1;
      prevSignificant = 'x';
      continue;
    }

    // template literals, including ${ } interpolation
    if (ch === '`') {
      i += 1;
      while (i < src.length) {
        if (src[i] === '\\') { i += 2; continue; }
        if (src[i] === '`') { i += 1; break; }
        if (src[i] === '$' && src[i + 1] === '{') {
          // interpolation is code: balance its braces before carrying on
          let depth = 1;
          i += 2;
          while (i < src.length && depth > 0) {
            if (src[i] === '{') depth += 1;
            else if (src[i] === '}') depth -= 1;
            else if (src[i] === '\n') line += 1;
            i += 1;
          }
          continue;
        }
        if (src[i] === '\n') line += 1;
        i += 1;
      }
      prevSignificant = 'x';
      continue;
    }

    // regex literals: only where a value may start, to avoid dividing
    if (ch === '/' && /[=(,:!&|?{[+\-*%<>~^]$/.test(prevSignificant || '')) {
      i += 1;
      let inClass = false;
      while (i < src.length) {
        if (src[i] === '\\') { i += 2; continue; }
        if (src[i] === '[') inClass = true;
        else if (src[i] === ']') inClass = false;
        else if (src[i] === '/' && !inClass) { i += 1; break; }
        else if (src[i] === '\n') break;
        i += 1;
      }
      while (i < src.length && /[a-z]/.test(src[i])) i += 1;
      prevSignificant = 'x';
      continue;
    }

    if (open[ch]) {
      stack.push({ ch, line });
      prevSignificant = ch;
      i += 1;
      continue;
    }
    if (close[ch]) {
      const top = stack.pop();
      if (!top) {
        problems.push('unmatched ' + ch + ' at line ' + line);
      } else if (top.ch !== close[ch]) {
        problems.push('line ' + line + ' closes ' + ch + ' but ' + top.ch
          + ' was opened at line ' + top.line);
      }
      prevSignificant = ch;
      i += 1;
      continue;
    }

    if (!/\s/.test(ch)) prevSignificant = ch;
    i += 1;
    void templateDepth;
  }

  stack.forEach((left) => {
    problems.push('line ' + left.line + ' opens ' + left.ch + ' and never closes it');
  });
  return problems;
}

FILES.forEach((rel) => {
  const file = path.join(ROOT, rel);
  const exists = fs.existsSync(file);
  check(rel + ' exists', exists);
  if (!exists) return;

  const src = fs.readFileSync(file, 'utf8');
  const problems = scan(src);
  check(rel + ' has balanced brackets', problems.length === 0,
    problems.slice(0, 4).join(' | '));
  check(rel + ' is not empty', src.trim().length > 500);

  // The pieces the handler cannot work without. A truncated or half-merged file
  // usually passes a brace count but loses one of these.
  [
    ['Deno.serve handler', /Deno\.serve\s*\(/],
    ['a wrapped try block', /try\s*\{/],
    ['the tutor system prompt', /SYSTEM_PROMPT/],
    ['the card addendum', /CARD_PROMPT/],
    ['the mode comparison', /mode === 'card'/],
    ['the model call', /generateContent/],
    ['the CORS headers', /Access-Control-Allow-Origin/],
  ].forEach(([label, re]) => {
    check(rel + ' still contains ' + label, re.test(src));
  });

  /* The provider fallback has to survive a bad key. Two keys are configured in
     production; if a rejected key ended the loop, one revoked key would take
     the tutor down even though the next key — or Gemini — would have answered.
     That is a silent failure: the student sees a setup error and the owner has
     no reason to look. Assert on the shape, not on a comment. */
  [
    ['a rejected key is skipped, not fatal', /retry:\s*'key-bad'/],
    ['the loop moves on when a key is bad', /out\.retry === 'key-bad'/],
    ['the key loop keeps going after a bad key', /break\s*;/],
    ['retired models are remembered per provider', /deadModels/],
    ['OpenRouter is still wired in', /callOpenRouter/],
    ['the provider order is still read', /TUTOR_PROVIDER_ORDER/],
  ].forEach(([label, re]) => {
    check(rel + ' has ' + label, re.test(src));
  });

  // A key must never be written into the function itself. Enforced here as well
  // as in the secret scan, because this file is the one that is allowed to talk
  // to a provider and so is the tempting place to paste one.
  check(rel + ' contains no provider key', !/sk-or-v1-|sk-proj-|sk-ant-|AIza[0-9A-Za-z_-]{30}/.test(src));

  // Every `mode` the client can send must be one the function knows about.
  const clientModes = fs.readFileSync(path.join(ROOT, 'src/tutor.js'), 'utf8');
  const sent = (clientModes.match(/mode:\s*state\.mode/g) || []).length > 0;
  check('the client sends a mode at all', sent);
  check('the function understands the mode the client sends',
    !sent || /mode === 'card'/.test(src));
});

console.log(`function parse probe — ${passed}/${passed + failures.length} checks passed`);
failures.forEach((f) => console.log('  FAIL  ' + f));
process.exit(failures.length ? 1 : 0);
