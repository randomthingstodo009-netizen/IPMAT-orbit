// Server-side Microsoft Graph bridge for the OneDrive content library.
// No Graph access token, refresh token, upload URL, or OneDrive download URL is
// returned to the browser. The feature is inert until the documented server
// environment variables and Microsoft app registration are configured.
const MAX_UPLOAD = 500 * 1024 * 1024;
const MAX_CHUNK = 5_242_880; // 16 x 320 KiB; Graph resumable-upload chunk size.
const CHUNK_GRANULARITY = 327_680;
const GRAPH = 'https://graph.microsoft.com/v1.0';
const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, PUT, OPTIONS',
  'Access-Control-Allow-Headers': 'authorization, apikey, content-type, range, if-range, if-none-match, content-range, x-orbit-chunk-start, x-orbit-onedrive-scheduler-token',
  'Access-Control-Expose-Headers': 'content-range, accept-ranges, etag, content-length',
  'X-Content-Type-Options': 'nosniff',
};
const MIME_ALLOW = new Set([
  'application/pdf', 'application/json', 'text/plain', 'text/markdown', 'text/csv',
  'image/avif', 'image/gif', 'image/jpeg', 'image/png', 'image/webp',
  'video/mp4', 'video/webm', 'video/ogg', 'audio/mpeg', 'audio/mp4', 'audio/ogg',
  'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  'application/vnd.ms-excel', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  'application/vnd.ms-powerpoint', 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
]);
const env = (key: string) => (Deno.env.get(key) || '').trim();
const logDiagnostic = (event: string, details: Record<string, unknown> = {}) => {
  // Never log request URLs, OAuth parameters, response bodies, tokens, or user data.
  console.error(JSON.stringify({ component: 'onedrive-content', event, ...details }));
};
const safeProviderCode = (value: unknown) => typeof value === 'string' && /^[A-Za-z0-9_.-]{1,80}$/.test(value) ? value : undefined;
const json = (data: unknown, status = 200, headers: HeadersInit = {}) =>
  new Response(JSON.stringify(data), { status, headers: { ...CORS, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...headers } });
const unavailable = (status = 503) => json({ error: status === 404 ? 'Not found' : 'OneDrive content is temporarily unavailable.' }, status);
const hex = (bytes: Uint8Array) => Array.from(bytes, b => b.toString(16).padStart(2, '0')).join('');
const b64 = (bytes: Uint8Array) => btoa(String.fromCharCode(...bytes));
const unb64 = (value: string) => Uint8Array.from(atob(value), c => c.charCodeAt(0));

const REQUIRED_CONFIG = [
  'SUPABASE_URL', 'SUPABASE_SERVICE_ROLE_KEY', 'SUPABASE_ANON_KEY', 'MICROSOFT_CLIENT_ID',
  'MICROSOFT_CLIENT_SECRET', 'MICROSOFT_REDIRECT_URI', 'ONEDRIVE_DRIVE_ID',
  'ONEDRIVE_ROOT_FOLDER_ID', 'ONEDRIVE_TOKEN_ENCRYPTION_KEY',
];
function missingConfiguration() { return REQUIRED_CONFIG.filter(key => !env(key)); }
function configured() { return missingConfiguration().length === 0; }
function serviceHeaders(extra: Record<string, string> = {}) {
  const key = env('SUPABASE_SERVICE_ROLE_KEY');
  return { apikey: key, Authorization: 'Bearer ' + key, ...extra };
}
function restUrl(path: string) { return env('SUPABASE_URL').replace(/\/$/, '') + '/rest/v1/' + path; }
async function rest(path: string, init: RequestInit = {}) {
  const response = await fetch(restUrl(path), { ...init, headers: { ...serviceHeaders(), ...(init.headers as Record<string, string> || {}) } });
  if (!response.ok) {
    const endpoint = path.split('?')[0].slice(0, 100);
    logDiagnostic('supabase_rest_failed', {
      endpoint, method: init.method || 'GET', http_status: response.status,
      request_id: response.headers.get('sb-request-id') || response.headers.get('x-request-id') || undefined,
    });
  }
  return response;
}
async function stateGet(key: string): Promise<Record<string, unknown> | null> {
  const response = await rest('orbit_onedrive_private_state?state_key=eq.' + encodeURIComponent(key) + '&select=state_value');
  if (!response.ok) throw Error('state read');
  const rows = await response.json();
  return Array.isArray(rows) ? rows[0]?.state_value || null : null;
}
async function statePut(key: string, value: Record<string, unknown>) {
  const response = await rest('orbit_onedrive_private_state?on_conflict=state_key', {
    method: 'POST', headers: { 'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: JSON.stringify({ state_key: key, state_value: value, updated_at: new Date().toISOString() }),
  });
  if (!response.ok) throw Error('state write');
}
async function stateDelete(key: string) {
  const response = await rest('orbit_onedrive_private_state?state_key=eq.' + encodeURIComponent(key), { method: 'DELETE' });
  if (!response.ok) throw Error('state delete');
}

async function encryptionKey() {
  const raw = unb64(env('ONEDRIVE_TOKEN_ENCRYPTION_KEY'));
  if (raw.length !== 32) throw Error('encryption configuration');
  return await crypto.subtle.importKey('raw', raw, { name: 'AES-GCM' }, false, ['encrypt', 'decrypt']);
}
async function encryptSecret(value: string) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const bytes = new TextEncoder().encode(value);
  const encrypted = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await encryptionKey(), bytes);
  return { ciphertext: b64(new Uint8Array(encrypted)), iv: b64(iv) };
}
async function decryptSecret(ciphertext: string, iv: string) {
  const clear = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb64(iv) }, await encryptionKey(), unb64(ciphertext));
  return new TextDecoder().decode(clear);
}
async function privateSecretRead(key: string): Promise<string> {
  const record = await stateGet(key);
  if (!record || typeof record.ciphertext !== 'string' || typeof record.iv !== 'string') throw new OneDriveNotConnectedError();
  return await decryptSecret(record.ciphertext, record.iv);
}
async function privateSecretWrite(key: string, value: string) {
  const encrypted = await encryptSecret(value);
  await statePut(key, encrypted);
}

async function authenticate(req: Request) {
  const authorization = req.headers.get('Authorization') || '';
  if (!/^Bearer\s+\S+$/i.test(authorization)) return null;
  const response = await fetch(env('SUPABASE_URL').replace(/\/$/, '') + '/auth/v1/user', {
    headers: { apikey: env('SUPABASE_ANON_KEY'), Authorization: authorization },
  });
  if (!response.ok) return null;
  const user = await response.json();
  if (!user?.id || !user?.email || user.email_confirmed_at == null) return null;
  return { id: String(user.id), email: String(user.email).trim().toLowerCase() };
}
function allowedAdmin(email: string) {
  // Keep the original allowlist intact; optional additions can be managed
  // separately when the existing secret value is intentionally unavailable.
  const allowed = [env('ONEDRIVE_ADMIN_EMAILS'), env('ONEDRIVE_ADMIN_ADDITIONAL_EMAILS')]
    .flatMap(value => value.split(','))
    .map(value => value.trim().toLowerCase())
    .filter(Boolean);
  return allowed.includes(email);
}
async function requireAdmin(req: Request) {
  const user = await authenticate(req);
  if (!user || !allowedAdmin(user.email)) return null;
  return user;
}

class ReauthorizationRequiredError extends Error {
  constructor() { super('Microsoft authorization must be completed again'); this.name = 'ReauthorizationRequiredError'; }
}
class OneDriveNotConnectedError extends Error {
  constructor() { super('Microsoft account is not connected'); this.name = 'OneDriveNotConnectedError'; }
}
type MicrosoftErrorDiagnostics = {
  provider_code?: string;
  aadsts_code?: string;
  trace_id?: string;
  correlation_id?: string;
  provider_timestamp?: string;
  request_id?: string;
};
class MicrosoftClientConfigurationError extends Error {
  diagnostics: MicrosoftErrorDiagnostics;
  constructor(diagnostics: MicrosoftErrorDiagnostics) {
    super('Microsoft rejected the application credentials');
    this.name = 'MicrosoftClientConfigurationError';
    this.diagnostics = diagnostics;
  }
}
function safeFailure(error: unknown) {
  if (error instanceof MicrosoftClientConfigurationError) {
    logDiagnostic('microsoft_client_configuration_rejected', error.diagnostics);
    return json({
      error: 'Microsoft rejected the Orbit app credentials. Verify MICROSOFT_CLIENT_ID and MICROSOFT_CLIENT_SECRET in Supabase and check the app secret expiration in Microsoft Entra. Do not replace ONEDRIVE_TOKEN_ENCRYPTION_KEY.',
      reason: 'microsoft_client_configuration',
      ...error.diagnostics,
    }, 502);
  }
  const reason = error instanceof ReauthorizationRequiredError ? 'reauthorization_required' : error instanceof OneDriveNotConnectedError ? 'not_connected' : 'internal_error';
  logDiagnostic('admin_operation_failed', { reason });
  if (error instanceof ReauthorizationRequiredError) {
    return json({ error: 'The Microsoft connection expired or was revoked. An authorized Orbit administrator must connect Microsoft again.' }, 503);
  }
  if (error instanceof OneDriveNotConnectedError) {
    return json({ error: 'OneDrive is not connected yet. An authorized Orbit administrator must connect the Microsoft account.' }, 503);
  }
  return unavailable(502);
}
async function microsoftErrorDiagnostics(response: Response): Promise<MicrosoftErrorDiagnostics> {
  const diagnostics: MicrosoftErrorDiagnostics = {
    request_id: response.headers.get('request-id') || response.headers.get('client-request-id') || response.headers.get('x-ms-request-id') || undefined,
  };
  try {
    const body = await response.clone().json();
    diagnostics.provider_code = safeProviderCode(body?.error?.code || body?.error || body?.suberror);
    const description = typeof body?.error_description === 'string' ? body.error_description : '';
    const codeFromDescription = description.match(/\bAADSTS\d{6,}\b/i)?.[0];
    const codeFromList = Array.isArray(body?.error_codes) ? body.error_codes.find((code: unknown) => /^\d{6,}$/.test(String(code))) : undefined;
    diagnostics.aadsts_code = safeProviderCode(codeFromDescription || (codeFromList ? 'AADSTS' + String(codeFromList) : undefined));
    const safeId = (value: unknown) => typeof value === 'string' && /^[A-Fa-f0-9-]{16,64}$/.test(value) ? value : undefined;
    diagnostics.trace_id = safeId(body?.trace_id) || safeId(description.match(/Trace ID:\s*([A-Fa-f0-9-]{16,64})/i)?.[1]);
    diagnostics.correlation_id = safeId(body?.correlation_id) || safeId(description.match(/Correlation ID:\s*([A-Fa-f0-9-]{16,64})/i)?.[1]);
    const timestamp = typeof body?.timestamp === 'string' ? body.timestamp : description.match(/Timestamp:\s*([0-9T:.Z+-]+)/i)?.[1];
    if (timestamp && Number.isFinite(Date.parse(timestamp))) diagnostics.provider_timestamp = new Date(timestamp).toISOString();
  } catch { /* Keep only safe request ID headers when the body is not JSON. */ }
  return diagnostics;
}
async function microsoftErrorCode(response: Response): Promise<string | undefined> {
  return (await microsoftErrorDiagnostics(response)).provider_code;
}
async function graphToken(forceRefresh = false): Promise<string> {
  const current = await stateGet('graph_access_token');
  const expiresAt = Number(current?.expires_at || 0);
  if (!forceRefresh && typeof current?.ciphertext === 'string' && expiresAt > Date.now() + 60_000) {
    return await decryptSecret(current.ciphertext, String(current.iv || ''));
  }
  const refresh = await privateSecretRead('graph_refresh_token');
  const form = new URLSearchParams({
    client_id: env('MICROSOFT_CLIENT_ID'), client_secret: env('MICROSOFT_CLIENT_SECRET'),
    grant_type: 'refresh_token', refresh_token: refresh,
    scope: 'offline_access User.Read Files.ReadWrite',
  });
  let response: Response;
  try {
    response = await fetch('https://login.microsoftonline.com/consumers/oauth2/v2.0/token', {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: form,
    });
  } catch {
    logDiagnostic('microsoft_token_network_error');
    throw Error('Microsoft authorization service unavailable');
  }
  if (!response.ok) {
    const diagnostics = await microsoftErrorDiagnostics(response);
    logDiagnostic('microsoft_token_refresh_failed', { http_status: response.status, ...diagnostics });
    if (diagnostics.provider_code === 'invalid_client') throw new MicrosoftClientConfigurationError(diagnostics);
    if (diagnostics.provider_code === 'invalid_grant' || diagnostics.provider_code === 'interaction_required') {
      throw new ReauthorizationRequiredError();
    }
    // Do not turn an arbitrary HTTP 401 (especially invalid_client) into a
    // false "not connected" diagnosis. Only invalid_grant means reauthorize.
    throw Error('Microsoft token refresh failed');
  }
  let token: any;
  try { token = await response.json(); } catch {
    logDiagnostic('microsoft_token_response_invalid', { http_status: response.status });
    throw Error('Microsoft token response invalid');
  }
  const expiresIn = Number(token?.expires_in);
  if (typeof token?.access_token !== 'string' || !token.access_token || !Number.isFinite(expiresIn) || expiresIn <= 0) {
    logDiagnostic('microsoft_token_response_invalid', { http_status: response.status });
    throw Error('Microsoft token response invalid');
  }
  // Microsoft can omit a replacement refresh token in some responses. Keep the
  // still-valid encrypted token instead of turning that response into logout.
  if (typeof token.refresh_token === 'string' && token.refresh_token) {
    await privateSecretWrite('graph_refresh_token', token.refresh_token);
  }
  const encryptedAccess = await encryptSecret(token.access_token);
  await statePut('graph_access_token', { ...encryptedAccess, expires_at: Date.now() + expiresIn * 1000 });
  return token.access_token;
}
async function graphFetch(url: string, init: RequestInit = {}, retry = true): Promise<Response> {
  const token = await graphToken();
  const response = await fetch(url, { ...init, headers: { Authorization: 'Bearer ' + token, ...(init.headers as Record<string, string> || {}) } });
  if (response.status === 401 && retry) {
    logDiagnostic('graph_access_token_rejected', { http_status: response.status,
      request_id: response.headers.get('request-id') || response.headers.get('client-request-id') || undefined });
    await graphToken(true);
    return await graphFetch(url, init, false);
  }
  if (!response.ok) {
    logDiagnostic('microsoft_graph_request_failed', {
      http_status: response.status, ...await microsoftErrorDiagnostics(response),
      retry_after: response.headers.get('retry-after') || undefined,
    });
  }
  return response;
}
function graphUrl(path: string) { return GRAPH + path; }
function driveId() { return encodeURIComponent(env('ONEDRIVE_DRIVE_ID')); }
function rootId() { return encodeURIComponent(env('ONEDRIVE_ROOT_FOLDER_ID')); }
function validMicrosoftRedirectUri(value: string) {
  try {
    const redirect = new URL(value);
    return redirect.protocol === 'https:' && !!redirect.host && !redirect.username && !redirect.password && !redirect.search && !redirect.hash;
  } catch { return false; }
}
function callbackMatchesMicrosoftRedirect(callback: URL) {
  try {
    const expected = new URL(env('MICROSOFT_REDIRECT_URI'));
    return expected.protocol === 'https:' && expected.origin === callback.origin && expected.pathname === callback.pathname;
  } catch { return false; }
}

async function handleOAuthStart(req: Request) {
  let phase = 'admin_identity';
  try {
    const admin = await requireAdmin(req);
    if (!admin) return json({ error: 'Sign in as an authorized content administrator.' }, 403);
    phase = 'configuration';
    const missing = missingConfiguration();
    if (missing.length) return json({ error: 'OneDrive server setup is incomplete. Missing: ' + missing.join(', ') }, 503);
    const redirectUri = env('MICROSOFT_REDIRECT_URI');
    if (!validMicrosoftRedirectUri(redirectUri)) {
      logDiagnostic('microsoft_redirect_uri_invalid');
      return json({ error: 'MICROSOFT_REDIRECT_URI must be the exact HTTPS Edge Function callback URL, with no query or fragment.', reason: 'redirect_uri_configuration' }, 503);
    }
    phase = 'pkce_generation';
    const state = b64(crypto.getRandomValues(new Uint8Array(32))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/g, '');
    const verifier = b64(crypto.getRandomValues(new Uint8Array(48))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/g, '');
    const challengeBytes = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(verifier)));
    const stateHash = hex(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(state))));
    phase = 'oauth_state_persistence';
    const insert = await rest('orbit_onedrive_oauth_states', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify({ state_hash: stateHash, code_verifier: verifier, initiated_by: admin.id, expires_at: new Date(Date.now() + 30 * 60_000).toISOString() }),
    });
    if (!insert.ok) {
      logDiagnostic('oauth_state_insert_failed', {
        http_status: insert.status,
        request_id: insert.headers.get('sb-request-id') || insert.headers.get('x-request-id') || undefined,
      });
      return json({ error: 'Orbit could not create the secure Microsoft sign-in session. Check the Supabase OAuth-state table and service-role access.' }, 502);
    }
    phase = 'authorization_url';
    const authorize = new URL('https://login.microsoftonline.com/consumers/oauth2/v2.0/authorize');
    authorize.search = new URLSearchParams({ client_id: env('MICROSOFT_CLIENT_ID'), response_type: 'code', response_mode: 'query',
      redirect_uri: redirectUri, scope: 'offline_access User.Read Files.ReadWrite', state,
      code_challenge: b64(challengeBytes).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/g, ''), code_challenge_method: 'S256' }).toString();
    return json({ authorizeUrl: authorize.toString() });
  } catch (error) {
    const errorName = error instanceof Error ? safeProviderCode(error.name) : undefined;
    logDiagnostic('oauth_start_unhandled_failure', { phase, error_name: errorName });
    const messages: Record<string, string> = {
      admin_identity: 'Orbit could not verify your administrator session. Sign out of Orbit, sign back in as the authorized content administrator, and try again.',
      configuration: 'OneDrive server setup is incomplete. Check the required Supabase function secrets.',
      pkce_generation: 'Orbit could not initialize the secure Microsoft sign-in challenge.',
      oauth_state_persistence: 'Orbit could not save the secure Microsoft sign-in state in Supabase.',
      authorization_url: 'Orbit could not prepare the Microsoft authorization request.',
    };
    return json({ error: messages[phase] || 'Orbit could not start Microsoft sign-in.', reason: phase }, 502);
  }
}
async function consumeOAuthState(stateHash: string) {
  const deletion = await rest('orbit_onedrive_oauth_states?state_hash=eq.' + stateHash, { method: 'DELETE' });
  if (!deletion.ok) {
    logDiagnostic('oauth_state_consume_failed', {
      http_status: deletion.status,
      request_id: deletion.headers.get('sb-request-id') || deletion.headers.get('x-request-id') || undefined,
    });
  }
}
async function handleOAuthCallback(url: URL) {
  if (!callbackMatchesMicrosoftRedirect(url)) {
    logDiagnostic('microsoft_redirect_uri_mismatch');
    return json({ error: 'Microsoft returned to a callback URI that does not match MICROSOFT_REDIRECT_URI. Verify the exact HTTPS URI in Supabase and Microsoft Entra.', reason: 'redirect_uri_mismatch' }, 400);
  }
  const providerError = safeProviderCode(url.searchParams.get('error'));
  if (providerError) {
    const diagnosticBody = new Response(JSON.stringify({
      error: providerError,
      error_description: (url.searchParams.get('error_description') || '').slice(0, 4000),
      error_codes: (url.searchParams.get('error_codes') || '').split(/[ ,]+/).filter(Boolean).slice(0, 5),
      trace_id: url.searchParams.get('trace_id') || '',
      correlation_id: url.searchParams.get('correlation_id') || '',
      timestamp: url.searchParams.get('timestamp') || '',
    }), { headers: { 'Content-Type': 'application/json' } });
    const diagnostics = await microsoftErrorDiagnostics(diagnosticBody);
    logDiagnostic('microsoft_oauth_authorization_failed', diagnostics);
    return json({
      error: providerError === 'access_denied' ? 'Microsoft sign-in was cancelled. Return to Orbit and connect again when ready.' : 'Microsoft sign-in did not complete. Check the safe Microsoft diagnostic code and retry.',
      reason: providerError === 'access_denied' ? 'microsoft_authorization_denied' : 'microsoft_authorization_failed',
      ...diagnostics,
    }, 400);
  }
  const code = url.searchParams.get('code') || '', state = url.searchParams.get('state') || '';
  if (!code || !state || code.length > 4096 || state.length > 256) {
    logDiagnostic('microsoft_oauth_callback_parameters_invalid', { has_code: !!code, has_state: !!state });
    return json({ error: 'Microsoft returned an incomplete sign-in response. Start Connect Microsoft account again from Orbit.', reason: 'callback_parameters_invalid' }, 400);
  }
  const stateHash = hex(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(state))));
  const read = await rest('orbit_onedrive_oauth_states?state_hash=eq.' + stateHash + '&select=code_verifier,initiated_by,expires_at');
  if (!read.ok) return json({ error: 'Supabase could not read the pending Microsoft sign-in state. Retry Connect from Orbit.', reason: 'oauth_state_read_failed' }, 503);
  const rows = await read.json(), row = rows?.[0];
  if (!row || typeof row.code_verifier !== 'string' || !row.code_verifier || typeof row.initiated_by !== 'string') {
    // A mismatch is not allowed to delete any state: it may belong to a newer
    // sign-in attempt. Keep all valid pending states available for their owner.
    logDiagnostic('oauth_state_not_found');
    return json({ error: 'This callback has no matching pending sign-in. Return to Orbit and start Connect Microsoft account again; do not reopen an old callback page.', reason: 'oauth_state_not_found' }, 400);
  }
  const expiresAt = Date.parse(row.expires_at);
  if (!Number.isFinite(expiresAt) || expiresAt <= Date.now()) {
    await consumeOAuthState(stateHash);
    logDiagnostic('oauth_state_expired');
    return json({ error: 'This Microsoft sign-in expired. Return to Orbit and start Connect Microsoft account again.', reason: 'oauth_state_expired' }, 400);
  }
  const redirectUri = env('MICROSOFT_REDIRECT_URI');
  if (!validMicrosoftRedirectUri(redirectUri)) {
    logDiagnostic('microsoft_redirect_uri_invalid');
    return json({ error: 'MICROSOFT_REDIRECT_URI must be the exact HTTPS Edge Function callback URL.', reason: 'redirect_uri_configuration' }, 503);
  }
  const form = new URLSearchParams({ client_id: env('MICROSOFT_CLIENT_ID'), client_secret: env('MICROSOFT_CLIENT_SECRET'),
    grant_type: 'authorization_code', code, redirect_uri: redirectUri, code_verifier: row.code_verifier,
    scope: 'offline_access User.Read Files.ReadWrite' });
  let response: Response;
  try {
    response = await fetch('https://login.microsoftonline.com/consumers/oauth2/v2.0/token', {
      method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: form,
    });
  } catch {
    logDiagnostic('microsoft_oauth_exchange_network_error');
    return json({ error: 'Orbit could not reach Microsoft to exchange the authorization code. Your pending sign-in has not been consumed; retry the callback once, or restart Connect.', reason: 'token_exchange_network_error' }, 502);
  }
  if (!response.ok) {
    const diagnostics = await microsoftErrorDiagnostics(response);
    logDiagnostic('microsoft_oauth_exchange_failed', { http_status: response.status, ...diagnostics });
    if (diagnostics.provider_code === 'invalid_client') {
      return json({
        error: 'Microsoft rejected the Orbit app credentials. Verify MICROSOFT_CLIENT_ID and MICROSOFT_CLIENT_SECRET in Supabase and check the app secret expiration in Microsoft Entra. Do not replace ONEDRIVE_TOKEN_ENCRYPTION_KEY.',
        reason: 'microsoft_client_configuration', ...diagnostics,
      }, 502);
    }
    if (diagnostics.provider_code === 'invalid_grant') {
      return json({ error: 'Microsoft rejected this authorization code as expired or already used. Start Connect Microsoft account again from Orbit.', reason: 'authorization_code_invalid', ...diagnostics }, 400);
    }
    return json({ error: 'Microsoft rejected the authorization-code exchange. Check the safe provider diagnostics and retry with a new Orbit sign-in.', reason: 'microsoft_token_exchange_failed', ...diagnostics }, 502);
  }
  let token: any;
  try { token = await response.json(); } catch {
    logDiagnostic('microsoft_oauth_token_response_invalid', { http_status: response.status });
    return json({ error: 'Microsoft returned an invalid token response. The pending state is retained until expiry; restart Connect if retrying fails.', reason: 'token_response_invalid' }, 502);
  }
  const expiresIn = Number(token?.expires_in);
  if (typeof token?.refresh_token !== 'string' || !token.refresh_token || typeof token?.access_token !== 'string' || !token.access_token || !Number.isFinite(expiresIn) || expiresIn <= 0) {
    logDiagnostic('microsoft_oauth_token_response_invalid', { http_status: response.status });
    return json({ error: 'Microsoft did not return the required access and refresh tokens. Check delegated offline_access consent and start Connect again.', reason: 'token_response_invalid' }, 502);
  }
  // Microsoft has accepted the one-use authorization code. Consume only now;
  // invalid_client/network failures above leave the valid state until expiry.
  await consumeOAuthState(stateHash);
  // Fail fast when consent belongs to a different account or the configured
  // root is missing/not a folder. Never persist a token for the wrong library.
  const accountDrive = await fetch(graphUrl('/me/drive?$select=id,driveType'), { headers: { Authorization: 'Bearer ' + token.access_token } });
  if (!accountDrive.ok) {
    logDiagnostic('microsoft_account_drive_check_failed', { http_status: accountDrive.status,
      ...await microsoftErrorDiagnostics(accountDrive) });
    return json({ error: 'Microsoft authentication succeeded, but Graph could not verify the account drive. Check Files.ReadWrite/User.Read consent and retry Connect.', reason: 'microsoft_account_drive_check_failed' }, 502);
  }
  const accountDriveInfo = await accountDrive.json();
  if (String(accountDriveInfo?.id || '') !== env('ONEDRIVE_DRIVE_ID')) {
    logDiagnostic('onedrive_drive_mismatch', { drive_type: safeProviderCode(accountDriveInfo?.driveType) });
    return json({ error: 'The Microsoft account you selected does not own the configured Orbit OneDrive library. Ask the content administrator to verify the connected account and library.' }, 409);
  }
  const rootResponse = await fetch(graphUrl(`/drives/${driveId()}/items/${rootId()}?$select=id,name,folder`), {
    headers: { Authorization: 'Bearer ' + token.access_token },
  });
  if (!rootResponse.ok) {
    logDiagnostic('onedrive_root_check_failed', { http_status: rootResponse.status,
      ...await microsoftErrorDiagnostics(rootResponse) });
    return json({ error: 'The configured Orbit OneDrive folder could not be opened. Ask the content administrator to verify the library folder and Graph permissions.', reason: 'onedrive_root_check_failed' }, 409);
  }
  const rootFolder = await rootResponse.json();
  if (String(rootFolder?.id || '') !== env('ONEDRIVE_ROOT_FOLDER_ID') || !rootFolder?.folder) {
    logDiagnostic('onedrive_root_check_invalid', { is_folder: !!rootFolder?.folder });
    return json({ error: 'The configured Orbit OneDrive library root is not a folder. Ask the content administrator to verify the folder configuration.' }, 409);
  }
  try {
    await privateSecretWrite('graph_refresh_token', token.refresh_token);
    const encryptedAccess = await encryptSecret(token.access_token);
    await statePut('graph_access_token', { ...encryptedAccess, expires_at: Date.now() + expiresIn * 1000 });
  } catch {
    logDiagnostic('microsoft_token_persistence_failed');
    return json({ error: 'Microsoft consent and folder checks succeeded, but Orbit could not securely store the tokens. Check the existing encryption key format and Supabase private-state permissions.', reason: 'token_persistence_failed' }, 503);
  }
  const appUrl = env('ONEDRIVE_APP_URL');
  if (!appUrl || !/^https:\/\//.test(appUrl)) return json({ connected: true, message: 'Microsoft account connected. Return to the Orbit site.' });
  const redirect = new URL(appUrl);
  redirect.searchParams.set('onedrive', 'connected');
  return Response.redirect(redirect.toString(), 303);
}

function safeRelativePath(rootPath: string, parentPath: string, name: string) {
  // Graph parentReference.path may spell the same drive root as either
  // /drive/root:/... or /drives/{id}/root:/.... Compare the path below root:
  // instead of relying on the collection prefix being identical.
  const root = rootPath.split('root:').pop()?.replace(/\/$/, '') || '';
  const parent = String(parentPath || '');
  const parentBelowRoot = parent.split('root:').pop() || '';
  if (!root || !(parentBelowRoot === root || parentBelowRoot.startsWith(root + '/'))) return null;
  const relativeParent = parentBelowRoot.slice(root.length).replace(/^\/+/, '');
  const safeName = String(name || '').replace(/[\\/\u0000-\u001f]/g, '').trim();
  if (!safeName || safeName === '.' || safeName === '..') return null;
  return [relativeParent, safeName].filter(Boolean).join('/');
}
async function syncDelta() {
  const configuredDrive = driveId(), root = env('ONEDRIVE_ROOT_PATH') || '/drive/root:/IPMAT Orbit';
  if (!configuredDrive || !rootId()) throw Error('OneDrive storage is not configured');
  const saved = await stateGet('delta_url');
  const initial = graphUrl(`/drives/${configuredDrive}/items/${rootId()}/delta?$select=id,name,parentReference,file,folder,size,eTag,deleted,lastModifiedDateTime`);
  let next = typeof saved?.url === 'string' && saved.url ? saved.url : initial;
  let processed = 0, pages = 0, complete = false, resetExpiredCursor = false;
  while (next && pages < 20) {
    if (!next.startsWith(GRAPH + '/')) throw Error('Invalid Graph cursor');
    const response = await graphFetch(next);
    if ((response.status === 410 || response.status === 404) && !resetExpiredCursor && next !== initial) {
      await stateDelete('delta_url'); next = initial; resetExpiredCursor = true; continue;
    }
    if (!response.ok) throw Error('OneDrive sync unavailable');
    const payload = await response.json();
    if (!Array.isArray(payload.value) || payload.value.length > 10000) throw Error('Invalid Graph delta response');
    for (const item of payload.value) {
      if (!item?.id) continue;
      const id = String(item.id);
      if (item.deleted) {
        await rest('orbit_onedrive_items?drive_item_id=eq.' + encodeURIComponent(id), {
          method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' },
          body: JSON.stringify({ is_deleted: true, is_published: false, synced_at: new Date().toISOString() }),
        });
        continue;
      }
      const relativePath = safeRelativePath(root, item.parentReference?.path, item.name);
      if (!relativePath) {
        // A previously cataloged item moved outside the configured public root
        // must stop being served, not merely disappear from future delta pages.
        await rest('orbit_onedrive_items?drive_item_id=eq.' + encodeURIComponent(id), {
          method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' },
          body: JSON.stringify({ is_deleted: true, is_published: false, synced_at: new Date().toISOString() }),
        });
        continue;
      }
      const category = relativePath.includes('/') ? relativePath.slice(0, relativePath.lastIndexOf('/')) : '';
      const row = {
        drive_item_id: id, parent_drive_item_id: item.parentReference?.id || null,
        name: String(item.name || '').slice(0, 255), relative_path: relativePath.slice(0, 1024),
        category: category.slice(0, 512), mime_type: String(item.file?.mimeType || 'application/octet-stream').slice(0, 160),
        size_bytes: Number.isSafeInteger(item.size) && item.size >= 0 ? item.size : 0,
        etag: typeof item.eTag === 'string' ? item.eTag.slice(0, 512) : null,
        is_folder: !!item.folder, is_deleted: false, modified_at: item.lastModifiedDateTime || null,
        synced_at: new Date().toISOString(),
      };
      const upsert = await rest('orbit_onedrive_items?on_conflict=drive_item_id', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(row),
      });
      if (!upsert.ok) throw Error('Catalog synchronization failed');
      processed++;
    }
    pages++;
    if (typeof payload['@odata.nextLink'] === 'string') next = payload['@odata.nextLink'];
    else if (typeof payload['@odata.deltaLink'] === 'string') {
      await statePut('delta_url', { url: payload['@odata.deltaLink'] }); next = ''; complete = true;
    } else throw Error('Graph delta cursor missing');
  }
  if (!complete && next) await statePut('delta_url', { url: next });
  await statePut('last_sync', { at: new Date().toISOString(), processed, pages, complete });
  return { ok: true, processed, pages, complete };
}

async function catalog() {
  const response = await rest('orbit_onedrive_items?select=public_id,name,relative_path,category,mime_type,size_bytes,etag,is_folder,modified_at&is_published=eq.true&is_deleted=eq.false&is_folder=eq.false&order=category.asc,name.asc&limit=1000');
  if (!response.ok) throw Error('catalog unavailable');
  const rows = await response.json();
  return json({ items: (rows || []).filter((r: any) => MIME_ALLOW.has(String(r.mime_type || '').toLowerCase()) && Number(r.size_bytes) <= MAX_UPLOAD) });
}
async function serveFile(req: Request, id: string) {
  if (!/^[0-9a-f-]{36}$/i.test(id)) return unavailable(404);
  const lookup = await rest('orbit_onedrive_items?public_id=eq.' + id + '&is_published=eq.true&is_deleted=eq.false&is_folder=eq.false&select=drive_item_id,name,mime_type,size_bytes,etag&limit=1');
  if (!lookup.ok) return unavailable(503);
  const row = (await lookup.json())?.[0];
  if (!row || !MIME_ALLOW.has(String(row.mime_type || '').toLowerCase()) || row.size_bytes > MAX_UPLOAD) return unavailable(404);
  const etag = typeof row.etag === 'string' ? row.etag : '';
  if (etag && req.headers.get('If-None-Match') === etag) return new Response(null, { status: 304, headers: { ...CORS, ETag: etag, 'Cache-Control': 'public, max-age=0, s-maxage=30, stale-while-revalidate=30' } });
  const drive = driveId(), itemId = encodeURIComponent(String(row.drive_item_id));
  const headers: Record<string, string> = {};
  const range = req.headers.get('Range');
  if (range && /^bytes=\d*-\d*(?:,bytes=\d*-\d*)?$/.test(range) && range.length < 128) headers.Range = range;
  const response = await graphFetch(graphUrl(`/drives/${drive}/items/${itemId}/content`), { headers });
  if (![200, 206].includes(response.status) || !response.body) return unavailable(response.status === 404 ? 404 : 502);
  const type = String(row.mime_type).toLowerCase();
  const inline = type === 'application/pdf' || type.startsWith('image/') || type.startsWith('video/') || type.startsWith('audio/') || type.startsWith('text/');
  const safeName = String(row.name).replace(/[\r\n"\\]/g, '_').slice(0, 180);
  const outHeaders = new Headers({ ...CORS, 'Content-Type': type, 'X-Content-Type-Options': 'nosniff',
    'Content-Disposition': `${inline ? 'inline' : 'attachment'}; filename="${safeName}"`,
    'Cache-Control': 'public, max-age=0, s-maxage=30, stale-while-revalidate=30' });
  if (etag) outHeaders.set('ETag', etag);
  for (const name of ['Content-Range', 'Accept-Ranges', 'Content-Length']) {
    const value = response.headers.get(name); if (value && /^[\x20-\x7e]{1,160}$/.test(value)) outHeaders.set(name, value);
  }
  return new Response(response.body, { status: response.status, headers: outHeaders });
}

async function claimPublicSync(): Promise<boolean> {
  const response = await rest('rpc/orbit_onedrive_claim_public_sync', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{}',
  });
  if (!response.ok) throw Error('Could not claim OneDrive sync lease');
  return await response.json() === true;
}
async function ensureSubscription() {
  const current = await stateGet('graph_subscription');
  if (typeof current?.id === 'string' && Date.parse(String(current.expiration || '')) > Date.now() + 20 * 60_000) {
    return { ok: true, expiration: current.expiration };
  }
  return await createOrRenewSubscription();
}
async function automaticSync() {
  if (!await claimPublicSync()) return { ok: true, skipped: true };
  const result = await syncDelta();
  try { await ensureSubscription(); } catch { /* Delta polling still works without an active Graph webhook. */ }
  return result;
}

// Webhooks are an optimization: delta polling is the source of truth. A missing
// webhook secret or Graph subscription failure must never turn a successful
// explicit sync into the generic "temporarily unavailable" response.
async function syncWithOptionalSubscription() {
  const result = await syncDelta();
  try {
    return { ...result, subscription: await createOrRenewSubscription() };
  } catch {
    logDiagnostic('optional_subscription_setup_failed');
    return { ...result, subscription: { ok: false, optional: true } };
  }
}

async function createOrRenewSubscription() {
  const notificationUrl = env('ONEDRIVE_NOTIFICATION_URL') || env('SUPABASE_URL').replace(/\/$/, '') + '/functions/v1/onedrive-content?webhook=1';
  const clientState = env('ONEDRIVE_WEBHOOK_CLIENT_STATE');
  if (!clientState || clientState.length < 24 || clientState.length > 128) throw Error('Webhook state not configured');
  const current = await stateGet('graph_subscription');
  const expiration = new Date(Date.now() + 60 * 60 * 1000).toISOString();
  const body = { changeType: 'created,updated,deleted', notificationUrl,
    resource: `/drives/${driveId()}/items/${rootId()}`, expirationDateTime: expiration, clientState };
  let response: Response;
  if (typeof current?.id === 'string' && Date.parse(String(current.expiration || '')) > Date.now()) {
    response = await graphFetch(graphUrl('/subscriptions/' + encodeURIComponent(current.id)), { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ expirationDateTime: expiration }) });
  } else {
    if (typeof current?.id === 'string') {
      await graphFetch(graphUrl('/subscriptions/' + encodeURIComponent(current.id)), { method: 'DELETE' });
    }
    response = await graphFetch(graphUrl('/subscriptions'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  }
  if (!response.ok) throw Error('Subscription setup unavailable');
  const saved = await response.json();
  await statePut('graph_subscription', { id: saved.id, expiration: saved.expirationDateTime });
  return { ok: true, expiration: saved.expirationDateTime };
}
function sameSecret(a: string, b: string) {
  if (!a || a.length !== b.length) return false;
  let value = 0; for (let i = 0; i < a.length; i++) value |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return value === 0;
}
async function handle(req: Request) {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  const url = new URL(req.url);
  const validationToken = url.searchParams.get('validationToken');
  if (req.method === 'GET' && validationToken) return new Response(validationToken, { status: 200, headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' } });
  const action = url.searchParams.get('action') || 'catalog';
  // A browser address-bar visit is always GET. Do not disguise write actions
  // invoked with the wrong method as an outage; mutations require POST.
  const postOnlyActions = new Set(['sync', 'maintain', 'publish', 'upload-start', 'upload-chunk', 'delete']);
  if (postOnlyActions.has(action) && req.method !== 'POST') {
    const message = action === 'sync'
      ? 'Sync requires an authorized POST request. Sign in to Orbit and use Study resources → Content administration → Sync OneDrive.'
      : 'This OneDrive action requires POST.';
    return json({ error: message }, 405, { Allow: 'POST' });
  }
  if (req.method === 'GET' && action === 'connection-status') {
    const admin = await requireAdmin(req);
    if (!admin) return json({ error: 'Forbidden' }, 403);
    const missing = missingConfiguration();
    if (missing.length) return json({ configured: false, connected: false, missingConfiguration: missing });
    let refreshStored = false;
    try { refreshStored = !!(await stateGet('graph_refresh_token')); }
    catch { logDiagnostic('connection_status_state_read_failed'); return json({ configured: true, connected: false, reason: 'backend_state_unavailable' }); }
    if (!refreshStored) return json({ configured: true, connected: false, reason: 'microsoft_authorization_required' });
    try {
      await graphToken();
      const accountDrive = await graphFetch(graphUrl('/me/drive?$select=id,driveType'));
      if (!accountDrive.ok) return json({ configured: true, connected: false, reason: 'microsoft_account_unavailable', httpStatus: accountDrive.status });
      const account = await accountDrive.json();
      if (String(account?.id || '') !== env('ONEDRIVE_DRIVE_ID')) return json({ configured: true, connected: false, reason: 'configured_drive_mismatch' });
      const rootResponse = await graphFetch(graphUrl(`/drives/${driveId()}/items/${rootId()}?$select=id,folder`));
      if (!rootResponse.ok) return json({ configured: true, connected: false, reason: 'configured_root_unavailable', httpStatus: rootResponse.status });
      const root = await rootResponse.json();
      if (String(root?.id || '') !== env('ONEDRIVE_ROOT_FOLDER_ID') || !root?.folder) return json({ configured: true, connected: false, reason: 'configured_root_invalid' });
      return json({ configured: true, connected: true, driveVerified: true, rootFolderVerified: true });
    } catch (error) {
      const reauthorizationRequired = error instanceof ReauthorizationRequiredError;
      if (error instanceof MicrosoftClientConfigurationError) {
        logDiagnostic('connection_status_failed', { reason: 'microsoft_client_configuration', ...error.diagnostics });
        return json({ configured: true, connected: false, reason: 'microsoft_client_configuration', error: 'Microsoft rejected the configured app credentials. Verify the existing Client ID/Secret and app-secret expiration; do not replace the token encryption key.', ...error.diagnostics });
      }
      logDiagnostic('connection_status_failed', { reason: reauthorizationRequired ? 'reauthorization_required' : 'provider_or_storage_error' });
      return json({ configured: true, connected: false, reason: reauthorizationRequired ? 'reauthorization_required' : error instanceof OneDriveNotConnectedError ? 'microsoft_authorization_required' : 'provider_or_storage_error' });
    }
  }
  if (!configured()) {
    const missing = missingConfiguration();
    if (action === 'connect') {
      logDiagnostic('oauth_start_configuration_missing', { missing_configuration: missing });
      return json({ error: 'OneDrive server setup is incomplete.', missingConfiguration: missing }, 503);
    }
    return unavailable(503);
  }

  if (url.searchParams.get('webhook') === '1' && req.method === 'POST') {
    let body: any; try { body = await req.json(); } catch { return unavailable(400); }
    const expected = env('ONEDRIVE_WEBHOOK_CLIENT_STATE');
    if (!expected || !Array.isArray(body.value) || body.value.length > 100 || !body.value.every((n: any) => sameSecret(String(n.clientState || ''), expected))) return unavailable(403);
    const work = automaticSync().catch(() => undefined);
    const runtime = (globalThis as any).EdgeRuntime;
    if (runtime?.waitUntil) runtime.waitUntil(work); else void work;
    return new Response(null, { status: 202, headers: CORS });
  }

  if (req.method === 'GET' && url.searchParams.has('code')) return await handleOAuthCallback(url);
  if (req.method === 'POST' && action === 'connect') return await handleOAuthStart(req);
  if (req.method === 'GET' && action === 'connect') return await handleOAuthStart(req);
  if (req.method === 'GET' && action === 'catalog') {
    // On-demand delta discovery keeps the public catalog current without a
    // required external cron. The database lease coalesces concurrent visitors.
    try { await automaticSync(); } catch (error) {
      const reason = error instanceof MicrosoftClientConfigurationError ? 'microsoft_client_configuration'
        : error instanceof ReauthorizationRequiredError ? 'reauthorization_required'
        : error instanceof OneDriveNotConnectedError ? 'not_connected' : 'provider_or_storage_error';
      logDiagnostic('automatic_sync_failed', {
        reason,
        ...(error instanceof MicrosoftClientConfigurationError ? error.diagnostics : {}),
      });
      /* Existing published catalog remains available during Graph outages. */
    }
    try { return await catalog(); } catch { return unavailable(502); }
  }
  if (req.method === 'GET' && action === 'file') {
    try { return await serveFile(req, url.searchParams.get('id') || ''); }
    catch (error) { return safeFailure(error); }
  }
  if (req.method === 'GET' && action === 'admin-status') {
    const admin = await requireAdmin(req);
    return json({ isAdmin: !!admin });
  }
  if (req.method === 'GET' && action === 'admin-list') {
    const admin = await requireAdmin(req); if (!admin) return json({ error: 'Forbidden' }, 403);
    const response = await rest('orbit_onedrive_items?select=public_id,name,relative_path,category,mime_type,size_bytes,etag,is_folder,is_published,is_deleted,modified_at&order=relative_path.asc&limit=1000');
    if (!response.ok) return unavailable(502);
    return json({ items: await response.json() });
  }
  if (req.method === 'POST' && action === 'maintain') {
    const supplied = req.headers.get('x-orbit-onedrive-scheduler-token') || '';
    const expected = env('ONEDRIVE_CRON_SECRET');
    if (!expected || !sameSecret(supplied, expected)) return json({ error: 'Forbidden' }, 403);
    try { return json(await syncWithOptionalSubscription()); }
    catch (error) { return safeFailure(error); }
  }
  if (req.method === 'POST') {
    const admin = await requireAdmin(req); if (!admin) return json({ error: 'Forbidden' }, 403);
    if (action === 'sync') {
      try { return json(await syncWithOptionalSubscription()); }
      catch (error) { return safeFailure(error); }
    }
    if (action === 'publish') {
      let body: any; try { body = await req.json(); } catch { return unavailable(400); }
      if (!/^[0-9a-f-]{36}$/i.test(String(body?.id || '')) || typeof body?.published !== 'boolean') return unavailable(400);
      const result = await rest('orbit_onedrive_items?public_id=eq.' + body.id + '&is_folder=eq.false&is_deleted=eq.false', {
        method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=representation' },
        body: JSON.stringify({ is_published: body.published }),
      });
      if (!result.ok) return unavailable(502);
      return json({ ok: (await result.json()).length > 0 });
    }
    if (action === 'upload-start') {
      let body: any; try { body = await req.json(); } catch { return unavailable(400); }
      const name = String(body?.name || '').trim(), folder = String(body?.folder || '').trim();
      const size = Number(body?.size), mime = String(body?.mimeType || 'application/octet-stream').toLowerCase();
      if (!name || name.length > 180 || /[\\/\r\n\u0000-\u001f]/.test(name) || !Number.isSafeInteger(size) || size < 1 || size > MAX_UPLOAD || !MIME_ALLOW.has(mime)) return unavailable(400);
      let parentId = env('ONEDRIVE_ROOT_FOLDER_ID');
      if (folder) {
        const lookup = await rest('orbit_onedrive_items?relative_path=eq.' + encodeURIComponent(folder) + '&is_folder=eq.true&is_deleted=eq.false&select=drive_item_id&limit=1');
        const folders = lookup.ok ? await lookup.json() : [];
        if (!folders?.[0]?.drive_item_id) return unavailable(404);
        parentId = folders[0].drive_item_id;
      }
      const requestUrl = graphUrl(`/drives/${driveId()}/items/${encodeURIComponent(parentId)}:/${encodeURIComponent(name)}:/createUploadSession`);
      const created = await graphFetch(requestUrl, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ item: { '@microsoft.graph.conflictBehavior': 'rename', name } }) });
      if (!created.ok) return unavailable(502);
      const session = await created.json();
      if (typeof session.uploadUrl !== 'string' || !session.uploadUrl.startsWith('https://') || !session.expirationDateTime) return unavailable(502);
      const encrypted = await encryptSecret(session.uploadUrl);
      const inserted = await rest('orbit_onedrive_upload_sessions', { method: 'POST', headers: { 'Content-Type': 'application/json', Prefer: 'return=representation' },
        body: JSON.stringify({ initiated_by: admin.id, upload_url_ciphertext: encrypted.ciphertext, upload_url_iv: encrypted.iv,
          file_name: name, relative_folder: folder, mime_type: mime, total_bytes: size, expires_at: session.expirationDateTime }) });
      if (!inserted.ok) return unavailable(502);
      const row = (await inserted.json())?.[0];
      return json({ sessionId: row.session_id, chunkBytes: MAX_CHUNK });
    }
    if (action === 'upload-chunk') {
      const sessionId = url.searchParams.get('id') || '', start = Number(req.headers.get('x-orbit-chunk-start'));
      if (!/^[0-9a-f-]{36}$/i.test(sessionId) || !Number.isSafeInteger(start) || start < 0) return unavailable(400);
      const lookup = await rest('orbit_onedrive_upload_sessions?session_id=eq.' + sessionId + '&select=*');
      if (!lookup.ok) return unavailable(502);
      const row = (await lookup.json())?.[0];
      if (!row || row.initiated_by !== admin.id || row.completed_at || Date.parse(row.expires_at) < Date.now() || start !== Number(row.uploaded_bytes)) return unavailable(409);
      const bytes = new Uint8Array(await req.arrayBuffer()), total = Number(row.total_bytes), end = start + bytes.length - 1;
      if (!bytes.length || bytes.length > MAX_CHUNK || end >= total || (end + 1 < total && bytes.length % CHUNK_GRANULARITY !== 0)) return unavailable(400);
      const uploadUrl = await decryptSecret(row.upload_url_ciphertext, row.upload_url_iv);
      const parsedUpload = new URL(uploadUrl);
      if (parsedUpload.protocol !== 'https:' || !/(^|\.)(1drv\.com|onedrive\.com|sharepoint\.com)$/.test(parsedUpload.hostname)) return unavailable(502);
      const pushed = await fetch(uploadUrl, { method: 'PUT', headers: { 'Content-Length': String(bytes.length), 'Content-Range': `bytes ${start}-${end}/${total}` }, body: bytes });
      if (pushed.status === 202) {
        const update = await rest('orbit_onedrive_upload_sessions?session_id=eq.' + sessionId, { method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify({ uploaded_bytes: end + 1 }) });
        if (!update.ok) return unavailable(502);
        return json({ uploadedBytes: end + 1, complete: false });
      }
      if (![200, 201].includes(pushed.status)) return unavailable(502);
      const update = await rest('orbit_onedrive_upload_sessions?session_id=eq.' + sessionId, { method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify({ uploaded_bytes: total, completed_at: new Date().toISOString(), upload_url_ciphertext: '', upload_url_iv: '' }) });
      if (!update.ok) return unavailable(502);
      try { await syncDelta(); } catch { /* Webhook/delta reconciliation will pick it up. */ }
      return json({ uploadedBytes: total, complete: true });
    }
    if (action === 'delete') {
      let body: any; try { body = await req.json(); } catch { return unavailable(400); }
      if (!/^[0-9a-f-]{36}$/i.test(String(body?.id || '')) || body?.confirm !== true) return unavailable(400);
      const lookup = await rest('orbit_onedrive_items?public_id=eq.' + body.id + '&is_deleted=eq.false&select=drive_item_id,etag&limit=1');
      if (!lookup.ok) return unavailable(502);
      const row = (await lookup.json())?.[0]; if (!row) return unavailable(404);
      if (String(body?.etag || '') !== String(row.etag || '')) return json({ error: 'The file changed since you opened this action. Refresh and retry.' }, 409);
      const removed = await graphFetch(graphUrl(`/drives/${driveId()}/items/${encodeURIComponent(row.drive_item_id)}`), { method: 'DELETE', headers: row.etag ? { 'If-Match': row.etag } : {} });
      if (removed.status !== 204) return unavailable(502);
      await rest('orbit_onedrive_items?public_id=eq.' + body.id, { method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify({ is_deleted: true, is_published: false, synced_at: new Date().toISOString() }) });
      return json({ ok: true });
    }
  }
  return json({ error: 'Unknown OneDrive action.' }, 404);
}
Deno.serve(async req => {
  try { return await handle(req); }
  catch (error) {
    const url = new URL(req.url);
    const action = safeProviderCode(url.searchParams.get('action')) || 'callback_or_catalog';
    logDiagnostic('unhandled_request_failure', {
      method: req.method, action,
      error_name: error instanceof Error ? safeProviderCode(error.name) : undefined,
    });
    if (action === 'connect') {
      return json({ error: 'Orbit could not start Microsoft sign-in. Reload, sign in to Orbit as the authorized administrator, and retry.', reason: 'connect_unhandled' }, 502);
    }
    if (req.method === 'GET' && (url.searchParams.has('code') || url.searchParams.has('error'))) {
      return json({ error: 'Orbit could not finish the Microsoft callback. Start a new Connect attempt from the Orbit admin panel; credentials and callback parameters were not logged.', reason: 'oauth_callback_unhandled' }, 502);
    }
    return unavailable(502);
  }
});
