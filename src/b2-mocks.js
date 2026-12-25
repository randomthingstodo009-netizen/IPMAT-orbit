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
  const plain = (v, max = 1000, required = false) => typeof v === 'string' && v.length <= max && (!required || !!v.trim()) && !/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(v);
  const imagePattern = /^site-assets\/sha256-[a-f0-9]{64}\.(?:png|jpg|jpeg)$/;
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
    if (!p || typeof p !== 'object' || Array.isArray(p) || !safeId(p.id) || !['full','sectional','practice','previous','previous-topic'].includes(p.kind) ||
        !text(p.title,160,true) || !text(p.exam,120,true) ||
        (/previous year/i.test(p.exam) !== ['previous','previous-topic'].includes(p.kind)) || !text(p.subtitle || '',1000) || !text(p.note || '',2000) ||
        !num(p.durationMin,1,360) || !Array.isArray(p.sections) || !p.sections.length || p.sections.length > 8) throw Error('invalid paper');
    if (['full','previous'].includes(p.kind) && (!own(data.patterns, p.patternKey) || !data.patterns[p.patternKey])) throw Error('unknown pattern');
    if (['sectional','practice','previous-topic'].includes(p.kind) && !['QA','VARC','LRDI'].includes(p.subject)) throw Error('invalid subject');
    if (['sectional','practice'].includes(p.kind) && (!text(p.area,100,true) || !text(p.subtopic || '',120) ||
        (p.block && !(p.kind === 'sectional' && p.subject === 'LRDI' && ['di','lr'].includes(p.block))))) throw Error('invalid shelf');
    const validPreviousShelf = ({QA:['arithmetic','algebra','geometry','numbers','modern','data'], VARC:['varc'], LRDI:['lrdi','data']}[p.subject] || []).includes(p.previousSection) ||
      (p.institute === 'cat' && p.previousSection === 'cat-review');
    if (p.kind === 'previous-topic' && (!['indore','rohtak','jipmat','cat'].includes(p.institute) ||
        !validPreviousShelf || !text(p.subtopic || '',120))) throw Error('invalid previous shelf');
    if (p.sourceSetId != null && (p.kind !== 'previous-topic' || !/^topic-mock-[a-z0-9-]{1,100}$/.test(p.sourceSetId))) throw Error('invalid source set');
    if (p.archiveVersion != null && (p.institute !== 'cat' || p.kind !== 'previous-topic' || !num(p.archiveVersion,1,10))) throw Error('invalid archive version');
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
    if (['full','previous'].includes(p.kind) && data.patterns[p.patternKey].locked && totalMinutes !== p.durationMin) throw Error('invalid timing');
    const unscoredCount = p.unscoredCount == null ? 0 : p.unscoredCount;
    if (!num(unscoredCount,0,total)) throw Error('invalid unscored count');
    const result = {id:p.id,kind:p.kind,patternKey:p.patternKey || '',subject:['full','previous'].includes(p.kind) ? '' : p.subject,exam:p.exam,
      title:p.title,subtitle:p.subtitle || '',note:p.note || '',durationMin:p.durationMin,questionCount:total,unscoredCount,sections};
    // Preserve the original normalized full-mock descriptor for existing assets.
    if (['sectional','practice'].includes(p.kind)) Object.assign(result, {area:p.area, subtopic:p.subtopic || '', block:p.block || ''});
    if (p.kind === 'previous-topic') {
      if (!p.sourceByQuestion || typeof p.sourceByQuestion !== 'object' || Array.isArray(p.sourceByQuestion) ||
          Object.keys(p.sourceByQuestion).length !== seen.size || [...seen].some(id => !own(p.sourceByQuestion,id) || !text(p.sourceByQuestion[id],160,true))) throw Error('missing question provenance');
      const sources = Object.create(null);
      for (const section of sections) for (const id of section.questionIds) sources[id] = p.sourceByQuestion[id];
      Object.assign(result, {previousSection:p.previousSection, institute:p.institute, sourceByQuestion:sources});
      if (p.subtopic) result.subtopic = p.subtopic;
      if (p.sourceSetId) result.sourceSetId = p.sourceSetId;
      if (p.institute === 'cat') result.archiveVersion = p.archiveVersion || 1;
    }
    return result;
  }
  function validateQuestion(q, id, section) {
    if (!q || typeof q !== 'object' || Array.isArray(q) || q.id !== id || !['mcq','sa','pj'].includes(q.qtype) ||
        !plain(q.prompt,10000,true) || !plain(q.explanation,20000,true) || !plain(q.topic || '',160) ||
        !plain(q.passage || '',20000) || !plain(q.shortcut || '',5000) || !plain(q.trap || '',5000)) throw Error('invalid question');
    if (q.figures != null || q.image != null || q.images != null || (q.void != null && typeof q.void !== 'boolean')) throw Error('unsupported question');
    const isVoid = q.void === true;
    if (isVoid && (q.answer != null || q.answerText != null)) throw Error('void question has a key');
    if (q.imageAsset != null && (!imagePattern.test(q.imageAsset) || !plain(q.imageAlt,500,true) || !plain(q.imageCaption || '',500))) throw Error('invalid image');
    if (q.optionImages != null && (!Array.isArray(q.optionImages) || q.optionImages.length > 8 ||
        q.optionImages.some(images => !Array.isArray(images) || images.length > 4 || images.some(asset => !imagePattern.test(asset))))) throw Error('invalid option images');
    if (q.figureSpecs != null && (!Array.isArray(q.figureSpecs) || !q.figureSpecs.length || q.figureSpecs.length > 4)) throw Error('invalid figures');
    const figures = (q.figureSpecs || []).map(f => {
      if (!f || typeof f !== 'object' || Array.isArray(f)) throw Error('invalid figure');
      if (f.kind === 'b2-image' && imagePattern.test(f.asset || '') && plain(f.alt,500,true) && plain(f.caption || '',500))
        return {kind:'b2-image',asset:f.asset,alt:f.alt,caption:f.caption || ''};
      if (f.kind === 'data-table') {
        const spec = f.spec;
        if (!spec || !Array.isArray(spec.columns) || spec.columns.length < 2 || spec.columns.length > 20 ||
            !spec.columns.every(x => plain(x,200)) || !Array.isArray(spec.rows) || !spec.rows.length || spec.rows.length > 50 ||
            !spec.rows.every(row => Array.isArray(row) && row.length === spec.columns.length && row.every(x => plain(x,500))) ||
            !plain(spec.caption || '',1000) || !plain(spec.alt || '',500) || !plain(f.caption || '',1000)) throw Error('invalid table figure');
        return {kind:'data-table',spec:{columns:spec.columns.slice(),rows:spec.rows.map(row=>row.slice()),caption:spec.caption || '',alt:spec.alt || ''},caption:f.caption || spec.caption || ''};
      }
      throw Error('invalid figure');
    });
    if (section.qtype === 'sa' && q.qtype !== 'sa') throw Error('question type');
    if (section.qtype === 'mcq' && q.qtype !== 'mcq') throw Error('question type');
    const out = {id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || '',passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.void) out.void = true;
    if (q.imageAsset) figures.unshift({kind:'b2-image',asset:q.imageAsset,alt:q.imageAlt,caption:q.imageCaption || ''});
    if (figures.length) out.figures = figures;
    if (q.qtype === 'mcq') {
      const validAnswer = num(q.answer,0,(q.options || []).length - 1) ||
        (Array.isArray(q.answer) && q.answer.length >= 2 && new Set(q.answer).size === q.answer.length &&
          q.answer.every(index => num(index,0,(q.options || []).length - 1)));
      const optionImages = q.optionImages || (q.options || []).map(() => []);
      if (!Array.isArray(q.options) || q.options.length < 2 || q.options.length > 8 || optionImages.length !== q.options.length ||
          !q.options.every((x,i) => plain(x,3000) && (x.trim() || optionImages[i].length)) || (!isVoid && !validAnswer)) throw Error('invalid options');
      out.options=q.options.slice();
      if (q.optionImages) out.optionImages=optionImages.map(images=>images.slice());
      if (!isVoid) out.answer=Array.isArray(q.answer) ? q.answer.slice() : q.answer;
    } else {
      if (!isVoid && (!plain(q.answerText,160,true) || (q.qtype === 'pj' && !/^(?:[A-Za-z]+|[0-9]+)$/.test(q.answerText)))) throw Error('invalid answer');
      if (!isVoid) out.answerText=q.answerText;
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
          if (['sectional','practice','previous-topic'].includes(paper.kind)) {
            // Reuse the exam runner's practice route without requiring the
            // not-yet-loaded question bank just to draw the shelf.
            paper.practiceId = paper.id;
            const set = {id:paper.id, title:paper.title, subtitle:paper.subtitle, note:paper.note,
              stream:paper.subject, kind:paper.kind, questionCount:paper.questionCount, unscoredCount:paper.unscoredCount || 0, durationMin:paper.durationMin,
              sections:paper.sections, subtopicGroup:paper.subtopic || '', blocks:paper.block ? [paper.block] : [],
              correct:4, negative:paper.sections.every(s => s.qtype === 'sa') ? 0 : 1, _orbitB2Paper:paper};
            if (paper.kind === 'previous-topic') {
              const topicMocks = data.topicMocks;
              if (!topicMocks || !topicMocks.shelves || !Array.isArray(topicMocks.sections) ||
                  !topicMocks.sections.some(s => s.id === paper.previousSection)) throw Error('unknown previous section');
              const shelf = topicMocks.shelves[paper.previousSection];
              if (!shelf) throw Error('unknown previous section');
              if (!shelf[paper.institute]) shelf[paper.institute] = [];
              if (!Array.isArray(shelf[paper.institute])) throw Error('unknown previous institute');
              const localSource = paper.sourceSetId && shelf[paper.institute].find(local => local.id === paper.sourceSetId);
              if (paper.institute === 'cat' && localSource && paper.archiveVersion < 2) {
                // Legacy CAT rows predate the complete release. Keep their
                // immutable descriptors addressable for saved sessions, but
                // let the bundled archive-backed topic set remain visible.
                known.set(paper.id,entry); allPapers.push(paper);
                continue;
              }
              if (!set.subtopicGroup && localSource) set.subtopicGroup = localSource.subtopicGroup || '';
              if (paper.sourceSetId) shelf[paper.institute] = shelf[paper.institute].filter(local => local.id !== paper.sourceSetId);
              shelf[paper.institute].push(set);
            } else {
              if (!Array.isArray(data.practice)) data.practice = [];
              let stream = data.practice.find(x => x.stream === paper.subject);
              if (!stream) { stream = {stream:paper.subject,groups:[]}; data.practice.push(stream); }
              if (!Array.isArray(stream.groups)) stream.groups = [];
              let group = stream.groups.find(x => x.group === paper.area);
              if (!group) { group = {group:paper.area, blurb:'', items:[]}; stream.groups.push(group); }
              if (!Array.isArray(group.items)) group.items = [];
              group.items.push(set);
            }
          } else data.papers.push(paper);
          known.set(paper.id,entry); allPapers.push(paper);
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
