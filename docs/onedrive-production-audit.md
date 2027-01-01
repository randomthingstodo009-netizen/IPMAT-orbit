# IPMAT Orbit OneDrive production audit

> **Follow-up:** this audit records earlier production observations. The existing function was subsequently updated through v15, then the OAuth/state diagnostics repair was deployed as ACTIVE v16 (`verify_jwt=false`). The current deployment and remaining interactive Microsoft verification are recorded in [`onedrive-error-followup.md`](onedrive-error-followup.md).

## Scope and dependency map

```text
Vercel static site
  ├─ build.py embeds src/index.template.html + src/*.js + src/config.js into index.html
  ├─ student auth / progress -> Supabase Auth + existing Supabase tables/RLS
  ├─ embedded question banks and lessons -> src/mock-data.js, src/cat-pyq-*.js,
  │  src/*-data.js, src/*-sets.js, src/*-lessons.js, pages/, papers/, content/
  ├─ B2-backed mock/learning assets -> Supabase orbit_site_catalog + B2
  │  ├─ upload/publication: site-publish
  │  └─ read/stream: site-content
  ├─ user-private files -> private-files Edge Function + private Supabase storage
  └─ OneDrive resource library -> src/onedrive-content.js
       └─ onedrive-content Edge Function
            ├─ Supabase Auth identity + ONEDRIVE_ADMIN_EMAILS allowlist
            ├─ service-role-only orbit_onedrive_* tables (sanitized catalog,
            │  OAuth state, encrypted tokens, delta/webhook state, upload sessions)
            └─ delegated Microsoft Graph -> configured drive/root folder
```

The production OneDrive feature is currently an additive **resource library**, not the source of every educational item. Major question banks, sectionals, lessons, daily practice, and CAT archives are still embedded/generated from repository content; some mock and learning resources are served from B2. Moving those banks to OneDrive would be a separate content migration and frontend conversion, not achieved by the existing OneDrive library toggle.

## Production checks performed

- Supabase project `pwqqmgysmvvjnycnjjel` (`IPMAT Orbit`) is ACTIVE_HEALTHY; Auth, database, and REST health checks are healthy.
- `onedrive-content` is ACTIVE v8, `verify_jwt=false` at the gateway as intended for public catalog/OAuth callback/webhook routes; the function itself checks Supabase Auth and the server-side admin allowlist on management routes.
- Production migration `20261230132310_onedrive_content_auto_sync` is present.
- All four `orbit_onedrive_*` tables have RLS enabled and forced. `anon` and `authenticated` have no `SELECT` privilege; `service_role` does.
- Current DB state has no `graph_refresh_token`, `graph_access_token`, successful `last_sync`, delta cursor, active OAuth state, catalog row, published resource, or completed upload session. The only private-state key observed is the public sync lease.
- The live Supabase `action=catalog` request returns `{"items":[]}`. It is not returning the quoted generic error for the catalog route at the time of this check. Because the visitor-triggered sync lease is claimed but no refresh token/delta state is present, no Graph delta has completed.
- `https://ipmatorbit1.vercel.app/` is the canonical production hostname in `src/config.js`, and the public page fetch succeeded. This corrects the earlier hyphenated hostname reference (`ipmat-orbit1.vercel.app`). The Vercel connector did not expose projects/deployments (project search returned none; domain listing was denied), so deployment metadata cannot be independently read there.
- The separate OneDrive connector can read a personal drive and the `IPMAT Orbit/CAT 2022 Slot 3 VARC` folder, including four JSON passage-group files. This is a different connector grant from the Orbit Edge Function's delegated OAuth token; it does not populate Orbit's encrypted token table.
- Supabase secret-name metadata includes the required Microsoft/OneDrive names, but secret values were not read. Their actual values, callback registration in Entra, Microsoft permission grant, configured drive/root identity, and encryption-key validity therefore remain unverified.
- After the user reported that the admin panel disappeared, the supplied Orbit Auth account was confirmed in `auth.users` without returning its email in query results. A new additive admin allowlist secret was set without replacing the original masked allowlist. At that checkpoint, `onedrive-content` was ACTIVE v13 and a local authenticated handler test passed; production admin-session and OAuth checks still required interactive verification. The current production version is ACTIVE v16; see the follow-up for the post-deploy status.

## Exact error trace and current diagnosis

The function's `unavailable()` helper returns `{"error":"OneDrive content is temporarily unavailable."}` for several distinct non-success paths: missing required configuration, Supabase catalog/read failures, Graph file-stream failures, and uncaught handler failures. It intentionally does not return provider bodies to anonymous callers. Structured server logs capture safe provider HTTP status/code/request ID, but the available Supabase connector does not provide Edge Function log retrieval or authenticated function invocation.

The current public `action=catalog` call does **not** reproduce that message; it returns an empty catalog. The code catches public auto-sync errors and then serves any existing catalog rows. The observed lack of refresh token means the sync cannot call Graph, but it does not by itself explain a generic error returned by a specific `action=file` request. No request URL/action, HTTP status, provider log entry, or authenticated `connection-status` response for the user's failing browser request was available, so the exact request that emitted the reported body cannot be assigned to one provider HTTP error yet.

The strongest confirmed operational blocker is that Orbit's Edge Function has no stored Microsoft refresh/access token and no delta/catalog state. Without an allowlisted Orbit admin completing the app's interactive OAuth flow, the production Graph connection cannot be tested, refreshed, or synced. The user's connected OneDrive app cannot be substituted for that server-side grant.

## Existing behavior and gaps against the requested end state

- Existing resource-library backend supports Graph delta, short database lease, optional Graph webhooks, visitor-driven 60-second browser refresh, file streaming/ranges, resumable uploads, publish/unpublish, and delete. Tokens and upload URLs are encrypted at rest; browser responses do not include them.
- The current admin UI supports file upload, sync, publish/unpublish, and delete. Upload conflicts use Graph `rename`; there is no replace-existing flow, folder-creation UI, file rename/edit-metadata UI, or version/restore controls.
- Automatic visitor-triggered sync is best-effort and returns stale catalog data on Graph failures. The repo has an authenticated `maintain` route, but `vercel.json` has no cron schedule; without visitors or a configured external scheduler, reconciliation is not guaranteed to run periodically. A Graph subscription is created/renewed opportunistically during successful sync.
- OneDrive currently backs only the resource library. The static, B2, and user-private storage paths above remain active and are not migrated by this feature.

## Local validation and unverified production tests

- `node --check src/onedrive-content.js`, an esbuild bundle of the current OneDrive Edge Function, and `git diff --check` pass.
- `node tools/test_cat_2022_s3_varc_passages.cjs` passes; the additive candidate builder emits four inserts / 16 void questions with no updates or removals.
- The separate `node tools/cat_b2_payload_probe.cjs` fails its first assertion (`actual 241`, `expected 243`). That probe is already modified in the unrelated checkout; it was not changed in this audit.
- OAuth callback/token persistence, token refresh, Graph drive/root verification, live delta, file listing/read/upload/replace/delete, webhooks, and cross-user HTTP denial have not been exercised against production. The Vercel connector did not provide project/deployment access. No production OneDrive workflow is claimed as passing.

## Required manual production action and release gate

An allowlisted Orbit admin must sign into the production site at `https://ipmatorbit1.vercel.app/`, open **Study resources → Content administration**, choose **Connect Microsoft account**, and finish Microsoft's interactive consent for the intended account. This uses the existing server-configured redirect URI; compare that value with the Web redirect URI in Entra before consent. The expected recorded callback is `https://pwqqmgysmvvjnycnjjel.supabase.co/functions/v1/onedrive-content`, but its current secret value and Entra registration were not independently read in this audit.

After callback, run **Check OneDrive connection** and **Sync OneDrive**. Then verify test-folder listing, PDF upload/download, replace/update behavior, deletion, refresh-token renewal, and a non-admin denial before enabling broader publication. Do not put test files or confidential material in the public content root. No production content, secrets, accounts, or user data were modified by this audit.
