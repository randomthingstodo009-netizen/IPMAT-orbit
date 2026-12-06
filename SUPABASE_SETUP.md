# Supabase setup — which project, which function, which secret

The app talks to **one** Supabase project. Two have been used at different times,
so this file records the one that is live and how to check it in a minute.

## The live project

| | |
|---|---|
| Project ref | `pwqqmgysmvvjnycnjjel` |
| Region | `ap-south-1` |
| Where it is configured | `supabase/config.json` → `url`, `project_ref` |
| Used by | the built `index.html` (auth, progress, tutor conversations) |

`build.py` reads `supabase/config.json` and writes that URL into the page; CI
rebuilds and fails if the committed `index.html` disagrees. So the page and this
file cannot drift apart silently.

> **`dqafxwkegiivnjgroupx` is not the live project.** It still appears in the
> Supabase GitHub integration settings (the "Supabase Preview" check) and in a
> Vercel integration. Nothing in this repository points at it. If a function is
> ever "deployed" and does not seem to take effect, this is the first thing to
> check: the deploy went to the wrong project.

## The tutor function

```
supabase/functions/tutor/index.ts     the source, in this repository
                ↕  (nothing deploys this automatically)
Supabase → project pwqqmgysmvvjnycnjjel → Edge Functions → tutor
```

Deploying is a copy of that file into the function. It has to be done from a
machine (or a connector) that can reach the project — CI cannot, because the
project's management API is not reachable from the sandbox and the deploy token
is not a repository secret.

**After any change to the prompt or the function, the version number in the
Supabase dashboard has to go up.** A merged PR is not a deploy. That is exactly
how the no-LaTeX rule reached `main` and not the model.

Checking it:

1. Supabase dashboard → project `pwqqmgysmvvjnycnjjel` → Edge Functions → `tutor`.
2. The version and `updated_at` should match the last change to
   `supabase/functions/tutor/index.ts`.
3. `python3 tools/check_edge_prompt.py --print` prints the prompt as the model
   receives it, from the repository side. If that disagrees with the dashboard,
   the dashboard is stale.

## The secret

| Secret | What it holds |
|---|---|
| `GEMINI_API_KEY` | comma-separated Google AI keys |
| `OPENROUTER_API_KEY` | optional, comma-separated OpenRouter keys |
| `TUTOR_MODELS` | optional, overrides the Gemini model list |
| `TUTOR_PROVIDER_ORDER` | optional, `gemini,openrouter` by default |
| `TUTOR_DAILY_LIMIT` | optional, defaults to 80 questions a day |

No key is ever in this repository: `tools/secret_scan.py` fails the build on a
key-shaped string, and `supabase/config.json` carries only the publishable key,
which is designed to be public.

## If something looks broken

| Symptom | First thing to check |
|---|---|
| The tutor says it is not switched on | `GEMINI_API_KEY` is missing on the project |
| The tutor says a key was rejected | Every key in `GEMINI_API_KEY` / `OPENROUTER_API_KEY` is dead |
| The tutor answers in another language's maths style, or with LaTeX | The deployed function version is behind `main` |
| Signing in works but progress does not save | Row Level Security policy on the table, not the key |
| Something was "deployed" and nothing changed | The deploy went to `dqafxwkegiivnjgroupx` |
