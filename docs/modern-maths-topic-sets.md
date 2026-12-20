# Modern Maths: three full sets per topic

**Practice → QA → Modern Maths** now has three full 25-question papers for each
of the seven topic areas below: **21 papers / 525 questions** in total. Every
paper is 40 minutes and contains **20 MCQs plus 5 typed-answer (SA) questions**.
The SA items are spaced through the paper; MCQs and SA questions have worked
explanations with a key concept, derivation, shortcut and exam trap. All 525
question stems are distinct across the full-paper collection; the generator
and smoke suite reject exact repeated stems.

| Topic | Set IDs | Content notes |
|---|---|---|
| Permutations & Combinations | `topic-qa-mm-perm`, `topic-qa-mm-perm-02`, `topic-qa-mm-perm-03` | Restricted selections, arrangements, repeated objects, circular order and distributions |
| Probability | `topic-qa-mm-prob`, `topic-qa-mm-prob-02`, `topic-qa-mm-prob-03` | Conditional spaces, Bayes, complements, without-replacement draws and dice |
| Sets & Inclusion–Exclusion | `topic-qa-mm-sets-full-01`–`03` | Two/three-set unions, exact regions, complements and divisibility overlaps |
| Statistics & Averages | `topic-qa-mm-stat`, `topic-qa-mm-stat-02`, `topic-qa-mm-stat-03` | Weighted means, corrections, medians, range and population variance |
| Matrices & Determinants | `topic-qa-mm-mat`, `topic-qa-mm-mat-02`, `topic-qa-mm-mat-03` | Determinant rules, inverse, trace/eigenvalues, linear systems and singularity |
| Data Interpretation | `topic-qa-mm-di-full-01`–`03` | Five synthetic table caselets per paper; totals, percentage changes, ratios and comparisons |
| Functions, Logs & Series | `topic-qa-mm-fun`, `topic-qa-mm-fun-02`, `topic-qa-mm-fun-03` | Composition, inverses, logarithms, AP/GP terms and sums |

The seven existing three-question warm-up drills remain on the same shelf as
short warm-ups; they are **not** counted as any of the 21 full papers. The
pre-existing mixed Modern Maths paper and hybrid topic mock also remain
separate extras.

## Calibration and provenance

All questions are original Orbit practice, not copied or represented as PYQs.
Topic selection and reasoning calibration use the checked-in IPMAT Indore
previous-paper analysis and scored CAT QA records. The Indore analysis places
Modern Maths at 31.1% of QA questions across its 2022–2026 sample. The report
classifies Functions and Logarithms under Algebra, so those items are included
to support the existing practice shelf, not used to claim an Indore Modern
Maths frequency. CAT 2025 partial/unscored extracts are not scored calibration
evidence. See `docs/indore-pyq-analysis.md` and `CAT_PYQ_AUDIT_STATUS.md`.

The DI exhibits are fully synthetic tables included in the question payloads;
there are no remote image dependencies.

## Rebuild and validate

```sh
python3 tools/new_topics/add_mm_full_sets.py --check
python3 tools/verify_mm_full_sets.py
node tools/export_mm_topic_b2.cjs /tmp/mm-topic-b2
node tools/mm_b2_payload_probe.cjs /tmp/mm-topic-b2
```

The independent key verifier re-reads the prompts and DI table figures rather
than importing the generator's arithmetic. The B2 exporter creates 21 immutable
practice-payload JSON files and a `publish-manifest.json` outside the repository.
It does not upload or publish those assets. A trusted publisher must send each
JSON file through the existing `site-publish` function, then register each
returned asset and its exact paper metadata in `orbit_site_catalog` with
`kind = 'mock'`. The local export is not a live-deployment claim.
