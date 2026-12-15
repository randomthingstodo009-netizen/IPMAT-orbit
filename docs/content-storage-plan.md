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

The website's **New resources** section appears only when the catalog contains
published entries. PDFs and images open separately. JSON resources may contain
`body` and `questions` (each question can contain `question`, `options` and
`explanation`); the page renders them as text. Separately, catalog entries of
kind `mock` can appear in the existing full-length, sectional, practice and
previous-year shelves. They use the same timer, scoring, sign-in gate, saved
sessions and question review. If the catalog is
empty or offline, the extra section is hidden and existing content remains
available. A B2 sitting or review needs the catalog and asset to be available;
failed loads leave saved attempts intact.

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
```

The unit tests mock B2. Live publishing, catalog access and content download
must also be tested against the intended deployment. Daily QA and Daily VARC
courses and lesson content are separate engines and are not backed by this
interactive-paper format. Direct browser access to
B2 remains disabled; the catalogued-content proxy retrieves from the private
site bucket. The existing student-file bucket must never be made public or
reused for site assets. Backblaze and Supabase traffic may incur costs.
