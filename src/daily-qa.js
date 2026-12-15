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

  // ------------------------------------------------------------------ the day
  // The day number follows the student's work, not the wall clock. Day 1 stays
  // day 1 until its set is finished; the next day unlocks the moment you
  // complete one, and a missed day is simply still there tomorrow. A calendar
  // cursor punished anyone who skipped a day and rewarded leaving the tab open.
  // It is also personalised per account, because progress is per account.
  function isDayDone(day) {
    var rec = state.days[String(day)];
    if (!rec || !rec.tracks) return false;
    var keys = Object.keys(rec.tracks);
    for (var i = 0; i < keys.length; i++) {
      var t = rec.tracks[keys[i]];
      if (t && (t.answered || 0) > 0) return true;
    }
    return false;
  }

  // The first day that has not been finished. Clamped so a student who has
  // done everything rests on the last day rather than asking for a day 61.
  function currentDay() {
    var total = DATA.days.length;
    for (var d = 1; d <= total; d++) {
      if (!isDayDone(d)) return d;
    }
    return total;
  }

  function lastCompletedDay() {
    for (var d = currentDay() - 1; d >= 1; d--) {
      if (isDayDone(d)) return d;
    }
    return 0;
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
  // Consecutive FINISHED days counting back from the most recent one. It used
  // to start at currentDay(), which is now the first unfinished day — so it
  // always counted zero. The streak is about work done, which is exactly what
  // this change made the day number mean.
  function streak() {
    var count = 0;
    for (var d = lastCompletedDay(); d >= 1; d--) {
      if (!isDayDone(d)) break;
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
    // The date is recorded here, not derived later. The day number no longer
    // tracks the calendar, so "day 3" could have been finished in week 4;
    // anything that wants the real date must read this.
    if (!rec.doneOn) rec.doneOn = todayKey();
    state.days[String(day)] = rec;
    save(state);
  }

  // ------------------------------------------------------------ dashboard
  function renderDash(root, opts) {
    // The VARC module writes the same record; reload before switching tracks.
    state = load();
    opts = opts || {};
    // A specific day can be asked for, so the open/finished rows below can
    // bring the student back to a day that is not the current one.
    var day = opts.day || currentDay();
    var lesson = dayFor(day);
    var rec = trackRecord(day);
    var stats = courseStats();
    var run = streak();

    root.replaceChildren();

    var head = el('div', 'dv-head');
    head.append(el('p', 'dv-eyebrow', 'DAILY QA · DAY ' + day));
    head.append(el('h3', 'dv-title', isDayDone(day) ? 'Day ' + day + ' is done' : 'Day ' + day + ' · four questions'));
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
    top.append(el('span', 'dv-badge', 'THIS DAY’S MIX'));
    lesson.topics.forEach(function (t) { top.append(el('span', 'dv-pos-pill', t)); });
    card.append(top);
    card.append(el('p', 'dv-meaning', lesson.note));
    card.append(el('p', 'dv-usage', lesson.questions.length + ' questions · '
      + DATA.minutesPerDay + ' minutes · one topic at a time'));

    var actions = el('div', 'dv-actions');
    actions.append(button(rec ? 'Sit it again →' : 'Start day ' + day + ' →', 'solid-button', function () {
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

    // Every day is always reachable, because the day number follows work done
    // rather than the calendar: skip a day and it stays open above you. This
    // is also how a student finishes a day they left half-done.
    var open = [];
    for (var d = 1; d <= DATA.days.length; d++) {
      if (isDayDone(d)) continue;
      open.push(d);
      if (open.length >= 6) break;
    }
    if (open.length > 1) {
      var next = el('div', 'dv-head');
      next.append(el('p', 'dv-list-title', 'OPEN DAYS'));
      var row = el('div', 'dv-actions');
      open.forEach(function (d) {
        var r = trackRecord(d);
        var label = 'Day ' + d + (r && r.answered ? ' · ' + r.correct + '/' + r.answered : '');
        row.append(button(label, 'secondary-button', function () {
          markStarted();
          if (opts.onStart) opts.onStart(d);
        }));
      });
      next.append(row);
      root.append(next);
    }

    // Days already finished, newest first. They stay reopenable: a student may
    // want to see where they lost marks, or sit the set again for a better one.
    var done = [];
    for (var b = DATA.days.length; b >= 1 && done.length < 6; b--) {
      if (!isDayDone(b)) continue;
      done.push(b);
    }
    if (done.length) {
      var recent = el('div', 'dv-head');
      recent.append(el('p', 'dv-list-title', 'FINISHED DAYS'));
      var doneRow = el('div', 'dv-actions');
      done.forEach(function (b) {
        var rec2 = trackRecord(b);
        doneRow.append(button('Day ' + b + (rec2 ? ' · ' + rec2.correct + '/' + rec2.answered : ' · VARC completed'),
          'secondary-button', function () {
            if (opts.onPickDay) opts.onPickDay(b);
          }));
      });
      recent.append(doneRow);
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
      actions.append(button('Back to the days →', 'solid-button', onExit));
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
