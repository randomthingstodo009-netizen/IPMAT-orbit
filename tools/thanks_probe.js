/* The optional "say thanks" tip.

   Two things can go wrong here and only one of them is visible in a diff:

     1. The QR does not scan, or pays the wrong address. A wrong UPI ID is
        someone's money, so the picture is rasterised and read back with a real
        QR decoder (jsQR) and the decoded string is compared, field by field,
        against what src/config.js says.
     2. It stops being optional. The feature is allowed to be ignored forever:
        it must not gate anything, must not appear in front of a student, and
        must not record anything. So the probe also checks WHERE it appears —
        one quiet link in the footer and one line inside the signed-in profile,
        nowhere else — and that the page with it removed behaves identically.
*/

const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const ROOT = path.resolve(__dirname, '..');
const SOURCE = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');

let failed = 0;
function check(name, ok, detail) {
  if (ok) {
    console.log('  ok   ' + name);
  } else {
    failed += 1;
    console.log('  FAIL ' + name + (detail !== undefined ? '  [' + detail + ']' : ''));
  }
}

/* The UPI ID, read from the same config the page uses rather than copied here:
   a probe with a hard-coded address would keep passing after a typo. */
const configSrc = fs.readFileSync(path.join(ROOT, 'src/config.js'), 'utf8');
const upiMatch = /upiId:\s*'([^']*)'/.exec(configSrc);
const UPI = upiMatch ? upiMatch[1] : '';
const payeeMatch = /payeeName:\s*'([^']*)'/.exec(configSrc);
const PAYEE = payeeMatch ? payeeMatch[1] : 'Orbit';
const mobileMatch = /payeeMobile:\s*'([^']*)'/.exec(configSrc);
const MOBILE = mobileMatch ? mobileMatch[1] : '';

function boot({ signedIn = false } = {}) {
  let html = SOURCE;
  const s0 = html.indexOf('<script>var supabase=');
  const e0 = html.indexOf('</script>', s0) + '</script>'.length;
  if (s0 < 0) throw new Error('vendored client block not found');
  html = html.slice(0, s0) + `<script>
var supabase = { createClient: function () {
  var s = { access_token: 'tok', refresh_token: 'r',
    user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'granth' },
            app_metadata: { provider: 'email', providers: ['email'] } } };
  return { auth: new Proxy({}, { get: function (t, k) {
      if (k === 'getSession') return async () => ({ data: { session: ${signedIn ? 's' : 'null'} } });
      if (k === 'onAuthStateChange') return () => ({ data: { subscription: { unsubscribe: function () {} } } });
      if (k === 'getUser') return async () => ({ data: { user: s.user }, error: null });
      return async () => ({ data: {}, error: null });
    } }),
    from: function () { return { select: function () { return this; }, eq: function () { return this; },
      order: function () { return this; }, limit: function () { return this; },
      single: async () => ({ data: null, error: null }),
      maybeSingle: async () => ({ data: null, error: null }),
      insert: function () { return { select: function () { return this; }, single: async () => ({ data: { id: 'c1' }, error: null }), then: function (r) { return Promise.resolve({ error: null }).then(r); } }; },
      upsert: async () => ({ error: null }),
      then: function (r) { return Promise.resolve({ data: [], error: null }).then(r); } }; } };
} };
</script>` + html.slice(e0);

  return new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
      if (signedIn) {
        w.localStorage.setItem('sb-probe-auth-token', JSON.stringify({
          access_token: 'tok', refresh_token: 'r', token_type: 'bearer', expires_in: 3600,
          expires_at: Math.floor(Date.now() / 1000) + 3600,
          user: { id: 'u1', email: 'probe@example.test', user_metadata: { user_name: 'granth' },
                  app_metadata: { provider: 'email', providers: ['email'] } }
        }));
      }
    }
  });
}

/* Rasterise the SVG the page actually produced and read it with jsQR.

   Each dark module is its own square in the path, so the geometry comes from
   the SVG rather than from the encoder — if src/thanks.js drew the matrix
   wrongly, this decodes to the wrong string or to nothing at all. */
function decodeSvg(svg) {
  const jsQR = require('jsqr');
  const viewBox = /viewBox="0 0 (\d+) (\d+)"/.exec(svg.outerHTML);
  if (!viewBox) throw new Error('the QR has no viewBox');
  const count = Number(viewBox[1]);
  const CELL = 6;
  const QUIET = 4 * CELL;
  const side = count * CELL + QUIET * 2;
  const pixels = new Uint8ClampedArray(side * side * 4).fill(255);
  const dark = new Set();
  const d = svg.querySelector('path') ? svg.querySelector('path').getAttribute('d') : '';
  for (const m of d.matchAll(/M(\d+) (\d+)h1v1h-1z/g)) dark.add(m[1] + ',' + m[2]);
  if (!dark.size) throw new Error('the QR path has no modules');
  dark.forEach((key) => {
    const [mx, my] = key.split(',').map(Number);
    const x0 = QUIET + mx * CELL;
    const y0 = QUIET + my * CELL;
    for (let y = y0; y < y0 + CELL; y += 1) {
      for (let x = x0; x < x0 + CELL; x += 1) {
        const i = (y * side + x) * 4;
        if (i >= 0 && i < pixels.length) { pixels[i] = 0; pixels[i + 1] = 0; pixels[i + 2] = 0; }
      }
    }
  });
  const result = jsQR(pixels, side, side);
  return { payload: result ? result.data : null, modules: count, dark: dark.size };
}

function isVisible(w, el) {
  if (!el) return false;
  let cur = el;
  while (cur) {
    if (cur.hidden) return false;
    if (cur.getAttribute && cur.getAttribute('aria-hidden') === 'true') return false;
    if (cur.style && cur.style.display === 'none') return false;
    cur = cur.parentElement;
  }
  return true;
}

async function main() {
  console.log('thanks / UPI tip probe');

  /* ---- 1. It is configured, and reads from config ----------------------- */
  check('an optional UPI ID is configured in src/config.js', /.+@.+/.test(UPI), UPI || 'empty');
  check('the page carries the configured UPI ID', SOURCE.includes(UPI), UPI);

  const dom = boot();
  const w = dom.window;
  const d = w.document;
  await sleep(500);

  /* ---- 2. It appears in exactly the two agreed places ------------------- */
  const openers = d.querySelectorAll('[data-thanks-open]');
  const footerLink = d.querySelector('.footer-legal [data-thanks-open]');
  const profileBlock = d.querySelector('#profile-thanks');
  check('the footer offers a quiet "Say thanks" link', !!footerLink && /say thanks/i.test(footerLink.textContent));
  check('the signed-in profile offers it too', !!profileBlock && !!profileBlock.querySelector('[data-thanks-open]'));
  check('there are no other entry points', openers.length === 2, openers.length + ' found');
  check('nothing was added to the header', !d.querySelector('.site-header [data-thanks-open]'));
  check('the hero and study cards are untouched',
    !d.querySelector('.hero [data-thanks-open]') && !d.querySelector('.study-grid [data-thanks-open]'));
  check('the profile copy says it is optional', /optional/i.test(profileBlock.textContent),
    profileBlock.textContent.trim().slice(0, 80));
  check('the profile copy promises the site stays free', /free/i.test(profileBlock.textContent));
  check('the profile thanks the student for the materials and resources',
    /thank/i.test(profileBlock.textContent) && /material|resource/i.test(profileBlock.textContent));
  check('the message the student sees is not the same sentence twice',
    (profileBlock.textContent.match(/free/gi) || []).length <= 2);

  /* ---- 3. Nothing is requested until the student asks ------------------ */
  const dialog = d.querySelector('#thanks-dialog');
  check('the dialog exists but is closed on arrival', !!dialog && dialog.open !== true);
  check('no QR is built in the dialog before it is needed', !d.querySelector('#thanks-body .thanks-qr'));

  /* ---- 4. Opening it builds a code that really scans ------------------- */
  footerLink.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await sleep(300);
  check('clicking the footer link opens it', dialog.open === true);

  const svg = d.querySelector('#thanks-body .thanks-qr');
  check('a QR code is drawn', !!svg);
  check('the QR is an inline SVG with an accessible name',
    !!svg && svg.getAttribute('role') === 'img' && /optional/i.test(svg.getAttribute('aria-label') || ''));
  check('the QR is drawn dark on white, not in the theme colour',
    !!svg && svg.querySelector('path').getAttribute('fill') === '#111111'
      && svg.querySelector('rect').getAttribute('fill') === '#ffffff');

  let decoded = null;
  try {
    decoded = decodeSvg(svg);
  } catch (err) {
    check('the QR could be rasterised', false, err.message);
  }
  if (decoded) {
    check('a real QR decoder reads a UPI link back', /^upi:\/\/pay\?/.test(decoded.payload || ''),
      String(decoded.payload));
    const params = new URLSearchParams((decoded.payload || '').split('?')[1] || '');
    check('the decoded link pays the configured UPI ID', params.get('pa') === UPI,
      params.get('pa') + ' vs ' + UPI);
    check('the decoded link names the payee', params.get('pn') === PAYEE, params.get('pn'));
    check('the decoded link is in rupees', params.get('cu') === 'INR', params.get('cu'));
    /* The whole point of "optional": a fixed amount turns a thank-you into a
       price list, so there must be no amount in the link at all. */
    check('the decoded link sets no amount', !params.has('am'), params.get('am') || 'none');
    /* The @ in name@bank is part of the handle. Percent-encoded to %40, some
       UPI apps fail to resolve it, so the raw form is asserted, not just the
       decoded value. */
    check('the decoded link carries the UPI ID with a raw @, not %40',
      (decoded.payload || '').includes('pa=' + UPI) && !(decoded.payload || '').includes('%40'),
      (decoded.payload || '').split('&')[0]);
    check('the QR has enough modules to be a real code', decoded.modules >= 21 && decoded.modules <= 57,
      decoded.modules + ' modules');
  }

  /* ---- 5. The dialog says, in words, that nothing is owed -------------- */
  const dialogText = dialog.textContent;
  check('the dialog says it is optional', /optional/i.test(dialogText));
  check('the dialog says it is not required to use Orbit', /not required|no obligation|nothing is owed/i.test(dialogText));
  check('the dialog tells the student not to send what they would miss',
    /do not send|would miss/i.test(dialogText));
  check('the dialog states that nothing is recorded', /not .*recorded|nothing .*recorded/i.test(dialogText));
  check('a way out is offered in plain words', /no thanks/i.test(dialogText));
  check('the UPI ID is printed so it can be paid without the camera',
    (d.querySelector('#thanks-body .thanks-id') || {}).textContent === UPI);
  check('a copy control is offered', !!d.querySelector('#thanks-body .thanks-copy'));

  /* ---- 5a. The payment route that gets past the risk warning ---------- */
  /* Paytm shows "this payment may fail as per UPI Risk Policy" when a link
     opens a payment to a personal UPI ID. The two ways past it are the ones it
     names: scan the code, or pay by mobile number. A student who sees the
     warning must find both, in words, without leaving the dialog. */
  const warn = d.querySelector('#thanks-body .thanks-warn');
  check('the dialog explains the risk-policy warning instead of leaving it a dead end', !!warn,
    warn ? '' : 'no .thanks-warn');
  if (warn) {
    const warnText = warn.textContent;
    check('it names the warning the student will actually see',
      /may fail|risk policy/i.test(warnText), warnText.slice(0, 80));
    check('it says nothing has gone wrong or been charged',
      /nothing has gone wrong|not an error/i.test(warnText));
    check('it gives scanning as the first way through', /scan/i.test(warnText));
    check('it gives the mobile number as the second way through',
      /mobile number/i.test(warnText));
    check('it names the apps it works in',
      /gpay|phonepe|paytm/i.test(warnText));
  }
  // `document.textContent` is null in jsdom; read the body.
  const dialogBodyText = d.body.textContent;
  check('scanning is presented as the main route, not the link',
    /step 1 · scan this with any upi app/i.test(dialogBodyText),
    (dialogBodyText.match(/step 1[^.]{0,40}/i) || ['not found'])[0]);

  /* The mobile number, in the dialog and readable. */
  check('a payee mobile number is configured', /\d{10}/.test(MOBILE.replace(/\D/g, '')), MOBILE || 'empty');
  const shownNumber = d.querySelector('#thanks-body .thanks-mobile-row code');
  check('the mobile number is printed so it can be typed into a UPI app',
    !!shownNumber && shownNumber.textContent.trim() === MOBILE,
    shownNumber ? shownNumber.textContent : 'missing');
  check('the number can be copied as digits only',
    !!d.querySelector('#thanks-body .thanks-mobile-row .thanks-copy'));

  /* Step 2: confirming closes the loop with a thank-you, not another ask. */
  const doneBtn = d.querySelector('#thanks-body .thanks-done-btn');
  check('the student can say the payment went through', !!doneBtn);
  if (doneBtn) {
    doneBtn.dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    await sleep(150);
    const doneBox = d.querySelector('#thanks-body .thanks-done');
    check('confirming thanks them instead of asking again',
      !!doneBox && /thank you/i.test(doneBox.textContent), (doneBox || {}).textContent);
    check('it is remembered on this device only',
      w.localStorage.getItem('orbit.thanksDone') === '1',
      w.localStorage.getItem('orbit.thanksDone'));
    check('nothing about the payment is written to the account',
      !/insert|upsert/.test(fs.readFileSync(path.join(ROOT, 'src', 'thanks.js'), 'utf8')));
  }

  /* ---- 5b. The profile card leads the panel and shows the code itself -- */
  const signed = boot({ signedIn: true });
  const sw = signed.window;
  const sd = sw.document;
  await sleep(600);
  sw.ORBIT_ACCOUNTS.showAuth();
  await sleep(150);
  const panel = sd.querySelector('#auth-signedin');
  const card = sd.querySelector('#profile-thanks');
  check('the thanks card is inside the signed-in profile', !!card && !!panel && panel.contains(card));
  /* "Make it on top so a student can easily see it" — so it must precede the
     stats, the streak and What's new, not follow them. */
  const cardComesFirst = card && sd.querySelector('#auth-signedin-name').compareDocumentPosition(card)
    & sw.Node.DOCUMENT_POSITION_FOLLOWING;
  check('the card sits at the top of the panel, above the stats', !!cardComesFirst);
  const whatsNew = sd.querySelector('#profile-whatsnew');
  const precedes = (a, b) => !!(a && b && (a.compareDocumentPosition(b) & sw.Node.DOCUMENT_POSITION_FOLLOWING));
  check('it comes before What’s new as well', precedes(card, whatsNew));
  check('the stats are still reachable below the card', precedes(card, sd.querySelector('#profile-stats')));

  const cardQr = sd.querySelector('#profile-thanks-qr .thanks-qr');
  check('the profile card shows the QR itself, with no click needed', !!cardQr);
  check('the card QR has a size that is actually visible',
    !!cardQr && /11\.5rem|12\.5rem/.test(
      (SOURCE.match(/\.profile-thanks-qr \.thanks-qr \{[^}]*\}/) || [''])[0]),
    (SOURCE.match(/\.profile-thanks-qr \.thanks-qr \{[^}]*\}/) || [''])[0]);
  check('the card prints the UPI ID in full', /@/.test(
    (sd.querySelector('#profile-thanks [data-thanks-vpa]') || {}).textContent || ''));
  check('the card offers a copy button', !!sd.querySelector('#profile-thanks-copy'));

  /* The code shown in the profile must be the same, scannable code — not a
     decorative image that happens to look like one. */
  let cardDecoded = null;
  try { cardDecoded = decodeSvg(cardQr); } catch (err) { check('the card QR rasterised', false, err.message); }
  if (cardDecoded) {
    const params = new URLSearchParams((cardDecoded.payload || '').split('?')[1] || '');
    check('the code in the profile scans to the right UPI ID', params.get('pa') === UPI,
      String(cardDecoded.payload));
    check('the code in the profile also sets no amount', !params.has('am'));
  }

  /* ---- 6. It closes cleanly ------------------------------------------- */
  d.querySelector('#thanks-close').dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
  await sleep(100);
  check('the "no thanks" button closes it', dialog.open !== true);

  /* ---- 7. The profile entry point works, and is only in the profile ---- */
  // Same signed-in page as above; the account dialog is already open.
  const profileBtn = panel ? panel.querySelector('[data-thanks-open]') : null;
  check('the signed-in profile has the entry point', !!profileBtn);
  check('the account dialog is open with the profile visible',
    sd.querySelector('#auth-dialog').open === true && !!panel && !panel.hidden);
  check('the profile entry point is reachable while signed in', !!profileBtn && isVisible(sw, profileBtn));
  if (profileBtn) {
    profileBtn.dispatchEvent(new sw.MouseEvent('click', { bubbles: true }));
    await sleep(300);
    check('opening it from the profile swaps the sign-in panel for the code',
      sd.querySelector('#thanks-dialog').open === true && sd.querySelector('#auth-dialog').open !== true);
    check('the profile path shows the same code', !!sd.querySelector('#thanks-body .thanks-qr'));
    check('the dialog copy decodes to the same address',
      (() => {
        try { return decodeSvg(sd.querySelector('#thanks-body .thanks-qr')).payload === (cardDecoded || {}).payload; }
        catch (e) { return false; }
      })());
    check('closing the dialog leaves the card’s code in place',
      (() => {
        sd.querySelector('#thanks-close').dispatchEvent(new sw.MouseEvent('click', { bubbles: true }));
        return !!sd.querySelector('#profile-thanks-qr .thanks-qr');
      })());
  }

  /* ---- 8. Without a UPI ID the feature disappears entirely ------------- */
  const stripped = SOURCE.replace(/upiId:\s*'[^']*'/, "upiId: ''");
  const bare = new JSDOM(stripped, {
    runScripts: 'dangerously', pretendToBeVisual: true, url: 'https://orbit.test/',
    beforeParse(w) {
      w.HTMLMediaElement.prototype.play = () => Promise.resolve();
      w.speechSynthesis = { getVoices: () => [], speak() {}, cancel() {} };
      w.SpeechSynthesisUtterance = function () {};
      w.HTMLDialogElement.prototype.showModal = function () { this.open = true; };
      w.HTMLDialogElement.prototype.close = function () { this.open = false; };
      w.scrollTo = () => {};
      w.fetch = async () => ({ ok: true, status: 200, json: async () => ({}), text: async () => '' });
    }
  });
  await sleep(600);
  const bd = bare.window.document;
  check('with no UPI ID, the footer link is removed', !bd.querySelector('[data-thanks-open]'));
  check('with no UPI ID, the dialog is removed', !bd.querySelector('#thanks-dialog'));
  check('with no UPI ID, the rest of the page still loads',
    !!bd.querySelector('#study-paths') && !!bd.querySelector('.site-footer'));

  console.log('');
  if (failed) {
    console.log(failed + ' check(s) failed');
    process.exit(1);
  }
  console.log('ALL THANKS CHECKS PASSED');
  w.close();
  sw.close();
  bare.window.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
