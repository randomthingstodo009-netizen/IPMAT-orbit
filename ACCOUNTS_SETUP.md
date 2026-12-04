# Orbit accounts — setup guide

Orbit now supports optional accounts. Everything below is **one-time setup**
that has to happen in your own Supabase / Google / GitHub / Facebook / Vercel
consoles, because those actions need credentials I deliberately do not hold.

Until Step 5 is done the app still works exactly as before — it just runs in
**local-only mode**: guests get one mock and three practice sets, progress is
kept in the browser, and the sign-in screen explains that accounts aren't
switched on yet. Nothing breaks, and nothing is sent anywhere.

---

## What the app does now

| | Guest (no account) | Signed in |
|---|---|---|
| Mock papers | 1 | all 14 |
| Practice sets | 3 | all 58 (1,520 questions) |
| Progress history | kept in this browser only | saved to the account, on every device |
| Improvement tracking | current session only | full history, trend, score chart |
| Sign-in methods | – | Google, GitHub, Facebook, email link |

Guest attempts are **not thrown away on sign-up**. When someone signs in, the
attempts in their browser and the attempts already on the account are merged,
de-duplicated by a per-device id, and the merged history is saved to both.

Phone/SMS sign-in is intentionally **not** included: Supabase phone auth needs
a paid SMS provider (Twilio or Msg91). The code path can be added later without
touching anything else.

---

## Step 1 — Create the Supabase project

1. Go to <https://supabase.com/dashboard> → **New project**.
2. Name: `ipmat-orbit`. **Region: `ap-south-1` (Mumbai)** — this is where your
   users are, and it keeps student data in India.
3. Set a database password and store it in a password manager. You will not
   need it in the app.
4. Wait for provisioning (~2 minutes).

## Step 2 — Create the tables

1. In the project, open **SQL Editor** → **New query**.
2. Paste the whole of `supabase/migrations/0001_accounts_and_progress.sql`
   from this repo and run it.
3. Confirm both tables show RLS as enabled:

```sql
select tablename, rowsecurity, forcerowsecurity
from pg_tables where schemaname = 'public';
```

You want `profiles` and `attempts`, both `true / true`.

## Step 3 — Turn on the sign-in providers

In **Authentication → Providers**:

| Provider | What you need |
|---|---|
| **Email** | Already on. Make sure "Email OTP" / magic link is allowed. |
| **Google** | Google Cloud Console → APIs & Services → Credentials → *Create OAuth client ID* (Web application). Authorised redirect URI: `https://<project-ref>.supabase.co/auth/v1/callback`. Paste Client ID + Secret into Supabase. |
| **GitHub** | GitHub → Settings → Developer settings → OAuth Apps → *New OAuth App*. Callback URL: same as above. Paste Client ID + Secret. |
| **Facebook** | developers.facebook.com → *Create app* → add **Facebook Login**. Valid OAuth redirect URI: same as above. Paste App ID + Secret. Facebook also requires a privacy policy URL — use your live Orbit URL + `/privacy` text. |

> The `https://<project-ref>.supabase.co/auth/v1/callback` value is shown on
> each provider's card in Supabase. Copy it from there rather than typing it.

## Step 4 — Allow your domains to be redirected back

**Authentication → URL Configuration**:

- **Site URL**: your primary live URL (the Vercel one).
- **Redirect URLs** — add every address people may actually open:
  - `https://ipmatorbit1.vercel.app/**` (the canonical and only production host)
  - `http://localhost:8123/**` and `http://localhost:3000/**` (local testing)
  - any `*.vercel.app` preview domain you deploy to

If a domain is missing here, sign-in appears to work and then bounces back
signed-out. This is the single most common setup mistake. Supabase falls back to
the **Site URL** when `redirectTo` is not allowlisted, and a different origin
means a different `localStorage` — so the student is returned somewhere that
holds no session and is asked to sign in again.

Orbit sends `redirectTo = window.location.origin + pathname`, so every hostname
it is served from must be listed. Keep this list short: each entry is a host
that can hold its own copy of a login. Orbit now publishes from one host, so
that is the only production address here.

## Step 5 — Give the build the public credentials

**Project Settings → API Keys** → copy the **publishable** key (`sb_publishable_…`)
or the legacy **anon** key, plus the **Project URL**.

The publishable key is *designed to be public* — it only identifies the
project, and Row Level Security is what actually protects the data. Still:

> **Never** paste a `service_role` / `sb_secret_…` key anywhere in this repo.
> It bypasses RLS completely. `build.py` refuses to build if it detects one.

**For Vercel**, add two environment variables (Production + Preview):

- `ORBIT_SUPABASE_URL` = `https://<project-ref>.supabase.co`
- `ORBIT_SUPABASE_KEY` = `sb_publishable_…`

**For local testing:**

```bash
ORBIT_SUPABASE_URL="https://<ref>.supabase.co" \
ORBIT_SUPABASE_KEY="sb_publishable_…" \
python3 build.py
```

After that, `python3 build.py` produces a page with accounts live.

## Step 6 — Put it on Vercel

`vercel.json` is already committed, so this is mostly clicking:

1. <https://vercel.com/new> → import `randomthingstodo009-netizen/IPMAT-orbit`.
2. Framework preset: **Other**. The build command and output directory come
   from `vercel.json` — it builds with `python3 build.py` and publishes only
   `_site/index.html`, never the repository root (which would expose `src/`,
   `tools/` and the migration to anyone with the URL).
3. Add the two environment variables from Step 5.
4. Deploy. Every pull request then gets its own preview URL automatically.

Then add the resulting `*.vercel.app` domain to **Authentication → Redirect
URLs** in Supabase (Step 4), or sign-in will fail on that domain.

There is one host, so the Supabase **Site URL** must be that host. GitHub Pages
was retired: while it existed it was a second copy of the whole site, and Google
indexed it in preference to the Vercel address every page declared as canonical.

---

## Adding phone/SMS later

1. Create a Twilio (or Msg91) account and buy a sender number.
2. Supabase → **Authentication → Providers → Phone** → paste Account SID,
   Auth Token and sender.
3. In `src/accounts.js`, add a phone tab next to the email form and call
   `auth.signInWithPhone(otp)`. Add that method to `src/auth.js` using
   `db.auth.signInWithOtp({ phone })` then `db.auth.verifyOtp({ phone, token, type: 'sms' })`.

Nothing else needs to change — profiles and attempts are keyed on the user id,
which is the same regardless of how someone signed in.

---

## Security properties, and how to check them

These are enforced in code and re-checked by CI on every PR:

- Every table has RLS **enabled and forced**; every policy is `auth.uid() = user_id`.
- `anon` has no table grants at all.
- The browser is never given a secret key; `build.py` refuses to produce a build
  containing `service_role` or `sb_secret_`.
- The page loads no third-party scripts (the Supabase client is vendored and
  embedded), and `vercel.json` sends a CSP that only permits
  `connect-src` to your own Supabase project.
- User-supplied text is written with `textContent`, never `innerHTML`.
- No passwords are ever collected: email sign-in is a one-time link.

Run the checks yourself:

```bash
npm install --no-save jsdom
node tools/smoke_test.js          # 45 checks — the app still works
node tools/accounts_probe.js      # 43 checks — accounts, caps, legal, secrets
node tools/gate_flow_probe.js     # 17 checks — the guest journey, clicked for real
```

---

## Things you still need to decide or supply

- **Contact email** for the Privacy Policy (`src/config.js` → `legal.contactEmail`).
  It currently says `orbit.ipmat@gmail.com`; change it if you want a different one.
- **A custom domain**, if you want something nicer than `*.vercel.app`.
  Add it in Vercel, then add it to the Supabase redirect list.
- **Terms review**: the current text is a good-faith, readable starting point
  that covers data minimisation, RLS, and the "scores are not predictions"
  point. If Orbit starts charging money or storing more data, have it looked at
  properly.
