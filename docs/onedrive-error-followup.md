# OneDrive error follow-up — 2026-12-18

## Production state and deployment

- Supabase project: `pwqqmgysmvvjnycnjjel`; existing Edge Function: `onedrive-content`.
- Before this repair the remote function was ACTIVE v15 (`verify_jwt=false`). The corrected existing handler was deployed as **ACTIVE v16**, still with `verify_jwt=false`; application-level Supabase Auth and admin allowlisting remain in place.
- No database migration or table change was made. The existing content catalog, Auth, Orbit records, and public resource route were left intact.
- A safe production metadata query found zero published OneDrive items and private-state keys containing only `public_sync_lease`; it did not read token values. It also found one unexpired OAuth-state row. Do not delete or reuse it: if a Connect flow was just started, finish that same browser flow; otherwise start a new flow from Orbit and use only its callback.
- Direct HTTP fetching of the production Edge Function from this environment failed, so a post-deploy live `GET action=sync` / catalog invocation could not be observed here. The Supabase control plane confirms the v16 deployment is active. No live Microsoft authorization or Graph workflow is claimed.

## Corrections in v16

- OAuth start reports missing required configuration names without revealing values and validates that `MICROSOFT_REDIRECT_URI` is a valid HTTPS callback without query/fragment. The callback must match the configured origin and path.
- OAuth state mismatches no longer delete pending states. Expired states are consumed; network failure, `invalid_client`, invalid token response, and other exchange failures preserve pending state until expiry. State is consumed only after Microsoft accepts the authorization-code exchange.
- Microsoft token and Graph failures carry safe provider code, AADSTS code, trace/correlation IDs, timestamp, request ID, and HTTP status when available. Raw descriptions, OAuth codes/state, tokens, secrets, signed URLs, and user identity are not logged or returned. `invalid_client` is distinguished from `invalid_grant`; the error message explicitly warns not to rotate `ONEDRIVE_TOKEN_ENCRYPTION_KEY` in response to app-credential rejection.
- Connection status and automatic sync now diagnose an `invalid_client` response rather than mislabeling it as an expired Microsoft grant. Token persistence failures produce a separate safe reason.
- Explicit sync remains successful when optional webhook setup fails. Non-POST sync/mutation requests return 405 with `Allow: POST`; file-serving failures use the actionable safe failure path.
- The existing additive `ONEDRIVE_ADMIN_ADDITIONAL_EMAILS` allowlist continues to preserve the prior administrator secret and authorization boundary.

## Verification performed

- Local esbuild transform of `supabase/functions/onedrive-content/index.ts`: passed.
- `node --check src/onedrive-content.js`: passed.
- `git diff --check` for the OneDrive changes: passed.
- Added `tools/onedrive_oauth_probe.cjs` and wired it into the repository verification workflow. The mocked local test passed: GET sync method gate; additive-admin Connect/PKCE and state persistence; callback URI mismatch preserves state; mocked Microsoft `invalid_client` returns AADSTS-safe diagnostics and retains state; successful mocked token exchange validates drive/root and stores tokens encrypted. This uses fake credentials and mock endpoints and is **not** a production OAuth test.
- CAT 2022 Slot 3 VARC regression probe passed; all 16 RC items remain correctly mapped and 24 other items remain unscored.

## Still unverified / exact remaining blocker

No Microsoft token is stored, no published OneDrive content exists, and Microsoft app-secret validity, Entra redirect registration/consent, configured account drive ID, and root-folder ID have not been verified. Consequently, real callback exchange, refresh, drive/root verification, delta sync, listing, download, upload, deletion, and live-site propagation remain untested. The direct production function invocation tool was not available from this environment; the active deployment is verified through Supabase metadata only.

An authorized Orbit admin must use **Study resources → Content administration → Connect Microsoft account** on the existing site, select the Microsoft account that owns the configured drive, and complete Microsoft consent. Use the callback created by that Connect attempt; do not reopen an old raw callback URL. Then run **Check OneDrive connection** and **Sync OneDrive**, and use a dedicated non-sensitive test file to verify listing and delivery. If Microsoft reports `AADSTS50011`, the Entra app administrator must register this exact Web redirect URI:

`https://pwqqmgysmvvjnycnjjel.supabase.co/functions/v1/onedrive-content`

Do not share OAuth callback URLs, codes/state, client secrets, access/refresh tokens, or encryption-key values.
