// supabase/functions/daily-varc-image-worker/index.ts
var BATCH = 1;
var LIMIT = 3 * 1024 * 1024;
var MANIFEST_URL = "https://raw.githubusercontent.com/randomthingstodo009-netizen/IPMAT-orbit/0472302806f0541afe2c799786b0f08d29fe318f/assets/daily/daily-varc-image-manifest.json.gz";
var cors = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "content-type, x-orbit-site-publisher-token, x-orbit-worker-key", "X-Content-Type-Options": "nosniff" };
var reply = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { ...cors, "Content-Type": "application/json", "Cache-Control": "no-store" } });
var keyFor = (s) => s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 120);
var text = (s) => typeof s === "string" ? s.replace(/<[^>]*>/g, " ").replace(/&amp;/g, "&").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/\s+/g, " ").trim() : "";
var terms = (s) => (s.toLowerCase().match(/[a-z]{3,}/g) || []).filter((x) => !["the", "and", "for", "with", "from", "that", "this", "their", "which", "into", "often", "when", "who", "are", "was", "can", "may"].includes(x));
var hex = (b) => Array.from(b, (x) => x.toString(16).padStart(2, "0")).join("");
var allowed = (s) => /^(cc0|pdm|public domain|by|by-sa|cc by(?:-sa)?(?:\s|$))/.test(s.trim().toLowerCase()) || /^pexels license/i.test(s.trim());
async function json(url, init, ms = 15e3) {
  for (let attempt = 0; attempt < 2; attempt++) {
    const r = await fetch(url, { ...init, signal: AbortSignal.timeout(ms) }), host = new URL(url).hostname;
    if (!r.ok) {
      if (attempt === 0 && r.status === 403 && (host.endsWith("backblazeb2.com") || host.endsWith("backblaze.com"))) {
        const retry = Math.min(45e3, Math.max(1200, (Number(r.headers.get("retry-after")) || 0) * 1e3));
        await new Promise((resolve) => setTimeout(resolve, retry));
        continue;
      }
      let code = "", retryAfter = r.headers.get("retry-after") || "";
      if (r.status === 403 && (host.endsWith("backblazeb2.com") || host.endsWith("backblaze.com"))) {
        try {
          const detail = await r.clone().json();
          code = [detail.code, detail.message].filter(Boolean).join("-").replace(/[^a-zA-Z0-9_-]/g, "").slice(0, 100);
        } catch {
        }
      }
      throw Error("http-" + r.status + "-" + host + (code ? "-" + code : "") + (retryAfter ? "-retry-" + retryAfter : ""));
    }
    const data = await r.json();
    if (attempt === 0 && data?.error?.code === "cirrussearch-too-busy-error") {
      await new Promise((resolve) => setTimeout(resolve, 900));
      continue;
    }
    return data;
  }
  throw Error("provider-retry-exhausted");
}
async function publisher(base, service, token) {
  const r = await fetch(base + "/rest/v1/rpc/orbit_verify_site_publisher", { method: "POST", headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json" }, body: JSON.stringify({ p_token: token }), signal: AbortSignal.timeout(1e4) });
  return r.ok && await r.json() === true;
}
async function articlePhoto(word, queries, concepts) {
  for (const q of queries.slice(0, 4)) {
    const u = new URL("https://en.wikipedia.org/w/api.php");
    u.search = new URLSearchParams({ action: "query", generator: "search", gsrnamespace: "0", gsrsearch: q, gsrlimit: "12", prop: "extracts|info|pageimages", exintro: "1", explaintext: "1", inprop: "url", piprop: "name", format: "json" }).toString();
    let data;
    try {
      data = await json(u.toString(), { headers: { "User-Agent": "OrbitDailyVARC/1.0 educational vocabulary cards" } }, 4e3);
    } catch {
      continue;
    }
    const pages = Object.values(data.query?.pages || {}).sort((a, b) => (a.index || 99) - (b.index || 99)).slice(0, 6);
    for (const p of pages) {
      if ((p.index || 99) > 6 || !p.title || !p.pageimage) continue;
      const bridge = [.../* @__PURE__ */ new Set([...concepts, ...terms(text(p.title) + " " + text(p.extract))])].slice(0, 24), c = new URL("https://commons.wikimedia.org/w/api.php");
      c.search = new URLSearchParams({ action: "query", titles: "File:" + p.pageimage, prop: "imageinfo", iiprop: "url|extmetadata|size|mime", iiurlwidth: "1200", format: "json" }).toString();
      let detail;
      try {
        detail = await json(c.toString(), { headers: { "User-Agent": "OrbitDailyVARC/1.0 educational vocabulary cards" } }, 2500);
      } catch {
        continue;
      }
      for (const file of Object.values(detail.query?.pages || {})) {
        const i = file.imageinfo?.[0], m = i?.extmetadata || {}, lic = text(m.LicenseShortName?.value), title = text(file.title), desc = text(m.ImageDescription?.value || m.ObjectName?.value || title);
        if (!i || !allowed(lic) || i.width < 600 || i.height < 400 || !["image/jpeg", "image/png"].includes(i.mime) || !i.thumburl || !/^https:\/\/upload\.wikimedia\.org\//.test(i.thumburl) || /(illustration|drawing|diagram|logo|map|painting|screenshot|coat of arms|flag of)/i.test(title + " " + desc)) continue;
        const found = new Set(terms(title + " " + desc)), n = bridge.filter((t) => found.has(t) || found.has(t.replace(/s$/, ""))).length;
        if (n < 1) continue;
        return { url: i.thumburl, originalUrl: i.url, page: i.descriptionurl, licenseUrl: m.LicenseUrl?.value || "https://commons.wikimedia.org/wiki/Commons:Licensing", license: lic, creator: text(m.Artist?.value || m.Credit?.value || "Wikimedia Commons contributor"), desc, n };
      }
    }
  }
  return null;
}
async function photo(word) {
  const concepts = [.../* @__PURE__ */ new Set([...terms(word.term), ...terms(word.meaning || ""), ...terms(word.usage || ""), ...(word.synonyms || []).flatMap(terms)])].slice(0, 16);
  const score = (title, desc) => {
    const found = new Set(terms(title + " " + desc));
    return concepts.filter((x) => found.has(x) || found.has(x.replace(/s$/, ""))).length;
  };
  let best = null;
  const queries = [word.term, ...(word.synonyms || []).slice(0, 6), terms(word.meaning || "").slice(0, 7).join(" "), terms(word.usage || "").slice(0, 7).join(" "), concepts.slice(0, 6).join(" ")].filter(Boolean);
  if (!best) best = await articlePhoto(word, queries, concepts);
  if (!best) {
    for (const q of queries) {
      const u = new URL("https://commons.wikimedia.org/w/api.php");
      u.search = new URLSearchParams({ action: "query", generator: "search", gsrnamespace: "6", gsrsearch: q, gsrlimit: "50", prop: "imageinfo", iiprop: "url|extmetadata|size|mime", iiurlwidth: "1200", format: "json" }).toString();
      let data;
      try {
        data = await json(u.toString(), { headers: { "User-Agent": "OrbitDailyVARC/1.0 educational vocabulary cards" } }, 2500);
      } catch {
        continue;
      }
      for (const p of Object.values(data.query?.pages || {})) {
        const i = p.imageinfo?.[0], m = i?.extmetadata || {}, lic = text(m.LicenseShortName?.value), title = text(p.title), desc = text(m.ImageDescription?.value || m.ObjectName?.value || title);
        if (!i || !allowed(lic) || i.width < 600 || i.height < 400 || !["image/jpeg", "image/png"].includes(i.mime) || !i.thumburl || !/^https:\/\/upload\.wikimedia\.org\//.test(i.thumburl) || /(illustration|drawing|diagram|logo|map|painting|screenshot)/i.test(title + " " + desc)) continue;
        const n = score(title, desc);
        if (n < 1) continue;
        if (!best || n > best.n) best = { url: i.thumburl, originalUrl: i.url, page: i.descriptionurl, licenseUrl: m.LicenseUrl?.value || "https://commons.wikimedia.org/wiki/Commons:Licensing", license: lic, creator: text(m.Artist?.value || m.Credit?.value || "Wikimedia Commons contributor"), desc, n };
      }
      if (best && best.n >= 3) break;
    }
  }
  if (!best) {
    for (const q of queries) {
      const u = new URL("https://api.openverse.org/v1/images/");
      u.search = new URLSearchParams({ q, license_type: "commercial", page_size: "20" }).toString();
      let data;
      try {
        data = await json(u.toString(), void 0, 2e3);
      } catch {
        data = { results: [] };
      }
      for (const x of data.results || []) {
        const lic = String(x.license || "").toLowerCase(), title = text(x.title), desc = text(x.description || (x.tags || []).map((t) => t.name).join(" "));
        if (!allowed(lic) || x.width < 600 || x.height < 400 || !/^https:\/\//.test(x.thumbnail || x.url || "") || !/^https:\/\//.test(x.foreign_landing_url || "") || !/^https:\/\//.test(x.license_url || "") || /(illustration|drawing|diagram|logo|map|painting|screenshot)/i.test(title + " " + desc)) continue;
        const n = score(title, desc);
        if (n < 1) continue;
        if (!best || n > best.n) best = { url: x.thumbnail || x.url, originalUrl: x.url, page: x.foreign_landing_url, licenseUrl: x.license_url, license: lic, creator: text(x.creator || x.attribution || "Creator not identified"), desc: desc || title, n };
      }
      if (best && best.n >= 3) break;
    }
  }
  if (!best) throw Error("no-matching-reusable-internet-photo");
  const imageHeaders = { "User-Agent": "OrbitDailyVARC/1.0", "Referer": new URL(best.page).origin + "/" }, opts = { signal: AbortSignal.timeout(2e4), headers: imageHeaders };
  let r = await fetch(best.url, opts);
  if (!r.ok && best.originalUrl && best.originalUrl !== best.url) r = await fetch(best.originalUrl, opts);
  if (!r.ok) throw Error("image-download-" + r.status);
  const mime = (r.headers.get("content-type") || "").split(";")[0].toLowerCase();
  if (!["image/jpeg", "image/png"].includes(mime)) throw Error("image-type");
  const bytes = new Uint8Array(await r.arrayBuffer());
  if (!bytes.length || bytes.length > LIMIT || mime === "image/jpeg" && !(bytes[0] === 255 && bytes[1] === 216 && bytes[2] === 255) || mime === "image/png" && ![137, 80, 78, 71, 13, 10, 26, 10].every((v, i) => bytes[i] === v)) throw Error("image-size");
  return { ...best, bytes, mime, license: best.license.toUpperCase().startsWith("CC") ? best.license.toUpperCase() : best.license };
}
var b2Cache = null;
var b2CacheFlight = null;
var b2DisabledUntil = 0;
async function b2UploadContext(cr) {
  const cached = b2Cache;
  if (cached && cached.bucketId === cr.orbit_site_b2_bucket_id && cached.keyId === cr.orbit_site_b2_key_id && cached.expires > Date.now()) return cached;
  if (b2CacheFlight) return await b2CacheFlight;
  b2CacheFlight = (async () => {
    const auth = await json("https://api.backblazeb2.com/b2api/v3/b2_authorize_account", { headers: { Authorization: "Basic " + btoa(cr.orbit_site_b2_key_id + ":" + cr.orbit_site_b2_application_key) } }), st = auth.apiInfo?.storageApi;
    if (!st?.apiUrl || st.bucketId !== cr.orbit_site_b2_bucket_id) throw Error("storage-scope");
    const api = st.apiUrl + "/b2api/v3/", h = { Authorization: auth.authorizationToken, "Content-Type": "application/json" };
    const buckets = await json(api + "b2_list_buckets", { method: "POST", headers: h, body: JSON.stringify({ accountId: auth.accountId, bucketId: cr.orbit_site_b2_bucket_id }) });
    if (!(buckets.buckets || []).some((b) => b.bucketId === cr.orbit_site_b2_bucket_id && b.bucketType === "allPrivate")) throw Error("storage-bucket");
    const up = await json(api + "b2_get_upload_url", { method: "POST", headers: h, body: JSON.stringify({ bucketId: cr.orbit_site_b2_bucket_id }) });
    b2Cache = { bucketId: cr.orbit_site_b2_bucket_id, keyId: cr.orbit_site_b2_key_id, expires: Date.now() + 5 * 60 * 1e3, uploadUrl: up.uploadUrl, authorizationToken: up.authorizationToken };
    return b2Cache;
  })();
  try {
    return await b2CacheFlight;
  } finally {
    b2CacheFlight = null;
  }
}
async function savePhoto(base, service, studentBucket, w, p) {
  const digest = hex(new Uint8Array(await crypto.subtle.digest("SHA-256", p.bytes))), ext = p.mime === "image/png" ? "png" : "jpg";
  let asset = `site-assets/sha256-${digest}-${w.term_key}.${ext}`, stored = false;
  if (Date.now() >= b2DisabledUntil) {
    try {
      const cr = await json(base + "/rest/v1/rpc/orbit_site_content_credentials", { method: "POST", headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json" }, body: "{}" });
      if (!cr.orbit_site_b2_bucket_id || cr.orbit_site_b2_bucket_id === studentBucket || !cr.orbit_site_b2_key_id || !cr.orbit_site_b2_application_key) throw Error("storage-config");
      const ctx = await b2UploadContext(cr), sha1 = hex(new Uint8Array(await crypto.subtle.digest("SHA-1", p.bytes)));
      const put = await fetch(ctx.uploadUrl, { method: "POST", signal: AbortSignal.timeout(3e4), body: p.bytes, headers: { Authorization: ctx.authorizationToken, "X-Bz-File-Name": encodeURIComponent(asset), "Content-Type": p.mime, "X-Bz-Content-Sha1": sha1 } });
      if (!put.ok) {
        let code = "";
        try {
          const d = await put.clone().json();
          code = d.code || "";
        } catch {
        }
        if (put.status === 403 && code === "transaction_cap_exceeded") b2DisabledUntil = Date.now() + 60 * 60 * 1e3;
        throw Error("storage-upload-" + put.status + (code ? "-" + code : ""));
      }
      stored = true;
    } catch (e) {
      if (Date.now() < b2DisabledUntil) console.warn("B2 upload cap reached; using Supabase Storage fallback");
    }
  }
  if (!stored) {
    asset = `site-assets/supabase-sha256-${digest}-${w.term_key}.${ext}`;
    const put = await fetch(base + "/storage/v1/object/orbit-site-assets/" + asset, { method: "POST", signal: AbortSignal.timeout(3e4), body: p.bytes, headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": p.mime, "x-upsert": "false" } });
    if (!put.ok) throw Error("supabase-storage-upload-" + put.status);
  }
  const meta = { term_key: w.term_key, term: w.term, meaning: w.meaning, alt: p.desc.slice(0, 480), source_page: p.page, source_id: p.page, creator: p.creator.slice(0, 280), license: p.license.slice(0, 90), license_url: p.licenseUrl, image_type: "licensed-photo" };
  const reg = await fetch(base + "/rest/v1/orbit_site_catalog", { method: "POST", headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify({ asset, title: `Daily VARC photo: ${w.term}`.slice(0, 120), description: `Topic-matched licensed internet photograph for Daily VARC ${w.term}; source and attribution are in catalog metadata.`, kind: "daily-image", metadata: meta }), signal: AbortSignal.timeout(15e3) });
  if (!reg.ok) throw Error(reg.status === 409 ? "catalog-conflict" : "catalog");
}
async function reusePhoto(base, w, rows) {
  const concepts = /* @__PURE__ */ new Set([...terms(w.meaning || ""), ...terms(w.usage || ""), ...(w.synonyms || []).flatMap(terms)]), head = /* @__PURE__ */ new Set([...terms(w.term), ...(w.synonyms || []).flatMap(terms)]);
  let best = null, bestScore = 0;
  for (const row of rows || []) {
    const m2 = row.metadata || {};
    if (m2.term_key === w.term_key || !allowed(m2.license || "") || !/^https:\/\//.test(m2.source_page || "") || !/^https:\/\//.test(m2.license_url || "")) continue;
    const words = new Set(terms([m2.term, m2.meaning, m2.alt, m2.source_page].filter(Boolean).join(" "))), overlap = [...concepts].filter((t) => words.has(t) || words.has(t.replace(/s$/, ""))).length, headMatch = [...head].some((t) => words.has(t) || words.has(t.replace(/s$/, "")));
    const score = overlap + (headMatch ? 1 : 0);
    if ((overlap >= 1 || headMatch) && score > bestScore) {
      best = row;
      bestScore = score;
    }
  }
  if (!best) throw Error("no-reusable-related-photo");
  const m = best.metadata, r = await fetch(base + "/functions/v1/site-content?asset=" + encodeURIComponent(best.asset), { signal: AbortSignal.timeout(3e4) });
  if (!r.ok) throw Error("reuse-download");
  const mime = (r.headers.get("content-type") || "").split(";")[0].toLowerCase();
  if (!["image/jpeg", "image/png"].includes(mime)) throw Error("reuse-type");
  const bytes = new Uint8Array(await r.arrayBuffer());
  if (!bytes.length || bytes.length > LIMIT) throw Error("reuse-size");
  return { bytes, mime, page: m.source_page, licenseUrl: m.license_url, license: m.license, creator: m.creator, desc: m.alt || m.term };
}
async function patch(base, service, id, data) {
  const r = await fetch(base + "/rest/v1/orbit_daily_varc_image_jobs?id=eq." + encodeURIComponent(id), { method: "PATCH", headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify(data), signal: AbortSignal.timeout(1e4) });
  if (!r.ok) throw Error("job");
}
async function count(base, service, id) {
  const a = await json(base + "/rest/v1/orbit_daily_varc_image_jobs?id=eq." + encodeURIComponent(id) + "&select=completed,failed", { headers: { Authorization: "Bearer " + service, apikey: service } });
  return a[0] || { completed: 0, failed: 0 };
}
async function run(base, service, bucket, id, items, remaining) {
  await patch(base, service, id, { status: "running" });
  const rows = await json(base + "/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=asset,metadata&limit=1000", { headers: { Authorization: "Bearer " + service, apikey: service } });
  const present = new Set((rows || []).map((r) => r.metadata?.term_key).filter(Boolean));
  let done = 0, failed = 0, last = "";
  await Promise.all(items.map(async (w) => {
    if (present.has(w.term_key)) {
      done++;
      return;
    }
    try {
      let p;
      try {
        p = await reusePhoto(base, w, rows);
      } catch {
        p = await photo(w);
      }
      await savePhoto(base, service, bucket, w, p);
      present.add(w.term_key);
      done++;
    } catch (e) {
      failed++;
      last = w.term_key + ":" + (e instanceof Error ? e.message : "image-import");
    }
  }));
  const c = await count(base, service, id);
  await patch(base, service, id, { completed: c.completed + done, failed: c.failed + failed, last_error: last || null });
  if (remaining.length) {
    const r = await fetch(base + "/functions/v1/daily-varc-image-worker", { method: "POST", signal: AbortSignal.timeout(2e4), headers: { "Content-Type": "application/json", "x-orbit-worker-key": service }, body: JSON.stringify({ job_id: id, items: remaining.slice(0, BATCH), remaining: remaining.slice(BATCH) }) });
    if (!r.ok) await patch(base, service, id, { status: "partial", last_error: "Worker continuation scheduling failed" });
  } else {
    const z = await count(base, service, id);
    await patch(base, service, id, { status: z.failed ? "partial" : "complete" });
  }
}
async function manifest() {
  const r = await fetch(MANIFEST_URL, { signal: AbortSignal.timeout(2e4) });
  if (!r.ok) throw Error("manifest");
  return await new Response(r.body.pipeThrough(new DecompressionStream("gzip"))).json();
}
Deno.serve(async (req) => {
  try {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (req.method !== "POST") return reply({ error: "Method not allowed" }, 405);
    const env = (k) => ((globalThis.__ORBIT_ENV?.[k] ?? Deno.env.get(k)) || "").trim().replace(/^Bearer\s+/i, ""), service = env("SUPABASE_SERVICE_ROLE_KEY"), base = env("SUPABASE_URL"), bucket = env("B2_BUCKET_ID");
    if (!service || !base || !bucket) return reply({ error: "Worker is not configured" }, 503);
    let body;
    try {
      body = await req.json();
    } catch {
      return reply({ error: "Invalid request" }, 400);
    }
    const internal = req.headers.get("x-orbit-worker-key") === service;
    let id, items, remaining;
    if (internal) {
      if (!/^[0-9a-f-]{36}$/.test(body?.job_id || "") || !Array.isArray(body.items) || body.items.length > BATCH || !Array.isArray(body.remaining)) return reply({ error: "Invalid continuation" }, 400);
      id = body.job_id;
      items = body.items;
      remaining = body.remaining;
    } else {
      if (!await publisher(base, service, req.headers.get("x-orbit-site-publisher-token") || "")) return reply({ error: "Unauthorized" }, 401);
      if (body?.manifest_url === "daily-varc-v1") {
        const start = Number.isInteger(body.start_index) ? Math.max(0, Math.min(823, body.start_index)) : 0;
        const end = Number.isInteger(body.end_index) ? Math.max(start + 1, Math.min(824, body.end_index)) : 824;
        try {
          const loaded = await manifest(), all = Array.isArray(loaded) ? loaded : loaded?.items;
          if (!Array.isArray(all)) throw Error("manifest");
          body = { items: all.slice(start, end) };
        } catch {
          return reply({ error: "Pinned manifest unavailable" }, 503);
        }
      }
      const raw = Array.isArray(body) ? body : body?.items;
      if (body?.validate_only === true) {
        const invalid = Array.isArray(raw) ? raw.map((w, i) => typeof w?.term === "string" && typeof w?.meaning === "string" ? -1 : i).filter((i) => i >= 0).slice(0, 20) : [];
        return reply({ ok: Array.isArray(raw) && raw.length > 0 && raw.length <= 1e3 && invalid.length === 0, count: Array.isArray(raw) ? raw.length : 0, invalid_indices: invalid });
      }
      if (!Array.isArray(raw) || !raw.length || raw.length > 1e3 || raw.some((w) => typeof w?.term !== "string" || typeof w?.meaning !== "string")) return reply({ error: "Invalid word manifest" }, 400);
      const unique = [...new Map(raw.map((w) => [keyFor(w.term), { ...w, term_key: keyFor(w.term) }])).values()];
      const catalog = await json(base + "/rest/v1/orbit_site_catalog?kind=eq.daily-image&select=metadata&limit=1000", { headers: { Authorization: "Bearer " + service, apikey: service } });
      const present = new Set((catalog || []).map((r) => r.metadata?.term_key).filter(Boolean));
      const missing = unique.filter((w) => !present.has(w.term_key));
      const c = await fetch(base + "/rest/v1/orbit_daily_varc_image_jobs", { method: "POST", headers: { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json", Prefer: "return=representation" }, body: JSON.stringify({ total: unique.length, completed: unique.length - missing.length, status: "queued" }) });
      if (!c.ok) return reply({ error: "Could not create import job" }, 503);
      id = (await c.json())?.[0]?.id;
      if (!id) return reply({ error: "Could not create import job" }, 503);
      items = missing.slice(0, BATCH);
      remaining = missing.slice(BATCH);
    }
    const task = run(base, service, bucket, id, items, remaining).catch(() => patch(base, service, id, { status: "partial", last_error: "Batch stopped; safely retry the manifest." }).catch(() => {
    }));
    const rt = globalThis.EdgeRuntime;
    if (rt?.waitUntil) {
      rt.waitUntil(task);
      return reply({ ok: true, job_id: id, queued: !internal }, 202);
    }
    await task;
    return reply({ ok: true, job_id: id }, 202);
  } catch (e) {
    return reply({ error: e instanceof Error ? e.message : "worker" }, 500);
  }
});
