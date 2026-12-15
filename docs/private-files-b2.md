# Private account files (Backblaze B2)

This private student-file integration is separate from the future website-content
plan in [content-storage-plan.md](content-storage-plan.md).

Merging the code alone does not deploy the backend. The account panel calls
Supabase Edge Function `private-files`; without its server-side configuration it
reports that private files are not configured. No B2 credentials or file URLs
are embedded in the site.

## Provision and deploy

1. Create a **dedicated private B2 bucket**, in the region appropriate for your
   users and privacy policy. Never use a public bucket for this feature. This
   bucket must not contain unrelated files. Do not enable Object Lock or a
   retention policy that prevents user deletion. Review Backblaze lifecycle,
   replication and backup settings to make sure the deletion promise can be met.
2. Create a B2 application key restricted to that bucket, with at least
   `listBuckets`, `listFiles`, `readFiles`, `writeFiles`, and `deleteFiles`
   capabilities. Do not use the master key. The function checks the bucket is
   `allPrivate` before each operation, and refuses to work otherwise.
3. On the correct Supabase project (see `SUPABASE_SETUP.md`), configure Edge
   Function secrets `B2_KEY_ID`, `B2_APPLICATION_KEY`, and `B2_BUCKET_ID`.
   Use the B2 **bucket ID**, not the bucket name. Supabase provides
   `SUPABASE_URL` and `SUPABASE_ANON_KEY` to the function. Enter secrets in the
   Supabase dashboard or via the Supabase CLI; never put them in Git, browser
   code, build variables, screenshots or chat.
4. Apply migrations `0004_private_files.sql`, `0005_private_files_extensions.sql`,
   and `0006_private_files_scheduler_secret.sql`. These add quota reservations,
   the account-deletion outbox and a scheduler token generated inside Vault.
   Deploy `private-files` with JWT verification enabled. Deploy
   `private-files-maintenance` with gateway JWT verification **disabled**:
   the worker instead verifies the private random scheduler token against Vault
   through a service-role-only RPC. Never expose the scheduler token or grant
   browsers access to the verifier, Vault, cron, or network queues.
5. Run `supabase/schedule_private_files.sql` on the same project; it schedules
   the worker every 15 minutes. The supplied SQL targets the live project from
   `SUPABASE_SETUP.md`; change its URL for a test project. Verify cron job runs
   and `net._http_response` responses, and alert on failures and a growing
   deletion queue. A running scheduler is essential for cleanup.
6. Deploy the rebuilt site, then use a **test bucket and test accounts** to
   verify upload, list, download and deletion for PDF/JPEG/PNG at and above the
   3 MiB limit. Check that a second account cannot list, download or delete
   the first account's files; sign out and in and retry. Confirm that a public
   bucket is rejected and that no B2 secret or direct URL reaches the browser.
   Finally repeat a smoke test against the intended deployment.

## Operation and security

- Files are stored under the authenticated Supabase user UUID and a random
  object UUID. The name is encoded, not encrypted, in the object key. Do not
  treat filenames as secrets from bucket administrators or Backblaze.
- The server verifies the session, resolves the object inside that user's
  prefix, and never trusts a client-supplied B2 file ID. Downloads are proxied
  as attachments. File signatures and the 3 MiB limit are checked server-side;
  this is not malware scanning or a complete validation of a file's contents.
- The default quota is **25 files and 30 MiB per account**, in addition to
  the 3 MiB per-file limit. A Postgres advisory lock serializes per-user
  reservations before uploads, including concurrent requests. Ambiguous
  upload/delete outcomes remain reserved until the scheduled worker reconciles
  them after an hour; transient failures can temporarily consume quota.
- A hard deletion from `auth.users` queues the user UUID in the same database
  transaction. The scheduled worker waits at least one hour for in-flight
  requests, deletes **all versions** of that user's B2 objects, then clears the
  quota and queue. Failures remain queued for retry. Monitor this queue: running
  the migration alone does not start the worker. Soft-deleted users are not
  hard-deleted and do not trigger this cleanup until their Auth row is removed.
  Replicas, backups, retention locks and external copies require separate
  operator handling; do not use them without a deletion procedure.
- There is no malware scanning or global abuse/rate limit. The per-account
  quota does not prevent someone from creating many accounts. Set monitoring,
  signup/rate protections and cost alerts before exposing uploads widely.
- If upload or deletion fails, the panel displays an error; refresh the list to
  check the actual result before retrying. List requests can retrieve multiple
  B2 pages. File names are rendered as text, not HTML.

## Local checks

```
node tools/private_files_probe.cjs
node tools/private_files_ui_probe.cjs
node tools/private_files_db_probe.cjs
node tools/private_files_maintenance_probe.cjs
node --check src/private-files.js
python3 build.py
```

The DB probe uses PGlite and the function probes mock Supabase and B2; it does not prove the deployed keys, bucket
policy, provider API, browser CORS or production network are configured. Do not
paste test credentials into the repository or test logs.
