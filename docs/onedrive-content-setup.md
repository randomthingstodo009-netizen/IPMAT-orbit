# Orbit OneDrive content library

This feature adds an optional OneDrive-backed public resource library and a restricted content-admin panel. It is additive: the existing site, Supabase Auth accounts, learning flows, and B2/private-file storage remain unchanged. Files added under the configured OneDrive root are automatically discovered and published; keep private/personal files outside this dedicated root. The site checks for changes while open and displays them without a Vercel rebuild. Files are streamed through the Supabase Edge Function; the browser never receives a Microsoft token, Graph URL, OneDrive download URL, service-role key, or upload-session URL. The folder hierarchy below the configured root supplies category names. Admins can also unpublish items, sync, upload, or delete.

The checkout is not deployed by this document. Review the migration and function, configure a staging project, verify behavior, and deploy deliberately.

## Microsoft setup

1. Create an app registration in Microsoft Entra for the OneDrive account that owns the content library. This implementation uses delegated Microsoft Graph permissions (`Files.ReadWrite`, `User.Read`, and `offline_access`) and the Microsoft **consumers** authorization endpoint. The OneDrive owner signs in once from the authorized Orbit admin panel.
2. Add the exact redirect URI as a **Web** redirect URI:
   `https://<SUPABASE_PROJECT_REF>.supabase.co/functions/v1/onedrive-content`
   The redirect URI must exactly equal `MICROSOFT_REDIRECT_URI` below. Use the production site origin in `ONEDRIVE_APP_URL` (for example, `https://ipmatorbit1.vercel.app/`).
3. Create a client secret and store it only as a Supabase Edge Function secret. Do not put it in `src/config.js`, Vercel client variables, HTML, or chat.
4. Create the OneDrive library root folder (the default suggested name is `IPMAT Orbit`). Obtain its drive ID and root folder item ID using a trusted Graph admin tool or API session. Do not use a public sharing link as an identifier. Set `ONEDRIVE_ROOT_PATH` to the exact Graph parent path returned for direct children, usually `/drive/root:/IPMAT Orbit`.
5. Grant the signed-in Orbit admin account a confirmed Supabase Auth account. `ONEDRIVE_ADMIN_EMAILS` is a comma-separated allowlist of verified email addresses; use exact lowercase addresses and keep it server-side.

## Supabase setup

Back up the project and use staging first. Reconcile the local migration filenames with the target project's migration ledger before applying anything: the existing connected project uses timestamped migration versions while this checkout has sequential filenames, so do not blindly run `supabase db push` or `supabase migration up` against production. Apply the two reviewed additive SQL migrations through the established release workflow, then deploy only this Edge Function (not a wholesale site or mixed worktree deployment).

Set the following server-only secrets using your trusted Supabase project workflow. `SUPABASE_URL`, `SUPABASE_ANON_KEY`, and `SUPABASE_SERVICE_ROLE_KEY` are normally injected into Edge Functions by Supabase; verify availability rather than copying them to browser code. Generate a 32-byte encryption key and encode it as base64 (for example, `openssl rand -base64 32`). Generate independent random secrets only if enabling the optional webhook or scheduler.

Required custom secrets:

- `MICROSOFT_CLIENT_ID`
- `MICROSOFT_CLIENT_SECRET`
- `MICROSOFT_REDIRECT_URI`
- `ONEDRIVE_DRIVE_ID`
- `ONEDRIVE_ROOT_FOLDER_ID`
- `ONEDRIVE_ROOT_PATH`
- `ONEDRIVE_TOKEN_ENCRYPTION_KEY` — base64 encoding of exactly 32 random bytes; retain a protected backup because rotating it without reauthorization makes stored tokens unreadable.
- `ONEDRIVE_ADMIN_EMAILS`
- `ONEDRIVE_APP_URL` — HTTPS URL of the existing site to return to after OAuth.
- `ONEDRIVE_ADMIN_ADDITIONAL_EMAILS` (optional) — comma-separated additive admin allowlist. Use this to grant admin access without replacing the existing `ONEDRIVE_ADMIN_EMAILS` value.
Optional fast-path/operations secrets:

- `ONEDRIVE_WEBHOOK_CLIENT_STATE` — 24–128 characters of cryptographically random data. Enables Graph change notifications; polling still works if it is omitted.
- `ONEDRIVE_NOTIFICATION_URL` — defaults to the deployed function's `?webhook=1` URL; set only if the public callback needs a different HTTPS URL.
- `ONEDRIVE_CRON_SECRET` — independent long random value for a trusted external scheduler. The site-driven delta polling does not require a scheduler.

The migration creates only `orbit_onedrive_items`, `orbit_onedrive_private_state`, `orbit_onedrive_oauth_states`, and `orbit_onedrive_upload_sessions`. RLS is enabled and forced; browser roles receive no table privileges. `supabase/config.toml` disables gateway JWT verification for this function only because Microsoft OAuth callbacks, Graph webhooks, and public published-file requests cannot carry a student JWT. The function enforces Supabase Auth plus the server-side admin email allowlist on every management route, and independent secrets on maintenance/webhook routes. Review that route-level enforcement before deploying. The Edge Function uses the service role internally. Keep normal Supabase Auth and database policies unchanged.

## Initial connection and automatic sync

1. Deploy to a non-production Supabase project/site first and configure the required Microsoft/Supabase secrets.
2. An allowlisted Orbit admin signs in, opens **Study resources → Content administration**, and chooses **Connect Microsoft account** once. Confirm the intended Microsoft account and permission grant. The callback verifies the signed-in account's drive ID and confirms the configured root item exists and is a folder before storing tokens. The root folder must be dedicated to site-public resources. Use **Check OneDrive connection** to check encrypted token availability/refresh plus the configured drive and folder without exposing credentials.
3. Add or update files/folders anywhere under that OneDrive root. On the next catalog request, the Edge Function claims a database-backed 30-second sync lease and pulls Graph delta changes. An open site refreshes its catalog every 60 seconds (and on tab return), so newly added/updated/deleted content appears without a Vercel rebuild. A large initial sync may take multiple passes; the admin can press **Sync OneDrive** to process more pages immediately.
4. New files under the root are published automatically. Admins can unpublish a particular file; later OneDrive edits preserve that choice. Deleting or moving a file out of the root removes it from the public catalog after the next delta. Files uploaded through the admin panel follow the same automatic-publish rule.
5. Optional Graph webhooks can make updates arrive faster than the polling interval. Configure `ONEDRIVE_WEBHOOK_CLIENT_STATE`; when a site visitor triggers a sync, the function creates or renews the subscription. Polling remains the fallback if Graph webhook setup fails or its subscription expires. An external scheduled maintenance call is optional, not required for the site-driven flow.

Published file responses are edge-cached briefly; the catalog passes the item ETag as a version query so updated file bytes get a fresh cache key. The admin Delete action sends the selected OneDrive item to Graph's delete endpoint (normally the recycle bin) and asks for confirmation.

## Limits and validation

- Supported upload types are the allowlisted PDF, JSON/text/CSV, common images/audio/video, and Microsoft Office formats in the Edge Function. Maximum file size is 500 MiB, uploaded in resumable chunks. The browser displays progress; the upload URL remains encrypted/server-side.
- The current panel selects existing folders and uses their paths as categories. Create or rename folders in OneDrive, then sync to discover the new hierarchy.
- The integration handles the configured library root only; it does not crawl all of the account's OneDrive. Everything in that dedicated root becomes public through Orbit when discovered; keep confidential files elsewhere. Microsoft delegated refresh tokens are encrypted at rest in the service-role-only state table. Supabase and Microsoft must be available for online resource delivery and synchronization.
- The Edge Function emits structured server-only diagnostics for Microsoft token/Graph and Supabase REST HTTP failures (status, provider error code, and correlation/request ID only). It does not log OAuth codes, response bodies, tokens, client secrets, database service-role keys, user identity, or signed download/upload URLs. Public/admin API responses remain credential-free; invalid/revoked refresh tokens tell an authorized admin to reconnect.
- Before production: check `deno check` (or Supabase function bundle validation), apply the migrations on a staging copy, verify non-admin denial/admin allowlist behavior, connect the test Microsoft account, upload and hash-compare a sample file, test automatic discovery/update/delete and explicit unpublish, optionally test Graph webhooks, and confirm the frontend never receives secret URLs or credentials. A successful OAuth callback and test upload require interactive Microsoft consent by the OneDrive owner; they cannot be completed by the code deploy alone.
- No migration, function, Vercel project, production secret, or remote OneDrive content is changed by merely adding these files to the checkout.
