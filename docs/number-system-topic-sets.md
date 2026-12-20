# Original Number System topic papers

`tools/new_topics/ns_b2_papers.py` builds 12 original, Indore-style topic papers: two per track, six tracks total. Each paper has 25 items (20 MCQ, 5 typed answers), with unique IDs, worked explanations, shortcuts, and common-trap notes. The material is original Orbit practice, not PYQs, official IIM content, or a transcription of CAT questions.

## Calibration

The checked-in Indore analysis covers the eight Indore papers from 2019–2026. Number System accounts for 32 of 344 QA questions overall (9.3%) and 18 of 225 in the current 2022–2026 paper shape (8.0%). The newest Indore papers are materially more demanding overall: the 2024–2026 papers have a measured hard share of 31–36% across QA. Number System-specific stems in the held papers include power remainders, divisor structure, digit counting and divisibility, quotient/remainder constraints, and a concatenated-integer digit-position problem. The CAT QA bank/audit contributes cross-exam patterns such as prime valuations, modular cycles, CRT, and constrained digit counts. See [`indore-pyq-analysis.md`](indore-pyq-analysis.md) for the reproducible Indore counts and source limitations.

These patterns inform the practice set design; the items remain original and should not be presented as PYQs. The generator's structural and key checks establish format and arithmetic correctness, not a formal psychometric equivalence to a live exam.

## Tracks and reproducibility

- Factors & Divisors
- Remainders & Modular Arithmetic
- LCM, HCF & Divisibility
- Digits, Bases & Positional Counting
- Sets, Venn Diagrams & Counting
- Primes, Primality & Powers

Run the checks from the repository root:

```sh
python3 tools/new_topics/ns_b2_papers.py --check
python3 tools/new_topics/verify_keys.py
python3 tools/indore_pyq_analysis.py --check
python3 tools/new_topics/ns_b2_papers.py --export /tmp/ns-number-b2
```

The export contains 12 immutable JSON payloads and `publish-manifest.json`; keep staging output outside Git. The Number System structural check passed for 12 papers / 300 unique questions (each 20 MCQ + 5 typed-answer), and the independent key re-derivation found no mismatches. The Indore analysis `--check` also passed.

## Historical publication baseline (initial 12-paper batch; 2026-12-18 note)

The earlier release note recorded 12 distinct `b2-ns-*` mock rows, 300 question IDs (240 MCQ and 60 typed answers), with each asset verified through `site-content` against its immutable B2 key. The two Remainders assets had just been refreshed through the trusted `site-publish` route; the other ten were already current. Temporary Dropbox copies were deleted. This is a historical baseline only; the current 26-paper expansion and deployment check are recorded below.

At that earlier check, the Vercel connector returned no accessible projects or deployments, so production visibility was unverified. A local build, B2 response, catalog row, or GitHub check is not evidence of a Vercel deployment.

## Requested UI-topic expansion (B2/catalog published; Vercel unverified)

The 13 chips resolve to separate UI groups even though six are alternate display labels for the same six canonical tracks. The 13 groups reconstructed from the shelf's `topicKey()` rules are:

| UI chip | Backing track | New Mock IDs |
| --- | --- | --- |
| Divisors & Primes | Factors & Divisors | `b2-ns-divisors-primes-02/03` |
| Remainders & Cyclicity | Remainders & Modular Arithmetic | `b2-ns-remainders-cyclicity-02/03` |
| HCF & LCM | LCM, HCF & Divisibility | `b2-ns-hcf-lcm-02/03` |
| Digits & Bases | Digits, Bases & Positional Counting | `b2-ns-digits-bases-legacy-02/03` |
| Set Counting | Sets, Venn Diagrams & Counting | `b2-ns-set-counting-02/03` |
| Primes & Factorisation | Primes, Primality & Powers | `b2-ns-primes-factorisation-02/03` |
| Factors & Divisors | Factors & Divisors | `b2-ns-factors-04/05` |
| Remainders & Modular Arithmetic | Remainders & Modular Arithmetic | `b2-ns-remainders-04/05` |
| LCM, HCF & Divisibility | LCM, HCF & Divisibility | `b2-ns-lcm-divisibility-04/05` |
| Digits | Digits, Bases & Positional Counting | `b2-ns-digits-bases-04/05` |
| Sets, Venn Diagrams & Counting | Sets, Venn Diagrams & Counting | `b2-ns-sets-venn-04/05` |
| Primes, Primality & Powers | Primes, Primality & Powers | `b2-ns-primes-powers-04/05` |
| Number System & Sets | Sets, Venn Diagrams & Counting | `b2-ns-number-system-sets-06/07` |

`tools/new_topics/ns_ui_expansion.py --check` currently passes with 26 papers / 650 questions. It verifies each paper has 5 typed answers and 20 MCQs, 40 minutes, unique question IDs, and no repeated prompt within or across the generated papers. `tools/new_topics/verify_ns_ui_expansion.py` independently re-derives all 650 answer keys from the question stems and reports no mismatches. The generator adds a worked four-tier explanation to every question and exports immutable JSON plus a publication manifest. The labels intentionally match the live UI grouping rules, including the shorter `Digits` chip.

For local regeneration and hash verification, use:

```sh
python3 tools/new_topics/ns_ui_expansion.py --check
python3 tools/new_topics/verify_ns_ui_expansion.py
python3 tools/new_topics/ns_ui_expansion.py --export /tmp/ns-ui-expansion
```

The export stays outside Git, per the repository's content-staging convention.

**Publication verification:** all 26 payloads (650 questions) were uploaded through the trusted `site-publish` route, with the publisher token read and used only inside the database-side call. Each successful response's asset key, SHA-256, and byte count matched the local manifest before its row was registered in `public.orbit_site_catalog`. A fresh catalog query found 26 distinct new IDs across exactly 13 UI subtopics, two papers / 50 questions per subtopic; every row is a 25-question mock. Independently, every catalogued asset returned HTTP 200 through `site-content`; the returned bytes matched the hash in the immutable key and the decoded payload contained the expected paper ID and 25-question bank. No catalog row was created for a failed upload.

The site discovery/lazy-load code was exercised with these exact descriptors and payloads: the loader discovered all 26, kept all 650 question records unloaded before `ensure()`, then loaded them on demand with the loader's integrity and schema checks passing. This is a local loader-path probe plus live Supabase catalog/asset verification, not a production-browser check. Temporary Dropbox transfer files were deleted after publication.

**Production deployment remains unverified.** A fresh Vercel check returned no accessible projects and no READY production deployments, so there is no deployment/URL tied to the intended branch to confirm. B2 storage, Supabase catalog registration, and the loader-path probe are confirmed; do not infer that the production shelf visibly changed until a READY Vercel deployment is independently verified. The earlier 12 published assets and 19-paper/460-question local baseline remain unchanged apart from these 26 additions.
