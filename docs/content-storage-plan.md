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
kind `mock` appear in the existing full-length mock library and use the same
timer, scoring, sign-in gate, saved sessions and question review. B2 sectional
and topic-practice sets are not supported by this format. If the catalog is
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

## Publishing an interactive full-length mock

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
- `patternKey` must name an existing full-mock pattern in `src/mock-data.js`;
  its marking and locked/shared timing rules apply. Locked-section durations
  must add to the total. Each section has a positive integer duration and a
  type `mcq`, `sa`, or `mixed`; its count must match the unique listed IDs.
  Each MCQ has 2–8 options and a zero-based integer answer index; typed
  questions have a string `answerText`. All questions need an explanation.
  The format supports plain-text `topic`, `passage`, `shortcut` and `trap`.
  Text must not contain angle brackets or HTML markup. Up to 250 questions,
  eight sections and 3 MiB per mock are accepted by the loader.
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
```

The unit tests mock B2. Live publishing, catalog access and content download
must also be tested against the intended deployment. Direct browser access to
B2 remains disabled; the catalogued-content proxy retrieves from the private
site bucket. The existing student-file bucket must never be made public or
reused for site assets. Backblaze and Supabase traffic may incur costs.
