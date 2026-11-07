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
  let reviewFilter = 'all';

  function h(tag, cls, text) { return element(tag, cls, text); }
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
  function patternFor(paper) {
    if (paper.kind === 'topic') return { correct: paper.correct, negative: paper.negative, negativeSA: 0, locked: false, durationMin: paper.durationMin };
    return DATA.patterns[paper.patternKey];
  }
  function allQuestions(paper) {
    const out = [];
    paper.sections.forEach((s, si) => s.questionIds.forEach((qid, qi) => out.push({ q: DATA.bank[qid], si, qi, id: qid })));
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
    if (session) storage.set(SESSION_KEY, JSON.stringify(session));
  }
  function clearSession() {
    session = null;
    storage.remove(SESSION_KEY);
  }
  function parseNumeric(text) {
    if (text == null) return NaN;
    const t = String(text).trim().replace(/,/g, '').replace(/\s+/g, '');
    if (!t) return NaN;
    const f = t.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (f) {
      const den = Number(f[2]);
      return den === 0 ? NaN : Number(f[1]) / den;
    }
    return Number(t);
  }
  function isAnswered(item) {
    if (item.q.qtype === 'sa') return String(session.typed[item.id] ?? '').trim().length > 0;
    return session.answers[item.id] !== undefined && session.answers[item.id] !== null;
  }
  function isCorrect(item) {
    const q = item.q;
    if (q.qtype === 'sa') {
      const got = parseNumeric(session.typed[item.id]);
      const want = parseNumeric(q.answerText);
      return Number.isFinite(got) && Number.isFinite(want) && Math.abs(got - want) < 1e-6;
    }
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
    if (tickHandle) { clearInterval(tickHandle); tickHandle = null; }
  }
  
  function toggleFullscreen(btnEl) {
    if (!document.fullscreenElement) {
      if (document.documentElement.requestFullscreen) {
        document.documentElement.requestFullscreen().catch(() => {});
      }
      if (btnEl) btnEl.innerText = '⤓ Windowed';
    } else {
      if (document.exitFullscreen) {
        document.exitFullscreen().catch(() => {});
      }
      if (btnEl) btnEl.innerText = '⛶ Fullscreen';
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
  function renderCatalogue(format, streamFilter, subFilter, subtopicFilter) {
    stopTick();
    dialog.classList.remove('exam-mode');
    const curCat = format || 'all';
    setHeader('MOCK / ' + (curCat === 'topic' ? 'TOPIC-WISE' : 'ALL IIMS'),
      curCat === 'topic' ? 'Topic-Wise Masterclass & Drills' : 'Full-length mock library',
      curCat === 'topic' ? 'Multi-concept masterclass mocks (30 questions · mixed MCQ + SA) and 10-question speed drills spanning QA, VARC, and LR.' : 'Curated exam-plus papers in each exam’s published format. Fixed blueprints, multi-step questions, no random easy-template sampling. Not official previous-year papers.');
    body.replaceChildren();

    // Category Tabs: All Mocks, IIM Indore, IPMAT Rohtak, JIPMAT, IIM Bangalore UG, Other IIMs, Topic Drills
    const catBar = h('div', 'mx-cat-tabs');
    const indoreCount = DATA.papers.filter(p => p.patternKey === 'indore').length;
    const rohtakCount = DATA.papers.filter(p => p.patternKey === 'rohtak').length;
    const jipmatCount = DATA.papers.filter(p => p.patternKey === 'jipmat').length;
    const iimbCount = DATA.papers.filter(p => p.patternKey === 'iimb-ug').length;
    const otherCount = DATA.papers.filter(p => p.patternKey !== 'indore' && p.patternKey !== 'rohtak' && p.patternKey !== 'jipmat' && p.patternKey !== 'iimb-ug').length;
    const tabsDef = [
      { id: 'all', label: 'All Mocks (' + DATA.papers.length + ')' },
      { id: 'indore', label: 'IIM Indore (' + indoreCount + ' Mocks)' },
      { id: 'rohtak', label: 'IPMAT Rohtak (' + rohtakCount + ' Mocks)' },
      { id: 'jipmat', label: 'JIPMAT (' + jipmatCount + ' Mocks)' },
      { id: 'iimb-ug', label: 'IIM Bangalore UG (' + iimbCount + ' Mocks)' },
      { id: 'other', label: 'Other IIMs (' + otherCount + ')' },
      { id: 'topic', label: 'Topic-Wise Mocks (' + DATA.topics.length + ')' }
    ];
    tabsDef.forEach(t => {
      const b = btn(t.label, 'mx-cat-tab' + (curCat === t.id ? ' active' : ''), () => renderCatalogue(t.id));
      catBar.append(b);
    });
    body.append(catBar);

    // Topic-Wise Hierarchy Navigation
    let curStream = streamFilter || 'QA';
    let curTopic = subFilter || 'Arithmetic';
    let curSubtopic = subtopicFilter || 'all';

    if (curCat === 'topic') {
      const topicNav = h('div', 'mx-topic-nav');

      // Row 1: 3 Streams (QA, VARC, LR)
      const streamRow = h('div', 'mx-stream-tabs');
      streamRow.append(h('span', 'mx-tab-label', 'Stream:'));
      const streamsDef = [
        { id: 'QA', label: 'QA · Quantitative Aptitude' },
        { id: 'VARC', label: 'VARC · Verbal Ability' },
        { id: 'LR', label: 'LR · Logical Reasoning' }
      ];
      streamsDef.forEach(st => {
        const b = btn(st.label, 'mx-stream-tab' + (curStream === st.id ? ' active' : ''), () => renderCatalogue('topic', st.id, 'Arithmetic', 'all'));
        streamRow.append(b);
      });
      topicNav.append(streamRow);

      // Row 2: 5 QA Topics (Arithmetic, Algebra, Modern Maths, Geometry, Number System)
      if (curStream === 'QA') {
        const pillarRow = h('div', 'mx-pillar-tabs');
        pillarRow.append(h('span', 'mx-tab-label', 'QA Topic:'));
        const pillarsDef = [
          { id: 'Arithmetic', label: 'Arithmetic (16 Mocks)' },
          { id: 'Algebra', label: 'Algebra' },
          { id: 'Modern Maths', label: 'Modern Maths' },
          { id: 'Geometry', label: 'Geometry' },
          { id: 'Number System', label: 'Number System' }
        ];
        pillarsDef.forEach(pil => {
          const b = btn(pil.label, 'mx-pillar-tab' + (curTopic === pil.id ? ' active' : ''), () => renderCatalogue('topic', 'QA', pil.id, 'all'));
          pillarRow.append(b);
        });
        topicNav.append(pillarRow);

        // Row 3: Subtopics for active QA pillar
        if (curTopic === 'Arithmetic') {
          const subRow = h('div', 'mx-subtopic-row');
          subRow.append(h('span', 'mx-tab-label', 'Subtopic:'));
          const subtopicsDef = [
            { id: 'all', label: 'All Arithmetic (16)' },
            { id: 'Percentages', label: 'Percentages (2)' },
            { id: 'Profit & Loss', label: 'Profit & Loss (2)' },
            { id: 'SI & CI', label: 'SI & CI (2)' },
            { id: 'Time, Speed & Distance', label: 'TSD (2)' },
            { id: 'Time & Work', label: 'Time & Work (2)' },
            { id: 'AMA', label: 'AMA (2)' },
            { id: 'Ratio, Proportion & Partnership', label: 'Ratio & Partnership (2)' },
            { id: 'Master Mocks', label: 'Master Mocks (2)' }
          ];
          subtopicsDef.forEach(sb => {
            const b = btn(sb.label, 'mx-subtopic-pill' + (curSubtopic === sb.id ? ' active' : ''), () => renderCatalogue('topic', 'QA', 'Arithmetic', sb.id));
            subRow.append(b);
          });
          topicNav.append(subRow);
        } else if (curTopic === 'Algebra') {
          const subRow = h('div', 'mx-subtopic-row');
          subRow.append(h('span', 'mx-tab-label', 'Subtopic:'));
          const subtopicsDef = [
            { id: 'all', label: 'All Algebra Mocks' },
            { id: 'Linear Equations & Systems', label: 'Linear Equations & Systems (2)' },
            { id: 'Quadratics & Polynomials', label: 'Quadratics & Polynomials (2)' },
            { id: 'Inequalities & Modulus', label: 'Inequalities & Modulus (2)' },
            { id: 'Logs, Surds & Indices', label: 'Logs, Surds & Indices (2)' },
            { id: 'Sequences & Series', label: 'Sequences & Series (2)' },
            { id: 'Functions & Extrema', label: 'Functions & Extrema (2)' },
            { id: 'Algebra Advanced', label: 'Algebra Advanced (1)' },
            { id: 'Master Mocks', label: 'Master Mocks (2)' }
          ];
          subtopicsDef.forEach(sb => {
            const b = btn(sb.label, 'mx-subtopic-pill' + (curSubtopic === sb.id ? ' active' : ''), () => renderCatalogue('topic', 'QA', 'Algebra', sb.id));
            subRow.append(b);
          });
          topicNav.append(subRow);
        } else if (curTopic === 'Geometry') {
          const subRow = h('div', 'mx-subtopic-row');
          subRow.append(h('span', 'mx-tab-label', 'Subtopic:'));
          const subtopicsDef = [
            { id: 'all', label: 'All Geometry (16)' },
            { id: 'Triangles & Similarity', label: 'Triangles (2)' },
            { id: 'Circles & Tangency', label: 'Circles (2)' },
            { id: 'Quadrilaterals & Polygons', label: 'Quadrilaterals & Polygons (2)' },
            { id: 'Coordinate Geometry', label: 'Coordinate Geometry (2)' },
            { id: '2D Mensuration', label: '2D Mensuration (2)' },
            { id: '3D Mensuration', label: '3D Mensuration (2)' },
            { id: 'Trigonometry & Heights', label: 'Trigonometry & Heights (2)' },
            { id: 'Master Mocks', label: 'Master Mocks (2)' }
          ];
          subtopicsDef.forEach(sb => {
            const b = btn(sb.label, 'mx-subtopic-pill' + (curSubtopic === sb.id ? ' active' : ''), () => renderCatalogue('topic', 'QA', 'Geometry', sb.id));
            subRow.append(b);
          });
          topicNav.append(subRow);
        }
      }
      body.append(topicNav);
    }

    const saved = loadSession();
    if (saved && !saved.finished) {
      const paper = DATA.papers.concat(DATA.topics).find(p => p.id === saved.paperId);
      if (paper) {
        const banner = h('div', 'mx-resume-banner');
        banner.append(h('div', '', 'You have an unfinished attempt: ' + paper.title));
        const actions = h('div', 'mx-row');
        actions.append(btn('Resume', 'solid-button', () => resumeSession(saved)));
        actions.append(btn('Discard', 'secondary-button', () => { clearSession(); renderCatalogue(curCat, curStream, curTopic, curSubtopic); toast('Unfinished attempt discarded.'); }));
        banner.append(actions);
        body.append(banner);
      }
    }

    const grid = h('div', 'mx-grid');

    if (curCat === 'topic') {
      if (curStream === 'VARC') {
        const ph = h('div', 'mx-blank-placeholder');
        ph.append(h('h4', '', 'VARC · Verbal Ability Topic Mocks'));
        ph.append(h('p', '', 'Topic-wise mock papers for Reading Comprehension, Grammar, Vocabulary, and Verbal Logic will be unlocked here. Current focus is active on the QA Arithmetic suite.'));
        grid.append(ph);
      } else if (curStream === 'LR') {
        const ph = h('div', 'mx-blank-placeholder');
        ph.append(h('h4', '', 'LR · Logical Reasoning Topic Mocks'));
        ph.append(h('p', '', 'Topic-wise mock papers for Arrangements, Analytical Reasoning, and Logical Puzzles will be unlocked here. Current focus is active on the QA Arithmetic suite.'));
        grid.append(ph);
      } else if (curStream === 'QA' && curTopic === 'Algebra') {
        const algebraPapers = DATA.topics.filter(p => p.subcategory === 'Algebra' && p.subtopicGroup);
        const visible = curSubtopic === 'all' ? algebraPapers : algebraPapers.filter(p => p.subtopicGroup === curSubtopic);
        if (visible.length) {
          visible.forEach(paper => {
            const card = h('article', 'mx-card mx-card-masterclass');
            const top = h('div', 'mx-card-top');
            const isMaster = paper.subtopicGroup === 'Master Mocks';
            top.append(h('span', 'mx-badge mx-badge-masterclass', isMaster ? 'QA · Algebra Master Mock' : 'QA · IIM Indore-focused Algebra'));
            top.append(h('span', 'mx-badge mx-badge-mixed', isMaster ? 'Mixed (20 MCQ + 10 SA)' : 'Mixed (25 MCQ + 5 SA)'));
            const best = bestFor(paper.id);
            if (best) top.append(h('span', 'mx-best', 'Best ' + fmtScore(best.score) + '/' + fmtScore(best.maxScore)));
            card.append(top);
            card.append(h('h3', '', paper.title));
            if (paper.difficulty) card.append(h('p', 'mx-difficulty', paper.difficulty));
            const meta = h('div', 'mx-meta');
            meta.append(h('span', '', paper.questionCount + ' questions'));
            meta.append(h('span', '', paper.durationMin + ' min'));
            meta.append(h('span', '', '+4 / −1 · SA: +4 / 0'));
            card.append(meta);
            if (paper.note) card.append(h('p', 'mx-sub', paper.note));
            const actions = h('div', 'mx-row');
            const hasSaved = saved && saved.paperId === paper.id && !saved.finished;
            actions.append(btn(hasSaved ? 'Resume attempt' : 'Start Algebra Mock', 'solid-button', () => hasSaved ? resumeSession(saved) : renderInstructions(paper)));
            const last = getAttempts().find(a => a.paperId === paper.id);
            if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
            card.append(actions);
            grid.append(card);
          });
        } else {
          const ph = h('div', 'mx-blank-placeholder');
          ph.append(h('h4', '', 'Algebra · More mocks in progress'));
          ph.append(h('p', '', 'The remaining Algebra subtopic and master mocks will be added here after authoring and accuracy review.'));
          grid.append(ph);
        }
      } else if (curStream === 'QA' && curTopic === 'Geometry') {
        const geometryPapers = DATA.topics.filter(p => p.subcategory === 'Geometry' && p.questionCount === 30);
        const visible = curSubtopic === 'all' ? geometryPapers : geometryPapers.filter(p => p.subtopicGroup === curSubtopic);
        if (visible.length) {
          visible.forEach(paper => {
            const isMaster = paper.subtopicGroup === 'Master Mocks';
            const card = h('article', 'mx-card' + (isMaster ? ' mx-card-masterclass' : ''));
            const top = h('div', 'mx-card-top');
            top.append(h('span', isMaster ? 'mx-badge mx-badge-masterclass' : 'mx-badge mx-badge-drill', isMaster ? 'QA · Geometry Master Mock' : `QA · IIM Indore Geometry · ${paper.subtopicGroup}`));
            top.append(h('span', 'mx-badge mx-badge-mixed', isMaster ? 'Mixed (20 MCQ + 10 SA)' : 'Mixed (25 MCQ + 5 SA)'));
            const best = bestFor(paper.id);
            if (best) top.append(h('span', 'mx-best', 'Best ' + fmtScore(best.score) + '/' + fmtScore(best.maxScore)));
            card.append(top);
            card.append(h('h3', '', paper.title));
            if (paper.difficulty) card.append(h('p', 'mx-difficulty', paper.difficulty));
            const meta = h('div', 'mx-meta');
            meta.append(h('span', '', paper.questionCount + ' questions'));
            meta.append(h('span', '', paper.durationMin + ' min'));
            meta.append(h('span', '', '+4 / −1 · SA: +4 / 0'));
            card.append(meta);
            if (paper.note) card.append(h('p', 'mx-sub', paper.note));
            const actions = h('div', 'mx-row');
            const hasSaved = saved && saved.paperId === paper.id && !saved.finished;
            actions.append(btn(hasSaved ? 'Resume attempt' : (isMaster ? 'Start Geometry Master Mock' : 'Start Geometry Mock'), 'solid-button', () => hasSaved ? resumeSession(saved) : renderInstructions(paper)));
            const last = getAttempts().find(a => a.paperId === paper.id);
            if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
            card.append(actions);
            grid.append(card);
          });
        } else {
          grid.append(h('div', 'mx-blank-placeholder', 'No Geometry mocks found for this filter.'));
        }
      } else if (curStream === 'QA' && curTopic !== 'Arithmetic') {
        const ph = h('div', 'mx-blank-placeholder');
        ph.append(h('h4', '', `QA · ${curTopic} Topic Mocks`));
        ph.append(h('p', '', `Comprehensive subtopic mocks and masterclass modules for ${curTopic} will appear here. The Arithmetic suite is currently fully active with 16 mocks (480 questions).`));
        grid.append(ph);
      } else if (curStream === 'QA' && curTopic === 'Arithmetic') {
        // Filter arithmetic items
        let arithTopics = DATA.topics.filter(p => p.subcategory === 'Arithmetic');
        
        let subtopicItems = arithTopics.filter(p => p.subtopicGroup && p.subtopicGroup !== 'Master Mocks');
        let masterItems = arithTopics.filter(p => p.subtopicGroup === 'Master Mocks');

        if (curSubtopic !== 'all') {
          if (curSubtopic === 'Master Mocks') {
            subtopicItems = [];
          } else {
            subtopicItems = subtopicItems.filter(p => p.subtopicGroup === curSubtopic);
            masterItems = [];
          }
        }

        function renderPaperCard(paper) {
          const pat = patternFor(paper);
          const isMaster = paper.subtopicGroup === 'Master Mocks';
          const card = h('article', 'mx-card' + (isMaster ? ' mx-card-masterclass' : ''));
          const top = h('div', 'mx-card-top');
          const badgeCls = isMaster ? 'mx-badge mx-badge-masterclass' : 'mx-badge mx-badge-drill';
          const badgeText = isMaster ? 'QA · Arithmetic Master Mock' : `QA · ${paper.subtopicGroup || 'Subtopic Mock'}`;
          top.append(h('span', badgeCls, badgeText));
          const is25_5 = paper.id.includes('-pct-') || paper.id.includes('-pl-') || paper.id.includes('-int-') || paper.id.includes('-tsd-') || paper.id.includes('-tw-') || paper.id.includes('-ama-') || paper.id.includes('-rpv-');
          top.append(h('span', 'mx-badge mx-badge-mixed', is25_5 ? 'Mixed (25 MCQ + 5 SA)' : 'Mixed (20 MCQ + 10 SA)'));
          const best = bestFor(paper.id);
          if (best) top.append(h('span', 'mx-best', 'Best ' + fmtScore(best.score) + '/' + fmtScore(best.maxScore)));
          card.append(top);
          card.append(h('h3', '', paper.title));
          if (paper.difficulty) card.append(h('p', 'mx-difficulty', paper.difficulty));
          const meta = h('div', 'mx-meta');
          meta.append(h('span', '', paper.questionCount + ' questions'));
          meta.append(h('span', '', paper.durationMin + ' min'));
          meta.append(h('span', '', '+4 / −1 · SA: +4 / 0'));
          card.append(meta);
          if (paper.note) card.append(h('p', 'mx-sub', paper.note));
          const actions = h('div', 'mx-row');
          const hasSaved = saved && saved.paperId === paper.id && !saved.finished;
          actions.append(btn(hasSaved ? 'Resume attempt' : (isMaster ? 'Start Master Mock' : 'Start Subtopic Mock'), 'solid-button', () => hasSaved ? resumeSession(saved) : renderInstructions(paper)));
          const last = getAttempts().find(a => a.paperId === paper.id);
          if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
          card.append(actions);
          return card;
        }

        // Section 1: Subtopic Mocks
        if (subtopicItems.length > 0) {
          if (curSubtopic === 'all') {
            const div = h('div', 'mx-section-divider');
            div.append(h('h3', '', 'Arithmetic Subtopic Mocks'));
            div.append(h('span', 'mx-divider-badge', '14 Mocks · 25 MCQs + 5 SAs · 45 min'));
            div.append(h('div', 'mx-divider-line'));
            grid.append(div);
          }
          subtopicItems.forEach(p => grid.append(renderPaperCard(p)));
        }

        // Section 2: Master Mocks
        if (masterItems.length > 0) {
          if (curSubtopic === 'all') {
            const div = h('div', 'mx-section-divider');
            div.append(h('h3', '', 'Arithmetic Master Mocks'));
            div.append(h('span', 'mx-divider-badge', '2 Mocks · 20 MCQs + 10 SAs · 45 min'));
            div.append(h('div', 'mx-divider-line'));
            grid.append(div);
          }
          masterItems.forEach(p => grid.append(renderPaperCard(p)));
        }
      }
    } else {
      // Full length mocks catalogue
      let items = DATA.papers;
      if (curCat === 'indore') items = DATA.papers.filter(p => p.patternKey === 'indore');
      else if (curCat === 'rohtak') items = DATA.papers.filter(p => p.patternKey === 'rohtak');
      else if (curCat === 'jipmat') items = DATA.papers.filter(p => p.patternKey === 'jipmat');
      else if (curCat === 'iimb-ug') items = DATA.papers.filter(p => p.patternKey === 'iimb-ug');
      else if (curCat === 'other') items = DATA.papers.filter(p => p.patternKey !== 'indore' && p.patternKey !== 'rohtak' && p.patternKey !== 'jipmat' && p.patternKey !== 'iimb-ug');

      items.forEach(paper => {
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
        meta.append(h('span', '', paper.durationMin + ' min'));
        const hasSA = paper.sections.some(s => s.qtype === 'sa' || s.qtype === 'mixed');
        const hasMCQ = paper.sections.some(s => s.qtype === 'mcq' || s.qtype === 'mixed');
        const markStr = (hasMCQ ? '+' + fmtScore(pat.correct) + ' / −' + fmtScore(pat.negative) : '') + (hasSA ? (hasMCQ ? ' · ' : '') + 'SA: +' + fmtScore(pat.correct) + ' / 0' : '');
        meta.append(h('span', '', markStr));
        card.append(meta);
        if (paper.routes) card.append(h('p', 'mx-routes', 'For: ' + paper.routes.join(' · ')));
        if (paper.note) card.append(h('p', 'mx-sub', paper.note));
        const sectionLine = h('p', 'mx-sections', paper.sections.map(s => `${s.short} ${s.count} ${s.qtype === 'mixed' ? '(MCQ+SA)' : s.qtype === 'sa' ? '(SA)' : '(MCQ)'}${s.durationMin ? ' · ' + s.durationMin + 'm' : ''}`).join('  |  '));
        card.append(sectionLine);
        const actions = h('div', 'mx-row');
        const hasSaved = saved && saved.paperId === paper.id && !saved.finished;
        actions.append(btn(hasSaved ? 'Resume attempt' : 'Start paper', 'solid-button', () => hasSaved ? resumeSession(saved) : renderInstructions(paper)));
        const last = getAttempts().find(a => a.paperId === paper.id);
        if (last) actions.append(btn('Review last result', 'secondary-button', () => renderResult(last, paper)));
        card.append(actions);
        grid.append(card);
      });
    }

    body.append(grid);
    const note = h('p', 'mx-disclaimer', DATA.disclaimer);
    body.append(note);
    if (format !== 'topic') {
      const details = h('details', 'mx-source-details');
      details.append(h('summary', '', 'Official pattern sources'));
      details.append(sourceLinks(DATA.sources.map(s => s.id)));
      body.append(details);
    }
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  // ---------- Instructions ----------
  function renderInstructions(paper) {
    stopTick();
    dialog.classList.remove('exam-mode');
    const pat = patternFor(paper);
    setHeader('MOCK / INSTRUCTIONS', paper.title, paper.subtitle || 'Read the instructions before you begin.');
    body.replaceChildren();
    const back = btn('← Back to catalogue', 'mx-link', () => renderCatalogue(paper.kind === 'topic' ? 'topic' : 'all'));
    body.append(back);
    const table = h('table', 'mx-table');
    table.innerHTML = '<thead><tr><th>Section</th><th>Type</th><th>Questions</th><th>Time</th><th>Max marks</th></tr></thead>';
    const tb = h('tbody');
    paper.sections.forEach(s => {
      const tr = h('tr');
      const qtypeText = s.qtype === 'sa' ? 'Short answer (TITA)' : s.qtype === 'mixed' ? 'Mixed (MCQ + Short Answer)' : 'Multiple Choice (MCQ)';
      tr.append(h('td', '', s.label), h('td', '', qtypeText), h('td', '', String(s.count)),
        h('td', '', s.durationMin ? s.durationMin + ' min' : 'Shared timer'), h('td', '', fmtScore(s.count * pat.correct)));
      tb.append(tr);
    });
    table.append(tb);
    body.append(table);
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
    const start = btn('Begin test', 'solid-button', () => beginPaper(paper));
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
      paperId: paper.id, dataVersion: DATA.version, startedAt: now, finished: false,
      overallDeadline: now + paper.durationMin * 60 * 1000,
      deadlines, currentSection: 0, currentIndex: 0,
      answers: {}, typed: {}, marked: {}, visited: {}, elapsed: 0
    };
    saveSession();
    enterRunner(paper);
  }
  function resumeSession(saved) {
    const paper = DATA.papers.concat(DATA.topics).find(p => p.id === saved.paperId);
    if (!paper) { clearSession(); renderCatalogue('all'); return; }
    session = saved;
    const pat = patternFor(paper);
    const now = Date.now();
    if (pat.locked) {
      let idx = session.deadlines.findIndex(d => now < d);
      if (idx === -1) { finishPaper(paper, true); return; }
      if (idx !== session.currentSection) { session.currentSection = idx; session.currentIndex = 0; }
    } else if (now >= session.overallDeadline) { finishPaper(paper, true); return; }
    saveSession();
    enterRunner(paper);
  }
  function currentPaper() {
    return DATA.papers.concat(DATA.topics).find(p => p.id === session.paperId);
  }
  function currentItems() {
    const paper = currentPaper();
    const s = paper.sections[session.currentSection];
    return s.questionIds.map((qid, qi) => ({ q: DATA.bank[qid], si: session.currentSection, qi, id: qid }));
  }
  function currentItem() {
    return currentItems()[session.currentIndex];
  }
  function enterRunner(paper) {
    dialog.classList.add('exam-mode');
    setHeader('MOCK / IN PROGRESS', paper.title, '');
    body.replaceChildren();
    const shell = h('div', 'mx-exam');
    const main = h('div', 'mx-exam-main');
    const side = h('aside', 'mx-exam-side');
    shell.append(main, side);
    body.append(shell);
    renderRunner(paper, main, side);
    startTick(paper);
    open();
    setTimeout(() => { dialog.scrollTop = 0; const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0; }, 20);
  }

  let passageFontSize = 15; // default px
  function renderPassage(passageText, container, isReview) {
    const head = h('div', 'mx-passage-header');
    const headLeft = h('div', 'mx-passage-head-left');
    headLeft.innerHTML = `
      <span class="mx-passage-badge">Reading Comprehension</span>
      <span class="mx-passage-meta">Reference Passage</span>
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

    const paras = (passageText || '').split(/\n\s*\n/).filter(p => p.trim());
    paras.forEach((pText, idx) => {
      const block = h('div', 'mx-passage-block');
      const num = h('span', 'mx-passage-para-num', `¶ ${idx + 1}`);
      const text = h('p', 'mx-passage-para-text', pText.trim());
      text.style.fontSize = passageFontSize + 'px';
      block.append(num, text);
      container.append(block);
    });
  }

  function confirmExit(paper) {
    saveDraft(); saveSession();
    const overlay = h('div', 'mx-overlay');
    const box = h('div', 'mx-overlay-box');
    box.style.maxWidth = '28rem';
    box.append(h('h3', '', 'Exit examination?'));
    box.append(h('p', '', 'Your current answers and remaining time are saved automatically. You can resume this attempt anytime from the catalogue.'));
    const acts = h('div', 'mx-row');
    acts.append(btn('Cancel', 'ghost-button', () => overlay.remove()));
    acts.append(btn('Exit to catalogue', 'solid-button', () => {
      overlay.remove();
      renderCatalogue(paper.kind === 'topic' ? 'topic' : 'all');
    }));
    box.append(acts);
    overlay.append(box);
    dialog.append(overlay);
  }

  function renderRunner(paper, main, side) {
    const pat = patternFor(paper);
    const items = currentItems();
    const item = currentItem();
    session.visited[item.id] = true;
    draft = { choice: session.answers[item.id] ?? null, typed: session.typed[item.id] ?? '' };
    saveSession();
    main.replaceChildren();
    // top bar
    const top = h('div', 'mx-exam-top');
    const backBtn = btn('‹ Back', 'mx-exam-back-btn', () => confirmExit(paper));
    const tabs = h('div', 'mx-section-tabs');
    paper.sections.forEach((s, si) => {
      const b = btn(s.short, 'mx-section-tab' + (si === session.currentSection ? ' active' : ''), () => {
        if (si === session.currentSection) return;
        const doSwitch = () => {
          saveDraft();
          session.currentSection = si;
          session.currentIndex = 0;
          saveSession();
          renderRunner(paper, main, side);
        };
        if (pat.locked) {
          showSwitchWarning(s.label || s.short, doSwitch);
        } else {
          doSwitch();
        }
      });
      tabs.append(b);
    });
    const fsBtn = btn('⛶ Fullscreen', 'mx-btn-fs', () => toggleFullscreen(fsBtn));
    const timers = h('div', 'mx-timers');
    const secTimer = h('span', 'mx-timer'); secTimer.id = 'mx-sec-timer';
    const totalTimer = h('span', 'mx-total-timer'); totalTimer.id = 'mx-total-timer';
    timers.append(h('span', 'mx-timer-label', pat.locked ? 'Section time' : 'Time left'), secTimer, totalTimer);
    const exitBtn = btn('✕ Exit', 'mx-exam-exit-btn', () => confirmExit(paper));
    timers.append(exitBtn);
    top.append(backBtn, tabs, fsBtn, timers);
    main.append(top);
    // question bar
    const bar = h('div', 'mx-question-bar');
    bar.append(h('strong', '', `Question ${session.currentIndex + 1} of ${items.length}`));
    const neg = item.q.qtype === 'sa' ? pat.negativeSA : pat.negative;
    bar.append(h('span', '', `${item.q.qtype === 'sa' ? 'Short answer' : 'MCQ'} · +${fmtScore(pat.correct)} / −${fmtScore(neg)} · ${item.q.topic}`));
    main.append(bar);
    // passage + question
    const area = h('div', 'mx-question-area' + (item.q.passage ? ' with-passage' : ''));
    if (item.q.passage) {
      const pass = h('article', 'mx-passage');
      renderPassage(item.q.passage, pass, false);
      area.append(pass);
    }
    const qbox = h('section', 'mx-question-box');
    qbox.append(h('p', 'mx-prompt', item.q.prompt));
    if (item.q.qtype === 'sa') {
      const lab = h('label', 'mx-sa-label', 'Enter your answer');
      const input = h('input', 'mx-sa-input');
      input.type = 'text'; input.inputMode = 'decimal'; input.autocomplete = 'off'; input.id = 'mx-sa-input';
      input.value = draft.typed;
      input.placeholder = 'Number or fraction, e.g. 36/5';
      input.addEventListener('input', () => { draft.typed = input.value; });
      lab.htmlFor = 'mx-sa-input';
      qbox.append(lab, input, h('p', 'mx-sa-note', 'No negative marking for short answers. Fractions and decimals are accepted.'));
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
        lab.append(radio, h('span', 'mx-option-letter', String.fromCharCode(65 + oi)), h('span', '', opt));
        field.append(lab);
      });
      qbox.append(field);
    }
    area.append(qbox);
    main.append(area);
    // actions bar matching mock_real_look.jpg
    const actions = h('div', 'mx-actions');
    const actLeft = h('div', 'mx-act-left');
    
    // < Prev button
    if (session.currentIndex > 0) {
      actLeft.append(btn('‹ Prev', 'secondary-button', () => {
        saveDraft(); session.currentIndex--; saveSession(); renderRunner(paper, main, side);
      }));
    }
    actLeft.append(btn('Clear response', 'secondary-button', () => {
      draft = { choice: null, typed: '' };
      delete session.answers[item.id]; delete session.typed[item.id]; delete session.marked[item.id];
      saveSession(); renderRunner(paper, main, side);
    }));
    actLeft.append(btn('Mark for review & next', 'secondary-button', () => {
      saveDraft(); session.marked[item.id] = true; saveSession(); nextQuestion(paper, main, side);
    }));
    
    const actRight = h('div', 'mx-act-right');
    actRight.append(btn('Save & next ›', 'solid-button mx-btn-save-next', () => {
      saveDraft(); delete session.marked[item.id]; saveSession(); nextQuestion(paper, main, side);
    }));
    
    actions.append(actLeft, actRight);
    main.append(actions);
    // sidebar
    side.replaceChildren();
    const cand = h('div', 'mx-candidate-card');
    const avatar = h('div', 'mx-cand-avatar', 'RA');
    const candInfo = h('div', 'mx-cand-info');
    candInfo.append(h('strong', '', 'Rajat Agrawal'), h('span', '', 'Orbit Candidate'));
    cand.append(avatar, candInfo);
    side.append(cand);

    const secLabel = h('div', 'mx-sec-badge-row');
    secLabel.innerHTML = `<span class="mx-sec-label">SECTIONS</span><span class="mx-sec-pill">${paper.sections[session.currentSection].short}</span>`;
    side.append(secLabel);
    const legend = h('div', 'mx-legend');
    [['answered', 'Answered'], ['not-visited', 'Not visited'], ['visited', 'Not answered'], ['marked', 'Marked'], ['answered-marked', 'Answered & marked']].forEach(([cls, label]) => {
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
  }
  function saveDraft() {
    const item = currentItem();
    if (!item) return;
    if (item.q.qtype === 'sa') {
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
    }, 250);
  }
  function updateTimers(paper) {
    if (!session) return;
    const pat = patternFor(paper);
    const now = Date.now();
    const secEl = $('#mx-sec-timer'), totalEl = $('#mx-total-timer');
    const totalLeft = Math.max(0, (session.overallDeadline - now) / 1000);
    if (totalEl) totalEl.textContent = 'Total ' + fmtTime(totalLeft);
    if (secEl) {
      const left = pat.locked ? Math.max(0, (session.deadlines[session.currentSection] - now) / 1000) : totalLeft;
      secEl.textContent = fmtTime(left);
      secEl.classList.toggle('urgent', left < 300);
    }
  }
  function showSwitchWarning(targetTitle, onConfirm) {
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
    banner.innerHTML = '<span class="mx-banner-icon">ℹ️</span> <span><strong>Section Switching Unlocked for Practice:</strong> In the official IPMAT Indore exam, section switching is locked to strict 40-minute sequential blocks. We have unlocked switching here so you can review, navigate, and test all sections freely.</span>';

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
    let score = 0, correct = 0, wrong = 0, unattempted = 0;
    const sectionStats = paper.sections.map(s => ({ key: s.key, label: s.label, short: s.short, count: s.questionIds.length, correct: 0, wrong: 0, unattempted: 0, score: 0, max: s.questionIds.length * pat.correct }));
    items.forEach(item => {
      const answered = isAnswered(item);
      const ok = answered && isCorrect(item);
      const neg = item.q.qtype === 'sa' ? (pat.negativeSA || 0) : pat.negative;
      const st = sectionStats[item.si];
      if (!answered) { unattempted++; st.unattempted++; }
      else if (ok) { correct++; st.correct++; score += pat.correct; st.score += pat.correct; }
      else { wrong++; st.wrong++; score -= neg; st.score -= neg; }
    });
    const maxScore = items.length * pat.correct;
    return {
      paperId: paper.id, title: paper.title, score, maxScore, correct, wrong, unattempted,
      accuracy: correct + wrong ? Math.round(correct / (correct + wrong) * 100) : 0,
      sectionStats, finishedAt: Date.now(), startedAt: session?.startedAt || Date.now(),
      answers: { ...session.answers }, typed: { ...session.typed }, marked: { ...session.marked },
      autoSubmitted: false
    };
  }
  function finishPaper(paper, auto) {
    if (!session || session.finished) return;
    saveDraft();
    session.finished = true;
    const result = computeResult(paper);
    result.autoSubmitted = !!auto;
    saveAttempt(result);
    clearSession();
    stopTick();
    renderResult(result, paper);
    if (auto) toast('Time expired. Your paper was submitted automatically.');
  }
  function renderResult(result, paper) {
    dialog.scrollTop = 0;
    const db = $('#mock-dialog-body'); if (db) db.scrollTop = 0;
    stopTick();
    dialog.classList.remove('exam-mode');
    dialog.classList.add('analysis-mode');
    setHeader('MOCK / ANALYSIS', paper.title, 'Performance breakdown, mock spotlights, and question-by-question review.');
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
    heroAcc.innerHTML = `<strong>${fmtScore(result.score)} / ${fmtScore(maxScore)}</strong><p>${result.correct} correct · ${result.wrong} wrong · ${result.unattempted} unattempted</p>`;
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
    actRow.append(btn('Back to catalogue', 'secondary-button', () => renderCatalogue(paper.kind === 'topic' ? 'topic' : 'all')));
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
    setHeader('MOCK / REVIEW', paper.title, 'Question-by-question review with solutions, shortcuts, and palettes.');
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
    const secTabs = h('div', 'mx-rev-sec-tabs');
    paper.sections.forEach((s, si) => {
      const b = btn(s.short || s.label, 'mx-rev-sec-tab' + (si === revSi ? ' active' : ''), () => {
        revSi = si; revQi = 0; showSolution = false; renderView();
      });
      secTabs.append(b);
    });
    const fsRevBtn = btn('⛶ Fullscreen', 'mx-rev-top-btn', () => toggleFullscreen(fsRevBtn));
    const exitBtn = btn('✕ Exit Review', 'mx-rev-top-btn danger', () => close());
    revTop.append(backBtn, secTabs, fsRevBtn, exitBtn);
    revShell.append(revTop);

    const revBody = h('div', 'mx-rev-body');
    revBody.append(revMain, revSide);
    revShell.append(revBody);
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
        if (item.q.qtype === 'sa') {
          isOk = normSA(result.typed[item.id]) === normSA(item.q.answerText);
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
      const neg = item.q.qtype === 'sa' ? 0 : (pat.negative || 1);
      marksGroup.innerHTML = `<span class="mx-mark-pos">+${pat.correct}</span> <span class="mx-mark-neg">−${neg}</span>`;
      qBar.append(qTag, marksGroup);
      revScroll.append(qBar);

      // Prompt card
      if (item.q.passage) {
        const passCard = h('div', 'mx-rev-passage');
        renderPassage(item.q.passage, passCard, true);
        revScroll.append(passCard);
      }

      const qBox = h('div', 'mx-rev-qbox');
      qBox.append(h('p', 'mx-rev-prompt', item.q.prompt));
      revScroll.append(qBox);

      // Options / Answer review
      if (item.q.qtype === 'mcq') {
        const optWrap = h('div', 'mx-rev-options');
        item.q.options.forEach((opt, oi) => {
          const isCorrectOpt = oi === item.q.answer;
          const isUserChoice = result.answers[item.id] === oi;
          let optCls = 'mx-rev-option';
          if (isCorrectOpt) optCls += ' correct';
          if (isUserChoice && !isCorrectOpt) optCls += ' wrong-chosen';

          const optCard = h('div', optCls);
          const letter = h('span', 'mx-rev-opt-letter', String.fromCharCode(65 + oi));
          const text = h('span', 'mx-rev-opt-text', opt);
          optCard.append(letter, text);
          if (isCorrectOpt) optCard.append(h('span', 'mx-rev-opt-badge check', '✓'));
          else if (isUserChoice) optCard.append(h('span', 'mx-rev-opt-badge cross', '✕'));
          optWrap.append(optCard);
        });
        revScroll.append(optWrap);

        // Result banner
        const banner = h('div', 'mx-rev-banner ' + (isOk ? 'correct' : answered ? 'wrong' : 'skipped'));
        const userChoiceLetter = answered ? String.fromCharCode(65 + result.answers[item.id]) : '—';
        const correctChoiceLetter = String.fromCharCode(65 + item.q.answer);
        if (isOk) {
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
        const userTyped = answered ? (result.typed[item.id] || '—') : '—';
        if (isOk) {
          banner.innerHTML = `<span>✓</span> <strong>Your answer:</strong> ${userTyped} &nbsp;&nbsp; <strong>Correct:</strong> ${item.q.answerText} &nbsp;&nbsp; <span class="score-pill">+${pat.correct}</span>`;
        } else if (answered) {
          banner.innerHTML = `<span>✕</span> <strong>Your answer:</strong> ${userTyped} &nbsp;&nbsp; <strong>Correct:</strong> ${item.q.answerText} &nbsp;&nbsp; <span class="score-pill">0</span>`;
        } else {
          banner.innerHTML = `<span>⊘</span> <strong>Skipped</strong> &nbsp;&nbsp; <strong>Correct:</strong> ${item.q.answerText} &nbsp;&nbsp; <span class="score-pill">0</span>`;
        }
        revScroll.append(banner);
      }

      // View Solution Button & Box
      const solBtn = btn(showSolution ? '💡 Hide Solution' : '💡 View Solution', 'mx-rev-sol-btn', () => {
        showSolution = !showSolution; renderView();
      });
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

      // Avatar & Name
      const userBox = h('div', 'mx-rev-user');
      userBox.innerHTML = `<div class="mx-rev-avatar">RA</div> <div class="mx-rev-uname"><strong>Rajat Agrawal</strong><small>Orbit Candidate</small></div>`;
      revSide.append(userBox);

      // Sections Badge
      const secLabel = h('div', 'mx-rev-sec-ind');
      secLabel.innerHTML = `<h4>SECTIONS</h4><span class="mx-sec-badge">${paper.sections[revSi].short || paper.sections[revSi].label}</span>`;
      revSide.append(secLabel);

      // Legend
      const leg = h('div', 'mx-rev-legend');
      leg.innerHTML = `<span class="leg-item"><span class="leg-dot ok">✓</span> Correct</span> <span class="leg-item"><span class="leg-dot bad">✕</span> Wrong</span> <span class="leg-item"><span class="leg-dot skp">-</span> Skipped</span>`;
      revSide.append(leg);

      // Question Palette
      revSide.append(h('h4', 'mx-rev-pal-title', 'QUESTION PALETTE'));
      const palGrid = h('div', 'mx-rev-palette');
      items.forEach((it, qIndex) => {
        const itAns = result.answers[it.id] !== undefined || (result.typed[it.id] !== undefined && result.typed[it.id] !== '');
        let itOk = false;
        if (itAns) {
          if (it.q.qtype === 'sa') itOk = normSA(result.typed[it.id]) === normSA(it.q.answerText);
          else itOk = result.answers[it.id] === it.q.answer;
        }
        const stateCls = itOk ? 'ok' : itAns ? 'bad' : 'skp';
        const isCurrent = qIndex === revQi;
        const gIdx = calculateGlobalIndex(revSi, qIndex);

        const circleBtn = btn(String(gIdx), 'mx-rev-pal-btn ' + stateCls + (isCurrent ? ' current' : ''), () => {
          revQi = qIndex; showSolution = false; renderView();
        });
        palGrid.append(circleBtn);
      });
      revSide.append(palGrid);
    }

    renderView();
  }

  return {
    openCatalogue: (format = 'all') => { reviewFilter = 'all'; renderCatalogue(format); },
    openTopicCatalogue: () => { reviewFilter = 'all'; renderCatalogue('topic'); },
    resumeIfAny: () => { const s = loadSession(); if (s && !s.finished) resumeSession(s); }
  };
};
