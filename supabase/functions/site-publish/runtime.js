// supabase/functions/site-publish/index.ts
var LIMIT = 3 * 1024 * 1024;
var MAX_BODY = 4 * 1024 * 1024 + 8192;
var types = { json: "application/json", pdf: "application/pdf", png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg" };
var json = (obj, status = 200) => new Response(JSON.stringify(obj), { status, headers: { "Content-Type": "application/json", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" } });
async function bodyLimited(req) {
  if (Number(req.headers.get("content-length") || 0) > MAX_BODY || !req.body) throw Error("body");
  const r = req.body.getReader(), chunks = [];
  let len = 0;
  while (true) {
    const v = await r.read();
    if (v.done) break;
    len += v.value.length;
    if (len > MAX_BODY) {
      await r.cancel();
      throw Error("body");
    }
    chunks.push(v.value);
  }
  const bytes = new Uint8Array(len);
  let i = 0;
  for (const chunk of chunks) {
    bytes.set(chunk, i);
    i += chunk.length;
  }
  return JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(bytes));
}
var hex = (a) => Array.from(a, (x) => x.toString(16).padStart(2, "0")).join("");
async function uploadB2(base, service, data, ext, type) {
  const h = { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json" };
  const secret = await fetch(base + "/rest/v1/rpc/orbit_site_content_credentials", { method: "POST", headers: h, body: "{}" });
  if (!secret.ok) throw Error("credentials-fetch-" + secret.status);
  const c = await secret.json(), bucketId = c?.orbit_site_b2_bucket_id;
  if (!bucketId || bucketId === Deno.env.get("B2_BUCKET_ID") || !c?.orbit_site_b2_key_id || !c?.orbit_site_b2_application_key) throw Error("Invalid storage scope");
  const a = await fetch("https://api.backblazeb2.com/b2api/v3/b2_authorize_account", { headers: { Authorization: "Basic " + btoa(c.orbit_site_b2_key_id + ":" + c.orbit_site_b2_application_key) } });
  if (!a.ok) {
    let code = "";
    try {
      const detail = await a.clone().json();
      code = String(detail.code || "").replace(/[^a-zA-Z0-9_-]/g, "").slice(0, 80);
    } catch {
    }
    throw Error("b2-authorize-" + a.status + (code ? "-" + code : ""));
  }
  const b2 = await a.json(), api = b2.apiInfo.storageApi.apiUrl + "/b2api/v3/", bh = { Authorization: b2.authorizationToken, "Content-Type": "application/json" };
  if (b2.apiInfo.storageApi.bucketId !== bucketId) throw Error("Invalid storage scope");
  async function apiJson(op, body) {
    const r = await fetch(api + op, { method: "POST", headers: bh, body: JSON.stringify(body) });
    if (!r.ok) throw Error("B2-" + op);
    return await r.json();
  }
  const buckets = await apiJson("b2_list_buckets", { accountId: b2.accountId, bucketId });
  if (!(buckets.buckets || []).some((b) => b.bucketId === bucketId && b.bucketType === "allPrivate")) throw Error("Invalid storage bucket");
  const sha256 = hex(new Uint8Array(await crypto.subtle.digest("SHA-256", data)));
  const sha1 = hex(new Uint8Array(await crypto.subtle.digest("SHA-1", data)));
  const name = "site-assets/sha256-" + sha256 + "." + ext;
  const upload = await apiJson("b2_get_upload_url", { bucketId });
  const result = await fetch(upload.uploadUrl, { method: "POST", headers: { Authorization: upload.authorizationToken, "X-Bz-File-Name": encodeURIComponent(name), "Content-Type": type, "X-Bz-Content-Sha1": sha1 }, body: data });
  if (!result.ok) throw Error("B2-upload-" + result.status);
  const stored = await result.json();
  if (stored.fileName !== name || stored.bucketId !== bucketId) throw Error("Upload response mismatch");
  return { asset: name, sha256, size: data.length };
}
async function migrateDailyImages(base, service, limit) {
  const headers = { Authorization: "Bearer " + service, apikey: service };
  const url = new URL(base + "/rest/v1/orbit_site_catalog");
  url.search = new URLSearchParams({ kind: "eq.daily-image", select: "asset,metadata", order: "asset.asc", limit: "1000", "asset": "like.site-assets/supabase-sha256*" }).toString();
  const rows = await (await fetch(url, { headers })).json();
  const pending = (rows || []).filter((row) => row.metadata?.image_type === "licensed-photo" && /^site-assets\/supabase-sha256-[a-f0-9]{64}-[a-z0-9-]+\.(jpg|png)$/.test(row.asset || ""));
  let migrated = 0;
  for (const row of pending.slice(0, limit)) {
    const match = /^site-assets\/supabase-sha256-([a-f0-9]{64})-[a-z0-9-]+\.(jpg|png)$/.exec(row.asset), ext = row.asset.endsWith(".png") ? "png" : "jpg", type = types[ext];
    const source = await fetch(base + "/storage/v1/object/orbit-site-assets/" + row.asset, { headers, signal: AbortSignal.timeout(3e4) });
    if (!source.ok) return { ok: false, migrated, blocked_term: row.metadata.term_key, error: "source-download-" + source.status };
    const sourceType = (source.headers.get("content-type") || "").split(";")[0].toLowerCase();
    const data = new Uint8Array(await source.arrayBuffer()), digest = hex(new Uint8Array(await crypto.subtle.digest("SHA-256", data)));
    if (sourceType !== type || digest !== match[1] || !data.length || data.length > LIMIT || ext === "jpg" && !(data[0] === 255 && data[1] === 216 && data[2] === 255) || ext === "png" && ![137, 80, 78, 71, 13, 10, 26, 10].every((v, i) => data[i] === v)) return { ok: false, migrated, blocked_term: row.metadata.term_key, error: "source-integrity" };
    let stored;
    try {
      stored = await uploadB2(base, service, data, ext, type);
    } catch (e) {
      return { ok: false, migrated, blocked_term: row.metadata.term_key, error: e instanceof Error ? e.message : "b2-upload" };
    }
    const patch = await fetch(base + "/rest/v1/orbit_site_catalog?kind=eq.daily-image&asset=eq." + encodeURIComponent(row.asset), { method: "PATCH", headers: { ...headers, "Content-Type": "application/json", Prefer: "return=representation" }, body: JSON.stringify({ asset: stored.asset }), signal: AbortSignal.timeout(15e3) });
    if (!patch.ok || !(await patch.json()).length) return { ok: false, migrated, blocked_term: row.metadata.term_key, error: "catalog-update" };
    const verify = await fetch(base + "/functions/v1/site-content?asset=" + encodeURIComponent(stored.asset), { signal: AbortSignal.timeout(3e4) });
    if (!verify.ok) {
      await fetch(base + "/rest/v1/orbit_site_catalog?kind=eq.daily-image&asset=eq." + encodeURIComponent(stored.asset), { method: "PATCH", headers: { ...headers, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify({ asset: row.asset }) });
      return { ok: false, migrated, blocked_term: row.metadata.term_key, error: "b2-live-verification-" + verify.status };
    }
    const verified = new Uint8Array(await verify.arrayBuffer()), verifiedHash = hex(new Uint8Array(await crypto.subtle.digest("SHA-256", verified)));
    if (verifiedHash !== stored.sha256 || verified.length !== stored.size) {
      await fetch(base + "/rest/v1/orbit_site_catalog?kind=eq.daily-image&asset=eq." + encodeURIComponent(stored.asset), { method: "PATCH", headers: { ...headers, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify({ asset: row.asset }) });
      return { ok: false, migrated, blocked_term: row.metadata.term_key, error: "b2-live-integrity" };
    }
    migrated++;
  }
  return { ok: true, migrated, pending: Math.max(0, pending.length - migrated) };
}
async function handle(req) {
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);
  const env = (n) => Deno.env.get(n) || "", service = env("SUPABASE_SERVICE_ROLE_KEY"), base = env("SUPABASE_URL");
  if (!service || !base || !env("B2_BUCKET_ID")) return json({ error: "Not configured" }, 503);
  const h = { Authorization: "Bearer " + service, apikey: service, "Content-Type": "application/json" };
  const v = await fetch(base + "/rest/v1/rpc/orbit_verify_site_publisher", {
    method: "POST",
    headers: h,
    body: JSON.stringify({ p_token: req.headers.get("x-orbit-site-publisher-token") || "" })
  });
  if (!v.ok || !await v.json()) return json({ error: "Unauthorized" }, 401);
  let input;
  try {
    input = await bodyLimited(req);
  } catch {
    return json({ error: "Invalid request" }, 400);
  }
  if (input?.migrate_daily_images === true) {
    const limit = Number.isInteger(input.limit) ? Math.max(1, Math.min(10, input.limit)) : 5;
    try {
      const result2 = await migrateDailyImages(base, service, limit);
      return json(result2, result2.ok ? 200 : 502);
    } catch (e) {
      console.error("migration-debug", e);
      return json({ error: "Migration unavailable" }, 502);
    }
  }
  const ext = input?.type;
  if (!Object.hasOwn(types, ext) || typeof input?.base64 !== "string" || input.base64.length > 4 * Math.ceil(LIMIT / 3) || !/^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/.test(input.base64)) return json({ error: "Invalid asset" }, 400);
  let data;
  try {
    const raw = atob(input.base64);
    data = Uint8Array.from(raw, (x) => x.charCodeAt(0));
  } catch {
    return json({ error: "Invalid asset" }, 400);
  }
  if (!data.length || data.length > LIMIT) return json({ error: "Invalid asset size" }, 400);
  if (ext === "json") {
    try {
      JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(data));
    } catch {
      return json({ error: "Invalid JSON" }, 400);
    }
  }
  if (ext === "pdf" && new TextDecoder().decode(data.slice(0, 5)) !== "%PDF-") return json({ error: "Invalid PDF" }, 400);
  if (ext === "png" && ![137, 80, 78, 71, 13, 10, 26, 10].every((v2, i) => data[i] === v2)) return json({ error: "Invalid PNG" }, 400);
  if ((ext === "jpg" || ext === "jpeg") && !(data[0] === 255 && data[1] === 216 && data[2] === 255)) return json({ error: "Invalid JPEG" }, 400);
  const secret = await fetch(base + "/rest/v1/rpc/orbit_site_content_credentials", { method: "POST", headers: h, body: "{}" });
  if (!secret.ok) return json({ error: "Not configured" }, 503);
  const c = await secret.json(), bucketId = c?.orbit_site_b2_bucket_id;
  if (!bucketId || bucketId === env("B2_BUCKET_ID") || !c?.orbit_site_b2_key_id || !c?.orbit_site_b2_application_key) return json({ error: "Not configured" }, 503);
  const a = await fetch("https://api.backblazeb2.com/b2api/v3/b2_authorize_account", { headers: { Authorization: "Basic " + btoa(c.orbit_site_b2_key_id + ":" + c.orbit_site_b2_application_key) } });
  if (!a.ok) return json({ error: "Storage unavailable" }, 502);
  const b2 = await a.json(), api = b2.apiInfo.storageApi.apiUrl + "/b2api/v3/", bh = { Authorization: b2.authorizationToken, "Content-Type": "application/json" };
  if (b2.apiInfo.storageApi.bucketId !== bucketId) return json({ error: "Invalid storage scope" }, 503);
  async function apiJson(op, body) {
    const r = await fetch(api + op, { method: "POST", headers: bh, body: JSON.stringify(body) });
    if (!r.ok) throw Error("B2-" + op + "-" + r.status);
    return await r.json();
  }
  const buckets = await apiJson("b2_list_buckets", { accountId: b2.accountId, bucketId });
  if (!(buckets.buckets || []).some((b) => b.bucketId === bucketId && b.bucketType === "allPrivate")) return json({ error: "Invalid storage bucket" }, 503);
  const sha256 = hex(new Uint8Array(await crypto.subtle.digest("SHA-256", data)));
  const sha1 = hex(new Uint8Array(await crypto.subtle.digest("SHA-1", data)));
  const name = "site-assets/sha256-" + sha256 + "." + ext;
  const upload = await apiJson("b2_get_upload_url", { bucketId });
  const result = await fetch(upload.uploadUrl, { method: "POST", headers: { Authorization: upload.authorizationToken, "X-Bz-File-Name": encodeURIComponent(name), "Content-Type": types[ext], "X-Bz-Content-Sha1": sha1 }, body: data });
  if (!result.ok) return json({ error: "Upload failed or uncertain" }, 502);
  const stored = await result.json();
  if (stored.fileName !== name || stored.bucketId !== bucketId) return json({ error: "Upload response mismatch" }, 502);
  return json({ ok: true, asset: name, sha256, size: data.length });
}
Deno.serve(async (req) => {
  try {
    return await handle(req);
  } catch {
    return json({ error: "Publishing unavailable" }, 502);
  }
});
