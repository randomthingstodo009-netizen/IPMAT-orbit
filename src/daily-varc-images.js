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
  function install(rows) {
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
    Object.keys(next).forEach(function (k) { if (!next[k]) delete next[k]; });
    entries = next;
    state.ready = true;
    try { root.dispatchEvent(new root.CustomEvent('orbit:daily-images-ready')); } catch (e) {}
  }

  // Probe-only injection keeps the DOM flow deterministic and never runs on a
  // deployed page. Production entries always come from the read-only catalog.
  if (root.__ORBIT_DAILY_IMAGES_TEST__) {
    install(root.__ORBIT_DAILY_IMAGES_TEST__);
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
        install(rows);
      }).catch(function () {
        root.clearTimeout(timer);
        if (attempt < 2) {
          root.setTimeout(function () { loadCatalog(attempt + 1); }, 500 * (attempt + 1));
          return;
        }
        state.error = true; state.ready = true;
        try { root.dispatchEvent(new root.CustomEvent('orbit:daily-images-ready')); } catch (e) {}
      });
    }
    loadCatalog(0);
  } else {
    state.ready = true;
  }

  root.ORBIT_DAILY_IMAGES = {
    get: function (term) { return entries[termKey(term)] || null; },
    url: url,
    canonicalKey: termKey,
    get status() { return { ready: state.ready, error: state.error, count: Object.keys(entries).length }; }
  };
}(window));
