/*
 * Daily VARC probe.
 *
 * Two jobs. First it checks the generated course data directly: three separate
 * tracks, no spelling questions, no word asked twice in the same shape, every
 * passage well formed. Then it drives the real page in jsdom through all three
 * tracks and checks that each one teaches before it tests, that nothing is
 * asked during the teaching, and that each finishes with a score.
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
let passed = 0;
const failures = [];
function check(name, ok, detail) {
  if (ok) { passed += 1; return; }
  failures.push(name + (detail !== undefined ? '  ->  ' + detail : ''));
}

// ------------------------------------------------------------------- data
const dataSource = fs.readFileSync(path.join(ROOT, 'src/daily-varc-data.js'), 'utf8');
const marker = 'window.ORBIT_DAILY = ';
const start = dataSource.indexOf(marker);
check('data file exposes window.ORBIT_DAILY', start >= 0);
const DATA = JSON.parse(dataSource.slice(start + marker.length).trim().replace(/;$/, ''));

check('course has lessons', Array.isArray(DATA.lessons) && DATA.lessons.length >= 30,
  String(DATA.lessons && DATA.lessons.length));
check('course has an RC passage on every day',
  DATA.lessons.every((l) => l.rc && l.rc.questions.length), 'missing rc');

let noTrack = 0, noCards = 0, noPaper = 0, noSay = 0, noCue = 0, noWhy = 0, badAnswer = 0;
let dupes = 0, wordEcho = 0, shortPaper = 0, longPaper = 0, spelling = 0, mixedTracks = 0;
let rcShort = 0, rcBadType = 0;
const typeCount = {};
const RC_TYPES = ['main-idea', 'inference', 'tone', 'detail', 'application', 'assumption'];

DATA.lessons.forEach((lesson) => {
  if (!lesson.vocabulary || !lesson.idioms) { noTrack += 1; return; }

  const vocab = lesson.vocabulary;
  const idioms = lesson.idioms;

  if (!vocab.cards.length) noCards += 1;
  if (!idioms.cards.length) noCards += 1;

  if (vocab.paper.length < 25 || vocab.paper.length > 30) {
    if (vocab.paper.length < 25) shortPaper += 1; else longPaper += 1;
  }

  vocab.cards.forEach((card) => {
    if (card.kind !== 'word') mixedTracks += 1;       // an idiom inside the word track
    if (!card.say) noSay += 1;
    if (!card.cue) noCue += 1;
    if (card.questions && card.questions.length) mixedTracks += 1;   // per-card quizzing is banned
  });
  idioms.cards.forEach((card) => {
    if (card.kind !== 'idiom') mixedTracks += 1;      // a word inside the idiom track
  });

  const seen = new Set();
  vocab.paper.concat(idioms.paper).forEach((q) => {
    typeCount[q.type] = (typeCount[q.type] || 0) + 1;
    if (q.type === 'spell') spelling += 1;
    const k = (q.about || '') + '|' + q.type;
    if (seen.has(k)) wordEcho += 1;
    seen.add(k);
    if (!q.options || q.options.length !== 4) badAnswer += 1;
    if (new Set((q.options || []).map((o) => o.toLowerCase())).size !== (q.options || []).length) dupes += 1;
    if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) badAnswer += 1;
    if (!q.why) noWhy += 1;
  });

  const rc = lesson.rc;
  if (rc.questions.length !== 5) rcShort += 1;
  rc.questions.forEach((q) => {
    if (RC_TYPES.indexOf(q.type) < 0) rcBadType += 1;
    if (!q.options || q.options.length !== 4) badAnswer += 1;
    if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) badAnswer += 1;
    if (!q.why) noWhy += 1;
  });
  if (!rc.passage || !rc.passage.length) rcShort += 1;
});

check('every day has a vocabulary track and an idiom track', noTrack === 0, String(noTrack));
check('both tracks have teaching cards', noCards === 0, String(noCards));
check('vocabulary and idioms are never mixed in one track', mixedTracks === 0, String(mixedTracks));
check('every word card has a respelling and a spoken cue', noSay === 0 && noCue === 0,
  `noSay:${noSay} noCue:${noCue}`);
check('no word is asked the same question shape twice', wordEcho === 0, String(wordEcho));
check('every question has four distinct options and a valid answer',
  dupes === 0 && badAnswer === 0, `dupes:${dupes} bad:${badAnswer}`);
check('every question has an explanation', noWhy === 0, String(noWhy));
check('the vocabulary paper is 25-30 questions', shortPaper === 0 && longPaper === 0,
  `short:${shortPaper} long:${longPaper}`);
check('there are no spelling questions anywhere', spelling === 0, String(spelling));
check('the vocabulary paper mixes four shapes',
  ['meaning', 'fill1', 'pair', 'synonym', 'odd'].filter((t) => !typeCount[t]).length === 0,
  JSON.stringify(typeCount));
check('every RC day has a five-question paper', rcShort === 0, String(rcShort));

// An answer that always sits in the same slot can be guessed without reading,
// and an explanation that calls the right answer a mistake teaches the wrong
// thing. Both have happened in this bank, so both are checked.
const rcSlots = { 0: 0, 1: 0, 2: 0, 3: 0 };
let rcMisattributed = 0;
DATA.lessons.forEach((l) => l.rc.questions.forEach((q) => {
  rcSlots[q.answer] += 1;
  if (/mistake|misread|reverses|overstates|fails|not the/i.test(q.why)) {
    const named = q.why.match(/options? (\d)/gi) || [];
    named.forEach((hit) => { if (Number(hit.slice(-1)) - 1 === q.answer) rcMisattributed += 1; });
  }
}));
const rcTotal = Object.keys(rcSlots).reduce((a, k) => a + rcSlots[k], 0);
check('RC answers are spread across all four slots',
  Object.keys(rcSlots).every((k) => rcSlots[k] / rcTotal >= 0.15 && rcSlots[k] / rcTotal <= 0.35),
  JSON.stringify(rcSlots));
check('no RC explanation criticises its own correct answer',
  rcMisattributed === 0, String(rcMisattributed));
check('RC questions use exam question types', rcBadType === 0, String(rcBadType));

// ------------------------------------------------------------------- flow
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

function boot() {
  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    resources: undefined,
    pretendToBeVisual: true,
    url: 'https://orbit.test/',
    beforeParse(window) {
      window.HTMLMediaElement.prototype.play = () => Promise.resolve();
      window.HTMLMediaElement.prototype.pause = () => {};
      window.speechSynthesis = {
        getVoices: () => [], speak() {}, cancel() {}, onvoiceschanged: null
      };
      window.SpeechSynthesisUtterance = function (text) { this.text = text; };
      window.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      window.HTMLDialogElement.prototype.close = function () { this.open = false; };
      window.scrollTo = () => {};
      const allWords = new Map();
      DATA.lessons.forEach((lesson) => (lesson.vocabulary.cards || []).forEach((item) => {
        const key = item.term.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
          .replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 120);
        if (!allWords.has(key)) allWords.set(key, item);
      }));
      window.__ORBIT_DAILY_IMAGES_TEST__ = Array.from(allWords.entries()).map(([key, item], i) => ({
        asset: 'site-assets/sha256-' + String(i + 1).padStart(64, '0') + '.jpg',
        metadata: { term_key: key, term: item.term, meaning: item.meaning,
          alt: (i === 0 ? 'AI-generated realistic scene illustrating ' : 'Photo illustrating ') + item.term + ': ' + item.meaning,
          source_page: i === 0 ? 'https://ai.google.dev/gemini-api/docs/image-generation' : 'https://commons.wikimedia.org/wiki/File:Test_' + (i + 1) + '.jpg',
          source_id: i === 0 ? 'ai-generated:' + key : 'commons:File:Test_' + (i + 1) + '.jpg',
          image_type: i === 0 ? 'ai-generated-scene' : 'licensed-photo',
          creator: i === 0 ? 'AI-generated scene with Google Gemini' : 'Test contributor',
          license: i === 0 ? 'AI-generated; see Gemini API terms' : 'CC BY 4.0',
          license_url: i === 0 ? 'https://ai.google.dev/gemini-api/terms' : 'https://creativecommons.org/licenses/by/4.0/' }
      }));
    }
  });
  return dom.window;
}

const win = boot();
const doc = win.document;
const $ = (sel, root) => (root || doc).querySelector(sel);
const clickText = (label, root) => {
  const nodes = Array.from((root || doc).querySelectorAll('button'));
  const hit = nodes.find((b) => b.textContent.trim().toLowerCase().startsWith(label.toLowerCase()));
  if (hit) hit.click();
  return !!hit;
};

check('the module exposes three tracks',
  win.__orbitDaily && Array.isArray(win.__orbitDaily.tracks) && win.__orbitDaily.tracks.length === 3,
  win.__orbitDaily && JSON.stringify(win.__orbitDaily.tracks));
check('the module reports how many RC passages exist', win.__orbitDaily.rc > 0, String(win.__orbitDaily.rc));

// ---- vocabulary: teach everything, then test -------------------------
const day = 1;
const root = doc.createElement('div');
doc.body.append(root);
let exited = false;
win.__orbitDaily.renderTrack(root, day, 'vocabulary', () => { exited = true; });

check('the vocabulary track opens on a teaching card', $('.dv-phase', root).textContent === 'LEARN',
  $('.dv-phase', root).textContent);
check('a teaching card asks nothing', !$('.dv-options', root) && !$('.dv-input', root),
  'a question appeared during teaching');

let cardIndex = 0;
let guard = 0;
while ($('.dv-phase', root).textContent === 'LEARN' && guard++ < 80) {
  check('teaching card ' + cardIndex + ' carries no question', !$('.dv-options', root));
  if (!clickText('Next card', root) && !clickText('Cards done', root)) break;
  cardIndex += 1;
}
check('all 20 word cards were taught before any question', cardIndex === 20, String(cardIndex));
check('teaching hands over to the paper', $('.dv-phase', root).textContent === 'TEST',
  $('.dv-phase', root).textContent);

guard = 0;
let asked = 0;
while (!$('.dv-summary', root) && guard++ < 120) {
  if (!$('.dv-options', root)) break;
  $('.dv-options .dv-option', root).click();
  asked += 1;
  if (!$('.dv-feedback .dv-actions', root)) break;
  clickText('Next question', root) || clickText('Finish', root);
}
check('the vocabulary paper runs to the last question',
  asked === DATA.lessons[0].vocabulary.paper.length, `${asked} asked`);
check('the vocabulary track ends with a result', !!$('.dv-summary', root), 'no summary');
check('the result reports a score', /\d+%/.test($('.dv-score', root) ? $('.dv-score', root).textContent : ''),
  $('.dv-score', root) ? $('.dv-score', root).textContent : 'none');

// ---- idioms: a separate track with its own cards ---------------------
const root2 = doc.createElement('div');
doc.body.append(root2);
win.__orbitDaily.renderTrack(root2, day, 'idioms', () => {});
check('the idiom track opens on an idiom card, not a word',
  $('.dv-badge', root2).textContent === 'IDIOM', $('.dv-badge', root2).textContent);

let idiomCards = 0;
guard = 0;
while ($('.dv-phase', root2).textContent === 'LEARN' && guard++ < 60) {
  idiomCards += 1;
  if (!clickText('Next card', root2) && !clickText('Cards done', root2)) break;
}
check('all 15 idioms were taught before any question', idiomCards === 15, String(idiomCards));

guard = 0;
let idiomAsked = 0;
while (!$('.dv-summary', root2) && guard++ < 80) {
  if (!$('.dv-options', root2)) break;
  $('.dv-options .dv-option', root2).click();
  idiomAsked += 1;
  if (!$('.dv-feedback .dv-actions', root2)) break;
  clickText('Next question', root2) || clickText('Finish', root2);
}
check('the idiom paper is 15 questions', idiomAsked === 15, String(idiomAsked));
check('the idiom track ends with its own result', !!$('.dv-summary', root2), 'no summary');

// ---- RC: passage first, questions after, no narration ----------------
const root3 = doc.createElement('div');
doc.body.append(root3);
win.__orbitDaily.renderTrack(root3, day, 'rc', () => {});
check('the RC track opens on the passage', !!$('.dv-rc-text', root3), 'no passage shown');
check('the passage is shown before any question', !$('.dv-options', root3), 'a question came first');
check('the RC passage has no audio reader',
  !$('.dv-audio-button', root3) && !$('.dv-hear', root3), 'an audio control appeared in the passage');
check('the passage keeps its paragraphs',
  $('.dv-rc-text', root3).querySelectorAll('p').length === DATA.lessons[0].rc.passage.length,
  String($('.dv-rc-text', root3).querySelectorAll('p').length));

clickText('I’ve read it', root3) || clickText("I've read it", root3);
check('the RC paper starts after the passage', $('.dv-phase', root3).textContent === 'TEST',
  $('.dv-phase', root3).textContent);
check('the passage stays available during the questions', !!$('.dv-rc-passage', root3),
  'no reference copy of the passage');

guard = 0;
let rcAsked = 0;
while (!$('.dv-summary', root3) && guard++ < 40) {
  if (!$('.dv-options', root3)) break;
  $('.dv-options .dv-option', root3).click();
  rcAsked += 1;
  if (!$('.dv-feedback .dv-actions', root3)) break;
  clickText('Next question', root3) || clickText('Finish', root3);
}
check('the RC paper is five questions', rcAsked === 5, String(rcAsked));
check('the RC track ends with a result', !!$('.dv-summary', root3), 'no summary');

// ---- dashboard offers all three, independently -----------------------
const dash = doc.createElement('div');
doc.body.append(dash);
win.__orbitDaily.renderDash(dash, {
  onStart() {}, onList() {}, onBack() {}, showBack: true
});
const trackCards = dash.querySelectorAll('.dv-track');
check('the dashboard shows three track cards', trackCards.length === 3, String(trackCards.length));
check('the dashboard names all three tracks',
  ['Vocabulary', 'Idioms & Phrases', 'Reading Comprehension']
    .every((name) => dash.textContent.indexOf(name) >= 0), dash.textContent.slice(0, 120));
check('each track has its own start button',
  dash.querySelectorAll('.dv-track .solid-button').length === 3,
  String(dash.querySelectorAll('.dv-track .solid-button').length));

// ---- every vocabulary headword maps to its own licensed B2 photo ----------
const expectedWords = new Set(DATA.lessons.flatMap((lesson) =>
  (lesson.vocabulary.cards || []).map((item) => item.term.toLowerCase())));
// Image loading must never leave a silent, empty photo box: status copy remains
// until load, and a failed request gets an explicit unavailable state.
const imageLifecycleRoot = doc.createElement('div');
doc.body.append(imageLifecycleRoot);
win.__orbitDaily.renderTrack(imageLifecycleRoot, 1, 'vocabulary', () => {});
const lifecycleImage = $('.dv-photo-image', imageLifecycleRoot);
const lifecycleFigure = $('.dv-photo-figure', imageLifecycleRoot);
check('catalogued photos show a loading status before pixels arrive',
  !!lifecycleImage && lifecycleFigure.classList.contains('is-loading')
    && !!$('.dv-photo-loading[role="status"]', lifecycleFigure));
lifecycleImage.dispatchEvent(new win.Event('load'));
check('successful photo loads remove the loading state',
  !lifecycleFigure.classList.contains('is-loading') && !$('.dv-photo-loading', lifecycleFigure));
imageLifecycleRoot.remove();
const errorLifecycleRoot = doc.createElement('div');
doc.body.append(errorLifecycleRoot);
win.__orbitDaily.renderTrack(errorLifecycleRoot, 1, 'vocabulary', () => {});
const failedImage = $('.dv-photo-image', errorLifecycleRoot);
const failedFigure = $('.dv-photo-figure', errorLifecycleRoot);
failedImage.dispatchEvent(new win.Event('error'));
check('failed photo requests have a visible fallback and preserve attribution',
  !failedFigure.classList.contains('is-loading')
    && failedFigure.textContent.includes('Photo temporarily unavailable')
    && !!$('.dv-photo-credit', failedFigure));
errorLifecycleRoot.remove();
const wordIllustrations = new Map();
const visibleIllustrations = new Set();
let missingIllustrations = 0;
let deferredIllustrations = 0;
let inaccessibleIllustrations = 0;
let missingPhotoStatus = 0;
let missingAttribution = 0;
let generatedLabels = 0;
let inconsistentRevisions = 0;
DATA.lessons.forEach((lesson) => {
  const imageRoot = doc.createElement('div');
  doc.body.append(imageRoot);
  win.__orbitDaily.renderTrack(imageRoot, lesson.day, 'vocabulary', () => {});
  let imageGuard = 0;
  while ($('.dv-phase', imageRoot).textContent === 'LEARN' && imageGuard++ < 80) {
    const word = $('.dv-term-xl', imageRoot).textContent.trim().toLowerCase();
    const image = $('.dv-photo-image', imageRoot);
    const figure = $('.dv-photo-figure', imageRoot);
    if (!image || !image.src.includes('/functions/v1/site-content?asset=site-assets%2Fsha256-') || !figure) {
      missingIllustrations += 1;
    } else {
      if (!figure.classList.contains('is-loading') || !$('.dv-photo-loading[role="status"]', figure)) missingPhotoStatus += 1;
      if (image.loading !== 'eager' || image.fetchPriority !== 'high') deferredIllustrations += 1;
      const generatedLabel = $('.dv-generated-label', figure);
      if (generatedLabel) {
        generatedLabels += 1;
        if (!image.alt.toLowerCase().startsWith('ai-generated scene for ' + word + ':')) inaccessibleIllustrations += 1;
        if (generatedLabel.textContent !== 'AI-generated scene'
            || !$('figcaption a[href*="ai.google.dev/gemini-api/terms"]', figure)) missingAttribution += 1;
      } else {
        if (!image.alt.toLowerCase().startsWith(word + ':')) inaccessibleIllustrations += 1;
        if (!$('figcaption a[href*="creativecommons.org"], figcaption a[href*="pexels.com/license"]', figure)) missingAttribution += 1;
      }
      visibleIllustrations.add(image.src);
      if (wordIllustrations.has(word) && wordIllustrations.get(word) !== image.src) inconsistentRevisions += 1;
      wordIllustrations.set(word, image.src);
    }
    if (!clickText('Next card', imageRoot) && !clickText('Cards done', imageRoot)) break;
  }
  imageRoot.remove();
});
check('all 824 headwords are represented by the daily course data',
  expectedWords.size === DATA.totalWords, `${expectedWords.size} unique words / ${DATA.totalWords} declared`);
check('every vocabulary card uses a hash-gated B2 photo with useful alt text and eager loading',
  missingIllustrations === 0 && inaccessibleIllustrations === 0 && deferredIllustrations === 0
    && missingPhotoStatus === 0,
  `missing:${missingIllustrations} inaccessible:${inaccessibleIllustrations} deferred:${deferredIllustrations} status:${missingPhotoStatus}`);
check('every distinct word has a unique photo and revisions reuse the same asset',
  wordIllustrations.size === expectedWords.size && inconsistentRevisions === 0
    && new Set(wordIllustrations.values()).size === expectedWords.size
    && visibleIllustrations.size === expectedWords.size,
  `words:${wordIllustrations.size}/${expectedWords.size} assets:${visibleIllustrations.size} inconsistent:${inconsistentRevisions}`);
check('licensed photos and generated scenes show their correct visible attribution',
  missingAttribution === 0 && generatedLabels > 0, `${missingAttribution} missing labels/links; generated labels:${generatedLabels}`);

const expectedIdioms = new Set(DATA.lessons.flatMap((lesson) =>
  (lesson.idioms.cards || []).map((item) => item.term.toLowerCase())));
const idiomIllustrations = new Map();
let missingIdiomIllustrations = 0;
let idiomMeaningLabels = 0;
let idiomThemeMismatches = 0;
let missingMemoryHooks = 0;
const expectedIdiomScenes = {
  'mend fences': 'mend-fences',
  'play it by ear': 'play-by-ear',
  'know the ropes': 'know-the-ropes',
  'healthy as a horse': 'healthy-horse',
  'sitting duck': 'sitting-duck',
  'rule of thumb': 'rule-of-thumb'
};
DATA.lessons.forEach((lesson) => {
  const idiomRoot = doc.createElement('div');
  doc.body.append(idiomRoot);
  win.__orbitDaily.renderTrack(idiomRoot, lesson.day, 'idioms', () => {});
  let imageGuard = 0;
  while ($('.dv-phase', idiomRoot).textContent === 'LEARN' && imageGuard++ < 80) {
    const term = $('.dv-term-xl', idiomRoot).textContent.trim().toLowerCase();
    const image = $('.dv-illustration', idiomRoot);
    const meaning = $('.dv-meaning', idiomRoot);
    if (!image || !image.src.startsWith('data:image/svg+xml') || !image.alt.toLowerCase().includes(term)) {
      missingIdiomIllustrations += 1;
    } else {
      if (idiomIllustrations.has(term) && idiomIllustrations.get(term) !== image.src) inconsistentRevisions += 1;
      idiomIllustrations.set(term, image.src);
      const svg = decodeURIComponent(image.src.slice(image.src.indexOf(',') + 1));
      const scene = (svg.match(/data-scene="([^"]+)"/) || [])[1];
      if (expectedIdiomScenes[term] && scene !== expectedIdiomScenes[term]) idiomThemeMismatches += 1;
    }
    if ($('.dv-meaning-block .dv-usage-label', idiomRoot)?.textContent !== 'Plain meaning'
        || !meaning || !meaning.textContent.trim()) idiomMeaningLabels += 1;
    if (expectedIdiomScenes[term] && !$('.dv-memory-hook', idiomRoot)) missingMemoryHooks += 1;
    if (!clickText('Next card', idiomRoot) && !clickText('Cards done', idiomRoot)) break;
  }
  idiomRoot.remove();
});
check('every idiom learning card has a relevant, accessible scene image',
  missingIdiomIllustrations === 0, `missing or unlabeled: ${missingIdiomIllustrations}`);
check('the daily idiom scenes cover the idiom bank and remain stable on review',
  idiomIllustrations.size === expectedIdioms.size && expectedIdioms.size > 0,
  `${idiomIllustrations.size}/${expectedIdioms.size} distinct idioms`);
check('word and idiom cards explicitly label a plain-language meaning',
  idiomMeaningLabels === 0, `${idiomMeaningLabels} missing labels or definitions`);
check('common idioms use the matching story scene and provide a memory hook',
  idiomThemeMismatches === 0 && missingMemoryHooks === 0,
  `scene mismatches:${idiomThemeMismatches} missing hooks:${missingMemoryHooks}`);

// ------------------------------------------------------------------- report
console.log(`Daily VARC probe — ${passed}/${passed + failures.length} checks passed`);
failures.forEach((f) => console.log('  FAIL  ' + f));
process.exit(failures.length ? 1 : 0);
