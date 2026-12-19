# IPMAT Orbit — Free IPMAT preparation

**Live website:** https://ipmatorbit1.vercel.app/

IPMAT Orbit is a free student-built preparation project for learners exploring the IPMAT and related undergraduate management entrance exams. It brings practice questions, mock-test resources, sectional practice and vocabulary/VARC learning into one place.

- **Website:** https://ipmatorbit1.vercel.app/
- **Repository:** https://github.com/randomthingstodo009-netizen/IPMAT-orbit
- **Purpose:** make structured IPMAT practice more accessible to students.

The site includes mock and sectional practice, topic-wise question drills and learning resources. Availability and coverage can change as the project develops; check the live website for the current resources.


## Run

Open `index.html` directly in a browser, or serve it:

```bash
python3 tools/preview_server.py --port 3000 --bind 0.0.0.0
```

Then visit `http://localhost:3000`.

Use `tools/preview_server.py` rather than `python3 -m http.server`. The build is
one self-contained file with zero external references, so it is all a preview
needs — but `http.server` rooted at the repo also publishes `.git/config`, the
whole `src/` tree, `tools/` and the CI workflows to anyone holding the link.
The preview server answers `/` and `/index.html` and 404s everything else.

## Mock section — v2 exam-plus bank

The Mock card opens a local mock library with:

- **13 full-length exam-plus mocks** (1,170 questions) drawn from a **4,341-question curated bank**
  - IPMAT Indore — 90 questions, 120 minutes, 360 marks
  - IPMAT Rohtak — 120 questions, 120 minutes, 480 marks
  - JIPMAT — 100 questions, 150 minutes, 400 marks
  - IIM Bangalore UG — 60 questions, 135 minutes
  - IIM Kozhikode BMS — 100 questions, 120 minutes, 300 marks
  - IIM Bangalore BBA DBE — 60 questions, 90 minutes, 60 marks
- **Daily VARC — a 60-day word-and-idiom course**, built from two supplied PDFs
  - **824 words** (1000 Vocabulary from The Hindu) and **2,105 idioms** (Idioms and Phrases, IMS Indore)
  - Each day teaches **20 words then 15 idioms**, one card at a time: meaning, a readable
    pronunciation (`am-BI-vuh-luhnt`, from CMUdict), the sound spoken aloud, an example
    sentence and its synonyms — then four questions on that card: meaning, fill the blank,
    closest synonym, and **spell the word you hear**
  - Five words and five idioms from earlier days come back as revision, and every miss is
    queued for tomorrow, so the course is scheduled rather than endless
  - Works offline: the spoken cue is inlined, and if the browser has no speech synthesis the
    card falls back to it instead of going silent
- **Practice shelf — 104 sets, 2,313 questions** (QA 67, VARC 30, LRDI 7), laid out as a two-step chart
  - Step 1: one tile per area (Arithmetic, Algebra, Geometry, Number System, Modern Maths;
    VARC and LRDI use their own areas), each showing its topic / paper / question counts
  - Step 2: the area's topics as chips — `All (17) · Percentages (2) · Profit & Loss (2) …` —
    and only the chosen topic's papers drawn below, so the shelf never becomes one long scroll
  - Every set runs in the **exam shell**: full-screen, section palette, mark for review,
    clear response, save & next, a shared timer, and the same analysis screen as a mock
    (`PRACTICE / ANALYSIS` → rank, section-wise split, graph, View Questions review)
  - Short-answer sets stay out of this shelf entirely; they live in Mock → Sectional
- **Mock → Sectional** — four exam sections (QA / VARC / RC / LRDI). The QA tab lists the six
  **short-answer sectionals**: 15 numeric answers, 60 marks, 45 minutes, +4 with no negative
  marking, answered on an on-screen number pad exactly as in the real Indore SA block. Every
  paper draws 3 questions from each of number system, algebra, geometry, arithmetic and modern
  maths. Sections without papers still state where their drills live and link into Practice
- **Newest addition:** IPMAT Indore Mixed Mocks 05-07 (90 items each) and IPMAT Rohtak
  Mocks 04-06 (120 items each), every item held to its own paper's area table by
  `tools/exam_standard.py` and `tools/rohtak_standard.py`
- Fixed paper blueprints; no random easy-template sampling
- Section-locked timers for Indore, IIMB UG and IIMK BMS
- Shared timers and free section switching for JIPMAT, DBE and **Rohtak** — the
  Rohtak paper sets no sectional time limit, and 2026 candidates reported moving
  between sections freely within one 120-minute window
- MCQ + numeric short-answer input for Indore
- Save & Next, Mark for Review, Clear Response, question palette
- Resume unfinished attempts, auto-submit on timeout
- Negative marking, section score breakdown, accuracy, answer review
- Explanations, shortcuts and common traps for every question
- Local-only attempt history and best scores
- Old v1 sessions/scores are retired automatically because the question bank changed

### Dedicated Exam Coverage

| Mock | Target Exam |
|---|---|
| IPMAT Indore | IIM Indore IPM |
| IPMAT Rohtak | IIM Rohtak IPM |
| JIPMAT | IIM Jammu & IIM Bodh Gaya |
| IIMB UG | IIM Bangalore UG admissions test |
| IIMK BMS | IIM Kozhikode Bachelor of Management Studies |
| IIMB DBE | IIM Bangalore BBA Digital Business & Entrepreneurship |

Each mock is dedicated to its specific institution and format without conflating other colleges into a single shared listing.

### Pattern notes

- **Indore:** QA-MCQ 30 / QA-SA 15 / VARC 45, 40 minutes each. +4 correct, −1 wrong MCQ, 0 wrong SA. The practice order follows the requested QA-MCQ → QA-SA → VARC sequence; the official notification says the table does not indicate final section order, so follow exam-day instructions.
- **Rohtak:** QA 40 / LR 40 / VARC 40 in that order, **one 120-minute window** with no sectional lock. +4/−1/0, multiple choice throughout. Optional IPL legal reasoning is not included.
- **JIPMAT:** QA 33 / DILR 33 / VARC 34, shared 150-minute timer. +4/−1.
- **IIMB UG:** QADI 30 / LR 15 / VARC 15 with 60/45/30-minute sections. Practice scoring uses +1 correct and −1/3 wrong, reflecting the published one-third negative marking; the 2027 FAQ confirms negative marking but does not restate per-question marks.
- **IIMK BMS:** VA 50 / QA 50, 60 minutes each. +3/−1.
- **IIMB DBE:** VARC 20 / QADI 20 / LR 10 / GA 10, shared 90-minute timer. +1/0. Distribution follows the official 2024 published paper; confirm the latest brochure for future cycles.

Official pattern sources are linked inside the mock library.

## Content model

- `src/content.js` — user-supplied Learn / Practice / Daily content and mock references.
- `src/mock-data.js` — generated v2 mock bank, full-length papers, sectional papers, practice drills, patterns and sources.
- `src/daily-varc.js` — the Daily VARC course UI (dashboard, teach cards, quizzes, revision list).
- `src/daily-varc-data.js` — generated course data (`tools/build_daily_varc.py`), do not hand-edit.
- `tools/generate_mock_data.py` — deterministic curator/assembler; regenerates `src/mock-data.js`.
- `tools/hard_qa.py`, `tools/hard_qa_extra.py` — exam-plus QA MCQ/SA items.
- `tools/hard_di.py`, `tools/hard_di_jipmat.py` — audited data-interpretation sets.
- `tools/hard_lr.py` — logical-reasoning sets and standalone items.
- `tools/hard_verbal.py`, `tools/verbal_data.py` — dense RC passages and verbal items.
- `tools/hard_ga.py` — conceptual general-awareness items for DBE.
- `src/mocks.js` — mock catalogue, CBT runner, number-pad short answers, scoring, resume and results.
- `src/app.js` — homepage, planner, dialogs, placeholders and mock entry point.
- `src/styles.css` — homepage styling plus mock-library/CBT styling.
- `build.py` — embeds fonts, illustration, data and scripts into `index.html`.

To regenerate mock data and rebuild:

```bash
python tools/generate_mock_data.py
python build.py
```

The question bank is original exam-plus practice material, not official previous-year papers. Papers use fixed blueprints and syllabus-mapped tags; option placement is deterministic, not random question sampling.

## Adding your own content later

Edit `src/content.js`:

```js
learn: {
  QA: [{ title: 'Topic', body: 'Your explanation.' }],
  VARC: [],
  LRDI: []
},
practice: {
  QA: [{ question: '…', options: ['A','B','C','D'], answer: 0, explanation: '…' }],
  VARC: [],
  LRDI: []
},
daily: { VARC: [], QA: [] }
```

Then run `python build.py`. The homepage status labels update automatically.

## Accounts, guests and progress

Orbit works signed-out. Accounts are entirely optional and, until the step in
[`ACCOUNTS_SETUP.md`](ACCOUNTS_SETUP.md) is done, the app runs in **local-only
mode** with no backend at all.

| | Guest | Signed in |
|---|---|---|
| Mock papers | 1 | all 14 |
| Practice sets | 3 | all 58 (1,520 questions) |
| History | this browser only | saved to the account, every device |
| Improvement tracking | current session only | full timeline, trend and score chart |
| Sign-in | – | Google, GitHub, Facebook, email link |

Guest attempts are never discarded on sign-up: local and remote attempts are
merged on a per-device id, so a student keeps the work they did before
registering. Guest allowances are checked in one place, `ORBIT_AUTH.canStart()`,
and the gate opens the sign-in dialog with copy specific to what they hit.

Phone/SMS sign-in is deliberately absent — Supabase phone auth needs a paid SMS
provider. `ACCOUNTS_SETUP.md` documents the two-line addition if it is ever
wanted.

### Where the code lives

- `src/auth.js` — session, provider sign-in, local/remote attempt storage, merge, summary maths
- `src/accounts.js` — header button, sign-in dialog, guest gating, progress panel, Terms and Privacy
- `src/config.js` — the two PUBLIC Supabase values plus legal settings
- `assets/vendor/supabase-2.119.2.js` — pinned client, embedded at build time
- `supabase/migrations/0001_accounts_and_progress.sql` — tables, RLS, policies, profile trigger
- `vercel.json` — build command, security headers and CSP

### Security model

The page only ever contains the **publishable** key, which is safe in a browser.
Every table has Row Level Security **enabled and forced** and every policy is
scoped to `auth.uid() = user_id`; the `anon` role has no table grants. Passwords
are never collected — email sign-in is a one-time link. User-supplied text is
written with `textContent`, never `innerHTML`.

`build.py` refuses to build if `ORBIT_SUPABASE_KEY` looks like a service-role or
`sb_secret_` key, because that key bypasses RLS entirely. CI greps the finished
page for the same thing.

Two Supabase values are injected at build time from `ORBIT_SUPABASE_URL` and
`ORBIT_SUPABASE_KEY`. With neither set, the placeholders survive, output stays
byte-reproducible, and the site runs local-only.

## Local-only behaviour

Planner date, strategy, doubts, mock sessions and attempt history are stored in `localStorage` on the device. Ask Doubt is a local note form, not a connected answering service. Signed-out visitors are guests and are capped as described above.

## Verification

The delivered build was tested with Playwright for:

- Homepage parity and no horizontal overflow from 320px to 1920px
- Navigation, planner, strategy, local doubts and placeholder states
- Mock catalogue, instructions, section locks, shared timers
- Indore MCQ/SA scoring, mark/review, resume and auto-advance
- IIMB negative marking, JIPMAT section switching, practice drills
- Offline standalone `index.html` with embedded fonts, artwork and data
- v2 data audit: 530 questions, 6 papers, 12 drills, no duplicate options, no duplicate exact questions, balanced MCQ answer positions

Accounts are checked on every pull request by `tools/accounts_probe.js` (43
checks: boot, caps, progress maths, the legal pages, and that no secret key or
third-party script reached the build) and `tools/gate_flow_probe.js` (17 checks
that click the real UI through the whole guest journey). CI also parses the
Supabase migration with a PostgreSQL grammar and greps the finished page for
service-role keys.

### Question-bank audit

`tools/audit_bank.py` re-solves every algebra item independently of the stored
key and checks structure, formatting and answer-position balance:

```bash
python3 tools/audit_bank.py --json /tmp/audit.json
```

Current state (from `python3 tools/shelf_counts.py`, which reads the library
the page ships rather than a typed number): **8,352 questions, 36 full-length
papers (20 written to a published pattern, 16 real past papers), 77 sectional
papers, 360/360 algebra items solved, 0 key mismatches, 0 errors, no question
repeated anywhere in the bank**.

Those counts are the ones the site publishes, so they are derived and gated
rather than written down here by hand: `tools/build_og_image.py` draws the
share card from them, `build.py` writes the social description from them, and
`tools/check_site_claims.py` fails CI if any published page disagrees. The
README previously said "14 full-length papers, 47 sectional papers", which had
been wrong for a while in both directions.

`IPMAT Indore — Mixed Mock 04` is a newly authored paper: 90 fresh items in the
published Indore split (30 QA-MCQ, 15 QA-SA, 45 VARC), mixed difficulty with no
warm-up section. It is built by `tools/fresh_papers/add_papers.py`, which refuses
to write unless all 90 items pass structural checks, share no prompt skeleton
with anything already in the bank, and carry the full 4-tier explanation. Every
numeric key is *computed* by `tools/fresh_papers/qa_gen.py` rather than typed.
Mock 05 and 06 are queued and need their own 90 items each.

Practice and Mock are separate shelves. **Practice** holds the topic drills and
the sectional papers, grouped by area and reached through the area → topic
chart. **Mock** holds the 35 full-length papers and the Sectional library, which
carries the ten Indore short-answer papers alongside the QA, VARC and LRDI
sectionals — 77 sectionals in all. A practice set and a mock run on the
same engine, so both get the palette, mark-for-review and the analysis screen.

Two tools own the data shape:

- `tools/restructure.py` moved the drills into `practice` and rebuilt each one
  from questions whose own `topic` belongs to that drill, so a drill can no
  longer pick up a caselet from another subject.
- `tools/move_sectional_to_practice.py` moved the 47 sectional papers into
  `practice`, retagged them `kind: "sectional"`, grouped them under
  Arithmetic / Algebra / Geometry, and left `topics` empty so Mock no longer
  lists them.

## Accounts and saved progress

Sign-in is Supabase Auth. The browser credentials live in **`supabase/config.json`**
(next to the migrations) and `build.py` reads them automatically:

```json
{
  "url": "https://<project-ref>.supabase.co",
  "publishable_key": "sb_publishable_..."
}
```

Both values are public by design — they are what every visitor's browser sends —
and every table is guarded by Row Level Security. A **service-role key must never**
go here: `build.py` refuses to build if it detects one, and the deploy workflow
refuses to publish a page that contains one.

The live project ref is `pwqqmgysmvvjnycnjjel`. **`SUPABASE_SETUP.md`** records
which project is live, which one is not, how the tutor function is deployed, and
what to check when a deploy appears to do nothing. Read that before touching a
function: a merged pull request is not a deploy, and a deploy to the wrong
project changes nothing at all.

Keeping the pair in the repository (rather than only in CI secrets) is
deliberate: a fork, a local build, or an unset secret then still produces a page
where sign-in works. `ORBIT_SUPABASE_URL` / `ORBIT_SUPABASE_KEY` in the
environment override the file, which is useful for pointing a build at a
different project. With neither present the app falls back to local-only mode.

**Signing in.** Email + password is the method that needs no extra setup:
`Create account` and `Sign in` are two modes of the same dialog, with
client-side validation (valid email, 8–72 characters, matching confirmation on
signup) and Supabase's own errors translated into plain sentences ("That email
and password do not match an account"). Sessions persist across refresh and
reopen because the client stores them and refreshes the token; a signed-in
student stays signed in until they press Sign out.

The Google and GitHub buttons are wired but need each provider enabled in the
Supabase dashboard with a client id and secret (Facebook was removed: it needs
app review before anyone but the app owner can sign in).

Supabase does not expose which providers are enabled to a browser, so the page
learns a provider is off by attempting it once and reading the error. After
that the button is marked unavailable and its tooltip carries the reason.

A rejected sign-in is never silent. Whether Supabase reports it in the query
string or the hash, the page reads the reason, translates it ("The sign-in
provider rejected our callback address…", "That account was not allowed to
sign in…"), strips it from the address bar and opens the dialog on the message.
`tools/oauth_errors_probe.js` covers each of those paths — a failed OAuth
return used to look exactly like a page that did nothing, which is how the
original "the login button does nothing" report stayed hidden.

**Forgot password.** The reset email is sent by Supabase, and coming back from
that link now asks for a new password instead of just signing you in. That
matters more than it sounds: an account first created through Google or GitHub
has **no password**, and this is the only way to give it one — Supabase refuses
to add a password to an existing account any other way, so "create account again"
returns *user already registered*.

Because reset email needs a mail server and this project has **no SMTP
configured**, the reliable route is the one that needs no email at all: sign in
with Google or GitHub, open the account panel, and choose **Set a password for
this account**. The account keeps its provider and gains a password, so either
method works afterwards. The panel also says which provider you are using.

If you do want reset email, set a custom SMTP server (Project Settings → Auth →
SMTP). Until then Supabase's built-in sender is best effort and may refuse.

**Progress.** Mocks and practice sets are one row per finished attempt in
`attempts`. Daily VARC is a different shape — the day you are on plus your score
in each of the three tracks — so it is one `jsonb` document per student in
`daily_progress`, read and written whole. On sign-in the device's copy and the
account's copy are **merged**, not replaced: per day and per track the better
score wins and the earliest start date is kept, so signing in on a second device
cannot wipe a better result earned on the first, and work done as a guest is
folded in rather than discarded. `tools/daily_progress_probe.js` plays a track,
reloads the page and checks the account still holds the result.

Schema lives in `supabase/migrations/` (idempotent): `0001` for profiles and
attempts, `0002` for daily progress. Run both once per project.

## Legal pages

`Terms of Use` and `Privacy Policy` live in `src/accounts.js` (`LEGAL`) and open
in a dialog from the footer and from the sign-in form. The contact address comes
from `src/config.js` (`legal.contactEmail`) and is used by the footer link and
the policy itself, so the two cannot drift apart.

The privacy policy is written against what the code actually does — including
the facts that a paragraph of it once got wrong: passwords are stored as bcrypt
hashes (not "no password exists"), Google and GitHub sign-in means those
providers process authentication, daily VARC progress is stored, and guest work
stays on the device until sign-in merges it. `tools/privacy_policy_probe.js`
asserts those claims and that the policy is reachable from both entry points, so
the text cannot silently fall behind the implementation again.

## Daily VARC

Daily → VARC opens a dated course rather than a question list. Day 1 is the day
you first open it; the day number then follows the calendar, and a missed day
stays available.

Each day offers **three separate tracks**, and a student sits whichever they
choose. Each track teaches its own material first and only then asks questions
on it, so nothing is asked while a lesson is still on screen.

- **Vocabulary** — 20 word cards (meaning, pronunciation, the spoken sound, an
  example sentence, synonyms), then a 27-question paper on those words: one-word
  fill in the blank, synonym, meaning, closest pair and odd one out.
- **Idioms & phrases** — 15 idiom cards, then 15 questions on them.
- **Reading comprehension** — one exam-level passage, then five questions. The
  passage is plain text with no audio, and it stays available while answering,
  as it does in the exam.

The two vocabulary tracks are never mixed: an idiom question never appears in
the word paper, and vice versa. Options are drawn from the same part of speech
as the answer, so a definition cannot be spotted by grammar alone, and no word
is asked the same shape twice.

Which words you miss are stored on the device and returned in the next day's
revision block.

A few things are worth knowing about how it is built:

- `tools/build_daily_varc.py` parses the two PDFs and writes
  `src/daily-varc-data.js`. It is deterministic (fixed seed), and CI re-runs it
  and fails if the committed file differs, so a lesson can never drift from its
  source.
- The reading passages are original prose written for this project, not
  copied from any published paper: 60 passages at roughly 450 words each, with
  five IIM-style questions apiece (central argument, inference, author's
  attitude, application, assumption). They live in `tools/daily_rc/bank_*.py`;
  `python3 tools/daily_rc/assemble.py` validates them — four distinct options, a
  valid answer index, an explanation, length in range — balances where the
  correct answers sit, and writes `passages.json`, which the course generator
  attaches to each day. The generator and the assembler only read that file, so
  the course rebuilds without them.
- Pronunciation comes from **CMUdict** (`pip install cmudict`), converted from
  ARPAbet into a respelling a beginner can read. Words it does not list fall
  back to spelling rules; all 824 headwords currently resolve.

The spoken part uses the browser's Web Speech API. When that is unavailable,
the card plays a short inlined cue sound instead and says so, rather than
pretending to speak.

Source PDFs are not committed (they are the student's own material). To rebuild
from scratch, drop them in and run the parse step described at the top of the
generator.

## Repairing content

Content fixes are applied by tool, never by hand-editing the 2 MB data file:

```bash
cp src/mock-data.js /tmp/mock-data.backup.js   # keep a backup: stages rewrite prompts
python3 tools/apply_fixes.py                   # tools/item_fixes.py (idempotent)
python3 tools/normalise_text.py                # typography only
python3 tools/fix_logchains.py                 # alg-log q01-q05 / q11-q15
python3 tools/fix_content.py --dry-run         # review before writing
python3 tools/fix_content.py
python3 tools/audit_bank.py                    # must stay at 0 errors
python3 tools/verify_puzzles.py                # brute-force check of every puzzle key
python3 tools/rebalance_answers.py --dry-run   # even out answer positions per paper
python3 build.py
```

`tools/item_fixes.py` holds the hand-curated per-question repairs (keys, options,
prompts, passages and rewritten explanations). `tools/algebra_text.py` holds the
algebra derivations and is the source of truth for those explanations — the
auditor imports it as a second, independent solver. The puzzle passages were
rebuilt with `tools/gen_seating.py` and `tools/puzzle_solver.py`, both of which
refuse to emit a puzzle that does not have a unique solution.

`tools/rebalance_answers.py` redistributes the correct option inside a paper so
that no position dominates (every paper now sits between 22% and 28% per slot).
It only permutes options, never rewrites them, and every paper uses its own
disjoint set of question ids, so no other paper is affected.

Duplicate questions are checked inside the topic drills as well as across the
full papers, because the drills are separate papers too. When that rule was
added it found the tail of each subtopic Mock 01 re-used as the start of Mock 02
in Geometry and Algebra; 80 items were rewritten by `tools/geo_dupe_fixes.py`
and `tools/alg_dupe_fixes.py`. Both tools compute every answer from the numbers
in the question and refuse to write an item whose key disagrees with the
computation, and the algebra one also refuses a prompt that the independent
solver in `tools/algebra_text.py` cannot reproduce.

The auditor also compares every question's stem *and* option set across papers:
the same question appearing in two mocks is an error, because a student who has
already sat one paper would simply recognise it. Only verbatim repeats are
flagged — two questions may legitimately share a short stem such as "Who sits
opposite B?" while asking about different passages.

`tools/verify_puzzles.py` re-solves each puzzle passage by brute force and
compares the result with the stored key, so a hand-edited explanation can never
silently diverge from the keyed answer.

Run `tools/apply_fixes.py --dry-run` first; it validates every MCQ (four
distinct options, key in range) and refuses to write while problems remain.

## The Rohtak mocks, and how they are held to the paper

The three Rohtak papers are built, not written. The script that builds them is
`tools/rohtak_rebuild.py`; `tools/rohtak_mocks/build_rohtak.py` is the original
assembler, now only a home for its item generators, and refuses to write.

```bash
python3 tools/apply_fixes.py            # curated item repairs (idempotent)
python3 tools/rohtak_rebuild.py         # deal the three papers, then grade them
python3 tools/rohtak_standard.py        # the gate: exit 1 on any drift
python3 build.py
```

**The defect this section exists for.** The papers carried the line "Exam
standard · calibrated to the 2025/26 Rohtak papers" while nothing in the build
looked at difficulty. Items were dealt by paper offset and then *labelled*
afterwards, so rohtak-06's QA came out 40/40 "Medium" and the label still said
calibrated. Three separate things were wrong, and all three are now checked:

* **Selection ignored difficulty.** `deal()` now takes each section's band as
  a target and draws that share from each topic's own hard/middle/easy slices,
  so the mix is decided before the deal rather than described after it.
* **The gate only had a ceiling.** `max_hard_share` meant a section with zero
  hard items passed cleanly. `rohtak_standard.py` now enforces a *band* per
  section plus a floor on the median item, both measured with the same
  `rigor()` function the builder deals with — so the builder and the gate
  cannot drift apart. `rigor()` counts rate/change/comparison terms, distinct
  quantities and separate conditions, and for VARC the kind of question asked
  (whole-passage inference counts; a paragraph-anchored lookup counts less). It
  deliberately does **not** count the length of the worked solution: that
  measured the author, not the question.
* **The "every item has a trap" rule was near-vacuous.** The builder manufactured
  a note for any item that lacked one, and one note served twenty devices. The
  gate now rejects a note shared by three or more items when it belongs to that
  manufactured family, and the generated LR devices write their trap from their
  own stem and key (`tools/rohtak_lr.trap_for`).

**What "a notch tougher than the real paper" means here**, measured on that
function against the real 2019 and 2020 papers in the same bank:

| Section | Real papers (hard) | Mocks (hard) | Real median | Mock median |
|---|---|---|---|---|
| QA | 10–22% | 42–48% | 7.5–8 | 9 |
| LR | 20–26% | 32% | 6 | 7 |
| VARC | 0–12% | 8–15% | 0 | 0 |

Two papers claim more than the other on a section, and their `difficulty` line
says so: the sentence is derived from the measurement at build time and names
the sections that beat it, instead of asserting the whole paper is above the
paper. A section that measures level with the real paper says "level with".

**What was removed.** Topic concentration inside QA (72% of a section on one
compound label while the whole section held four labels), the duplicate stems
that shipped because the dedupe keyed on the options rather than the passage,
a `₹-20 more` option, a population priced in rupees, an unreachable two-stage
rate stem, and a shortcut on `roh3-qa-14` that described a different question.
`tools/rohtak_standard.py` now checks each of those directly.

## Short-answer sectionals

The six `IPMAT Indore — SA Sectional` papers reproduce the 15-question short-answer block that
opens the real Indore paper (60 marks, 45 minutes, no negative marking). They are generated, not
hand-written:

- `tools/new_topics/sa_recipes.py` — 25 exam-style recipes across five families. Every key is
  computed and must be a plain positive integer, because the exam keypad only accepts digits.
- `tools/new_topics/sa_papers.py` — the fixed rotation: three recipes per family, per paper.
  The blueprint is identical across papers; the content rotates.
- `tools/new_topics/add_sa_papers.py` — writes the papers into `src/mock-data.js` and refuses to
  write unless every gate passes (`--check` verifies the committed state).
- `tools/new_topics/verify_sa.py` — recomputes all 90 keys by an independent route.
- `tools/sa_exam_probe.js` — asserts the exam interface: number pad, no candidate name, +4/0.

```bash
python3 tools/new_topics/add_sa_papers.py --check   # uniqueness, integer keys, four tiers
python3 tools/new_topics/verify_sa.py               # independent recomputation of every key
node tools/sa_exam_probe.js                         # the exam interface itself
```

## VARC sectionals, old and new

Indore's verbal section changed shape in 2025. Measured off the real papers, vocabulary
fell from 44% of the section to 14%, paragraph completion rose from 8.9% to 23.3%, and
conversation analysis appeared for the first time at 13.3%. The section stayed at 45
questions in 40 minutes, 40 MCQ plus 5 typed para-jumbles.

Two papers (`src/varc-sectionals-latest.js`, shelf "2025–26 pattern") are built to that
measured composition. Twelve older papers (`src/varc-sectionals.js`) keep the previous,
vocabulary-heavy shape on purpose: they are harder-than-required practice, and relabelling
them as current-pattern papers would be dishonest. They are not retuned, and nothing asserts
that they match the new section.

What is asserted is that their copy matches the engine:

```bash
python3 tools/verify_varc_latest.py --check     # the two new papers, against the real papers
node tools/varc_latest_probe.js                 # a new paper opens and marks like the real section
node tools/varc_old_sectionals_probe.js         # the twelve older papers say what the engine does
```

The last of those exists because three defects survived in twelve published papers at once.
Every note promised the five typed jumbles at "+4/0" while the engine charged −1 for them
(a typed answer is exempt only in a section that declares `qtype: 'sa'`, and every VARC
paper declares `'mixed'`); the difficulty label called twelve papers holding five typed
questions each "MCQ only"; and twenty-five of the sixty typed jumbles — all of them in mocks
02–06 — carried a one-line "Exam Trap" where a full explanation belongs.

`tools/varc_sectional_probe.js` could not catch any of it. It declares four shelves and uses
none of them: it resolves the Exam Standard group by name and runs its checks over that group
only, so the Starter shelf — six of the twelve papers — is never opened and never sat. Two
scope checks do iterate that group (`sectional_scope_probe.js`, `practice_not_sectional.py`),
but neither reads its copy, which is where all three defects lived. The new probe covers all
twelve and does not take the marking on trust: it sits a paper, types five wrong orders, and
requires the score to be −5.

## Phone layout

The site is usable on a phone without touching the laptop design. The browser picks the
layout from the screen size, and a student can pin a choice, which is remembered:

- **Phone** — the exam takes the full screen. The question gets the whole width, the
  question palette slides in as a sheet from a `☰ 3/15` button in the top bar, answers go
  in on a thumb-sized number pad, and the action bar stays pinned to the bottom.
- **Laptop** — unchanged: question and palette side by side, 280px sidebar.

`data-viewmode` on `<html>` is the single switch, so the exam shell, the number pad and the
catalogue all follow it. A one-time prompt appears after a student has answered enough
questions to have formed a view, and offers both layouts plus "reset to automatic".

Guards, both in CI:

```bash
python3 tools/mobile_layout_audit.py   # resolves the real CSS cascade per breakpoint
node tools/mobile_probe.js             # palette sheet, pad, remembered choice
```

The audit exists because jsdom cannot evaluate media queries and no browser is available in
CI, so it computes the cascade itself. It was written after a specificity bug: a later
`.mock-dialog.exam-mode .mx-exam` rule pinned a 280px sidebar column over the small-screen
media query, which squeezed the question into ~130px on a 412px phone.

### The review screen on a phone

Review mode had the same bug, one screen further on. `.mock-dialog.review-mode .mx-rev-body`
set `minmax(0,1fr) 280px !important`, which outranked the `62.5rem` fallback near the top of
`styles.css`; on a 360px handset the question stem was left about 110px and broke one or two
words to a line while the palette, the least useful thing to read a question with, kept a
third of the display.

The fix is not a new design. Exam mode had already been given a phone treatment -- one
column, a compact toolbar, and the palette as a drawer that slides in from the right over a
scrim from a `▦` button -- so review now uses the same one:

- the question gets the full width, with `word-break: normal` so lines break at words;
- `▦` opens the palette as a right-hand drawer (`min(21rem, 90vw)`, `translateX(105%)` when
  closed) over a scrim, with its own heading and close control;
- the drawer closes on the scrim, on its close control, and when a question is chosen --
  otherwise it would sit on top of the question it just navigated to;
- the toolbar becomes two explicit rows (Back and the section tabs, then the three glyph
  buttons), and long button words give way to glyphs while `aria-label` keeps the full name.

Both forms carry the rules: the `@media (max-width: 56.25rem)` block and the
`html[data-viewmode="phone"]` mirror, as the exam shell does. Guards:

```bash
python3 tools/mobile_layout_audit.py   # review resolves to one column at 412px and 360px,
                                       # and to two columns at 1440px
node tools/review_mobile_probe.js      # 35 checks: the drawer opens, closes, navigates,
                                       # and keeps its close control across renders
CHROMIUM_PATH=/path/to/chrome python3 tools/mobile_screens.py
                                       # 24 checks in a real browser, with screenshots
```

`mobile_screens.py` exists because the cascade audit and jsdom between them
cannot see what a font does to a glyph, or what a flex parent does to a child's
height. Running it against the first version of this fix turned up three things
neither guard could: `⛶`, `▦` and `💡` rendered as empty boxes because the
handset drawing fonts do not carry them (they are sprite icons now); the question
body sized to its content and left half the screen blank, so the pager floated
in mid-air (the body takes the rest of the shell now); and the page was 388px
wide on a 360px screen, which dragged every `position: fixed` element 28px past
the right edge — the review palette drawer included.

That last one was not the review screen's fault. On a 360px handset the site
header carried 403px of buttons and gaps, so the menu button hung off the edge
and widened the document. The layout switch is hidden below `42.5rem`: on a phone
it switches a phone to a phone, because `autoViewMode()` already picks the phone
layout at any width at or below 900px, and the one-time "How are you studying?"
panel still offers both. Since a page wider than the screen moves every fixed
element, the browser check asserts that first.

The audit compares the media-query form against the pinned form for the toolbar, the palette
grid and the stem wrapping, so the two cannot drift apart. It also gained an attribute-value
reader: it previously understood `[hidden]` but not `[data-viewmode="phone"]`, so every pinned
rule looked like it applied at every width. That flaw hid the same class of bug in reverse.
