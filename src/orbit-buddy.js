/*
 * Orbit Buddy is an additive scroll companion for the public home page.
 * It owns only its #orbit-buddy subtree and never changes existing content.
 */
(() => {
  'use strict';
  if (!document.body || document.getElementById('orbit-buddy')) return;

  const steps = [
    {
      section: '#home', name: 'Home', side: 'right', pose: 'welcome',
      message: 'Big goal? Let’s take one small step together. ✨',
      action: 'Explore study paths', target: '#study-paths',
    },
    {
      section: '#planner', name: 'Planner', side: 'left', pose: 'encouraging',
      message: 'Your plan can start small. Pick a date when you’re ready.',
      action: 'Open the planner', target: '#planner',
    },
    {
      section: '#learn', name: 'Learn', side: 'right', pose: 'reading',
      message: 'Start with the idea, then try it for yourself.',
      action: 'Explore Learn', target: '#learn',
    },
    {
      section: '#practice', name: 'Practice', side: 'left',
      message: 'Choose a topic and get a few focused questions done.',
      action: 'Explore Practice', target: '#practice',
    },
    {
      section: '#mock', name: 'Mock tests', side: 'right', pose: 'working',
      message: 'Ready for a timed paper? Take it one section at a time.',
      action: 'Explore Mock tests', target: '#mock',
    },
    {
      section: '#daily-practice', name: 'Daily Practice', side: 'left',
      message: 'A little practice today goes a long way.',
      action: 'Explore Daily Practice', target: '#daily-practice',
    },
    {
      section: '#ask-doubt', name: 'Ask Doubt', side: 'right', pose: 'thinking',
      message: 'Stuck on a question? Let’s work through it together.',
      action: 'Ask a doubt', target: '#doubt-input',
    },
  ];

  function loadPosition() {
    try {
      const saved = localStorage.getItem('orbit.buddy.position');
      return saved === 'left' || saved === 'right' ? saved : 'auto';
    } catch { return 'auto'; }
  }
  function loadDismissed() {
    try { return localStorage.getItem('orbit.buddy.dismissed') === 'true'; }
    catch { return false; }
  }
  let positionMode = loadPosition();
  let userDismissed = loadDismissed();

  const root = document.createElement('aside');
  root.id = 'orbit-buddy';
  root.setAttribute('aria-label', 'Orbit study companion');
  root.hidden = true;
  root.innerHTML = `
    <section class="ob-panel" id="orbit-buddy-panel" aria-label="Orbit says" aria-live="polite" hidden>
      <button class="ob-close" type="button" aria-label="Close message">
        <svg class="ob-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
      </button>
      <p class="ob-section"></p>
      <p class="ob-copy"></p>
      <button class="ob-action" type="button"></button>
      <button class="ob-position" type="button" title="Tap to cycle automatic, left, and right positions"></button>
    </section>
    <button class="ob-trigger" type="button" aria-controls="orbit-buddy-panel" aria-expanded="false" aria-label="Open Orbit study nudge. Drag to change sides.">
      <img class="ob-mascot" src="${window.ORBIT_BUDDY_ART || ''}" alt="" aria-hidden="true" draggable="false">
    </button>`;
  document.body.append(root);

  const panel = root.querySelector('.ob-panel');
  const trigger = root.querySelector('.ob-trigger');
  const sectionLabel = root.querySelector('.ob-section');
  const copy = root.querySelector('.ob-copy');
  const action = root.querySelector('.ob-action');
  const positionButton = root.querySelector('.ob-position');
  const close = root.querySelector('.ob-close');
  const mascot = root.querySelector('.ob-mascot');
  const poses = window.ORBIT_BUDDY_POSES || {};
  const seen = new Set();
  let activeStep = -1;
  let expanded = false;
  let queued = false;
  let sideTimer = 0;
  let activeSide = 'right';
  let pointerStartX = null;
  let rootStartX = 0;
  let dragging = false;
  let suppressClick = false;
  let eventPose = '';
  let eventPoseStarted = 0;
  let poseTimer = 0;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  function updateMascotPose() {
    const dialogOpen = Boolean(document.querySelector('dialog[open]'));
    if (eventPose) {
      if (dialogOpen) {
        window.clearTimeout(poseTimer);
        eventPoseStarted = 0;
      } else if (!eventPoseStarted) {
        eventPoseStarted = Date.now();
        poseTimer = window.setTimeout(() => {
          eventPose = '';
          eventPoseStarted = 0;
          updateMascotPose();
        }, 6500);
      }
    }
    const pose = eventPose || (activeStep >= 0 ? steps[activeStep].pose : 'welcome');
    const src = poses[pose] || window.ORBIT_BUDDY_ART || '';
    if (mascot.getAttribute('src') !== src) mascot.setAttribute('src', src);
    mascot.dataset.pose = pose;
  }

  function setExpanded(value) {
    expanded = Boolean(value);
    panel.hidden = !expanded;
    trigger.setAttribute('aria-expanded', String(expanded));
    trigger.setAttribute('aria-label', expanded
      ? `Close Orbit message. You’re in ${steps[activeStep]?.name || 'Orbit'}. Drag to change sides.`
      : `Open Orbit message. You’re in ${steps[activeStep]?.name || 'Orbit'}. Drag to change sides.`);
  }

  function applySide(side, animate = true) {
    if (side !== 'left' && side !== 'right') return;
    if (side === activeSide && root.classList.contains('ob-side-left') === (side === 'left')) return;
    activeSide = side;
    const moveLeft = side === 'left';
    if (animate && !reduceMotion.matches && !dragging) {
      window.clearTimeout(sideTimer);
      root.classList.add('ob-side-changing');
      window.requestAnimationFrame(() => root.classList.toggle('ob-side-left', moveLeft));
      sideTimer = window.setTimeout(() => root.classList.remove('ob-side-changing'), 650);
    } else {
      root.classList.remove('ob-side-changing');
      root.classList.toggle('ob-side-left', moveLeft);
    }
  }

  function currentAutoSide() {
    return activeStep >= 0 ? steps[activeStep].side : activeSide;
  }

  function updatePositionButton() {
    const text = positionMode === 'auto' ? 'Position: Auto'
      : positionMode === 'left' ? 'Position: Left' : 'Position: Right';
    positionButton.textContent = text;
    positionButton.setAttribute('aria-label',
      `Mascot position is ${positionMode}. Tap to change between auto, left, and right.`);
  }

  function savePosition(value) {
    positionMode = value;
    try {
      if (value === 'auto') localStorage.removeItem('orbit.buddy.position');
      else localStorage.setItem('orbit.buddy.position', value);
    } catch { /* Position still works for this page if storage is unavailable. */ }
    const side = value === 'auto' ? currentAutoSide() : value;
    applySide(side);
    updatePositionButton();
  }

  function setStep(index) {
    if (index === activeStep) return;
    activeStep = index;
    updateMascotPose();
    if (index < 0) {
      root.hidden = true;
      setExpanded(false);
      return;
    }

    const step = steps[index];
    root.hidden = Boolean(document.querySelector('dialog[open]'));
    sectionLabel.textContent = `You’re in ${step.name}`;
    copy.textContent = step.message;
    action.textContent = step.action;
    applySide(positionMode === 'auto' ? step.side : positionMode);
    updatePositionButton();
    setExpanded(expanded);
    if (!seen.has(index)) {
      seen.add(index);
      if (!userDismissed) setExpanded(true);
    }
  }

  function updateScrollPose() {
    const header = document.querySelector('.site-header');
    const headerBottom = header ? header.getBoundingClientRect().bottom : 72;
    const topStart = Math.max(84, headerBottom + 12);
    const safeBottom = parseFloat(getComputedStyle(root).getPropertyValue('--ob-safe-bottom')) || 0;
    const bottomGap = Math.max(16, safeBottom + 12);
    const topEnd = Math.max(topStart, window.innerHeight - root.offsetHeight - bottomGap);
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const progress = reduceMotion.matches
      ? 0
      : Math.max(0, Math.min(1, window.scrollY / maxScroll));
    const top = topStart + (topEnd - topStart) * progress;
    root.style.setProperty('--ob-scroll-top', `${top.toFixed(2)}px`);
    root.classList.toggle('ob-near-top', top < topStart + 120);
  }

  function updateStep() {
    queued = false;
    updateScrollPose();
    const marker = window.innerHeight * 0.67;
    let next = -1;
    for (let i = 0; i < steps.length; i += 1) {
      const section = document.querySelector(steps[i].section);
      if (section && section.getBoundingClientRect().top <= marker) next = i;
    }
    const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 48;
    if (atBottom) next = steps.length - 1;
    setStep(next);
  }

  function requestUpdate() {
    if (queued) return;
    queued = true;
    window.requestAnimationFrame(updateStep);
  }

  function syncDialogVisibility() {
    const dialogOpen = Boolean(document.querySelector('dialog[open]'));
    root.hidden = activeStep < 0 || dialogOpen;
    updateMascotPose();
  }

  document.addEventListener('orbit:buddy-pose', event => {
    const pose = event.detail && event.detail.pose;
    if (!['celebrating', 'encouraging'].includes(pose)) return;
    eventPose = pose;
    eventPoseStarted = 0;
    updateMascotPose();
  });

  trigger.addEventListener('click', () => {
    if (suppressClick) { suppressClick = false; return; }
    setExpanded(!expanded);
  });
  close.addEventListener('click', () => {
    userDismissed = true;
    try { localStorage.setItem('orbit.buddy.dismissed', 'true'); }
    catch { /* Keep the dismissal for this page if storage is unavailable. */ }
    setExpanded(false);
  });
  action.addEventListener('click', () => {
    const step = steps[activeStep];
    const target = step && document.querySelector(step.target);
    if (!target) return;
    target.scrollIntoView({ behavior: reduceMotion.matches ? 'auto' : 'smooth', block: 'center' });
    if (target.matches('input, textarea')) {
      window.setTimeout(() => target.focus({ preventScroll: true }), reduceMotion.matches ? 0 : 420);
    }
  });
  positionButton.addEventListener('click', () => {
    const next = positionMode === 'auto' ? 'left'
      : positionMode === 'left' ? 'right' : 'auto';
    savePosition(next);
  });

  trigger.addEventListener('pointerdown', event => {
    if (event.pointerType === 'mouse' && event.button !== 0) return;
    pointerStartX = event.clientX;
    rootStartX = root.getBoundingClientRect().left;
    dragging = false;
    try { trigger.setPointerCapture(event.pointerId); } catch { /* capture is optional */ }
  });
  trigger.addEventListener('pointermove', event => {
    if (pointerStartX === null) return;
    const delta = event.clientX - pointerStartX;
    if (!dragging && Math.abs(delta) < 10) return;
    dragging = true;
    root.classList.add('ob-dragging');
    const maxLeft = Math.max(8, window.innerWidth - root.offsetWidth - 8);
    const left = Math.max(8, Math.min(maxLeft, rootStartX + delta));
    root.style.setProperty('--ob-drag-x', `${left - rootStartX}px`);
  });
  function finishDrag(event) {
    if (pointerStartX === null) return;
    if (dragging) {
      if (event.type !== 'pointercancel') {
        const side = event.clientX < window.innerWidth / 2 ? 'left' : 'right';
        suppressClick = true;
        window.setTimeout(() => { suppressClick = false; }, 0);
        root.classList.remove('ob-dragging');
        root.style.removeProperty('--ob-drag-x');
        savePosition(side);
      } else {
        root.classList.remove('ob-dragging');
        root.style.removeProperty('--ob-drag-x');
      }
    }
    pointerStartX = null;
    dragging = false;
  }
  trigger.addEventListener('pointerup', finishDrag);
  trigger.addEventListener('pointercancel', finishDrag);

  window.addEventListener('scroll', requestUpdate, { passive: true });
  window.addEventListener('resize', requestUpdate, { passive: true });
  new MutationObserver(syncDialogVisibility).observe(document.body, {
    subtree: true,
    attributes: true,
    attributeFilter: ['open'],
  });
  requestUpdate();
})();
