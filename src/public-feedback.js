(() => {
  const form = document.getElementById('public-feedback-form');
  const list = document.getElementById('feedback-list');
  const count = document.getElementById('feedback-count');
  const status = document.getElementById('feedback-status');
  const prompt = document.getElementById('feedback-account-prompt');
  const promptMessage = document.getElementById('feedback-account-message');
  const signIn = document.getElementById('feedback-sign-in');
  const accountName = document.getElementById('feedback-account-name');
  if (!form || !list || !count || !status) return;

  const config = window.ORBIT_CONFIG || {};
  const base = String(config.supabaseUrl || '').replace(/\/$/, '');
  const key = config.supabaseKey || '';
  const endpoint = base + '/functions/v1/public-feedback';
  const ready = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(base) && key.length > 20;
  const publicHeaders = { apikey: key, Authorization: 'Bearer ' + key };
  const auth = window.ORBIT_AUTH;
  let latestSnapshot = auth?.snapshot?.() || null;
  let remaining = null;
  let loaded = false;

  function sessionToken() {
    const session = latestSnapshot?.session;
    return latestSnapshot?.mode === 'user' && session?.access_token ? session.access_token : '';
  }
  function renderAccountName() {
    if (!accountName) return;
    const display = latestSnapshot?.session && auth?.displayName
      ? auth.displayName(latestSnapshot.session, latestSnapshot.profile)
      : 'your Orbit account name';
    accountName.textContent = `Posting as ${display}. This name will be shown publicly.`;
  }
  function setPrompt(message, buttonText = '') {
    if (!prompt) return;
    prompt.hidden = false;
    if (promptMessage) promptMessage.textContent = message;
    if (signIn) {
      signIn.hidden = !buttonText;
      if (buttonText) signIn.textContent = buttonText;
    }
  }
  function setBudget(value) {
    remaining = Number.isInteger(value) ? Math.max(0, Math.min(2, value)) : null;
    const isSignedIn = !!sessionToken();
    if (isSignedIn && remaining === 0) {
      form.hidden = true;
      setPrompt('This Orbit account has shared its two feedback notes. You can still read all public feedback below.');
      return;
    }
    if (isSignedIn && remaining !== null) {
      form.hidden = false;
      if (prompt) prompt.hidden = true;
      const submit = form.querySelector('button[type="submit"]');
      if (submit) submit.title = `${remaining} of 2 feedback notes remaining for this account.`;
    }
  }
  async function updateAccountBudget() {
    const token = sessionToken();
    if (!token || !ready) {
      remaining = null;
      form.hidden = true;
      setPrompt('Sign in to your Orbit account to post feedback. Each account can share up to two notes.', 'Sign in to post');
      return;
    }
    try {
      const response = await fetch(endpoint, {
        method: 'GET', headers: { ...publicHeaders, Authorization: `Bearer ${token}` },
        credentials: 'omit', cache: 'no-store',
      });
      const data = await response.json();
      if (response.ok && Number.isInteger(data.remaining)) setBudget(data.remaining);
      else {
        form.hidden = true;
        setPrompt('We couldn’t check this account’s feedback allowance. Please try again shortly.');
      }
    } catch {
      form.hidden = true;
      setPrompt('We couldn’t check this account’s feedback allowance. Please try again shortly.');
    }
  }

  const empty = (message) => {
    const p = document.createElement('p');
    p.className = 'feedback-empty';
    p.textContent = message;
    list.replaceChildren(p);
  };

  function render(items) {
    list.replaceChildren();
    if (!items.length) {
      empty('No public feedback yet. Be the first to leave a note.');
      count.textContent = 'Be the first';
      return;
    }
    items.forEach(item => {
      const card = document.createElement('article');
      card.className = 'feedback-card';
      const message = document.createElement('p');
      message.textContent = item.message;
      const meta = document.createElement('footer');
      const author = document.createElement('strong');
      author.textContent = item.display_name || 'Anonymous';
      const date = document.createElement('time');
      const parsed = new Date(item.created_at);
      date.dateTime = Number.isNaN(parsed.getTime()) ? '' : parsed.toISOString();
      date.textContent = Number.isNaN(parsed.getTime())
        ? ''
        : new Intl.DateTimeFormat(undefined, { dateStyle: 'medium' }).format(parsed);
      meta.append(author, date);
      card.append(message, meta);
      list.append(card);
    });
    count.textContent = items.length === 100 ? 'Latest 100 notes' : `${items.length} ${items.length === 1 ? 'note' : 'notes'}`;
  }

  async function load() {
    if (loaded) return;
    loaded = true;
    if (!ready) {
      empty('Public feedback is not available yet. Please check back soon.');
      count.textContent = 'Unavailable';
      return;
    }
    try {
      const response = await fetch(endpoint, { method: 'GET', headers: publicHeaders, credentials: 'omit', cache: 'no-store' });
      const data = await response.json();
      if (!response.ok || !Array.isArray(data.items)) throw new Error('load');
      render(data.items);
    } catch {
      empty('We couldn’t load public feedback right now. Please try again later.');
      count.textContent = 'Unavailable';
    }
  }

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (!ready) {
      status.textContent = 'Feedback is temporarily unavailable. Please try again later.';
      status.dataset.state = 'error';
      return;
    }
    const token = sessionToken();
    if (!token) {
      setPrompt('Sign in to your Orbit account to post feedback. Each account can share up to two notes.', 'Sign in to post');
      return;
    }
    if (remaining === 0) {
      setBudget(0);
      return;
    }
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const submit = form.querySelector('button[type="submit"]');
    submit.disabled = true;
    status.dataset.state = 'pending';
    status.textContent = 'Posting…';
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { ...publicHeaders, Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
        credentials: 'omit',
        body: JSON.stringify({
          message: String(data.get('message') || '').trim(),
          consent: data.get('consent') === 'on',
          website: String(data.get('website') || ''),
        }),
      });
      const result = await response.json();
      if (result.code === 'limit_reached') {
        setBudget(0);
        status.dataset.state = 'error';
        status.textContent = result.error;
        return;
      }
      if (result.code === 'sign_in_required') {
        setPrompt(result.error, 'Sign in to post');
        throw new Error(result.error);
      }
      if (!response.ok || !result.ok || !result.item) throw new Error(result.error || 'Your feedback could not be posted.');
      status.dataset.state = 'success';
      status.textContent = `Thanks — your note is now public. ${result.remaining} of 2 notes remaining.`;
      form.reset();
      const current = [...list.querySelectorAll('.feedback-card')].map(card => ({
        display_name: card.querySelector('strong')?.textContent || 'Anonymous',
        message: card.querySelector('p')?.textContent || '',
        created_at: card.querySelector('time')?.dateTime || '',
      }));
      render([result.item, ...current].slice(0, 100));
      setBudget(result.remaining);
      if (result.remaining === 0) status.textContent = 'Thanks — your note is now public. This account has used its two-note limit.';
    } catch (error) {
      status.dataset.state = 'error';
      status.textContent = error.message || 'Your feedback could not be posted. Please try again.';
    } finally {
      submit.disabled = false;
    }
  });

  signIn?.addEventListener('click', () => window.ORBIT_ACCOUNTS?.showAuth?.());
  renderAccountName();
  if (auth?.subscribe) auth.subscribe(snapshot => {
    const previousToken = sessionToken();
    latestSnapshot = snapshot;
    renderAccountName();
    const token = sessionToken();
    if (!token) {
      remaining = null;
      form.hidden = true;
      setPrompt('Sign in to your Orbit account to post feedback. Each account can share up to two notes.', 'Sign in to post');
    } else if (token !== previousToken || remaining === null) {
      updateAccountBudget();
    } else {
      setBudget(remaining);
    }
  });
  updateAccountBudget();

  const section = document.getElementById('feedback');
  if ('IntersectionObserver' in window && section) {
    const observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) {
        observer.disconnect();
        load();
      }
    }, { rootMargin: '180px 0px' });
    observer.observe(section);
  } else if (section) {
    const onScroll = () => {
      if (section.getBoundingClientRect().top < window.innerHeight + 180) {
        window.removeEventListener('scroll', onScroll);
        load();
      }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
  }
  form.addEventListener('focusin', () => load());
})();
