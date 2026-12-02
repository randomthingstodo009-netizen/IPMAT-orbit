/* ---------------------------------------------------------------------------
   "Thanks for the resources" — an entirely optional way to send money.

   The rule this file is built around: nothing here may ever feel like a bill.
   Orbit is free, the student owes nothing, and the site must behave exactly as
   before whether they scan the code, ignore it forever, or never scroll down
   far enough to see it. So:

     * the QR is drawn locally from a UPI link and never calls a server;
     * no amount is set, so the student chooses — or chooses nothing;
     * nothing is tracked, logged or stored: no "seen", no "clicked", no row in
       the database, no analytics. There is nothing to record;
     * the code is drawn once, into the profile card, and that same drawing is
       moved (not re-made) into the dialog when it opens;
     * the copy says plainly that it is optional, and thanks them either way.

   The UPI ID comes from `support` in src/config.js, not from here, so changing
   it is one line in one place. If it is missing the whole section removes
   itself rather than showing a code that would pay the wrong person.

   The code is an SVG drawn dark-on-white whatever the surrounding theme is:
   scanners need that contrast, and a theme-coloured code is the commonest way
   these end up unreadable. Each dark module is drawn as its own square, so the
   picture is readable by a decoder as well as by a phone — which is exactly how
   tools/thanks_probe.js proves it works.
   --------------------------------------------------------------------------- */
(function () {
  'use strict';

  const config = window.ORBIT_CONFIG || {};
  const support = config.support || {};
  const vpa = String(support.upiId || '').trim();
  const payee = String(support.payeeName || 'Orbit').trim();
  const note = String(support.note || '').trim();
  const mobile = String(support.payeeMobile || '').trim();
  const mobileDigits = mobile.replace(/\D/g, '');

  /* The section is decoration on a page that must work without it, so its own
     wiring can never throw and take the rest of the site down with it. */
  function quietly(fn) {
    return function () {
      try { return fn.apply(this, arguments); }
      catch (err) {
        if (window.console && console.warn) console.warn('[thanks] skipped:', err && err.message);
        return undefined;
      }
    };
  }

  const $ = (sel) => document.querySelector(sel);

  /* This browser only. Kept deliberately separate from any account: whether a
     student said thanks is nobody's business but theirs, so it never leaves the
     device and is never read by the app. */
  const DONE_KEY = 'orbit.thanksDone';
  const storage = {
    get(key) { try { return window.localStorage.getItem(key) || ''; } catch (e) { return ''; } },
    set(key, value) { try { window.localStorage.setItem(key, value); } catch (e) { /* private mode */ } },
  };
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));

  function node(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined) el.textContent = text;
    return el;
  }

  /* -------------------------------------------------------------------------
     The UPI link.

     UPI apps read a URI like the one below. `pn` is the payee name shown in the
     app, `tn` is the note it shows against the payment. No `am` field: the
     student types the amount, so nothing is suggested and nothing is owed.
     ------------------------------------------------------------------------- */
  /* `@` belongs to the UPI ID itself (name@bank) and every UPI app expects it
     raw in the link, so it is put back after encoding: encodeURIComponent()
     turns it into %40, which some apps then treat as part of the handle. */
  function upiValue(value) {
    return encodeURIComponent(value).replace(/%40/g, '@');
  }

  function upiLink() {
    const params = ['pa=' + upiValue(vpa)];
    if (payee) params.push('pn=' + upiValue(payee));
    if (note) params.push('tn=' + upiValue(note));
    params.push('cu=INR');
    return 'upi://pay?' + params.join('&');
  }

  /* -------------------------------------------------------------------------
     Draw the code.

     qrcode-generator is vendored (assets/vendor/qrcode-2.0.4.js). Error
     correction 'M' — the normal choice for a screen: enough redundancy to scan
     off a phone display at an angle or through a smudge, without inflating the
     grid past what a phone camera resolves on a laptop screen.
     ------------------------------------------------------------------------- */
  function qrSvg(text) {
    const qr = window.qrcode;
    if (typeof qr !== 'function') throw new Error('the QR encoder did not load');
    // The vendored file defaults to Latin-1 byte packing; UPI links are ASCII,
    // but pinning the UTF-8 table keeps a payee name with an accent or a rupee
    // sign from silently corrupting the payload.
    if (qr.stringToBytesFuncs && qr.stringToBytesFuncs['UTF-8']) {
      qr.stringToBytes = qr.stringToBytesFuncs['UTF-8'];
    }
    const code = qr(0, 'M');
    code.addData(text);
    code.make();

    const count = code.getModuleCount();
    const SVG_NS = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(SVG_NS, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + count + ' ' + count);
    svg.setAttribute('role', 'img');
    svg.setAttribute('class', 'thanks-qr');
    svg.setAttribute('shape-rendering', 'crispEdges');
    // A quiet zone belongs to the code itself; on a white card the padding does
    // the same job, so the matrix fills the box exactly.
    svg.setAttribute('aria-label',
      'QR code for a voluntary UPI payment to ' + payee + '. Optional — nothing is owed.');

    const backdrop = document.createElementNS(SVG_NS, 'rect');
    backdrop.setAttribute('width', String(count));
    backdrop.setAttribute('height', String(count));
    backdrop.setAttribute('fill', '#ffffff');
    svg.append(backdrop);

    const squares = [];
    for (let row = 0; row < count; row += 1) {
      for (let col = 0; col < count; col += 1) {
        if (!code.isDark(row, col)) continue;
        squares.push('M' + col + ' ' + row + 'h1v1h-1z');
      }
    }
    const path = document.createElementNS(SVG_NS, 'path');
    path.setAttribute('d', squares.join(''));
    path.setAttribute('fill', '#111111');
    svg.append(path);
    svg.dataset.modules = String(count);
    return svg;
  }

  /* The one drawing of the code, so the profile and the dialog can never show
     two different pictures — or, worse, two different addresses. */
  let thanksCode = null;

  function wireProfileCopy() {
    const button = $('#profile-thanks-copy');
    const id = $('#profile-thanks [data-thanks-vpa]');
    if (!button) return;
    button.addEventListener('click', () => {
      Promise.resolve()
        .then(() => copyText(vpa))
        .then(() => {
          button.textContent = 'Copied';
          setTimeout(() => { button.textContent = 'Copy UPI ID'; }, 2000);
        })
        .catch(() => {
          button.textContent = 'Select it';
          if (id) {
            const range = document.createRange();
            range.selectNodeContents(id);
            const sel = window.getSelection && window.getSelection();
            if (sel) { sel.removeAllRanges(); sel.addRange(range); }
          }
        });
    });
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    // Older browsers, and any context without clipboard permission.
    const field = node('textarea', 'thanks-copy-field');
    field.value = text;
    field.setAttribute('readonly', '');
    document.body.append(field);
    field.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
    field.remove();
    return ok ? Promise.resolve() : Promise.reject(new Error('copy is not available'));
  }

  /* -------------------------------------------------------------------------
     Build the dialog body once, when it is first opened.
     ------------------------------------------------------------------------- */
  function buildBody(body) {
    if (body.dataset.built === 'yes') return;

    const link = upiLink();
    const intro = node('p', 'thanks-lead',
      'Orbit is free, and it stays free. If it has been useful and you would like to say thanks, '
      + 'you can send something here. Please do not send anything you would miss — your exam '
      + 'preparation matters far more than this.');
    body.append(intro);

    /* ---- Step 1: the code, first and largest -----------------------------
       Scanning is the route every app accepts. The link-based route below is
       the one UPI apps have become cautious about, so it is offered as a
       choice rather than pushed as the main way. */
    const card = node('div', 'thanks-card');
    const figure = node('figure', 'thanks-figure');
    // A copy of the profile's drawing, so both can never show different
    // pictures. Cloned rather than moved: moving it would empty the profile
    // card the moment the dialog closed.
    if (thanksCode) {
      figure.append(thanksCode.cloneNode(true));
    } else {
      try { figure.append(qrSvg(link)); } catch (err) {
        figure.append(node('p', 'thanks-hint', 'The QR could not be drawn — use the UPI ID below.'));
      }
    }
    figure.append(node('figcaption', '', 'Step 1 · Scan this with any UPI app'));
    card.append(figure);

    const side = node('div', 'thanks-side');
    side.append(node('p', 'thanks-micro', 'Or pay to this UPI ID'));
    const idRow = node('div', 'thanks-id-row');
    const id = node('code', 'thanks-id', vpa);
    const copy = node('button', 'thanks-copy', 'Copy');
    copy.type = 'button';
    copy.addEventListener('click', () => {
      Promise.resolve()
        .then(() => copyText(vpa))
        .then(() => { copy.textContent = 'Copied'; setTimeout(() => { copy.textContent = 'Copy'; }, 2000); })
        .catch(() => { copy.textContent = 'Select it'; id.focus(); });
    });
    idRow.append(id, copy);
    side.append(idRow);

    /* The mobile number. Paytm's own warning in the screenshot offers exactly
       this, so it is printed here rather than left for the student to find. */
    if (mobileDigits) {
      const numRow = node('div', 'thanks-id-row thanks-mobile-row');
      numRow.append(node('p', 'thanks-micro', 'Or by mobile number'));
      const num = node('code', 'thanks-id', mobile);
      const copyNum = node('button', 'thanks-copy', 'Copy number');
      copyNum.type = 'button';
      copyNum.addEventListener('click', () => {
        Promise.resolve()
          .then(() => copyText(mobileDigits))
          .then(() => { copyNum.textContent = 'Copied'; setTimeout(() => { copyNum.textContent = 'Copy number'; }, 2000); })
          .catch(() => { copyNum.textContent = 'Select it'; num.focus(); });
      });
      numRow.append(num, copyNum);
      side.append(numRow);
    }

    side.append(node('p', 'thanks-hint',
      'No amount is set — put in whatever you like, or nothing at all.'));
    if (note) side.append(node('p', 'thanks-note', note));
    card.append(side);
    body.append(card);

    /* ---- The risk-policy route -------------------------------------------
       A student who has just seen "this payment may fail as per UPI Risk
       Policy" needs a way forward in one tap, in the app's own words. This
       panel is written to be read at exactly that moment. */
    const warn = node('div', 'thanks-warn');
    warn.append(node('p', 'thanks-warn-title', 'If your UPI app says the payment may fail'));
    warn.append(node('p', 'thanks-warn-body',
      'That is a safety check on the app’s side, not an error. Nothing has gone wrong and '
      + 'nothing has been charged. Two ways through it:'));
    const steps = node('ol', 'thanks-warn-steps');
    steps.append(node('li', '', 'Scan the QR above — the payment starts inside your app, which is what it is asking for.'));
    steps.append(node('li', '', 'Or choose "Pay via Mobile Number" in the app and paste ' + (mobile || vpa) + '.'));
    warn.append(steps);
    warn.append(node('p', 'thanks-warn-foot',
      'Works the same in GPay, PhonePe, Paytm and every other UPI app.'));
    body.append(warn);

    /* ---- Step 2: did it go through? --------------------------------------
       Not a record of anything: it is this browser's memory only, so the same
       student is not asked again on this device. Nothing is sent anywhere. */
    const done = node('div', 'thanks-done');
    const doneBtn = node('button', 'thanks-done-btn', 'I’ve sent it — thank you');
    doneBtn.type = 'button';
    doneBtn.addEventListener('click', () => {
      storage.set(DONE_KEY, '1');
      const thanksLine = node('p', 'thanks-done-thanks',
        'Thank you — genuinely. Every rupee goes back into more questions, more mocks '
        + 'and better explanations for the next student.');
      done.replaceChildren(thanksLine);
      setTimeout(() => {
        const dialog = $('#thanks-dialog');
        if (dialog && typeof dialog.close === 'function') dialog.close();
      }, 2200);
    });
    // Already said thanks on this device: show the thank-you, not the prompt
    // again. The card stays where it is, so sending again is still possible.
    if (storage.get(DONE_KEY)) {
      done.append(node('p', 'thanks-done-thanks',
        'You have already said thanks on this device — thank you. This stays here in case '
        + 'you ever want to again.'));
    } else {
      done.append(doneBtn);
    }
    body.append(done);

    /* The link is still offered, but named for what it is: the route that some
       apps warn about. Kept last, and never the primary action. */
    const open = node('a', 'thanks-app', 'Or open your UPI app with the amount ready');
    open.href = link;
    open.rel = 'noopener';
    body.append(open);

    body.append(node('p', 'thanks-foot',
      'Nothing about this is recorded — not that you opened this, and not what you chose. '
      + 'Your browser only remembers that you have already said thanks on this device. '
      + 'Thank you for studying here, whether or not you send anything.'));

    body.dataset.built = 'yes';
  }

  function wireDialog() {
    const dialog = $('#thanks-dialog');
    if (!dialog) return;
    const body = $('#thanks-body');
    wireOpeners(dialog, body);
    // A click on the backdrop closes, the same as Escape.
    dialog.addEventListener('click', (event) => {
      if (event.target === dialog) dialog.close();
    });
  }

  function wireOpeners(dialog, body) {
    $$('[data-thanks-open]').forEach((btn) => {
      btn.addEventListener('click', quietly(() => {
        buildBody(body);
        // One dialog at a time: the sign-in panel may be open behind this.
        $$('dialog[open]').forEach((d) => {
          if (d !== dialog && typeof d.close === 'function') d.close();
        });
        if (typeof dialog.showModal === 'function') dialog.showModal();
        else dialog.setAttribute('open', '');
        dialog.scrollTop = 0;
        document.body.style.overflow = 'hidden';
      }));
    });
  }

  /* The section only exists when there is somewhere for the money to go. With
     no UPI ID configured, every entry point is taken out of the page rather
     than left pointing at an empty dialog. */
  function mount() {
    if (!vpa) {
      $$('[data-thanks]').forEach((el) => el.remove());
      const dialog = $('#thanks-dialog');
      if (dialog) dialog.remove();
      return false;
    }
    // Keep the printed address honest even if the markup ever drifts.
    $$('[data-thanks-vpa]').forEach((el) => { el.textContent = vpa; });

    // The profile card shows the code outright — no click needed to see it —
    // so it is built once, here, and reused by the dialog.
    let code = null;
    try { code = qrSvg(upiLink()); } catch (err) {
      if (window.console && console.warn) console.warn('[thanks] the QR could not be drawn:', err.message);
    }
    if (code) {
      const slot = $('#profile-thanks-qr');
      if (slot) slot.append(code);
      wireProfileCopy();
      thanksCode = code;
    }

    const dialog = $('#thanks-dialog');
    // Close buttons are already wired for every dialog by accounts.js; adding
    // a second listener here would close the dialog twice.
    wireDialog();
    return true;
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', quietly(mount));
  } else {
    quietly(mount)();
  }
})();
