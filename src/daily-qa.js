/*
 * ORBIT DAILY QA
 * The quantitative half of Daily. Daily VARC has taught words, idioms and
 * reading for 60 days; until now the QA side of the same dialog answered with
 * "Daily practice content placeholder", which is the one thing a student who
 * picked QA should never see.
 *
 *   one day   4 questions from 3 topic families, about 12 minutes
 *   60 days   a fixed syllabus (tools/build_daily_qa.py), never a shuffle
 *
 * The day number is shared with Daily VARC: both tracks count from the first
 * day the student opened either one, so "Day 9" means the same thing in both.
 * Progress is stored in the same daily record, under the "qa" track, which
 * means it rides the existing device-and-account sync without an API change.
 */
(function () {
  'use strict';

  var DATA = window.ORBIT_DAILY_QA;
  if (!DATA || !DATA.days || !DATA.days.length) return;

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var KEY = 'orbit.daily.varc';       // same record Daily VARC writes
  var TRACK = 'qa';

  // ------------------------------------------------------------------ state
  // Same read/write path as Daily VARC: an account when signed in, this device
  // otherwise. The shape is shared, so signing in on a second device brings
  // both tracks' progress with it.
  function auth() { return window.ORBIT_AUTH; }
  function signedIn() {
    var a = auth();
    return !!(a && a.isSignedIn && a.isSignedIn());
  }

  function load() {
    var candidate = null;
    var a = auth();
    try {
      if (a && a.daily && a.daily.read) candidate = a.daily.read();
    } catch (e) {}
    if (!candidate) {
      try {
        var raw = localStorage.getItem(KEY);
        candidate = raw ? JSON.parse(raw) : null;
      } catch (e) { candidate = null; }
    }
    if (candidate && typeof candidate === 'object') {
      candidate.days = candidate.days || {};
      return candidate;
    }
    return { days: {}, startedOn: null };
  }

  function save(next) {
    var a = auth();
    try {
      if (a && a.daily && a.daily.save) { a.daily.save(next); return; }
    } catch (e) {}
    try { localStorage.setItem(KEY, JSON.stringify(next)); } catch (e) {}
  }

  var state = load();

  function watchAuth() {
    var a = window.ORBIT_AUTH;
    if (!a || typeof a.subscribe !== 'function') return false;
    var lastSignature = signedIn() ? 'user' : 'guest';
    a.subscribe(function () {
      var signature = signedIn() ? 'user' : 'guest';
      if (signature === lastSignature) return;
      lastSignature = signature;
      state = load();
      if (typeof window.__orbitDailyQaRedraw === 'function') window.__orbitDailyQaRedraw();
    });
    return true;
  }
  if (!watchAuth()) {
    var watchTries = 0;
    var watchTimer = setInterval(function () {
      if (watchAuth() || ++watchTries > 40) clearInterval(watchTimer);
    }, 50);
  }

  function todayKey() {
    var now = new Date();
    return [now.getFullYear(), String(now.getMonth() + 1).padStart(2, '0'), String(now.getDate()).padStart(2, '0')].join('-');
  }

  // Day 1 is the first day the student opened the course. The record is shared
  // with Daily VARC, so state.startedOn may already be set by the VARC track —
  // which is the point: both courses stay in step.
  function currentDay() {
    if (!state.startedOn) return 1;
    var a = new Date(state.startedOn + 'T00:00:00');
    var b = new Date(todayKey() + 'T00:00:00');
    var diff = Math.round((b - a) / 86400000);
    return Math.max(1, Math.min(DATA.days.length, 1 + Math.max(0, diff)));
  }

  function dayFor(day) { return DATA.days[day - 1] || DATA.days[0]; }

  function dayRecord(day) {
    var rec = state.days[String(day)];
    if (!rec) return null;
    rec.tracks = rec.tracks || {};
    return rec;
  }
  function trackRecord(day) {
    var rec = dayRecord(day);
    return rec && rec.tracks ? rec.tracks[TRACK] || null : null;
  }
  function markStarted() {
    if (!state.startedOn) {
      state.startedOn = todayKey();
      save(state);
    }
  }

  // -------------------------------------------------------------- elements
  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }
  function button(label, cls, onClick) {
    var b = el('button', cls, label);
    b.type = 'button';
    if (onClick) b.addEventListener('click', onClick);
    return b;
  }

  // The streak counts consecutive calendar days with at least one answer.
  function streak() {
    var day = currentDay();
    var count = 0;
    for (var d = day; d >= 1; d--) {
      var rec = trackRecord(d);
      if (!rec || !rec.answered) break;
      count++;
    }
    return count;
  }

  function courseStats() {
    var done = 0, answered = 0, correct = 0;
    for (var d = 1; d <= DATA.days.length; d++) {
      var rec = trackRecord(d);
      if (rec && rec.answered) done++;
      if (rec) { answered += rec.answered || 0; correct += rec.correct || 0; }
    }
    return { done: done, answered: answered, correct: correct };
  }

  function persist(day, session) {
    var rec = state.days[String(day)] || { tracks: {} };
    rec.tracks = rec.tracks || {};
    var prev = rec.tracks[TRACK] || { answered: 0, correct: 0, wrong: [] };
    var wrong = (prev.wrong || []).slice();
    session.wrong.forEach(function (id) {
      if (wrong.indexOf(id) === -1) wrong.push(id);
    });
    // Keep the best attempt: re-sitting a day must never lower the score.
    rec.tracks[TRACK] = {
      answered: Math.max(prev.answered || 0, session.answers),
      correct: Math.max(prev.correct || 0, session.correct),
      wrong: wrong.slice(-40),
      lastSeen: todayKey()
    };
    rec.answered = Object.keys(rec.tracks).reduce(function (n, k) {
      return n + ((rec.tracks[k] && rec.tracks[k].answered) || 0);
    }, 0);
    rec.correct = Object.keys(rec.tracks).reduce(function (n, k) {
      return n + ((rec.tracks[k] && rec.tracks[k].correct) || 0);
    }, 0);
    rec.taught = true;
    state.days[String(day)] = rec;
    save(state);
  }

  // ------------------------------------------------------------ dashboard
  function renderDash(root, opts) {
    opts = opts || {};
    var day = currentDay();
    var lesson = dayFor(day);
    var rec = trackRecord(day);
    var stats = courseStats();
    var run = streak();

    root.replaceChildren();

    var head = el('div', 'dv-head');
    head.append(el('p', 'dv-eyebrow', 'DAILY QA · DAY ' + day));
    head.append(el('h3', 'dv-title', rec ? 'Today is done' : 'Today’s four questions'));
    head.append(el('p', 'dv-sub', rec
      ? 'You scored ' + rec.correct + ' of ' + rec.answered + ' today. Sit it again if you want a better score, or move on — the next day is waiting.'
      : 'Four questions from three topics, about twelve minutes. No negative marking, so attempt all of them.'));
    root.append(head);

    var grid = el('div', 'dv-stats');
    [['Day', day + ' / ' + DATA.days.length],
     ['Streak', run + (run === 1 ? ' day' : ' days')],
     ['Days done', stats.done + ' / ' + DATA.days.length],
     ['Accuracy', stats.answered ? Math.round(stats.correct / stats.answered * 100) + '%' : '—']
    ].forEach(function (pair) {
      var cell = el('div', 'dv-stat');
      cell.append(el('strong', '', pair[1]));
      cell.append(el('span', '', pair[0]));
      grid.append(cell);
    });
    root.append(grid);

    // What today actually covers, so the student knows before starting.
    var card = el('div', 'dv-card');
    var top = el('div', 'dv-card-top');
    top.append(el('span', 'dv-badge', 'TODAY’S MIX'));
    lesson.topics.forEach(function (t) { top.append(el('span', 'dv-pos-pill', t)); });
    card.append(top);
    card.append(el('p', 'dv-meaning', lesson.note));
    card.append(el('p', 'dv-usage', lesson.questions.length + ' questions · '
      + DATA.minutesPerDay + ' minutes · one topic at a time'));

    var actions = el('div', 'dv-actions');
    actions.append(button(rec ? 'Sit it again →' : 'Start today’s set →', 'solid-button', function () {
      markStarted();
      if (opts.onStart) opts.onStart(day);
    }));
    if (rec) {
      actions.append(button('Review what I missed', 'secondary-button', function () {
        if (opts.onReview) opts.onReview(day);
      }));
    }
    card.append(actions);
    root.append(card);

    // The days already behind us, newest first, so a missed day is one tap away.
    var back = [];
    for (var d = day - 1; d >= 1 && back.length < 7; d--) {
      var r = trackRecord(d);
      if (!r) continue;
      back.push('Day ' + d + ' ' + r.correct + '/' + r.answered);
    }
    if (back.length) {
      var recent = el('div', 'dv-head');
      recent.append(el('p', 'dv-list-title', 'RECENT DAYS'));
      recent.append(el('p', 'dv-sub', back.join(' · ')));
      root.append(recent);
    }

    if (opts.showBack) root.prepend(button('← All QA areas', 'mx-link', opts.onBack));
  }

  // ----------------------------------------------------------- the session
  function renderDay(root, day, onExit) {
    markStarted();
    var lesson = dayFor(day);
    var session = { answers: 0, correct: 0, wrong: [] };
    var index = 0;

    root.replaceChildren();

    var bar = el('div', 'dv-bar');
    var phase = el('span', 'dv-phase', 'DAILY QA');
    var label = el('span', 'dv-bar-label', '');
    var progress = el('div', 'dv-progress');
    var fill = el('div', 'dv-progress-fill');
    progress.append(fill);
    var quit = button('Exit', 'mx-link', function () { persist(day, session); onExit(); });
    bar.append(phase, label, progress, quit);
    root.append(bar);

    var stage = el('div', 'dv-stage');
    root.append(stage);

    function setPct(p) { fill.style.width = Math.max(2, Math.min(100, Math.round(p))) + '%'; }

    function drawQuestion() {
      var q = lesson.questions[index];
      stage.replaceChildren();
      label.textContent = 'Question ' + (index + 1) + ' of ' + lesson.questions.length;
      setPct(index / lesson.questions.length * 100);

      var card = el('div', 'dv-card');
      var top = el('div', 'dv-card-top');
      top.append(el('span', 'dv-badge', q.family));
      top.append(el('span', 'dv-pos-pill', q.topic));
      card.append(top);

      card.append(el('p', 'dv-q', q.prompt));

      var options = el('div', 'dv-options');
      var buttons = q.options.map(function (text, i) {
        var b = button('', 'dv-option', null);
        b.append(el('span', '', String.fromCharCode(65 + i) + '.  ' + text));
        b.addEventListener('click', function () { answer(i, buttons, q, card); });
        options.append(b);
        return b;
      });
      card.append(options);
      stage.append(card);
    }

    function answer(pick, buttons, q, card) {
      buttons.forEach(function (b) { b.disabled = true; });
      buttons[q.answer].classList.add('is-correct');
      var right = pick === q.answer;
      if (!right) buttons[pick].classList.add('is-wrong');
      session.answers++;
      if (right) session.correct++;
      else session.wrong.push(q.id);

      // The explanation is the teaching half of the question. It is shown
      // after every answer, right or wrong, because a lucky guess teaches
      // nothing and the trap note is worth reading either way.
      var note = el('div', 'dv-card');
      note.append(el('p', 'dv-badge', right ? 'CORRECT' : 'NOT QUITE'));
      if (q.explanation) note.append(el('p', 'dv-usage', q.explanation));
      var next = button(index + 1 < lesson.questions.length ? 'Next question →' : 'Finish the set →',
        'solid-button', function () {
          index++;
          if (index < lesson.questions.length) drawQuestion();
          else finish();
        });
      var actions = el('div', 'dv-actions');
      actions.append(next);
      note.append(actions);
      card.append(note);
      setPct((index + 1) / lesson.questions.length * 100);
    }

    function finish() {
      persist(day, session);
      stage.replaceChildren();
      label.textContent = 'Done';
      setPct(100);

      var card = el('div', 'dv-card');
      card.append(el('p', 'dv-badge', 'DAY ' + day + ' COMPLETE'));
      var pct = Math.round(session.correct / Math.max(1, session.answers) * 100);
      card.append(el('h4', 'dv-term-xl', session.correct + ' / ' + session.answers));
      card.append(el('p', 'dv-sub', pct >= 75
        ? 'Strong set. The next day builds on these topics, so come back tomorrow.'
        : pct >= 50
          ? 'Halfway there. Read the explanations you just skipped past — they are the actual lesson.'
          : 'Below half. That is fine on a first pass: the explanation is where the topic gets taught.'));

      var actions = el('div', 'dv-actions');
      actions.append(button('Back to today →', 'solid-button', onExit));
      actions.append(button('Sit it again', 'secondary-button', function () {
        root.replaceChildren();
        renderDay(root, day, onExit);
      }));
      card.append(actions);
      stage.append(card);
    }

    drawQuestion();
  }

  // ---------------------------------------------------------------- public
  window.__orbitDailyQa = {
    available: true,
    days: DATA.days.length,
    questions: DATA.totalQuestions,
    perDay: DATA.perDay,
    minutes: DATA.minutesPerDay,
    currentDay: currentDay,
    renderDash: renderDash,
    renderDay: renderDay,
    summary: function () {
      var day = currentDay();
      var rec = trackRecord(day);
      if (!rec) return 'Day ' + day + ' ready';
      return 'Day ' + day + ' · ' + rec.correct + '/' + rec.answered + ' correct';
    },
    progress: function () { return courseStats(); },
    streak: streak
  };
}());
