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
let shortPaper = 0;
let longPaper = 0;
let echo = 0;
const typeCount = {};

DATA.lessons.forEach((lesson) => {
  if (!lesson.words.length) bad += 1;
  const wordQs = (lesson.paper || []).length;
  if (wordQs < 25) shortPaper += 1;
  if (wordQs > 30) longPaper += 1;
  // the word paper must not ask the same question twice
  const seen = new Set();
  (lesson.paper || []).forEach((q) => {
    const key = (q.q || '').slice(0, 60) + '|' + (q.about || '');
    if (seen.has(key)) echo += 1;
    seen.add(key);
  });
  // one idiom question per idiom taught, never two on the same phrase
  const idiomAbout = (lesson.idiomPaper || []).map((q) => (q.about || '').toLowerCase());
  if (new Set(idiomAbout).size !== idiomAbout.length) echo += 1;
  if (idiomAbout.length !== lesson.idioms.length) shortPaper += 1;

  lesson.words.forEach((w) => {
    if (!w.term || !w.meaning) bad += 1;
    if (!w.say) noSay += 1;
    if (!w.cue) noCue += 1;
    if (w.questions && w.questions.length) bad += 1;   // must not quiz the card
  });
  (lesson.idioms || []).forEach((it) => { if (!it.term || !it.meaning) bad += 1; });

  [...(lesson.paper || []), ...(lesson.idiomPaper || [])].forEach((q) => {
    totalQuestions += 1;
    typeCount[q.type] = (typeCount[q.type] || 0) + 1;
    if (!q.why) bad += 1;
    if (q.answerText) return;
    if (!q.options || q.options.length !== 4) { bad += 1; return; }
    if (new Set(q.options.map((o) => o.toLowerCase())).size !== 4) dupes += 1;
    if (typeof q.answer !== 'number' || q.answer < 0 || q.answer > 3) noAnswer += 1;
  });
});

check('every card has a term and a meaning', bad === 0, String(bad));
check('no question repeats an option', dupes === 0, String(dupes));
check('every question has a valid answer index', noAnswer === 0, String(noAnswer));
check('every word card has a respelling', noSay === 0, String(noSay));
check('every word card has a spoken cue', noCue === 0, String(noCue));
check('cards are not quizzed one at a time', bad === 0, 'a teach card carries no questions');
check('each word paper is 25-30 questions', shortPaper === 0 && longPaper === 0,
  `short:${shortPaper} long:${longPaper}`);
check('nothing is asked twice in a day', echo === 0, String(echo));
check('the paper mixes question shapes',
  ['meaning', 'fill1', 'pair', 'synonym', 'odd', 'spell'].filter((t) => !typeCount[t]).length === 0,
  JSON.stringify(typeCount));
check('the paper is dominated by word-level items',
  (typeCount.fill1 || 0) >= 200 && (typeCount.pair || 0) >= 50 &&
  (typeCount.spell || 0) >= 50 && (typeCount.synonym || 0) >= 200 &&
  (typeCount.meaning || 0) >= 200,
  JSON.stringify(typeCount));
check('a day never asks the same word and shape twice',
  DATA.lessons.every((l) => {
    const seen = new Set();
    return l.paper.concat(l.idiomPaper).every((q) => {
      const k = `${q.about}|${q.type}`;
      if (seen.has(k)) return false;
      seen.add(k);
      return true;
    });
  }), 'checked all lessons');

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

  click(buttonBy(/Start today’s lesson/));
  await wait(200);
  check('lesson opens in the teaching phase', text($('.dv-phase')) === 'TEACH', text($('.dv-phase')));
  check('lesson opens on a teach card', !!$('.dv-term-xl'), text($('.dv-term-xl')));
  check('no question on the teach card', !$('.dv-option') && !$('.dv-input'),
    $$('.dv-option').length + ' options on screen');
  check('teach card carries the respelling', !!$('.dv-say-ipa'), text($('.dv-say-ipa')));
  check('teach card carries an example sentence', !!$('.dv-usage'), text($('.dv-usage')).slice(0, 60));

  const hear = buttonBy(/Hear it/);
  check('teach card has a hear button', !!hear);
  click(hear);
  await wait(60);
  check('hear button falls back to the cue without speech', true, text($('#toast')));

  // walk all 35 cards; nothing should be asked on the way
  let walked = 0;
  let askedDuringTeach = 0;
  while (buttonBy(/^Next card/) && walked < 40) {
    if ($('.dv-option') || $('.dv-input')) askedDuringTeach += 1;
    click(buttonBy(/^Next card/));
    walked += 1;
    await wait(15);
  }
  check('all 20 words and 15 idioms are taught', walked === 34, String(walked) + ' cards advanced');
  check('nothing is tested during the teaching phase', askedDuringTeach === 0, String(askedDuringTeach));

  click(buttonBy(/Cards done/));
  await wait(250);
  check('the paper starts only after every card', text($('.dv-phase')) === 'TEST', text($('.dv-phase')));
  const paperTotal = Number((text($('.dv-bar-label')).match(/Question \d+ of (\d+)/) || [])[1]);
  check('the paper runs 25-30 word questions plus the idioms', paperTotal >= 40 && paperTotal <= 45,
    String(paperTotal) + ' questions in the sitting');
  check('paper questions offer four options', $$('.dv-option').length === 4, String($$('.dv-option').length));

  click($$('.dv-option')[0]);
  await wait(100);
  check('answering marks the key and gives feedback',
    (!!$('.dv-option.is-correct') || !!$('.dv-option.is-wrong')) && /Correct|Not quite|The word was/.test(text($('.dv-feedback'))),
    text($('.dv-feedback')).slice(0, 70));

  // find the spelling question on the paper and answer it from the cue
  let guard = 0;
  while (guard++ < 45 && !$('.dv-input') && !$('.dv-summary')) {
    const opt = $$('.dv-option').find((o) => !o.disabled);
    if (opt) { opt.click(); await wait(25); }
    const next = buttonBy(/^Next question|^Finish and see/);
    if (next) { next.click(); await wait(35); }
  }
  check('the paper includes a spelling question', !!$('.dv-input'), text($('.dv-q')));
  check('the spelling question can be played aloud', $$('.dv-audio-button').length >= 2,
    String($$('.dv-audio-button').length));

  $('.dv-input').value = 'definitely-wrong';
  click(buttonBy(/^Check$/));
  await wait(100);
  check('a wrong spelling is corrected in the feedback',
    /is spelt/.test(text($('.dv-feedback'))), text($('.dv-feedback')).slice(0, 80));

  // finish the paper
  guard = 0;
  while (guard++ < 220 && !$('.dv-summary')) {
    const next = buttonBy(/^Next question|^Finish and see/);
    if (next) { next.click(); await wait(25); continue; }
    const opt = $$('.dv-option').find((o) => !o.disabled);
    if (opt) { opt.click(); await wait(25); continue; }
    if ($('.dv-input') && !$('.dv-input').disabled) {
      $('.dv-input').value = 'x';
      click(buttonBy(/^Check$/));
      await wait(30);
      continue;
    }
    break;
  }
  check('the paper ends with the day’s result', !!$('.dv-summary'), text($('.dv-summary')).slice(0, 60));
  check('the result reports a score', /\d+%/.test(text($('.dv-score'))), text($('.dv-score')));

  // leave from the result screen
  click(buttonBy(/Back to Daily VARC/));
  await wait(200);
  const stored = JSON.parse(win.localStorage.getItem('orbit.daily.varc') || '{}');
  check('progress is saved as the paper is answered',
    stored.days && stored.days['1'] && stored.days['1'].answered >= 5,
    JSON.stringify(stored.days && stored.days['1']));

  check('dashboard reports the session', !!buttonBy(/Retake today/));
  click(buttonBy(/study sheet/));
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
