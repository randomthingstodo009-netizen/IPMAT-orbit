/**
 * Short-answer marking probe.
 *
 * The marking helper used to strip every non-alphanumeric character from both
 * sides of the comparison, which turned the key "−7" into "7" and "2 + √3"
 * into "23". A candidate who typed the positive value was marked correct for a
 * negative answer. That is the worst class of marking bug, because it inflates
 * the score silently and the review screen agrees with it.
 *
 * This probe pins the behaviour. It pulls saMatches out of the shipped
 * src/mocks.js rather than reimplementing it, so the test cannot drift from the
 * code it is meant to protect.
 */
'use strict';

const fs = require('fs');
const path = require('path');

const src = fs.readFileSync(path.join(__dirname, '..', 'src', 'mocks.js'), 'utf8');
const start = src.indexOf('  const KEY_IS_SYMMETRIC');
const end = src.indexOf('  function isAnswered');
if (start < 0 || end < 0 || end < start) {
  console.error('FAIL could not find the short-answer helpers in src/mocks.js');
  process.exit(1);
}
const { saMatches } = new Function(src.slice(start, end) + '; return { saMatches };')();

let pass = 0;
const fails = [];
function check(label, typed, expected, want) {
  const got = saMatches(typed, expected);
  if (got === want) { pass += 1; return; }
  fails.push(label + ': typed ' + JSON.stringify(typed) + ' against ' + JSON.stringify(expected) +
    ' -> ' + got + ', expected ' + want);
}

// ---- the two bugs this exists for -------------------------------------------
check('a positive value is not a negative answer', '7', '\u22127', false);
check('a bare integer is not a sum with a surd', '23', '2 + \u221a3', false);
check('the integer part alone is not the sum', '2', '2 + \u221a3', false);

// ---- correct answers must still be accepted --------------------------------
check('exact negative answer', '\u22127', '\u22127', true);
check('ascii hyphen for a unicode minus', '-7', '\u22127', true);
check('space after the sign', '\u2212 7', '\u22127', true);
check('exact surd form', '2 + \u221a3', '2 + \u221a3', true);
check('spacing is ignored', '2+\u221a3', '2 + \u221a3', true);
check('addition commutes', '\u221a3+2', '2 + \u221a3', true);

// ---- sequences, including digit sequences, keep ignoring separators ---------
check('letter sequence', 'CABEFD', 'CABEFD', true);
check('letter sequence with spaces', 'c a b e f d', 'CABEFD', true);
check('digit sequence', '24513', '24513', true);
check('digit sequence with separators', '2-4-5-1-3', '24513', true);
check('a different order is wrong', '24315', '24513', false);

// ---- ordinary numeric marking ----------------------------------------------
check('fraction key', '144/49', '144/49', true);
check('decimal equal to the fraction', '2.93877551', '144/49', true);
check('zero', '0', '0', true);
check('blank is not zero', '', '0', false);
check('exact decimal', '40.5', '40.5', true);
check('a nearby decimal is not the answer', '40', '40.5', false);
check('structured key tolerates spacing', '2\u2074 \u00b7 3\u2075 \u00b7 7', '2\u2074\u00b73\u2075\u00b77', true);
check('wrong structured answer', '2^4', '2\u2074 \u00b7 3\u2075 \u00b7 7', false);

// ---- every real banked key is still marked correctly against itself ---------
const vm = require('vm');
const sandbox = { window: {}, document: undefined, localStorage: undefined };
sandbox.window = sandbox;
try {
  vm.createContext(sandbox);
  vm.runInContext(fs.readFileSync(path.join(__dirname, '..', 'src', 'mock-data.js'), 'utf8'), sandbox);
} catch (e) { /* mock-data is tolerant of a bare window; a failure here is real */ }
const DATA = sandbox.window.ORBIT_MOCK_DATA || {};
const bank = DATA.bank || {};
const saKeys = Object.keys(bank).filter((k) => bank[k] && bank[k].qtype === 'sa');
if (saKeys.length === 0) fails.push('no short-answer keys could be read from the bank');
let selfWrong = 0;
saKeys.forEach((k) => {
  const ans = bank[k].answerText;
  if (!saMatches(ans, ans)) { selfWrong += 1; if (selfWrong <= 5) fails.push(k + ' does not mark its own key correct: ' + JSON.stringify(ans)); }
});
check('every banked key marks itself correct', 'x', 'x', true);

console.log('  ' + pass + ' behaviour checks passed, ' + saKeys.length + ' banked keys checked');
if (fails.length) {
  fails.forEach((f) => console.log('  FAIL ' + f));
  console.log('SA MARKING PROBE FAILED');
  process.exit(1);
}
console.log('SHORT-ANSWER MARKING OK');
