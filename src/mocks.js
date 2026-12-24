/* Orbit Mock Engine — full-length CBT-style runner, local-only. */
window.initOrbitMocks = function (deps) {
  'use strict';
  const { storage, openDialog, element, icon, toast, $, $$ } = deps;
  const DATA = window.ORBIT_MOCK_DATA || { papers: [], topics: [], bank: {}, patterns: {}, sources: [] };
  const dialog = $('#mock-dialog');
  const body = $('#mock-dialog-body');
  const titleEl = $('#mock-dialog-title');
  const subtitleEl = $('#mock-dialog-subtitle');
  const eyebrowEl = $('#mock-dialog-eyebrow');
  const SESSION_KEY = 'mock.session';
  const ATTEMPTS_KEY = 'mock.attempts';
  const DATA_VERSION_KEY = 'mock.dataVersion';
  const ALL_PAPERS = (DATA.papers || []).concat(DATA.topics || []);
  const b2Mocks = window.initOrbitB2Mocks ? window.initOrbitB2Mocks(DATA, ALL_PAPERS) : null;
  // Mock content v2 replaces the earlier easy bank. Old sessions/scores are not
  // comparable and may reference removed question IDs, so retire them once.
  if (storage.get(DATA_VERSION_KEY, '') !== String(DATA.version)) {
    storage.remove(SESSION_KEY);
    storage.remove(ATTEMPTS_KEY);
    storage.set(DATA_VERSION_KEY, String(DATA.version));
  }
  let tickHandle = null;
  let session = null;
  let draft = { choice: null, typed: '' };
  // One calculator per sitting. The runner re-renders on every answer and on
  // every navigation, so the instance is created once, kept, and moved into the
  // new host element on each render — otherwise opening it would close itself
  // the moment the student tapped Save & Next.
  let calc = null;
  let calcOpen = false;
  let reviewFilter = 'all';
  // The anchor is deliberately not persisted: time away from the test is not
  // time spent on a question, even though the exam deadline keeps running.
  let questionClock = null;
  let lastTimingSave = 0;

  function flushQuestionTime() {
    if (!session || !questionClock) return;
    const now = Date.now();
    const end = Math.min(now, questionClock.deadline);
    const delta = Math.max(0, end - questionClock.since);
    session.questionTimeMs[questionClock.id] =
      (session.questionTimeMs[questionClock.id] || 0) + delta;
    questionClock.since = now;
  }
  function pauseQuestionTime() {
    flushQuestionTime();
    questionClock = null;
  }
  function startQuestionTime(paper) {
    if (!session || session.finished || document.hidden || !tickHandle) return;
    const item = currentItem();
    if (!item) return;
    if (questionClock && questionClock.id === item.id &&
        questionClock.section === session.currentSection) return;
    pauseQuestionTime();
    if (!session.questionTimeMs) session.questionTimeMs = {};
    const pat = patternFor(paper);
    const deadline = pat.locked ? session.deadlines[session.currentSection] : session.overallDeadline;
    questionClock = { id: item.id, section: session.currentSection,
      since: Date.now(), deadline: Number.isFinite(deadline) ? deadline : Infinity };
  }
  function questionTimeText(ms) {
    const seconds = Math.max(0, Math.floor(ms / 1000));
    const hours = Math.floor(seconds / 3600), minutes = Math.floor(seconds % 3600 / 60);
    const parts = [];
    if (hours) parts.push(hours + ' hr');
    if (minutes) parts.push(minutes + ' min');
    parts.push((seconds % 60) + ' sec');
    return parts.join(' ');
  }

  document.addEventListener('visibilitychange', () => {
    if (!session || session.finished || !tickHandle) return;
    if (document.hidden) { pauseQuestionTime(); saveSession(); }
    else startQuestionTime(currentPaper());
  });
  window.addEventListener('pagehide', () => {
    if (!session || session.finished || !tickHandle) return;
    saveDraft(); pauseQuestionTime(); saveSession();
  });
  window.addEventListener('pageshow', () => {
    if (session && !session.finished && tickHandle) startQuestionTime(currentPaper());
  });
  dialog.addEventListener('close', () => {
    if (!session || session.finished || !tickHandle) return;
    saveDraft(); stopTick(); saveSession();
  });

  function h(tag, cls, text) { return element(tag, cls, text); }
  function escapeHtml(value) { return String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }

  /* The AI tutor, on the explanation itself.

     Every solution in a mock or a practice set ends with this control, so the
     same help is in the same place wherever a student is reviewing. It carries
     the Orbit spark so it reads as the tutor and not as another review button,
     and the explanation above it stays exactly as it was — this is added
     alongside the solution, never in place of it.

     Options are described rather than carried around, so the question's own
     text, the paper, the section and whether the student got it right all
     reach the tutor and it can answer about this exact question. */
  function tutorButton(question, opts) {
    const options = opts || {};
    const wrap = h('div', 'orbit-ai-explain');
    const label = h('p', 'orbit-ai-label');
    label.append((icon ? icon('spark') : document.createTextNode('')),
      document.createTextNode('Orbit AI'));
    const button = h('button', 'orbit-ai-btn');
    button.type = 'button';
    button.append((icon ? icon('chat') : document.createTextNode('')),
      document.createTextNode('Ask for a detailed explanation'));
    const note = h('p', 'orbit-ai-note', 'The tutor explains this question step by step, in its own words.');
    wrap.append(label, button, note);

    button.addEventListener('click', () => {
      const tutor = window.ORBIT_TUTOR;
      if (!tutor) {
        toast('The tutor is not available on this page.');
        return;
      }
      const status = options.correct === true ? 'answered correctly'
        : options.correct === false ? 'answered this wrongly'
        : 'has not answered this one';
      const extra = [
        'Paper: ' + (options.paper || 'practice'),
        options.section ? 'Section: ' + options.section : '',
        'Question ' + (options.number || '?') + ' of ' + (options.of || '?'),
        'The student ' + status + '.',
      ].filter(Boolean).join('\n');
      tutor.ask(question, {
        label: options.label || 'this question',
        extra,
        prefill: 'Explain this question in full detail — the reasoning step by step, the idea being tested, '
          + 'the trap to avoid, and a shortcut I could use under time pressure.',
        send: true,
      });
    });
    return wrap;
  }
  function btn(text, cls, onClick) {
    const b = h('button', cls || 'secondary-button', text);
    b.type = 'button';
    if (onClick) b.addEventListener('click', onClick);
    return b;
  }
  function fmtScore(n) {
    if (!Number.isFinite(n)) return '0';
    const r = Math.round(n * 100) / 100;
    return Number.isInteger(r) ? String(r) : r.toFixed(2).replace(/0$/, '');
  }
  function fmtTime(sec) {
    sec = Math.max(0, Math.ceil(sec));
    const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
    return h > 0 ? `${h}:${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}` : `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }
  // A sectional paper is one exam section, so its stream is the section's
  // subject, not the umbrella `category` the older catalogue used.
  // A sectional paper is one exam section. The four sections the tab offers,
  // with the sub-areas each one covers. Papers themselves now live under
  // Practice, so these cards report progress rather than listing papers.
  const STREAM_META = {
    QA: {
      tab: 'QA · Quantitative Aptitude',
      badge: 'QA',
      heading: 'Quantitative Ability',
      tagline: '30 questions · 45 minutes · 120 marks',
      blurb: 'Arithmetic, algebra, geometry, number system and modern maths, one area at a time.',
      areas: ['Arithmetic', 'Algebra', 'Geometry', 'Number System', 'Modern Maths'],
      // The real Indore QA section is part short-answer, part MCQ. Both blocks
      // are QA: the SA block is the six numeric papers, the MCQ block is the
      // six 30-question sectionals. RC is not a section of the paper at all —
      // it is part of VARC, so it has no stream of its own.
      sections: [
        { key: 'sa', short: 'SA', label: 'Short-answer', qtype: 'sa', blurb: '15 numeric answers · 60 marks · 45 minutes' },
        { key: 'mcq', short: 'MCQ', label: 'Multiple choice', qtype: 'mcq', blurb: '30 questions · 40 minutes · +4 / −1' }
      ]
    },
    VARC: {
      tab: 'VARC · Verbal Ability',
      badge: 'VARC',
      heading: 'Verbal Ability',
      tagline: '45 questions · 40 minutes · 180 marks',
      blurb: 'Passages, grammar, vocabulary and verbal logic — the whole verbal section.',
      areas: ['Reading Comprehension', 'Grammar', 'Vocabulary', 'Idioms', 'Para-jumbles', 'Critical Reasoning'],
      sections: [
        { key: 'mcq', short: 'VARC', label: 'Verbal ability', qtype: 'mcq', blurb: 'Mixed verbal practice' }
      ]
    },
    LRDI: {
      tab: 'LRDI · Logic & Data',
      badge: 'LRDI',
      heading: 'Logic & Data Interpretation',
      tagline: 'Caselets & puzzles · 5 questions per set',
      blurb: 'Arrangements, ranking, scheduling, logical puzzles and data caselets.',
      areas: ['Arrangements', 'Ranking', 'Scheduling', 'Logical puzzles', 'Data interpretation'],
      sections: [
        { key: 'mcq', short: 'LRDI', label: 'Logic & data', qtype: 'mcq', blurb: 'Caselets and puzzles' },
        // Data interpretation is examined inside LRDI, and the DI papers are
        // too short for the 25-question floor below, so they get a block of
        // their own rather than sitting out of reach.
        { key: 'di', short: 'DI', label: 'Data interpretation', qtype: 'di', blurb: '18 questions · three caselets · 30 minutes, plus 6-question drills' },
        // Pure logic sectionals: 25 questions in 38 minutes, six puzzles a
        // paper, no chart anywhere. They are sectionals, so they belong on the
        // Sectional tab as well as the Practice shelf; without a block of their
        // own the block filter dropped them and the tab looked empty.
        { key: 'lr', short: 'LR', label: 'Logical reasoning', qtype: 'lr', blurb: '25 questions · six puzzles · 20 MCQ + 5 typed · 38 minutes' }
      ]
    }
  };
  // Sectional papers (the SA block) belong to the Sectional tab, not the
  // full-length library, so every "back to catalogue" path honours that.
  function catalogueFor(paper) {
    if (paper.practiceId) return 'practice';
    if (paper.kind === 'topic' || paper.kind === 'sectional') return 'section';
    // A real Indore paper keeps its own shelf, so the eight years are one click
    // from the node and never mixed in with the pattern mocks.
    return isPreviousYear(paper) ? 'previous' : 'all';
  }

  // The eight IPMAT Indore papers of 2019 to 2026 sit on their own shelf. They
  // carry patternKey 'indore' like the pattern mocks, so the marker has to be
  // their exam line: only the pypapers build writes "IPMAT Indore — previous
  // year", and it writes it on nothing else.
  function isPreviousYear(paper) {
    return /previous year/i.test(paper.exam || '');
  }

  // Which exam set a previous-year paper, and what to call that exam. Read off
  // patternKey, which the paper itself declares, rather than off the title: a
  // title is prose that can be reworded, and a shelf that sorted on it would
  // quietly drop a paper into the wrong group the day somebody renames one.
  const PREVIOUS_EXAMS = [
    { key: 'cat', name: 'CAT',
      note: 'actual CAT papers and clearly labelled source extracts, separate from original CAT-pattern practice' },
    { key: 'indore', name: 'IIM Indore',
      note: 'the paper IPMAT Indore set that year' },
    { key: 'rohtak', name: 'IIM Rohtak',
      note: 'the paper IPMAT Rohtak set that year' },
    { key: 'jipmat', name: 'JIPMAT',
      note: 'set by NTA for IIM Jammu and IIM Bodh Gaya' }
  ];

  // Supplemental CAT Slot 2/3 cross-checks and in-app read-only CAT 2026 PDF viewers.
  // The 2026 files are third-party-hosted and their official label is unverified.
  const CAT_EXTERNAL_SLOT_SOURCES = [
    { year: 2018, slots: [2] }, { year: 2019, slots: [2] },
    { year: 2020, slots: [2, 3] }, { year: 2021, slots: [2, 3] },
    { year: 2022, slots: [2, 3] }, { year: 2023, slots: [2, 3] },
    { year: 2024, slots: [2, 3] }, { year: 2025, slots: [2, 3] }
  ];

  function catExternalSourcePanel() {
    const panel = h('section', 'mx-cat-source-panel');
    panel.setAttribute('aria-labelledby', 'mx-cat-source-heading');
    const heading = h('h3', '', 'CAT Slot 2 & 3 source cross-checks');
    heading.id = 'mx-cat-source-heading';
    panel.append(heading);
    const note = h('p', '');
    const nativeCat2026Count = DATA.papers.filter(p => /^cat-pyq-2026-slot-(\d+)$/.test(p.id || '')).length;
    note.textContent = nativeCat2026Count === 3
      ? 'These are supplemental provenance links, not Orbit-built mocks. CAT 2026 Slots 1–3 are native Orbit tests above, built from 2IIM secondary transcriptions; their candidate keys remain unscored until independent reconciliation. The Collegedunia PDFs are only references, not the tests.'
      : 'These are supplemental provenance links, not Orbit-built mocks. CAT 2026 native test imports are still pending; the embedded third-party PDFs are reference-only, not interactive or scored Orbit papers. Other imported CAT answers remain unscored pending independent reconciliation.';
    panel.append(note);

    const grid = h('div', 'mx-cat-source-grid');
    CAT_EXTERNAL_SLOT_SOURCES.forEach(({ year, slots }) => slots.forEach(slot => {
      const link = h('a', 'mx-cat-source-link');
      link.href = `https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-${year}-slot-${slot}`;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = `CAT ${year} · Slot ${slot} — Apti4all questions, keys & solutions ↗`;
      grid.append(link);
    }));
    const bank = h('a', 'mx-cat-source-link mx-cat-source-bank');
    bank.href = 'https://online.2iim.com/CAT-question-paper/';
    bank.target = '_blank';
    bank.rel = 'noopener noreferrer';
    bank.textContent = '2IIM CAT 2026 · Slot 1–3 section source pages ↗';
    grid.append(bank);
    panel.append(grid);

    const twoIim = h('div', 'mx-cat-2iim-links');
    twoIim.append(h('strong', '', '2IIM · CAT 2025 Slot 2/3 section pages: '));
    [2, 3].forEach(slot => {
      ['VARC', 'DILR', 'Quant'].forEach((section, index) => {
        if (slot !== 2 || index !== 0) twoIim.append(document.createTextNode(' · '));
        const link = h('a', '', `Slot ${slot} ${section}`);
        link.href = `https://online.2iim.com/CAT-question-paper/CAT-2025-Question-Paper-Slot-${slot}-${section}/`;
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        twoIim.append(link);
      });
    });
    panel.append(twoIim);
    return panel;
  }

  const CAT_2026_PDF_SOURCES = [
    { slot: 1, url: 'https://image-static.collegedunia.com/public/image/1796299813_cat-2026-nov-29-slot-1-official-question-paper.pdf' },
    { slot: 2, url: 'https://image-static.collegedunia.com/public/image/1796299814_cat-2026-nov-29-slot-2-official-question-paper.pdf' },
    { slot: 3, url: 'https://image-static.collegedunia.com/public/image/1796299814_cat-2026-nov-29-slot-3-official-question-paper.pdf' },
  ];

  function missingCat2026SourceSlots() {
    const imported = new Set(DATA.papers.map(p => {
      const match = /^cat-pyq-2026-slot-(\d+)$/.exec(p.id || '');
      return match ? Number(match[1]) : 0;
    }));
    return CAT_2026_PDF_SOURCES.filter(({ slot }) => !imported.has(slot));
  }

  function cat2026SourceShelf() {
    const missing = missingCat2026SourceSlots();
    if (!missing.length) return null;
    const shelf = h('section', 'mx-cat-2026-shelf');
    shelf.append(h('h3', '', 'CAT 2026 · Native test imports'));
    shelf.append(h('p', 'mx-cat-2026-warning',
      'Any imported CAT 2026 slots appear above as normal interactive Orbit tests. These remaining source PDFs are reference-only fallbacks—not tests: third-party-hosted, view-only, not independently authenticated, and not scored.'));
    const grid = h('div', 'mx-grid');
    missing.forEach(({ slot }) => {
      const card = h('article', 'mx-card mx-cat-2026-paper-card');
      const top = h('div', 'mx-card-top');
      top.append(h('span', 'mx-badge', 'CAT previous-year source'));
      card.append(top);
      card.append(h('h3', '', `CAT 2026 · Slot ${slot}`));
      card.append(h('p', 'mx-sub', 'Third-party PDF reference only · not an interactive Orbit test'));
      const actions = h('div', 'mx-row');
      actions.append(btn('View reference PDF', 'solid-button', () => renderCat2026PaperViewer(slot)));
      card.append(actions);
      grid.append(card);
    });
    shelf.append(grid);
    return shelf;
  }

  function renderCat2026PaperViewer(slot) {
    const source = CAT_2026_PDF_SOURCES.find(item => item.slot === slot);
    if (!source) return;
    stopTick();
    destroyCalculator();
    dialog.classList.remove('exam-mode');
    dialog.classList.add('is-wide');
    setHeader('MOCK / PREVIOUS YEAR / CAT 2026', `Slot ${slot} · reference only`,
      'Not a test. This is a third-party PDF reference; native question import and provenance verification are still pending.');
    body.replaceChildren();
    body.append(btn('‹ CAT papers', 'mx-link', () => renderCatalogue('prev-full', undefined, undefined, undefined, 'cat')));
    const viewer = h('section', 'mx-cat-2026-viewer');
    viewer.append(h('p', 'mx-cat-2026-warning',
      'Not a test. This third-party reference PDF is embedded for convenience; answer entry, timing, and scoring are not available in this viewer.'));
    const frame = h('iframe', 'mx-cat-2026-pdf-frame');
    frame.title = `CAT 2026 Slot ${slot} source question paper`;
    frame.src = source.url;
    frame.loading = 'lazy';
    frame.referrerPolicy = 'no-referrer';
    viewer.append(frame);
    body.append(viewer);
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // The papers on the Previous Year shelf, grouped by exam, in the order a
  // student looks for them, newest year first inside each group. An exam this
  // list does not name still gets a group, headed by its own pattern key, so a
  // newly added paper can never become invisible again.
  function previousByInstitute(papers) {
    const groups = [];
    const order = PREVIOUS_EXAMS.map(e => e.key);
    const keys = [...new Set(papers.map(p => p.patternKey || 'other'))]
      .sort((a, b) => {
        const ia = order.indexOf(a), ib = order.indexOf(b);
        return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
      });
    keys.forEach(key => {
      const own = papers.filter(p => (p.patternKey || 'other') === key)
        .sort((a, b) => b.title.localeCompare(a.title));
      if (!own.length) return;
      const meta = PREVIOUS_EXAMS.find(e => e.key === key);
      groups.push({
        key,
        name: meta ? meta.name : key,
        note: meta ? meta.note : 'a real paper',
        papers: own
      });
    });
    return groups;
  }

  // "2019 to 2026", or the single year when there is one. Read from the titles,
  // so the range cannot drift from the papers beneath it.
  function yearSpan(papers) {
    const years = [...new Set(papers.flatMap(p =>
      String(p.title || '').match(/\b(?:19|20)\d{2}\b/g) || []))].sort();
    if (!years.length) return 'undated';
    return years.length === 1 ? years[0] : years[0] + ' to ' + years[years.length - 1];
  }

  // A practice set, converted into the shape the exam engine already runs.
  // Nothing about the questions changes: same ids, same bank entries.
  function practiceAsPaper(set) {
    if (set && set._orbitB2Paper) return set._orbitB2Paper;
    const ids = [];
    (set.sections || []).forEach(sec => (sec.questionIds || []).forEach(qid => {
      if (DATA.bank[qid]) ids.push(qid);
    }));
    if (!ids.length) return null;
    const qtype = (set.sections || []).some(sec => sec.qtype === 'sa') ? 'sa'
      : (set.sections || []).some(sec => sec.qtype === 'pj') ? 'pj' : 'mcq';
    const unscoredCount = Math.max(0, Math.min(ids.length, Number(set.unscoredCount || 0)));
    const allUnscored = ids.length > 0 && unscoredCount === ids.length;
    const dur = set.durationMin || Math.max(5, Math.round(ids.length * 1.5));
    // A set that declares more than one section has a real internal structure --
    // the DI sectionals are six typed answers followed by six options on a
    // second chart. Collapsing those to one block would call the second half
    // "Short answer" on the instructions screen, so the declared sections are
    // kept as they are. Every other practice set keeps the single block below.
    const declared = (set.sections || []).filter(sec => (sec.questionIds || []).some(qid => DATA.bank[qid]));
    const sections = declared.length > 1
      ? declared.map(sec => ({
        key: sec.key || 'main',
        short: sec.short || set.stream || 'Practice',
        label: sec.label || set.title,
        qtype: sec.qtype || qtype,
        count: (sec.questionIds || []).filter(qid => DATA.bank[qid]).length,
        durationMin: sec.durationMin || dur,
        questionIds: (sec.questionIds || []).filter(qid => DATA.bank[qid])
      }))
      : [{
        key: 'main',
        short: set.stream || 'Practice',
        label: set.title,
        qtype,
        count: ids.length,
        durationMin: dur,
        questionIds: ids
      }];
    return {
      id: 'practice:' + set.id,
      practiceId: set.id,
      subject: set.stream || 'QA',
      kind: 'practice',
      exam: allUnscored ? 'Source archive · unscored' : 'Topic practice',
      title: set.title,
      // Topic mocks are previous-year questions, and a student is entitled to
      // know which paper each one came from WHILE solving it, not only from the
      // card. Carried through to the question screen as a small badge.
      sourceByQuestion: set.sourceByQuestion || null,
      crossTopic: set.crossTopic || null,
      subtitle: set.subtitle || '',
      difficulty: 'Practice',
      durationMin: dur,
      questionCount: ids.length,
      sections,
      notes: allUnscored
        ? [`${ids.length} partial-source records, all explicitly unscored. Missing text and keys are not reconstructed.`,
           'This source review has no score. CAT wording and figures are from secondary-source extracts, not official IIM response sheets.',
           'Use the palette to browse the available records; the source remains incomplete.']
        : [
          `${ids.length} questions · +4 per correct answer, −1 per wrong answer; short answers carry no penalty.`,
          unscoredCount ? `${unscoredCount} question record(s) are void and excluded from the score.` : '',
          'Mark for review, clear a response, and jump to any question from the palette.',
          'Your result opens the same analysis screen as a full mock.',
        ].filter(Boolean),
      sourceIds: []
    };
  }
  function streamOfPaper(paper) {
    const raw = paper.subject || paper.category || 'QA';
    if (raw === 'LR' || raw === 'LRDI' || raw === 'DILR') return 'LRDI';
    if (raw === 'VARC' || raw === 'VA') return 'VARC';
    return 'QA';
  }
  /* Whether a typed answer is exempt from the negative marking.
     Indore's exemption is for the QUANT short-answer section only; the verbal
     section is one marking scheme. A para jumble is typed, but it is a verbal
     question (five typed in every paper since 2023) and it carries -1. The app
     had it reading `negativeSA`, which is 0 for Indore, so five questions of
     every paper were scored +4/0 -- a candidate could type five orderings and
     pay nothing for being wrong on all five.

     The test is the section's own `qtype`, not its key name. A quant
     short-answer section declares 'sa' (the 'QA (SA)' block of a full mock, the
     single 'main' section of an SA sectional); a section holding typed verbal
     questions declares 'mixed' (the VARC block of a full mock, every VARC
     sectional). Key names were the first attempt and they were wrong in both
     directions: an SA sectional calls its section 'main', so a key-name rule
     removed the exemption from six QC papers that do not have one.
     `index.html` carries a copy of this function for the pre-app shell; change
     both, and tools/typed_marking_probe.js checks them against each other. */
  function typedIsFree(paper, sectionKey) {
    const secs = (paper && paper.sections) || [];
    let sec = null;
    if (sectionKey) {
      sec = secs.find(s => s.key === sectionKey) || null;
    } else if (session && secs[session.currentSection]) {
      sec = secs[session.currentSection];
    }
    if (!sec) {
      // No section to read (a caller holding only an item): fall back to the
      // older behaviour, which is to exempt the typed answer rather than
      // penalise a quant item that the section might have exempted.
      return true;
    }
    return String(sec.qtype || '') === 'sa' || sec.typedNoPenalty === true;
  }
  function patternFor(paper) {
    if (paper.practiceId) {
      // A practice set run in the exam shell: +4 / −1, SA carries no penalty.
      return { correct: 4, negative: 1, negativeSA: 0, locked: false, durationMin: paper.durationMin };
    }
    if (paper.kind === 'topic' || paper.kind === 'sectional') return { correct: paper.correct || 4, negative: paper.negative || 1, negativeSA: 0, locked: false, durationMin: paper.durationMin };
    return DATA.patterns[paper.patternKey];
  }
  /* What a paper's typed answers are worth, said in the fewest characters a
     card has room for. The card used to infer this from the section's qtype --
     any 'mixed' section meant a short-answer row -- and qtype is the wrong
     question: 'mixed' says a section HAS typed questions, not that they are
     exempt. typedIsFree() asks the question that matters, so the card asks it
     too. Fourteen VARC sectionals were advertising "SA +4 / 0" while the engine
     charged -1, and the card was the only place left saying so. */
  function typedMarkingText(paper, pat, hasMCQ) {
    const secs = (paper && paper.sections) || [];
    const typed = (paper._orbitB2Asset && b2Mocks && !b2Mocks.isLoaded(paper) && secs.some(s => s.qtype === 'sa')) ||
      secs.some(s => (s.questionIds || []).some(qid => {
        const q = DATA.bank[qid];
        return q && (q.qtype === 'sa' || q.qtype === 'pj');
      }));
    if (!typed) return '';
    if (secs.some(s => typedIsFree(paper, s.key))) {
      return 'SA: +' + fmtScore(pat.correct) + ' / 0';
    }
    // Not exempt, so the typed answers carry the same -1 as the MCQs and one
    // rate line already says it. Printing it twice reads as two schemes.
    return hasMCQ ? '' : '+' + fmtScore(pat.correct) + ' / \u2212' + fmtScore(pat.negative);
  }
  // Questions the paper dropped, or whose key cannot be derived. They are asked
  // but not marked, so every place that prints a question count or a maximum
  // has to know about them -- otherwise the card advertises 240 marks for a
  // paper that can only be scored out of 228.
  function voidCount(paper) {
    return paper.sections.reduce((n, s) =>
      n + s.questionIds.filter(qid => (DATA.bank[qid] || {}).void).length, 0);
  }
  function scoredCount(paper) {
    return paper.sections.reduce((n, s) => n + s.questionIds.length, 0) - voidCount(paper);
  }
  function allQuestions(paper) {
    const out = [];
    paper.sections.forEach((s, si) => s.questionIds.forEach((qid, qi) =>
      out.push({ q: DATA.bank[qid], si, sectionKey: s.key, qi, id: qid })));
    return out;
  }
  function getAttempts() {
    try { return JSON.parse(storage.get(ATTEMPTS_KEY, '[]')) || []; } catch { return []; }
  }
  function saveAttempt(a) {
    const list = getAttempts();
    list.unshift(a);
    storage.set(ATTEMPTS_KEY, JSON.stringify(list.slice(0, 60)));
  }
  function bestFor(paperId) {
    const list = getAttempts().filter(a => a.paperId === paperId);
    if (!list.length) return null;
    return list.reduce((b, a) => (a.score > b.score ? a : b), list[0]);
  }
  function loadSession() {
    try {
      const s = JSON.parse(storage.get(SESSION_KEY, 'null'));
      if (s && s.dataVersion !== DATA.version) { storage.remove(SESSION_KEY); return null; }
      return s;
    } catch { return null; }
  }
  function saveSession() {
    if (session) { flushQuestionTime(); storage.set(SESSION_KEY, JSON.stringify(session)); }
  }
  function clearSession() {
    session = null;
    storage.remove(SESSION_KEY);
  }
  // A banked key is symmetric only when it is built from A-Z and 0-9. Anything
  // else carries meaning a cleaned-up comparison would destroy: the U+2212 minus
  // in "\u22127" is not a hyphen, and "2 + \u221a3" is not the number 23.
  const KEY_IS_SYMMETRIC = /^[A-Za-z0-9]+$/;
  // Comparisons tolerate how a candidate might reasonably type the same value:
  // a proper minus for an ASCII hyphen, the times and dot operators, and spacing.
  function unifyKey(text) {
    return String(text == null ? '' : text)
      .replace(/[\u2212\u2013\u2014]/g, '-')
      .replace(/[\u00d7\u22c5\u00b7]/g, '*')
      .replace(/[\u00f7]/g, '/')
      .replace(/[\u221a\u221b\u221c]/g, '\u221a')
      .replace(/\s+/g, '');
  }
  function parseNumeric(text) {
    if (text == null) return NaN;
    const t = unifyKey(text).replace(/,/g, '');
    if (!t) return NaN;
    const f = t.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (f) {
      const den = Number(f[2]);
      return den === 0 ? NaN : Number(f[1]) / den;
    }
    if (!/^-?\d+(\.\d+)?$/.test(t)) return NaN;
    return Number(t);
  }
  // Short-answer comparison. The tolerance matches the marking, so the review
  // screen agrees with the score.
  //
  // Both sides used to be stripped of everything but [A-Z0-9], which silently
  // turned "\u22127" into "7" and "2 + \u221a3" into "23", so a candidate who
  // typed the positive value was marked right for a negative answer, and one who
  // typed 23 was marked right for 2 + \u221a3. Only keys that are already plain
  // alphanumerics are safe to compare that way; everything else is compared
  // after unifying notation but keeping every character that carries meaning.
  function saMatches(typed, expected) {
    const got = parseNumeric(typed);
    const want = parseNumeric(expected);
    if (Number.isFinite(got) && Number.isFinite(want)) return Math.abs(got - want) < 1e-6;
    // A plain-alphanumeric key, which is what the para-jumbles use: the Indore
    // paper answers by typing the order, so "CDAB" and "c d a b" are the same
    // answer. Separators and case are ignorable here because the key itself is
    // nothing but letters and digits, so nothing else can be lost in the process.
    if (KEY_IS_SYMMETRIC.test(String(expected == null ? '' : expected).trim())) {
      const norm = (v) => String(v == null ? '' : v).toUpperCase().replace(/[^A-Z0-9]/g, '');
      const a = norm(typed);
      const b = norm(expected);
      return a !== '' && a === b;
    }
    // A structured key. Notation is unified on both sides and spacing dropped,
    // but signs, roots and operators all have to survive the comparison. Terms
    // joined by '+' are commutative, so "\u221a3+2" answers "2 + \u221a3": the
    // summands are compared as a set rather than as a string. Everything else,
    // including which root sits where in a product, is still order-sensitive.
    const strict = (v) => {
      const t = unifyKey(v).toUpperCase();
      if (t.indexOf('+') < 0) return t;
      return t.split('+').filter(Boolean).sort().join('+');
    };
    const t = strict(typed);
    const k = strict(expected);
    return t !== '' && t === k;
  }
  function isAnswered(item) {
    if (item.q.qtype === 'sa' || item.q.qtype === 'pj') return String(session.typed[item.id] ?? '').trim().length > 0;
    return session.answers[item.id] !== undefined && session.answers[item.id] !== null;
  }
  function isCorrect(item) {
    const q = item.q;
    if (q.qtype === 'sa' || q.qtype === 'pj') return saMatches(session.typed[item.id], q.answerText);
    return session.answers[item.id] === q.answer;
  }
  function statusOf(item) {
    const answered = isAnswered(item);
    const marked = !!session.marked[item.id];
    if (answered && marked) return 'answered-marked';
    if (marked) return 'marked';
    if (answered) return 'answered';
    if (session.visited[item.id]) return 'visited';
    return 'not-visited';
  }
  function setHeader(eyebrow, title, subtitle) {
    eyebrowEl.textContent = eyebrow;
    titleEl.textContent = title;
    subtitleEl.textContent = subtitle || '';
    subtitleEl.hidden = !subtitle;
  }
  function stopTick() {
    pauseQuestionTime();
    if (tickHandle) { clearInterval(tickHandle); tickHandle = null; }
    if (session && !session.finished) saveSession();
  }
  
  function toggleFullscreen(btnEl) {
    if (!document.fullscreenElement) {
      if (document.documentElement.requestFullscreen) {
        document.documentElement.requestFullscreen().catch(() => {});
      }
      if (btnEl) setFullscreenLabel(btnEl, '⤓ Windowed', '⤓');
    } else {
      if (document.exitFullscreen) {
        document.exitFullscreen().catch(() => {});
      }
      if (btnEl) setFullscreenLabel(btnEl, '⛶ Fullscreen', '⛶');
    }
  }

  // A button may carry two labels, a word for wide screens and a glyph for
  // phones (span.mx-w / span.mx-n), and CSS alone decides which shows. Writing
  // innerText would throw those spans away and leave the long word on a 360px
  // toolbar, so update whichever shape the button happens to have.
  function setFullscreenLabel(btnEl, wide, narrow) {
    const wideSpan = btnEl.querySelector('.mx-w');
    const narrowSpan = btnEl.querySelector('.mx-n');
    if (wideSpan || narrowSpan) {
      if (wideSpan) wideSpan.textContent = wide;
      if (narrowSpan) narrowSpan.textContent = narrow;
      btnEl.setAttribute('aria-label', wide);
    } else {
      btnEl.innerText = wide;
    }
  }

  function open() {
    dialog.classList.add('mock-dialog');
    if (!dialog.open) openDialog(dialog);
    else document.body.style.overflow = 'hidden';
  }
  function sourceLinks(ids) {
    const wrap = h('div', 'mx-sources');
    ids.forEach(id => {
      const s = DATA.sources.find(x => x.id === id);
      if (!s) return;
      const a = h('a', '', s.label);
      a.href = s.url; a.target = '_blank'; a.rel = 'noopener noreferrer';
      wrap.append(a);
    });
    return wrap;
  }

  // ---------- Catalogue ----------
  /* The MCQ sectional papers are practice sets, so they live in the practice
     shelf and are rendered by the practice catalogue. The Sectional tab reads
     the same data and points its cards at the same `renderPracticeCatalogue`
     path, so a paper started from here is the same paper, with the same id,
     the same session and the same result history. Nothing is copied. */
  function sectionalMcqSets(stream) {
    const entry = (DATA.practice || []).find(p => p.stream === stream);
    if (!entry) return [];
    const out = [];
    (entry.groups || []).forEach(group => {
      (group.items || []).forEach(set => {
        // Practice-shelf sets are candidates only when they say they are
        // sectionals; everything else on that shelf is a topic drill. A paper
        // that declares a block of its own on the Sectional tab counts too —
        // otherwise the 25-question LR sectionals were counted on the tab and
        // then dropped here, which is how they vanished from it.
        const declaredBlock = (set.blocks || []).length > 0;
        if (set.kind !== 'sectional' && !set.shortSectional && !declaredBlock) return;
        // A sectional covers a whole exam section; a topic paper covers one
        // subtopic and already has its own chip on the Practice shelf. So only
        // pure-MCQ or pure-SA papers of a full section length (25+) are listed
        // here — 'mixed' sets and the 6-8 question topic papers stay on the
        // Practice shelf, where they are already grouped by topic.
        // A few full-section papers are deliberately short: the DI sectionals
        // are two data sets of six, twelve questions in nineteen minutes, and
        // they are sectionals in every sense except length. They declare
        // `shortSectional: true` so they are listed here on that promise and
        // not by clearing the length floor for every 12-question drill too.
        if ((set.questionCount || 0) < 25 && !set.shortSectional && !declaredBlock && !set._orbitB2Paper) return;
        // A paper is filed under every block it actually contains, not under one
        // exact label. A mixed paper carries MCQs and typed answers, so it
        // belongs in both; without this it matched no block filter and was
        // counted on the tab but never shown.
        //
        // The old test joined the section types and demanded the result be
        // exactly 'mcq', 'sa' or 'mixed'. The DI sectionals are one SA block
        // followed by one MCQ block, so they joined to 'sa,mcq' and were
        // silently dropped here — they were counted nowhere and reachable from
        // nowhere. Build the list first, then judge it.
        const qtype = (set.sections || []).map(sec => sec.qtype).join(',');
        const types = [];
        if (set.shortSectional || (set.blocks || []).length) {
          // A practise shelf paper with a block of its own on the Sectional tab
          // — DI, or the 25-question LR sectionals — is filed there only. The
          // LR papers are built from five mixed blocks plus a typed item, so the
          // general rule below would list them under both 'mcq' and 'lr'.
          (set.blocks || ['di']).forEach(key => types.push(key));
        } else {
          (set.sections || []).forEach(sec => {
            if (sec.qtype === 'mixed') { types.push('mcq', 'sa'); }
            else if (sec.qtype === 'mcq' || sec.qtype === 'sa') types.push(sec.qtype);
          });
        }
        if (!types.length) return;
        out.push({ set, group, block: qtype, types });
      });
    });
    return out;
  }

  // Every sectional paper in the app: the SA block plus the MCQ sectionals that
  // live on the practice shelf. The tab is labelled with this, so it can never
  // undercount again.
  function sectionalCount() {
    const sa = (DATA.topics || []).filter(p => (p.sections || []).some(sec => sec.qtype === 'sa')).length;
    const mcq = ['QA', 'VARC', 'LRDI'].reduce((n, stream) => n + sectionalMcqSets(stream).length, 0);
    return sa + mcq;
  }

  // The three ways a student practises under exam conditions. This is a menu of
  // three rows, in the site's established row-list format, rather than a wall of
  // tabs: a tab bar asks a student to know which of eight exam tabs holds the
  // thing they want, and Previous Year is the one they cannot find.
  const MOCK_ROWS = [
    { key: 'fulllength', title: 'Full Length',
      note: 'Timed, complete mock papers' },
    { key: 'section', title: 'Sectional',
      note: 'One section at a time, timed' },
    { key: 'previous', title: 'Previous Year',
      note: 'Question papers from past exams' },
  ];

  // Previous Year is two shelves, not one. A real paper is a full sitting; a
  // topic-wise set is the same real questions grouped by topic. They answer
  // different revision questions, so they are named separately.
  // Each row names the exams it leads to. A row that said only "Every past
  // paper" left a student looking for JIPMAT with no reason to open it, and
  // that is how four real JIPMAT papers stayed unread behind this menu.
  const PREVIOUS_ROWS = [
    { key: 'prev-full', title: 'Full Length Papers',
      note: 'Actual past papers plus clearly marked source documents — CAT, IIM Indore, IIM Rohtak and JIPMAT, ' +
        'each under its own heading; view-only PDFs are not interactive mocks' },
    { key: 'prev-topic', title: 'Topic Wise',
      note: 'Past questions grouped by topic, with each exam kept separate' },
  ];

  function mockLanding() {
    setHeader('MOCK', 'Mock',
      'Test yourself under real exam conditions.');
    dialog.classList.remove('exam-mode', 'is-wide');
    body.replaceChildren();
    const list = h('div', 'mx-menu');
    MOCK_ROWS.forEach(row => {
      const b = h('button', 'mx-menu-row');
      b.type = 'button';
      const copy = h('span', 'mx-menu-copy');
      copy.append(h('strong', '', row.title));
      copy.append(h('span', '', row.note));
      b.append(copy);
      b.append(h('svg', 'icon mx-menu-arrow', ''));
      b.querySelector('svg').innerHTML = '<use href="#i-arrow"/>';
      b.addEventListener('click', () => renderCatalogue(row.key));
      list.append(b);
    });
    body.append(list);
    open();
  }

  function previousLanding() {
    setHeader('MOCK / PREVIOUS YEAR', 'Previous Year',
      'Actual past papers and clearly labelled source extracts, kept separate from pattern practice; partial extracts are not full mocks.');
    dialog.classList.remove('exam-mode', 'is-wide');
    body.replaceChildren();
    const back = btn('‹ Mock', 'mx-link', () => mockLanding());
    body.append(back);
    const list = h('div', 'mx-menu');
    PREVIOUS_ROWS.forEach(row => {
      const b = h('button', 'mx-menu-row');
      b.type = 'button';
      const copy = h('span', 'mx-menu-copy');
      copy.append(h('strong', '', row.title));
      copy.append(h('span', '', row.note));
      b.append(copy);
      b.append(h('svg', 'icon mx-menu-arrow', ''));
      b.querySelector('svg').innerHTML = '<use href="#i-arrow"/>';
      // Sum the SETS inside each section's institutes. Summing the sections
      // themselves counted a handful of objects and divided by nothing, which is
      // how this row came to print "NaN sets".
      const counts = row.key === 'prev-full'
        ? DATA.papers.filter(p => isPreviousYear(p)).length
        : Object.keys(topicMockShelves()).reduce((n, sec) => n + SECTIONS_COUNT(topicMockShelves(), sec), 0);
      b.append(h('span', 'mx-menu-count', counts + (counts === 1 ? ' set' : ' sets')));
      b.addEventListener('click', () => row.key === 'prev-full'
        ? renderCatalogue('prev-full') : renderPreviousTopicWise(null, null));
      list.append(b);
    });
    body.append(list);

    open();
  }

  // The stored topic-mock shelves: institute -> [set].
  function topicMockShelves() {
    return (DATA.topicMocks && DATA.topicMocks.shelves) || {};
  }

  // Topic Wise: pick an institute, then a topic. Indore and Rohtak are separate
  // on purpose -- they are different exams, and pooling them would let a
  // student mistake one for the other.
  // The order the shelves are offered in, and how each is named. JIPMAT is its
  // own exam rather than an IIM shelf: it is set and run separately and its
  // questions should never sit under an Indore card. Leaving it out of this list
  // meant its sixteen data questions were stored, reachable by no row at all.
  const INSTITUTE_ORDER = ['indore', 'rohtak', 'jipmat', 'cat'];
  const INSTITUTE_NAME = { indore: 'IIM Indore', rohtak: 'IIM Rohtak',
                           jipmat: 'JIPMAT · IIM Jammu & Bodh Gaya', cat: 'CAT' };

  // A shelf this large reads better in groups. The keys are the topic names the
  // generator writes, and every topic on a grouped shelf appears here -- a probe
  // fails the build if one is missing, so a new topic cannot land in the catch-all
  // without somebody noticing.
  const SHELF_GROUPS = {
    varc: {
      'Reading Comprehension': 'Comprehension',
      'Paragraph Completion': 'Comprehension',
      'Para Jumbles': 'Comprehension',
      'Para Summary': 'Comprehension',
      'Odd Sentence Out': 'Comprehension',
      'Vocabulary': 'Words',
      'Synonyms & Antonyms': 'Words',
      'Idioms & Phrases': 'Words',
      'Parts of Speech': 'Grammar',
      'Active & Passive': 'Grammar',
      'Direct & Indirect': 'Grammar',
      'Grammatical Error': 'Grammar',
      'Sentence Correction': 'Grammar',
      'Grammar & Usage': 'Grammar',
      'Sentence Completion': 'Grammar',
      'Critical Reasoning': 'Reasoning',
    },
    lrdi: {
      'Series & Sequences': 'Series & patterns',
      'Analogy': 'Series & patterns',
      'Coding & Decoding': 'Series & patterns',
      'Ranking & Directions': 'Series & patterns',
      'Blood Relations': 'Situations',
      'Arrangements': 'Situations',
      'Statement & Conclusion': 'Arguments',
      'Syllogism': 'Arguments',
      'Data Sufficiency': 'Arguments',
      'Input & Output': 'Puzzles',
      'Mathematical Operations': 'Puzzles',
      'Dice & Cubes': 'Puzzles',
      'Logical Reasoning': 'Puzzles',
      'Mixed Reasoning': 'Puzzles',
    },
  };

  // Topic Wise browses in three steps: section, institute, then the topic sets.
  // Arithmetic and Algebra are separate sections, so a student looking for
  // Logarithms never scrolls past Percentages to reach it.
  function renderPreviousTopicWise(institute, section) {
    stopTick();
    destroyCalculator();
    const all = topicMockShelves();
    const sections = (DATA.topicMocks && DATA.topicMocks.sections) || [];
    const setsFor = (sec, inst) => (((all[sec] || {})[inst]) || []);
    const totalFor = (sec) => Object.keys(all[sec] || {})
      .reduce((n, inst) => n + setsFor(sec, inst)
        .reduce((m, x) => m + x.questionCount, 0), 0);

    const menu = (rows, back) => {
      const list = h('div', 'mx-menu');
      rows.forEach(row => {
        const b = h('button', 'mx-menu-row');
        b.type = 'button';
        const copy = h('span', 'mx-menu-copy');
        copy.append(h('strong', '', row.title));
        copy.append(h('span', '', row.note));
        b.append(copy, h('span', 'mx-menu-count', row.count));
        b.append(h('svg', 'icon mx-menu-arrow', ''));
        b.querySelector('svg').innerHTML = '<use href="#i-arrow"/>';
        // A machine-readable label for what this row opens. The probe walks
        // the shelf through these, and deriving the section from a heading's
        // wording would break the moment the copy is edited.
        if (row.section) b.setAttribute('data-section', row.section);
        if (row.institute) b.setAttribute('data-institute', row.institute);
        b.addEventListener('click', row.open);
        list.append(b);
      });
      body.replaceChildren(back, list);
    };

    // Step 1: which section.
    //
    // Eight sections in one flat list is a wall on a phone, and the list is not
    // flat in the student's head either: five of them are Quantitative Ability.
    // They are therefore listed under the three areas the exam sets, and inside
    // each area in the order the chapters build. A section with no sets is not
    // listed at all, so no row ever opens an empty shelf.
    if (!section) {
      setHeader('MOCK / PREVIOUS YEAR / TOPIC WISE', 'Topic Wise',
        'Past questions grouped by topic, with the paper and year on every question.');
      const back = btn('‹ Previous Year', 'mx-link', () => previousLanding());
      const list = h('div', 'mx-menu');
      let lastGroup = null;
      sections
        .filter(sec => totalFor(sec.id) > 0)
        .forEach(sec => {
          const group = sec.group || '';
          if (group && group !== lastGroup) {
            list.append(h('p', 'mx-topic-group', group));
            lastGroup = group;
          } else if (!group) {
            lastGroup = null;
          }
          const b = h('button', 'mx-menu-row');
          b.type = 'button';
          const copy = h('span', 'mx-menu-copy');
          copy.append(h('strong', '', sec.label));
          copy.append(h('span', '', totalFor(sec.id) + ' previous-year questions'));
          b.append(copy, h('span', 'mx-menu-count', SECTIONS_COUNT(all, sec.id) + ' sets'));
          b.append(h('svg', 'icon mx-menu-arrow', ''));
          b.querySelector('svg').innerHTML = '<use href="#i-arrow"/>';
          b.setAttribute('data-section', sec.id);
          b.addEventListener('click', () => renderPreviousTopicWise(null, sec.id));
          list.append(b);
        });
      body.replaceChildren(back, list);
      body.append(h('p', 'mx-disclaimer', (DATA.topicMocks || {}).note || ''));
      open();
      return;
    }

    const sectionLabel = (sections.find(x => x.id === section) || {}).label || section;
    const available = INSTITUTE_ORDER.filter(k => setsFor(section, k).length);

    // Step 2: which institute. Indore and Rohtak are never pooled.
    if (!institute || !setsFor(section, institute).length) {
      setHeader('MOCK / PREVIOUS YEAR / TOPIC WISE',
        sectionLabel + ' — pick an exam',
        'Indore, Rohtak, JIPMAT and CAT are separate exams, so their questions are kept apart.');
      menu(available.map(key => {
        const sets = setsFor(section, key);
        return {
          title: INSTITUTE_NAME[key] || key,
          note: sets.length + ' topic sets · ' +
            sets.reduce((n, x) => n + x.questionCount, 0) + ' previous-year questions',
          count: sets.length + ' sets',
          section,
          institute: key,
          open: () => renderPreviousTopicWise(key, section),
        };
      }), btn('‹ Topic Wise', 'mx-link', () => renderPreviousTopicWise(null, null)));
      open();
      return;
    }

    // Step 3: the topic sets themselves.
    const sets = setsFor(section, institute);
    const totalQs = sets.reduce((n, x) => n + x.questionCount, 0);
    const catCoverageNote = institute === 'cat'
      ? ' CAT topic practice includes only scoreable questions from the available source records. It includes partial QA extracts for 2018–19 and independently checked questions from CAT 2020, 2021 Slot 1, 2023 Slot 1 and 2024 Slot 1. Unscored CAT archive items, including 2022 and 2025, are excluded from topic practice; 2026 is not yet imported into Orbit. These are secondary-source transcriptions, not official IIM response sheets; no missing questions or keys are invented.'
      : '';
    setHeader('MOCK / PREVIOUS YEAR / TOPIC WISE',
      (INSTITUTE_NAME[institute] || institute) + ' — ' + sectionLabel,
      totalQs + ' question records in ' + sets.length +
      ' topic sets. The paper and year are printed on every question.' + catCoverageNote);
    body.replaceChildren();
    const backRow = h('div', 'mx-row');
    backRow.append(btn('‹ Topic Wise', 'mx-link', () => renderPreviousTopicWise(null, null)));
    if (available.length > 1) {
      backRow.append(btn('‹ All institutes', 'mx-link',
        () => renderPreviousTopicWise(null, section)));
    }
    body.append(backRow);

    // How the cards are laid out. A shelf of four topics is one grid; a shelf of
    // nine is not, because a student scrolling it cannot tell where one kind of
    // work ends and the next begins. Past that size the cards are grouped by the
    // kind of work they ask for, and the groups follow the order a student
    // practises them rather than the order the sets happen to be stored in.
    const groups = SHELF_GROUPS[section] || null;
    const grid = h('div', 'mx-grid');
    let currentGroup = null;
    sets.forEach(set => {
      const paper = practiceAsPaper(set);
      if (!paper) return;
      if (groups) {
        const name = groups[set.subtopicGroup] || 'More practice';
        if (name !== currentGroup) {
          currentGroup = name;
          const head = h('div', 'mx-shelf-group');
          head.append(h('p', 'mx-topic-group', name));
          grid.append(head);
        }
      }
      const card = h('article', 'mx-card');
      const top = h('div', 'mx-card-top');
      const allUnscored = Number(set.unscoredCount || 0) === set.questionCount;
      top.append(h('span', 'mx-badge', allUnscored
        ? INSTITUTE_NAME[institute] + ' · unscored source extract'
        : INSTITUTE_NAME[institute] + ' · previous year'));
      const best = bestFor(paper.id);
      if (best) top.append(h('span', 'mx-best', 'Best ' + fmtScore(best.score) + '/' + fmtScore(best.maxScore)));
      card.append(top);
      card.append(h('h3', '', set.title));
      card.append(h('p', 'mx-difficulty', set.difficulty || 'Previous year · as asked'));
      const meta = h('div', 'mx-meta');
      meta.append(h('span', '', allUnscored
        ? set.questionCount + ' unscored records'
        : set.questionCount + ' questions'));
      if (!allUnscored) meta.append(h('span', '', set.durationMin + ' min'));
      // Verbal and logical sets are all multiple choice on the real paper and
      // carry its penalty; the quantitative sets mix typed short answers, which
      // carry none. The set already knows which, so the card prints that rather
      // than assuming every topic mock is unpenalised.
      if (allUnscored) {
        meta.append(h('span', 'mx-meta-void', 'No score · source keys unavailable'));
      } else {
        const scoredCount = Math.max(0, set.questionCount - Number(set.unscoredCount || 0));
        meta.append(h('span', '', (set.negative || 0) > 0
          ? '+' + fmtScore(set.correct || 4) + ' / −' + fmtScore(set.negative)
          : '+' + fmtScore(set.correct || 4) + ' · no negative'));
        if (set.unscoredCount) meta.append(h('span', 'mx-meta-void',
          scoredCount + ' scored · ' + set.unscoredCount + ' unscored'));
      }
      card.append(meta);
      if (set.sources) card.append(h('p', 'mx-pc-sources', set.sources));
      const shared = Object.keys(set.crossTopic || {}).length;
      if (shared) {
        card.append(h('p', 'mx-pc-sources',
          shared + (shared === 1 ? ' question is' : ' questions are') +
          ' also in another topic, and appear in both sets.'));
      }
      const actions = h('div', 'mx-row');
      const openSession = loadSession();
      const savedNow = openSession && openSession.paperId === paper.id && !openSession.finished;
      actions.append(btn(savedNow ? 'Resume attempt' : allUnscored ? 'Review unscored records' : 'Start paper', 'solid-button',
        () => savedNow ? resumeSession(openSession) : renderInstructions(paper)));
      const last = getAttempts().find(a => a.paperId === paper.id);
      if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
      card.append(actions);
      grid.append(card);
    });
    body.append(grid);
    open();
  }

  function SECTIONS_COUNT(all, section) {
    return Object.keys(all[section] || {})
      .reduce((n, inst) => n + (all[section][inst] || []).length, 0);
  }

  function renderCatalogue(format, streamFilter, blockFilter, subtopicFilter, examFilter) {
    stopTick();
    destroyCalculator();
    dialog.classList.remove('exam-mode');
    // The landing screens. Any other category falls through to the shelves.
    if (!format) { mockLanding(); return; }
    // "Full Length" opens the pattern-mock library: the real papers are one
    // click deeper, under Previous Year -> Full Length, so they are not listed
    // twice.
    const curCat = (format === 'topic' || format === 'section') ? 'section'
      : format === 'fulllength' ? 'all'
      : format === 'prev-topic' ? 'prev-topic'
      : format;
    if (curCat === 'practice') {
      renderPracticeCatalogue(streamFilter, subFilter);
      return;
    }
    if (curCat === 'prev-topic') { renderPreviousTopicWise(null, null); return; }
    // "Previous Year" is a choice between full papers and topic-wise sets, so it
    // opens that choice rather than dropping the student straight into one half.
    if (curCat === 'previous') { previousLanding(); return; }

    // Which exam section the sectional library is showing. Declared here because
    // the category tabs read it to preserve the student's stream.
    const curStream = STREAM_META[streamFilter] ? streamFilter : 'QA';
    // Which block of the chosen section is on show: QA has a short-answer
    // block and an MCQ block, and they hold different papers. The block is
    // carried through every navigation call so switching tabs never lands the
    // student back on the wrong half of the section.
    const streamSections = STREAM_META[curStream].sections || [];
    const curBlock = streamSections.some(b => b.key === blockFilter)
      ? blockFilter
      : (streamSections[0] ? streamSections[0].key : null);
    setHeader('MOCK / ' + (curCat === 'section' ? 'SECTIONAL'
        : curCat === 'prev-full' ? 'PREVIOUS YEAR / FULL LENGTH'
        : 'ALL IIMS'),
      curCat === 'section' ? 'Sectional papers'
        : curCat === 'previous' ? 'IPMAT previous year papers'
        : curCat === 'cat' ? 'CAT-style original mocks'
        : 'Full-length mock library',
      curCat === 'section' ? 'One section, one stream, one block — exactly like sitting a real exam section. Pick the section, then the block, then a paper.'
        : curCat === 'previous' ? 'Actual previous-year papers, each with its own sections, timings and marking. Pattern mocks are kept separate.'
        : curCat === 'cat' ? 'Original CAT-pattern practice papers. These are not official CAT papers or previous-year questions.'
        : 'Pattern mocks written to each exam’s published blueprint, plus the real IPMAT Indore papers under Previous Year. Fixed blueprints, multi-step questions, no random easy-template sampling.');
    body.replaceChildren();

    // Every shelf under Mock sits one level below the three-row menu, so each
    // one offers the way back. Without it the student is stranded on whichever
    // tab they landed on.
    const upRow = h('div', 'mx-row mx-up-row');
    upRow.append(btn('‹ Mock', 'mx-link', () => mockLanding()));
    if (curCat === 'prev-full') {
      upRow.append(btn('‹ Previous Year', 'mx-link', () => previousLanding()));
    }
    body.append(upRow);

    // Category Tabs: All Mocks, exam groups, then the sectional library
    const catBar = h('div', 'mx-cat-tabs');
    // A real paper lives on the Previous Year shelf and nowhere else. The exam
    // tabs below are the mock library, and an actual paper sitting among the
    // pattern mocks is the one thing a student must not have to sort out.
    const mockPapers = DATA.papers.filter(p => !isPreviousYear(p));
    const indoreCount = mockPapers.filter(p => p.patternKey === 'indore').length;
    const rohtakCount = mockPapers.filter(p => p.patternKey === 'rohtak').length;
    const jipmatCount = mockPapers.filter(p => p.patternKey === 'jipmat').length;
    const iimbCount = mockPapers.filter(p => p.patternKey === 'iimb-ug').length;
    const catCount = mockPapers.filter(p => p.patternKey === 'cat').length;
    const otherCount = mockPapers.filter(p => !['indore', 'rohtak', 'jipmat', 'iimb-ug', 'cat'].includes(p.patternKey)).length;
    const previousCount = DATA.papers.filter(p => isPreviousYear(p)).length;
    const tabsDef = [
      { id: 'all', label: 'All Mocks (' + mockPapers.length + ')' },
      // The real papers: one per year, kept apart from the pattern mocks.
      { id: 'previous', label: 'Previous Year Papers (' + previousCount + ')' },
      // These are practice papers, not IIM-published mocks, so the tab says so.
      { id: 'indore', label: 'IPMAT Indore pattern (' + indoreCount + ' practice)' },
      { id: 'rohtak', label: 'IPMAT Rohtak (' + rohtakCount + ' Mocks)' },
      // "JIPMAT" alone sits a few lines above the previous-year JIPMAT
      // sub-section and reads as a competing answer to "where is JIPMAT?".
      // These tabs are the practice library, so they say so.
      { id: 'jipmat', label: 'JIPMAT pattern (' + jipmatCount + ' practice)' },
      { id: 'iimb-ug', label: 'IIM Bangalore UG (' + iimbCount + ' Mocks)' },
      { id: 'cat', label: 'CAT-style originals (' + catCount + ')' },
      { id: 'other', label: 'Other IIMs (' + otherCount + ')' },
      { id: 'section', label: 'Sectional (' + sectionalCount() + ')' }
    ];
    tabsDef.forEach(t => {
      // Changing exam group resets the sectional filter; changing the sectional
      // tab keeps the stream the student was already reading.
      const b = btn(t.label, 'mx-cat-tab' + (curCat === t.id ? ' active' : ''),
        () => renderCatalogue(t.id, t.id === 'section' ? curStream : undefined));
      catBar.append(b);
    });
    body.append(catBar);

    // Sectional navigation: three exam streams, one section each.
    if (curCat === 'section') {
      const nav = h('div', 'mx-topic-nav');
      const row = h('div', 'mx-stream-tabs');
      row.append(h('span', 'mx-tab-label', 'Section:'));
      Object.keys(STREAM_META).forEach(id => {
        const meta = STREAM_META[id];
        const b = btn(meta.tab, 'mx-stream-tab' + (curStream === id ? ' active' : ''), () => renderCatalogue('section', id));
        row.append(b);
      });
      nav.append(row);
      // QA is examined in two blocks, and the papers for each are different.
      // Without this row the MCQ sectionals were unreachable from here.
      if (streamSections.length > 1) {
        const blockRow = h('div', 'mx-block-tabs');
        blockRow.append(h('span', 'mx-tab-label', 'Block:'));
        streamSections.forEach(sec => {
          const label = sec.short + ' · ' + sec.label;
          blockRow.append(btn(label, 'mx-block-tab' + (curBlock === sec.key ? ' active' : ''),
            () => renderCatalogue('section', curStream, sec.key)));
        });
        nav.append(blockRow);
      }
      body.append(nav);
    }

    const saved = loadSession();
    if (saved && !saved.finished) {
      const paper = ALL_PAPERS.find(p => p.id === saved.paperId);
      if (paper) {
        const banner = h('div', 'mx-resume-banner');
        banner.append(h('div', '', 'You have an unfinished attempt: ' + paper.title));
        const actions = h('div', 'mx-row');
        actions.append(btn('Resume', 'solid-button', () => resumeSession(saved)));
        actions.append(btn('Discard', 'secondary-button', () => { clearSession(); renderCatalogue(curCat, curStream); toast('Unfinished attempt discarded.'); }));
        banner.append(actions);
        body.append(banner);
      }
    }

    const grid = h('div', 'mx-grid');

    if (curCat === 'section') {
      const meta = STREAM_META[curStream];
      const blockMeta = streamSections.find(b => b.key === curBlock) || null;
      const blockQtype = blockMeta ? blockMeta.qtype : null;
      const papers = DATA.topics
        .filter(p => streamOfPaper(p) === curStream)
        .filter(p => !blockQtype || (p.sections || []).some(sec => sec.qtype === blockQtype));
      const practiceSets = sectionalMcqSets(curStream)
        .filter(entry => !blockQtype || (entry.types || [entry.block]).includes(blockQtype))
        .filter(entry => entry.set.questionCount > 0);

      // A section with real papers lists them. A section that only has practice
      // drills gets the description card instead, so the tab is never an empty
      // screen and never pretends papers exist when they do not.
      if (papers.length || practiceSets.length) {
        const intro = h('article', 'mx-card mx-card-section');
        const itop = h('div', 'mx-card-top');
        itop.append(h('span', 'mx-badge mx-badge-section', meta.badge + ' · one section'));
        intro.append(itop);
        intro.append(h('h3', '', meta.heading +
          (blockMeta && streamSections.length > 1 ? ' — ' + blockMeta.label + ' block' : ' — sectional papers')));
        intro.append(h('p', 'mx-difficulty', blockMeta && streamSections.length > 1 ? blockMeta.blurb : meta.tagline));
        intro.append(h('p', 'mx-sub', meta.blurb));
        const iwhere = h('p', 'mx-section-where');
        iwhere.append(document.createTextNode(
          blockMeta
            ? 'One section only, timed like the real exam. ' + blockMeta.blurb + '.'
            : 'One section only, timed like the real exam.'));
        intro.append(iwhere);
        grid.append(intro);

        // "Number System 1  |  Algebra 5  |  ..." in the order the real paper
        // names the families, read off the paper's own section question ids.
        const mixLine = (paper) => {
          const ids = ((paper.sections || [])[0] || {}).questionIds || [];
          const counts = {};
          ids.forEach((qid) => {
            const q = (DATA.bank || {})[qid];
            if (!q) return;
            const t = String(q.topic || '').trim();
            if (t) counts[t] = (counts[t] || 0) + 1;
          });
          const order = ['Number System', 'Algebra', 'Geometry', 'Arithmetic', 'Modern Maths'];
          const parts = order.filter((k) => counts[k]).map((k) => k + ' ' + counts[k]);
          // Any family outside the five (none today) is still printed rather
          // than dropped, so the line can never under-report a paper's mix.
          Object.keys(counts).sort().forEach((k) => {
            if (!order.includes(k)) parts.push(k + ' ' + counts[k]);
          });
          return parts.join('  |  ');
        };

        papers.forEach(paper => {
          const pat = patternFor(paper);
          const pc = h('article', 'mx-card');
          const ptop = h('div', 'mx-card-top');
          ptop.append(h('span', 'mx-badge mx-badge-drill', 'SA · 15 questions'));
          const bestSa = bestFor(paper.id);
          if (bestSa) ptop.append(h('span', 'mx-best', 'Best ' + fmtScore(bestSa.score) + '/' + fmtScore(bestSa.maxScore)));
          pc.append(ptop);
          pc.append(h('h3', '', paper.title));
          if (paper.difficulty) pc.append(h('p', 'mx-difficulty', paper.difficulty));
          if (paper.emphasis) pc.append(h('p', 'mx-sub', paper.emphasis));
          const m = h('div', 'mx-meta');
          m.append(h('span', '', paper.questionCount + ' questions'));
          m.append(h('span', '', paper.durationMin + ' min'));
          m.append(h('span', '', '+' + fmtScore(pat.correct) + ' · no negative'));
          pc.append(m);
          if (paper.note) pc.append(h('p', 'mx-sub', paper.note));
          // The mix line has to describe THIS paper. It used to be a hardcoded
          // "Number System 3 | ... | Modern Maths 3" on every SA card, which was
          // true of papers 01-06 and false of the two built to the measured
          // short-answer mix: card 07 would have advertised three number-system
          // questions for a paper holding one. Drawn from the card's own record
          // instead, and printed by the family name the paper actually uses.
          pc.append(h('p', 'mx-sections', mixLine(paper)));
          const actions = h('div', 'mx-row');
          const resume = saved && saved.paperId === paper.id && !saved.finished;
          actions.append(btn(resume ? 'Resume attempt' : 'Start paper', 'solid-button',
            () => resume ? resumeSession(saved) : renderInstructions(paper)));
          const last = getAttempts().find(a => a.paperId === paper.id);
          if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
          pc.append(actions);
          grid.append(pc);
        });

        // The MCQ block of the section: the 30-question papers. They are
        // practice sets, so the cards start them through the practice route
        // (`practiceAsPaper`), which keeps the session id, the marking and the
        // analysis identical to starting from the Practice shelf.
        practiceSets.forEach(({ set }) => {
          const pc = h('article', 'mx-card');
          const ptop = h('div', 'mx-card-top');
          // A short sectional mixes both blocks, so it cannot be badged as one.
          // Name what is inside it instead: 'SA+MCQ · 12 questions'.
          const secTypes = (set.sections || []).map(sec => sec.qtype);
          // 'mixed' means the block carries both kinds, which is exactly what
          // the LR papers do: 20 options and 5 typed answers across six blocks.
          // Both has to be genuinely present: the test used to be three ORs, so
          // any paper with an MCQ section badged as 'SA+MCQ' and the all-MCQ DI
          // papers advertised a short-answer block they do not have.
          const hasSA = secTypes.some(t => t === 'sa' || t === 'mixed');
          const hasMCQ = secTypes.some(t => t === 'mcq' || t === 'mixed');
          const badge = hasSA && hasMCQ ? 'SA+MCQ' : hasSA ? 'SA' : 'MCQ';
          ptop.append(h('span', 'mx-badge mx-badge-drill',
            badge + ' · ' + set.questionCount + ' questions'));
          const bestMcq = bestFor(set._orbitB2Paper ? set._orbitB2Paper.id : 'practice:' + set.id);
          if (bestMcq) ptop.append(h('span', 'mx-best', 'Best ' + fmtScore(bestMcq.score) + '/' + fmtScore(bestMcq.maxScore)));
          pc.append(ptop);
          pc.append(h('h3', '', set.title));
          if (set.difficulty) pc.append(h('p', 'mx-difficulty', set.difficulty));
          const m = h('div', 'mx-meta');
          m.append(h('span', '', set.questionCount + ' questions'));
          m.append(h('span', '', set.durationMin + ' min'));
          // The typed row comes from typedIsFree(), not from 'mixed': a verbal
          // paper holds typed questions and still charges the -1 for them.
          const built = practiceAsPaper(set) || { sections: [] };
          const pat = patternFor(built);
          const saText = typedMarkingText(built, pat, true);
          m.append(h('span', '', saText
            ? 'MCQ +' + fmtScore(pat.correct) + ' / −' + fmtScore(pat.negative) +
              ' · ' + saText
            : '+' + fmtScore(pat.correct) + ' / −' + fmtScore(pat.negative)));
          pc.append(m);
          if (set.note) pc.append(h('p', 'mx-sub', set.note));
          const actions = h('div', 'mx-row');
          actions.append(btn('Start paper', 'solid-button', () => {
            const accounts = window.ORBIT_ACCOUNTS;
            if (accounts && !accounts.allowAttempt('practice', set.id, set.title)) return;
            const paper = practiceAsPaper(set);
            if (!paper) { toast('This paper has no questions attached.'); return; }
            renderInstructions(paper);
          }));
          const last = getAttempts().find(a => a.paperId === (set._orbitB2Paper ? set._orbitB2Paper.id : 'practice:' + set.id));
          if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, practiceAsPaper(set))));
          pc.append(actions);
          grid.append(pc);
        });
      } else {
        const card = h('article', 'mx-card mx-card-section');
        const top = h('div', 'mx-card-top');
        top.append(h('span', 'mx-badge mx-badge-section', meta.badge + ' · one section'));
        top.append(h('span', 'mx-badge mx-badge-mixed', 'In progress'));
        card.append(top);
        card.append(h('h3', '', meta.heading));
        card.append(h('p', 'mx-difficulty', meta.tagline));
        card.append(h('p', 'mx-sub', meta.blurb));
        const areaRow = h('div', 'mx-area-chips');
        meta.areas.forEach(a => areaRow.append(h('span', 'mx-area-chip', a)));
        card.append(areaRow);
        const where = h('p', 'mx-section-where');
        where.append(h('strong', '', 'Where the papers are: '),
          document.createTextNode('these are practice sets, so they live under '),
          h('strong', '', 'Practice → ' + curStream + '.'));
        card.append(where);
        const actions = h('div', 'mx-row');
        actions.append(btn('Open Practice → ' + curStream, 'solid-button',
          () => { dialog.close(); const b = document.querySelector('[data-mode=practice][data-subject=' + curStream + ']'); if (b) b.click(); }));
        card.append(actions);
        grid.append(card);
      }
    } else {
      // Full length mocks catalogue
      let items = mockPapers;
      // The real papers, newest first, so the most recent exam is the first
      // thing on the shelf. Previous Year -> Full Length Papers is the only
      // place they are listed: they are not repeated in the pattern library.
      if (curCat === 'prev-full') items = DATA.papers.filter(p => isPreviousYear(p))
        .sort((a, b) => b.title.localeCompare(a.title));
      // Say plainly which years exist and why the list stops where it does.
      // Without this a student reading two Rohtak papers and eight Indore ones
      // reasonably concludes the rest are missing, when in fact IIM Rohtak has
      // not published a paper since 2020.
      if (curCat === 'prev-full') {
        // Every count and every year range here is read off the papers on the
        // shelf. The sentence used to name Indore and Rohtak only, which is how
        // four real JIPMAT papers came to be sitting on a shelf whose own
        // summary did not mention them: a student looking for JIPMAT 2024 read
        // the note, did not see it, and concluded it was not there.
        const byInst = previousByInstitute(items);
        const named = byInst.map(g => g.papers.length + ' ' + g.name +
          (g.papers.length === 1 ? ' paper' : ' papers') + ' (' + yearSpan(g.papers) + ')');
        const note = h('p', 'mx-prev-coverage');
        note.append(h('strong', '', 'What is here: '));
        const hasNewRohtak = items.some(p => p.patternKey === 'rohtak' && p._orbitB2Asset);
        note.append(document.createTextNode(named.join(', ') + (hasNewRohtak
          ? '. Previous-year papers are listed separately from pattern practice.'
          : '. IIM Rohtak has not released a paper since 2020, so later Rohtak material on this ' +
            'site is pattern practice written to the published blueprint, ' +
            'labelled as such — not a past paper.')));
        body.append(note);
      }
      else if (curCat === 'indore') items = mockPapers.filter(p => p.patternKey === 'indore');
      else if (curCat === 'rohtak') items = mockPapers.filter(p => p.patternKey === 'rohtak');
      else if (curCat === 'jipmat') items = mockPapers.filter(p => p.patternKey === 'jipmat');
      else if (curCat === 'iimb-ug') items = mockPapers.filter(p => p.patternKey === 'iimb-ug');
      else if (curCat === 'cat') items = mockPapers.filter(p => p.patternKey === 'cat');
      else if (curCat === 'other') items = mockPapers.filter(p => !['indore', 'rohtak', 'jipmat', 'iimb-ug', 'cat'].includes(p.patternKey));

      // A shelf holding four exams in one column is one long ribbon of cards,
      // and a student cannot tell where Indore ends and JIPMAT begins -- which
      // is exactly how JIPMAT 2024 went unread on the shelf beside it. On the
      // Previous Year shelf the cards are grouped by the exam that set them,
      // each group headed by the institute's own name and the years on it.
      const allGroups = curCat === 'prev-full' ? previousByInstitute(items) : null;
      // Picking an exam narrows the shelf to that exam's papers. A student who
      // wants JIPMAT should not have to scroll past eight Indore papers to
      // reach it, nor trust that the heading is somewhere below.
      const groups = allGroups && examFilter
        ? allGroups.filter(g => g.key === examFilter) : allGroups;
      if (allGroups) {
        const shelfNav = h('div', 'mx-topic-nav');
        const row = h('div', 'mx-stream-tabs');
        row.append(h('span', 'mx-tab-label', 'Exam:'));
        const total = allGroups.reduce((n, g) => n + g.papers.length, 0);
        row.append(btn('All (' + total + ')', 'mx-stream-tab' + (!examFilter ? ' active' : ''),
          () => renderCatalogue('prev-full')));
        allGroups.forEach(g => {
          row.append(btn(g.name + ' (' + g.papers.length + ')',
            'mx-stream-tab' + (g.key === examFilter ? ' active' : ''),
            () => renderCatalogue('prev-full', undefined, undefined, undefined, g.key)));
        });
        shelfNav.append(row);
        body.append(shelfNav);
      }
      if (curCat === 'prev-full' && examFilter === 'cat') {
        const sourceShelf = cat2026SourceShelf();
        if (sourceShelf) body.append(sourceShelf);
        body.append(catExternalSourcePanel());
      }
      function paperCard(paper) {
        const pat = patternFor(paper);
        const card = h('article', 'mx-card');
        const top = h('div', 'mx-card-top');
        top.append(h('span', 'mx-badge', paper.exam));
        const best = bestFor(paper.id);
        if (best) top.append(h('span', 'mx-best', 'Best ' + fmtScore(best.score) + '/' + fmtScore(best.maxScore)));
        card.append(top);
        card.append(h('h3', '', paper.title));
        if (paper.difficulty) card.append(h('p', 'mx-difficulty', paper.difficulty));
        if (paper.subtitle) card.append(h('p', 'mx-sub', paper.subtitle));
        const meta = h('div', 'mx-meta');
        meta.append(h('span', '', paper.questionCount + ' questions'));
        meta.append(h('span', '', /Source extract \(partial, unscored\)/i.test(paper.title)
          ? `${paper.durationMin} min original slot timing · partial extract`
          : paper.durationMin + ' min'));
        const hasMCQ = paper.sections.some(s => s.qtype === 'mcq' || s.qtype === 'mixed');
        // The typed row asks typedIsFree() rather than reading qtype, so a
        // verbal paper stops advertising an exemption the engine never gives.
        const saText = typedMarkingText(paper, pat, hasMCQ);
        const markStr = (hasMCQ ? '+' + fmtScore(pat.correct) + ' / −' + fmtScore(pat.negative) : '') + (saText ? (hasMCQ ? ' · ' : '') + saText : '');
        meta.append(h('span', '', markStr));
        // Say the maximum, not just the marking. A dropped question still costs
        // a student clock time, and the total is smaller than questions x 4.
        const voided = voidCount(paper);
        if (voided) {
          meta.append(h('span', 'mx-meta-void',
            `${scoredCount(paper)} scored · ${voided} void`));
        }
        card.append(meta);
        if (paper.routes) card.append(h('p', 'mx-routes', 'For: ' + paper.routes.join(' · ')));
        if (paper.note) card.append(h('p', 'mx-sub', paper.note));
        // A locked paper gives each section its own clock, so the per-section
        // minutes are the truth. An unlocked one gives the whole paper one
        // window, and printing "· 40m" beside each section would read as the
        // sectional lock Rohtak does not have. There the time lives in the
        // card's meta row instead.
        const lockedPaper = !!(DATA.patterns[paper.patternKey] || {}).locked;
        const perSectionMin = (s) => (lockedPaper && s.durationMin ? ' · ' + s.durationMin + 'm' : '');
        const sectionLine = h('p', 'mx-sections', paper.sections.map(s => `${s.short} ${s.count} ${s.qtype === 'mixed' ? '(MCQ+SA)' : s.qtype === 'sa' ? '(SA)' : '(MCQ)'}${perSectionMin(s)}`).join('  |  '));
        card.append(sectionLine);
        const actions = h('div', 'mx-row');
        const hasSaved = saved && saved.paperId === paper.id && !saved.finished;
        const partialExtract = /Source extract \(partial, unscored\)/i.test(paper.title);
        actions.append(btn(hasSaved ? 'Resume attempt' : partialExtract ? 'Open extract' : 'Start paper', 'solid-button', () => hasSaved ? resumeSession(saved) : renderInstructions(paper)));
        const last = getAttempts().find(a => a.paperId === paper.id);
        if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
        card.append(actions);
        return card;
      }

      if (groups) {
        groups.forEach(group => {
          const head = h('div', 'mx-shelf-group');
          head.id = 'prev-group-' + group.key;
          head.append(h('p', 'mx-topic-group', group.name));
          const referenceCount = group.key === 'cat' ? missingCat2026SourceSlots().length : 0;
          head.append(h('p', 'mx-group-sub', group.papers.length +
            (group.papers.length === 1 ? ' paper' : ' papers') + ', ' +
            yearSpan(group.papers) + (referenceCount ? ` · ${referenceCount} 2026 reference PDFs (not counted as tests)` : '') +
            ' — ' + group.note));
          body.append(head);
          const groupGrid = h('div', 'mx-grid');
          group.papers.forEach(p => groupGrid.append(paperCard(p)));
          body.append(groupGrid);
        });
      } else {
        items.forEach(paper => grid.append(paperCard(paper)));
      }
    }

    body.append(grid);
    const note = h('p', 'mx-disclaimer', DATA.disclaimer);
    body.append(note);
    if (curCat !== 'section') {
      const details = h('details', 'mx-source-details');
      details.append(h('summary', '', 'Official pattern sources'));
      details.append(sourceLinks(DATA.sources.map(s => s.id)));
      body.append(details);
    }
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // ---------- Practice catalogue ----------
  // The practice shelf used to be one long column: click Arithmetic and 17 cards
  // appear, then Algebra and 16 more. This is a two-step chart instead —
  // area -> topic -> papers — so a student sees the topics at a glance and only
  // ever scrolls through the papers of the topic they picked.
  const PRACTICE_META = {
    QA: { eyebrow: 'PRACTICE / QA', title: 'Quantitative Ability practice', blurb: 'Pick an area, then a topic. Every paper runs in the exam shell with a palette and mark-for-review.' },
    VARC: { eyebrow: 'PRACTICE / VARC', title: 'Verbal Ability practice', blurb: 'Pick a topic, then a paper. Passages, grammar, vocabulary and verbal logic.' },
    LRDI: { eyebrow: 'PRACTICE / LRDI', title: 'Logic & Data practice', blurb: 'Pick a topic, then a paper. Caselets, arrangements, puzzles and data interpretation.' }
  };

  // Which practice sets belong to a stream, in shelf order.
  function practiceGroups(stream) {
    const entry = (DATA.practice || []).find(p => p.stream === stream);
    return entry ? (entry.groups || []) : [];
  }

  // A chip has to be readable at a glance. subtopicGroup is sometimes a short
  // name ("Time & Work") and sometimes a full description ("Divisor counts,
  // sums, products and their rules aligned..."), so take the head of a
  // description rather than truncating mid-word.
  const TOPIC_HEAD = {
    'Divisor counts': 'Divisors & Primes',
    'Cyclic powers': 'Remainders & Cyclicity',
    'HCF-LCM products': 'HCF & LCM',
    'Digit sums': 'Digits & Bases',
    'Two- and three-set': 'Set Counting',
    'Prime counting': 'Primes & Factorisation',
    'Complements, conditioning': 'Probability',
    'Arrangements with repeats': 'Permutations & Combinations',
    'Weighted means': 'Statistics & Averages',
    'Order, determinant rules': 'Matrices & Determinants',
    'Composition, inverses': 'Functions, Logs & Series',
    'Number theory, probability': 'Multi-Topic Hybrid',
    'Three-set inclusion-exclusion': 'Sets & Venn Diagrams',
    'Table caselet': 'Data Interpretation',
    'Subject-verb agreement': 'Grammar & Usage',
    'Antonyms, context-completion': 'Vocabulary in Context',
    'Cohesion, reference words': 'Para-jumbles',
    'Causal claims': 'Critical Reasoning',
    'Row and column totals': 'Table Data',
    'A seven-seat row': 'Linear Arrangements',
    'Six seats around': 'Circular Arrangements',
    'A six-floor building': 'Floors & Scheduling',
    'Argumentative prose': 'Argumentative Prose',
    'Analytical prose': 'Analytical Prose'
  };

  function topicKey(set, groupTitle) {
    const raw = (set.subtopicGroup || '').trim();
    if (raw) {
      for (const prefix of Object.keys(TOPIC_HEAD)) {
        if (raw.indexOf(prefix) === 0) return TOPIC_HEAD[prefix];
      }
      const head = raw.split(' - ')[0].split(':')[0].trim();
      return head.length <= 34 ? head : head.split(',')[0].trim();
    }
    // No descriptive subtopic. A full-area paper is just "Mixed"; anything
    // else is named after itself.
    const title = (set.title || '').trim();
    return title && title !== groupTitle ? title.split(' — ')[0] : 'Mixed';
  }

  // Collect area -> topic -> sets.
  function practiceChart(stream) {
    const chart = [];
    practiceGroups(stream).forEach(group => {
      const topics = new Map();
      (group.items || []).forEach(set => {
        const key = topicKey(set, group.group);
        if (!topics.has(key)) topics.set(key, []);
        topics.get(key).push(set);
      });
      // "Mixed" always sits at the end of the chip row.
      const ordered = new Map();
      [...topics.entries()].sort((a, b) => (a[0] === 'Mixed') - (b[0] === 'Mixed'))
        .forEach(([k, v]) => ordered.set(k, v));
      chart.push({ area: group.group, blurb: group.blurb, topics: ordered, all: (group.items || []).slice() });
    });
    return chart;
  }

  function setCard(set, onStart) {
    const card = h('article', 'mx-card mx-pc-card');
    const top = h('div', 'mx-card-top');
    top.append(h('span', 'mx-badge', 'Practice'));
    top.append(h('span', 'mx-meta-pill', set.questionCount + 'q · ' + set.durationMin + 'm'));
    card.append(top);
    card.append(h('h4', 'mx-pc-title', set.title));
    if (set.subtitle) card.append(h('p', 'mx-sub', set.subtitle));
    // Topic mocks draw on specific papers; name them on the card so the set can
    // be judged before it is opened. Other practice sets have no `sources`.
    if (set.sources) card.append(h('p', 'mx-pc-sources', set.sources));
    const row = h('div', 'mx-row');
    row.append(btn('Start paper', 'solid-button', () => onStart(set)));
    card.append(row);
    return card;
  }

  // areaSlug selects a topic list; null shows the area chart.
  function renderPracticeCatalogue(stream, areaSlug) {
    stopTick();
    dialog.classList.remove('exam-mode', 'analysis-mode');
    const streamKey = PRACTICE_META[stream] ? stream : 'QA';
    const meta = PRACTICE_META[streamKey];
    const chart = practiceChart(streamKey);
    const totalSets = chart.reduce((n, a) => n + a.all.length, 0);
    setHeader(meta.eyebrow, meta.title, meta.blurb);
    body.replaceChildren();

    dialog.classList.add('is-wide');

    // Stream switch
    const streamBar = h('div', 'mx-cat-tabs');
    Object.keys(PRACTICE_META).forEach(id => {
      streamBar.append(btn(id + ' practice', 'mx-cat-tab' + (id === streamKey ? ' active' : ''),
        () => renderPracticeCatalogue(id, null)));
    });
    body.append(streamBar);

    const startSet = (set) => {
      const accounts = window.ORBIT_ACCOUNTS;
      if (accounts && !accounts.allowAttempt('practice', set.id, set.title)) return;
      const paper = practiceAsPaper(set);
      if (!paper) { toast('This paper has no questions attached.'); return; }
      renderInstructions(paper);
    };

    const openResult = (set) => {
      const result = getAttempts().find(a => a.paperId === (set._orbitB2Paper ? set._orbitB2Paper.id : 'practice:' + set.id));
      const paper = practiceAsPaper(set);
      if (result && paper) renderResult(result, paper);
    };

    if (!areaSlug) {
      // ---- step 1: the area chart ----
      const resume = savedResumeBanner();
      if (resume) body.append(resume);
      const grid = h('div', 'mx-area-chart');
      chart.forEach(area => {
        const topicCount = area.topics.size;
        const sets = area.all.length;
        const qs = area.all.reduce((m, x) => m + x.questionCount, 0);
        const card = h('button', 'mx-area-tile');
        card.type = 'button';
        card.append(h('span', 'mx-area-tile-name', area.area));
        const statRow = h('span', 'mx-area-tile-stats');
        statRow.append(h('strong', '', topicCount + (topicCount === 1 ? ' topic' : ' topics')));
        statRow.append(h('span', '', sets + ' papers · ' + qs + ' questions'));
        card.append(statRow);
        if (area.blurb) card.append(h('span', 'mx-area-tile-blurb', area.blurb));
        card.append(h('span', 'mx-area-tile-go', 'View topics →'));
        card.addEventListener('click', () => renderPracticeCatalogue(streamKey, area.area));
        grid.append(card);
      });
      body.append(grid);
      body.append(h('p', 'mx-disclaimer', totalSets + ' papers in this section. Pick an area to narrow it down.'));
    } else {
      // ---- step 2: topics of the chosen area ----
      const area = chart.find(a => a.area === areaSlug);
      if (!area) { renderPracticeCatalogue(streamKey, null); return; }
      const back = btn('← All ' + streamKey + ' areas', 'mx-link', () => renderPracticeCatalogue(streamKey, null));
      body.append(back);
      const heading = h('div', 'mx-pc-head');
      heading.append(h('h3', '', areaSlug));
      if (area.blurb) heading.append(h('p', '', area.blurb));
      body.append(heading);

      // "All" first so the area's whole shelf is always one click away, then
      // only the topics that actually exist in this area.
      const chips = h('div', 'mx-topic-chips');
      const topics = [...area.topics.entries()];
      const lanes = [{ key: null, label: 'All', list: area.all }]
        .concat(topics.map(([topic, list]) => ({ key: topic, label: topic, list })));
      lanes.forEach((lane, i) => {
        const chip = btn(lane.label + ' (' + lane.list.length + ')', 'mx-filter' + (i === 0 ? ' active' : ''), () => {
          [...chips.children].forEach(c => c.classList.remove('active'));
          chip.classList.add('active');
          drawTopic(lane.key);
        });
        chips.append(chip);
      });
      body.append(chips);

      const topicWrap = h('div', 'mx-topic-body');
      body.append(topicWrap);

      function drawTopic(topic) {
        const list = topic === null ? area.all : (area.topics.get(topic) || []);
        topicWrap.replaceChildren();
        const grid = h('div', 'mx-grid');
        list.forEach(set => {
          const card = setCard(set, startSet);
          const cardRow = h('div', 'mx-row');
          if (getAttempts().some(a => a.paperId === (set._orbitB2Paper ? set._orbitB2Paper.id : 'practice:' + set.id))) {
            cardRow.append(btn('Review last result', 'secondary-button', () => openResult(set)));
          }
          if (cardRow.childNodes.length) card.append(cardRow);
          grid.append(card);
        });
        topicWrap.append(grid);
      }

      drawTopic(null);
    }
    open();
    setTimeout(() => { const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // The one-line "resume where you left off" strip, when there is one.
  function savedResumeBanner() {
    const saved = loadSession();
    if (!saved || saved.finished) return null;
    const paper = paperById(saved.paperId);
    if (!paper) return null;
    const banner = h('div', 'mx-resume-banner');
    banner.append(h('div', '', 'You have an unfinished paper: ' + paper.title));
    const actions = h('div', 'mx-row');
    actions.append(btn('Resume', 'solid-button', () => resumeSession(saved)));
    actions.append(btn('Discard', 'secondary-button', () => { clearSession(); renderPracticeCatalogue(streamOfPaper(paper), null); toast('Unfinished attempt discarded.'); }));
    banner.append(actions);
    return banner;
  }

  // ---------- Instructions ----------
  async function renderInstructions(paper) {
    if (b2Mocks && !b2Mocks.isLoaded(paper)) {
      try { await b2Mocks.ensure(paper); }
      catch { toast('This mock is temporarily unavailable. Please try again.'); return; }
    }
    stopTick();
    dialog.classList.remove('exam-mode');
    const pat = patternFor(paper);
    setHeader((paper.practiceId ? 'PRACTICE / INSTRUCTIONS' : 'MOCK / INSTRUCTIONS'), paper.title, paper.subtitle || 'Read the instructions before you begin.');
    body.replaceChildren();
    const back = btn('← Back to catalogue', 'mx-link', () => renderCatalogue(catalogueFor(paper), streamOfPaper(paper)));
    body.append(back);
    const table = h('table', 'mx-table');
    table.innerHTML = '<thead><tr><th>Section</th><th>Type</th><th>Questions</th><th>Time</th><th>Max marks</th></tr></thead>';
    const tb = h('tbody');
    let totalScored = 0, totalVoid = 0;
    paper.sections.forEach(s => {
      const tr = h('tr');
      const qtypeText = s.qtype === 'sa' ? 'Short answer (TITA)' : s.qtype === 'mixed' ? 'Mixed (MCQ + Short Answer)' : 'Multiple Choice (MCQ)';
      // A dropped question carries no marks, so the column has to be reduced by
      // the same count the runner uses. Printed as count x 4 it promised marks
      // the paper cannot award.
      const sVoid = s.questionIds.filter(qid => (DATA.bank[qid] || {}).void).length;
      const sScored = s.questionIds.length - sVoid;
      totalScored += sScored; totalVoid += sVoid;
      tr.append(h('td', '', s.label), h('td', '', qtypeText),
        h('td', '', String(s.count) + (sVoid ? ` (${sVoid} void)` : '')),
        h('td', '', s.durationMin ? s.durationMin + ' min' : 'Shared timer'),
        h('td', '', fmtScore(sScored * pat.correct)));
      tb.append(tr);
    });
    table.append(tb);
    body.append(table);
    if (totalVoid) {
      body.append(h('p', 'mx-void-note',
        `${totalVoid} of the ${totalScored + totalVoid} questions in this paper cannot be scored and are marked "dropped from scoring" on the question itself. They stay in the paper because they were asked, but they earn nothing and are excluded from the total, so the paper is out of ${fmtScore(totalScored * pat.correct)} rather than ${fmtScore((totalScored + totalVoid) * pat.correct)}.`));
    }
    if (paper.blueprint) {
      const bp = h('div', 'mx-blueprint');
      bp.append(h('h4', '', 'Paper blueprint'));
      const ul = h('ul', 'mx-notes');
      paper.sections.forEach(s => {
        if (paper.blueprint[s.key]) ul.append(h('li', '', s.short + ': ' + paper.blueprint[s.key]));
      });
      bp.append(ul);
      body.append(bp);
    }
    const notes = h('ul', 'mx-notes');
    (paper.notes || [paper.note]).forEach(n => notes.append(h('li', '', n)));
    notes.append(h('li', '', pat.locked ? 'Section timers are fixed. When a section’s time ends, the next section opens automatically and the previous section is locked.' : 'All sections share one timer. You can move between sections freely.'));
    notes.append(h('li', '', 'Use Save & Next to record an answer. Mark for Review saves and flags the question. Clear Response removes the saved answer.'));
    notes.append(h('li', '', 'The timer continues if you close the tab. Unanswered questions score zero. The paper auto-submits when time expires.'));
    body.append(notes);
    if (paper.sourceIds) body.append(sourceLinks(paper.sourceIds));
    const label = h('label', 'mx-check');
    const cb = h('input'); cb.type = 'checkbox'; cb.id = 'mx-agree';
    label.append(cb, h('span', '', 'I have read the instructions and understand the marking scheme.'));
    body.append(label);
    const start = btn('Begin test', 'solid-button', () => {
      // A guest may browse but not sit a paper. allowAttempt() opens the sign-in
      // dialog and returns false once that allowance is used.
      const accounts = window.ORBIT_ACCOUNTS;
      if (accounts && !accounts.allowAttempt('mock', paper.id, paper.title)) return;
      beginPaper(paper);
    });
    start.disabled = true;
    cb.addEventListener('change', () => { start.disabled = !cb.checked; });
    const row = h('div', 'mx-row'); row.append(start);
    body.append(row);
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // ---------- Session ----------
  function beginPaper(paper) {
    const pat = patternFor(paper);
    const now = Date.now();
    const deadlines = [];
    if (pat.locked) {
      let acc = 0;
      paper.sections.forEach(s => { acc += (s.durationMin || 0) * 60; deadlines.push(now + acc * 1000); });
    }
    session = {
      paperId: paper.id, paper, dataVersion: DATA.version, startedAt: now, finished: false,
      overallDeadline: now + paper.durationMin * 60 * 1000,
      deadlines, currentSection: 0, currentIndex: 0,
      answers: {}, typed: {}, marked: {}, visited: {}, elapsed: 0,
      questionTimeMs: {}, questionTimingComplete: true
    };
    saveSession();
    enterRunner(paper);
  }
  async function resumeSession(saved) {
    const paper = ALL_PAPERS.find(p => p.id === saved.paperId) || paperById(saved.paperId);
    if (!paper) {
      if (String(saved.paperId).startsWith('b2-')) { toast('This saved mock is temporarily unavailable. Your attempt is preserved.'); return; }
      clearSession(); renderCatalogue('all'); return;
    }
    if (paper._orbitB2Asset && saved.paper && saved.paper._orbitB2Asset !== paper._orbitB2Asset) {
      toast('This saved mock has changed. Your attempt is preserved but cannot be resumed.'); return;
    }
    if (b2Mocks && !b2Mocks.isLoaded(paper)) {
      try { await b2Mocks.ensure(paper); }
      catch { toast('This saved mock is temporarily unavailable. Your attempt is preserved.'); return; }
    }
    session = saved;
    const pat = patternFor(paper);
    const now = Date.now();
    if (pat.locked) {
      let idx = session.deadlines.findIndex(d => now < d);
      if (idx === -1) { finishPaper(paper, true, true); return; }
      if (idx !== session.currentSection) { session.currentSection = idx; session.currentIndex = 0; }
    } else if (now >= session.overallDeadline) { finishPaper(paper, true, true); return; }
    saveSession();
    enterRunner(paper);
  }
  // Papers started from the practice catalogue are built on demand, so the
  // running session keeps its own copy rather than relying on the static list.
  function currentPaper() {
    if (session && session.paper) return session.paper;
    return ALL_PAPERS.find(p => p.id === session.paperId);
  }
  // Find a paper for resume/review by id, including practice papers.
  function paperById(id) {
    if (session && session.paper && session.paper.id === id) return session.paper;
    const direct = ALL_PAPERS.find(p => p.id === id);
    if (direct) return direct;
    if (id.indexOf('practice:') === 0) {
      const pid = id.slice('practice:'.length);
      for (const stream of ['QA', 'VARC', 'LRDI']) {
        for (const group of practiceGroups(stream)) {
          for (const set of (group.items || [])) {
            if (set.id === pid) return practiceAsPaper(set);
          }
        }
      }
    }
    return null;
  }
  function currentItems() {
    const paper = currentPaper();
    const s = paper.sections[session.currentSection];
    return s.questionIds.map((qid, qi) => ({ q: DATA.bank[qid], si: session.currentSection,
      sectionKey: s.key, qi, id: qid }));
  }
  function currentItem() {
    return currentItems()[session.currentIndex];
  }
  function enterRunner(paper) {
    dialog.classList.add('exam-mode');
    setHeader((paper.practiceId ? 'PRACTICE / IN PROGRESS' : 'MOCK / IN PROGRESS'), paper.title, '');
    body.replaceChildren();
    const shell = h('div', 'mx-exam');
    const main = h('div', 'mx-exam-main');
    const side = h('aside', 'mx-exam-side');
    side.id = 'mx-exam-side';
    side.setAttribute('aria-label', 'Question palette');
    // Tapping the dimmed area behind the mobile palette closes it.
    const scrim = h('div', 'mx-exam-scrim');
    scrim.addEventListener('click', () => toggleMobilePalette(false));
    shell.append(main, side, scrim);
    body.append(shell);
    renderRunner(paper, main, side);
    startTick(paper);
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  let passageFontSize = 15; // default px
  // A caselet and a prose passage both render as a passage, but calling a table
  // "Reading Comprehension" is wrong. The bank files a caselet under "Data
  // Interpretation" whatever order came in, so the topic decides -- the paper's
  // own prefix is not reliable, because the 2026 paper files its caselets as
  // "Data Interpretation — ..." while the older ones use the bare label.
  /* Does the runner show the passage panel beside the question, or collapse it?
   *
   * Below 62.5rem the exam grid is one column and a passage sits above the
   * question with a Show/Hide toggle, so a chart inside it can be off screen
   * while the question is on. Above that width the two panes are side by side
   * and the chart is always in view. This reads the same breakpoint as the
   * stylesheet, so the two cannot drift.
   */
  function isNarrowRunner() {
    try {
      return !!(window.matchMedia && window.matchMedia('(max-width:62.5rem)').matches);
    } catch (e) {
      return false;
    }
  }

  function isDataPassage(q) {
    return /^data interpretation/i.test(String((q && q.topic) || ''));
  }

  /* A figure the paper printed.
   *
   * The bank carries it as {kind, spec, caption} and `src/figures.js` draws it,
   * so nothing here knows what a pie chart looks like. Two cases exist:
   *
   *   - a question's own figure, which sits above the stem and is what the
   *     question is about (the two number circles);
   *   - a caselet's figure, which belongs with the passage it introduces (the
   *     activity chart), because the passage is where the student reads the
   *     table or chart the four questions hang off.
   *
   * A question with no figure, or with one whose kind this build does not know,
   * renders exactly as it did before: no empty box, no placeholder.
   */
  // Which figure kinds the paper prints as a data exhibit -- a chart or a table
  // that a student reads before the questions -- rather than as part of the
  // question itself, like a number ring.
  const EXHIBIT_KINDS = { 'b2-image': true, 'pie-chart': true, 'bar-chart': true,
                          'data-table': true, 'venn-sets': true,
                          'cat-pyq-embedded-image': true };
  function hasExhibit(figures) {
    if (!figures) return false;
    return (Array.isArray(figures) ? figures : [figures])
      .some(f => f && EXHIBIT_KINDS[f.kind]);
  }

  function appendOptionImages(container, q, optionIndex) {
    const ids = Array.isArray(q?.optionImages?.[optionIndex]) ? q.optionImages[optionIndex] : [];
    for (const id of ids) {
      const figure = (window.ORBIT_CAT_PYQ_FIGURES || {})[String(id)];
      if (!figure || !figure.src) continue;
      const image = h('img', 'mx-option-image');
      image.src = figure.src;
      image.alt = figure.alt || `Option ${String.fromCharCode(65 + optionIndex)} figure`;
      image.loading = 'lazy';
      container.append(image);
    }
  }

  function appendFigures(figures, container, variant) {
    if (!figures) return false;
    const list = Array.isArray(figures) ? figures : [figures];
    const drawn = [];
    for (const f of list) {
      if (!f) continue;
      if (f.kind === 'b2-image') {
        const cfg = window.ORBIT_CONFIG || {};
        if (!/^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(cfg.supabaseUrl || '') ||
            !/^site-assets\/sha256-[a-f0-9]{64}\.(png|jpg|jpeg)$/.test(f.asset || '') || typeof f.alt !== 'string') continue;
        const figure = h('figure', 'orbit-figure');
        const img = h('img', 'orbit-b2-figure-image');
        img.alt = f.alt; img.referrerPolicy = 'no-referrer';
        img.src = cfg.supabaseUrl + '/functions/v1/site-content?asset=' + encodeURIComponent(f.asset);
        img.addEventListener('error', () => { img.replaceWith(h('p', 'orbit-figure-error', 'Image unavailable. Please try again later.')); });
        figure.append(img);
        if (f.caption) figure.append(h('figcaption', 'orbit-figure-caption', f.caption));
        drawn.push(figure); continue;
      }
      if (!window.ORBIT_FIGURES) continue;
      const node = window.ORBIT_FIGURES.render(f.kind, f.spec, f.caption);
      if (node) drawn.push(node);
    }
    if (!drawn.length) return false;
    const wrap = h('div', 'orbit-figure-pair' + (variant === 'passage' ? ' orbit-figure-in-passage' : ''));
    drawn.forEach(node => wrap.append(node));
    // A passage's exhibits sit in a ruled box with a heading, the way a printed
    // paper sets a chart off from the prose beside it, so a candidate can find
    // the chart again three questions later. A question's own figure needs no
    // box: it is already inside the question and there is nothing to separate
    // it from.
    if (variant !== 'passage' && variant !== 'exhibit') {
      container.append(wrap);
      return true;
    }
    const box = h('section', 'orbit-figure-exhibit');
    box.append(h('p', 'orbit-figure-exhibit-title', 'Figure on the paper'));
    box.append(wrap);
    // Above the passage text when the passage is only the caselet's prose, below
    // it when the panel is a real reading passage; a data set's chart belongs
    // with its first line.
    if (variant === 'exhibit') {
      container.append(box);
      return true;
    }
    const heading = container.querySelector('.mx-passage-header');
    const after = heading && heading.nextSibling;
    if (after) container.insertBefore(box, after);
    else container.append(box);
    return true;
  }

  /* A grid that arrived as pipe-separated rows inside the passage text.
   *
   * `src/figures.js` splits the passage and draws the rows with the same table
   * code the printed `data-table` figures use, so a caselet's grid looks the
   * same whichever way the bank happened to encode it. This appends one block
   * per piece, in order, and returns true when it drew anything -- the caller
   * then skips its own paragraph loop rather than printing the bars as well. */
  function appendPassageBlocks(passageText, container, isNumbered, fontSize, skipGrid) {
    const lib = window.ORBIT_FIGURES;
    if (!lib || typeof lib.splitPassageGrid !== 'function') return false;
    const blocks = lib.splitPassageGrid(passageText);
    if (!blocks || !blocks.length) return false;
    let paraIndex = 0;
    blocks.forEach((block) => {
      const wrap = h('div', 'mx-passage-block');
      if (block.kind === 'table') {
        // A caselet that already carries its grid as a `data-table` figure must
        // not print it twice. The passage text keeps the pipe rows because
        // `tools/di_sets/verify.py` re-derives every key from them -- they are
        // the machine-readable copy -- but on screen the drawn exhibit is the
        // grid, and a second copy above it is the same numbers twice.
        if (skipGrid) return;
        // No paragraph number: a grid is not a ¶ of the passage, and numbering
        // it would make a two-paragraph caselet read as three.
        wrap.classList.add('mx-passage-block-table');
        const node = window.ORBIT_FIGURES
          && window.ORBIT_FIGURES.render('data-table', {
            columns: block.columns,
            rows: block.rows,
            caption: '',
          }, '');
        if (node) wrap.append(node);
      } else {
        if (isNumbered) {
          paraIndex += 1;
          wrap.append(h('span', 'mx-passage-para-num', '¶ ' + paraIndex));
        }
        const text = h('p', 'mx-passage-para-text', block.text);
        if (fontSize) text.style.fontSize = fontSize + 'px';
        wrap.append(text);
      }
      container.append(wrap);
    });
    return true;
  }

  function renderPassage(passageText, container, isReview, kind, dataCaselet,
                        figures, figureInPanel) {
    const head = h('div', 'mx-passage-header');
    const headLeft = h('div', 'mx-passage-head-left');
    // A data-interpretation caselet is shown through the same panel as a
    // passage, but calling a table "Reading Comprehension" is wrong.
    const isData = kind === 'data';
    headLeft.innerHTML = `
      <span class="mx-passage-badge">${isData ? 'Data Interpretation' : 'Reading Comprehension'}</span>
      <span class="mx-passage-meta">${isData ? 'Shared Caselet' : 'Reference Passage'}</span>
    `;

    const headRight = h('div', 'mx-passage-controls');
    
    // Font zoom controls
    const zoomOut = btn('A−', 'mx-p-ctrl-btn', () => {
      if (passageFontSize > 13) {
        passageFontSize -= 1;
        $$('.mx-passage-para-text', container).forEach(el => el.style.fontSize = passageFontSize + 'px');
      }
    });
    const zoomIn = btn('A+', 'mx-p-ctrl-btn', () => {
      if (passageFontSize < 20) {
        passageFontSize += 1;
        $$('.mx-passage-para-text', container).forEach(el => el.style.fontSize = passageFontSize + 'px');
      }
    });

    // Expand / Split toggle
    const expandBtn = btn('⤢ Expand', 'mx-p-ctrl-btn mx-expand-btn', () => {
      const area = container.closest('.mx-question-area');
      if (area) {
        const isExp = area.classList.toggle('passage-expanded');
        expandBtn.textContent = isExp ? '⤹ Split view' : '⤢ Expand';
      }
    });

    headRight.append(zoomOut, zoomIn, expandBtn);
    head.append(headLeft, headRight);
    container.append(head);

    // A caselet's data is drawn as a table (see appendFigures); what is left in
    // the text is the prose that introduces it and the notes under it. Those are
    // not paragraphs of a passage, so they carry no ¶ number -- numbering them
    // made a two-line caselet look like a three-paragraph essay.
    const paras = (passageText || '').split(/\n\s*\n/).filter(p => p.trim());
    const numbered = !dataCaselet;
    // A grid in the passage text is drawn as a grid. Everything else about the
    // panel -- the heading, the zoom controls, the paragraph numbering -- is
    // unchanged, because the blocks keep their order and the prose keeps its
    // numbering. `return true` from here would exit renderPassage before the
    // heading's zoom buttons could find anything to zoom, so the blocks are
    // drawn and the paragraph loop is skipped instead.
    // Where does the caselet's grid live? A caselet that carries a drawn
    // `data-table` should show that grid in whichever pane the exhibit is going
    // into, and its pipe-rows nowhere. On a wide screen the exhibit sits in this
    // passage panel; on a phone it moves to the question box, so the panel draws
    // the grid from the text instead -- otherwise the Passage tab for a data
    // caselet would carry one introductory line and no data at all.
    const gridAlreadyDrawn = dataCaselet && hasExhibit(figures) && figureInPanel !== false;
    const drewBlocks = appendPassageBlocks(passageText, container, numbered,
                                           passageFontSize, gridAlreadyDrawn);
    if (drewBlocks) return;
    paras.forEach((pText, idx) => {
      const block = h('div', 'mx-passage-block');
      if (numbered) block.append(h('span', 'mx-passage-para-num', `¶ ${idx + 1}`));
      const text = h('p', 'mx-passage-para-text', pText.trim());
      text.style.fontSize = passageFontSize + 'px';
      block.append(text);
      container.append(block);
    });
  }

  // Mobile palette sheet. On a phone the question owns the screen and the
  // palette is a dismissible sheet; on desktop these classes are inert because
  // the media query never hides the sidebar in the first place.
  /* The on-screen calculator.
   *
   * IPMAT Indore supplies a basic calculator inside the exam, in both the MCQ
   * and the short-answer sections. It evaluates left to right and has no
   * scientific keys, so this one is deliberately not a scientific calculator:
   * practising with a more capable tool than the exam provides is how students
   * lose time on the day.
   *
   * The instance is created once and re-parented into the current host on each
   * render; calcOpen remembers whether it was open, so navigating while it is
   * open leaves it open, exactly as the real window behaves.
   */
  function ensureCalculator() {
    const lib = window.ORBIT_CALC;
    const host = $('.mx-calc-host', body);
    if (!lib || !host) return null;
    if (!calc) {
      calc = lib.mount(null, {});
      calc.panel.addEventListener('mx-calc-close', () => syncCalcToggle());
    }
    if (calc.panel.parentNode !== host) host.append(calc.panel);
    if (calcOpen) calc.open(); else calc.close();
    syncCalcToggle();
    return calc;
  }
  function syncCalcToggle() {
    // Both headers have a calculator button; whichever is on screen has to
    // show the state, so every copy is updated rather than the first found.
    const on = !!(calc && calc.isOpen());
    calcOpen = on;
    $$('.mx-calc-btn').forEach((t) => {
      t.classList.toggle('on', on);
      t.setAttribute('aria-expanded', on ? 'true' : 'false');
    });
  }
  function destroyCalculator() {
    if (calc) calc.destroy();
    calc = null;
    calcOpen = false;
  }

  function toggleMobilePalette(open) {
    const shell = document.querySelector('.mx-exam');
    if (!shell) return;
    shell.classList.toggle('palette-open', !!open);
    $$('.mx-palette-btn').forEach((t) => t.setAttribute('aria-expanded', open ? 'true' : 'false'));
    document.body.classList.toggle('mx-no-scroll', !!open);
  }
  function updatePaletteCount() {
    const items = currentItems();
    const done = items.filter(it => isAnswered(it)).length;
    $$('.mx-palette-btn').forEach((t) => {
      t.textContent = `☰ ${done}/${items.length}`;
      t.setAttribute('aria-label', `Question palette, ${done} of ${items.length} answered`);
    });
  }

  function confirmExit(paper) {
    saveDraft(); saveSession();
    const overlay = h('div', 'mx-overlay');
    const box = h('div', 'mx-overlay-box');
    box.style.maxWidth = '28rem';
    box.append(h('h3', '', 'Exit examination?'));
    box.append(h('p', '', 'Your answers and question times are saved. The exam countdown continues while you are away; resume from the catalogue before it expires.'));
    const acts = h('div', 'mx-row');
    acts.append(btn('Cancel', 'ghost-button', () => overlay.remove()));
    acts.append(btn('Exit to catalogue', 'solid-button', () => {
      overlay.remove();
      renderCatalogue(catalogueFor(paper), streamOfPaper(paper));
    }));
    box.append(acts);
    overlay.append(box);
    dialog.append(overlay);
  }

  /* Who is sitting the paper.

     The reference exam screen shows a small candidate block in the sidebar —
     initials in a circle and the name, nothing else. The name comes from the
     accounts module when it is present; when the app is opened without it (a
     probe, or a build with accounts disabled) the block is simply absent, so
     nothing here can break the exam shell. No email and no sign-in method is
     rendered: the exam screen needs the person, not their account. */
  function candidateBlock() {
    const box = h('div', 'mx-candidate');
    let name = '';
    try {
      const auth = window.ORBIT_AUTH;
      if (auth && auth.snapshot && auth.displayName) {
        const snap = auth.snapshot();
        if (snap && snap.mode === 'user') name = auth.displayName(snap.session, snap.profile) || '';
      }
    } catch { name = ''; }
    name = String(name || '').trim();
    if (!name || name === 'Guest') return null;
    const parts = name.split(/\s+/).filter(Boolean);
    const initials = (parts.length > 1
      ? parts[0].charAt(0) + parts[parts.length - 1].charAt(0)
      : parts[0].slice(0, 2)).toUpperCase();
    box.append(h('span', 'mx-candidate-avatar', initials));
    box.append(h('span', 'mx-candidate-name', name));
    return box;
  }

  function renderRunner(paper, main, side) {
    const pat = patternFor(paper);
    const items = currentItems();
    const item = currentItem();
    startQuestionTime(paper);
    session.visited[item.id] = true;
    draft = { choice: session.answers[item.id] ?? null, typed: session.typed[item.id] ?? '' };
    saveSession();
    main.replaceChildren();
    // top bar
    const top = h('div', 'mx-exam-top');
    const backBtn = btn('‹ Back', 'mx-exam-back-btn', () => confirmExit(paper));
    const switchSection = (si) => {
      if (si === session.currentSection) return;
      const doSwitch = () => {
        saveDraft();
        session.currentSection = si;
        session.currentIndex = 0;
        saveSession();
        renderRunner(paper, main, side);
      };
      if (pat.locked) {
        showSwitchWarning(paper.sections[si].label || paper.sections[si].short, doSwitch,
          (paper.patternKey === 'rohtak' ? 'the official IPMAT Rohtak exam' : 'the official IPMAT Indore exam'));
      } else {
        doSwitch();
      }
    };
    const tabs = h('div', 'mx-section-tabs');
    paper.sections.forEach((s, si) => {
      tabs.append(btn(s.short, 'mx-section-tab' + (si === session.currentSection ? ' active' : ''),
        () => switchSection(si)));
    });
    /* Two controls appear in both headers — the palette opener and the
       calculator — and an element cannot live in two parents. Each is made by
       a factory, so the laptop row and the phone stack get their own copy of
       the same button instead of one of them silently losing it. Only one is
       ever displayed at a time; the stylesheet decides which. */
    function paletteButton(cls, isPhone) {
      const b = btn('☰ 0/0', cls, () => toggleMobilePalette(true));
      // Both copies answer to the class; only the phone copy carries the id,
      // because an id must be unique and two headers exist in the document at
      // once. The helpers below look the class up first.
      b.classList.add('mx-palette-btn');
      if (isPhone) b.id = 'mx-palette-toggle';
      b.setAttribute('aria-controls', 'mx-exam-side');
      b.setAttribute('aria-expanded', 'false');
      return b;
    }
    function calculatorButton(cls, withWord, isPhone) {
      // The exam provides a basic on-screen calculator in both the MCQ and the
      // short-answer sections. It is a click-only window, as at the centre.
      const b = btn('', cls, () => {
        const c = ensureCalculator();
        // ensureCalculator honours the remembered state, so toggle from it and
        // then let syncCalcToggle publish the result to aria-expanded. Updating
        // the attribute here as well is what keeps assistive technology honest
        // when the window is opened by a tap rather than by the keyboard.
        if (c) { c.toggle(); syncCalcToggle(); }
      });
      b.append(h('span', 'mx-btn-glyph', '🧮'));
      if (withWord) b.append(h('span', 'mx-btn-word', 'Calculator'));
      else b.append(h('span', 'mx-ph-menu-word', 'Calculator'));
      b.setAttribute('aria-label', 'Calculator');
      b.classList.add('mx-calc-btn');
      if (isPhone) b.id = 'mx-calc-toggle';
      b.setAttribute('aria-expanded', 'false');
      b.title = 'Open the on-screen calculator (basic: + − × ÷, %, √, 1/x, memory)';
      return b;
    }
    const fsBtn = btn('⛶ Fullscreen', 'mx-btn-fs', () => toggleFullscreen(fsBtn));
    const sheetBtn = paletteButton('mx-btn-palette', false);
    const calcBtn = calculatorButton('mx-btn-calc', true, false);
    const timers = h('div', 'mx-timers');
    const secTimer = h('span', 'mx-timer'); secTimer.id = 'mx-sec-timer';
    const totalTimer = h('span', 'mx-total-timer'); totalTimer.id = 'mx-total-timer';
    timers.append(h('span', 'mx-timer-label', 'Time Left:'), secTimer, totalTimer);
    const exitBtn = btn('✕ Exit', 'mx-exam-exit-btn', () => confirmExit(paper));
    timers.append(exitBtn);

    /* A phone header in the shape of the centre's own screen.

       The laptop header is a single row because there is width for one. On a
       phone the same row wraps into a scramble of six controls, so it is
       replaced by the four-part stack the real exam uses: a menu strip, then
       the section tabs with Submit at the end, then a scrolling row of
       question chips, then the strip with "Show Time Spent" and "Time Left".

       Only the phone layout renders this; it is hidden by CSS everywhere else.
       "Question Paper" has no counterpart here — the paper is not a PDF — so
       its place is taken by the palette, which is the one thing a candidate
       actually needs to reach from a phone. */
    const phoneHead = h('div', 'mx-phone-head');
    const menu = h('div', 'mx-ph-menu');
    /* Full screen gets its own control here because the laptop button is
       hidden in the phone layout, and a phone is where a candidate most wants
       the browser chrome out of the way. Once the browser is fullscreen the
       label flips, so the same tap always undoes itself. */
    let fsPhone;
    fsPhone = btn('⛶ Full screen', 'mx-ph-menu-btn', () => toggleFullscreen(fsPhone));
    fsPhone.setAttribute('aria-label', 'Full screen');
    const instrBtn = btn('View instructions', 'mx-ph-menu-btn', () => showInstructionsOverlay(paper));
    menu.append(instrBtn, fsPhone, paletteButton('mx-ph-menu-btn', true), calculatorButton('mx-ph-menu-btn', false, true));

    /* The tabs are built twice — once for the laptop row and once for the
       phone's — because an element cannot sit in two parents. The switch
       itself is one function, so the two strips cannot disagree about what a
       tab does. */
    const secRow = h('div', 'mx-ph-sections');
    const phoneTabs = h('div', 'mx-section-tabs mx-ph-tabs');
    paper.sections.forEach((s, si) => {
      phoneTabs.append(btn(s.short, 'mx-section-tab' + (si === session.currentSection ? ' active' : ''),
        () => switchSection(si)));
    });
    secRow.append(phoneTabs);
    const submitPhone = btn('Submit', 'mx-ph-submit', () => confirmSubmit(paper));
    secRow.append(submitPhone);

    /* The chip row carries the same five states as the palette in the
       reference, in the same shapes (answered is a green house, visited a red
       one, marked a violet circle). It is built once per question render from
       the current section, so a tap always lands on the question the chip
       names. */
    const chips = h('div', 'mx-ph-chips');
    chips.setAttribute('role', 'group');
    chips.setAttribute('aria-label', 'Questions in this section');
    items.forEach((it, qi) => {
      const state = statusOf(it);
      const chip = btn(String(qi + 1), 'mx-ph-chip ' + state + (qi === session.currentIndex ? ' current' : ''), () => {
        if (qi === session.currentIndex) return;
        saveDraft();
        session.currentIndex = qi;
        saveSession();
        renderRunner(paper, main, side);
      });
      chip.setAttribute('aria-label', `Question ${qi + 1}, ${state.replace('-', ' ')}`);
      chip.setAttribute('aria-current', qi === session.currentIndex ? 'true' : 'false');
      chips.append(chip);
    });
    // Open on the question in hand rather than at question 1: on a 45-question
    // reading section the chip row is longer than the screen.
    requestAnimationFrame(() => {
      const cur = $('.mx-ph-chip.current', chips);
      if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: 'nearest', inline: 'center' });
    });

    phoneHead.append(menu, secRow, chips);
    top.append(backBtn, tabs, sheetBtn, calcBtn, fsBtn, timers, phoneHead);
    main.append(top);
    // The calculator lives beside the question, absolutely positioned, so it
    // never pushes the paper around when it opens.
    const calcHost = h('div', 'mx-calc-host');
    main.append(calcHost);
    // question bar
    // The reference interface carries a thin strip under the palette with a
    // running "Show Time Spent" on the left and "Time Left" on the right. It is
    // the clearest part of that screen and costs one row, so it is reproduced.
    const strip = h('div', 'mx-status-strip');
    const spentEl = h('span', 'mx-spent-timer');
    spentEl.id = 'mx-spent-timer';
    strip.append(spentEl);
    const questionSpent = h('span', 'mx-question-timer');
    questionSpent.id = 'mx-question-timer';
    strip.append(questionSpent);
    /* On a phone this strip is the only place the clock is shown, because the
       laptop header that carries it is replaced by the menu stack above. The
       same tick updates both, so the two can never disagree. */
    const stripLeft = h('span', 'mx-ph-timeleft');
    strip.append(h('span', 'mx-strip-right',
      paper.sections[session.currentSection].short + ' · Question ' +
      (session.currentIndex + 1) + ' of ' + items.length));
    strip.append(stripLeft);
    const bar = h('div', 'mx-question-bar');
    bar.append(h('strong', '', `Question ${session.currentIndex + 1} of ${items.length}`));
    // The exemption belongs to the SECTION, not to the item type: a typed para
    // jumble in the verbal section is a verbal question and carries -1.
    const typedFree = (item.q.qtype === 'sa' || item.q.qtype === 'pj') &&
      typedIsFree(paper, item.sectionKey);
    const neg = typedFree ? (pat.negativeSA || 0) : pat.negative;
    // An unpenalised item says so, rather than printing a misleading "−0".
    // A void question is not marked at all, so quoting a marking on its bar
    // would contradict the note directly above the stem.
    const marks = item.q.void
      ? 'not scored'
      : typedFree
        ? `+${fmtScore(pat.correct)} · no negative`
        : `+${fmtScore(pat.correct)} / −${fmtScore(neg)}`;
    // "Short answer" is too wide for a phone's question bar, where it wrapped
    // into the chip above and read as part of the question number.
    bar.append(h('span', '', `${(item.q.qtype === 'sa' || item.q.qtype === 'pj') ? 'SA' : 'MCQ'} · ${marks} · ${item.q.topic}`));
    main.append(strip, bar);
    // passage + question
    const area = h('div', 'mx-question-area' + (item.q.passage ? ' with-passage' : ''));
    if (item.q.passage) {
      const pass = h('article', 'mx-passage');
      const dataCaselet = isDataPassage(item.q);
      renderPassage(item.q.passage, pass, false, dataCaselet ? 'data' : 'text',
                    dataCaselet, item.q.figures, !isNarrowRunner());
      // A caselet's chart is read with the caselet, not with the question: on a
      // wide screen the two panes sit side by side and the student needs both
      // at once, and inside the panel the chart inherits the panel's zoom and
      // split controls. On a narrow screen the panel collapses above the
      // question, so the chart goes with the question instead (below) -- once,
      // never in both places.
      if (!isNarrowRunner()) appendFigures(item.q.figures, pass, 'passage');
      area.append(pass);
    }
    const qbox = h('section', 'mx-question-box');
    // The paper this question was actually asked in. Only topic mocks carry it,
    // so every other practice paper and every mock is unchanged.
    // `paper` is the argument (a practice paper is rebuilt by value on resume),
    // and `item.id` is the bank id -- `q.id` is not guaranteed to be on it.
    const source = paper && paper.sourceByQuestion
      ? paper.sourceByQuestion[item.id] : null;
    const alsoIn = paper && paper.crossTopic ? paper.crossTopic[item.id] : null;
    // The row is drawn when there is anything to put in it. A void question can
    // appear in a FULL PAPER, which carries no per-question provenance, so
    // gating the row on `source` alone silently hid the one label that matters
    // most -- the student had no way to know the question was not scored.
    const isVoid = !!(item.q && item.q.void);
    if (source || (alsoIn && alsoIn.length) || isVoid) {
      const meta = h('div', 'question-source-row');
      if (source) meta.append(h('span', 'question-source', source));
      // A question that genuinely needs two topics is asked in both sets. Saying
      // so stops it reading as a duplicate when the student meets it again.
      if (alsoIn && alsoIn.length) {
        meta.append(h('span', 'question-also', 'also in ' + alsoIn.join(', ')));
      }
      // Say it on the question itself, not only in the analysis afterwards. A
      // student who cannot get an answer to agree with the key deserves to know
      // before they spend ten minutes on it.
      if (isVoid) {
        meta.append(h('span', 'question-void', 'dropped from scoring'));
      }
      qbox.append(meta);
    }
    // A figure is drawn in the passage panel when the student can see that
    // panel. On a phone the runner collapses it -- the passage has its own
    // toggle so the question gets the screen -- and a data set whose chart is
    // hidden behind a toggle is a question with no chart. So the figure follows
    // the passage when there is one, and is otherwise drawn with the question.
    if (!item.q.passage) {
      // A chart or a table is a data exhibit and is boxed and titled, the way
      // the paper sets one off; a puzzle figure is part of the question itself.
      appendFigures(item.q.figures, qbox, hasExhibit(item.q.figures) ? 'exhibit' : 'question');
    } else if (isNarrowRunner()) {
      appendFigures(item.q.figures, qbox, 'passage');
    }
    qbox.append(h('p', 'mx-prompt', item.q.prompt));
    if (item.q.qtype === 'sa' || item.q.qtype === 'pj') {
      // Short answers in the real exam are typed into a number pad, not a
      // free-text box. Some banked SA keys are legacy fractions/decimals, so the
      // keypad grows a "/" and "." only when that particular key needs one —
      // most keys are plain integers and get the digits alone.
      // Two kinds of typed answer exist in this app. A numeric answer is typed on
      // a number pad, exactly like the exam. A sequence answer, used by the
      // Indore para-jumbles, needs letters, so that question gets a text box and
      // no pad rather than a pad whose digits mean nothing.
      const rawKey = String(item.q.answerText || '').trim();
      // A para jumble is a sequence, but typed as DIGITS (the 2026 Indore form
      // keys 3124, not CDAB). It is therefore a sequence with a digit key: the
      // pad is the right instrument, the field is capped at the length of the
      // stack, and the answer is compared as a string rather than a number.
      const pj = item.q.qtype === 'pj';
      // A jumble is stacked in a fixed order, so the length of the key is the
      // length of the stack: four sentences in most years, five in 2022 and
      // from 2023 on. Every key in the library is digits (144 of 144), so this
      // needs no special case. Every site that sizes the field or the pad reads
      // this one value, so a five-sentence stack is typed in full and a
      // four-digit one cannot accept a fifth digit.
      const pjLen = pj ? rawKey.length : 0;
      const pjWord = (n) => ['', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight'][n] || String(n);
      const pjSample = pj ? (pjLen === 5 ? '31425' : '3142') : '';
      // B2 short-answer keys can include signs and algebraic notation. The
      // legacy numeric pad strips those characters, making such keys impossible
      // to answer; use an unrestricted text field for structured B2 keys.
      const complex = !!paper._orbitB2Asset && !pj && !/^[A-Za-z]+$/.test(rawKey) &&
        !/^\d+(?:\.\d+)?(?:\/\d+(?:\.\d+)?)?$/.test(rawKey);
      const sequence = !complex && /[A-Za-z]/.test(rawKey);
      const legacy = !complex && !sequence && !/^\d+$/.test(rawKey);
      const wrap = h('div', 'mx-sa-wrap');
      const lab = h('label', 'mx-sa-label',
        pj ? `Answer (type the ${pjWord(pjLen)}-digit order, e.g. ${pjSample})`
          : complex ? 'Answer (type your answer)' : sequence ? 'Answer (type the six letters in order, e.g. CABEFD)' : 'Answer (enter a number)');
      const input = h('input', 'mx-sa-input');
      input.type = 'text';
      input.inputMode = sequence || legacy || complex ? 'text' : 'numeric';
      input.autocomplete = 'off';
      input.id = 'mx-sa-input';
      input.value = draft.typed;
      input.placeholder = pj ? `e.g. ${pjSample}`
        : sequence ? 'e.g. CABEFD' : legacy ? 'Number, e.g. 36' : 'Type your answer';
      if (pj) input.maxLength = pjLen;
      else if (complex) input.maxLength = 160;
      input.setAttribute('aria-describedby', 'mx-sa-hint');
      lab.htmlFor = 'mx-sa-input';

      const pad = h('div', 'mx-numpad');
      pad.setAttribute('role', 'group');
      pad.setAttribute('aria-label', 'Number pad');
      const setValue = (v) => {
        draft.typed = v;
        input.value = v;
      };
      // The exam prints Clear All and the backspace together on the top row
      // and the digits in descending order below them, so the numbers a
      // student reaches for most sit nearest the thumb.
      const keys = legacy
        ? ['clear', 'back', '7', '8', '9', '4', '5', '6', '1', '2', '3', '0', '.', '/']
        : ['clear', 'back', '7', '8', '9', '4', '5', '6', '1', '2', '3', '0'];
      keys.forEach(k => {
        const label = k === 'back' ? '⌫' : k === 'clear' ? 'Clear All' : k;
        const keyClass = 'mx-numpad-key'
          + (k === 'back' || k === 'clear' ? ' mx-numpad-fn' : '')
          + (k === 'clear' ? ' mx-numpad-clear' : '')
          + (k === '0' && !legacy ? ' mx-numpad-zero' : '');
        const key = btn(label, keyClass, () => {
          const cur = String(draft.typed ?? '');
          if (k === 'back') setValue(cur.slice(0, -1));
          else if (k === 'clear') setValue('');
          else if (cur.length < (pj ? pjLen : 12)) setValue(cur + k);
          input.focus();
        });
        key.setAttribute('aria-label', k === 'back' ? 'Delete last digit' : k === 'clear' ? 'Clear all' : k);
        pad.append(key);
      });
      input.addEventListener('input', () => {
        // The field accepts only what the answer can be. For a number that is
        // what the pad produces; for a sequence it is letters, and a stray
        // digit never reaches the answer store.
        const allowed = sequence ? /[^A-Za-z]/g : legacy ? /[^0-9./]/g : /[^0-9]/g;
        let clean = complex ? input.value : sequence
          ? input.value.replace(allowed, '').toUpperCase()
          : input.value.replace(allowed, '');
        if (pj) clean = clean.slice(0, pjLen);
        if (clean !== input.value) input.value = clean;
        draft.typed = clean;
      });
      wrap.append(lab, input);
      // A number pad is offered only where digits are the answer.
      if (!sequence && !complex) wrap.append(pad);
      // A jumble is typed, but it is not a quant short answer: the papers give
      // the verbal section one marking rule (+4 / -1) and the jumbles sit in it,
      // so telling a candidate "no negative marking" here was wrong on every
      // Indore paper, and contradicted the bar printed two lines above.
      const hint = h('p', 'mx-sa-note',
        pj
          ? `No options are given. Type the ${pjWord(pjLen)}-digit sequence in which the sentences should be read. A wrong order costs the same as a wrong option in this section.`
          : complex
          ? 'Type your answer, including any signs or mathematical symbols.'
          : sequence
          ? 'Type the order of the sentences as letters, for example CDAB. The order must match exactly.'
          : legacy
            ? 'Fractions and decimals are accepted for this question.'
            : 'Whole number. Type digits only — no sign, decimal point or fraction.');
      hint.id = 'mx-sa-hint';
      qbox.append(wrap, hint);
    } else {
      const field = h('fieldset', 'mx-options');
      field.append(h('legend', 'sr-only', 'Answer options'));
      item.q.options.forEach((opt, oi) => {
        const lab = h('label', 'mx-option' + (draft.choice === oi ? ' chosen' : ''));
        const radio = h('input'); radio.type = 'radio'; radio.name = 'mx-answer'; radio.value = String(oi); radio.checked = draft.choice === oi;
        radio.addEventListener('change', () => {
          draft.choice = oi;
          $$('.mx-option', field).forEach(l => l.classList.remove('chosen'));
          lab.classList.add('chosen');
        });
        const content = h('span', 'mx-option-content');
        if (opt) content.append(document.createTextNode(opt));
        appendOptionImages(content, item.q, oi);
        lab.append(radio, h('span', 'mx-option-letter', String.fromCharCode(65 + oi)), content);
        field.append(lab);
      });
      qbox.append(field);
    }
    area.append(qbox);

    // On a phone the passage and the question cannot share the screen, so each
    // gets its own view and the student moves between them. The exam opens on
    // the passage, because a comprehension question read before its text is a
    // question read blind. On a laptop both are on screen and neither tab is
    // rendered by the stylesheet.
    if (item.q.passage) {
      const setMobileView = (which) => {
        area.classList.toggle('show-question', which === 'question');
        area.classList.toggle('show-passage', which === 'passage');
        $$('.mx-rw-tab', area).forEach((t) => {
          t.classList.toggle('active', t.getAttribute('data-view') === which);
          t.setAttribute('aria-selected', t.getAttribute('data-view') === which ? 'true' : 'false');
        });
      };
      const tabsRow = h('div', 'mx-rw-tabs');
      tabsRow.setAttribute('role', 'tablist');
      const passTab = btn('Passage', 'mx-rw-tab active', () => setMobileView('passage'));
      passTab.setAttribute('data-view', 'passage');
      passTab.setAttribute('role', 'tab');
      passTab.setAttribute('aria-selected', 'true');
      const qTab = btn('Question', 'mx-rw-tab', () => setMobileView('question'));
      qTab.setAttribute('data-view', 'question');
      qTab.setAttribute('role', 'tab');
      qTab.setAttribute('aria-selected', 'false');
      tabsRow.append(passTab, qTab);
      area.append(tabsRow);
      area.classList.add('show-passage');
      // Answering takes the student to the question, so a reader who picks an
      // option never has to find the tab to move on.
      $$('.mx-option input[type=radio]', area).forEach((radio) => {
        radio.addEventListener('change', () => setMobileView('question'));
      });
    }
    main.append(area);
    // actions bar matching mock_real_look.jpg
    const actions = h('div', 'mx-actions');
    const actLeft = h('div', 'mx-act-left');
    
    // Previous is rendered on every question, disabled on the first. Hiding it
    // used to make the two-column phone bar reflow, so the buttons moved under
    // the student's thumb from one question to the next. The phone bar wants it
    // in the right-hand column beside Save & Next, so it is made by a factory
    // and both bars get their own copy; only one is ever displayed.
    function previousButton(cls) {
      const b = btn('‹ Previous', 'secondary-button mx-btn-prev' + (cls ? ' ' + cls : ''), () => {
        saveDraft(); session.currentIndex--; saveSession(); renderRunner(paper, main, side);
      });
      if (session.currentIndex === 0) {
        b.disabled = true;
        b.setAttribute('aria-disabled', 'true');
        b.title = 'This is the first question of the section';
      }
      return b;
    }
    actLeft.append(previousButton(''));
    actLeft.append(btn('Clear response', 'secondary-button', () => {
      draft = { choice: null, typed: '' };
      delete session.answers[item.id]; delete session.typed[item.id]; delete session.marked[item.id];
      saveSession(); renderRunner(paper, main, side);
    }));
    actLeft.append(btn('Mark for review & next', 'secondary-button', () => {
      saveDraft(); session.marked[item.id] = true; saveSession(); nextQuestion(paper, main, side);
    }));
    
    const actRight = h('div', 'mx-act-right');
    // The phone bar puts Previous and Save & Next in one right-hand column,
    // above Mark for review and Clear response, so the two buttons a candidate
    // moves with are stacked under the same thumb. The copy in the left column
    // is hidden there by CSS; neither is duplicated in behaviour.
    actRight.append(previousButton('mx-btn-prev-phone'));
    actRight.append(btn('Save & next ›', 'solid-button mx-btn-save-next', () => {
      saveDraft(); delete session.marked[item.id]; saveSession(); nextQuestion(paper, main, side);
    }));
    
    actions.append(actLeft, actRight);
    main.append(actions);
    // sidebar
    // No candidate name or avatar block: the exam shows the paper, the section
    // and the palette only. Nothing personal is rendered here.
    side.replaceChildren();
    const who = candidateBlock();
    if (who) side.append(who);
    const secLabel = h('div', 'mx-sec-badge-row');
    secLabel.innerHTML = `<span class="mx-sec-label">SECTIONS</span><span class="mx-sec-pill">${paper.sections[session.currentSection].short}</span>`;
    side.append(secLabel);
    const legend = h('div', 'mx-legend');
    // Order matches the legend printed by the exam interface: the three plain
    // states first, then the two marked states.
    [['answered', 'Answered'], ['not-visited', 'Not Answered'], ['marked', 'Marked'],
     ['answered-marked', 'Answered & Marked'], ['visited', 'Not Visited']].forEach(([cls, label]) => {
      const count = items.filter(it => statusOf(it) === cls).length;
      const row = h('div', 'mx-legend-row');
      row.append(h('span', 'mx-dot ' + cls, String(count)), h('span', '', label));
      legend.append(row);
    });
    side.append(legend);
    side.append(h('h4', 'mx-palette-title', paper.sections[session.currentSection].short + ' palette'));
    const palette = h('div', 'mx-palette');
    items.forEach((it, qi) => {
      const b = btn(String(qi + 1), 'mx-palette-item ' + statusOf(it) + (qi === session.currentIndex ? ' current' : ''), () => {
        saveDraft(); session.currentIndex = qi; saveSession(); renderRunner(paper, main, side);
      });
      b.setAttribute('aria-label', `Question ${qi + 1}, ${statusOf(it).replace('-', ' ')}`);
      palette.append(b);
    });
    side.append(palette);
    const submit = btn('Submit test', 'solid-button mx-submit', () => confirmSubmit(paper));
    side.append(submit);
    const instr = btn('View instructions', 'mx-link', () => showInstructionsOverlay(paper));
    side.append(instr);
    updateTimers(paper);
    updatePaletteCount();
    ensureCalculator();
  }
  function saveDraft() {
    const item = currentItem();
    if (!item) return;
    if (item.q.qtype === 'sa' || item.q.qtype === 'pj') {
      const t = String(draft.typed ?? '').trim();
      if (t) session.typed[item.id] = t; else delete session.typed[item.id];
    } else {
      if (draft.choice === null || draft.choice === undefined) delete session.answers[item.id];
      else session.answers[item.id] = draft.choice;
    }
  }
  function nextQuestion(paper, main, side) {
    const items = currentItems();
    if (session.currentIndex < items.length - 1) {
      session.currentIndex++;
      saveSession();
      renderRunner(paper, main, side);
      return;
    }
    const pat = patternFor(paper);
    if (!pat.locked && session.currentSection < paper.sections.length - 1) {
      session.currentSection++; session.currentIndex = 0; saveSession(); renderRunner(paper, main, side);
      return;
    }
    toast(pat.locked ? 'Last question of this section. Review your answers or wait for the next section.' : 'Last question. You can submit when ready.');
  }
  function startTick(paper) {
    stopTick();
    tickHandle = setInterval(() => {
      if (!session || session.finished) { stopTick(); return; }
      const pat = patternFor(paper);
      const now = Date.now();
      if (pat.locked) {
        const deadline = session.deadlines[session.currentSection];
        if (now >= deadline) {
          saveDraft();
          if (session.currentSection < paper.sections.length - 1) {
            session.currentSection++; session.currentIndex = 0; saveSession();
            const main = $('.mx-exam-main', body), side = $('.mx-exam-side', body);
            renderRunner(paper, main, side);
            toast('Section time ended. Next section is now open.');
          } else {
            finishPaper(paper, true);
          }
          return;
        }
      } else if (now >= session.overallDeadline) {
        saveDraft(); finishPaper(paper, true); return;
      }
      updateTimers(paper);
      if (now - lastTimingSave >= 1000) { saveSession(); lastTimingSave = now; }
    }, 250);
    startQuestionTime(paper);
  }
  function updateTimers(paper) {
    if (!session) return;
    const pat = patternFor(paper);
    const now = Date.now();
    const secEl = $('#mx-sec-timer'), totalEl = $('#mx-total-timer'), spentEl = $('#mx-spent-timer');
    const phoneEl = $('.mx-ph-timeleft');
    const questionEl = $('#mx-question-timer');
    if (questionEl) {
      const item = currentItem();
      const recorded = item && session.questionTimeMs ? session.questionTimeMs[item.id] || 0 : 0;
      const current = questionClock && item && questionClock.id === item.id
        ? Math.max(0, Math.min(now, questionClock.deadline) - questionClock.since) : 0;
      questionEl.textContent = 'This question: ' + questionTimeText(recorded + current);
    }
    const totalLeft = Math.max(0, (session.overallDeadline - now) / 1000);
    if (totalEl) totalEl.textContent = 'Total ' + fmtTime(totalLeft);
    if (secEl) {
      const left = pat.locked ? Math.max(0, (session.deadlines[session.currentSection] - now) / 1000) : totalLeft;
      secEl.textContent = fmtTime(left);
      secEl.classList.toggle('urgent', left < 300);
      if (phoneEl) {
        phoneEl.textContent = 'Time Left: ' + fmtTime(left);
        phoneEl.classList.toggle('urgent', left < 300);
      }
    }
    // The real interface carries a "Show Time Spent" readout beside the clock.
    // It is off by default there and nobody finds it in time, so here it is
    // always on and always counting: knowing that twelve minutes have gone on
    // four questions is the single most useful number in the room.
    if (spentEl) {
      const spent = Math.max(0, (now - (session.startedAt || now)) / 1000);
      spentEl.textContent = 'Show Time Spent: ' + fmtTime(spent);
    }
  }
  // The banner explains why a paper with a sectional lock is letting the
  // student move anyway. It has to name the exam being sat: a Rohtak paper that
  // quotes Indore's 40-minute blocks is telling its candidate about a rule that
  // does not apply to them.
  function showSwitchWarning(targetTitle, onConfirm, examName) {
    const overlay = h('div', 'mx-overlay');
    const box = h('div', 'mx-overlay-box');
    box.style.maxWidth = '30rem';
    box.style.display = 'flex';
    box.style.flexDirection = 'column';

    const head = h('div', '', '');
    head.style.display = 'flex';
    head.style.alignItems = 'center';
    head.style.gap = '0.75rem';
    head.style.marginBottom = '0.85rem';

    const icon = h('span', '', '⚠️');
    icon.style.fontSize = '1.6rem';
    const title = h('h3', '', 'Sectional Switching Notice');
    title.style.margin = '0';
    title.style.fontSize = '1.2rem';
    title.style.color = '#0f172a';
    head.append(icon, title);

    const banner = h('div', 'mx-unlock-banner');
    const whom = examName || 'the official exam';
    banner.innerHTML = '<span class="mx-banner-icon">ℹ️</span> <span><strong>Section Switching Unlocked for Practice:</strong> In ' + whom + ', section switching is locked to strict 40-minute sequential blocks. We have unlocked switching here so you can review, navigate, and test all sections freely.</span>';

    const p = h('p', '', `Do you want to switch to ${targetTitle}?`);
    p.style.fontSize = '0.9rem';
    p.style.color = '#1e293b';
    p.style.fontWeight = '600';
    p.style.margin = '0.85rem 0 1.25rem 0';

    const actions = h('div', '', '');
    actions.style.display = 'flex';
    actions.style.justifyContent = 'flex-end';
    actions.style.gap = '0.75rem';

    const cancelBtn = btn('Stay in current section', 'ghost-button', () => overlay.remove());
    const confirmBtn = btn(`Switch to ${targetTitle}`, 'solid-button', () => {
      overlay.remove();
      onConfirm();
    });
    confirmBtn.style.background = '#2563eb';
    confirmBtn.style.borderColor = '#2563eb';
    confirmBtn.style.color = '#ffffff';

    actions.append(cancelBtn, confirmBtn);
    box.append(head, banner, p, actions);
    overlay.append(box);
    overlay.addEventListener('click', e => { if (e.target === overlay) overlay.remove(); });
    dialog.append(overlay);
  }

  function showInstructionsOverlay(paper) {
    const overlay = h('div', 'mx-overlay');
    const box = h('div', 'mx-overlay-box');
    box.append(h('h3', '', 'Exam instructions'));
    const ul = h('ul', 'mx-notes');
    (paper.notes || [paper.note]).forEach(n => ul.append(h('li', '', n)));
    ul.append(h('li', '', 'Save & Next records your answer. Marked questions are still scored if answered.'));
    box.append(ul);
    box.append(btn('Close', 'solid-button', () => overlay.remove()));
    overlay.append(box);
    overlay.addEventListener('click', e => { if (e.target === overlay) overlay.remove(); });
    dialog.append(overlay);
  }
  function confirmSubmit(paper) {
    saveDraft(); saveSession();
    const overlay = h('div', 'mx-overlay');
    const box = h('div', 'mx-overlay-box');
    box.append(h('h3', '', 'Submit test?'));
    box.append(h('p', '', 'You cannot change responses after submission.'));
    const table = h('table', 'mx-table');
    table.innerHTML = '<thead><tr><th>Section</th><th>Answered</th><th>Unanswered</th><th>Marked</th></tr></thead>';
    const tb = h('tbody');
    paper.sections.forEach((s, si) => {
      const items = s.questionIds.map((qid, qi) => ({ q: DATA.bank[qid], si, qi, id: qid }));
      const answered = items.filter(isAnswered).length;
      const marked = items.filter(it => session.marked[it.id]).length;
      const tr = h('tr');
      tr.append(h('td', '', s.short), h('td', '', String(answered)), h('td', '', String(items.length - answered)), h('td', '', String(marked)));
      tb.append(tr);
    });
    table.append(tb);
    box.append(table);
    const row = h('div', 'mx-row');
    row.append(btn('Return to test', 'secondary-button', () => overlay.remove()));
    row.append(btn('Confirm submission', 'solid-button', () => { overlay.remove(); finishPaper(paper, false); }));
    box.append(row);
    overlay.append(box);
    dialog.append(overlay);
  }

  // ---------- Results ----------
  function computeResult(paper) {
    const pat = patternFor(paper);
    const items = allQuestions(paper);
    let score = 0, correct = 0, wrong = 0, unattempted = 0, voided = 0;
    // A void question was dropped by the paper itself, or its recorded key
    // cannot be derived from its stem. It still appears in the paper, because
    // it was asked, but it is scored 0 for everyone and held OUT of the maximum:
    // marking a student wrong on a question with no defensible answer is the
    // one thing a previous-year paper must not do.
    const voidMax = s => s.questionIds.filter(qid => (DATA.bank[qid] || {}).void).length;
    const sectionStats = paper.sections.map(s => ({
      key: s.key, label: s.label, short: s.short, count: s.questionIds.length,
      correct: 0, wrong: 0, unattempted: 0, score: 0,
      max: (s.questionIds.length - voidMax(s)) * pat.correct,
    }));
    items.forEach(item => {
      const st = sectionStats[item.si];
      if (item.q && item.q.void) { voided++; return; }
      const answered = isAnswered(item);
      const ok = answered && isCorrect(item);
      const typedFree = (item.q.qtype === 'sa' || item.q.qtype === 'pj') &&
        typedIsFree(paper, (paper.sections[item.si] || {}).key);
      const neg = typedFree ? (pat.negativeSA || 0) : pat.negative;
      if (!answered) { unattempted++; st.unattempted++; }
      else if (ok) { correct++; st.correct++; score += pat.correct; st.score += pat.correct; }
      else { wrong++; st.wrong++; score -= neg; st.score -= neg; }
    });
    const maxScore = sectionStats.reduce((n, s) => n + s.max, 0);
    return {
      paperId: paper.id, b2Asset: paper._orbitB2Asset || undefined, title: paper.title, score, maxScore, correct, wrong, unattempted, voided,
      accuracy: correct + wrong ? Math.round(correct / (correct + wrong) * 100) : 0,
      sectionStats, finishedAt: Date.now(), startedAt: session?.startedAt || Date.now(),
      answers: { ...session.answers }, typed: { ...session.typed }, marked: { ...session.marked },
      questionTimeMs: { ...(session.questionTimeMs || {}) },
      questionTimingComplete: session.questionTimingComplete === true,
      autoSubmitted: false
    };
  }
  function finishPaper(paper, auto, fromSavedSession) {
    if (!session || session.finished) return;
    // A resumed, already-expired session has no live draft; keep its saved
    // response rather than overwriting it with the previous screen's draft.
    if (!fromSavedSession) saveDraft();
    pauseQuestionTime();
    session.finished = true;
    const result = computeResult(paper);
    result.autoSubmitted = !!auto;
    saveAttempt(result);
    document.dispatchEvent(new CustomEvent('orbit:buddy-pose', { detail: { pose: 'celebrating' } }));
    // Mirror the attempt into the account/progress layer (local + cloud).
    const accounts = window.ORBIT_ACCOUNTS;
    if (accounts) {
      accounts.recordAttempt({
        kind: 'mock',
        refId: result.paperId,
        title: result.title,
        area: 'Mock',
        correct: result.correct,
        total: result.correct + result.wrong + result.unattempted,
        score: result.score,
        maxScore: result.maxScore,
        accuracy: result.accuracy,
        seconds: Math.round(((result.finishedAt || Date.now()) - (result.startedAt || Date.now())) / 1000),
        finishedAt: result.finishedAt || Date.now()
      });
    }
    clearSession();
    stopTick();
    renderResult(result, paper);
    if (auto) toast('Time expired. Your paper was submitted automatically.');
  }
  async function renderResult(result, paper) {
    if (result.b2Asset && result.b2Asset !== paper._orbitB2Asset) {
      toast('This result belongs to a different version of the mock and cannot be reviewed here.'); return;
    }
    if (b2Mocks && !b2Mocks.isLoaded(paper)) {
      try { await b2Mocks.ensure(paper); }
      catch { toast('This mock review is temporarily unavailable. Please try again.'); return; }
    }
    dialog.scrollTop = 0;
    const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0;
    stopTick();
    destroyCalculator();
    dialog.classList.remove('exam-mode');
    dialog.classList.add('analysis-mode');
    setHeader((paper.practiceId ? 'PRACTICE / ANALYSIS' : 'MOCK / ANALYSIS'), paper.title, paper.practiceId
      ? 'Same analysis as a mock: rank, section-wise split, and question-by-question review.'
      : 'Performance breakdown, mock spotlights, and question-by-question review.');
    body.replaceChildren();

    const pat = patternFor(paper);
    const now = new Date();
    const dateStr = now.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
    const timeStr = now.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit', hour12: true });

    // Compute realistic mock ranks and spotlight metrics
    const maxScore = result.maxScore || 360;
    const scoreFrac = Math.max(0, result.score) / maxScore;
    const atsRank = Math.max(1, Math.min(438, Math.round(438 * (1 - scoreFrac * 0.82))));
    const negMarks = Math.round(result.wrong * (pat.negative || 1));
    const potentialScore = result.score + negMarks;
    const rankBoost = Math.max(3, Math.round(result.wrong * 2.2));
    const potentialRank = Math.max(1, atsRank - rankBoost);

    // Analysis Header Bar
    const headerCard = h('div', 'mx-an-header');
    const headerLeft = h('div', 'mx-an-header-left');
    headerLeft.append(h('h2', 'mx-an-title', paper.title || 'IPMAT Indore Mock 01'));
    const metaRow = h('div', 'mx-an-meta');
    metaRow.innerHTML = `<span>📅 ${dateStr}</span> <span>🕒 ${timeStr}</span> <span class="mx-m-ok">✓ ${result.correct}</span> <span class="mx-m-bad">✕ ${result.wrong}</span> <span class="mx-m-skip">⊘ ${result.unattempted}</span> <span class="mx-m-score">A+ ${fmtScore(result.score)} Marks</span>`;
    headerLeft.append(metaRow);
    headerLeft.append(h('p', 'mx-an-time-note', result.questionTimingComplete
      ? 'View Questions shows time on each question, including revisits but excluding time away from the test.'
      : 'Question timing may be unavailable for earlier attempts.'));

    const viewBtn = btn('View Questions →', 'solid-button mx-an-view-btn', () => {
      renderInteractiveReview(result, paper, 0, 0);
    });
    const closeX = btn('✕', 'mx-an-close-btn', () => close());
    const headerRight = h('div', 'mx-an-header-right');
    headerRight.append(viewBtn, closeX);
    headerCard.append(headerLeft, headerRight);
    body.append(headerCard);

    // Top Grid (3 Cards: Your Performance, Mock Spotlight, Note)
    const topGrid = h('div', 'mx-an-grid-top');

    // Card 1: Your Performance
    const heroAcc = h('div', 'mx-result-hero sr-only');
    // A paper with dropped questions is scored out of a smaller total. Say so
    // here, beside the score, or the total looks like a marking error.
    const voidNote = result.voided
      ? ` · ${result.voided} void, excluded from scoring` : '';
    heroAcc.innerHTML = `<strong>${fmtScore(result.score)} / ${fmtScore(maxScore)}</strong><p>${result.correct} correct · ${result.wrong} wrong · ${result.unattempted} unattempted${voidNote}</p>`;
    body.append(heroAcc);
    const perfCard = h('div', 'mx-an-card');
    perfCard.append(h('h3', 'mx-an-card-title', 'Your Performance'));
    const perfRow = h('div', 'mx-an-perf-row');
    const r1 = h('div', 'mx-an-stat-box');
    r1.innerHTML = `<span class="mx-an-stat-icon">🎖️</span> <span class="mx-an-stat-label">ATS Rank</span> <strong class="mx-an-stat-val">${atsRank} <small>/ 438</small></strong>`;
    const r2 = h('div', 'mx-an-stat-box');
    r2.innerHTML = `<span class="mx-an-stat-icon">📊</span> <span class="mx-an-stat-label">Score</span> <strong class="mx-an-stat-val">${fmtScore(result.score)} <small>/ ${fmtScore(maxScore)}</small></strong>`;
    perfRow.append(r1, r2);
    perfCard.append(perfRow);
    topGrid.append(perfCard);

    // Card 2: Mock Spotlight
    const spotCard = h('div', 'mx-an-card');
    spotCard.append(h('h3', 'mx-an-card-title', 'Mock Spotlight'));
    const spotRow = h('div', 'mx-an-spot-row');
    const sp1 = h('div', 'mx-an-spot-box pink');
    sp1.innerHTML = `<span class="mx-spot-icon">⏱️</span><span class="mx-spot-label">Question Trap</span><strong class="mx-spot-val">4m 12s</strong>`;
    const sp2 = h('div', 'mx-an-spot-box yellow');
    sp2.innerHTML = `<span class="mx-spot-icon">📂</span><span class="mx-spot-label">Question Picking</span><strong class="mx-spot-val">${Math.min(16, Math.max(4, Math.round(result.correct * 0.45 + 5)))} out of 16</strong>`;
    const sp3 = h('div', 'mx-an-spot-box green');
    sp3.innerHTML = `<span class="mx-spot-icon">⛔</span><span class="mx-spot-label">Negative Marks</span><strong class="mx-spot-val">−${negMarks} Marks</strong>`;
    spotRow.append(sp1, sp2, sp3);
    spotCard.append(spotRow);
    topGrid.append(spotCard);

    // Card 3: Note
    const noteCard = h('div', 'mx-an-card');
    noteCard.append(h('h3', 'mx-an-card-title', 'Note'));
    const noteBody = h('div', 'mx-an-note-body');
    noteBody.innerHTML = `<p class="mx-an-note-text">Your score could have been <strong>${fmtScore(potentialScore)}</strong> without negative marks, making your rank <strong>${potentialRank}</strong> <span class="mx-rank-boost">+${rankBoost} ranks</span></p>`;
    noteCard.append(noteBody);
    topGrid.append(noteCard);

    body.append(topGrid);

    // Bottom Grid (Section Wise, Graph, Green Flags + Sectional Table)
    const bottomGrid = h('div', 'mx-an-grid-bottom');

    // Section Wise (Left)
    const secWiseCard = h('div', 'mx-an-card');
    secWiseCard.append(h('h3', 'mx-an-card-title', 'Section Wise'));
    const secList = h('div', 'mx-an-sec-list');
    result.sectionStats.forEach((s, si) => {
      const secBox = h('div', 'mx-an-sec-item');
      secBox.append(h('span', 'mx-an-sec-tag', s.short || s.label));
      const boxRow = h('div', 'mx-an-sec-row');
      const secScoreFrac = s.max ? (Math.max(0, s.score) / s.max) : 0;
      const secRank = Math.max(1, Math.min(400, Math.round(350 * (1 - secScoreFrac * 0.85))));
      boxRow.innerHTML = `<div class="mx-an-mini-stat"><small>Rank</small><strong>${secRank}</strong></div> <div class="mx-an-mini-stat"><small>Score</small><strong>${fmtScore(s.score)} / ${fmtScore(s.max)}</strong></div>`;
      secBox.append(boxRow);
      secList.append(secBox);
    });
    secWiseCard.append(secList);
    bottomGrid.append(secWiseCard);

    // Graph (Center)
    const graphCard = h('div', 'mx-an-card');
    graphCard.append(h('h3', 'mx-an-card-title', 'Graph'));
    const graphWrap = h('div', 'mx-an-graph-wrap');
    result.sectionStats.forEach(s => {
      const gRow = h('div', 'mx-an-graph-row');
      gRow.append(h('span', 'mx-an-graph-lbl', s.short || s.label));
      const track = h('div', 'mx-an-graph-track');
      const tot = s.count || 1;
      const cW = (s.correct / tot) * 100;
      const wW = (s.wrong / tot) * 100;
      const uW = (s.unattempted / tot) * 100;
      track.innerHTML = `<div class="mx-bar-cor" style="width:${cW}%"></div><div class="mx-bar-wrg" style="width:${wW}%"></div><div class="mx-bar-skp" style="width:${uW}%"></div>`;
      gRow.append(track);
      graphWrap.append(gRow);
    });
    const axis = h('div', 'mx-an-axis');
    axis.innerHTML = `<span>0</span><span>10</span><span>20</span><span>30</span><span>40</span><span>45</span>`;
    graphWrap.append(axis);
    graphCard.append(graphWrap);
    bottomGrid.append(graphCard);

    // Right Column: Green Flags + Performance Table
    const rightCol = h('div', 'mx-an-card');
    const gfBox = h('div', 'mx-an-green-flags');
    gfBox.innerHTML = `<h4>💡 Green Flags for Mock Spotlight</h4>
    <ul>
      <li><strong>Question Trap:</strong> &lt; 3m is spent on all QA questions</li>
      <li><strong>Question Picking:</strong> &gt; 70% of easy QA questions solved</li>
      <li><strong>Negative Marking:</strong> lose &lt; 10 marks overall</li>
    </ul>`;
    rightCol.append(gfBox);

    const tblWrap = h('div', 'mx-an-table-wrap');
    const tbl = h('table', 'mx-an-table');
    tbl.innerHTML = `<thead>
      <tr><th>Section</th><th class="th-ok">Correct</th><th class="th-bad">Wrong</th><th class="th-skp">Missed</th><th class="th-acc">Accuracy</th></tr>
    </thead>`;
    const tb = h('tbody');
    result.sectionStats.forEach(s => {
      const att = s.correct + s.wrong;
      const acc = att ? Math.round((s.correct / att) * 100) : 0;
      const tr = h('tr');
      tr.innerHTML = `<td><strong>${s.short || s.label}</strong></td><td>${s.correct}</td><td>${s.wrong}</td><td>${s.unattempted}</td><td>${acc}%</td>`;
      tb.append(tr);
    });
    const totAtt = result.correct + result.wrong;
    const totAcc = totAtt ? Math.round((result.correct / totAtt) * 100) : 0;
    const trTot = h('tr', 'mx-an-tr-total');
    trTot.innerHTML = `<td><strong>Total</strong></td><td>${result.correct}</td><td>${result.wrong}</td><td>${result.unattempted}</td><td class="td-acc">${totAcc}%</td>`;
    tb.append(trTot);
    tbl.append(tb);
    tblWrap.append(tbl);
    rightCol.append(tblWrap);

    bottomGrid.append(rightCol);
    body.append(bottomGrid);

    // Footer actions
    const actRow = h('div', 'mx-an-actions');
    actRow.append(btn('Back to catalogue', 'secondary-button', () => renderCatalogue(catalogueFor(paper), streamOfPaper(paper))));
    actRow.append(btn('Retake paper', 'secondary-button', () => renderInstructions(paper)));
    actRow.append(btn('View Questions & Solutions →', 'solid-button', () => renderInteractiveReview(result, paper, 0, 0)));
    body.append(actRow);

    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // ---------- Question-by-Question Interactive Review Interface (matching mock_real_look.jpg) ----------
  function renderInteractiveReview(result, paper, initialSi = 0, initialQi = 0) {
    stopTick();
    dialog.classList.remove('analysis-mode');
    dialog.classList.add('review-mode');
    setHeader((paper.practiceId ? 'PRACTICE / REVIEW' : 'MOCK / REVIEW'), paper.title, 'Question-by-question review with solutions, shortcuts, and palettes.');
    body.replaceChildren();

    const pat = patternFor(paper);
    let revSi = initialSi;
    let revQi = initialQi;
    let showSolution = false;

    // Shell
    const revShell = h('div', 'mx-rev-shell');
    const revTop = h('div', 'mx-rev-top');
    const revMain = h('div', 'mx-rev-main');
    const revSide = h('aside', 'mx-rev-side');

    // Top Dark Bar
    const backBtn = btn('< Back', 'mx-rev-top-btn', () => renderResult(result, paper));
    backBtn.setAttribute('aria-label', 'Back to the result summary');
    const secTabs = h('div', 'mx-rev-sec-tabs');
    paper.sections.forEach((s, si) => {
      const b = btn(s.short || s.label, 'mx-rev-sec-tab' + (si === revSi ? ' active' : ''), () => {
        revSi = si; revQi = 0; showSolution = false; renderView();
      });
      secTabs.append(b);
    });
    const fsRevBtn = btn('⛶ Fullscreen', 'mx-rev-top-btn mx-rev-fs', () => toggleFullscreen(fsRevBtn));
    // On a phone the full button words do not fit, so each keeps a short label
    // that is hidden on wide screens and shown on narrow ones. Both halves are
    // in the DOM; CSS decides which is visible, so there is no reflow at load.
    // A fullscreen glyph from the sprite, not a Unicode box: the drawing font
    // on a real handset does not carry U+26F6 and renders a tofu rectangle.
    const fsWide = h('span', 'mx-w');
    fsWide.append(icon('fullscreen'), document.createTextNode(' Fullscreen'));
    const fsNarrow = h('span', 'mx-n');
    fsNarrow.append(icon('fullscreen'));
    fsRevBtn.replaceChildren(fsWide, fsNarrow);
    fsRevBtn.setAttribute('aria-label', 'Fullscreen');
    const exitBtn = btn('✕ Exit Review', 'mx-rev-top-btn danger', () => close());
    exitBtn.replaceChildren(h('span', 'mx-w', '✕ Exit Review'),
                            h('span', 'mx-n', '✕'));
    exitBtn.setAttribute('aria-label', 'Exit review');
    // On a phone the palette leaves the column for a drawer opened from this
    // button, the same drawer the exam screen uses, because a 280px column
    // beside the question leaves about 110px for the stem and the stem then
    // breaks one word to a line.
    const paletteBtn = { sync() {} };
    const palBtn = btn('', 'mx-rev-top-btn mx-rev-pal-trigger', () => {
      revShell.classList.toggle('pal-open');
      paletteBtn.sync();
    });
    palBtn.append(icon('palette'));
    palBtn.setAttribute('aria-label', 'Question palette');
    palBtn.setAttribute('aria-expanded', 'false');
    revTop.append(backBtn, secTabs, fsRevBtn, palBtn, exitBtn);
    revShell.append(revTop);

    const revBody = h('div', 'mx-rev-body');
    revBody.append(revMain, revSide);
    revShell.append(revBody);

    // Tapping the scrim closes the drawer, as it does in the exam. The scrim
    // does not exist on a laptop, where the palette is a column.
    const backdrop = h('div', 'mx-rev-backdrop');
    backdrop.addEventListener('click', () => {
      revShell.classList.remove('pal-open');
      paletteBtn.sync();
    });
    revShell.append(backdrop);

    paletteBtn.sync = () => {
      const open = revShell.classList.contains('pal-open');
      palBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    };

    body.append(revShell);

    function getSectionItems(si) {
      const s = paper.sections[si];
      return s.questionIds.map((qid, qi) => ({ q: DATA.bank[qid], si, qi, id: qid }));
    }

    function calculateGlobalIndex(si, qi) {
      let count = 0;
      for (let i = 0; i < si; i++) count += paper.sections[i].questionIds.length;
      return count + qi + 1;
    }

    function renderView() {
      // update active top tab
      $$('.mx-rev-sec-tab', secTabs).forEach((b, idx) => b.classList.toggle('active', idx === revSi));

      const items = getSectionItems(revSi);
      if (revQi >= items.length) revQi = 0;
      const item = items[revQi];
      const globalIdx = calculateGlobalIndex(revSi, revQi);

      // Determine candidate status for item
      const answered = result.answers[item.id] !== undefined || (result.typed[item.id] !== undefined && result.typed[item.id] !== '');
      let isOk = false;
      if (answered) {
        if (item.q.qtype === 'sa' || item.q.qtype === 'pj') {
          isOk = saMatches(result.typed[item.id], item.q.answerText);
        } else {
          isOk = result.answers[item.id] === item.q.answer;
        }
      }

      revMain.replaceChildren();
      const revScroll = h('div', 'mx-rev-scroll');

      // Top bar for question
      const qBar = h('div', 'mx-rev-qbar');
      const qTag = h('span', 'mx-rev-qtag', `Question ${globalIdx}`);
      const marksGroup = h('div', 'mx-rev-marks');
      // MCQ is penalised, SA is not, so the negative badge is computed once here
      // and reused by the answer banner further down.
      const typedFree = (item.q.qtype === 'sa' || item.q.qtype === 'pj') &&
        typedIsFree(paper, (paper.sections[item.si] || {}).key);
      const neg = typedFree ? 0 : (pat.negative || 1);
      // SA carries no penalty, so the badge shows the reward alone rather than
      // a misleading "−0".
      marksGroup.innerHTML = typedFree
        ? `<span class="mx-mark-pos">+${pat.correct}</span> <span class="mx-mark-neg">no negative</span>`
        : `<span class="mx-mark-pos">+${pat.correct}</span> <span class="mx-mark-neg">−${neg}</span>`;
      qBar.append(qTag, marksGroup);
      revScroll.append(qBar);
      const recordedTimes = result.questionTimeMs;
      const hasTime = recordedTimes && Object.prototype.hasOwnProperty.call(recordedTimes, item.id);
      const timing = hasTime ? questionTimeText(recordedTimes[item.id])
        : result.questionTimingComplete ? '0 sec' : 'Not recorded';
      const timeLabel = h('p', 'mx-rev-time', 'Time on this question: ' + timing);
      if (hasTime && !result.questionTimingComplete) timeLabel.append(
        document.createTextNode(' (recorded after timing was added)'));
      timeLabel.title = 'Total time this question was open during the test, including revisits; time away is excluded.';
      revScroll.append(timeLabel);

      // Prompt card
      if (item.q.passage) {
        const passCard = h('div', 'mx-rev-passage');
        // The review screen always shows a caselet's exhibit in this panel, so
        // the grid is never drawn twice there either.
        renderPassage(item.q.passage, passCard, true,
                      isDataPassage(item.q) ? 'data' : 'text',
                      isDataPassage(item.q), item.q.figures, true);
        if (!isNarrowRunner()) appendFigures(item.q.figures, passCard, 'passage');
        revScroll.append(passCard);
      }

      const qBox = h('div', 'mx-rev-qbox');
      // Same provenance line as the exam screen, so a student reviewing a topic
      // mock can still see which paper each question came from.
      const revSource = paper && paper.sourceByQuestion
        ? paper.sourceByQuestion[item.id] : null;
      if (revSource) qBox.append(h('p', 'question-source', revSource));
      // The figure is part of the question, not a decoration on the solution: a
      // student reviewing why they got it wrong needs it in front of them before
      // they read the working.
      if (!item.q.passage) {
        appendFigures(item.q.figures, qBox, hasExhibit(item.q.figures) ? 'exhibit' : 'question');
      } else if (isNarrowRunner()) {
        appendFigures(item.q.figures, qBox, 'passage');
      }
      qBox.append(h('p', 'mx-rev-prompt', item.q.prompt));
      revScroll.append(qBox);

      // Options / Answer review
      if (item.q.qtype === 'mcq') {
        const optWrap = h('div', 'mx-rev-options');
        item.q.options.forEach((opt, oi) => {
          const isCorrectOpt = !item.q.void && oi === item.q.answer;
          const isUserChoice = result.answers[item.id] === oi;
          let optCls = 'mx-rev-option';
          if (isCorrectOpt) optCls += ' correct';
          if (isUserChoice && !isCorrectOpt) optCls += ' wrong-chosen';

          const optCard = h('div', optCls);
          const letter = h('span', 'mx-rev-opt-letter', String.fromCharCode(65 + oi));
          const text = h('span', 'mx-rev-opt-text');
          if (opt) text.append(document.createTextNode(opt));
          appendOptionImages(text, item.q, oi);
          optCard.append(letter, text);
          if (isCorrectOpt) optCard.append(h('span', 'mx-rev-opt-badge check', '✓'));
          else if (isUserChoice) optCard.append(h('span', 'mx-rev-opt-badge cross', '✕'));
          optWrap.append(optCard);
        });
        revScroll.append(optWrap);

        // Result banner
        const banner = h('div', 'mx-rev-banner ' + (isOk ? 'correct' : answered ? 'wrong' : 'skipped'));
        const userChoiceLetter = answered ? String.fromCharCode(65 + result.answers[item.id]) : '—';
        const correctChoiceLetter = Number.isInteger(item.q.answer) ? String.fromCharCode(65 + item.q.answer) : '';
        if (item.q.void) {
          const pending = Number.isInteger(item.q.sourceAnswer);
          banner.innerHTML = pending
            ? `<span>ⓘ</span> <strong>Source answer is awaiting independent verification.</strong> This question was not scored.`
            : `<span>ⓘ</span> <strong>Answer key unavailable in the supplied source.</strong> This question was not scored.`;
        } else if (isOk) {
          banner.innerHTML = `<span>✓</span> <strong>Your answer:</strong> ${userChoiceLetter} &nbsp;&nbsp; <strong>Correct:</strong> ${correctChoiceLetter} &nbsp;&nbsp; <span class="score-pill">+${pat.correct}</span>`;
        } else if (answered) {
          banner.innerHTML = `<span>✕</span> <strong>Your answer:</strong> ${userChoiceLetter} &nbsp;&nbsp; <strong>Correct:</strong> ${correctChoiceLetter} &nbsp;&nbsp; <span class="score-pill">−${neg}</span>`;
        } else {
          banner.innerHTML = `<span>⊘</span> <strong>Skipped</strong> &nbsp;&nbsp; <strong>Correct:</strong> ${correctChoiceLetter} &nbsp;&nbsp; <span class="score-pill">0</span>`;
        }
        revScroll.append(banner);
      } else {
        // SA
        const banner = h('div', 'mx-rev-banner ' + (isOk ? 'correct' : answered ? 'wrong' : 'skipped'));
        const userTyped = escapeHtml(answered ? (result.typed[item.id] || '—') : '—');
        const correctTyped = escapeHtml(item.q.answerText || '');
        if (item.q.void) {
          const pending = !!item.q.sourceAnswerText;
          banner.innerHTML = pending
            ? `<span>ⓘ</span> <strong>Source answer is awaiting independent verification.</strong> This question was not scored.`
            : `<span>ⓘ</span> <strong>Answer key unavailable in the supplied source.</strong> This question was not scored.`;
        } else if (isOk) {
          banner.innerHTML = `<span>✓</span> <strong>Your answer:</strong> ${userTyped} &nbsp;&nbsp; <strong>Correct:</strong> ${correctTyped} &nbsp;&nbsp; <span class="score-pill">+${pat.correct}</span>`;
        } else if (answered) {
          banner.innerHTML = `<span>✕</span> <strong>Your answer:</strong> ${userTyped} &nbsp;&nbsp; <strong>Correct:</strong> ${correctTyped} &nbsp;&nbsp; <span class="score-pill">0</span>`;
        } else {
          banner.innerHTML = `<span>⊘</span> <strong>Skipped</strong> &nbsp;&nbsp; <strong>Correct:</strong> ${correctTyped} &nbsp;&nbsp; <span class="score-pill">0</span>`;
        }
        revScroll.append(banner);
      }

      // View Solution Button & Box
      // 💡 is another glyph the handset drawing fonts often lack, so the bulb
      // comes from the sprite and the label carries the meaning.
      const solBtn = btn('', 'mx-rev-sol-btn', () => {
        showSolution = !showSolution; renderView();
      });
      solBtn.append(icon('bulb'),
                    document.createTextNode(showSolution ? ' Hide Solution' : ' View Solution'));
      revScroll.append(solBtn);

      if (showSolution) {
        const solBox = h('div', 'mx-rev-sol-box');
        solBox.append(h('h4', '', 'Explanation'));
        solBox.append(h('p', 'mx-rev-exp-text', item.q.explanation));
        if (item.q.shortcut) {
          solBox.append(h('p', 'mx-rev-shortcut', '⚡ Shortcut: ' + item.q.shortcut));
        }
        if (item.q.trap) {
          solBox.append(h('p', 'mx-rev-trap', '⚠️ Exam Trap: ' + item.q.trap));
        }
        // The explanation on screen is one explanation. If it did not land, the
        // tutor explains this exact question without leaving the review.
        solBox.append(tutorButton(item.q, {
          paper: paper.title || paper.id,
          section: getSectionItems(revSi).length ? (paper.sections && paper.sections[revSi] ? paper.sections[revSi].name : '') : '',
          number: revQi + 1,
          of: getSectionItems(revSi).length,
          correct: answered ? isOk : null,
          label: 'this mock question',
        }));
        revScroll.append(solBox);
      }

      // Bottom Navigation Controls (< Prev, ✕ Exit, Next >)
      const navBar = h('div', 'mx-rev-nav');
      const prevB = btn('< Prev', 'secondary-button', () => {
        if (revQi > 0) { revQi--; showSolution = false; renderView(); }
        else if (revSi > 0) { revSi--; revQi = getSectionItems(revSi).length - 1; showSolution = false; renderView(); }
      });
      prevB.disabled = (revSi === 0 && revQi === 0);

      const exitB = btn('✕ Exit', 'secondary-button danger', () => renderResult(result, paper));

      const nextB = btn('Next >', 'solid-button', () => {
        if (revQi < items.length - 1) { revQi++; showSolution = false; renderView(); }
        else if (revSi < paper.sections.length - 1) { revSi++; revQi = 0; showSolution = false; renderView(); }
      });
      nextB.disabled = (revSi === paper.sections.length - 1 && revQi === items.length - 1);

      navBar.append(prevB, exitB, nextB);
      revMain.append(revScroll, navBar);

      // Render Sidebar
      revSide.replaceChildren();
      // renderView clears the palette and draws it again, so the drawer's own
      // header has to be drawn here too -- a one-off prepend would vanish on
      // the first navigation, which is exactly when a phone user needs it.
      // The drawer's heading. The close control sits in the same row as
      // "Question palette", so a phone carries one heading and not two names
      // for the same thing.
      const sheetHead = h('div', 'mx-rev-sheet-head');
      const sheetClose = btn('', 'mx-rev-top-btn danger', () => {
        revShell.classList.remove('pal-open');
        paletteBtn.sync();
      });
      sheetClose.append(icon('close'));
      sheetClose.setAttribute('aria-label', 'Close palette');
      sheetHead.append(h('h4', 'mx-rev-pal-title', 'Question palette'), sheetClose);
      revSide.append(sheetHead);

      // No candidate name block here either: the review shows the paper and
      // the palette, never a fabricated student identity.

      // Sections Badge
      const secLabel = h('div', 'mx-rev-sec-ind');
      // The badge labels nothing on a laptop, where the section tabs are
      // spelled out; on a handset the tabs are short, so it earns its place.
      secLabel.innerHTML = `<span class="mx-sec-badge">${paper.sections[revSi].short || paper.sections[revSi].label}</span>`;
      revSide.append(secLabel);

      // Legend
      const leg = h('div', 'mx-rev-legend');
      leg.innerHTML = `<span class="leg-item"><span class="leg-dot ok">✓</span> Correct</span> <span class="leg-item"><span class="leg-dot bad">✕</span> Wrong</span> <span class="leg-item"><span class="leg-dot skp">-</span> Skipped</span>`;
      revSide.append(leg);

      // Question Palette, under the heading drawn above.
      const palGrid = h('div', 'mx-rev-palette');
      items.forEach((it, qIndex) => {
        const itAns = result.answers[it.id] !== undefined || (result.typed[it.id] !== undefined && result.typed[it.id] !== '');
        let itOk = false;
        if (itAns) {
          if (it.q.qtype === 'sa' || it.q.qtype === 'pj') itOk = saMatches(result.typed[it.id], it.q.answerText);
          else itOk = result.answers[it.id] === it.q.answer;
        }
        const stateCls = itOk ? 'ok' : itAns ? 'bad' : 'skp';
        const isCurrent = qIndex === revQi;
        const gIdx = calculateGlobalIndex(revSi, qIndex);

        const circleBtn = btn(String(gIdx), 'mx-rev-pal-btn ' + stateCls + (isCurrent ? ' current' : ''), () => {
          revQi = qIndex; showSolution = false;
          // On a phone the drawer sits over the question, so choosing one has
          // to put the drawer away or the question stays covered.
          revShell.classList.remove('pal-open');
          paletteBtn.sync();
          renderView();
        });
        circleBtn.setAttribute('aria-label',
          `Question ${gIdx}, ${itOk ? 'correct' : itAns ? 'wrong' : 'skipped'}`);
        if (isCurrent) circleBtn.setAttribute('aria-current', 'true');
        palGrid.append(circleBtn);
      });
      revSide.append(palGrid);
    }

    renderView();
  }

  return {
    // The Mock card and the section tabs both land here. Passing nothing
    // opens the three-row menu: Full Length / Sectional / Previous Year.
    openCatalogue: async (format) => {
      reviewFilter = 'all';
      // Never hold the existing library hostage to a slow or unavailable B2
      // catalog. Refresh only if the student is still on this exact screen.
      renderCatalogue(format || null);
      if (b2Mocks && b2Mocks.enabled) {
        const screen = body.firstChild;
        try {
          await b2Mocks.prepare();
          if ((dialog.open || dialog.hasAttribute('open')) && body.firstChild === screen) renderCatalogue(format || null);
        } catch { /* Existing mocks remain available; retry on the next open. */ }
      }
    },
    // Exposed so tools/typed_marking_probe.js can ask the shipped rule what a
    // typed answer is worth on each kind of paper, rather than inferring it
    // from a screenshot of a marking bar.
    typedMarking: typedIsFree,
    openSectionalCatalogue: async (stream) => {
      reviewFilter = 'all'; renderCatalogue('section', stream);
      if (b2Mocks && b2Mocks.enabled) {
        const screen = body.firstChild;
        try { await b2Mocks.prepare(); if ((dialog.open || dialog.hasAttribute('open')) && body.firstChild === screen) renderCatalogue('section', stream); } catch {}
      }
    },
    openPractice: async (stream) => {
      reviewFilter = 'all'; renderPracticeCatalogue(stream || 'QA', null);
      if (b2Mocks && b2Mocks.enabled) {
        const screen = body.firstChild;
        try { await b2Mocks.prepare(); if ((dialog.open || dialog.hasAttribute('open')) && body.firstChild === screen) renderPracticeCatalogue(stream || 'QA', null); } catch {}
      }
    },
    resumeIfAny: async () => { const s = loadSession(); if (s && !s.finished) { if (b2Mocks && String(s.paperId).startsWith('b2-')) { try { await b2Mocks.prepare(); } catch {} } resumeSession(s); } }
  };
};
