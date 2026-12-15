// Scheduled worker, authenticated with a server-generated Vault token.
// Delete all B2 versions before acknowledging the durable database outbox.
const env = (key) => Deno.env.get(key) || '';
const result = (body, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
});
async function post(url, token, body) {
  const r = await fetch(url, { method: 'POST', headers: { Authorization: token, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  if (!r.ok) throw new Error('Provider request failed');
  return r.json();
}
Deno.serve(async (req) => {
  try {
    if (req.method !== 'POST') return result({ error: 'Method not allowed' }, 405);
    const service = env('SUPABASE_SERVICE_ROLE_KEY');
    const base = env('SUPABASE_URL'); const bucketId = env('B2_BUCKET_ID');
    const id = env('B2_KEY_ID'); const key = env('B2_APPLICATION_KEY');
    if (!base || !service || !bucketId || !id || !key) return result({ error: 'Not configured' }, 503);
    const schedulerToken = req.headers.get('x-orbit-scheduler-token') || '';
    if (!/^[0-9a-f]{64}$/.test(schedulerToken)) return result({ error: 'Unauthorized' }, 401);
    const headers = { Authorization: `Bearer ${service}`, apikey: service, 'Content-Type': 'application/json' };
    const valid = await fetch(`${base}/rest/v1/rpc/orbit_verify_private_files_scheduler`, { method: 'POST', headers, body: JSON.stringify({ p_token: schedulerToken }) });
    if (!valid.ok || !await valid.json()) return result({ error: 'Unauthorized' }, 401);
    // Wait for in-flight uploads to finish before collecting. Supabase Edge
    // workers have a finite lifetime; the one-hour delay is conservative.
    const cutoff = new Date(Date.now() - 60 * 60 * 1000).toISOString();
    const pending = await fetch(`${base}/rest/v1/orbit_private_file_deletions?select=user_id&deleted_at=lt.${encodeURIComponent(cutoff)}&order=deleted_at.asc&limit=25`, { headers });
    if (!pending.ok) throw new Error('Outbox unavailable');
    const users = await pending.json();
    const reservations = await fetch(`${base}/rest/v1/orbit_private_file_reservations?select=user_id,file_key,updated_at&state=in.(pending,deleting)&updated_at=lt.${encodeURIComponent(cutoff)}&order=updated_at.asc&limit=25`, { headers });
    if (!reservations.ok) throw new Error('Reservations unavailable');
    const stale = await reservations.json();
    // Validate B2 connectivity even on an empty queue so the scheduled job
    // surfaces a bad key, missing capability or non-private bucket promptly.
    const b2res = await fetch('https://api.backblazeb2.com/b2api/v3/b2_authorize_account', { headers: { Authorization: `Basic ${btoa(`${id}:${key}`)}` } });
    if (!b2res.ok) throw new Error('B2 authorization failed');
    const b2 = await b2res.json(); const api = b2.apiInfo.storageApi.apiUrl + '/b2api/v3/'; const token = b2.authorizationToken;
    const buckets = await post(api + 'b2_list_buckets', token, { accountId: b2.accountId, bucketId });
    if (!(buckets.buckets || []).some((b) => b.bucketId === bucketId && b.bucketType === 'allPrivate')) throw new Error('Bucket not private');
    let completed = 0, failed = 0, reconciled = 0;
    for (const entry of stale) {
      try {
        if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(entry.user_id) || !entry.file_key.startsWith(entry.user_id + '/')) throw new Error('Invalid reservation');
        const page = await post(api + 'b2_list_file_names', token, { bucketId, prefix: entry.file_key, startFileName: entry.file_key, maxFileCount: 1 });
        const exists = page.files?.[0]?.fileName === entry.file_key && page.files[0].action === 'upload';
        const updated = await fetch(`${base}/rest/v1/rpc/orbit_reconcile_private_file`, { method: 'POST', headers, body: JSON.stringify({ p_user: entry.user_id, p_key: entry.file_key, p_updated: entry.updated_at, p_exists: !!exists }) });
        if (!updated.ok) throw new Error('Reconciliation failed');
        reconciled++;
      } catch { failed++; }
    }
    for (const entry of users) {
      try {
        const user = entry.user_id;
        if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(user)) throw new Error('Invalid user ID');
        // Re-list from the beginning after each batch, so deletions cannot cause
        // a pagination cursor to skip an older version or hide marker.
        let rounds = 0;
        while (true) {
          if (++rounds > 100) throw new Error('Too many versions');
          const page = await post(api + 'b2_list_file_versions', token, { bucketId, prefix: user + '/', maxFileCount: 100 });
          if (!page.files?.length) break;
          for (const file of page.files) {
            if (!file.fileName.startsWith(user + '/')) throw new Error('Unexpected prefix');
            await post(api + 'b2_delete_file_version', token, { fileName: file.fileName, fileId: file.fileId });
          }
        }
        const done = await fetch(`${base}/rest/v1/rpc/orbit_finish_private_file_deletion`, { method: 'POST', headers, body: JSON.stringify({ p_user: user }) });
        if (!done.ok) throw new Error('Outbox acknowledgement failed');
        completed++;
      } catch { failed++; }
    }
    return result({ completed, reconciled, failed }, failed ? 503 : 200);
  } catch { return result({ error: 'Maintenance failed; queued deletions will be retried.' }, 502); }
});
