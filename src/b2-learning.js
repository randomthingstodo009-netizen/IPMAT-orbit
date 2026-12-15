/* Public lessons and paired Daily days from the separate, catalogued B2 bucket.
   No remote code is executed. Existing in-page material remains the fallback. */
window.ORBIT_B2_LEARNING = (function () {
  'use strict';
  const config = window.ORBIT_CONFIG || {}, base = config.supabaseUrl || '', key = config.supabaseKey || '';
  const enabled = typeof fetch === 'function' && /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(base) && !!key && !!window.crypto?.subtle;
  const assetPattern = /^site-assets\/sha256-([a-f0-9]{64})\.json$/;
  const txt = (v, max, required = false) => typeof v === 'string' && v.length <= max && (!required || !!v.trim()) && !/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(v);
  const obj = v => !!v && typeof v === 'object' && !Array.isArray(v);
  const arr = (a, min, max, f) => Array.isArray(a) && a.length >= min && a.length <= max && a.every(f);
  const int = (n, min, max) => Number.isInteger(n) && n >= min && n <= max;
  const headers = {apikey:key, Authorization:'Bearer ' + key};
  async function request(url, opts = {}) {
    const controller = typeof AbortController === 'function' ? new AbortController() : null;
    let timer;
    try {
      const res = await Promise.race([fetch(url, {...opts, credentials:'omit', ...(controller ? {signal:controller.signal} : {})}),
        new Promise((_, reject) => {timer = setTimeout(() => { if (controller) controller.abort(); reject(Error('timeout')); }, 8000);})]);
      if (!res.ok) throw Error('unavailable');
      return res;
    } finally { clearTimeout(timer); }
  }
  async function catalog(kind) {
    const all = [];
    for (let offset = 0; offset < 10000; offset += 100) {
      const res = await request(base + '/rest/v1/orbit_site_catalog?kind=eq.' + kind + '&select=asset,metadata&order=published_at.asc,asset.asc&limit=100&offset=' + offset, {headers});
      const rows = await res.json();
      if (!Array.isArray(rows) || rows.length > 100) throw Error('catalog unavailable');
      all.push(...rows);
      if (rows.length < 100) break;
    }
    return all;
  }
  async function asset(name) {
    const match = typeof name === 'string' && assetPattern.exec(name);
    if (!match) throw Error('invalid asset');
    const response = await request(base + '/functions/v1/site-content?asset=' + encodeURIComponent(name));
    const bytes = await response.arrayBuffer();
    if (bytes.byteLength > 3 * 1024 * 1024) throw Error('asset too large');
    const digest = Array.from(new Uint8Array(await window.crypto.subtle.digest('SHA-256', bytes)), x => x.toString(16).padStart(2,'0')).join('');
    if (digest !== match[1]) throw Error('integrity');
    return JSON.parse(new TextDecoder('utf-8', {fatal:true}).decode(bytes));
  }
  const lessonDescriptor = m => obj(m) && /^b2-[a-z0-9][a-z0-9-]{0,75}$/.test(m.id || '') &&
    ['QA','VARC','LRDI'].includes(m.subject) && txt(m.title,160,true);
  async function lessons(subject) {
    if (!enabled) return [];
    const rows = await catalog('lesson'), seen = new Set();
    return rows.filter(r => {
      if (!obj(r) || !assetPattern.test(r.asset || '') || !lessonDescriptor(r.metadata) || r.metadata.subject !== subject || seen.has(r.metadata.id)) return false;
      seen.add(r.metadata.id); return true;
    }).map(r => ({asset:r.asset, id:r.metadata.id, subject:r.metadata.subject, title:r.metadata.title}));
  }
  async function lesson(entry) {
    const p = await asset(entry.asset);
    if (!obj(p) || p.version !== 1 || !lessonDescriptor(p.lesson) || p.lesson.id !== entry.id ||
        p.lesson.subject !== entry.subject || p.lesson.title !== entry.title || !txt(p.lesson.body,100000,true)) throw Error('invalid lesson');
    return {title:p.lesson.title, body:p.lesson.body};
  }
  function question(q, qa) {
    return obj(q) && (qa ? txt(q.id,160,true) && txt(q.family,160,true) && txt(q.topic,160,true) && txt(q.prompt,10000,true) && txt(q.explanation,20000,true)
      : txt(q.type,100,true) && txt(q.q,10000,true) && txt(q.why,20000,true) && (q.about === undefined || txt(q.about,500))) &&
      arr(q.options,2,8,x=>txt(x,3000,true)) && int(q.answer,0,q.options.length-1);
  }
  function card(c) {
    return obj(c) && txt(c.term,500,true) && txt(c.meaning,5000,true) &&
      ['pos','spoken','say','usage'].every(k => c[k] === undefined || txt(c[k],5000)) &&
      (c.synonyms === undefined || arr(c.synonyms,0,20,x=>txt(x,500,true)));
  }
  function track(t, cards, questions) {
    return obj(t) && arr(t.cards,cards,cards,card) && t.count === t.cards.length && arr(t.paper,questions,questions,q=>question(q,false));
  }
  function daily(p, day) {
    if (!obj(p) || p.version !== 1 || p.day !== day || !obj(p.qa) || p.qa.day !== day ||
        !arr(p.qa.topics,3,3,x=>txt(x,160,true)) || !txt(p.qa.note,5000,true) || !arr(p.qa.questions,4,4,q=>question(q,true)) ||
        new Set(p.qa.questions.map(q=>q.id)).size !== 4 || !obj(p.varc) || p.varc.day !== day ||
        !track(p.varc.vocabulary,20,27) || !track(p.varc.idioms,15,15)) throw Error('invalid daily');
    const rc = p.varc.rc;
    if (!obj(rc) || !txt(rc.title,160,true) || !txt(rc.topic,160,true) || !int(rc.words,1,10000) ||
        !arr(rc.passage,1,50,x=>txt(x,10000,true)) || !arr(rc.questions,5,5,q=>question(q,false))) throw Error('invalid reading');
    // Strip unsupported cue values, which refer to bundled audio only.
    for (const t of [p.varc.vocabulary,p.varc.idioms]) for (const c of t.cards) delete c.cue;
    return p;
  }
  let pendingDaily = null;
  async function prepareDaily() {
    if (!enabled) return;
    if (pendingDaily) return pendingDaily;
    pendingDaily = (async () => {
      const qa = window.ORBIT_DAILY_QA, va = window.ORBIT_DAILY;
      if (!qa || !va || qa.days.length !== va.lessons.length || qa.days.length < 60) throw Error('daily data mismatch');
      const rows = await catalog('daily');
      const byDay = new Map();
      for (const r of rows) if (obj(r) && obj(r.metadata) && int(r.metadata.day,61,10000) && assetPattern.test(r.asset || '')) {
        if (byDay.has(r.metadata.day)) throw Error('duplicate daily day');
        byDay.set(r.metadata.day,r.asset);
      }
      // Fetch in order. Missing, unpublished, invalid or unavailable days stop
      // the sequence: no later asset can slide into an earlier progress slot.
      for (let day = qa.days.length + 1, end = qa.days.length + 100; day <= end && byDay.has(day); day++) {
        const pack = daily(await asset(byDay.get(day)), day);
        qa.days.push(pack.qa); va.lessons.push(pack.varc);
        qa.totalDays = qa.days.length; qa.totalQuestions += pack.qa.questions.length;
        va.totalWords += pack.varc.vocabulary.cards.length; va.totalIdioms += pack.varc.idioms.cards.length;
        va.totalRc = (va.totalRc || 0) + 1;
        if (window.__orbitDailyQa) { window.__orbitDailyQa.days = qa.days.length; window.__orbitDailyQa.questions = qa.totalQuestions; }
        if (window.__orbitDaily) { window.__orbitDaily.days = va.lessons.length; window.__orbitDaily.words = va.totalWords; window.__orbitDaily.idioms = va.totalIdioms; window.__orbitDaily.rc = va.totalRc; }
      }
    })();
    try { await pendingDaily; } finally { pendingDaily = null; }
  }
  return {enabled, lessons, lesson, prepareDaily};
})();
