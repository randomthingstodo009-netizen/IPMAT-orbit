/* Daily VARC's small, public image index. Image bytes themselves are served by
   the hash-verifying Supabase site-content function from the private B2 bucket.
   Each image row carries its source and license so attribution stays visible. */
(function (root) {
  'use strict';
  var config = root.ORBIT_CONFIG || {};
  var base = config.supabaseUrl || '';
  var key = config.supabaseKey || '';
  var assetPattern = /^site-assets\/sha256-[a-f0-9]{64}\.(?:png|jpg|jpeg)$/;
  var keyPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  var entries = Object.create(null);
  var state = { ready: false, error: false };

  function termKey(term) {
    return String(term || '').normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
      .toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 120);
  }
  function validRow(row) {
    var m = row && row.metadata;
    return row && assetPattern.test(row.asset || '') && m && typeof m === 'object' &&
      keyPattern.test(m.term_key || '') && typeof m.term === 'string' && m.term.length <= 160 &&
      typeof m.meaning === 'string' && m.meaning.length <= 1200 &&
      typeof m.alt === 'string' && m.alt.length <= 500 &&
      /^https:\/\//.test(m.source_page || '') && /^https:\/\//.test(m.license_url || '') &&
      typeof m.creator === 'string' && m.creator.length <= 300 &&
      typeof m.license === 'string' && m.license.length <= 100;
  }
  function url(asset) {
    return base + '/functions/v1/site-content?asset=' + encodeURIComponent(asset);
  }
  var localGenerated = {
    abandon: { asset: '/assets/daily/abandon-ai.jpg', url: '/assets/daily/abandon-ai.jpg', term: 'Abandon',
      meaning: 'Cease to support or look after (someone); desert.',
      alt: 'An adult leaves while a caring relative comforts the child at the doorway.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abdicate: { asset: '/assets/daily/abdicate-ai.jpg', url: '/assets/daily/abdicate-ai.jpg', term: 'Abdicate',
      meaning: '(Of a monarch) renounce one’s throne.',
      alt: 'A fictional monarch voluntarily hands a crown to an official and steps away from the throne.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abundant: { asset: '/assets/daily/abundant-ai.jpg', url: '/assets/daily/abundant-ai.jpg', term: 'Abundant',
      meaning: 'Existing or available in large quantities; plentiful.',
      alt: 'A farm worker stands beside many crates filled with a plentiful apple harvest.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    aberration: { asset: '/assets/daily/aberration-ai.jpg', url: '/assets/daily/aberration-ai.jpg', term: 'Aberration',
      meaning: 'A departure from what is normal, usual, or expected, typically an unwelcome one.',
      alt: 'A technician spots one warped bottle among a row of normal bottles on a quality-control line.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abeyance: { asset: '/assets/daily/abeyance-ai.jpg', url: '/assets/daily/abeyance-ai.jpg', term: 'Abeyance',
      meaning: 'A state of temporary disuse or suspension.',
      alt: 'A quiet construction site with idle equipment and materials during a temporary pause in work.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abhorrent: { asset: '/assets/daily/abhorrent-ai.jpg', url: '/assets/daily/abhorrent-ai.jpg', term: 'Abhorrent',
      meaning: 'Inspiring disgust and loathing; repugnant.',
      alt: 'An adult recoils in disgust after opening a spoiled container in a clean kitchen.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abide: { asset: '/assets/daily/abide-ai.jpg', url: '/assets/daily/abide-ai.jpg', term: 'Abide',
      meaning: 'Accept or act in accordance with (a rule, decision, or recommendation).',
      alt: 'A worker carefully follows workplace safety procedures before entering a work area.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abnegation: { asset: '/assets/daily/abnegation-ai.jpg', url: '/assets/daily/abnegation-ai.jpg', term: 'Abnegation',
      meaning: 'The action of renouncing or rejecting something.',
      alt: 'An adult politely declines an offered dessert and turns to help serve others.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abstain: { asset: '/assets/daily/abstain-ai.jpg', url: '/assets/daily/abstain-ai.jpg', term: 'Abstain',
      meaning: 'Formally decline to vote either for or against a proposal or motion.',
      alt: 'At a civic meeting, one member leaves their voting card untouched while others vote.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true },
    abysmal: { asset: '/assets/daily/abysmal-ai.jpg', url: '/assets/daily/abysmal-ai.jpg', term: 'Abysmal',
      meaning: 'Extremely bad; appalling.',
      alt: 'A city inspector examines an urban road in extremely poor condition, covered in potholes.',
      creator: 'AI-generated for the Daily VARC card', license: 'AI-generated scene', licenseUrl: '', sourcePage: '', generated: true }
  };

  function install(rows, includeLocal) {
    var next = Object.create(null);
    rows.forEach(function (row) {
      if (!validRow(row)) return;
      var m = row.metadata;
      // A collision is not resolved by order: skip ambiguous headwords.
      if (next[m.term_key]) { delete next[m.term_key]; next[m.term_key] = false; return; }
      if (next[m.term_key] === false) return;
      next[m.term_key] = { asset: row.asset, url: url(row.asset), term: m.term,
        meaning: m.meaning, alt: m.alt, creator: m.creator, license: m.license,
        licenseUrl: m.license_url, sourcePage: m.source_page,
        generated: m.image_type === 'ai-generated-scene' || /^ai-generated:/.test(m.source_id || '') };
    });
    if (includeLocal) Object.keys(localGenerated).forEach(function (k) {
      if (next[k] === undefined) next[k] = localGenerated[k];
    });
    Object.keys(next).forEach(function (k) { if (!next[k]) delete next[k]; });
    entries = next;
    state.ready = true;
    try { root.dispatchEvent(new root.CustomEvent('orbit:daily-images-ready')); } catch (e) {}
  }

  // Probe-only injection keeps the DOM flow deterministic and never runs on a
  // deployed page. Production entries always come from the read-only catalog.
  if (root.__ORBIT_DAILY_IMAGES_TEST__) {
    install(root.__ORBIT_DAILY_IMAGES_TEST__, false);
  } else if (typeof root.fetch === 'function' &&
      /^https:\/\/[a-z0-9-]+\.supabase\.co$/.test(base) && key) {
    var catalogUrl = base + '/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=asset,metadata&order=asset.asc&limit=1000';
    function loadCatalog(attempt) {
      var controller = typeof root.AbortController === 'function' ? new root.AbortController() : null;
      var timer = root.setTimeout(function () { if (controller) controller.abort(); }, 15000);
      root.fetch(catalogUrl, {
        cache: 'no-store', credentials: 'omit',
        headers: { apikey: key, Authorization: 'Bearer ' + key },
        ...(controller ? { signal: controller.signal } : {})
      }).then(function (res) {
        if (!res.ok) throw Error('catalog unavailable');
        return res.json();
      }).then(function (rows) {
        if (!Array.isArray(rows) || rows.length > 1000) throw Error('invalid catalog');
        root.clearTimeout(timer);
        install(rows, true);
      }).catch(function () {
        root.clearTimeout(timer);
        if (attempt < 2) {
          root.setTimeout(function () { loadCatalog(attempt + 1); }, 500 * (attempt + 1));
          return;
        }
        state.error = true;
        install([], true);
      });
    }
    loadCatalog(0);
  } else {
    install([], true);
  }

  root.ORBIT_DAILY_IMAGES = {
    get: function (term) { return entries[termKey(term)] || null; },
    url: url,
    canonicalKey: termKey,
    get status() { return { ready: state.ready, error: state.error, count: Object.keys(entries).length }; }
  };
}(window));
