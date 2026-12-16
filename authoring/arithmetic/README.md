# Arithmetic practice authoring

Request: two **new** 25-question SA/MCQ sets per existing Arithmetic topic,
IIM Indore level, following analysis of previous Indore papers. Seven topic
shelves currently exist: Percentages; Profit & Loss; SI & CI; Time, Speed &
Distance; Time & Work; Averages, Mixtures & Alligations; Ratio, Proportion &
Partnership. Two per shelf means 14 sets / 350 questions. Master Mocks and the
whole-area drill are not separate topics. The earlier 10-question Percentages
preview is not one of these 25-question sets.

## Status

- **Published:** `percentages-set-01.py` produces `percentages-set-01.json`.
  It has 15 MCQs and 10 SA questions with a 47-minute shared timer. The B2
  asset is `site-assets/sha256-61f63a567725508f1056e7291af837cee660b51498a6a7a0203fdee1d955840b.json`;
  the catalog ID is `b2-arith-percentages-exam-01`. The public catalog and
  B2 proxy were checked, including matching metadata, 25 questions and SHA-256.
  `check_percentages_set_01.py` checks answer keys with rational calculations;
  the actual draft was exercised through a local mocked-B2 UI probe including
  MCQ/SA marking. A real signed-in production sitting has not been tested.
- **Published:** `percentages-set-02.py` produces `percentages-set-02.json`,
  20 MCQs and 5 SA, with a shared 42-minute practice timer. Its catalog ID is
  `b2-arith-percentages-exam-02`; asset
  `site-assets/sha256-449e3c7f79638a2e5f2803810349b6f442f4d78825944eb7da956e731c56f8e3.json`.
  The B2 proxy and anonymous catalog were checked; SHA, metadata and question
  count match. `check_percentages_set_02.py` tests exact calculations and keys;
  `test_percentages_set_02.cjs` exercises mocked discovery and MCQ/SA scoring.
  A real signed-in production sitting has not been tested.
- **Published:** `profit-loss-set-01.py` produces `profit-loss-set-01.json`:
  20 MCQs and 5 SA; catalog ID `b2-arith-profit-loss-exam-01`, asset
  `site-assets/sha256-2bb33edc61914850abfdf2e135e308c2201b7b6c75526173037c9e949a2b61d0.json`.
  The uploader timed out, but the asset was subsequently confirmed through the
  B2 proxy with matching SHA, catalog metadata and 25 questions; anonymous
  catalog discovery was checked. `check_profit_loss_set_01.py` independently
  checks rational calculations and keys; `test_profit_loss_set_01.cjs` tests a
  mocked UI sitting. A real signed-in production sitting was not tested.
- **Published:** `profit-loss-set-02.py` produces `profit-loss-set-02.json`:
  20 MCQs and 5 SA; catalog ID `b2-arith-profit-loss-exam-02`, asset
  `site-assets/sha256-221d6e307dc914781e731b1cbaab723eb7273700eb71c0c901ac30d2ce0da730.json`.
  Upload, SHA, metadata, question counts and anonymous catalog discovery were
  checked. `check_profit_loss_set_02.py` independently checks exact answers;
  `test_profit_loss_set_02.cjs` exercises a mocked UI sitting. A real signed-in
  production sitting has not been tested.
- **Published:** `interest-set-01.py` produces `interest-set-01.json`, with
  20 MCQs and 5 SA. Catalog ID `b2-arith-interest-exam-01`, B2 asset
  `site-assets/sha256-bb0fa7c94e38cdb70361f26f47924e14b2228e3c34edbf9ff120fe42c38d28c2.json`.
  `check_interest_set_01.py` independently tests exact calculations and keys;
  `test_interest_set_01.cjs` probes a mocked sitting. The public proxy SHA,
  metadata, section counts and anonymous catalog discovery match. A real
  signed-in production sitting has not been tested.
- **Published:** `interest-set-02.py` produces `interest-set-02.json`, with
  20 MCQs and 5 SA. Catalog ID `b2-arith-interest-exam-02`, B2 asset
  `site-assets/sha256-5a2276910bd014cc14e9c7b5714471f094bc427a9f8a79ea1300ba3ce5c06f66.json`.
  `check_interest_set_02.py` checks exact calculations and answer keys;
  `test_interest_set_02.cjs` probes a mocked sitting. The public proxy SHA,
  metadata, section counts and anonymous catalog discovery match. A real
  signed-in production sitting has not been tested.
- **Published:** `speed-distance-set-01.py` produces `speed-distance-set-01.json`,
  with 20 MCQs and 5 SA, ID `b2-arith-tsd-exam-01`, B2 asset
  `site-assets/sha256-060fece20b0b5324bef762be20287b06f4d957da84550dc0eb3eca0ec9b95b6d.json`.
  The independent exact-arithmetic checker and mocked UI sitting passed; proxy
  SHA, metadata, counts and anonymous catalog discovery match. A real signed-in
  production sitting has not been tested.
- **Published:** `time-work-set-01.py` produces `time-work-set-01.json`, with
  20 MCQs and 5 SA, catalog ID `b2-arith-work-exam-01`, B2 asset
  `site-assets/sha256-c11bd99139157a321ef56627896aab3f471496090bbcdde393928aa4d77d744f.json`.
  The exact-arithmetic checker and mocked UI sitting passed; proxy SHA,
  metadata, counts and anonymous catalog discovery match. A real signed-in
  production sitting has not been tested.
- **Published:** `averages-mixtures-set-01.py` produces the first AMA set,
  with 20 MCQs and 5 SA, ID `b2-arith-ama-exam-01`, B2 asset
  `site-assets/sha256-e0ad9e58c892aeb2bc67d35dd6e84874313d666210505727e8bf392c054c70d5.json`.
  The exact-arithmetic checker and mocked UI sitting passed; proxy SHA,
  metadata, counts and anonymous catalog discovery match. A real signed-in
  production sitting has not been tested.
- **Published:** `ratio-partnership-set-01.py` produces the first Ratio,
  Proportion & Partnership set, with 20 MCQs and 5 SA, ID
  `b2-arith-ratio-exam-01`, B2 asset
  `site-assets/sha256-d2b03361e78a600c945f116903d55ffb5d21048ca98ac5d849a3ea091ac4919a.json`.
  The exact-arithmetic checker and mocked UI sitting passed; proxy SHA,
  metadata, counts and anonymous catalog discovery match. A real signed-in
  production sitting has not been tested.
- **Published:** `speed-distance-set-02.py` produces the second Time, Speed &
  Distance set, with 20 MCQs and 5 SA, ID `b2-arith-tsd-exam-02`, B2 asset
  `site-assets/sha256-ec8f28653aabb8e377ab9340f7c5137f2e91a75c3290e24e04561c62b32ffe87.json`.
  Exact-arithmetic checker, mocked UI, proxy SHA and anonymous discovery passed.
- **Published:** `time-work-set-02.py` produces the second Time & Work set,
  with 20 MCQs and 5 SA, ID `b2-arith-work-exam-02`, B2 asset
  `site-assets/sha256-29be17040f53e9f779db36f7b3d9e25f523b9078bfdb9336e2cf0a593ddb3fdf.json`.
  Exact-arithmetic checker, mocked UI, proxy SHA and anonymous discovery passed.
- **Published:** `averages-mixtures-set-02.py` produces the second AMA set,
  with 20 MCQs and 5 SA, ID `b2-arith-ama-exam-02`, B2 asset
  `site-assets/sha256-d7f346d3341f0f9fcf199d017b3467765c58eaf811443b567b8942a0481b330d.json`.
  Its exact-arithmetic checker and mocked UI sitting passed; proxy SHA,
  metadata, counts and anonymous catalog discovery match.
- **Published:** `ratio-partnership-set-02.py` produces the second Ratio,
  Proportion & Partnership set, with 20 MCQs and 5 SA, ID
  `b2-arith-ratio-exam-02`, B2 asset
  `site-assets/sha256-bc5c4d1eac16709748252cf3039d886008592839246c5ee70de490f25485dac2.json`.
  Its exact-arithmetic checker and mocked UI sitting passed; proxy SHA,
  metadata, counts and anonymous catalog discovery match.
- **Complete:** all 14 requested full sets (350 questions) are published and
  anonymously discoverable, two per shelf. The prior 10-question preview is
  separate. Percentages 01 remains unchanged at 15 MCQs and 10 SA; each of
  the other 13 sets has 20 MCQs and 5 SA. All 14 numerical checker scripts
  and all 13 dedicated mocked UI tests passed on the final content. Percentages
  01 was separately exercised with the local mocked-B2 sitting probe. A real
  signed-in production sitting has not been tested.
- Never copy actual past-paper questions or claim this practice set is an
  official paper. Verify questions independently, avoid near-duplicates both
  within the set and against other new sets, then publish via `site-publish`
  and register a `kind='mock'` catalog row; follow `docs/content-storage-plan.md`.
  Check actual proxy bytes, matching metadata and public catalog after publishing.

## Sources consulted for style and coverage

- 2023 Indore paper reproduction: https://fundamakers.com/wp-content/uploads/2021/07/IPM-Indore-2023-FundaMakers-.pdf
  Includes percentage/election reasoning, profit after discount, rates of work,
  and an interest question; it also shows that unrelated algebra and geometry
  can be much harder. The questions in the draft are original, not PYQs.
- 2024 percentage example: https://www.afterboards.in/past-year-questions/ipmat-indore/arithmetic/profit-loss
  Reports an equal rise/fall SA item. Treat third-party transcriptions as such,
  not as proof of official provenance.
- Topic-weight summary: https://www.afterboards.in/syllabus/ipmat-indore
  An independent site's retrospective classification, not an official syllabus
  or a guarantee of future topic counts.

The 47-minute timing is a practice choice, not an official sectional timing.
Keep MCQ and SA in separate sections under a shared timer so SA wrong answers
are not penalised. Review whether difficulty is sufficiently demanding; this
published set includes easier entry questions; it is original practice inspired
by past-paper styles, not a statistically calibrated exam-equivalent paper.

The repository also contains year-specific paper transcriptions under
`tools/pypapers/`. An inspection of Indore 2022–2025 found examples using
mixture and ratio (2022), voting and work rates (2023), percentage sales and
interest allocations (2024), and work-rate and multi-scheme interest (2025).
Transcriptions can contain errors: compare to a reliable source, and design
new situations rather than simply changing the numbers on existing questions.
