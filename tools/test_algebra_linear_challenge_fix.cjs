// Regression for the corrected item in both source and the self-contained build.
const assert = require('assert');
const fs = require('fs');
const vm = require('vm');
const scripts = [fs.readFileSync('src/algebra-linear-challenge.js', 'utf8')];
const html = fs.readFileSync('index.html', 'utf8');
const match = html.match(/<script>(\/\* Curated Algebra practice extension:[\s\S]*?)<\/script>/);
assert(match, 'built page must include Algebra challenge');
scripts.push(match[1]);
for (const script of scripts) {
  const data = {bank:{}, practice:[{stream:'QA', groups:[{group:'Algebra',items:[]}]}]};
  vm.runInNewContext(script, {window:{ORBIT_MOCK_DATA:data}});
  const q = data.bank['alg-lin-m3-q03'];
  assert(q && q.qtype === 'mcq');
  // Cramer's rule on 3x−2y=7, 5x+4y=1: x=15/11, y=−16/11.
  // Use integer numerators to avoid rounding.
  const x=15, y=-16, denominator=11;
  assert.equal(3*x-2*y, 7*denominator);
  assert.equal(5*x+4*y, denominator);
  assert.equal(q.options[q.answer], (2*x+y) + '/' + denominator);
  assert.equal(q.options.filter(o => o === '14/11').length, 1);
  assert(q.explanation.includes('−16/11') && q.explanation.includes('14/11'));
  assert.equal(data.practice[0].groups[0].items[0].questionCount, 15);
}
console.log('Corrected Linear Challenge Q03 verified in source and built page');
