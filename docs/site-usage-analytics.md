# Orbit account activity summary

The optional **Account activity summary** is a restricted admin panel for per-account usage summaries. It includes account email/display name, account creation and last sign-in dates, mock/practice attempt totals and most recent attempt, whether/when Daily VARC progress was updated, tutor conversation and user/assistant message counts, and fixed-name section-open counts over the most recent 30 days. It never returns tutor message text, attempt answer payloads, private files, raw IP addresses, device identifiers, arbitrary page URLs, or keystrokes.

Signed-in browsers report only coarse opens of named page sections (home, planner, study paths, learn, practice, mock, leaderboard, daily practice, tutor, resources, feedback). The server accepts only these fixed values and records at most one event per user/section per 10 minutes. Guests are not tracked. The summary is available only to an authenticated, confirmed account whose email matches the server-side allowlist. Student/browser database roles have no direct privileges on the event table or summary function.

## Release checklist

1. Review the additive `supabase/migrations/0020_orbit_usage_analytics.sql` migration and apply it to staging first. Reconcile the migration version with the target project's migration ledger; do not blindly run `supabase db push` against production.
2. Set a server-only `ORBIT_ADMIN_EMAILS` comma-separated allowlist of confirmed Orbit Auth emails. If not set, the function reuses the existing `ONEDRIVE_ADMIN_EMAILS` allowlist. Never put either allowlist or a service-role key in browser configuration.
3. Deploy `supabase/functions/orbit-analytics` with JWT verification enabled (`supabase/config.toml`). The endpoint separately validates the user's session and the admin email for summary reads; event submission is limited to the signed-in user's own account ID.
4. Build and publish the site after the migration and function are available. Verify a non-admin can submit only their own coarse event and receives a 403 on summary access; verify an allowlisted admin sees summaries without tutor content; verify guests do not generate events.
5. The policy text in `src/accounts.js` describes this new collection and administrator access. Publish that disclosure alongside the feature.

No production migration, function, project, or site is changed by adding these source files to the checkout alone.
