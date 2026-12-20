/* Public catalog for explicitly published B2 resources. Existing Orbit content
   is independent: an unavailable catalog leaves the site unchanged. */
(() => {
  'use strict';
  const section = document.getElementById('site-resources');
  const list = document.getElementById('site-resources-list');
  const config = window.ORBIT_CONFIG || {};
  if (!section || !list || typeof fetch !== 'function' || !/^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(config.supabaseUrl || '') || !config.supabaseKey) return;
  const base = config.supabaseUrl;
  const assetPattern = /^site-assets\/sha256-[a-f0-9]{64}\.(json|pdf|png|jpg|jpeg)$/;
  const el = (name, cls, text) => { const n = document.createElement(name); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  function assetUrl(asset) { return base + '/functions/v1/site-content?asset=' + encodeURIComponent(asset); }
  async function openJson(card, asset, button) {
    button.disabled = true;
    try {
      const response = await fetch(assetUrl(asset), { credentials: 'omit' });
      if (!response.ok) throw Error('unavailable');
      const data = await response.json();
      if (!data || typeof data !== 'object' || Array.isArray(data)) throw Error('invalid');
      const body = el('div', 'site-resource-content');
      if (typeof data.body === 'string') body.append(el('p', '', data.body.slice(0, 50000)));
      const figures = new Map();
      if (Array.isArray(data.figures)) data.figures.slice(0, 12).forEach(f => {
        if (!f || typeof f.id !== 'string' || !/^[a-z0-9-]{1,48}$/.test(f.id) || typeof f.src !== 'string' ||
            !/^data:image\/(?:png|jpeg);base64,[A-Za-z0-9+/]+={0,2}$/.test(f.src) || f.src.length > 700000 ||
            typeof f.alt !== 'string' || !f.alt.trim() || f.alt.length > 500 ||
            (f.caption != null && (typeof f.caption !== 'string' || f.caption.length > 500))) return;
        figures.set(f.id, f);
      });
      if (Array.isArray(data.questions)) data.questions.slice(0, 100).forEach((q, i) => {
        if (!q || typeof q.question !== 'string') return;
        const item = el('div', 'site-resource-question');
        item.append(el('strong', '', (i + 1) + '. ' + q.question.slice(0, 12000)));
        if (Array.isArray(q.options)) {
          const options = el('ol', 'site-resource-options'); options.type = 'A';
          q.options.slice(0, 8).forEach(option => { if (typeof option === 'string') options.append(el('li', '', option.slice(0, 2000))); });
          item.append(options);
        }
        if (Array.isArray(q.figures)) q.figures.slice(0, 4).forEach(id => {
          const f = figures.get(id);
          if (!f) return;
          const figure = el('figure', 'orbit-figure');
          const img = el('img', 'orbit-b2-figure-image'); img.src = f.src; img.alt = f.alt;
          figure.append(img);
          if (typeof f.caption === 'string' && f.caption) figure.append(el('figcaption', 'orbit-figure-caption', f.caption));
          item.append(figure);
        });
        if (typeof q.explanation === 'string') {
          const details = el('details'); details.append(el('summary', '', 'Explanation'), el('p', '', q.explanation.slice(0, 10000))); item.append(details);
        }
        body.append(item);
      });
      if (!body.childNodes.length) body.append(el('p', '', 'This resource does not contain displayable text.'));
      card.append(body); button.remove();
    } catch { button.disabled = false; button.textContent = 'Could not load. Try again'; }
  }
  fetch(base + '/rest/v1/orbit_site_catalog?kind=eq.resource&select=asset,title,description,published_at&order=published_at.desc&limit=100', {
    headers: { apikey: config.supabaseKey, Authorization: 'Bearer ' + config.supabaseKey }, credentials: 'omit'
  }).then(r => { if (!r.ok) throw Error('catalog'); return r.json(); }).then(rows => {
    if (!Array.isArray(rows)) return;
    rows.slice(0, 100).forEach(row => {
      if (!row || typeof row.asset !== 'string' || !assetPattern.test(row.asset) || typeof row.title !== 'string') return;
      const card = el('article', 'site-resource-card');
      card.append(el('h3', '', row.title.slice(0, 120)));
      if (typeof row.description === 'string' && row.description) card.append(el('p', 'site-resource-description', row.description.slice(0, 400)));
      if (row.asset.endsWith('.json')) {
        const button = el('button', 'site-resource-link', 'Read resource'); button.type = 'button';
        button.addEventListener('click', () => openJson(card, row.asset, button)); card.append(button);
      } else {
        const link = el('a', 'site-resource-link', row.asset.endsWith('.pdf') ? 'Open PDF' : 'View image');
        link.href = assetUrl(row.asset); link.target = '_blank'; link.rel = 'noopener noreferrer'; card.append(link);
      }
      list.append(card);
    });
    if (list.children.length) section.hidden = false;
  }).catch(() => { /* The existing offline-capable site still works. */ });
})();
