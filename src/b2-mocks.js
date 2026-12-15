/* B2-backed mock metadata is loaded on demand; answers stay in the immutable
   JSON asset until a student starts the paper. Never execute remote scripts. */
window.initOrbitB2Mocks = function (data, allPapers) {
  'use strict';
  const config = window.ORBIT_CONFIG || {};
  const base = config.supabaseUrl || '', key = config.supabaseKey || '';
  const enabled = typeof fetch === 'function' && /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(base) && !!key;
  const idPattern = /^b2-[a-z0-9][a-z0-9-]{0,75}$/;
  const assetPattern = /^site-assets\/sha256-([a-f0-9]{64})\.json$/;
  const own = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const text = (v, max = 1000, required = false) => typeof v === 'string' && v.length <= max && (!required || !!v.trim()) && !/[<>\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(v);
  const num = (n, min, max) => Number.isInteger(n) && n >= min && n <= max;
  const safeId = v => typeof v === 'string' && idPattern.test(v);
  const known = new Map();
  let catalogLoaded = false, catalogPending = null;
  async function request(url, options) {
    // Abort on a slow connection, so the original Vercel library remains usable.
    const controller = typeof AbortController === 'function' ? new AbortController() : null;
    let timer;
    const timeout = new Promise((_, reject) => { timer = setTimeout(() => { if (controller) controller.abort(); reject(Error('timeout')); }, 8000); });
    try {
      const response = await Promise.race([fetch(url, { ...options, ...(controller ? {signal:controller.signal} : {}) }), timeout]);
      if (!response.ok) throw Error('unavailable');
      return response;
    } finally { clearTimeout(timer); }
  }
  function descriptor(p) {
    if (!p || typeof p !== 'object' || Array.isArray(p) || !safeId(p.id) || !['full'].includes(p.kind) ||
        !text(p.title,160,true) || !text(p.exam,120,true) || /previous year/i.test(p.exam) || !text(p.subtitle || '',1000) || !text(p.note || '',2000) ||
        !num(p.durationMin,1,360) || !Array.isArray(p.sections) || !p.sections.length || p.sections.length > 8) throw Error('invalid paper');
    if (p.kind === 'full' && (!own(data.patterns, p.patternKey) || !data.patterns[p.patternKey])) throw Error('unknown pattern');
    if (p.kind === 'sectional' && !['QA','VARC','LRDI'].includes(p.subject)) throw Error('invalid subject');
    const seen = new Set(), secNames = new Set(); let total = 0, totalMinutes = 0;
    const sections = p.sections.map(s => {
      if (!s || !/^[a-z0-9-]{1,40}$/.test(s.key || '') || secNames.has(s.key) || !text(s.short,80,true) || !text(s.label,160,true) ||
          !['sa','mcq','mixed'].includes(s.qtype) || !Array.isArray(s.questionIds) || !s.questionIds.length || s.questionIds.length > 200 ||
          !num(s.durationMin,1,360)) throw Error('invalid section');
      secNames.add(s.key); totalMinutes += s.durationMin;
      const questionIds = s.questionIds.map(id => { if (!safeId(id) || seen.has(id)) throw Error('invalid question id'); seen.add(id); return id; });
      total += questionIds.length;
      if (s.count !== questionIds.length) throw Error('invalid count');
      return {key:s.key,short:s.short,label:s.label,qtype:s.qtype,count:questionIds.length,durationMin:s.durationMin,questionIds};
    });
    if (total !== p.questionCount || total > 250) throw Error('invalid total');
    if (p.kind === 'full' && data.patterns[p.patternKey].locked && totalMinutes !== p.durationMin) throw Error('invalid timing');
    return {id:p.id,kind:p.kind,patternKey:p.patternKey || '',subject:p.kind === 'sectional' ? p.subject : '',exam:p.exam,
      title:p.title,subtitle:p.subtitle || '',note:p.note || '',durationMin:p.durationMin,questionCount:total,sections};
  }
  function validateQuestion(q, id, section) {
    if (!q || typeof q !== 'object' || Array.isArray(q) || q.id !== id || !['mcq','sa','pj'].includes(q.qtype) ||
        !text(q.prompt,10000,true) || !text(q.explanation,20000,true) || !text(q.topic || '',160) ||
        !text(q.passage || '',20000) || !text(q.shortcut || '',5000) || !text(q.trap || '',5000)) throw Error('invalid question');
    if (section.qtype === 'sa' && q.qtype !== 'sa') throw Error('question type');
    if (section.qtype === 'mcq' && q.qtype !== 'mcq') throw Error('question type');
    const out = {id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || '',passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.qtype === 'mcq') {
      if (!Array.isArray(q.options) || q.options.length < 2 || q.options.length > 8 || !q.options.every(x => text(x,3000,true)) || !num(q.answer,0,q.options.length - 1)) throw Error('invalid options');
      out.options=q.options.slice(); out.answer=q.answer;
    } else {
      if (!text(q.answerText,160,true)) throw Error('invalid answer');
      out.answerText=q.answerText;
    }
    return out;
  }
  async function prepare() {
    if (!enabled || catalogLoaded) return;
    if (catalogPending) return catalogPending;
    catalogPending = (async () => {
      for (let offset = 0; offset < 10000; offset += 100) {
      const response = await request(base + '/rest/v1/orbit_site_catalog?kind=eq.mock&select=asset,metadata&order=published_at.asc,asset.asc&limit=100&offset=' + offset,
        {headers:{apikey:key,Authorization:'Bearer '+key},credentials:'omit'});
      const rows = await response.json();
      if (!Array.isArray(rows) || rows.length > 100) throw Error('catalog');
      for (const row of rows) {
        try {
          if (!row || typeof row.asset !== 'string' || !assetPattern.test(row.asset)) continue;
          const paper = descriptor(row.metadata);
          const ids = paper.sections.flatMap(s => s.questionIds);
          if (allPapers.some(p => p.id === paper.id) || ids.some(id => own(data.bank,id) || [...known.values()].some(e => e.ids.has(id)))) continue;
          paper._orbitB2Asset = row.asset;
          const entry = {paper, ids:new Set(ids), loaded:false};
          known.set(paper.id,entry); allPapers.push(paper);
          (paper.kind === 'full' ? data.papers : data.topics).push(paper);
        } catch { /* Reject bad catalog rows; keep every existing paper. */ }
      }
      if (rows.length < 100) break;
      }
      catalogLoaded = true;
    })();
    try { await catalogPending; } finally { catalogPending = null; }
  }
  async function ensure(paper) {
    const entry = paper && known.get(paper.id);
    if (!entry) { if (paper?._orbitB2Asset) throw Error('mock unavailable'); return; }
    if (entry.loaded) return;
    if (entry.pending) return entry.pending;
    entry.pending = (async () => {
      const response = await request(base + '/functions/v1/site-content?asset=' + encodeURIComponent(entry.paper._orbitB2Asset), {credentials:'omit'});
      const bytes = await response.arrayBuffer();
      if (bytes.byteLength > 3 * 1024 * 1024 || !window.crypto?.subtle) throw Error('invalid payload');
      const digest = Array.from(new Uint8Array(await window.crypto.subtle.digest('SHA-256',bytes)),n=>n.toString(16).padStart(2,'0')).join('');
      if (digest !== assetPattern.exec(entry.paper._orbitB2Asset)[1]) throw Error('integrity');
      const pack = JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(bytes));
      if (!pack || pack.version !== 1 || !pack.bank || typeof pack.bank !== 'object' || Array.isArray(pack.bank) ||
          JSON.stringify(descriptor(pack.paper)) !== JSON.stringify(descriptor(entry.paper))) throw Error('metadata mismatch');
      const bank = Object.create(null);
      for (const section of entry.paper.sections) for (const id of section.questionIds) {
        if (!own(pack.bank,id) || own(data.bank,id)) throw Error('duplicate question');
        bank[id] = validateQuestion(pack.bank[id],id,section);
      }
      if (Object.keys(pack.bank).length !== entry.ids.size) throw Error('unexpected question');
      Object.keys(bank).forEach(id => { data.bank[id] = bank[id]; });
      entry.loaded = true;
    })();
    try { await entry.pending; } finally { entry.pending = null; }
  }
  return {enabled, prepare, ensure, isLoaded:p => !p?._orbitB2Asset || !!known.get(p.id)?.loaded};
};
