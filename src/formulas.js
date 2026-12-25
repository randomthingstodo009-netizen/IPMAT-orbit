/* Orbit — the QA Formula Key.
 *
 * A student opening this wants one thing: the formulas for the topic they are
 * about to practise, in the order the site already uses. So the whole view is
 * three steps — area, topic, formulas — and every state is a URL hash, which
 * means a link to "Percentages" can be pasted into a chat and still work.
 *
 * One way in: QA inside the Learn card, which opens the area picker and offers
 * the last-read topic as a shortcut. Learn is where a student goes to make a
 * concept click, and a formula key is a study reference, so it belongs there
 * rather than in the Practice shelf, which is for sitting questions.
 *
 * The AI is the existing tutor. The two buttons under each formula topic send a
 * prompt that already carries the topic name and the formulas on screen, so
 * "explain" and "give me examples" open with the right context instead of a
 * blank box — and the tutor panel opens over the sheet, so the student does not
 * lose their place.
 *
 * Readable by signed-in students only. A guest sees the sheet name in the
 * header, presses it, and is told plainly that an account is what unlocks it;
 * the formulas themselves never render for a guest, so this is a real gate and
 * not a curtain over already-loaded text.
 */
(function () {
  'use strict';

  const root = window;
  const doc = document;
  const $ = (sel) => doc.querySelector(sel);
  const $$ = (sel) => Array.from(doc.querySelectorAll(sel));

  const DATA = root.ORBIT_QA_FORMULAS || { areas: [] };
  const LAST_KEY = 'orbit.formulas.last';
  const TEXT_SCALE_KEY = 'orbit.formulas.textScale';
  const TEXT_SCALES = [1, 1.1, 1.2, 1.3];

  // Where the key currently is. `area` and `topic` are keys from DATA; null
  // means "the picker". Kept in memory because it drives rendering, and mirrored
  // into the URL hash so a specific topic is a linkable place.
  const state = { area: null, topic: null, formulaIndex: 0, query: '', host: null };

  function auth() { return root.ORBIT_AUTH || null; }
  function signedIn() {
    const a = auth();
    return !!(a && typeof a.isSignedIn === 'function' && a.isSignedIn());
  }
  function dialog() { return $('#formula-dialog'); }
  function body() { return $('#formula-body'); }

  function el(tag, cls, text) {
    const node = doc.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined) node.textContent = text;
    return node;
  }
  function icon(name) {
    const svg = doc.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('class', 'icon');
    svg.setAttribute('aria-hidden', 'true');
    const use = doc.createElementNS('http://www.w3.org/2000/svg', 'use');
    use.setAttribute('href', '#i-' + name);
    svg.append(use);
    return svg;
  }

  /* Set a line properly: maths through KaTeX, prose as it is.
     The bank is authored in plain notation, so a line arrives as a mix of the
     two; ORBIT_TEX decides where the boundary is. If KaTeX is absent, or a line
     will not parse, the original text is kept — a formula that reads a little
     flat is better than a red error or an empty row. */
  function setMathInto(node, text) {
    const tex = root.ORBIT_TEX;
    const katex = root.katex;
    if (!text || !tex || !tex.toBlocks || !katex || !katex.render) {
      node.textContent = text || '';
      return;
    }
    const blocks = tex.toBlocks(text);
    if (!blocks.some(b => b.math)) { node.textContent = text; return; }

    const frag = doc.createDocumentFragment();
    let failed = false;
    const spans = [];
    blocks.forEach(block => {
      if (!block.math) { frag.append(doc.createTextNode(block.text)); return; }
      const span = doc.createElement('span');
      span.className = 'fx-tex';
      /* output: 'html' on purpose. KaTeX's default also emits a MathML copy that
         carries the original TeX in an <annotation>; that copy is invisible but
         it lands in the element's text, so copying a formula would paste the
         TeX as well as the formula. The readable text is kept where it belongs
         instead: on the element's own label, which a screen reader announces. */
      span.setAttribute('role', 'math');
      span.setAttribute('aria-label', block.tex);
      try {
        katex.render(block.tex, span, { throwOnError: true, strict: false, displayMode: false, output: 'html' });
        frag.append(span);
        spans.push(span);
      } catch {
        failed = true;
      }
    });
    if (failed) { node.textContent = text; return; }
    node.append(frag);
    measureWide(node);
  }

  /* Mark the formulas that do not fit the box they are in, and only those.
     Measuring while detached gives every span a width of zero and the row no
     room at all, so this runs after the row is in the document. A row that is
     not laid out yet — the dialog is still hidden on the first paint — reports
     a width of zero, which is why nothing is marked in that case: guessing
     "everything is too wide" would shrink every formula on the page.

     It runs again on resize, because the same formula fits a laptop and does
     not fit a phone. Nothing here changes the formula, only how much room it is
     allowed to take up. */
  function measureAll() {
    const container = body();
    if (container) Array.from(container.querySelectorAll('.fx-formula-f, .fx-ex-value')).forEach(measureWide);
  }

  function measureWide(node) {
    const room = node.clientWidth || 0;
    if (!room) return;
    Array.from(node.querySelectorAll('.fx-tex')).forEach((span) => {
      const tooWide = span.scrollWidth > room + 1;
      if (tooWide !== span.classList.contains('is-wide')) span.classList.toggle('is-wide', tooWide);
    });
  }

  function areaOf(key) {
    return DATA.areas.find(a => a.key === key) || null;
  }
  /* A key may also be a shelf name. The practice chips say "AMA" where the
     sheet says "Averages, Mixtures & Alligation", and the button on the shelf
     passes the shelf's own word — so the alias list is consulted too, and both
     spellings land on the same topic. */
  function topicOf(area, key) {
    if (!area) return null;
    return area.topics.find(t => t.key === key || (t.alias || []).indexOf(key) !== -1) || null;
  }
  function totals() {
    let topics = 0;
    let formulas = 0;
    DATA.areas.forEach(a => {
      topics += a.topics.length;
      a.topics.forEach(t => { formulas += t.formulas.length; });
    });
    return { areas: DATA.areas.length, topics, formulas };
  }

  /* Remember where the student was, so the header opens the same place next
     time. Best-effort: a browser with storage blocked simply starts at the top
     of the sheet, which is a fine default. */
  function remember() {
    try {
      root.localStorage.setItem(LAST_KEY, JSON.stringify({
        area: state.area, topic: state.topic, formulaIndex: state.formulaIndex
      }));
    } catch { /* ignore */ }
  }
  function recall() {
    try {
      const raw = root.localStorage.getItem(LAST_KEY);
      if (!raw) return null;
      const parsed = JSON.parse(raw);
      const area = areaOf(parsed.area);
      const topic = area && topicOf(area, parsed.topic);
      const savedIndex = Number.isInteger(parsed.formulaIndex) ? parsed.formulaIndex : 0;
      return area ? {
        area: area.key,
        topic: topic ? topic.key : null,
        formulaIndex: topic ? Math.max(0, Math.min(topic.formulas.length - 1, savedIndex)) : 0
      } : null;
    } catch { return null; }
  }

  function setHash() {
    if (!root.history || !root.history.replaceState) return;
    const hash = state.area
      ? '#formulas/' + encodeURIComponent(state.area)
        + (state.topic ? '/' + encodeURIComponent(state.topic) : '')
        + (state.topic && state.formulaIndex > 0 ? '/' + (state.formulaIndex + 1) : '')
      : '#formulas';
    try { root.history.replaceState(null, '', hash); } catch { /* file:// or blocked */ }
  }
  function fromHash() {
    const m = /#formulas(?:\/([^/]+))?(?:\/([^/]+))?(?:\/(\d+))?/.exec(root.location.hash || '');
    if (!m) return false;
    const area = areaOf(decodeURIComponent(m[1] || ''));
    if (!area) { state.area = null; state.topic = null; state.formulaIndex = 0; return true; }
    const topic = topicOf(area, decodeURIComponent(m[2] || ''));
    state.area = area.key;
    state.topic = topic ? topic.key : null;
    const requestedIndex = Math.max(0, Number(m[3] || 1) - 1);
    state.formulaIndex = topic
      ? Math.min(topic.formulas.length - 1, requestedIndex) : 0;
    return true;
  }

  /* ------------------------------------------------------------------ gate
     A guest gets a real screen, not a hidden sheet: what the sheet is, and the
     one free action that unlocks it. */
  function renderGate() {
    const wrap = el('div', 'fx-gate');
    const badge = el('span', 'fx-gate-icon');
    badge.append(icon('shield'));
    wrap.append(badge);
    wrap.append(el('h3', '', 'Formulas are part of your study space'));
    wrap.append(el('p', '', 'The key holds every QA formula — ' + totals().formulas
      + ' of them, from the IPMAT basics to the advanced CAT and IIM tier — with a worked example beside each one and the tutor to explain any of them.'
      + ' Signing in takes a moment and is free; it also keeps your progress and your doubt history in one account.'));
    const row = el('div', 'fx-gate-actions');
    const signIn = el('button', 'solid-button');
    signIn.type = 'button';
    signIn.append(el('span', '', 'Sign in to open the formula sheet'));
    signIn.addEventListener('click', () => {
      const accounts = root.ORBIT_ACCOUNTS;
      if (accounts && accounts.showAuth) accounts.showAuth();
    });
    row.append(signIn);
    const keepBrowsing = el('button', 'secondary-button');
    keepBrowsing.type = 'button';
    keepBrowsing.textContent = 'Not now';
    keepBrowsing.addEventListener('click', close);
    row.append(keepBrowsing);
    wrap.append(row);
    const note = el('p', 'fx-gate-note', 'Browsing the site stays open to everyone. Only the parts that save something to your account need a sign-in.');
    wrap.append(note);
    return wrap;
  }

  function videoResource(video, label) {
    if (!video || !video.url) return null;
    const link = el('a', 'fx-video-resource');
    link.href = video.url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.setAttribute('aria-label', `Watch ${video.title} on YouTube; opens in a new tab`);
    const play = el('span', 'fx-video-resource-play', '▶');
    play.setAttribute('aria-hidden', 'true');
    const copy = el('span', 'fx-video-resource-copy');
    copy.append(el('strong', '', label));
    copy.append(el('span', 'fx-video-resource-title', video.title));
    const meta = [video.channel, video.instructor, video.subject, video.note].filter(Boolean).join(' · ');
    if (meta) copy.append(el('span', 'fx-video-resource-meta', meta));
    link.append(play, copy, el('span', 'fx-video-resource-action', 'Watch on YouTube ↗'));
    return link;
  }

  /* Browse the same way as the Practice shelf: first an area, then a topic.
     The formulas and tutor controls are only rendered after a topic is chosen. */
  function renderAreas(box) {
    const intro = el('div', 'fx-picker-heading');
    intro.append(el('h3', '', 'Choose an area'));
    intro.append(el('p', '', 'Pick an area, then a topic to see its formulas and examples.'));
    box.append(intro);

    const last = recall();
    const lastArea = last && areaOf(last.area);
    const lastTopic = lastArea && topicOf(lastArea, last.topic);
    if (lastTopic) {
      const resume = el('button', 'fx-resume', 'Continue: ' + lastArea.name + ' / ' + lastTopic.name + ' →');
      resume.type = 'button';
      resume.addEventListener('click', () => {
        state.area = lastArea.key; state.topic = lastTopic.key;
        state.formulaIndex = last.formulaIndex || 0;
        render(); scrollTop();
      });
      box.append(resume);
    }

    const grid = el('div', 'fx-agrid');
    DATA.areas.forEach(area => {
      const count = area.topics.reduce((n, t) => n + t.formulas.length, 0);
      const card = el('button', 'fx-area-tile');
      card.type = 'button';
      card.append(el('span', 'fx-tile-name', area.name));
      card.append(el('strong', 'fx-tile-count', area.topics.length + ' topics'));
      card.append(el('span', 'fx-tile-meta', count + ' formulas'));
      card.append(el('span', 'fx-tile-go', 'View topics →'));
      card.addEventListener('click', () => { state.area = area.key; state.topic = null; state.formulaIndex = 0; render(); scrollTop(); });
      grid.append(card);
    });
    box.append(grid);
  }

  function renderTopics(box, area) {
    const heading = el('div', 'fx-picker-heading');
    heading.append(el('h3', '', area.name));
    heading.append(el('p', '', 'Choose a topic to see its formulas, examples and explanations.'));
    box.append(heading);

    const areaVideo = videoResource(area.video, 'Full Arithmetic option · topic coverage not verified as exhaustive');
    if (areaVideo) box.append(areaVideo);

    const grid = el('div', 'fx-topic-grid');
    area.topics.forEach(topic => {
      const card = el('button', 'fx-topic-tile');
      card.type = 'button';
      card.append(el('span', 'fx-tile-name', topic.name));
      card.append(el('span', 'fx-tile-meta', topic.formulas.length + ' formulas'));
      card.append(el('span', 'fx-tile-go', 'View formulas →'));
      card.addEventListener('click', () => { state.topic = topic.key; state.formulaIndex = 0; render(); scrollTop(); });
      grid.append(card);
    });
    box.append(grid);
  }

  /* ------------------------------------------------------------- the sheet
     One card per topic. Each formula is a row: the formula itself, then why you
     reach for it, then the worked example. The three are visually distinct so a
     student revising quickly can read only the left column. */
  /* Split a formula line into the separate statements it carries.
     A third of the bank packs two to five formulas into one string, separated
     by a semicolon or by two spaces: "Expenditure = Price × Consumption; % change
     in expenditure = a + b + ab/100". Set as one line that reads as a paragraph
     of maths, which is exactly the wall this sheet was meant not to be.

     The split is deliberately shallow. It only cuts where the bank already put a
     separator, never inside brackets, and it refuses to cut when the halves are
     not both substantial — so "1/2 = 50%, 1/3 = 33.33%, …" stays one list, and a
     line that is a single statement comes back untouched. */
  function splitStatements(text) {
    const source = String(text || '');
    if (!source) return [];
    const out = [];
    source.split(/;\s*/).forEach(part => {
      // A semicolon list of equal clauses is one idea: keep it whole.
      const halves = part.split(/\.\s{2,}|\s{2,}(?=[A-Za-z(])/);
      halves.forEach(half => { if (half && half.trim()) out.push(half.trim()); });
    });
    // Nothing worth splitting, or a split that broke a bracket: keep the line.
    if (out.length < 2) return [source.trim()];
    const balanced = out.every(h => (h.match(/\(/g) || []).length
      === (h.match(/\)/g) || []).length);
    if (!balanced) return [source.trim()];
    return out;
  }

  /* A memorisation list is not a sentence: eleven conversions separated by
     commas set as running text is a paragraph nobody scans. When a line is
     nothing but "label: a = b, c = d, …" and carries at least four equalities,
     it is drawn as a grid of cells so the eye can find one conversion.
     Returns null for anything else, so ordinary formulas are untouched. */
  function memoriseGrid(text) {
    const source = String(text || '');
    const m = /^([A-Za-z ]{3,20}:)\s*(.+)$/.exec(source.trim());
    if (!m) return null;
    const body = m[2];
    const cells = body.split(/[,;]\s*/).map(c => c.trim()).filter(Boolean);
    if (cells.length < 4) return null;
    if (!cells.every(c => /=/.test(c))) return null;
    return { label: m[1].replace(/:$/, ''), cells };
  }

  function formulaRow(item, index, areaKey, topicKey) {
    const row = el('li', 'fx-formula');

    const num = el('span', 'fx-formula-num', String(index + 1).padStart(2, '0'));
    row.append(num);

    const main = el('div', 'fx-formula-main');
    /* One line per statement. The first carries the entry's number; the rest are
       set under it, so a two-formula entry reads as two formulas rather than as
       a sentence that happens to contain a semicolon. */
    const mem = memoriseGrid(item.f);
    if (mem) {
      main.append(el('p', 'fx-mem-label', mem.label));
      const grid = el('div', 'fx-mem-grid');
      mem.cells.forEach(cell => {
        const box = el('span', 'fx-mem-cell');
        setMathInto(box, cell);
        grid.append(box);
      });
      main.append(grid);
    }
    const parts = mem ? [] : splitStatements(item.f);
    parts.forEach((part, k) => {
      const formula = el('p', 'fx-formula-f' + (k ? ' fx-formula-f-next' : ''));
      setMathInto(formula, part);
      main.append(formula);
    });
    if (item.w) main.append(el('p', 'fx-formula-w', item.w));
    if (item.ex) {
      const ex = el('p', 'fx-formula-ex');
      ex.append(el('span', 'fx-ex-label', 'For example'));
      const value = el('span', 'fx-ex-value');
      setMathInto(value, item.ex);
      ex.append(value);
      main.append(ex);
    }
    row.append(main);

    /* One press per formula, because a student stuck on exactly this line should
       not have to describe which line they are stuck on. */
    const ask = el('button', 'fx-formula-ask');
    ask.type = 'button';
    ask.title = 'Ask the tutor about this formula';
    ask.setAttribute('aria-label', 'Ask the tutor to explain this formula');
    ask.append(icon('spark'));
    ask.addEventListener('click', () => askAboutFormula(item, areaKey, topicKey));
    row.append(ask);

    return row;
  }

  function topicCard(area, topic, opts) {
    const card = el('section', 'fx-card');
    card.id = 'fx-' + topic.key.replace(/[^a-zA-Z0-9]+/g, '-');

    const head = el('div', 'fx-card-head');
    const left = el('div', 'fx-card-titlewrap');
    left.append(el('p', 'fx-card-eyebrow', area.name + ' / ' + topic.formulas.length + ' formulas'));
    const h = el('h3', 'fx-card-title', topic.name);
    left.append(h);
    if (topic.blurb) left.append(el('p', 'fx-card-blurb', topic.blurb));
    /* The title is the fold control. A button around the heading rather than a
       caret in a corner, so the target is the whole line a student is already
       looking at, and the state is announced to a screen reader. */
    const toggle = el('button', 'fx-card-toggle');
    toggle.type = 'button';
    toggle.append(left);
    const caret = el('span', 'fx-card-caret');
    caret.append(icon('arrow'));
    toggle.append(caret);
    head.append(toggle);

    // The AI pair sits at the top of the card, where a student who has just
    // read the list will look, not at the bottom below six screens of formulas.
    const actions = el('div', 'fx-card-actions');
    const explain = el('button', 'fx-ai-btn');
    explain.type = 'button';
    explain.append(icon('spark'));
    explain.append(el('span', '', 'Explain this topic'));
    explain.addEventListener('click', () => askAboutTopic(area, topic, 'explain'));
    actions.append(explain);

    const examples = el('button', 'fx-ai-btn fx-ai-btn-ghost');
    examples.type = 'button';
    examples.append(icon('chat'));
    examples.append(el('span', '', 'Give me examples'));
    examples.addEventListener('click', () => askAboutTopic(area, topic, 'examples'));
    actions.append(examples);
    head.append(actions);
    card.append(head);

    const topicVideos = topic.videos || (topic.video ? [topic.video] : []);
    topicVideos.forEach(video => {
      const topicVideo = videoResource(video, (video.subject || 'Separate topic') + ' video');
      if (topicVideo) card.append(topicVideo);
    });

    // Another way in that does not need an account-level navigation: the
    // matching practice shelf, by name, from the same card.
    const practise = el('a', 'fx-practise');
    practise.href = '#practice';
    practise.append(el('span', '', 'Practise ' + topic.name));
    practise.append(icon('arrow'));
    practise.addEventListener('click', () => {
      close();
      const mocks = root.__orbitMocks;
      if (mocks && mocks.openPractice) mocks.openPractice('QA');
    });
    card.append(practise);

    const formulaCount = topic.formulas.length;
    const activeIndex = Math.max(0, Math.min(formulaCount - 1, Number(state.formulaIndex) || 0));
    state.formulaIndex = activeIndex;

    const progress = el('div', 'fx-formula-progress');
    progress.append(el('strong', '', `Formula ${activeIndex + 1} of ${formulaCount}`));
    const meter = el('progress', 'fx-formula-meter');
    meter.max = formulaCount;
    meter.value = activeIndex + 1;
    meter.setAttribute('aria-label', `Formula ${activeIndex + 1} of ${formulaCount}`);
    progress.append(meter);
    card.append(progress);

    const tabs = el('div', 'fx-formula-tabs');
    tabs.setAttribute('role', 'tablist');
    tabs.setAttribute('aria-label', topic.name + ' formulas');
    const tabId = index => `fx-formula-tab-${area.key.replace(/[^a-zA-Z0-9]+/g, '-')}-${index + 1}`;
    const selectFormula = (index, focusTab) => {
      if (index < 0 || index >= formulaCount || index === state.formulaIndex) return;
      state.formulaIndex = index;
      render();
      if (focusTab) {
        const activeTab = $('#' + tabId(index));
        if (activeTab) {
          activeTab.focus({ preventScroll: true });
          if (activeTab.scrollIntoView) activeTab.scrollIntoView({ block: 'nearest', inline: 'center' });
        }
      }
    };
    topic.formulas.forEach((formula, index) => {
      const tab = el('button', 'fx-formula-tab', String(index + 1));
      tab.type = 'button';
      tab.id = tabId(index);
      tab.setAttribute('role', 'tab');
      tab.setAttribute('aria-selected', String(index === activeIndex));
      tab.setAttribute('aria-controls', 'fx-active-formula');
      tab.setAttribute('aria-label', `Formula ${index + 1}`);
      tab.setAttribute('title', formula.f);
      tab.tabIndex = index === activeIndex ? 0 : -1;
      tab.addEventListener('click', () => selectFormula(index, true));
      tabs.append(tab);
    });
    tabs.addEventListener('keydown', event => {
      let target = null;
      if (event.key === 'ArrowRight') target = Math.min(formulaCount - 1, state.formulaIndex + 1);
      else if (event.key === 'ArrowLeft') target = Math.max(0, state.formulaIndex - 1);
      else if (event.key === 'Home') target = 0;
      else if (event.key === 'End') target = formulaCount - 1;
      if (target === null) return;
      event.preventDefault();
      selectFormula(target, true);
    });
    card.append(tabs);

    const panel = el('div', 'fx-formula-panel');
    panel.id = 'fx-active-formula';
    panel.setAttribute('role', 'tabpanel');
    panel.setAttribute('aria-labelledby', tabId(activeIndex));
    const activeList = el('ol', 'fx-formulas');
    activeList.append(formulaRow(topic.formulas[activeIndex], activeIndex, area.key, topic.key));
    panel.append(activeList);
    card.append(panel);

    const pager = el('div', 'fx-formula-pager');
    const previous = el('button', 'fx-formula-page-btn', '← Previous');
    previous.type = 'button';
    previous.disabled = activeIndex === 0;
    previous.addEventListener('click', () => selectFormula(activeIndex - 1, true));
    const nextFormula = el('button', 'fx-formula-page-btn fx-formula-page-next', 'Next formula →');
    nextFormula.type = 'button';
    nextFormula.disabled = activeIndex === formulaCount - 1;
    nextFormula.addEventListener('click', () => selectFormula(activeIndex + 1, true));
    pager.append(previous, nextFormula);
    card.append(pager);

    if (opts && opts.compact) {
      const up = el('button', 'fx-backtop', 'Back to all ' + area.name + ' topics');
      up.type = 'button';
      up.addEventListener('click', () => { state.topic = null; state.formulaIndex = 0; render(); });
      card.append(up);
    }

    /* Fold state. `opts.folded` is the initial state; pressing the title
       flips it. The body (practise link, list, back link) is wrapped so one
       class hides all of it, and aria-expanded keeps the control honest. */
    if (opts && opts.folded) {
      card.classList.add('is-folded');
      toggle.setAttribute('aria-expanded', 'false');
    } else {
      toggle.setAttribute('aria-expanded', 'true');
    }
    toggle.addEventListener('click', event => {
      // A press on a button inside the header is that button's business.
      if (event.target.closest && event.target.closest('.fx-card-actions')) return;
      const folded = card.classList.toggle('is-folded');
      toggle.setAttribute('aria-expanded', folded ? 'false' : 'true');
    });
    return card;
  }

  /* ---------------------------------------------------------------- search
     A revision sheet is also an index: "alligation", "Heron", "derangement" —
     a student half-remembers a formula and wants its one-at-a-time study view.
     Search results are jump links, not another long list of formula cards. */
  function renderSearchResults(box) {
    const q = state.query.trim().toLowerCase();
    const hits = [];
    DATA.areas.forEach(area => area.topics.forEach(topic => {
      const areaMatch = area.name.toLowerCase().includes(q);
      const topicMatch = topic.name.toLowerCase().includes(q);
      topic.formulas.forEach((formula, index) => {
        if (areaMatch || topicMatch || [formula.f, formula.w, formula.ex].join(' ').toLowerCase().includes(q)) {
          hits.push({ area, topic, formula, index });
        }
      });
    }));
    const summary = el('p', 'fx-search-summary',
      hits.length
        ? hits.length + (hits.length === 1 ? ' matching formula for “' : ' matching formulas for “') + state.query.trim() + '” — select one to open it'
        : 'Nothing matches “' + state.query.trim() + '”. Try a shorter word, or the topic name.');
    box.append(summary);

    const results = el('div', 'fx-search-hits');
    hits.forEach(({ area, topic, formula, index }) => {
      const hit = el('button', 'fx-search-hit');
      hit.type = 'button';
      hit.append(el('span', 'fx-search-hit-meta', `${area.name} / ${topic.name} · Formula ${index + 1} of ${topic.formulas.length}`));
      const preview = el('span', 'fx-search-hit-formula');
      setMathInto(preview, formula.f);
      hit.append(preview);
      hit.append(el('span', 'fx-search-hit-go', 'Open this formula →'));
      hit.addEventListener('click', () => {
        state.area = area.key;
        state.topic = topic.key;
        state.formulaIndex = index;
        state.query = '';
        const input = $('#fx-search');
        if (input) input.value = '';
        render();
        scrollTop();
      });
      results.append(hit);
    });
    box.append(results);
    measureAll();
  }

  /* -------------------------------------------------------------- the view */
  function render() {
    const container = body();
    if (!container) return;
    container.replaceChildren();

    if (!signedIn()) {
      container.append(renderGate());
      return;
    }

    // Every move inside the sheet is a place, so the URL is updated on each
    // render rather than only when the panel opens.
    setHash();
    if (state.area) remember();

    const t = totals();
    $('#formula-subtitle').textContent = t.formulas + ' formulas · ' + t.topics
      + ' topics · ' + t.areas + ' areas, in the same order as Practice';

    const tool = el('div', 'fx-toolbar');
    const search = el('input', 'fx-search');
    search.id = 'fx-search';
    search.type = 'search';
    search.placeholder = 'Find a formula — alligation, Heron, derangement…';
    search.setAttribute('aria-label', 'Search every formula');
    search.value = state.query;
    search.addEventListener('input', () => {
      const position = search.selectionStart;
      state.query = search.value;
      render();
      const replacement = $('#fx-search');
      if (replacement) {
        replacement.focus({ preventScroll: true });
        if (position !== null) replacement.setSelectionRange(position, position);
      }
    });
    tool.append(search);

    const area = areaOf(state.area);
    container.append(tool);
    if (area && !state.query.trim()) {
      const crumbs = el('nav', 'fx-breadcrumb');
      crumbs.setAttribute('aria-label', 'Formula navigation');
      const home = el('button', 'fx-home', '← All areas');
      home.type = 'button';
      home.addEventListener('click', () => { state.area = null; state.topic = null; state.formulaIndex = 0; render(); scrollTop(); });
      crumbs.append(home);
      if (state.topic) {
        const topics = el('button', 'fx-home', '← ' + area.name + ' topics');
        topics.type = 'button';
        topics.addEventListener('click', () => { state.topic = null; state.formulaIndex = 0; render(); scrollTop(); });
        crumbs.append(topics);
      }
      container.append(crumbs);
    }

    if (state.query.trim()) {
      renderSearchResults(container);
      return;
    }

    if (!area) {
      renderAreas(container);
      return;
    }

    if (state.topic) {
      const topic = topicOf(area, state.topic);
      if (topic) {
        container.append(topicCard(area, topic, { compact: true }));
        // The neighbouring topics, so revising a run of related topics needs no
        // trip back to the strip.
        const idx = area.topics.indexOf(topic);
        const next = area.topics[idx + 1];
        if (next) {
          const jump = el('button', 'fx-next');
          jump.type = 'button';
          jump.append(el('span', 'fx-next-label', 'Next topic'));
          jump.append(el('span', 'fx-next-name', next.name));
          jump.append(icon('arrow'));
          jump.addEventListener('click', () => { state.topic = next.key; state.formulaIndex = 0; render(); scrollTop(); });
          container.append(jump);
        }
        return;
      }
    }

    renderTopics(container, area);
  }

  function scrollTop() {
    const d = dialog();
    if (d) d.scrollTop = 0;
  }

  function savedTextScale() {
    try {
      const value = Number(root.localStorage.getItem(TEXT_SCALE_KEY));
      return TEXT_SCALES.includes(value) ? value : 1.1;
    } catch { return 1.1; }
  }

  function applyTextScale(value) {
    const d = dialog();
    if (!d) return;
    const scale = TEXT_SCALES.includes(value) ? value : 1.1;
    d.style.setProperty('--formula-reading-scale', String(scale));
    const status = $('#formula-text-size');
    if (status) status.textContent = Math.round(scale * 100) + '%';
    const smaller = $('#formula-text-smaller');
    const larger = $('#formula-text-larger');
    if (smaller) smaller.disabled = scale === TEXT_SCALES[0];
    if (larger) larger.disabled = scale === TEXT_SCALES[TEXT_SCALES.length - 1];
    try { root.localStorage.setItem(TEXT_SCALE_KEY, String(scale)); } catch { /* ignore */ }
    if (root.requestAnimationFrame) root.requestAnimationFrame(measureAll);
    else measureAll();
  }

  function adjustTextScale(direction) {
    const d = dialog();
    const current = Number(d?.style.getPropertyValue('--formula-reading-scale')) || savedTextScale();
    const index = TEXT_SCALES.indexOf(current);
    applyTextScale(TEXT_SCALES[Math.max(0, Math.min(TEXT_SCALES.length - 1, index + direction))]);
  }

  function setFullscreen(enabled) {
    const d = dialog();
    const button = $('#formula-fullscreen');
    if (!d || !button) return;
    d.classList.toggle('is-fullscreen', enabled);
    button.textContent = enabled ? 'Exit full screen' : 'Full screen';
    button.setAttribute('aria-pressed', String(enabled));
    if (root.requestAnimationFrame) root.requestAnimationFrame(measureAll);
    else measureAll();
  }

  /* --------------------------------------------------------------- the AI
     The prompt carries the topic name and the formulas on screen, because the
     model cannot see the dialog. Both buttons open the tutor panel with the
     question already sent, which is the same pattern the explanation buttons in
     practice and mocks already use. */
  function topicContext(area, topic) {
    const lines = [];
    lines.push('The student is revising from the QA formula sheet in Orbit.');
    lines.push('Area: ' + (area ? area.name : 'Quantitative Ability'));
    lines.push('Topic: ' + topic.name);
    if (topic.blurb) lines.push('What the sheet says this topic covers: ' + topic.blurb);
    lines.push('The formulas the sheet already lists for this topic:');
    topic.formulas.forEach(f => lines.push('  - ' + f.f));
    lines.push('The student has these in front of them, so do not simply repeat the list.');
    return lines.join('\n');
  }

  function askAboutTopic(area, topic, mode) {
    const tutor = root.ORBIT_TUTOR;
    if (!tutor || !tutor.open) {
      toast('The tutor is still loading. Try again in a moment.');
      return;
    }
    const ctx = topicContext(area, topic);
    const ask = mode === 'examples'
      ? 'Teach me this topic with worked examples. Take three exam-style questions of increasing difficulty, solve each step by step, and say which formula from my sheet you used at each step.'
      : 'Explain this whole topic so I actually understand it, not just the formulas: what each formula is for, how to recognise which one a question needs, and the traps to avoid. Keep it in the order of my sheet.';
    tutor.open({
      context: ctx + '\n\nWhat the student wants: ' + ask,
      contextLabel: (area ? area.name + ' / ' : '') + topic.name + ' — ' + topic.formulas.length + ' formulas',
      prefill: ask,
      ask: ask,
    });
  }

  function askAboutFormula(item, areaKey, topicKey) {
    const tutor = root.ORBIT_TUTOR;
    if (!tutor || !tutor.open) {
      toast('The tutor is still loading. Try again in a moment.');
      return;
    }
    const area = areaOf(areaKey);
    const topic = topicOf(area, topicKey);
    const lines = [];
    lines.push('The student is reading this exact line of the QA formula sheet:');
    lines.push('  Formula: ' + item.f);
    if (item.w) lines.push('  The sheet says to use it when: ' + item.w);
    if (item.ex) lines.push('  The sheet gives this example: ' + item.ex);
    if (topic) {
      lines.push('Topic: ' + topic.name + (area ? ' (in ' + area.name + ')' : ''));
    }
    lines.push('The student wants this one formula explained properly, with two worked examples of their own.');
    const ask = 'Explain this formula in detail: what every symbol means, why it is true (in one line, no proof), and then two worked examples — one straightforward and one exam-style trap.';
    tutor.open({
      context: lines.join('\n'),
      contextLabel: item.f.length > 70 ? item.f.slice(0, 70) + '…' : item.f,
      prefill: ask,
      ask: ask,
    });
  }

  function toast(message) {
    const accounts = root.ORBIT_ACCOUNTS;
    if (accounts && accounts.toast) { accounts.toast(message); return; }
    const node = $('#toast');
    if (node) { node.textContent = message; node.classList.add('show'); }
  }

  /* ------------------------------------------------------------ open/close */
  function open(opts) {
    const options = opts || {};
    const d = dialog();
    if (!d) return;

    // Generic Learn opens the area picker. Explicit links still open directly;
    // the landing offers the last topic as an optional Continue shortcut.
    if (options.area && areaOf(options.area)) {
      state.area = options.area;
      const topic = topicOf(areaOf(options.area), options.topic);
      state.topic = topic ? topic.key : null;
      const requestedIndex = Number.isInteger(options.formulaIndex) ? options.formulaIndex : 0;
      state.formulaIndex = topic
        ? Math.max(0, Math.min(topic.formulas.length - 1, requestedIndex)) : 0;
    } else {
      state.area = null;
      state.topic = null;
      state.formulaIndex = 0;
    }

    state.query = '';
    state.host = options.host || null;

    render();

    // Signing in while the gate is showing should reveal the sheet, not leave a
    // stale gate on screen. subscribes once; the unsubscribe keeps the set small.
    if (root.ORBIT_AUTH && root.ORBIT_AUTH.subscribe && !state.watching) {
      state.watching = root.ORBIT_AUTH.subscribe(() => {
        if (dialog() && dialog().open) render();
      });
    }

    // The dialog is display:none until showModal, so the first measurement sees
    // no room and marks nothing. One frame after it is open, every row has a
    // width to measure against.
    if (root.requestAnimationFrame) root.requestAnimationFrame(measureAll);
    if (!state.measuring) {
      state.measuring = true;
      root.addEventListener('resize', measureAll);
    }

    setHash();
    if (signedIn()) remember();

    if (d.open) { d.scrollTop = 0; return; }
    if (typeof d.showModal === 'function') d.showModal();
    d.open = true;
    doc.body.classList.add('formulas-open');
    d.scrollTop = 0;

    d.addEventListener('close', () => {
      doc.body.classList.remove('formulas-open');
      d.classList.remove('is-fullscreen');
      const fullscreen = $('#formula-fullscreen');
      if (fullscreen) {
        fullscreen.textContent = 'Full screen';
        fullscreen.setAttribute('aria-pressed', 'false');
      }
      if (state.area) remember();
    }, { once: true });
  }

  /* Closing must also clear the hash, or a reload would reopen the sheet that
     the student has just dismissed. */
  function clearHash() {
    if (!/^#formulas/.test(root.location.hash || '')) return;
    try {
      root.history.replaceState(null, '', root.location.pathname + root.location.search);
    } catch { /* ignore */ }
  }

  function close() {
    const d = dialog();
    if (!d) return;
    clearHash();
    if (typeof d.close === 'function') d.close();
    else { d.open = false; doc.body.classList.remove('formulas-open'); }
  }

  /* ------------------------------------------------------------------ wire */
  function wire() {
    const d = dialog();
    if (!d) return;

    $$('.close-dialog', d).forEach(b => b.addEventListener('click', close));
    const smaller = $('#formula-text-smaller');
    const larger = $('#formula-text-larger');
    const fullscreen = $('#formula-fullscreen');
    if (smaller) smaller.addEventListener('click', () => adjustTextScale(-1));
    if (larger) larger.addEventListener('click', () => adjustTextScale(1));
    if (fullscreen) fullscreen.addEventListener('click', () => setFullscreen(!d.classList.contains('is-fullscreen')));
    applyTextScale(savedTextScale());

    // The way in is QA inside the Learn card. A guest pressing it gets the gate,
    // which is the honest answer; the key itself never reaches the DOM for them.
    //
    // That row is also a Learn subject row, so the site's generic handler would
    // open the Learn dialog on the same click. Marking the click handled is the
    // smallest way to say "this row belongs to the key": one flag on the event,
    // and app.js skips a click that has already been dealt with.
    /* Caught on the way down, at the document, on purpose. The row is a Learn
       subject row as well, and the site's own handler for those is attached to
       the row itself — which fires before anything a module adds afterwards.
       A capture listener on the document always runs first, so the click is
       marked as handled before the generic handler can look at it. */
    root.document.addEventListener('click', (event) => {
      const entry = event.target.closest && event.target.closest('#formula-open');
      if (!entry) return;
      event.__orbitHandled = true;
      open({});
    }, true);

    // Escape and backdrop behave like every other dialog on the site.
    d.addEventListener('click', (event) => {
      if (event.target === d) close();
    });
    d.addEventListener('cancel', (event) => {
      if (event.defaultPrevented) return;
      event.preventDefault();
      close();
    });

    // Deep links: #formulas/Arithmetic/Percentages opens straight onto a topic.
    if (fromHash()) {
      if (signedIn()) setTimeout(() => open({ area: state.area, topic: state.topic }), 0);
    }
  }

  root.ORBIT_FORMULAS = {
    open,
    close,
    render: open,
    /* Used by the practice shelf: "Formulas for this topic". */
    openTopic(areaKey, topicKey, host) {
      return open({ area: areaKey, topic: topicKey, host: host });
    },
    data: DATA,
    state,
    totals,
  };

  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', wire);
  else wire();
})();
