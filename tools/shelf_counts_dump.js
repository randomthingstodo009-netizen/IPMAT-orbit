/* Dump the mock library as the app sees it, for tools/shelf_counts.py.
 *
 * The VARC and LRDI sectionals are not in mock-data.js: each of their scripts
 * pushes itself into DATA.practice when it loads. Counting the JSON file alone
 * therefore misses 57 of the 77 sectionals, which is exactly how the share card
 * came to promise 14 mocks while the shelf held 35. So this loads the same
 * scripts the page loads, in the same order, and prints what they produce.
 *
 * Prints one JSON object on stdout. No dependencies, no DOM: the scripts guard
 * on `window` and nothing else.
 */
'use strict';

const path = require('path');

const ROOT = path.resolve(__dirname, '..');
global.window = global;

// build.py's own list of scripts, minus the ones that only draw or run the UI.
const INJECTORS = [
  'varc-sectionals',
  'varc-sectionals-latest',
  'varc-sectionals-indore',
  'varc-sectionals-11-12',
  'varc-rc-sets',
  'varc-rc-advanced',
  'varc-fill-blanks',
  'varc-fill-blanks-2',
  'varc-fill-blanks-3',
  'varc-cloze',
  'di-sets',
  'lr-sets',
  'lrdi-topics',
];

require(path.join(ROOT, 'src', 'mock-data.js'));
for (const name of INJECTORS) {
  try {
    require(path.join(ROOT, 'src', name + '.js'));
  } catch (err) {
    // A shelf that has not been authored yet must not stop the count; it is
    // reported so a silent absence is visible rather than assumed.
    process.stderr.write(`warn: ${name} did not load (${err.message})\n`);
  }
}

const data = global.window.ORBIT_MOCK_DATA;
if (!data) {
  process.stderr.write('mock-data.js did not define ORBIT_MOCK_DATA\n');
  process.exit(1);
}

/* 1,525 questions are banked by the VARC scripts without the `section` field
   that every other question carries, because those scripts file their items by
   the practice stream instead. Anything reading the bank by section therefore
   throws a KeyError on them, which is how a page build came to depend on which
   subset of the library happened to be loaded.

   The section is recoverable exactly — all 1,525 belong to sets whose stream is
   VARC — so it is filled in here rather than defaulted at every reader. If a
   future injected question is owned by nothing, that is a real fault: it is
   reported instead of being bucketed somewhere plausible.
*/
const ownedBy = new Map();
const claim = (sections, stream) => (sections || []).forEach((section) =>
  (section.questionIds || []).forEach((id) => {
    if (!ownedBy.has(id)) ownedBy.set(id, stream);
  }));
(data.papers || []).forEach((paper) => claim(paper.sections, paper.sections && paper.sections[0] && paper.sections[0].short));
(data.practice || []).forEach((stream) => (stream.groups || []).forEach((group) =>
  (group.items || []).forEach((item) => claim(item.sections, stream.stream))));
(data.topics || []).forEach((topic) => claim(topic.sections, (topic.sections || []).map((x) => x.short).filter(Boolean).join('/')));

const bank = data.bank || {};
let filled = 0;
for (const id of Object.keys(bank)) {
  if (bank[id].section) continue;
  const stream = ownedBy.get(id);
  if (!stream) {
    process.stderr.write(`warn: ${id} is in the bank, in no paper or set, and has no section\n`);
    continue;
  }
  bank[id].section = stream;
  filled += 1;
}
process.stderr.write(`filled ${filled} section-less questions from their owning set\n`);

process.stdout.write(JSON.stringify({
  // The whole library as the app holds it, so a page can read any field the
  // app reads. Passing a hand-picked subset is what made `mocks['sources']`
  // undefined for the previous-year page.
  ...data,
  papers: data.papers || [],
  practice: data.practice || [],
  topics: data.topics || [],
  // The whole bank, as the app holds it. build_pages.py counts it by section
  // and by type, so the bodies are needed, not just the ids.
  bank,
}));
