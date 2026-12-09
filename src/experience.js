/* Motion for the marketing surface of the site.
 *
 * What this is allowed to touch, and why it is written that way:
 *
 *   Nothing here selects an element by "everything on the page". Every effect
 *   is opt-in, through a data attribute the markup asks for. That is not
 *   tidiness for its own sake -- it is the guarantee that the exam runner is
 *   untouched. The runner is built at run time inside #content-dialog-body by
 *   mocks.js, it carries no data-reveal, data-tilt, data-parallax or
 *   data-spotlight, and the two selectors at the bottom of this block refuse
 *   the whole dialog subtree as a second line of defence. A candidate sitting a
 *   timed paper must not meet a floating card, a tilting panel or a fade.
 *
 * Three rules keep this cheap on a low-end Android phone:
 *
 *   1. One IntersectionObserver does every reveal. Reveals are one class each
 *      and the observer unobserves as it goes, so a long scroll does not build
 *      a bigger observer.
 *   2. Pointer and scroll handlers do no work themselves. They record a value
 *      and ask for a frame; the frame does the writing. A phone that fires
 *      forty pointer events between two frames does one layout, not forty.
 *   3. Coarse pointers and reduced-motion get the static page. Touch devices
 *      never run the tilt, the spotlight or the magnet, because a finger
 *      leaves no hover state to follow and the work would be paid for nothing.
 *
 * No dependencies. No build step of its own -- build.py inlines it.
 */
(function () {
  'use strict';

  var root = document.documentElement;

  var reduced = window.matchMedia
    ? window.matchMedia('(prefers-reduced-motion: reduce)')
    : { matches: false };
  // "(hover: none), (pointer: coarse)" catches phones and tablets, including
  // the ones that report a fine pointer but no hover (some Android browsers).
  var coarse = window.matchMedia
    ? window.matchMedia('(hover: none), (pointer: coarse)')
    : { matches: false };

  var motionOff = function () { return reduced.matches; };
  var pointerOff = function () { return coarse.matches || reduced.matches; };

  /* ------------------------------------------------------------------ *
   * 1. Reveal on scroll
   * ------------------------------------------------------------------ */

  // A sub-tree that must never animate, however the markup is written later.
  var BLOCKED = '.mx-exam, dialog, .exam-mode, .viewmode';

  function allowed(el) {
    return !(el.closest && el.closest(BLOCKED));
  }

  function revealAll() {
    var targets = document.querySelectorAll('[data-reveal]');
    for (var i = 0; i < targets.length; i += 1) {
      if (allowed(targets[i])) targets[i].classList.add('is-revealed');
    }
  }

  function initReveal() {
    var targets = [].slice.call(document.querySelectorAll('[data-reveal]'))
      .filter(allowed);
    if (!targets.length) return;

    // Stagger: a card in a grid waits its turn, so the group reads as a sweep
    // rather than five cards arriving at once. The delay is a variable the CSS
    // uses, so the timing lives in one place.
    for (var g = 0; g < targets.length; g += 1) {
      var group = targets[g].parentElement;
      if (!group || !group.hasAttribute('data-stagger')) continue;
      var siblings = [].slice.call(group.children)
        .filter(function (n) { return n.hasAttribute('data-reveal'); });
      var index = siblings.indexOf(targets[g]);
      if (index > 0) {
        targets[g].style.setProperty('--reveal-delay', (index * 90) + 'ms');
      }
    }

    // No observer (very old browser) or motion switched off: show the page.
    // A reveal that never fires is a blank section, which is a bug, so the
    // fallback is always "visible".
    if (motionOff() || !('IntersectionObserver' in window)) {
      root.classList.add('has-static-motion');
      revealAll();
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      for (var i = 0; i < entries.length; i += 1) {
        if (!entries[i].isIntersecting) continue;
        entries[i].target.classList.add('is-revealed');
        observer.unobserve(entries[i].target);
      }
    }, {
      // Start a little before the element is on screen so the motion has
      // finished by the time it is read, and keep a large bottom margin so a
      // fast flick does not outrun the observer.
      rootMargin: '0px 0px -8% 0px',
      threshold: 0.08
    });

    for (var t = 0; t < targets.length; t += 1) observer.observe(targets[t]);
  }

  /* ------------------------------------------------------------------ *
   * 2. Frame loop shared by scroll and pointer work
   * ------------------------------------------------------------------ */

  var queued = false;
  var jobs = [];

  function onFrame() {
    queued = false;
    var run = jobs;
    jobs = [];
    for (var i = 0; i < run.length; i += 1) run[i]();
  }

  function nextFrame(job) {
    jobs.push(job);
    if (queued) return;
    queued = true;
    window.requestAnimationFrame(onFrame);
  }

  /* ------------------------------------------------------------------ *
   * 3. Parallax
   * ------------------------------------------------------------------ */

  function initParallax() {
    var layers = [].slice.call(document.querySelectorAll('[data-parallax]'))
      .filter(allowed);
    if (!layers.length || motionOff()) return;

    var ticking = true;

    function paint() {
      ticking = false;
      var vh = window.innerHeight || 800;
      for (var i = 0; i < layers.length; i += 1) {
        var el = layers[i];
        var rate = parseFloat(el.getAttribute('data-parallax')) || 0.12;
        var rect = el.getBoundingClientRect();
        // Only elements near the viewport are measured, and the maths uses the
        // element's distance from the centre of the screen so it drifts both
        // ways instead of only downward.
        if (rect.bottom < -vh || rect.top > vh * 2) continue;
        var centre = rect.top + rect.height / 2 - vh / 2;
        var shift = -centre * rate;
        // Cap the travel: a long page should not be able to fling a background
        // illustration halfway across its section.
        if (shift > 90) shift = 90;
        if (shift < -90) shift = -90;
        el.style.setProperty('--parallax-y', shift.toFixed(1) + 'px');
      }
    }

    function want() {
      if (ticking) return;
      ticking = true;
      nextFrame(paint);
    }

    window.addEventListener('scroll', want, { passive: true });
    window.addEventListener('resize', want, { passive: true });
    paint();
  }

  /* ------------------------------------------------------------------ *
   * 4. Pointer work: tilt, spotlight, magnet
   * ------------------------------------------------------------------ */

  function initPointer() {
    if (pointerOff()) {
      root.classList.add('no-pointer-fx');
      return;
    }

    var tilts = [].slice.call(document.querySelectorAll('[data-tilt]')).filter(allowed);
    var spots = [].slice.call(document.querySelectorAll('[data-spotlight]')).filter(allowed);
    var magnets = [].slice.call(document.querySelectorAll('[data-magnetic]')).filter(allowed);

    // --- 3D tilt ------------------------------------------------------- //
    // The rotation is a CSS variable, not an inline transform, so the CSS keeps
    // ownership of the final transform (and can add a scale or a shadow on the
    // same element without fighting this script).
    for (var i = 0; i < tilts.length; i += 1) {
      (function (card) {
        var max = parseFloat(card.getAttribute('data-tilt')) || 6;
        var frame = null;

        function move(event) {
          if (frame) return;
          frame = event;
          nextFrame(function () {
            var e = frame;
            frame = null;
            // `pointerleave` clears the pending event so a card left in the
            // same frame does not stay crooked. That can leave a job queued
            // with nothing to read, so the job has to tolerate it: without
            // this guard the first pointer that left a card mid-frame threw
            // "Cannot read properties of null (reading 'clientX')" and took
            // the rest of that frame's work with it.
            if (!e) return;
            var rect = card.getBoundingClientRect();
            if (!rect.width || !rect.height) return;
            // -1..1 across the card, measured from its centre.
            var px = (e.clientX - rect.left) / rect.width * 2 - 1;
            var py = (e.clientY - rect.top) / rect.height * 2 - 1;
            // The vertical pointer position tilts around X, and it is inverted
            // because a hand at the top of a card should tip its top away.
            card.style.setProperty('--tilt-x', (-py * max).toFixed(2) + 'deg');
            card.style.setProperty('--tilt-y', (px * max).toFixed(2) + 'deg');
            card.style.setProperty('--tilt-glow-x', ((px + 1) * 50).toFixed(1) + '%');
            card.style.setProperty('--tilt-glow-y', ((py + 1) * 50).toFixed(1) + '%');
            card.classList.add('is-tilting');
          });
        }

        function rest() {
          if (frame) { frame = null; }
          card.classList.remove('is-tilting');
          card.style.setProperty('--tilt-x', '0deg');
          card.style.setProperty('--tilt-y', '0deg');
        }

        card.addEventListener('pointermove', move);
        card.addEventListener('pointerleave', rest);
        // A card that keeps a tilt after a tap stays crooked on a hybrid
        // laptop, so a pointer cancel resets it too.
        card.addEventListener('pointercancel', rest);
      })(tilts[i]);
    }

    // --- cursor spotlight ---------------------------------------------- //
    for (var s = 0; s < spots.length; s += 1) {
      (function (panel) {
        var frame = null;
        function move(event) {
          if (frame) return;
          frame = event;
          nextFrame(function () {
            var e = frame;
            frame = null;
            if (!e) return;
            var rect = panel.getBoundingClientRect();
            if (!rect.width || !rect.height) return;
            panel.style.setProperty('--spot-x', ((e.clientX - rect.left) / rect.width * 100).toFixed(2) + '%');
            panel.style.setProperty('--spot-y', ((e.clientY - rect.top) / rect.height * 100).toFixed(2) + '%');
            panel.classList.add('has-spot');
          });
        }
        function off() { panel.classList.remove('has-spot'); }
        panel.addEventListener('pointermove', move);
        panel.addEventListener('pointerleave', off);
      })(spots[s]);
    }

    // --- magnetic CTA --------------------------------------------------- //
    // Only the primary calls to action, and only a few pixels: a button that
    // chases the cursor is a toy, a button that leans toward it is a material.
    for (var m = 0; m < magnets.length; m += 1) {
      (function (btn) {
        var reach = parseFloat(btn.getAttribute('data-magnetic')) || 6;
        var frame = null;
        function move(event) {
          if (frame) return;
          frame = event;
          nextFrame(function () {
            var e = frame;
            frame = null;
            if (!e) return;
            var rect = btn.getBoundingClientRect();
            if (!rect.width || !rect.height) return;
            var px = (e.clientX - rect.left) / rect.width * 2 - 1;
            var py = (e.clientY - rect.top) / rect.height * 2 - 1;
            btn.style.setProperty('--mag-x', (px * reach).toFixed(2) + 'px');
            btn.style.setProperty('--mag-y', (py * reach * 0.6).toFixed(2) + 'px');
            btn.classList.add('is-magnetised');
          });
        }
        function rest() {
          frame = null;
          btn.classList.remove('is-magnetised');
          btn.style.setProperty('--mag-x', '0px');
          btn.style.setProperty('--mag-y', '0px');
        }
        btn.addEventListener('pointermove', move);
        btn.addEventListener('pointerleave', rest);
        btn.addEventListener('pointercancel', rest);
      })(magnets[m]);
    }
  }

  /* ------------------------------------------------------------------ *
   * 5. Section-aware navigation cue
   * ------------------------------------------------------------------ */

  // The header already highlights the nav link that matches the hash. This
  // adds the class while a section is actually on screen, which is what makes
  // the underline feel like it follows the reader rather than the click.
  function initSectionCue() {
    if (!('IntersectionObserver' in window) || motionOff()) return;
    var sections = ['planner', 'learn', 'practice', 'mock', 'daily-practice'];
    var nodes = sections
      .map(function (id) { return document.getElementById(id); })
      .filter(Boolean);
    if (!nodes.length) return;

    var observer = new IntersectionObserver(function (entries) {
      for (var i = 0; i < entries.length; i += 1) {
        var entry = entries[i];
        if (!entry.isIntersecting) continue;
        var id = entry.target.id;
        var links = document.querySelectorAll('[data-nav]');
        for (var l = 0; l < links.length; l += 1) {
          links[l].classList.toggle('in-view', links[l].getAttribute('data-nav') === id);
        }
      }
    }, { rootMargin: '-45% 0px -45% 0px' });

    for (var n = 0; n < nodes.length; n += 1) observer.observe(nodes[n]);
  }

  /* ------------------------------------------------------------------ *
   * 6. Boot
   * ------------------------------------------------------------------ */

  // A device that reports few cores, little memory, or a metered connection is
  // telling us what it can afford. `low-power` drops only the continuous
  // background animations -- the ambient sheen nobody would miss -- and keeps
  // the arrival and the interactions, which are the parts that carry meaning.
  function isLowPower() {
    var nav = window.navigator || {};
    if (nav.connection && (nav.connection.saveData === true)) return true;
    if (typeof nav.hardwareConcurrency === 'number' && nav.hardwareConcurrency > 0
        && nav.hardwareConcurrency <= 4) return true;
    if (typeof nav.deviceMemory === 'number' && nav.deviceMemory > 0
        && nav.deviceMemory <= 4) return true;
    return false;
  }

  function start() {
    root.classList.add('has-motion');
    if (motionOff()) root.classList.add('has-static-motion');
    if (pointerOff()) root.classList.add('no-pointer-fx');
    if (isLowPower()) root.classList.add('low-power');

    try { initReveal(); } catch (e) { revealAll(); }
    try { initParallax(); } catch (e) { /* static page is fine */ }
    try { initPointer(); } catch (e) { /* static page is fine */ }
    try { initSectionCue(); } catch (e) { /* static page is fine */ }

    // A preference flipped in the OS while the page is open should not need a
    // reload: drop the effects that are now unwanted.
    var onPref = function () {
      if (motionOff()) {
        root.classList.add('has-static-motion');
        revealAll();
      }
      if (pointerOff()) root.classList.add('no-pointer-fx');
    };
    if (reduced.addEventListener) reduced.addEventListener('change', onPref);
    else if (reduced.addListener) reduced.addListener(onPref);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }

  // A small surface for the probes, and for anything that needs to re-run the
  // reveal after injecting content.
  window.OrbitExperience = {
    revealAll: revealAll,
    isReduced: motionOff,
    isPointerOff: pointerOff
  };
})();
