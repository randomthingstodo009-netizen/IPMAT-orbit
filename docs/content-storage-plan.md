# Orbit website content on B2

Existing Orbit content remains in the Vercel deployment. New, explicitly
published resources can be stored in the separate private B2 website bucket;
this is independent of the private student-file bucket and credentials. Vercel
still hosts the website, and deployment storage may continue growing as builds
and retained deployments accumulate. No automatic 9 GB switch exists.

## What this implements

The `site-publish` function accepts validated JSON, PDF, PNG and JPEG files
(up to 3 MiB) from a trusted operator with the dedicated Vault token. It stores
assets under a SHA-256-addressed name. It is not a browser upload interface;
never expose the token to students. The B2 key is restricted to the website
bucket and is stored in Supabase Vault. `site-content` serves only assets
explicitly registered in `orbit_site_catalog`, with a 120-per-minute global
uncached-fetch budget. Monitor B2/Supabase usage and availability; this budget
is not a complete abuse-prevention or cost-control solution.

The generic home resources section is not displayed. Catalog entries of
kind `mock` can appear in the existing full-length, sectional, practice and
previous-year shelves. They use the same timer, scoring, sign-in gate, saved
sessions and question review. If the catalog or asset is unavailable, existing
local content remains available and failed B2 loads leave saved attempts intact.

## Publishing workflow

1. Use the trusted `site-publish` function with the `orbit_site_publisher_token`
   stored in Supabase Vault; its response contains the asset name. Never put
   the Vault token, service-role key or B2 credentials in the browser, Git or
   chat. The service role is the only role allowed to verify this token.
2. Review the content. A trusted operator must insert the returned asset name,
   title and description into `public.orbit_site_catalog`. Anonymous and
   ordinary authenticated accounts have read-only access to this catalog.
   An upload alone does **not** publish it on the website.
3. Reload Orbit and verify the new resource and its contents. To unlist an item,
   remove its catalog row. Previously fetched immutable content can remain in
   browser/CDN caches for up to one year, so **never publish private content**.

The standalone `tools/b2_site_publish.py` is an alternative uploader requiring
separately supplied environment credentials; it cannot automatically retrieve
Vault secrets. It validates file formats and bucket separation but also requires
catalog registration. It supports files up to 20 MiB, while the deployed
`site-publish` function has the lower 3 MiB limit.

## Indore Topic Wise sets

The complete held-paper IIM Indore Topic Wise collection is exported as **47
separate B2 mock assets**: 670 unique questions in 682 topic placements (the
12 cross-topic placements are deliberately duplicated into each relevant topic).
The packs retain each question's source-paper provenance, passage and worked
solution, typed/MCQ answer type, and the 46 checked-in table exhibits. The held
paper inventory is 2019 (100), 2020 (60), 2021 (60), and 2022–2026 (90 each),
for 670 total questions. Unlinked Indore Mock 10–12 practice banks are not
represented as previous-year papers.

`node tools/export_indore_topic_b2.cjs b2-staging/indore-topic-wise` builds the
content-addressed JSON and `publish-manifest.json` from the checked-in Topic
Wise bank. `node tools/indore_b2_payload_probe.cjs b2-staging/indore-topic-wise`
validates every asset against the lazy B2 loader, including complete question
counts, per-question provenance, cross-topic placements, exhibits, and the
local-card fallback/replacement behavior. Staging is ignored by Git. The
`previous-topic` loader accepts Indore's QA Data Interpretation shelf as well
as its conventional QA, VARC and LRDI shelves.

## CAT Topic Wise sets

The CAT Topic Wise shelf can be exported as **239 B2 mock assets containing
1,629 topic placements of 1,619 distinct reconstructable held-paper questions**,
plus 58 image assets used by exhibits and image-only choices. Of the distinct
questions, 276 have reconciled keys; 1,343 remain explicitly void/unscored
(1,344 unscored placements because one void question is cross-listed). Eleven
of the 1,630 paper records are not reconstructable with the held choices or
required context and are not included on topic shelves. The export preserves
secondary-source caveats, per-question paper provenance, and void flags; it
never exports a candidate key for an unscored record.

`node tools/export_cat_topic_b2.cjs b2-staging/cat-topic-wise` recreates the
content-addressed JSON and image assets and a `publish-manifest.json` from the
checked-in bank. Staging output is ignored by Git. `node
tools/cat_b2_payload_probe.cjs b2-staging/cat-topic-wise` validates the whole
payload against the lazy B2 loader, including scored and unscored MCQs/typed
items, multi-key answers, provenance, source caveats, image-only choices and
exhibits. The B2 loader accepts the `cat` and CAT review previous-topic shelves
and replaces the corresponding local CAT card only after its catalog row is
read; if the catalog is unavailable, the local shelf remains as fallback. All
B2 question IDs are unique per topic set, including deliberately cross-listed
questions.

Register each mock JSON row with its `previous-topic` metadata and each figure
row as a `resource`, so the read-only `site-content` function can serve the
embedded exhibits. The complete CAT release is catalogued as version 2: 239
mock rows, 1,629 topic placements, 1,619 distinct reconstructable source
questions, 1,344 explicitly unscored placements, and 58 figure assets. Version-2
paper and question IDs are distinct from the earlier immutable CAT release; the
older 55 CAT rows remain catalogued for saved-session compatibility. The loader
keeps their descriptors available but displays the version-2 archive-backed
sets. Eleven archive records remain excluded because their choices or context
cannot be reconstructed. Do not publish the transient staging bundle or transfer
link; remove them after importing. Keep the import credential in Supabase
Vault, not in a browser, source file or Git.

## Publishing interactive papers and practice sets

A generic resource JSON does not automatically become an interactive mock. Use
this explicit versioned format; examples are illustrative only and must be
reviewed for correctness before publication:

```json
{
  "version": 1,
  "paper": {
    "id": "b2-example-01", "kind": "full", "patternKey": "rohtak",
    "exam": "Rohtak pattern", "title": "Example mock", "subtitle": "Practice paper",
    "durationMin": 60, "questionCount": 2,
    "sections": [{"key": "qa", "short": "QA", "label": "Quantitative Ability",
      "qtype": "mixed", "durationMin": 60, "count": 2,
      "questionIds": ["b2-example-01-q1", "b2-example-01-q2"]}]
  },
  "bank": {
    "b2-example-01-q1": {"id": "b2-example-01-q1", "qtype": "mcq",
      "prompt": "What is 2 + 2?", "options": ["3", "4"], "answer": 1,
      "explanation": "Two plus two is four."},
    "b2-example-01-q2": {"id": "b2-example-01-q2", "qtype": "sa",
      "prompt": "What is 1 + 1?", "answerText": "2", "explanation": "One plus one is two."}
  }
}
```

- IDs must start `b2-`, contain only lowercase letters, digits and hyphens,
  and be globally unique for both papers and questions. A changed paper is a
  **new ID and new questions**, never a replacement of an existing ID.
- For `kind: "full"` or `"previous"`, `patternKey` must name an existing
  full-mock pattern in `src/mock-data.js`; its marking and locked/shared timing
  rules apply. Locked-section durations
  must add to the total. Each section has a positive integer duration and a
  type `mcq`, `sa`, or `mixed`; its count must match the unique listed IDs.
  Each MCQ has 2–8 options and a zero-based integer answer index; typed
  questions have a string `answerText`. All questions need an explanation.
  The format supports plain-text `topic`, `passage`, `shortcut` and `trap`.
  Question text, including inequality symbols, is displayed as text, not HTML.
  Metadata labels must not contain angle brackets. `void: true` marks a
  question dropped from scoring. Up to 250 questions, eight sections and 3 MiB
  per paper are accepted by the loader.
- **Sectional and practice:** use the same outer `version`, `paper` and `bank`
  shape, changing the paper to `kind: "sectional"` or `"practice"`, with
  `subject` set to `"QA"`, `"VARC"` or `"LRDI"`, an `area` shelf name and an
  optional `subtopic`. For example:

  ```json
  {"id":"b2-arithmetic-01","kind":"practice","subject":"QA",
   "area":"Arithmetic","subtopic":"Percentages","exam":"Practice",
   "title":"Percentages practice 01","durationMin":10,"questionCount":1,
   "sections":[{"key":"main","short":"QA","label":"Arithmetic",
      "qtype":"mcq","count":1,"durationMin":10,
      "questionIds":["b2-arithmetic-01-q1"]}]}
  ```

  This object is the `paper` inside the JSON asset, not a complete asset by
  itself: the `bank` must contain its referenced question, as in the full example.
  Sectional sets appear under their subject/block in Mock → Sectional **and**
  under the chosen Practice area; practice sets appear only under Practice.
  `block: "di"` or `"lr"` can route an LRDI sectional to that specific block.
  These sets use the existing practice runner: a shared timer, +4 correct,
  −1 wrong, with wrong typed answers free only in an `sa` section. For mixed
  sections typed answers carry the same penalty as MCQs. `pj` questions are
  typed orders of letters or digits. Question authors must review the accuracy
  of the answer and explanation before publishing.
- **Previous year:** use `kind: "previous"` with a full mock pattern and an
  `exam` name containing `"previous year"`. Topic-wise previous-year sets use
  `kind: "previous-topic"`, `subject`, `previousSection` and `institute`
  (`indore`, `rohtak` or `jipmat`). Valid sections: QA uses `arithmetic`,
  `algebra`, `geometry`, `numbers` or `modern`; VARC uses `varc`; LRDI uses
  `lrdi` or `data`. Supply `sourceByQuestion` mapping **every** question ID to
  its real paper and year, e.g. `{"b2-py-q1":"IPMAT Indore 2024"}`. This
  provenance is shown on the question. Only publish genuine, properly sourced
  and permitted papers as previous-year content; practice must not be labelled
  as an official paper. Topic-wise sets use the same practice marking rules.
- **Question images:** first publish and catalog a PNG or JPEG asset as a
  resource. Add `imageAsset` (its returned `site-assets/sha256-…` name) and
  descriptive `imageAlt` to a question, with optional `imageCaption`. The
  runner loads it through the same allowlisted proxy, including on review;
  a missing image displays an error. Keep images published while the question
  is in use. Arbitrary image URLs, SVG, native chart specifications and multiple
  images on one question are not accepted by this format. Passage tables can
  be written as plain text. PDFs remain separate resources, not automatically
  converted into interactive questions.
- Upload the JSON with `site-publish` (or the standalone uploader for files
  **no larger than 3 MiB**). Once reviewed, insert a catalog row with its
  returned `asset`, `title`, `description`, `kind = 'mock'`, and **exactly the
  JSON `paper` object** as `metadata`. Catalog metadata must not contain the
  answer bank. Only a trusted operator can publish. An upload without a row
  does not appear. Ordinary resource rows retain the default `resource` kind.
- Reload and test the paper: check instructions, each type, timing, marking,
  submit, review, and resume after reload. The browser verifies the asset hash
  and matches the paper metadata before adding any questions to the bank.
  Malformed or conflicting content is rejected. The browser pages through up to
  10,000 mock rows ordered by publication time.
- Keep published mock rows and assets available unchanged for as long as
  students may resume or review them. Unlisting makes them unavailable for
  reload and historical review; reusing an ID for changed content is unsafe.
  Results are locally stored like existing detailed mock results; the account
  layer also records summary progress. Answers are public to anyone able to
  download a published asset, so do not publish confidential exam material.

## Publishing Learn lessons and Daily Practice

Deploy migration `0012_site_learning.sql` before publishing either type. Both
use the **same private site bucket and public allowlisted proxy** as mocks;
never use the student-upload bucket. Published material and answers are public.
Uploading an asset alone does not publish it. Existing bundled material and
student progress remain in place, and no new content is created automatically.

### Learn

Upload a UTF-8 JSON asset (at most 3 MiB), for example:

```json
{"version":1,"lesson":{"id":"b2-example-lesson","subject":"QA",
  "title":"Example concept","body":"Reviewed lesson text goes here."}}
```

Set `kind = 'lesson'` in its catalog row and set metadata to
`{"id":"b2-example-lesson","subject":"QA","title":"Example concept"}`;
these three fields must exactly match the asset. Subjects are `QA`, `VARC` or
`LRDI`; IDs begin with `b2-`, and the title is at most 160 characters. Body is
plain text (up to 100,000 characters), not HTML. Lessons appear alongside the
bundled entries; QA has a separate **QA lessons** button so the existing QA
Formula Key remains available. The lesson is fetched when opened. Check its
text and accuracy, publication, availability and display in each subject.

### Daily QA and VARC

Daily QA and VARC share saved numbered progress, so publish a **single paired
asset for each new day** with both subjects. The existing 60 days are never
replaced. Publish day 61 first, then 62, in order. Catalog metadata is exactly
`{"day":61}` (using the corresponding integer) and kind is `daily`. A database
registry permanently reserves each number for its content-addressed asset,
even if its catalog row is removed; it prevents a later revision from silently
reusing another student's progress. Restore a removed day with the original
asset, not a replacement. Unlisting a day prevents it and later days loading
on a fresh visit. Keep all days published and available for historical review.

The asset has this structure (shown schematically, not complete publishable
content):

```json
{"version":1,"day":61,
 "qa":{"day":61,"topics":["Topic A","Topic B","Topic C"],"note":"...",
       "questions":[{"id":"b2-day61-q1","family":"...","topic":"...",
         "prompt":"...","options":["...","..."],"answer":0,
         "explanation":"..."}]},
 "varc":{"day":61,
   "vocabulary":{"count":20,"cards":[],"paper":[]},
   "idioms":{"count":15,"cards":[],"paper":[]},
   "rc":{"title":"...","topic":"...","words":400,
         "passage":["..."],"questions":[]}}}
```

Supply exactly four QA questions, each with a unique ID and a zero-based answer
index. Vocabulary requires 20 cards and 27 questions; idioms require 15 cards
and 15 questions. A card has `term` and `meaning`; optional plain-text `pos`,
`spoken`, `say`, `usage` and string-array `synonyms` are supported. Each VARC
question has `type`, `q`, `options`, zero-based `answer`, `why`, and optional
`about`. RC requires one or more passage paragraphs and five questions.
Validate every answer, explanation and card before upload. Text is rendered as
text, not HTML. Day number, questions and both subject tracks must validate as
one unit; an invalid or missing day blocks loading subsequent days rather than
reassigning progress. The browser verifies SHA-256 and loads at most 100 new
consecutive days per opening; reopen to load another batch. On a network error,
existing days remain usable and reopening retries. The existing sign-in gate,
account sync and completion logic apply. Test the new day in both subjects,
including a completed user's progression, review, sign-in and offline fallback.

## Checks and limitations

```
python3 -m unittest discover -s tools -p test_b2_site_publish.py -v
node tools/site_publish_probe.cjs
node tools/site_content_probe.cjs
node tools/site_resources_probe.cjs
python3 build.py
node tools/b2_mock_probe.cjs
node tools/b2_mock_sitting_probe.cjs
node tools/b2_practice_sitting_probe.cjs
node tools/b2_learning_probe.cjs
node tools/b2_learning_db_probe.cjs
node tools/b2_learning_ui_probe.cjs
```

The unit tests mock B2. Live publishing, catalog access and content download
must also be tested against the intended deployment. Daily QA and Daily VARC
courses and Learn use their own formats above, not the interactive-paper format.
Direct browser access to
B2 remains disabled; the catalogued-content proxy retrieves from the private
site bucket. The existing student-file bucket must never be made public or
reused for site assets. Backblaze and Supabase traffic may incur costs.
