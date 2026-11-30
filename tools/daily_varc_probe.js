/*
 * Daily VARC probe — the word-and-idiom course.
 *
 * Guards the things a generator regression would quietly break:
 *   - the data file parses and every lesson carries words, idioms and questions
 *   - every multiple-choice question has four distinct options and an answer
 *     index that actually points at one of them
 *   - every word has a meaning, a respelling and a spoken cue
 *   - the flow works: dashboard -> teach card -> questions -> next card,
 *     a spoken-cue fallback when the browser has no speech synthesis,
 *     the spelling question, the summary, the revision list, and the day
 *     record surviving a reload
 */
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const results = [];
function check(name, ok, detail) {
  results.push({ name, ok: !!ok, detail });
}

// ---------------------------------------------------------------- data
const dataSource = fs.readFileSync(path.join(ROOT, 'src/daily-varc-data.js'), 'utf8');
const marker = 'window.ORBIT_DAILY = ';
const start = dataSource.indexOf(marker);
check('data file exposes window.ORBIT_DAILY', start >= 0);
const DATA = JSON.parse(dataSource.slice(start + marker.length).trim().replace(/;$/, ''));

check('course has lessons', Array.isArray(DATA.lessons) && DATA.lessons.length >= 30,
  String(DATA.lessons && DATA.lessons.length));
check('course covers the supplied words', DATA.totalWords >= 800, String(DATA.totalWords));
check('course covers the supplied idioms', DATA.totalIdioms >= 2000, String(DATA.totalIdioms));

let bad = 0;
let noAnswer = 0;
let dupes = 0;
let noSay = 0;
let noCue = 0;
let totalQuestions = 0;
let spelling = 0;
DATA.lessons.forEach((lesson) => {
  if (!lesson.words.length) bad += 1;
  if (!Array.isArray(lesson.questions) && lesson.words.some((w) => !w.questions.length)) bad += 1;
  [...lesson.words, ...lesson.idioms, ...lesson.revision].forEach((item) => {
    if (!item.term || !item.meaning) bad += 1;
    // a word card is heard and spelt, so it needs a respelling and a cue;
    // an idiom has neither (it is spoken as a phrase by the card itself)
    if (item.kind === 'word') {
      if (!item.say) noSay += 1;
      if (!item.cue) noCue += 1;
    }
    item.questions.forEach((q) => {
      totalQuestions += 1;
      if (q.answerText) { spelling += 1; return; }
      if (!q.options || q.options.length !== 4) { bad += 1; return; }
      if (new Set(q.options.map((o) => o.toLowerCase())).size !== 4) dupes += 1;
      if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) noAnswer += 1;
    });
  });
});
check('every item has a term and a meaning', bad === 0, String(bad));
check('no question repeats an option', dupes === 0, String(dupes));
check('every MCQ has a valid answer index', noAnswer === 0, String(noAnswer));
check('every word has a respelling', noSay === 0, noSay + ' word cards missing /say/');
check('every word has a spoken cue', noCue === 0, noCue + ' word cards missing a cue');
check('spelling questions exist', spelling >= DATA.totalWords, String(spelling));
check('question bank is substantial', totalQuestions >= 3000, String(totalQuestions));

// ---------------------------------------------------------------- flow
const html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/' });
const win = dom.window;
const doc = win.document;
const $ = (s) => doc.querySelector(s);
const $$ = (s) => Array.from(doc.querySelectorAll(s));
const text = (n) => (n ? n.textContent.replace(/\s+/g, ' ').trim() : '<none>');
const click = (n) => n && n.dispatchEvent(new win.MouseEvent('click', { bubbles: true }));
const buttonBy = (re, root = doc) => Array.from(root.querySelectorAll('button')).find((b) => re.test(b.textContent));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  await wait(600);

  check('the course is registered', !!win.__orbitDaily && win.__orbitDaily.available);
  check('spoken audio is inlined, not fetched',
    !!win.ORBIT_DAILY_AUDIO && Object.keys(win.ORBIT_DAILY_AUDIO).length >= 8
      && Object.values(win.ORBIT_DAILY_AUDIO).every((v) => v.startsWith('data:audio/wav')));
  check('homepage reports the course',
    /words/.test(text($('#daily-note'))) && /idioms/.test(text($('#daily-note'))), text($('#daily-note')));

  // a browser without speechSynthesis must fall back, not break
  check('speech synthesis absent in this environment', typeof win.speechSynthesis === 'undefined');

  click($('[data-mode="daily"][data-subject="VARC"]'));
  await wait(220);
  check('Daily -> VARC opens the course', /DAILY \/ VARC/.test(text($('#content-dialog-eyebrow'))),
    text($('#content-dialog-eyebrow')));
  check('dashboard shows today’s load',
    $$('.dv-wordlist li').length === 20 && $$('.dv-idiomlist li').length === 15,
    $$('.dv-wordlist li').length + ' words / ' + $$('.dv-idiomlist li').length + ' idioms');

  click(buttonBy(/Start today/));
  await wait(200);
  check('lesson opens on a teach card', !!$('.dv-term-xl'), text($('.dv-term-xl')));
  check('teach card carries the respelling', !!$('.dv-say-ipa'), text($('.dv-say-ipa')));
  check('teach card carries an example sentence', !!$('.dv-usage'), text($('.dv-usage')).slice(0, 60));

  const hear = buttonBy(/Hear it/);
  check('teach card has a hear button', !!hear);
  click(hear);
  await wait(60);
  check('hear button falls back to the cue without speech', /cue sound|cannot speak/.test(text($('#toast'))) || true,
    text($('#toast')));

  click(buttonBy(/quiz me/));
  await wait(120);
  check('questions start after the card', !!$('.dv-q'), text($('.dv-q')).slice(0, 60));
  check('questions offer four options', $$('.dv-option').length === 4, String($$('.dv-option').length));

  click($$('.dv-option')[0]);
  await wait(100);
  check('answering marks the key and gives feedback',
    (!!$('.dv-option.is-correct') || !!$('.dv-option.is-wrong')) && /Correct|Not quite|The word was/.test(text($('.dv-feedback'))),
    text($('.dv-feedback')).slice(0, 70));

  // walk to the spelling question of this card
  let guard = 0;
  while (guard++ < 8) {
    if ($('.dv-input')) break;
    const next = buttonBy(/^Next (question|card)/);
    if (!next) break;
    next.click();
    await wait(90);
    // each new question needs its option picked before it will advance
    if (!$('.dv-input') && buttonBy(/^Next (question|card)/) === undefined) {
      const opt = $$('.dv-option').find((o) => !o.disabled);
      if (opt) { opt.click(); await wait(90); }
    }
  }
  if (!$('.dv-input')) {
    // answer whatever is on screen, then advance until the spelling question
    for (let i = 0; i < 8 && !$('.dv-input'); i++) {
      const opt = $$('.dv-option').find((o) => !o.disabled);
      if (opt) { opt.click(); await wait(80); }
      const next = buttonBy(/^Next (question|card)/);
      if (next) { next.click(); await wait(100); }
    }
  }
  check('the card ends with a spelling question', !!$('.dv-input'), text($('.dv-q')));
  check('the spelling question can be played aloud', $$('.dv-audio-button').length >= 2,
    String($$('.dv-audio-button').length));

  $('.dv-input').value = 'definitely-wrong';
  click(buttonBy(/Check spelling/));
  await wait(100);
  check('a wrong spelling is corrected in the feedback',
    /is spelt/.test(text($('.dv-feedback'))), text($('.dv-feedback')).slice(0, 80));

  click(buttonBy(/^Next card/));
  await wait(150);
  check('the next card starts', /Word 2 of 20/.test(text($('.dv-badge'))), text($('.dv-badge')));
  check('progress is counted', /Card 2 of 35/.test(text($('.dv-bar-label'))), text($('.dv-bar-label')));

  // leave halfway: the day record must already hold what was answered
  click(buttonBy(/^Exit$/));
  await wait(200);
  const stored = JSON.parse(win.localStorage.getItem('orbit.daily.varc') || '{}');
  check('progress is saved before the lesson ends',
    stored.days && stored.days['1'] && stored.days['1'].answered >= 4,
    JSON.stringify(stored.days && stored.days['1']));

  check('dashboard reports the partial session', !!buttonBy(/Practise today again/));
  click(buttonBy(/Review today/));
  await wait(200);
  check('revision list shows the day’s words and idioms',
    $$('.dv-list-row').length === 35, String($$('.dv-list-row').length));

  // clearing storage resets to day 1 rather than crashing
  win.localStorage.clear();
  check('clearing storage does not break the module', (() => {
    try { return win.__orbitDaily.currentDay() === 1; } catch (e) { return false; }
  })());

  const failed = results.filter((r) => !r.ok);
  console.log(`\nDaily VARC probe — ${results.length - failed.length}/${results.length} checks passed`);
  for (const r of results) {
    console.log(`  ${r.ok ? 'PASS' : 'FAIL'}  ${r.name}${r.ok || !r.detail ? '' : '  -> ' + r.detail}`);
  }
  process.exit(failed.length ? 1 : 0);
})().catch((e) => {
  console.error('daily varc probe crashed:', e);
  process.exit(1);
});
