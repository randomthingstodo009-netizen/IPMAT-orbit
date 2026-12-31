/* ============================================================================
   Orbit — accounts UI, guest gating and the progress view.

   Loaded last so the rest of the app is already on the page. It reads
   window.ORBIT_AUTH (src/auth.js) and does three jobs:

     1. keeps the header button and the guest banner in sync with the session
     2. decides whether a guest may start another mock / practice set
     3. renders the progress panel and the legal pages

   No personal data is ever written into the DOM from an untrusted source:
   everything user-supplied goes through textContent, never innerHTML.
   ========================================================================== */
(() => {
  'use strict';

  const $ = (sel, root = typeof document !== 'undefined' ? document : null) => root ? root.querySelector(sel) : null;
  const $$ = (sel, root = typeof document !== 'undefined' ? document : null) => root ? [...root.querySelectorAll(sel)] : [];
  const auth = window.ORBIT_AUTH;
  const config = window.ORBIT_CONFIG || {};

  /* How many full papers the library holds, read from the library itself.
     This copy said "all 14 mocks" for a long time after the Mock shelf had 35,
     which is a promise a student can check in two clicks. A count that cannot
     be derived is a count that will be wrong. */
  function paperCount() {
    const data = window.ORBIT_MOCK_DATA;
    const papers = (data && data.papers) || [];
    return papers.length;
  }
  function mockCopy() {
    const n = paperCount();
    return n ? 'all ' + n + ' mocks' : 'every mock';
  }
  const legal = config.legal || {};

  if (!auth) return;

  function node(tag, className, text) {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (text !== undefined && text !== null) el.textContent = text;
    return el;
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

  function openDialog(dialog) {
    if (!dialog) return;
    $$('dialog[open]').forEach(d => {
      if (typeof d.close === 'function') d.close();
      else d.removeAttribute('open');
    });
    // showModal is missing on browsers without dialog support, and in any test
    // harness that does not stub it. Skipping the call would silently leave the
    // dialog closed; falling back to the attribute keeps it on screen, which is
    // the behaviour that matters. The prompt shown on arrival made this the
    // first thing to run on a page load, so it can no longer be assumed away.
    if (typeof dialog.showModal === 'function') {
      dialog.showModal();
    } else {
      dialog.setAttribute('open', '');
    }
    dialog.scrollTop = 0;
    document.body.style.overflow = 'hidden';
  }

  $$('dialog').forEach(dialog => {
    $$('.close-dialog', dialog).forEach(btn => btn.addEventListener('click', () => dialog.close()));
    dialog.addEventListener('close', () => {
      if (!$('dialog[open]')) document.body.style.overflow = '';
    });
  });

  let toastTimer;
  function toast(message) {
    const el = $('#toast');
    if (!el) return;
    el.textContent = message;
    el.classList.add('visible');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('visible'), 3600);
  }

  /* ---------------------------------------------------------------------
     Sign-in dialog
     --------------------------------------------------------------------- */

  function setNotice(text, isError) {
    const box = $('#auth-notice');
    if (!box) return;
    if (!text) { box.hidden = true; box.textContent = ''; return; }
    box.hidden = false;
    box.textContent = text;
    box.classList.toggle('error', !!isError);
  }

  /* A reset link is only useful when the password itself was refused. Offering
     it up front is noise: most people who mistype a password do not need a new
     one, they need to look at what they typed. */
  function offerReset() {
    const forgot = $('#auth-forgot');
    if (!forgot) return;
    const mode = $('#auth-mode');
    const signingIn = !mode || mode.dataset.mode !== 'signup';
    forgot.hidden = !signingIn;
  }
  function hideReset() {
    const forgot = $('#auth-forgot');
    if (forgot) forgot.hidden = true;
  }

  function renderAuthDialog() {
    const recovery = auth.isRecoveryPending();
    const signedIn = auth.isSignedIn();
    if (recovery) {
      settingPassword = false;
      showPasswordForm();
      return;
    }
    $('#auth-setform').hidden = true;
    // Every route that would sign the student in again, or start a second
    // account, is hidden once they are already signed in. Showing Google,
    // GitHub and an email form to someone who is signed in invites them to
    // create a second, empty account by mistake.
    ['#auth-providers', '#auth-divider', '#auth-email-form', '#auth-mode',
     '#auth-email-submit', '#auth-forgot', '#auth-hint'].forEach((sel) => {
      const node = $(sel);
      if (node) node.hidden = signedIn;
    });
    $('#auth-signedin').hidden = !signedIn;
    $('#auth-continue-guest').parentElement.hidden = signedIn;
    $('.auth-terms').hidden = signedIn;
    // The reset form must never sit on screen at the same time as the ordinary
    // sign-in form. That overlap is exactly what the two-forms screenshot was.
    const setForm = $('#auth-setform');
    if (setForm) setForm.hidden = true;
    setNotice('');

    if (signedIn) {
      const name = auth.displayName(auth.snapshot().session, auth.snapshot().profile);
      $('#auth-title').textContent = 'You’re signed in';
      $('#auth-sub').textContent = 'Your scores and accuracy are saved to this account.';
      $('#auth-signedin-name').textContent = 'Hi, ' + name + '.';
      const displayNameInput = $('#profile-display-name');
      if (displayNameInput && document.activeElement !== displayNameInput) {
        displayNameInput.value = String(auth.snapshot().profile?.display_name || name).slice(0, 32);
      }
      // Offer a password only while the account does not already have one, and
      // explain which methods currently work.
      const providers = auth.accountProviders();
      const emailAlready = providers.includes('email');
      const label = providers.filter(p => p !== 'email')
        .map(p => (p === 'github' ? 'GitHub' : p === 'google' ? 'Google' : p))
        .join(' and ');
      renderProfileSummary();
      $('#auth-set-password').hidden = emailAlready;
      $('#auth-password-note').hidden = emailAlready;
      if (!emailAlready) {
        $('#auth-password-note').textContent = label
          ? 'You sign in with ' + label + '. Add a password and you can use either method.'
          : 'Add a password so you can sign in without the provider.';
      }
      return;
    }

    $('#auth-title').textContent = 'Save your progress';
    $('#auth-sub').textContent = 'Create a free account and your scores, accuracy and improvement stay with you on every device.';

    const providers = $$('.auth-provider');
    providers.forEach(btn => { btn.disabled = false; });
    $('#auth-email-submit').disabled = false;

    /* Mark any provider this browser has already proved is switched off. The
       button stays visible (the design asked for all of them) but stops
       pretending it can start a sign-in. */
    providers.forEach(btn => {
      const status = auth.providerStatus(btn.dataset.provider);
      const label = btn.querySelector('span:last-child');
      btn.classList.toggle('is-unavailable', !!(status && status.available === false));
      if (status && status.available === false && label) {
        btn.title = status.error;
        btn.setAttribute('aria-describedby', 'auth-notice');
      }
    });

    if (!auth.configured) {
      setNotice(
        'Accounts aren’t switched on in this build, so sign-in is unavailable. ' +
        'This copy keeps everything on your own device, and nothing needs an account to work.',
        false
      );
      providers.forEach(btn => { btn.disabled = true; });
      $('#auth-email-submit').disabled = true;
      $('#auth-mode').hidden = true;
      $('#auth-password').disabled = true;
      $('#auth-password-confirm').disabled = true;
    } else {
      $('#auth-mode').hidden = false;
      $('#auth-password').disabled = false;
      $('#auth-password-confirm').disabled = false;
      applyAuthMode(authMode);
    }
  }

  function showAuth() {
    renderAuthDialog();
    openDialog($('#auth-dialog'));
  }

  const providerName = {
    google: 'Google', github: 'GitHub', facebook: 'Facebook',
  };

  $$('[data-provider]').forEach(btn => {
    btn.addEventListener('click', async () => {
      const provider = btn.dataset.provider;
      const name = providerName[provider] || provider;
      const known = auth.providerStatus(provider);
      if (known && known.available === false) {
        setNotice(name + ' sign-in is not available. ' + known.error, true);
        return;
      }
      btn.disabled = true;
      setNotice('Opening ' + name + '…', false);
      const res = await auth.signInWithProvider(provider);
      if (!res.ok) {
        btn.disabled = false;
        setNotice('Could not sign in with ' + name + '. ' + (res.error || ''), true);
        if (res.unavailable) {
          btn.classList.add('is-unavailable');
          btn.title = res.error;
        }
      }
    });
  });

  /* ---------------------------------------------------------------------
     Email + password: sign in, create account, reset.

     The dialog has two modes and switches between them without a reload. Every
     field is checked on the client first so a student gets an answer instantly,
     and the server's own message is translated into something actionable when
     the client check passed but the request still failed.
     --------------------------------------------------------------------- */
  let authMode = 'signin';

  function setFieldError(id, message) {
    const el = $('#' + id);
    if (!el) return;
    el.textContent = message || '';
    el.hidden = !message;
  }

  function clearAuthErrors() {
    ['auth-email-error', 'auth-password-error', 'auth-confirm-error'].forEach(id => setFieldError(id, ''));
    setNotice('');
  }

  function applyAuthMode(mode) {
    authMode = mode;
    const modeNode = $('#auth-mode');
    if (modeNode) modeNode.dataset.mode = mode;
    const signup = mode === 'signup';
    const signinTab = $('#auth-mode-signin');
    const signupTab = $('#auth-mode-signup');
    signinTab.classList.toggle('is-active', !signup);
    signupTab.classList.toggle('is-active', signup);
    signinTab.setAttribute('aria-selected', String(!signup));
    signupTab.setAttribute('aria-selected', String(signup));
    $('#auth-confirm-wrap').hidden = !signup;
    $('#auth-email-submit').textContent = signup ? 'Create account' : 'Sign in';
    // Reset is offered only after a refusal, never as a standing link. Switching
    // mode is a fresh start, so it goes away again.
    $('#auth-forgot').hidden = true;
    const hint = $('#auth-hint');
    if (hint) hint.hidden = true;
    $('#auth-password').setAttribute('autocomplete', signup ? 'new-password' : 'current-password');
    clearAuthErrors();
    if (signup) $('#auth-sub').textContent = 'Create a free account and your scores, accuracy and improvement stay with you on every device.';
    else $('#auth-sub').textContent = 'Sign in to pick up your progress on any device.';
  }

  $('#auth-mode-signin').addEventListener('click', () => applyAuthMode('signin'));
  $('#auth-mode-signup').addEventListener('click', () => applyAuthMode('signup'));

  $('#auth-password-reveal').addEventListener('click', () => {
    const input = $('#auth-password');
    const showing = input.type === 'text';
    input.type = showing ? 'password' : 'text';
    $('#auth-password-reveal').textContent = showing ? 'Show' : 'Hide';
    $('#auth-password-reveal').setAttribute('aria-label', showing ? 'Show password' : 'Hide password');
    input.focus();
  });

  $('#auth-email-form').addEventListener('submit', async event => {
    event.preventDefault();
    await submitAuth();
  });

  async function submitAuth() {
    const submit = $('#auth-email-submit');
    const email = $('#auth-email').value;
    const password = $('#auth-password').value;
    const confirm = $('#auth-password-confirm').value;
    const signup = authMode === 'signup';

    clearAuthErrors();

    const emailError = auth.validateEmail(email);
    if (emailError) { setFieldError('auth-email-error', emailError); $('#auth-email').focus(); return; }

    const passwordError = auth.validatePassword(password, signup ? { withConfirm: confirm } : {});
    if (passwordError) {
      if (passwordError.includes('match')) { setFieldError('auth-confirm-error', passwordError); $('#auth-password-confirm').focus(); }
      else { setFieldError('auth-password-error', passwordError); $('#auth-password').focus(); }
      return;
    }

    submit.disabled = true;
    hideReset();
    const hint = $('#auth-hint');
    if (hint) hint.hidden = true;
    const label = submit.textContent;
    submit.textContent = signup ? 'Creating account…' : 'Signing in…';
    setNotice(signup ? 'Creating your account…' : 'Signing you in…', false);

    const res = signup
      ? await auth.signUpWithPassword(email, password)
      : await auth.signInWithPassword(email, password);

    submit.disabled = false;
    submit.textContent = label;

    if (!res.ok) {
      const message = res.error || 'Something went wrong. Please try again.';
      const rejectedPassword = res.raw && /invalid_credentials|invalid.*password|user not found/i.test(String(res.raw));
      if (rejectedPassword) {
        offerReset();
        if (signup) {
          // Signing up with an email that already exists is the exact path that
          // has produced empty second accounts. Say so, and point at sign-in.
          setNotice('An account already exists for this email. Switch to Sign in — '
            + 'creating a second one would start you with empty progress.', true);
          const hint = $('#auth-hint');
          if (hint) { hint.hidden = false; hint.textContent = 'Already have an account? Tap “Sign in” above.'; }
        }
      }
      if (res.field === 'email') setFieldError('auth-email-error', message);
      else if (res.field === 'password') setFieldError('auth-password-error', message);
      else setNotice(message, true);
      toast(message);
      return;
    }

    if (res.needsConfirmation) {
      setNotice('Account created. Check your inbox for the confirmation link, then sign in.', false);
      applyAuthMode('signin');
      toast('Account created — confirm your email to sign in.');
      return;
    }

    $('#auth-password').value = '';
    $('#auth-password-confirm').value = '';
    renderAuthDialog();
    toast(signup ? 'Account created. You’re signed in.' : 'Signed in. Your progress is saved.');
    // a signed-in student may now be allowed things a guest was blocked from
    // the header, banner and guest caps all read the new session
  }

  $('#auth-forgot').addEventListener('click', async () => {
    const email = $('#auth-email').value;
    const emailError = auth.validateEmail(email);
    if (emailError) { setFieldError('auth-email-error', emailError); $('#auth-email').focus(); return; }
    setNotice('Sending a reset link…', false);
    const res = await auth.sendPasswordReset(email);
    if (res.ok) {
      // Do not promise an email that cannot arrive: this project has no SMTP
      // configured, so Supabase's built-in sender is best effort and often
      // refuses. Saying so is more useful than a hopeful message that leads
      // to an empty inbox and another round of confusion.
      setNotice('If an account exists for that address, a reset link has been sent. '
        + 'If nothing arrives within a minute, email delivery is not set up on this project — '
        + 'use the same provider you signed up with, or ask for an admin reset.', false);
    } else {
      setNotice('Could not send the reset link. ' + (res.error || ''), true);
    }
  });

  /* ---------------------------------------------------------------------
     Returning from a reset link: ask for a new password.

     This is the only way to give a password to an account that was first
     created through Google or GitHub — Supabase will not add one any other
     way. It used to be a dead end: the link signed you in and asked for
     nothing.
     --------------------------------------------------------------------- */

  function showPasswordForm() {
    $('#auth-setform').hidden = false;
    $('#auth-email-form').hidden = true;
    $('#auth-mode').hidden = true;
    $('#auth-providers').hidden = true;
    $('#auth-divider').hidden = true;
    $('#auth-forgot').hidden = true;
    $('#auth-signedin').hidden = true;
    if (!settingPassword) {
      $('#auth-title').textContent = 'Choose a new password';
      $('#auth-sub').textContent = 'You’re verified. Pick a password and you can sign in with it from now on.';
    }
    setNotice('');
    const field = $('#auth-new-password');
    if (field) field.focus();
  }

  /* Setting a password while already signed in. Same form, but it must be
     reachable without a recovery email — this project has no SMTP, and an
     account created through Google or GitHub has no password at all. */
  let settingPassword = false;

  $('#auth-set-password').addEventListener('click', () => {
    settingPassword = true;
    showPasswordForm();
    $('#auth-title').textContent = 'Set a password';
    $('#auth-sub').textContent = 'Pick a password for this account. You can keep signing in with '
      + (auth.accountProviders().filter(p => p !== 'email').join(' or ') || 'your provider')
      + ' as well.';
    setNotice('');
  });

  $('#auth-new-reveal').addEventListener('click', () => {
    const input = $('#auth-new-password');
    const showing = input.type === 'text';
    input.type = showing ? 'password' : 'text';
    $('#auth-new-reveal').textContent = showing ? 'Show' : 'Hide';
  });

  $('#auth-setform').addEventListener('submit', async event => {
    event.preventDefault();
    const password = $('#auth-new-password').value;
    const confirm = $('#auth-new-confirm').value;
    const field = $('#auth-new-error');
    const confirmField = $('#auth-new-confirm-error');
    field.textContent = ''; confirmField.textContent = '';

    const problem = auth.validatePassword(password, { withConfirm: confirm });
    if (problem) {
      const target = problem.includes('match') ? confirmField : field;
      target.textContent = problem;
      (problem.includes('match') ? $('#auth-new-confirm') : $('#auth-new-password')).focus();
      return;
    }

    const submit = $('#auth-new-submit');
    submit.disabled = true;
    const label = submit.textContent;
    submit.textContent = 'Saving…';
    const res = await auth.updatePassword(password);
    submit.disabled = false;
    submit.textContent = label;

    if (!res.ok) {
      if (res.field === 'password') field.textContent = res.error;
      else setNotice(res.error || 'Could not save the password.', true);
      return;
    }
    $('#auth-new-password').value = '';
    $('#auth-new-confirm').value = '';
    $('#auth-setform').hidden = true;
    $('#auth-email-form').hidden = false;
    $('#auth-mode').hidden = false;
    $('#auth-providers').hidden = false;
    $('#auth-divider').hidden = false;
    $('#auth-new-error').textContent = '';
    $('#auth-new-confirm-error').textContent = '';
    settingPassword = false;
    toast('Password saved. You can sign in with it from now on.');
    renderAuthDialog();
  });

  $('#auth-signout').addEventListener('click', async () => {
    await auth.signOut();
    $('#auth-dialog').close();
    toast('Signed out. You’re browsing as a guest.');
  });

  const displayNameForm = $('#display-name-form');
  if (displayNameForm) {
    displayNameForm.addEventListener('submit', async event => {
      event.preventDefault();
      const input = $('#profile-display-name');
      const status = $('#display-name-status');
      const saveButton = $('#display-name-save');
      status.textContent = '';
      status.classList.remove('is-error', 'is-success');
      saveButton.disabled = true;
      const result = await auth.updateDisplayName(input.value);
      saveButton.disabled = false;
      if (!result.ok) {
        status.textContent = result.error;
        status.classList.add('is-error');
        return;
      }
      input.value = result.displayName;
      status.textContent = 'Name saved. The public leaderboard will show it on its next hourly refresh.';
      status.classList.add('is-success');
    });
    $('#profile-display-name').addEventListener('input', () => {
      const status = $('#display-name-status');
      status.textContent = '';
      status.classList.remove('is-error', 'is-success');
    });
  }

  $('#auth-view-progress').addEventListener('click', () => {
    $('#auth-dialog').close();
    showProgress();
  });

  $('#auth-continue-guest').addEventListener('click', () => {
    $('#auth-dialog').close();
    try { sessionStorage.setItem(GUEST_PROMPT_KEY, '1'); } catch {}
    // Say once, in passing, what a guest can and cannot do — so the gate later
    // is a reminder rather than a surprise.
    toast('Browsing as a guest. Looking around is open; sitting a paper needs an account.');
  });

  /* ---------------------------------------------------------------------
     Progress panel
     --------------------------------------------------------------------- */

  function fmtDate(ms) {
    if (!ms) return '';
    try {
      return new Date(ms).toLocaleDateString(undefined, { day: 'numeric', month: 'short' });
    } catch { return ''; }
  }

  function showProgress() {
    document.dispatchEvent(new CustomEvent('orbit:buddy-pose', { detail: { pose: 'encouraging' } }));
    const body = $('#progress-body');
    body.replaceChildren();
    const stats = auth.summary();
    const signedIn = auth.isSignedIn();

    $('#progress-title').textContent = signedIn ? 'Your progress' : 'Guest progress';
    $('#progress-subtitle').textContent = signedIn
      ? 'Every mock and practice set, saved to your account.'
      : 'Sign in to start recording progress.';

    if (!auth.attempts.length) {
      const empty = node('div', 'progress-empty');
      empty.append(node('strong', '', 'Nothing recorded yet.'));
      // A guest cannot finish anything, so do not tell them to. The empty
      // state is the natural place to explain what an account is for.
      empty.append(node('p', '', signedIn
        ? 'Finish a mock or a practice set and it will appear here.'
        : 'A guest can look around the whole site. Sign in and every mock and practice set you finish is recorded here and kept across devices.'));
      body.append(empty);
      if (!signedIn) {
        const cta = node('div', 'dialog-actions');
        const signInBtn = node('button', 'solid-button', 'Sign in to start');
        signInBtn.type = 'button';
        signInBtn.addEventListener('click', () => {
          $('#progress-dialog').close();
          showAuth();
        });
        cta.append(signInBtn);
        empty.append(cta);
      }
      openDialog($('#progress-dialog'));
      return;
    }

    const grid = node('div', 'progress-stats');
    const cells = [
      [stats.bestMock === null ? '—' : stats.bestMock + '%', 'Best mock'],
      [stats.accuracy === null ? '—' : stats.accuracy + '%', 'Avg accuracy'],
      [String(stats.attempts), 'Attempts']
    ];
    cells.forEach(([value, label]) => {
      const cell = node('div', 'progress-stat');
      cell.append(node('div', 'progress-stat-value', value), node('div', 'progress-stat-label', label));
      grid.append(cell);
    });
    body.append(grid);

    if (stats.trend !== null) {
      const trend = node('div', 'progress-trend' + (stats.trend < 0 ? ' down' : ''));
      trend.append(icon(stats.trend < 0 ? 'close' : 'trend'));
      trend.append(document.createTextNode(
        stats.trend === 0
          ? 'Holding steady across your recent mocks.'
          : stats.trend > 0
            ? `Up ${stats.trend} points on your recent mocks. Keep going.`
            : `Down ${Math.abs(stats.trend)} points recently — worth a look at where the marks went.`
      ));
      body.append(trend);
    }

    const mockScores = auth.attempts.filter(a => a.kind === 'mock' && a.maxScore > 0).slice(0, 12).reverse();
    if (mockScores.length > 1) {
      const chart = node('div', 'progress-chart');
      const head = node('div', 'progress-chart-head');
      head.append(node('span', '', 'Mock score trend'), node('span', '', 'oldest → newest'));
      chart.append(head);
      const bars = node('div', 'progress-bars');
      const peak = Math.max(...mockScores.map(a => a.score / a.maxScore), 0.01);
      mockScores.forEach(a => {
        const pct = Math.round((a.score / a.maxScore) * 100);
        const bar = node('div', 'progress-bar');
        bar.style.height = Math.max(4, Math.round(((a.score / a.maxScore) / peak) * 100)) + '%';
        bar.title = `${a.title} — ${pct}%`;
        bars.append(bar);
      });
      chart.append(bars);
      body.append(chart);
    }

    const list = node('div', 'progress-list');
    auth.attempts.slice(0, 40).forEach(a => {
      const row = node('div', 'progress-row');
      const left = node('div');
      left.append(node('div', 'progress-row-title', a.title || (a.kind === 'mock' ? 'Mock paper' : 'Practice set')));
      const parts = [];
      if (a.kind === 'practice') parts.push('Practice');
      if (a.area) parts.push(a.area);
      parts.push(fmtDate(a.finishedAt));
      if (a.total) parts.push(a.correct + '/' + a.total + ' correct');
      left.append(node('div', 'progress-row-meta', parts.filter(Boolean).join(' · ')));
      const right = node('div', 'progress-row-score');
      if (a.kind === 'mock' && a.maxScore > 0) {
        right.append(document.createTextNode(Math.round((a.score / a.maxScore) * 100) + '%'));
        right.append(node('small', '', a.accuracy + '% acc'));
      } else {
        right.append(document.createTextNode(a.accuracy + '%'));
        right.append(node('small', '', 'accuracy'));
      }
      row.append(left, right);
      list.append(row);
    });
    body.append(list);

    if (!signedIn) {
      const locked = node('div', 'progress-locked');
      locked.append(node('strong', '', 'This is saved in this browser only. '));
      locked.append(document.createTextNode('Clearing your browser data erases it. A free account keeps every attempt, syncs across devices, and unlocks ' + mockCopy() + '.'));
      const cta = node('button', 'solid-button', 'Create a free account');
      cta.type = 'button';
      cta.addEventListener('click', () => { $('#progress-dialog').close(); showAuth(); });
      locked.append(cta);
      body.append(locked);
    }

    openDialog($('#progress-dialog'));
  }

  /* ---------------------------------------------------------------------
     Header + guest banner
     --------------------------------------------------------------------- */

  function paint() {
    const snap = auth.snapshot();
    const signedIn = auth.isSignedIn();
    const avatar = $('#account-avatar');
    const label = $('#account-label');
    const button = $('#account-button');
    // Async auth notifications can resolve after a test harness (or host page)
    // has torn down this UI. Ignore stale paints rather than dereferencing a
    // detached/missing account header.
    if (!avatar || !label || !button) return;

    if (signedIn) {
      const name = auth.displayName(snap.session, snap.profile);
      label.textContent = name;
      button.setAttribute('aria-label', 'Account: ' + name);
      avatar.classList.add('signed-in');
      avatar.replaceChildren();
      const url = auth.avatarUrl(snap.session);
      if (url && /^https:\/\//.test(url)) {
        const img = document.createElement('img');
        img.alt = '';
        img.referrerPolicy = 'no-referrer';
        img.src = url;
        img.addEventListener('error', () => {
          avatar.replaceChildren(document.createTextNode(auth.shortLabel(name)));
        });
        avatar.append(img);
      } else {
        avatar.textContent = auth.shortLabel(name);
      }
    } else {
      label.textContent = 'Sign in';
      button.setAttribute('aria-label', 'Sign in or create an account');
      avatar.classList.remove('signed-in');
      avatar.replaceChildren(icon('user'));
    }

    const banner = $('#guest-banner');
    // The banner is a gentle nudge, not a wall: once someone has dismissed it
    // for this visit we leave them alone.
    banner.hidden = signedIn || bannerDismissed;
  }

  let bannerDismissed = false;
  $('#guest-banner-cta').addEventListener('click', () => {
    bannerDismissed = true;
    $('#guest-banner').hidden = true;
    showAuth();
  });
  $('#account-button').addEventListener('click', () => {
    // Signed in: this opens the profile. Signed out: it opens the way in.
    showAuth();
  });

  /* ---------------------------------------------------------------------
     The sign-in window on arrival

     A signed-out visitor sees the sign-in window once when the page loads,
     and again each time they reload while still a guest — which is what
     "until they have signed in" means in practice, and it is harmless
     because the same window holds Continue as guest.

     It does NOT reopen during a visit: a guest who takes a wrong turn three
     screens deep gets a toast and the gate on the action they tried, not a
     modal thrown in front of what they were reading. Re-opening on demand
     would also fight showGate() while a prompt is already on screen.
     --------------------------------------------------------------------- */

  const GUEST_PROMPT_KEY = 'orbit.guest.promptSeen';

  function shouldPromptOnLoad() {
    if (!auth.snapshot().ready) return false;          // storage not read yet
    if (auth.isSignedIn()) return false;               // already has an account
    // A stored session that has not finished validating is NOT a signed-out
    // visitor. Opening the welcome window here put a sign-in form in front of a
    // returning student, and typing into it created a second, empty account.
    if (auth.hasStoredSession && auth.hasStoredSession()) return false;
    if (auth.isRecoveryPending()) return false;        // returning from a reset link
    try {
      // New session (new tab): show it again. Same tab, already asked: leave it.
      if (sessionStorage.getItem(GUEST_PROMPT_KEY)) return false;
      sessionStorage.setItem(GUEST_PROMPT_KEY, '1');
    } catch {
      // No sessionStorage (private mode, old browser): prompt, it is the default.
    }
    return true;
  }

  function promptGuestOnLoad() {
    const title = $('#auth-title');
    const sub = $('#auth-sub');
    const dialog = $('#auth-dialog');
    // Auth readiness can resolve after the host document has been torn down.
    if (!title || !sub || !dialog || !shouldPromptOnLoad()) return;
    title.textContent = 'Sign in to Orbit';
    sub.textContent = 'Signing in saves your progress, keeps your streak, and lets you carry on from any device. You can look around first if you like — some things need an account before they start.';
    openDialog(dialog);
  }

  auth.subscribe(paint);

  /* ---------------------------------------------------------------------
     Guest gating — used by app.js and mocks.js
     --------------------------------------------------------------------- */

  /* A guest may look at everything and start nothing. The prompt names the
     exact thing they reached for, so it reads as a reason rather than a wall. */
  const GATE_COPY = {
    mock: {
      titleWith: 'Sign in to sit “%s”',
      title: 'Sign in to sit this mock',
      body: 'This is a full-length paper and every score is kept against an account, so we know whose it is. Signing in also unlocks ' + mockCopy() + ' and lets you compare attempts over time.'
    },
    practice: {
      titleWith: 'Sign in to start “%s”',
      title: 'Sign in to start this set',
      body: 'Answers are saved so you can pick up where you left off and see what you got wrong. A free account opens every practice set and keeps your accuracy across devices.'
    },
    daily: {
      titleWith: 'Sign in to start “%s”',
      title: 'Sign in to start this track',
      body: 'Daily VARC remembers the day you are on and how you did in each track. That record needs an account, so sign in to begin — your streak starts today and continues tomorrow.'
    }
  };

  function showGate(kind, reason, label) {
    const copy = GATE_COPY[kind] || GATE_COPY.practice;
    // Naming the thing they reached for is the difference between a reason and
    // a wall: "Sign in to sit Mock 03" answers the question they just asked.
    const shown = label ? copy.titleWith.replace('%s', label) : copy.title;
    $('#auth-title').textContent = shown;
    $('#auth-sub').textContent = copy.body;
    renderAuthDialog();
    // renderAuthDialog resets the copy, so set it again afterwards.
    $('#auth-title').textContent = shown;
    $('#auth-sub').textContent = copy.body;
    if (reason) setNotice(reason, false);
    openDialog($('#auth-dialog'));
  }

  /* Returns true when the attempt may go ahead. Signed-in users always may;
     a guest never may, and is told which thing they reached for. */
  function allowAttempt(kind, refId, label) {
    const verdict = auth.canStart(kind, refId);
    if (verdict.allowed) return true;
    showGate(kind === 'daily' ? 'daily' : kind, verdict.reason, label);
    return false;
  }

  /* ---------------------------------------------------------------------
     The profile

     What the account actually holds, shown when a signed-in student taps their
     avatar. Deliberately small: a streak, the numbers they care about, and what
     changed since they last looked. Anything more is a dashboard, and nobody
     opened this to read a dashboard.
     --------------------------------------------------------------------- */

  /* A day counts towards the streak if anything was finished on it. Days are
     compared as local calendar days, because "yesterday" means the student's
     yesterday, not UTC's. */
  function dayKey(value) {
    const d = value instanceof Date ? value : new Date(value);
    if (Number.isNaN(d.getTime())) return null;
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0')
      + '-' + String(d.getDate()).padStart(2, '0');
  }

  function streakFrom(dates) {
    const days = new Set(dates.filter(Boolean));
    if (!days.size) return { current: 0, best: 0 };

    const today = new Date();
    let cursor = new Date(today.getFullYear(), today.getMonth(), today.getDate());
    // A streak still counts if the last activity was yesterday: the day is not
    // over yet, so a student who has not opened the app this morning has not
    // broken anything.
    const yesterday = new Date(cursor);
    yesterday.setDate(yesterday.getDate() - 1);
    if (!days.has(dayKey(cursor))) {
      if (!days.has(dayKey(yesterday))) return { current: 0, best: longestRun(days) };
      cursor = yesterday;
    }
    let current = 0;
    while (days.has(dayKey(cursor))) {
      current += 1;
      cursor.setDate(cursor.getDate() - 1);
    }
    return { current, best: Math.max(current, longestRun(days)) };
  }

  function longestRun(days) {
    const sorted = Array.from(days).sort();
    let best = 0, run = 0, prev = null;
    sorted.forEach((key) => {
      if (prev) {
        const gap = (new Date(key) - new Date(prev)) / 86400000;
        run = gap === 1 ? run + 1 : 1;
      } else {
        run = 1;
      }
      best = Math.max(best, run);
      prev = key;
    });
    return best;
  }

  function studyDates() {
    const dates = [];
    auth.attempts.forEach((a) => dates.push(dayKey(a.finishedAt || a.createdAt)));
    const daily = auth.daily ? auth.daily.read() : null;
    if (daily && daily.days) {
      Object.keys(daily.days).forEach((day) => {
        const entry = daily.days[day];
        if (entry && typeof entry === 'object' && Object.keys(entry).length) {
          // Daily used to key its days to the calendar, so the date could be
          // derived as startedOn + (day - 1). It no longer does: a day advances
          // when the work is finished, so "day 3" might have been done in week
          // 4 and that arithmetic now invents dates that were never studied.
          // The modules record the real date (doneOn); read it, and fall back
          // to the old derivation only for records written before it existed.
          if (entry.doneOn) {
            const done = new Date(entry.doneOn + 'T00:00:00');
            if (!Number.isNaN(done.getTime())) dates.push(dayKey(done));
          } else if (daily.startedOn) {
            const start = new Date(daily.startedOn);
            if (!Number.isNaN(start.getTime())) {
              const d = new Date(start);
              d.setDate(d.getDate() + (Number(day) - 1));
              dates.push(dayKey(d));
            }
          }
        }
      });
    }
    return dates;
  }

  const WHATS_NEW_KEY = 'orbit.whatsNewSeen';
  const WHATS_NEW = [
    'QA Formula Key: 799 formulas, now inside Learn → QA, typeset with real fractions and radicals, with a worked example and an explanation beside each one — from the IPMAT basics to the CAT advanced tier.',
    'The AI tutor: ask anything from the Ask button, or from a question you got wrong. It writes maths the way a teacher does, so nothing arrives as code.',
    'Daily VARC now remembers the day you are on across devices.',
    'Your progress is saved to this account, so it follows you to any device.'
  ];

  function renderProfileSummary() {
    const stats = $('#profile-stats');
    if (!stats) return;
    const sum = auth.summary();
    const streak = streakFrom(studyDates());

    stats.replaceChildren();
    [
      [sum.attempts, sum.attempts === 1 ? 'paper finished' : 'papers finished'],
      [sum.mocks || 0, sum.mocks === 1 ? 'mock' : 'mocks'],
      [sum.accuracy === null || sum.accuracy === undefined ? '—' : sum.accuracy + '%', 'accuracy'],
      [sum.bestMock === null || sum.bestMock === undefined ? '—' : sum.bestMock + '%', 'best mock']
    ].forEach(([value, label]) => {
      const cell = node('div', 'profile-stat');
      cell.append(node('strong', '', String(value)), node('span', '', label));
      stats.append(cell);
    });

    const streakBox = $('#profile-streak');
    if (streakBox) {
      streakBox.replaceChildren();
      streakBox.hidden = false;
      const line = node('p', 'profile-streak-line');
      if (streak.current > 0) {
        line.append(node('strong', '', streak.current + (streak.current === 1 ? ' day' : ' days')));
        line.append(document.createTextNode(' in a row. Keep it going.'));
      } else {
        line.append(node('strong', '', 'No streak yet.'));
        line.append(document.createTextNode(' Finish one paper today and it starts.'));
      }
      streakBox.append(line);
      if (streak.best > streak.current) {
        streakBox.append(node('p', 'profile-streak-best', 'Best run: ' + streak.best + ' days'));
      }
    }

    const box = $('#profile-whatsnew');
    const list = $('#profile-whatsnew-list');
    if (!box || !list) return;
    let seen = '';
    try { seen = localStorage.getItem(WHATS_NEW_KEY) || ''; } catch {}
    list.replaceChildren();
    WHATS_NEW.forEach((item) => list.append(node('li', '', item)));
    box.hidden = false;
    if (seen !== String(WHATS_NEW.length)) {
      box.classList.add('is-new');
      const mark = node('button', 'profile-mark-read', 'Got it');
      mark.type = 'button';
      mark.addEventListener('click', () => {
        try { localStorage.setItem(WHATS_NEW_KEY, String(WHATS_NEW.length)); } catch {}
        box.classList.remove('is-new');
        mark.remove();
      });
      box.append(mark);
    }
  }

  /* ---------------------------------------------------------------------
     Tutor conversations

     The edge function answers; these four calls are the only writes, and they go
     straight to Postgres under Row Level Security. Keeping them here rather
     than in tutor.js means the tutor module never has to know how the database
     is reached, and a mis-wired function cannot write into someone else's
     conversation — the policy on the table decides.
     --------------------------------------------------------------------- */

  function tutorClient() {
    const db = auth.client ? auth.client() : null;
    return db;
  }

  async function tutorCreateChat(origin) {
    const db = tutorClient();
    if (!db) return null;
    const { data, error } = await db
      .from('tutor_chats')
      .insert({ user_id: auth.snapshot().session.user.id, origin: origin || 'tutor' })
      .select('id')
      .single();
    if (error) return null;
    return data.id;
  }

  async function tutorSaveTurn(chatId, question, answer) {
    const db = tutorClient();
    if (!db || !chatId) return false;
    const userId = auth.snapshot().session.user.id;
    const rows = [
      { chat_id: chatId, user_id: userId, role: 'user', content: String(question).slice(0, 12000) },
      { chat_id: chatId, user_id: userId, role: 'assistant', content: String(answer).slice(0, 12000) },
    ];
    const { error } = await db.from('tutor_messages').insert(rows);
    return !error;
  }

  async function tutorLoadChat(chatId) {
    const db = tutorClient();
    if (!db) return [];
    const { data, error } = await db
      .from('tutor_messages')
      .select('role,content,created_at')
      .eq('chat_id', chatId)
      .order('created_at', { ascending: true });
    if (error) return [];
    return data || [];
  }

  async function tutorListChats() {
    const db = tutorClient();
    if (!db) return [];
    const { data, error } = await db
      .from('tutor_chats')
      .select('id,title,updated_at')
      .order('updated_at', { ascending: false })
      .limit(40);
    if (error) return [];
    return data || [];
  }

  async function tutorDeleteChat(chatId) {
    const db = tutorClient();
    if (!db) return false;
    const { error } = await db.from('tutor_chats').delete().eq('id', chatId);
    return !error;
  }

  /* ---------------------------------------------------------------------
     Legal pages
     --------------------------------------------------------------------- */

  const LEGAL = {
    terms: {
      title: 'Terms of Use',
      sections: [
        ['Who we are', `${legal.productName || 'Orbit'} is a free study companion for IPMAT preparation. It is an independent project and is not affiliated with, endorsed by, or connected to any Indian Institute of Management or to the official IPMAT conducting body.`],
        ['Accounts, guest access, leaderboard and feedback', 'You may browse the whole site and read public feedback without an account. Starting a mock paper, a practice set or a daily track requires an account, because a score that cannot be saved is worse than no score. Accounts are free. The public leaderboard shows your Orbit display name and current 15-day season points, including restored Dec 23 points, but never your individual attempt records. You can change your display name in your account panel. Posting feedback requires an Orbit account and is limited to two notes per account. Orbit automatically uses your Orbit account display name; that name and your message will appear publicly as soon as you submit. Your email address is not displayed. Do not include private information. Orbit may remove abusive or unlawful submissions.'],
        ['Using the site', 'You may use Orbit for your own personal exam preparation. Please do not attempt to copy the question bank for commercial use, scrape the site at volume, interfere with other students’ accounts, or try to access data that is not yours.'],
        ['Your account', 'You are responsible for the sign-in method you choose (Google, GitHub, or an email and password) and for keeping access to that account secure. You may stop using the service and ask for your account to be deleted at any time.'],
        ['The AI tutor', 'The tutor is an AI, not a teacher. It can be wrong, and it may occasionally give an answer that looks confident and is not. Check anything important against your material and your teachers. Do not rely on it for exam-day decisions, and do not paste personal information about yourself or anyone else into it. Each student has a daily question allowance so the service stays available to everyone.'],
        ['Practice scores are not predictions', 'Questions and mock papers are written to mirror the style and difficulty of the real exam, but they are original material. Percentile equivalents and any score comparisons are indicative only and are not a forecast of your actual result.'],
        ['Availability', 'Orbit is provided as-is, free of charge, without warranty. Features may change, and the service may be unavailable while it is being updated.'],
        ['Changes to these terms', 'If these terms change materially we will note it on this page. Continuing to use the site after a change means you accept the updated terms.']
      ]
    },
    privacy: {
      title: 'Privacy Policy',
      short: 'What we store, where it lives, and how to get it removed.',
      sections: [
        ['The short version', 'Orbit stores your study progress, the minimum needed to sign you in, files you choose to upload, and any public feedback you choose to post. For signed-in accounts, Orbit also records coarse opens of named site sections, no more than once per section every 10 minutes, so the site operator can see account-level usage summaries. The authorized site administrator can see your account email, sign-in dates, existing progress summaries, section-open counts from the last 30 days, and tutor-use counts, but not your tutor questions or replies. The leaderboard publicly shows your display name and current 15-day season point total, including restored Dec 23 points, not your individual attempts. Feedback names and messages are also visible to everyone. There are no advertising trackers or third-party analytics scripts or cookies, and your data is never sold. Everything below is the detail behind that sentence.'],
        ['What is stored', 'Your account holds: the email address and account identifier your sign-in method provides, a display name and avatar link if your provider shares them, which sign-in methods you have linked (email, Google, GitHub), and when you last signed in. Your study records are the paper or practice set attempted, your score, how many were correct, the time taken, and when you finished. Daily VARC keeps a small record of the day you are on and your score in each track. When signed in, coarse section-open events record only one of these fixed section names (home, planner, study paths, learn, practice, mock, leaderboard, daily practice, tutor, resources, or feedback) and the time; repeat opens of the same section are limited to one per 10 minutes. No page URL, IP address, device identifier, or keystroke data is collected by this feature. If you post feedback, Orbit stores your account identifier privately to enforce the two-note limit, along with your message, your Orbit account display name at the time of posting, and the posting time. A salted hash of your network address is retained for rate-limiting; expired hashes are cleaned when new feedback is submitted. Orbit does not store the raw address in the rate-limit record.'],
        ['What is never asked for', 'No phone number, home address, date of birth, payment or card details, and no exam registration number or government identity number. Orbit has no advertising and does not sell data. Your answers are not used to train models.'],
        ['The optional thank-you', 'Orbit is free. The \u201csay thanks\u201d option is voluntary: it shows a UPI QR code drawn inside the page, and the payment happens entirely in your own UPI app between you and your bank. Orbit never handles, sees or stores the payment, and no record is kept of whether you opened that option or sent anything \u2014 there is no field for it anywhere. Choosing not to is not noticed, and nothing on the site depends on it.'],
        ['Why it is stored', 'Study records show you your own progress and carry it to another device when you sign in. Scores are used to draw your own history. Coarse section-open counts help the site operator understand which parts of Orbit are used and improve the service. An authorized site administrator can review account-level summaries for support and service improvement; this does not include tutor message contents.'],
        ['Who can read it', 'A signed-in student can access only their own account records and files. Separately, an authorized site administrator can see account email, account and last sign-in dates, per-account mock/practice attempt totals, whether and when Daily VARC progress was updated, tutor conversation and message counts, and coarse named-section open counts from the most recent 30 days. Tutor questions, tutor replies, attempt answers, and private files are not exposed in this summary. Section-open records are retained with the account and deleted when that account is deleted. The leaderboard is an exception: your display name and current 15-day season points (including restored Dec 23 points) are visible to everyone, including people who are not signed in; your individual attempts are not. Public feedback is another exception: its display name, message and date are visible to everyone. Database Row Level Security and the leaderboard and feedback functions keep private account data separate from those public views. Site operators and infrastructure providers may have technical access to stored data while operating the service.'],
        ['Guest mode', 'You can use Orbit without an account. As a guest you may read everything on the site — lessons, topic lists, study sheets, charts and public feedback. Posting feedback requires signing in and is limited to two notes per Orbit account. Starting a mock, a practice set or a daily track needs a free account, so no attempt is recorded for a guest. Nothing else is stored on your device except preferences such as your exam date. If you later sign in, everything you do from then on is saved to the account.'],
        ['Passwords', 'If you sign in with email and password, your password is handled by Supabase Auth and stored only as a bcrypt hash — never in readable form, and never in this page. If you sign in with Google or GitHub, Orbit never sees the password for that account at all.'],
        ['Cookies and local storage', 'No advertising or analytics cookies are set. Browser storage is used for three things: keeping you signed in, remembering small preferences such as your exam date, and holding guest progress. Clearing site data signs you out and erases guest progress, but not anything saved to an account.'],
        ['The AI tutor', "When you ask the tutor a question, that question and the recent conversation around it are sent to Google's Gemini API so a reply can be generated. The AI key never reaches your browser — it is held in a server-side function. Your questions and the tutor's replies are saved to your account so you can return to them, and you can ask for them to be deleted at any time. Orbit does not use them for advertising or to train anything. Google's handling of a request is governed by Google's own terms for the Gemini API."],
        ['Private files', 'If you choose to upload files, their names, contents, sizes and upload times are stored in a private Backblaze B2 bucket. Access is checked against your signed-in account. You can download or delete your files from your account panel. Do not upload sensitive identification or financial documents.'],
        ['Where the data lives', 'Account, progress, tutor-conversation and public-feedback data is stored in Supabase infrastructure in the Mumbai region (ap-south-1). Optional uploaded files are stored with Backblaze B2, in the region chosen by the site operator. Sign-in through Google or GitHub also involves those providers processing your authentication in their own systems under their own privacy policies.'],
        ['How long it is kept', 'Account records are kept until you ask for deletion. Public feedback remains visible until you ask for its removal by writing to the contact address below. Expired salted hashes used for spam prevention are cleaned when new feedback is submitted; no raw network address is retained. You can delete uploaded files from your account panel; you can also ask for them to be deleted with your account.'],
        ['Your rights', `You can ask for a copy of everything held about you, ask for corrections, or ask for your account and all its records to be deleted. Write to ${legal.contactEmail || 'the address in the footer'} and say which. A deletion request includes your profile, attempts, daily progress, tutor conversations and uploaded files; it is not reversible.`],
        ['Children', 'Orbit is intended for students preparing for an entrance examination after Class 12. If you are under 18, please use it with a parent or guardian’s awareness.'],
        ['Changes to this policy', 'If what is stored or why changes materially, this page will say so before the change takes effect. The date at the foot of the page shows when it was last revised.']
      ]
    }
  };

  function showLegal(which) {
    const doc = LEGAL[which];
    if (!doc) return;
    $('#legal-title').textContent = doc.title;
    const body = $('#legal-body');
    body.replaceChildren();
    doc.sections.forEach(([heading, text]) => {
      body.append(node('h3', '', heading));
      body.append(node('p', '', typeof text === 'function' ? text() : text));
    });
    const footnote = node('p');
    footnote.style.marginTop = '1.25rem';
    footnote.style.fontSize = '0.6875rem';
    footnote.style.color = '#9aa28f';
    footnote.textContent = 'Last updated ' + new Date().toLocaleDateString(undefined, { month: 'long', year: 'numeric' }) +
      '. Questions? ' + (legal.contactEmail || 'Get in touch') + '.';
    body.append(footnote);
    openDialog($('#legal-dialog'));
  }

  // One source of truth for the contact address: the footer link and the policy
  // both read it from config, so they cannot drift apart.
  const contact = $('#footer-contact');
  if (contact && legal.contactEmail) contact.href = 'mailto:' + legal.contactEmail;

  $$('[data-legal]').forEach(btn => {
    btn.addEventListener('click', () => {
      if ($('#auth-dialog').open) $('#auth-dialog').close();
      showLegal(btn.dataset.legal);
    });
  });

  /* ---------------------------------------------------------------------
     Public 15-day seasonal leaderboard. Only the safe aggregate RPC is queried; the
     browser never selects another student's profile or attempt records.
     Refresh on load and then hourly (including when a suspended tab returns).
     --------------------------------------------------------------------- */
  const leaderboardList = $('#leaderboard-list');
  const leaderboardCard = $('.leaderboard-card');
  const leaderboardUpdated = $('#leaderboard-updated');
  let leaderboardFetchedAt = 0;
  let leaderboardLoading = false;

  function renderLeaderboard(rows) {
    leaderboardList.replaceChildren();
    if (!rows.length) {
      leaderboardList.append(node('li', 'leaderboard-message', 'No points recorded yet. Complete a practice set, daily track or mock this season.'));
      return;
    }
    rows.slice(0, 10).forEach((row, index) => {
      const item = node('li', 'leaderboard-row');
      item.append(
        node('span', 'leaderboard-rank', String(Number(row.rank) || index + 1)),
        node('span', 'leaderboard-name', String(row.display_name || 'Orbit Scholar'))
      );
      const score = node('span', 'leaderboard-points');
      score.append(document.createTextNode((Number(row.points) || 0).toLocaleString()));
      score.append(node('small', '', 'pts'));
      item.append(score);
      leaderboardList.append(item);
    });
  }

  async function refreshLeaderboard(force = false) {
    if (!leaderboardList || leaderboardLoading) return;
    if (!force && Date.now() - leaderboardFetchedAt < 60 * 60 * 1000) return;
    leaderboardLoading = true;
    leaderboardCard.setAttribute('aria-busy', 'true');
    try {
      const result = await auth.getLeaderboard();
      if (result.error) throw result.error;
      renderLeaderboard(Array.isArray(result.data) ? result.data : []);
      leaderboardFetchedAt = Date.now();
      leaderboardUpdated.textContent = 'Updated ' + new Date(leaderboardFetchedAt).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) + ' · refreshes hourly';
    } catch {
      if (!leaderboardFetchedAt) {
        leaderboardList.replaceChildren(node('li', 'leaderboard-message', 'The leaderboard is temporarily unavailable. Please try again later.'));
      }
    } finally {
      leaderboardLoading = false;
      leaderboardCard.setAttribute('aria-busy', 'false');
    }
  }

  if (leaderboardList) {
    refreshLeaderboard(true);
    window.setInterval(() => refreshLeaderboard(true), 60 * 60 * 1000);
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'visible') refreshLeaderboard();
    });
  }

  /* ---------------------------------------------------------------------
     Public surface used by the rest of the app
     --------------------------------------------------------------------- */

  window.ORBIT_ACCOUNTS = {
    allowAttempt,
    showAuth,
    showProgress,
    recordAttempt: attempt => auth.recordAttempt(attempt),
    isSignedIn: () => auth.isSignedIn(),
    tutorCreateChat, tutorSaveTurn, tutorLoadChat, tutorListChats, tutorDeleteChat,
    toast
  };

  /* ---------------------------------------------------------------------
     Boot
     --------------------------------------------------------------------- */

  paint();
  auth.init().then(() => {
    // Safe now: the client has read the URL it needs.
    auth.cleanReturnUrl();
    paint();
    // A failed OAuth return: say why, and open the dialog on the message so the
    // reason is not buried on a page that otherwise looks completely normal.
    if (auth.isRecoveryPending()) {
      showAuth();
      return;
    }
    const returnError = auth.takeOAuthError();
    if (returnError) {
      showAuth();
      setNotice('Signing in did not complete. ' + returnError, true);
      return;
    }
    // Nothing went wrong and nobody is signed in: this is someone arriving.
    promptGuestOnLoad();

    // A friendly confirmation after returning from an OAuth redirect.
    if (auth.isSignedIn()) {
      const key = 'orbit.justSignedIn';
      try {
        if (!sessionStorage.getItem(key)) {
          sessionStorage.setItem(key, '1');
          toast('Signed in. Your progress is now being saved.');
        }
      } catch {}
    }
  });

  // Surface the progress panel with the keyboard shortcut-ish footer link if
  // one is added later; also expose it for the mock results screen.
  document.addEventListener('orbit:show-progress', showProgress);
})();
