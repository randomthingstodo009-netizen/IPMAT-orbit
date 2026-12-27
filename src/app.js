(() => {
  'use strict';
  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const content = window.ORBIT_CONTENT || {};
  const subjectNames = { QA: 'Quantitative Ability', VARC: 'Verbal Ability & Reading Comprehension', LRDI: 'Logical Reasoning & Data Interpretation' };
  const modeNames = { learn: 'Learn', practice: 'Practice', daily: 'Daily Practice', mock: 'Mock' };
  const storage = {
    get(key, fallback = '') { try { return localStorage.getItem('orbit.' + key) ?? fallback; } catch { return fallback; } },
    set(key, value) { try { localStorage.setItem('orbit.' + key, value); return true; } catch { return false; } },
    remove(key) { try { localStorage.removeItem('orbit.' + key); } catch {} }
  };
  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  /* "I still don't get it."
     A student who has just been shown an explanation they did not follow can
     ask the tutor about that exact question, in place. The panel opens over the
     screen, so nothing is lost, and the button is only offered on a wrong
     answer — there is no point offering help to someone who got it right. */
  function offerTutor(container, question, meta) {
    const tutor = window.ORBIT_TUTOR;
    if (!tutor || !container) return;
    // Same control as the one in mock review: the tutor's spark, the tutor's
    // words, and the same place at the foot of the explanation. Practice and
    // mocks should not offer the same help in two different shapes.
    const wrap = element('div', 'orbit-ai-explain');
    const label = element('p', 'orbit-ai-label');
    label.append(icon('spark'), document.createTextNode('Orbit AI'));
    const button = element('button', 'orbit-ai-btn');
    button.type = 'button';
    button.append(icon('chat'), document.createTextNode('Ask for a detailed explanation'));
    const note = element('p', 'orbit-ai-note',
      'The tutor explains this question step by step, in its own words.');
    button.addEventListener('click', () => {
      tutor.ask(question, {
        label: meta && meta.label ? meta.label : 'this question',
        extra: [meta && meta.topic ? 'Topic: ' + meta.topic : '',
          meta && meta.subject ? 'Section: ' + meta.subject : '',
          'The student got this one wrong.'].filter(Boolean).join('\n'),
        prefill: 'Explain this question in full detail — the reasoning step by step, the idea being tested, '
          + 'the trap to avoid, and a shortcut I could use under time pressure.',
        send: true,
      });
    });
    wrap.append(label, button, note);
    container.append(wrap);
  }
  function icon(name) {
    const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.classList.add('icon');
    svg.setAttribute('aria-hidden', 'true');
    const use = document.createElementNS('http://www.w3.org/2000/svg', 'use');
    use.setAttribute('href', '#i-' + name);
    svg.append(use);
    return svg;
  }
  let lastFocused = null;
  function openDialog(dialog) {
    $$('dialog[open]').forEach(d => d.close());
    lastFocused = document.activeElement;
    dialog.showModal();
    document.body.style.overflow = 'hidden';
  }
  $$('dialog').forEach(dialog => {
    $$('.close-dialog', dialog).forEach(button => button.addEventListener('click', () => dialog.close()));
    dialog.addEventListener('click', event => {
      const rect = dialog.getBoundingClientRect();
      if (event.target === dialog && (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom)) dialog.close();
    });
    dialog.addEventListener('close', () => {
      if (!$('dialog[open]')) {
        document.body.style.overflow = '';
        if (lastFocused && document.contains(lastFocused)) lastFocused.focus({ preventScroll: true });
      }
    });
  });
  let toastTimeout;
  function toast(message) {
    const node = $('#toast');
    node.textContent = message;
    node.classList.add('visible');
    clearTimeout(toastTimeout);
    toastTimeout = setTimeout(() => node.classList.remove('visible'), 3400);
  }

  // Navigation remains visually identical; links lead to the matching section.
  const nav = $('#main-nav');
  const menu = $('.menu-button');
  function closeMenu() { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); menu.setAttribute('aria-label', 'Open navigation'); }
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
  });
  function setActive(id) {
    $$('[data-nav]').forEach(link => {
      const active = link.dataset.nav === id;
      link.classList.toggle('active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }
  $$('[data-nav]').forEach(link => link.addEventListener('click', () => { setActive(link.dataset.nav); closeMenu(); }));
  $$('.subject-row').forEach(button => button.addEventListener('mouseenter', () => setActive(button.dataset.mode)));
  $('.brand').addEventListener('click', () => { setActive('daily-practice'); closeMenu(); });
  document.addEventListener('click', event => { if (!event.target.closest('.site-header')) closeMenu(); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape') closeMenu(); });
  $('.ask-button').addEventListener('click', () => setTimeout(() => $('#doubt-input').focus({ preventScroll: true }), 450));
  let scrollQueued = false;
  window.addEventListener('scroll', () => {
    if (scrollQueued) return;
    scrollQueued = true;
    requestAnimationFrame(() => {
      const threshold = window.innerWidth <= 680 ? 150 : 210;
      let active = 'daily-practice';
      for (const id of ['planner', 'learn', 'practice', 'mock', 'daily-practice']) {
        if ($('#' + id).getBoundingClientRect().top <= threshold) active = id;
      }
      // On the initial desktop view the reference keeps Daily Practice active.
      if (window.scrollY < 120) active = 'daily-practice';
      setActive(active);
      scrollQueued = false;
    });
  }, { passive: true });

  // Planner: date and strategy are stored on this device, never sent to a server.
  function todayString() {
    const now = new Date();
    return [now.getFullYear(), String(now.getMonth() + 1).padStart(2, '0'), String(now.getDate()).padStart(2, '0')].join('-');
  }
  function parseDate(value) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(value)) return null;
    const [year, month, day] = value.split('-').map(Number);
    const date = new Date(year, month - 1, day);
    return date.getFullYear() === year && date.getMonth() === month - 1 && date.getDate() === day ? date : null;
  }
  let examDate = storage.get('examDate');
  function updateCountdown() {
    const date = parseDate(examDate);
    const number = $('#countdown');
    const caption = $('#countdown-caption');
    if (!date) {
      number.textContent = '— —';
      caption.textContent = 'Add a date to see your countdown';
      $('#exam-date-button').firstChild.textContent = 'Set your exam date ';
      return;
    }
    const today = parseDate(todayString());
    const days = Math.round((date - today) / 86400000);
    number.textContent = days >= 0 ? String(days) : '0';
    number.style.letterSpacing = days >= 0 ? '1px' : '';
    caption.textContent = days > 0 ? date.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' }) : days === 0 ? 'Your exam day is today. You’ve got this.' : 'Your chosen exam date has passed';
    $('#exam-date-button').firstChild.textContent = 'Edit your exam date ';
  }
  $('#exam-date-button').addEventListener('click', () => {
    $('#exam-date').min = todayString();
    $('#exam-date').value = parseDate(examDate) && examDate >= todayString() ? examDate : '';
    $('#exam-error').textContent = '';
    openDialog($('#exam-dialog'));
  });
  $('#exam-form').addEventListener('submit', event => {
    event.preventDefault();
    const value = $('#exam-date').value;
    if (!parseDate(value) || value < todayString()) { $('#exam-error').textContent = 'Choose today or a future date.'; return; }
    examDate = value;
    const saved = storage.set('examDate', value);
    updateCountdown();
    $('#exam-dialog').close();
    toast(saved ? 'Exam date saved. One day at a time.' : 'Date set for this visit. Browser storage is unavailable.');
  });
  $('#clear-date').addEventListener('click', () => {
    examDate = '';
    storage.remove('examDate');
    updateCountdown();
    $('#exam-dialog').close();
    toast('Exam date cleared.');
  });
  let strategy = storage.get('strategy');
  function updateStrategy() {
    $('#strategy-description').textContent = strategy || 'Your strategy will take shape here.';
    $('#strategy-status').textContent = strategy ? 'SET' : 'NOT SET';
  }
  $('#strategy-button').addEventListener('click', () => { $('#strategy-input').value = strategy; openDialog($('#strategy-dialog')); });
  $('#strategy-form').addEventListener('submit', event => {
    event.preventDefault();
    strategy = $('#strategy-input').value.trim();
    const saved = storage.set('strategy', strategy);
    updateStrategy();
    $('#strategy-dialog').close();
    toast(strategy ? (saved ? 'Your strategy is saved.' : 'Strategy set for this visit only.') : 'Strategy cleared.');
  });
  $('#clear-strategy').addEventListener('click', () => { $('#strategy-input').value = ''; $('#strategy-input').focus(); });
  updateCountdown();
  updateStrategy();
  setInterval(updateCountdown, 60000);

  // Mock tabs, including keyboard navigation.
  // The Mock card is three rows, not a tab bar. Each row opens its own shelf:
  // Full Length is the pattern library, Sectional the one-section papers, and
  // Previous Year splits again into full papers and topic-wise sets.
  function bindMockRows() {
    $$('[data-mock-format]').forEach(row => {
      row.addEventListener('click', () => {
        if (window.__orbitMocks) window.__orbitMocks.openCatalogue(row.dataset.mockFormat);
      });
    });
  }
  bindMockRows();

  function selectSubject(subject) {
    $('#selected-subject').textContent = subject + ' selected';
    $$('.subject-row').forEach(row => row.classList.toggle('selected', row.dataset.subject === subject));
  }
  function emptyState(mode, title, description) {
    const box = element('div', 'empty-state');
    const image = element('span', 'empty-icon');
    image.append(icon(mode === 'learn' ? 'book' : mode === 'mock' ? 'chart' : 'target'));
    box.append(image, element('h3', '', title), element('p', '', description));
    const close = element('button', 'secondary-button', 'Back to your study paths');
    close.addEventListener('click', () => {
      $('#content-dialog').close();
      $('#study-paths').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth', block: 'start' });
    });
    box.append(close);
    return box;
  }
  // Existing lessons are rendered immediately; published B2 lessons are loaded
  // separately and opening one fetches only that lesson's immutable JSON.
  function addB2Lessons(body, subject) {
    const b2 = window.ORBIT_B2_LEARNING;
    if (!b2 || !b2.enabled) return;
    const shelf = element('section', 'content-list');
    const status = element('p', '', 'Checking for more lessons…');
    shelf.append(status);
    body.append(shelf);
    b2.lessons(subject).then(entries => {
      if (!shelf.isConnected) return;
      shelf.replaceChildren();
      if (!entries.length) { shelf.remove(); return; }
      const placeholder = body.querySelector('.empty-state');
      if (placeholder) placeholder.remove();
      shelf.append(element('h3', '', 'More lessons'));
      entries.forEach(entry => {
        const item = element('article', 'content-item');
        const open = element('button', 'secondary-button', 'Open lesson');
        const lessonBody = element('p', '');
        item.append(element('h3', '', entry.title), open, lessonBody);
        open.addEventListener('click', async () => {
          open.disabled = true;
          lessonBody.textContent = 'Loading lesson…';
          try {
            const lesson = await b2.lesson(entry);
            lessonBody.textContent = lesson.body;
            open.remove();
          } catch (_) {
            lessonBody.textContent = 'This lesson is temporarily unavailable. Please try again.';
            open.disabled = false;
          }
        });
        shelf.append(item);
      });
    }).catch(() => { if (shelf.isConnected) status.textContent = 'More lessons are temporarily unavailable. Please try again later.'; });
  }

  // Curated lessons use the same area → topic picker as QA Practice, while
  // keeping their YouTube catalog separate from the formula sheet.
  function addCuratedVideoLessons(body, data, subject) {
    if (!data || !Array.isArray(data.areas)) return;
    const prefix = String(subject || 'QA').toLowerCase() + '-video';

    function card(video, label, fallbackNote) {
      if (!video || typeof video.url !== 'string') return null;
      let url;
      try { url = new URL(video.url); } catch (_) { return null; }
      const isWatch = url.pathname === '/watch' && !!url.searchParams.get('v');
      const isPlaylist = url.pathname === '/playlist' && !!url.searchParams.get('list');
      if (url.protocol !== 'https:' || url.hostname !== 'www.youtube.com' || (!isWatch && !isPlaylist)) return null;

      const link = element('a', 'fx-video-resource ' + prefix + '-resource');
      link.href = url.href;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.setAttribute('aria-label', 'Watch ' + label + ': ' + (video.title || 'video') + ' on YouTube (opens in a new tab)');
      const play = element('span', 'fx-video-resource-play', '▶');
      play.setAttribute('aria-hidden', 'true');
      const copy = element('span', 'fx-video-resource-copy');
      copy.append(
        element('strong', '', label),
        element('span', 'fx-video-resource-title', video.title || 'YouTube video')
      );
      const byline = [video.channel, video.instructor].filter(Boolean).join(' · ');
      const details = [video.note || fallbackNote, video.views].filter(Boolean).join(' · ');
      if (byline) copy.append(element('span', 'fx-video-resource-byline', byline));
      if (details) copy.append(element('span', 'fx-video-resource-meta', details));
      link.append(play, copy, element('span', 'fx-video-resource-action', 'Watch on YouTube'));
      return link;
    }

    function topicVideos(topic) {
      return topic.videos || (topic.video ? [topic.video] : []);
    }
    function goToTop() {
      const dialog = document.getElementById('content-dialog');
      if (dialog) dialog.scrollTop = 0;
    }
    function backButton(label, action) {
      const button = element('button', prefix + '-back', '← ' + label);
      button.type = 'button';
      button.addEventListener('click', () => { action(); goToTop(); });
      return button;
    }
    function heading(title, copy) {
      const node = element('div', 'mx-pc-head ' + prefix + '-heading');
      node.append(element('h3', '', title));
      if (copy) node.append(element('p', '', copy));
      return node;
    }

    const browser = element('section', 'content-list ' + prefix + '-lessons');
    browser.setAttribute('aria-label', 'Browse ' + subject + ' video lessons');
    body.append(browser);

    function renderAreas() {
      browser.replaceChildren();
      browser.dataset.view = 'areas';
      browser.append(
        heading('Choose a ' + subject + ' area', 'Pick an area, then select a topic to see its curated video lessons.'),
        element('p', prefix + '-lessons-intro', subject === 'VARC'
          ? 'Curated by topic for IPMAT verbal prep. General-English foundations are labelled; view/like counts are a dated snapshot for context, not a quality score. Videos open on YouTube.'
          : subject === 'LRDI'
            ? 'Curated by topic for DI and LR practice. I prioritized stronger-view lessons with worked questions or practice prompts, and labelled general-exam resources clearly. View counts are approximate snapshots and change over time; solved sets are practice, not full concept courses. IPMAT Indore LR-style questions appear within QA, not as a separate LR section. Videos and playlists open on YouTube.'
            : 'IPMAT-focused lessons and practice are prioritized; broader CAT or general-aptitude supplements are labelled explicitly. Each pick states whether it is a concept lesson, worked example, PYQ or practice where verified. View/like counts are snapshots, not quality guarantees. Videos open on YouTube in a new tab.')
      );
      const grid = element('div', 'mx-area-chart ' + prefix + '-area-chart');
      data.areas.forEach(area => {
        if (!area || !Array.isArray(area.topics)) return;
        const lessonCount = area.topics.reduce((count, topic) => count + topicVideos(topic).length, 0);
        const tile = element('button', 'mx-area-tile ' + prefix + '-area-tile');
        tile.type = 'button';
        tile.append(element('span', 'mx-area-tile-name', area.name));
        const stats = element('span', 'mx-area-tile-stats');
        stats.append(
          element('strong', '', area.topics.length + ' topics'),
          element('span', '', lessonCount + ' topic lessons')
        );
        tile.append(stats, element('span', 'mx-area-tile-go', 'View topics →'));
        tile.addEventListener('click', () => { renderArea(area); goToTop(); });
        grid.append(tile);
      });
      browser.append(grid);
    }

    function renderArea(area) {
      browser.replaceChildren();
      browser.dataset.view = 'topics';
      browser.dataset.area = area.key;
      browser.append(
        backButton('All ' + subject + ' areas', renderAreas),
        heading(area.name, area.blurb || 'Choose a topic to open its video lessons.')
      );

      const fullAreaVideos = [];
      const full = card(area.video, area.videoLabel || (area.key === 'Arithmetic' ? 'Complete-area question marathon' : 'Area lesson series'), 'Curated lessons for ' + area.name);
      if (full) fullAreaVideos.push(full);
      (Array.isArray(area.additionalVideos) ? area.additionalVideos : []).forEach(video => {
        const resource = card(video, video.subject || area.additionalVideoLabel || 'Additional area lesson', 'More lessons for ' + area.name);
        if (resource) fullAreaVideos.push(resource);
      });
      if (fullAreaVideos.length) {
        browser.append(element('h4', prefix + '-group-title', 'Area overview'));
        browser.append(...fullAreaVideos);
      }

      const chips = element('div', 'mx-topic-chips ' + prefix + '-topic-chips');
      chips.setAttribute('role', 'group');
      chips.setAttribute('aria-label', area.name + ' topics');
      area.topics.forEach(topic => {
        const videos = topicVideos(topic);
        const chip = element('button', 'mx-filter', topic.name);
        chip.type = 'button';
        chip.setAttribute('aria-label', topic.name + ': ' + videos.length + (videos.length === 1 ? ' lesson' : ' lessons'));
        chip.addEventListener('click', () => renderTopic(area, topic));
        chips.append(chip);
      });
      browser.append(heading('Choose a topic', 'Select a topic to show only its lessons.'), chips);
    }

    function renderTopic(area, topic) {
      browser.replaceChildren();
      browser.dataset.view = 'topic';
      browser.dataset.area = area.key;
      browser.dataset.topic = topic.key;
      browser.append(
        backButton(area.name + ' topics', () => renderArea(area)),
        heading(topic.name, topic.blurb || 'Curated video lessons for this topic.')
      );
      const resources = topicVideos(topic).map(video => card(video, video.subject || topic.name, 'Topic video')).filter(Boolean);
      if (resources.length) browser.append(...resources);
      else browser.append(element('p', prefix + '-lessons-intro', 'No video lessons are available for this topic yet.'));
    }

    renderAreas();
  }

  // Repaint only the exact dashboard we started from, never an active lesson.
  function addB2Daily(shell, dash) {
    const b2 = window.ORBIT_B2_LEARNING;
    if (!b2 || !b2.enabled) return;
    const first = shell.firstChild;
    const oldLength = window.ORBIT_DAILY_QA.days.length;
    b2.prepareDaily().then(() => {
      if (shell.isConnected && $('#content-dialog').open && shell.firstChild === first && window.ORBIT_DAILY_QA.days.length !== oldLength) dash();
    }).catch(() => {
      if (shell.isConnected && $('#content-dialog').open && shell.firstChild === first) {
        shell.append(element('p', '', 'Additional daily content is temporarily unavailable. Existing days still work; reopen to retry.'));
      }
    });
  }

  function showContent(mode, subject) {
    selectSubject(subject);
    const body = $('#content-dialog-body');
    body.replaceChildren();
    $('#content-dialog-eyebrow').textContent = modeNames[mode].toUpperCase() + ' / ' + subject;
    $('#content-dialog-title').textContent = subjectNames[subject];
    $('#content-dialog-subtitle').textContent = mode === 'learn' ? 'Make room for the concepts to click.' : mode === 'daily' ? 'A small daily ritual. A little progress, every day.' : 'Build a steady practice habit, your way.';
    // Daily VARC is a course of its own (words and idioms from the supplied
    // PDFs), so it takes the dialog before the "no entries" placeholder.
    if (mode === 'daily' && subject === 'VARC' && window.__orbitDaily && window.__orbitDaily.available) {
      $('#content-dialog').classList.add('daily-varc-dialog');
      renderDailyVarc(body);
      openDialog($('#content-dialog'));
      return;
    }
    // Daily QA is the quantitative half of the same ritual: four questions a
    // day from the bank, sharing the day number and the progress record with
    // Daily VARC so both tracks stay in step.
    if (mode === 'daily' && subject === 'QA' && window.__orbitDailyQa && window.__orbitDailyQa.available) {
      $('#content-dialog').classList.add('daily-varc-dialog');
      renderDailyQa(body);
      openDialog($('#content-dialog'));
      return;
    }
    const entries = content[mode]?.[subject] || [];
    if (!entries.length) {
      if (mode === 'learn' && (subject === 'QA' || subject === 'VARC' || subject === 'LRDI')) {
        // Curated QA, VARC and LRDI catalogs are rendered below, even when the legacy lesson list is empty.
      } else {
        body.append(emptyState(mode, mode === 'learn' ? 'Learning content placeholder' : mode === 'daily' ? 'Daily practice content placeholder' : 'Practice content placeholder', 'This space is ready for your material. No ' + (mode === 'learn' ? 'lessons' : 'questions') + ' have been added for ' + subject + ' yet.'));
      }
    } else if (mode === 'learn') {
      const list = element('div', 'content-list');
      entries.forEach(entry => {
        const item = element('article', 'content-item');
        item.append(element('h3', '', entry.title || 'Lesson'), element('p', '', entry.body || ''));
        list.append(item);
      });
      body.append(list);
    } else if (mode === 'practice') {
      // Practice now runs in the exam shell (palette, mark for review, analysis).
      // The old in-dialog runner is kept below only as a fallback.
      if (window.__orbitMocks && window.__orbitMocks.openPractice) {
        const cd = $('#content-dialog');
        if (cd && cd.open) cd.close();
        window.__orbitMocks.openPractice(subject);
        return;
      }
      renderPracticeSets(body, subject);
    } else {
      renderQuestionRunner(body, entries, mode === 'daily' ? 'Daily practice' : 'Practice');
    }
    if (mode === 'learn') {
      if (subject === 'QA') addCuratedVideoLessons(body, window.ORBIT_QA_VIDEO_LESSONS, 'QA');
      if (subject === 'VARC') addCuratedVideoLessons(body, window.ORBIT_VARC_VIDEO_LESSONS, 'VARC');
      if (subject === 'LRDI') addCuratedVideoLessons(body, window.ORBIT_LRDI_VIDEO_LESSONS, 'LRDI');
      addB2Lessons(body, subject);
    }
    openDialog($('#content-dialog'));
  }

  // ---- Daily VARC: 20 words + 15 idioms a day --------------------------
  // The course owns the whole dialog body and swaps its own three screens:
  // dashboard -> lesson (teach card, questions) -> revision list.
  function renderDailyVarc(body) {
    const daily = window.__orbitDaily;
    const TITLES = {
      vocabulary: ['Vocabulary', 'Twenty words, then a paper on them.'],
      idioms: ['Idioms & phrases', 'Fifteen idioms, then questions on them.'],
      rc: ['Reading comprehension', 'One passage, five questions.']
    };

    const shell = element('div', 'dv');
    body.append(shell);

    // leaving the daily screens must drop the redraw hook, or a later sign-in
    // would repaint a dialog that is no longer showing
    $('#content-dialog').addEventListener('close', () => { window.__orbitDailyRedraw = null; }, { once: true });

    // every screen here is one of the daily module's three tracks, so the
    // dialog heading follows whatever the module is showing
    const headed = (eyebrow, title, subtitle) => {
      $('#content-dialog-eyebrow').textContent = eyebrow;
      $('#content-dialog-title').textContent = title;
      $('#content-dialog-subtitle').textContent = subtitle;
      $('#content-dialog').scrollTop = 0;
    };

    const dash = () => {
      daily.stop();
      headed('DAILY / VARC', 'Word & idiom practice', 'Pick a track. Each one teaches first, then asks.');
      // signing in or out swaps whose progress is current; the daily module
      // calls this so the screen on show is redrawn from the new account
      window.__orbitDailyRedraw = dash;
      daily.renderDash(shell, {
        onStart(day, track) {
          // Read the track before entering it: a guest is told to sign in and
          // stays on the dashboard, which is where they can still study today.
          const accounts = window.ORBIT_ACCOUNTS;
          const meta0 = TITLES[track] || TITLES.vocabulary;
          if (accounts && !accounts.allowAttempt('daily', 'day' + day + '-' + track, meta0[0])) return;
          const meta = TITLES[track] || TITLES.vocabulary;
          headed('DAILY / VARC / ' + meta[0].toUpperCase(), 'Day ' + day + ' · ' + meta[0], meta[1]);
          daily.renderTrack(shell, day, track, dash);
        },
        // Opened from the OPEN DAYS row: a day that is still unfinished, so
        // the student can go back and finish a track they skipped.
        onPickDay(day) {
          const accounts = window.ORBIT_ACCOUNTS;
          if (accounts && !accounts.allowAttempt('daily', 'pick' + day, 'Day ' + day)) return;
          headed('DAILY / VARC / DAY ' + day, 'Day ' + day, 'Pick a track from this day.');
          daily.renderDash(shell, {
            showBack: false,
            day: day,
            onStart(day2, track2) {
              const meta2 = TITLES[track2] || TITLES.vocabulary;
              headed('DAILY / VARC / ' + meta2[0].toUpperCase(), 'Day ' + day2 + ' · ' + meta2[0], meta2[1]);
              daily.renderTrack(shell, day2, track2, dash);
            },
            onList(day2, track2) {
              const meta2 = TITLES[track2] || TITLES.vocabulary;
              headed('DAILY / VARC / ' + meta2[0].toUpperCase(), 'Day ' + day2 + ' · study sheet', meta2[1]);
              daily.renderList(shell, day2, track2, dash);
            },
            onPickDay() {}
          });
        },
        onList(day, track) {
          const meta = TITLES[track] || TITLES.vocabulary;
          headed('DAILY / VARC / ' + meta[0].toUpperCase(), 'Day ' + day + ' · study sheet', meta[1]);
          daily.renderList(shell, day, track, dash);
        },
        onBack() {
          const dialog = $('#content-dialog');
          if (dialog && dialog.open) dialog.close();
        }
      });
    };
    dash();
    addB2Daily(shell, dash);
  }

  // ---- Daily QA: four questions a day from the quantitative bank ---------
  // The module owns its two screens (dashboard, day), the same way the VARC
  // course owns its three. This function only sets the dialog headings and
  // hands over the redraw hook so a sign-in repaints the screen on show.
  function renderDailyQa(body) {
    const qa = window.__orbitDailyQa;
    if (!qa || !qa.available) return;

    const shell = element('div', 'dv');
    body.append(shell);

    $('#content-dialog').addEventListener('close', () => { window.__orbitDailyQaRedraw = null; }, { once: true });

    const headed = (eyebrow, title, subtitle) => {
      $('#content-dialog-eyebrow').textContent = eyebrow;
      $('#content-dialog-title').textContent = title;
      $('#content-dialog-subtitle').textContent = subtitle;
      $('#content-dialog').scrollTop = 0;
    };

    const dash = () => {
      headed('DAILY / QA', 'Four questions, every day',
        'Four questions from three topics. About twelve minutes, and no negative marking.');
      window.__orbitDailyQaRedraw = dash;
      qa.renderDash(shell, {
        onStart(day) {
          const accounts = window.ORBIT_ACCOUNTS;
          if (accounts && !accounts.allowAttempt('daily', 'day' + day + '-qa', 'QA daily set')) return;
          headed('DAILY / QA / DAY ' + day, 'Day ' + day + ' · four questions',
            'Attempt all four. The explanation appears after each answer, right or wrong.');
          qa.renderDay(shell, day, dash);
        },
        // Back to a day that is not the current one, from either the open or
        // the finished list.
        onPickDay(day) {
          headed('DAILY / QA / DAY ' + day, 'Day ' + day, 'Four questions from this day.');
          qa.renderDash(shell, {
            day: day,
            onStart(day2) {
              const accounts = window.ORBIT_ACCOUNTS;
              if (accounts && !accounts.allowAttempt('daily', 'day' + day2 + '-qa', 'QA daily set')) return;
              headed('DAILY / QA / DAY ' + day2, 'Day ' + day2 + ' · four questions',
                'Attempt all four. The explanation appears after each answer, right or wrong.');
              qa.renderDay(shell, day2, dash);
            },
            onReview(day2) { qa.renderDay(shell, day2, dash); },
            onPickDay(day3) { dash(); }
          });
        },
        onReview(day) { headed('DAILY / QA / DAY ' + day, 'Day ' + day, 'Review what you missed.'); qa.renderDay(shell, day, dash); },
        onBack() {
          const dialog = $('#content-dialog');
          if (dialog && dialog.open) dialog.close();
        }
      });
    };
    dash();
    addB2Daily(shell, dash);
  }


  // Practice is a shelf of sets, grouped by area, not one long question list.
  // Each card opens that set in the practice runner.
  function renderPracticeSets(root, subject) {
    const groups = (content.practiceGroups || {})[subject] || [];
    const totalSets = groups.reduce((n, g) => n + g.sets.length, 0);
    if (!totalSets) return;

    const loadSet = (group, set) => {
      // Guests get a capped number of sets; signed-in students are unlimited.
      const accounts = window.ORBIT_ACCOUNTS;
      if (accounts && !accounts.allowAttempt('practice', set.id || set.title, set.title)) return;
      root.replaceChildren();
      $('#content-dialog-eyebrow').textContent = 'PRACTICE / ' + subject + ' / ' + group.title.toUpperCase();
      $('#content-dialog-title').textContent = set.title;
      $('#content-dialog-subtitle').textContent =
        set.questionCount + ' questions · ' + set.durationMin + ' minutes · ' +
        (set.note || set.subtitle || 'Work through at your own pace.');
      const back = element('button', 'text-button');
      back.append(icon('arrow'), document.createTextNode('All ' + subject + ' practice'));
      back.style.marginTop = '0';
      back.addEventListener('click', () => showContent('practice', subject));
      root.append(back);
      renderQuestionRunner(root, set.entries, set.title, null, { id: set.id || set.title, area: group.title });
      $('#content-dialog').scrollTop = 0;
    };

    if (groups.length === 1) {
      groups[0].sets.forEach(set => root.append(practiceSetCard(groups[0], set, loadSet)));
      return;
    }

    groups.forEach(group => {
      if (!group.sets.length) return;
      const heading = element('div', 'practice-group-head');
      heading.append(element('h3', '', group.title));
      const q = group.sets.reduce((n, s) => n + s.questionCount, 0);
      heading.append(element('p', '', group.sets.length + (group.sets.length === 1 ? ' set · ' : ' sets · ') + q + ' questions'));
      if (group.blurb) heading.append(element('span', 'practice-group-blurb', group.blurb));
      root.append(heading);
      const grid = element('div', 'practice-set-grid');
      group.sets.forEach(set => grid.append(practiceSetCard(group, set, loadSet)));
      root.append(grid);
    });
  }

  function practiceSetCard(group, set, onOpen) {
    const card = element('button', 'practice-set');
    const top = element('span', 'practice-set-top');
    top.append(element('span', 'practice-set-kind', 'Practice'));
    top.append(element('span', 'practice-set-meta', set.questionCount + 'q · ' + set.durationMin + 'm'));
    card.append(top, element('strong', 'practice-set-title', set.title || group.title));
    if (set.group && set.kind === 'sectional') card.append(element('span', 'practice-set-sub', set.group));
    // For a topic mock, name the papers it draws on directly on the card, so a
    // student can see the set is Indore 2019-2026 and Rohtak 2019/2020 before
    // opening it.
    if (set.sources) card.append(element('span', 'practice-set-sources', set.sources));
    card.addEventListener('click', () => onOpen(group, set));
    return card;
  }
  /* One row can belong to a different feature than the card it sits in: QA in
     the Learn card opens the QA Formula Key, and marks the click as handled so
     only one thing opens. */
  $$('[data-mode]').forEach(button => button.addEventListener('click', (event) => {
    if (event.__orbitHandled) return;
    showContent(button.dataset.mode, button.dataset.subject);
  }));

  // A set can mix MCQ and short-answer items: the sectional papers are
  // 25 MCQ + 5 SA. Both count as valid, so neither is silently dropped.
  function isSA(q) { return q && q.qtype === 'sa' && typeof q.answerText === 'string' && q.answerText.trim() !== ''; }
  // A para jumble is typed like a short answer but the key is a four-digit
  // ORDER, not a number: parseTyped would read 3142 as three thousand one
  // hundred and forty-two, and would strip anything non-numeric out of it.
  // It gets its own type so the digits are compared as a string.
  function isPJ(q) { return q && q.qtype === 'pj' && typeof q.answerText === 'string' && /^[0-9]{4}$/.test(q.answerText.trim()); }
  function isTyped(q) { return isSA(q) || isPJ(q); }
  function validQuestion(q) {
    if (!q || typeof q.question !== 'string') return false;
    if (isTyped(q)) return true;
    return Array.isArray(q.options) && q.options.length >= 2 && Number.isInteger(q.answer) && q.answer >= 0 && q.answer < q.options.length;
  }
  // Same numeric tolerance the mock engine uses for short answers.
  function parseTyped(text) {
    if (text == null) return NaN;
    const t = String(text).trim().replace(/,/g, '').replace(/\s+/g, '');
    if (!t) return NaN;
    const f = t.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (f) { const d = Number(f[2]); return d === 0 ? NaN : Number(f[1]) / d; }
    const n = Number(t);
    return Number.isFinite(n) ? n : NaN;
  }
  // A running count of questions attempted, so the layout prompt appears after
  // the student has actually had to read a question on this device.
  function noteAnswered() {
    const n = (Number(storage.get('answeredTotal', '0')) || 0) + 1;
    storage.set('answeredTotal', String(n));
    if (n === VIEWMODE_POINTS) maybeOfferViewMode();
  }
  function renderQuestionRunner(root, entries, label, onFinish, context) {
    const SET_KEY = (context && context.id) || label;
    const SET_AREA = (context && context.area) || '';
    let finishedRecorded = false;
    const questions = entries.filter(validQuestion);
    if (!questions.length) { root.append(emptyState('practice', 'Practice content placeholder', 'No complete questions have been added to this set yet.')); return { score: () => 0, total: 0 }; }
    let index = 0, correct = 0, answered = false, choice = null, typed = '';
    const counter = element('p', 'content-counter');
    counter.setAttribute('aria-live', 'polite');
    const card = element('article', 'content-item');
    const controls = element('div', 'dialog-pagination');
    root.append(counter, card, controls);
    function draw() {
      answered = false; choice = null; typed = '';
      const q = questions[index];
      counter.textContent = label + ' · Question ' + (index + 1) + ' of ' + questions.length;
      card.replaceChildren();
      // Previous-year questions carry the paper they were asked in. It sits
      // above the question so it reads as provenance, not as question text,
      // and it is a plain badge -- no motion, because this is a solving screen.
      if (q.source) {
        const src = element('p', 'question-source', q.source);
        card.append(src);
      }
      // A caselet's grid sometimes arrives as pipe-separated rows inside the
      // passage text. `src/figures.js` splits those out and draws them with the
      // same table code the printed exhibits use, so the rows read as a table
      // here exactly as they do in the exam runner; a passage with no grid is
      // printed as one block, which is what it was before.
      if (q.passage) {
        const lib = window.ORBIT_FIGURES;
        const blocks = lib && lib.splitPassageGrid ? lib.splitPassageGrid(q.passage) : null;
        if (!blocks) {
          card.append(element('p', '', q.passage));
        } else {
          blocks.forEach((block) => {
            if (block.kind === 'table') {
              const fig = lib.render('data-table', {
                columns: block.columns, rows: block.rows, caption: '',
              }, '');
              if (fig) {
                const wrap = element('div', 'question-passage-table');
                wrap.append(fig);
                card.append(wrap);
              }
            } else {
              const p = element('p', 'question-passage-text', block.text);
              card.append(p);
            }
          });
        }
      }
      card.append(element('h3', '', q.question));
      const feedback = element('div', 'answer-feedback');
      feedback.setAttribute('role', 'status');

      // Short-answer items get a numeric field instead of options.
      if (isTyped(q)) {
        const wrap = element('div', 'question-sa');
        const lab = element('label', 'question-sa-label', 'Enter your answer');
        // The exam keypad only accepts digits, and every section-paper key is a
        // positive integer, so those items ask for digits alone. Only the legacy
        // banked keys that really are fractions or decimals mention them.
        const pj = isPJ(q);
        const legacy = !pj && !/^\d+$/.test(String(q.answerText || '').trim());
        const input = element('input', 'question-sa-input');
        input.type = 'text';
        input.inputMode = legacy ? 'decimal' : 'numeric';
        input.autocomplete = 'off';
        input.id = 'practice-sa-input-' + index;
        input.placeholder = pj ? 'Four digits, e.g. 3142'
          : legacy ? 'Number or fraction, e.g. 36/5' : 'Type a whole number';
        input.pattern = pj ? '[0-9]{4}' : legacy ? '[0-9./]*' : '[0-9]*';
        if (pj) input.maxLength = 4;
        lab.htmlFor = input.id;
        input.addEventListener('input', () => {
          // Strip anything the answer could not contain, so a stray letter never
          // reaches the checker.
          const clean = input.value.replace(legacy ? /[^0-9./]/g : /[^0-9]/g, '');
          const digits = pj ? clean.slice(0, 4) : clean;
          const final = pj ? digits : clean;
          if (final !== input.value) input.value = final;
          typed = final;
          // a jumble needs all four digits before it can be checked
          check.disabled = pj ? typed.length !== 4 : !typed.trim();
        });
        wrap.append(lab, input, element('p', 'question-sa-note',
          pj ? 'Type the four-digit sequence in which the sentences should be read, e.g. 3142. No options are given, and there is no negative marking.'
            : legacy ? 'Fractions and decimals are both accepted.'
                     : 'Positive whole number. Digits only — no sign, decimal point or fraction.'));
        input.addEventListener('keydown', ev => { if (ev.key === 'Enter' && !check.disabled) check.click(); });
        card.append(wrap, feedback);
        controls.replaceChildren();
        const check = element('button', 'solid-button', 'Check answer');
        check.disabled = true;
        check.addEventListener('click', () => {
          if (!typed.trim()) return;
          if (!answered) {
            answered = true;
            const got = pj ? typed : parseTyped(typed);
            const want = pj ? String(q.answerText).trim() : parseTyped(q.answerText);
            const right = pj ? got === want
              : Number.isFinite(got) && Number.isFinite(want) && Math.abs(got - want) < 1e-6;
            if (right) correct++;
            noteAnswered();
            input.disabled = true;
            input.classList.add(right ? 'correct' : 'incorrect');
            feedback.textContent = (right ? 'That’s right. ' : 'The answer is ' + q.answerText + '. ') + (q.explanation || '');
            if (!right) offerTutor(feedback, q, { subject: set.subject || '', topic: set.topic || set.title, label: 'this question' });
            check.textContent = index === questions.length - 1 ? 'Finish' : 'Next question';
            check.append(icon('arrow'));
          } else if (index < questions.length - 1) { index++; draw(); }
          else finish();
        });
        controls.append(check);
        input.focus();
        return;
      }

      const options = element('div', 'question-options');
      options.setAttribute('role', 'group');
      options.setAttribute('aria-label', 'Answer choices');
      q.options.forEach((option, optionIndex) => {
        const button = element('button', 'question-option');
        button.type = 'button';
        button.append(element('span', '', String.fromCharCode(65 + optionIndex)), element('span', '', String(option)));
        button.addEventListener('click', () => {
          if (answered) return;
          choice = optionIndex;
          button.classList.add('chosen');
          button.setAttribute('aria-pressed', 'true');
          $$('.question-option', options).forEach(other => { if (other !== button) other.setAttribute('aria-pressed', 'false'); });
          check.disabled = false;
        });
        button.setAttribute('aria-pressed', 'false');
        options.append(button);
      });
      card.append(options, feedback);
      controls.replaceChildren();
      const check = element('button', 'solid-button', 'Check answer');
      check.disabled = true;
      check.addEventListener('click', () => {
        if (choice === null) return;
        if (!answered) {
          answered = true;
          const right = choice === q.answer;
          if (right) correct++;
          noteAnswered();
          $$('.question-option', options).forEach((button, i) => {
            button.disabled = true;
            if (i === q.answer) { button.classList.add('correct'); button.setAttribute('aria-label', String(q.options[i]) + ' — correct answer'); }
            else if (i === choice) button.classList.add('incorrect');
          });
          feedback.textContent = (right ? 'That’s right. ' : 'The correct answer is ' + String.fromCharCode(65 + q.answer) + '. ') + (q.explanation || '');
          if (!right) offerTutor(feedback, q, { subject: set.subject || '', topic: set.topic || set.title, label: 'this question' });
          check.textContent = index === questions.length - 1 ? 'Finish' : 'Next question';
          check.append(icon('arrow'));
        } else if (index < questions.length - 1) { index++; draw(); }
        else finish();
      });
      controls.append(check);
    }
    function finish() {
      if (onFinish) { onFinish(correct, questions.length); return; }
      counter.textContent = label + ' complete';
      // Persist the attempt so signed-in students see it in their progress,
      // and so guest allowances are counted honestly.
      const accounts = window.ORBIT_ACCOUNTS;
      if (accounts && !finishedRecorded) {
        finishedRecorded = true;
        accounts.recordAttempt({
          kind: 'practice',
          refId: SET_KEY,
          title: label,
          area: SET_AREA,
          correct,
          total: questions.length,
          accuracy: questions.length ? Math.round(correct / questions.length * 100) : 0,
          score: correct,
          maxScore: questions.length,
          finishedAt: Date.now()
        });
      }
      card.replaceChildren(element('h3', '', 'A little progress, every day.'), element('p', '', 'You answered ' + correct + ' of ' + questions.length + ' questions correctly.'));
      controls.replaceChildren();
      const restart = element('button', 'solid-button', 'Practice again');
      restart.addEventListener('click', () => { index = 0; correct = 0; draw(); });
      controls.append(restart);
    }
    draw();
    return { score: () => correct, total: questions.length };
  }

  // ---------------------------------------------------------------------- //
  // View mode. The layout follows the screen size by default; a student can
  // pin a preference (for example a tablet used like a phone), and we remember
  // it. `data-viewmode` on <html> is the single switch the CSS reads, so the
  // exam shell, the number pad and the catalogue all follow it.
  // ---------------------------------------------------------------------- //
  const THEME_KEY = 'theme';
  function applyTheme() {
    const dark = storage.get(THEME_KEY, 'light') === 'dark';
    document.documentElement.dataset.theme = dark ? 'dark' : 'light';
    const toggle = document.getElementById('theme-toggle');
    if (toggle) {
      toggle.setAttribute('aria-pressed', String(dark));
      toggle.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
      toggle.title = dark ? 'Switch to light mode' : 'Switch to dark mode';
      const use = toggle.querySelector('use');
      if (use) use.setAttribute('href', dark ? '#i-sun' : '#i-moon');
    }
    const color = dark ? '#151c19' : '#f5f6f0';
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = color;
    return dark;
  }

  function wireTheme() {
    applyTheme();
    const toggle = document.getElementById('theme-toggle');
    if (!toggle) return;
    toggle.addEventListener('click', () => {
      const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      storage.set(THEME_KEY, next);
      applyTheme();
    });
  }

  const VIEWMODE_KEY = 'viewmode';
  const VIEWMODE_POINTS = 20;   // questions marked wrong, for the one-time prompt

  function autoViewMode() {
    // SCREEN WIDTH DECIDES — nothing else.
    //
    // This used to treat a coarse pointer as a phone signal even on a wide
    // screen, which is wrong: a Windows touchscreen laptop, and Chrome on
    // Android tablets in some modes, report `pointer: coarse` on a 1366px
    // display. Those students were handed the phone layout on a real keyboard.
    // A finger does not make the screen small; width does.
    const width = window.innerWidth || document.documentElement.clientWidth || 1024;
    return width <= 900 ? 'phone' : 'desktop';
  }

  function applyViewMode() {
    const stored = storage.get(VIEWMODE_KEY, '');
    const mode = stored === 'phone' || stored === 'desktop' ? stored : autoViewMode();
    document.documentElement.setAttribute('data-viewmode', mode);
    // Keep the header switch honest about which layout is on, whichever way it
    // was chosen.
    const toggle = document.getElementById('layout-toggle');
    if (toggle) {
      toggle.textContent = mode === 'phone' ? 'Layout: Phone' : 'Layout: Laptop';
      toggle.setAttribute('aria-pressed', String(mode === 'phone'));
    }
    return mode;
  }

  function chosenViewMode() {
    const stored = storage.get(VIEWMODE_KEY, '');
    return stored === 'phone' || stored === 'desktop' ? stored : '';
  }

  // Offered once the student has answered enough to have formed a view, and
  // never again after a choice or a dismissal.
  function maybeOfferViewMode() {
    if (storage.get('viewmodePrompted', '')) return;
    const answered = Number(storage.get('answeredTotal', '0')) || 0;
    if (answered < VIEWMODE_POINTS) return;
    const panel = $('#viewmode');
    if (!panel) return;
    panel.hidden = false;
    panel.querySelectorAll('[data-viewmode]').forEach(b => {
      b.classList.toggle('chosen', b.dataset.viewmode === applyViewMode());
    });
    storage.set('viewmodePrompted', '1');
  }

  function wireViewMode() {
    applyViewMode();
    // One visible control, always available. The one-time panel below only
    // appears after 20 questions, so a student who landed on the wrong layout
    // on a touchscreen laptop had no way to fix it — that is exactly what
    // happened, so the switch now lives in the header.
    const toggle = $('#layout-toggle');
    if (toggle) {
      toggle.addEventListener('click', () => {
        const next = (document.documentElement.getAttribute('data-viewmode') === 'phone')
          ? 'desktop' : 'phone';
        storage.set(VIEWMODE_KEY, next);
        applyViewMode();
        toast(next === 'phone'
          ? 'Phone layout on: full-screen questions, palette as a sheet.'
          : 'Laptop layout on: question and palette side by side.');
      });
    }
    const panel = $('#viewmode');
    if (!panel) return;
    let picked = null;
    panel.querySelectorAll('[data-viewmode]').forEach(b => {
      b.addEventListener('click', () => {
        picked = b.dataset.viewmode;
        panel.querySelectorAll('[data-viewmode]').forEach(o => o.classList.toggle('chosen', o === b));
      });
    });
    $('#viewmode-use').addEventListener('click', () => {
      if (!picked) picked = autoViewMode();
      storage.set(VIEWMODE_KEY, picked);
      panel.hidden = true;
      applyViewMode();
      toast(picked === 'phone' ? 'Phone layout on. Open any mock to see it.' : 'Laptop layout on.');
    });
    $('#viewmode-reset').addEventListener('click', () => {
      storage.remove(VIEWMODE_KEY);
      storage.set('viewmodePrompted', '1');
      panel.hidden = true;
      const mode = applyViewMode();
      toast('Layout follows this screen again: ' + (mode === 'phone' ? 'phone' : 'laptop') + '.');
    });
    // Orientation or window changes re-apply the automatic choice only when the
    // student has not pinned one.
    let resizeTimer;
    window.addEventListener('resize', () => {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(() => { if (!chosenViewMode()) applyViewMode(); }, 150);
    });
  }

  wireTheme();
  wireViewMode();
  maybeOfferViewMode();
  // The first pass can land before the viewport is final (fonts, address bar),
  // so re-apply on the next frame unless the student pinned a choice.
  const reapply = () => { if (!chosenViewMode()) applyViewMode(); };
  if (typeof window.requestAnimationFrame === 'function') window.requestAnimationFrame(reapply);
  else setTimeout(reapply, 0);
  document.addEventListener('DOMContentLoaded', () => { if (!chosenViewMode()) applyViewMode(); });

  // Doubts are explicitly local until a real answering service is connected.
  let lastDoubt = storage.get('doubt');
  $('#doubt-input').value = lastDoubt;
  $('#doubt-form').addEventListener('submit', event => {
    event.preventDefault();
    const question = $('#doubt-input').value.trim();
    if (!question) { $('#doubt-input').setCustomValidity('Write a question first.'); $('#doubt-input').reportValidity(); return; }
    lastDoubt = question;
    const saved = storage.set('doubt', question);
    $('#saved-question').textContent = question;
    $('.local-note', $('#ask-dialog')).textContent = saved ? 'Saved only in this browser, on this device.' : 'Kept for this visit. Browser storage is unavailable.';
    openDialog($('#ask-dialog'));
  });
  $('#doubt-input').addEventListener('input', () => $('#doubt-input').setCustomValidity(''));
  $('#edit-doubt').addEventListener('click', () => { $('#ask-dialog').close(); $('#doubt-input').focus(); });

  // Keep the small content-status labels truthful when data is supplied later.
  for (const mode of ['learn', 'practice', 'daily']) {
    const count = Object.values(content[mode] || {}).reduce((sum, entries) => sum + (Array.isArray(entries) ? entries.length : 0), 0);
    if (!count) continue;
    if (mode === 'learn') { $('#' + mode + '-note').textContent = count + ' learning points ready'; continue; }
    if (mode === 'practice') {
      // Practice is a shelf of sets: the sectional papers plus the topic drills.
      // Counted, not typed: the 47 and 11 this comment used to carry had both
      // drifted, and a stale number in a comment is how a stale number in the
      // copy gets written next time.
      const groups = (content.practiceGroups || {});
      const sets = Object.values(groups).reduce(
        (n, gs) => n + gs.reduce((m, g) => m + g.sets.length, 0), 0);
      $('#' + mode + '-note').textContent = sets
        ? sets + ' practice sets · ' + count + ' questions'
        : count + ' practice questions ready';
      continue;
    }
    $('#' + mode + '-note').textContent = count + ' practice questions ready';
  }
  // The Daily Practice strip on the homepage reports what the course is doing.
  if (window.__orbitDaily && window.__orbitDaily.available) {
    const note = $('#daily-note');
    if (note) {
      note.textContent = window.__orbitDaily.summary() + ' · '
        + window.__orbitDaily.words + ' words · ' + window.__orbitDaily.idioms + ' idioms';
    }
    const description = $('.daily-description');
    if (description) {
      description.textContent = 'A little vocabulary every day: twenty words and fifteen idioms, each with a spoken '
        + 'pronunciation and its own quiz. Start with VARC.';
    }
  }
  window.__orbitMocks = window.initOrbitMocks({ storage, openDialog, element, icon, toast, $, $$ });
  // The marking rule under test. Reachable from a probe without driving a paper
  // through three locked sections to find out what a typed answer costs.
  window.__orbitTypedMarking = window.__orbitMocks.typedMarking;
})();
