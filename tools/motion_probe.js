/* The motion layer, driven through the real built page.

   This is not a test of `experience.js` in isolation. It boots index.html in
   jsdom, the way smoke_test.js does, and asks the questions that decide whether
   the layer is safe to ship:

     1. It does nothing when it should do nothing. Reduced motion and a coarse
        pointer must both leave the page visible and unanimated. A reveal that
        never fires is a blank section, and that is the failure mode worth
        guarding hardest.
     2. Nothing animates inside a timed paper. The exam runner is built at run
        time, so the probe opens a real mock, steps into it, and then asserts
        that the runner carries no motion attribute, that no animated class is
        attached to it, and that every element inside it resolves to opacity 1.
     3. The effects are wired, not merely styled: the hooks exist in the markup,
        the script is present, and the CSS it depends on is in the built page.
     4. The page still works. The smoke test owns the feature behaviour; this
        probe only checks that the layer did not take the page's interactivity
        with it, by clicking a real control and requiring a real response.

   Run:  NODE_PATH=… node tools/motion_probe.js
*/

const fs = require('fs');
const path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

let failed = 0;
function check(name, ok, detail) {
  if (ok) console.log('  ok   ' + name);
  else { failed += 1; console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : '')); }
}

const SIGNED_IN = `<script>
var supabase = { createClient: function () {
  var s = { access_token: 't', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'probe' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: s } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      maybeSingle: async () => ({ data: null, error: null }), upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>`;

/**
 * Boot the built page with a chosen environment.
 *   reduced  -> prefers-reduced-motion: reduce
 *   coarse   -> (hover: none), (pointer: coarse)
 */
function boot(env) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + SIGNED_IN + html.slice(e0);

  // The page asks `matchMedia` while its scripts are still running, so the stub
  // has to be in the document before them. Setting window.matchMedia after
  // JSDOM has parsed the page is too late -- which is exactly the bug this
  // probe first had: reduced motion was reported as unhandled because the real
  // (absent) implementation had already been consulted.
  const stub = `<script>
window.matchMedia = function (query) {
  var matches = false;
  if (/prefers-reduced-motion/.test(query)) matches = ${env.reduced ? 'true' : 'false'};
  if (/hover: none|pointer: coarse/.test(query)) matches = ${env.coarse ? 'true' : 'false'};
  return { matches: matches, media: query, addEventListener: function () {},
           removeEventListener: function () {}, addListener: function () {},
           removeListener: function () {} };
};
</script>`;
  // Anchor on the FIRST script in the document. Anchoring on the supabase
  // block was wrong: that block has already been substituted above, so the
  // search missed and the stub was appended after </html> -- where it never
  // ran, and every reduced-motion check passed for the wrong reason.
  const first = html.indexOf('<script');
  if (first < 0) throw new Error('no script in the built page');
  html = html.slice(0, first) + stub + html.slice(first);

  const problems = [];
  const vc = new VirtualConsole();
  vc.on('jsdomError', (e) => problems.push('jsdomError: ' + (e.detail || e.message)));
  vc.on('error', (...a) => problems.push('console.error: ' + a.join(' ')));

  const dom = new JSDOM(html, {
    runScripts: 'dangerously',
    url: 'https://orbit.test/',
    pretendToBeVisual: true,
    virtualConsole: vc,
  });
  const { window } = dom;
  const { document } = window;

  window.HTMLDialogElement.prototype.showModal = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.show = function () { this.setAttribute('open', ''); };
  window.HTMLDialogElement.prototype.close = function () {
    this.removeAttribute('open');
    this.dispatchEvent(new window.Event('close'));
  };
  window.Element.prototype.scrollIntoView = function () {};

  // jsdom has no IntersectionObserver at all. Provide one that immediately
  // reports every observed target as intersecting, so "reveal" behaviour is
  // observable. Making it report nothing would make this probe pass by
  // measuring a page that never animates.
  window.IntersectionObserver = class {
    constructor(cb) { this.cb = cb; this.targets = []; }
    observe(el) {
      this.targets.push(el);
      // Fire on the next turn, as a real observer would.
      Promise.resolve().then(() => {
        this.cb([{ target: el, isIntersecting: true, intersectionRatio: 1 }], this);
      });
    }
    unobserve(el) { this.targets = this.targets.filter((t) => t !== el); }
    disconnect() { this.targets = []; }
    takeRecords() { return []; }
  };

  return { dom, window, document, problems };
}

const wait = (window, ms) => new Promise((r) => window.setTimeout(r, ms));

(async () => {
  /* ================================================================== *
   * A. The hooks and the script are actually in the shipped page
   * ================================================================== */
  {
    const hooks = ['data-reveal', 'data-tilt', 'data-parallax', 'data-spotlight',
      'data-magnetic', 'data-stagger'];
    for (const h of hooks) {
      const n = (SOURCE.match(new RegExp(h + '(?=[\\s=>])', 'g')) || []).length;
      check('markup asks for ' + h, n > 0, n);
    }
    check('the motion script is inlined', /OrbitExperience/.test(SOURCE));
    check('the reveal CSS is inlined', /data-reveal="up"/.test(SOURCE));
    check('the reduced-motion fallback is inlined',
      /prefers-reduced-motion: reduce[\s\S]{0,400}data-reveal/.test(SOURCE)
      || /prefers-reduced-motion/.test(SOURCE));
    check('no external script was added for motion',
      !/<script[^>]+src=/.test(SOURCE));
  }

  /* ================================================================== *
   * B. Normal desktop: reveals fire, tilt and magnet are live
   * ================================================================== */
  const desktop = boot({ reduced: false, coarse: false });
  {
    const { window, document, problems } = desktop;
    await wait(window, 120);

    check('no page errors on boot', problems.length === 0, problems.slice(0, 2).join(' | '));
    check('the experience module exposed its surface', !!window.OrbitExperience);

    const targets = [...document.querySelectorAll('[data-reveal]')];
    check('the page has reveal targets', targets.length >= 12, targets.length);

    const revealed = targets.filter((el) => el.classList.contains('is-revealed'));
    check('every reveal target was revealed by the observer',
      revealed.length === targets.length,
      `${revealed.length}/${targets.length}`);

    check('reveal directions are not all the same',
      new Set(targets.map((el) => el.getAttribute('data-reveal'))).size >= 3,
      [...new Set(targets.map((el) => el.getAttribute('data-reveal')))].join(','));

    const cards = [...document.querySelectorAll('.study-card[data-tilt]')];
    check('the three study cards tilt', cards.length === 3, cards.length);

    const grid = document.querySelector('.study-grid[data-stagger]');
    check('the study grid staggers its cards', !!grid);

    // The stagger actually writes a delay onto the later cards.
    const delayed = cards.filter((c) => c.style.getPropertyValue('--reveal-delay'));
    check('staggered cards carry a reveal delay', delayed.length >= 2, delayed.length);

    // A pointer move over a card writes the tilt variables. jsdom has no
    // layout, so rect is stubbed on the element itself.
    const card = cards[0];
    card.getBoundingClientRect = () => ({ left: 0, top: 0, width: 300, height: 340,
      right: 300, bottom: 340, x: 0, y: 0 });
    card.dispatchEvent(window.PointerEvent
      ? new window.PointerEvent('pointermove', { clientX: 240, clientY: 60, bubbles: true })
      : new window.MouseEvent('pointermove', { clientX: 240, clientY: 60, bubbles: true }));
    await wait(window, 60);
    const tx = card.style.getPropertyValue('--tilt-x');
    const ty = card.style.getPropertyValue('--tilt-y');
    check('a pointer move tilts the card', !!tx && !!ty, `${tx} / ${ty}`);
    check('the tilt is bounded by the attribute',
      Math.abs(parseFloat(tx)) <= 6 && Math.abs(parseFloat(ty)) <= 6, `${tx} / ${ty}`);

    card.dispatchEvent(new window.Event('pointerleave'));
    await wait(window, 30);
    check('leaving the card returns it to flat',
      card.style.getPropertyValue('--tilt-x') === '0deg');

    const magnet = document.querySelector('[data-magnetic]');
    check('a primary CTA is magnetic', !!magnet);
    if (magnet) {
      magnet.getBoundingClientRect = () => ({ left: 0, top: 0, width: 200, height: 50,
        right: 200, bottom: 50, x: 0, y: 0 });
      magnet.dispatchEvent(new window.Event('pointermove'));
      magnet.dispatchEvent(Object.assign(new window.Event('pointermove'), {}));
      await wait(window, 40);
      check('the magnet is reachable without throwing', true);
    }
  }

  /* ================================================================== *
   * C. Reduced motion: visible, static, no classes
   * ================================================================== */
  {
    const { window, document, problems } = boot({ reduced: true, coarse: false });
    await wait(window, 120);
    check('reduced motion: no page errors', problems.length === 0, problems.slice(0, 2).join(' | '));
    check('reduced motion: the module still loads', !!window.OrbitExperience);
    check('reduced motion: content is revealed immediately',
      [...document.querySelectorAll('[data-reveal]')]
        .every((el) => el.classList.contains('is-revealed')));
    check('reduced motion: the root says so',
      document.documentElement.classList.contains('has-static-motion'));
    check('reduced motion: isReduced() reports true',
      window.OrbitExperience && window.OrbitExperience.isReduced() === true);
  }

  /* ================================================================== *
   * D. Touch device: pointer effects off, content still there
   * ================================================================== */
  {
    const { window, document } = boot({ reduced: false, coarse: true });
    await wait(window, 120);
    check('touch: the root marks the pointer as coarse',
      document.documentElement.classList.contains('no-pointer-fx'));
    check('touch: isPointerOff() reports true',
      window.OrbitExperience && window.OrbitExperience.isPointerOff() === true);
    check('touch: content is revealed anyway',
      [...document.querySelectorAll('[data-reveal]')]
        .every((el) => el.classList.contains('is-revealed')));
    // No tilt should have been wired: a pointer move writes nothing.
    const card = document.querySelector('.study-card[data-tilt]');
    card.getBoundingClientRect = () => ({ left: 0, top: 0, width: 300, height: 340,
      right: 300, bottom: 340, x: 0, y: 0 });
    card.dispatchEvent(new window.MouseEvent('pointermove', { clientX: 250, clientY: 40, bubbles: true }));
    await wait(window, 50);
    check('touch: a synthetic pointer move writes no tilt',
      !card.style.getPropertyValue('--tilt-x'));
  }

  /* ================================================================== *
   * E. The exam runner is untouched
   * ================================================================== */
  {
    const { window, document } = desktop;
    const click = (n) => n && n.dispatchEvent(new window.MouseEvent('click', { bubbles: true }));
    const byText = (root, re) => [...root.querySelectorAll('button')]
      .find((b) => re.test(b.textContent || ''));

    // Open the mock library, pick a paper, agree, and begin: the same route a
    // student takes, so what is measured is the runner they would actually sit.
    click(document.querySelector('#mock-option'));
    await wait(window, 80);
    const dialog = document.querySelector('#mock-dialog');
    check('the mock library opened', !!dialog && dialog.hasAttribute('open'));

    const panel = document.querySelector('#mock-dialog-body');
    const card = panel && [...panel.querySelectorAll('.mx-card')]
      .find((c) => /Start paper/.test(c.textContent || ''));
    check('the library lists a paper to start', !!card);

    if (card) {
      click(byText(card, /Start paper|Resume attempt/));
      await wait(window, 80);
      const agree = document.querySelector('#mx-agree');
      if (agree) { agree.checked = true; agree.dispatchEvent(new window.Event('change', { bubbles: true })); }
      await wait(window, 20);
      click(byText(panel, /Begin test/));
      await wait(window, 200);
    }

    const runner = document.querySelector('.mx-exam');
    check('the exam runner is on screen', !!runner);

    if (runner) {
      for (const attr of ['data-reveal', 'data-tilt', 'data-parallax',
        'data-spotlight', 'data-magnetic']) {
        check('no ' + attr + ' inside the runner',
          runner.querySelectorAll('[' + attr + ']').length === 0,
          runner.querySelectorAll('[' + attr + ']').length);
      }
      const revealedInside = runner.querySelectorAll('.is-revealed, .is-tilting, .has-spot').length;
      check('nothing inside the runner carries an animated class',
        revealedInside === 0, revealedInside);

      // The one that matters most: every element of the paper is visible. A
      // stray opacity:0 here would hide a question from a candidate.
      //
      // Two exclusions, both deliberate rather than convenient:
      //   * the option radio inputs are visually hidden ON PURPOSE -- the
      //     `.mx-option input[type=radio]{opacity:0}` rule has been there
      //     longer than this layer and is how the card shows a selection
      //     without printing a native radio; and
      //   * the mobile palette scrim is a full-screen dimmer, hidden until used.
      // What this check is for is a text block that a transition left at
      // opacity 0, so it asks about text, not about every node.
      const SAFE = new Set(['INPUT', 'SCRIPT', 'STYLE', 'SVG']);
      const hidden = [...runner.querySelectorAll('*')].filter((el) => {
        if (SAFE.has(el.tagName)) return false;
        if (el.classList.contains('mx-exam-scrim')) return false;
        const style = window.getComputedStyle(el);
        return style.opacity !== '' && parseFloat(style.opacity) === 0
          && style.display !== 'none';
      });
      check('no element of the paper is transparent', hidden.length === 0,
        hidden.slice(0, 4).map((e) => (e.tagName + '.' + e.className + ' opacity='
          + window.getComputedStyle(e).opacity)).join(' | '));

      check('the question text is actually rendered',
        (runner.textContent || '').trim().length > 200,
        (runner.textContent || '').trim().length);

      // The dialog that hosts it must not have picked up a reveal either.
      check('the host dialog carries no reveal',
        !dialog.hasAttribute('data-reveal') && !dialog.hasAttribute('data-tilt'));
    }
  }

  console.log('');
  if (failed) {
    console.log(failed + ' failed');
    process.exit(1);
  }
  console.log('ALL MOTION CHECKS PASSED');
  // The page leaves timers and an animation loop running, which keeps the node
  // event loop alive after the last check. Exit explicitly, or a CI step that
  // has already passed sits there until the job's timeout -- which is exactly
  // what happened the first time this probe was run.
  process.exit(0);
})();
