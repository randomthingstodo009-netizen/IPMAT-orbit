/* Coarse first-party section activity plus the allowlisted account summary. */
(() => {
  'use strict';
  const cfg = window.ORBIT_CONFIG || {};
  const base = /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(cfg.supabaseUrl || '') ? cfg.supabaseUrl.replace(/\/$/, '') : '';
  const endpoint = base ? base + '/functions/v1/orbit-analytics' : '';
  const key = cfg.supabaseKey || '';
  const shell = document.getElementById('orbit-analytics-shell');
  const panel = document.getElementById('orbit-analytics');
  const list = document.getElementById('orbit-analytics-list');
  const status = document.getElementById('orbit-analytics-status');
  const refresh = document.getElementById('orbit-analytics-refresh');
  const search = document.getElementById('orbit-analytics-search');
  const totals = document.getElementById('orbit-analytics-totals');
  if (!endpoint || !key || !shell || !panel || !list) return;

  const session = () => window.ORBIT_AUTH?.snapshot?.().session || null;
  async function request(mode, method = 'GET', payload) {
    const token = session()?.access_token;
    if (!token) throw Error('Sign in to your Orbit account.');
    const response = await fetch(endpoint + '?mode=' + encodeURIComponent(mode), {
      method, credentials: 'omit',
      headers: { apikey: key, Authorization: 'Bearer ' + token, ...(payload ? { 'Content-Type': 'application/json' } : {}) },
      ...(payload ? { body: JSON.stringify(payload) } : {}),
    });
    let body = null; try { body = await response.json(); } catch {}
    if (!response.ok) throw Error(body?.error || 'Usage data is temporarily unavailable.');
    return body;
  }
  function setStatus(message, error = false) {
    status.textContent = message;
    status.dataset.state = error ? 'error' : 'ok';
  }
  function readableDate(value) {
    if (!value) return '—';
    const date = new Date(value);
    return Number.isNaN(date.valueOf()) ? '—' : date.toLocaleDateString(undefined, { year: 'numeric', month: 'short', day: 'numeric' });
  }
  function readableSection(value) {
    return String(value).replaceAll('_', ' ').replace(/\b\w/g, c => c.toUpperCase());
  }
  let accounts = [];
  function render() {
    const query = (search.value || '').trim().toLowerCase();
    const shown = accounts.filter(account => `${account.email} ${account.displayName}`.toLowerCase().includes(query));
    list.replaceChildren();
    if (!shown.length) {
      const empty = document.createElement('p'); empty.className = 'onedrive-card-meta';
      empty.textContent = accounts.length ? 'No accounts match that search.' : 'No accounts found.'; list.append(empty); return;
    }
    const tableWrap = document.createElement('div'); tableWrap.className = 'orbit-analytics-table-wrap';
    const table = document.createElement('table'); table.className = 'orbit-analytics-table';
    const head = document.createElement('thead'), headerRow = document.createElement('tr');
    ['Account', 'Joined · last sign-in', 'Mock / practice attempts', 'Daily VARC', 'Section opens · 30 days', 'Tutor use · counts only'].forEach(label => {
      const th = document.createElement('th'); th.scope = 'col'; th.textContent = label; headerRow.append(th);
    });
    head.append(headerRow); table.append(head);
    const body = document.createElement('tbody');
    shown.forEach(account => {
      const row = document.createElement('tr');
      const identity = document.createElement('td');
      const strong = document.createElement('strong'); strong.textContent = account.displayName || account.email || '(no email)';
      const email = document.createElement('small'); email.textContent = account.email;
      identity.append(strong, email);
      const dates = document.createElement('td'); dates.textContent = `${readableDate(account.createdAt)} · ${readableDate(account.lastSignInAt)}`;
      const attempts = document.createElement('td'); attempts.textContent = `${account.attempts.mock} / ${account.attempts.practice} (${account.attempts.total} total)`;
      const daily = document.createElement('td'); daily.textContent = readableDate(account.dailyProgressUpdatedAt);
      const sectionCell = document.createElement('td');
      const sectionSummary = Object.entries(account.sectionActivity30d || {}).sort((a, b) => b[1] - a[1])
        .map(([name, count]) => `${readableSection(name)}: ${count}`).join(' · ');
      sectionCell.textContent = `${account.sectionOpens30d}${sectionSummary ? ` · ${sectionSummary}` : ''}`;
      const tutor = document.createElement('td');
      tutor.textContent = `${account.tutor.conversations} chats · ${account.tutor.userMessages} questions · ${account.tutor.assistantReplies} replies`;
      [identity, dates, attempts, daily, sectionCell, tutor].forEach(cell => row.append(cell));
      body.append(row);
    });
    table.append(body); tableWrap.append(table); list.append(tableWrap);
  }
  async function loadSummary() {
    refresh.disabled = true; setStatus('Loading account summaries…');
    try {
      const data = await request('summary');
      accounts = Array.isArray(data.accounts) ? data.accounts : [];
      totals.textContent = `${data.totals.accounts} accounts · ${data.totals.activeAccounts30d} with recorded activity in the last 30 days · refreshed ${readableDate(data.generatedAt)}`;
      render(); setStatus('Account-level summaries loaded. Tutor message text is not shown.');
    } catch (error) { setStatus(error.message, true); }
    finally { refresh.disabled = false; }
  }
  let observer = null;
  function startTracking() {
    if (observer || !session() || !('IntersectionObserver' in window)) return;
    const names = new Map([
      ['home', 'home'], ['planner', 'planner'], ['study-paths', 'study_paths'],
      ['learn', 'learn'], ['practice', 'practice'], ['mock', 'mock'],
      ['leaderboard', 'leaderboard'], ['daily-practice', 'daily_practice'],
      ['tutor-panel', 'tutor'], ['onedrive-library', 'resources'], ['feedback', 'feedback'],
    ]);
    const sent = new Set();
    observer = new IntersectionObserver(entries => {
      if (!session()) return;
      for (const entry of entries) {
        if (entry.isIntersecting && entry.intersectionRatio >= 0.5) {
          const name = names.get(entry.target.id);
          if (name && !sent.has(name)) {
            sent.add(name);
            request('event', 'POST', { section: name }).catch(() => {});
          }
        }
      }
    }, { threshold: [0.5] });
    names.forEach((_name, id) => {
      const section = document.getElementById(id);
      if (section) observer.observe(section);
    });
  }
  async function checkAdmin() {
    shell.hidden = true; panel.hidden = true;
    if (!session()) { if (observer) { observer.disconnect(); observer = null; } return; }
    try {
      const result = await request('admin-status');
      shell.hidden = !result.isAdmin;
      panel.hidden = !result.isAdmin;
      if (result.isAdmin && panel.open) await loadSummary();
    } catch { shell.hidden = true; panel.hidden = true; }
    startTracking();
  }
  refresh.addEventListener('click', () => void loadSummary());
  search.addEventListener('input', render);
  panel.addEventListener('toggle', () => { if (panel.open && !list.childElementCount) void loadSummary(); });
  const auth = window.ORBIT_AUTH;
  auth?.subscribe?.(() => { void checkAdmin(); });
  if (auth?.ready) void checkAdmin();
  else auth?.init?.().then(() => checkAdmin()).catch(() => {});
})();
