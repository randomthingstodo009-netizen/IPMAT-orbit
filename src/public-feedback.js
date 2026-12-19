(() => {
  const form = document.getElementById('public-feedback-form');
  const list = document.getElementById('feedback-list');
  const count = document.getElementById('feedback-count');
  const status = document.getElementById('feedback-status');
  if (!form || !list || !count || !status) return;

  const config = window.ORBIT_CONFIG || {};
  const base = String(config.supabaseUrl || '').replace(/\/$/, '');
  const key = config.supabaseKey || '';
  const endpoint = base + '/functions/v1/public-feedback';
  const ready = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(base) && key.length > 20;
  const headers = { apikey: key, Authorization: 'Bearer ' + key };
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
    count.textContent = items.length === 50 ? 'Latest 50 notes' : `${items.length} ${items.length === 1 ? 'note' : 'notes'}`;
  }

  let loaded = false;
  async function load() {
    if (loaded) return;
    loaded = true;
    if (!ready) {
      empty('Public feedback is not available yet. Please check back soon.');
      count.textContent = 'Unavailable';
      return;
    }
    try {
      const response = await fetch(endpoint, { method: 'GET', headers, credentials: 'omit', cache: 'no-store' });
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
    if (!form.reportValidity()) return;
    const data = new FormData(form);
    const submit = form.querySelector('button[type="submit"]');
    submit.disabled = true;
    status.dataset.state = 'pending';
    status.textContent = 'Posting…';
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { ...headers, 'Content-Type': 'application/json' },
        credentials: 'omit',
        body: JSON.stringify({
          display_name: String(data.get('display_name') || '').trim(),
          message: String(data.get('message') || '').trim(),
          consent: data.get('consent') === 'on',
          website: String(data.get('website') || ''),
        }),
      });
      const result = await response.json();
      if (!response.ok || !result.ok || !result.item) throw new Error(result.error || 'Your feedback could not be posted.');
      status.dataset.state = 'success';
      status.textContent = 'Thanks — your note is now public.';
      form.reset();
      const current = [...list.querySelectorAll('.feedback-card')].map(card => ({
        display_name: card.querySelector('strong')?.textContent || 'Anonymous',
        message: card.querySelector('p')?.textContent || '',
        created_at: card.querySelector('time')?.dateTime || '',
      }));
      render([result.item, ...current].slice(0, 50));
    } catch (error) {
      status.dataset.state = 'error';
      status.textContent = error.message || 'Your feedback could not be posted. Please try again.';
    } finally {
      submit.disabled = false;
    }
  });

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
    // Older browsers fetch only as the reader approaches the wall.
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
