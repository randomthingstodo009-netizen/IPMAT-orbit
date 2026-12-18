# Draft review — incomplete, do not publish

The digit-masked screen on 77 drafts is in `similarity-review.txt`; targeted screens of 13 newer drafts are in `similarity-review-new.txt` and `similarity-review-further.txt`. This screen drops mathematical notation and can report false matches: for example, three quite different integer-inequality prompts appear near-identical because their symbols disappear. It also cannot detect disguised mathematical templates. It does not search live B2. The file is a queue for human review, not evidence of novelty.

## Confirmed rejection

- `logs-cand-05` asks exactly the same logarithmic equation as existing `sec-qa-m12-q02`, replacing “sum” by “product”. Rejected; it must not appear in a set. It also overlaps the reciprocal-log idea of `logs-cand-02`. It remains in the candidate file for traceability, marked `reviewStatus: rejected`.

## Manual flags and observations

- `lin-draft-02` versus `alg-lin-m3-q07`: both count integer solutions of a two-variable Diophantine equation, but the draft uses signed integers and an absolute-value bound. Review whether the structural change is enough; consider replacement to respect the no-superficial-variants requirement.
- `linear-advanced-05` versus `alg-lin-m3-q10`: different algebra (reciprocal substitution before solving a system), but the draft is still a relatively direct exercise. Assess whether it reaches the requested exam standard.
- `quad-cand-01` versus `ind26-sa-07`: both use a common root, but the existing question also optimizes another expression. The draft is more direct; assess whether to replace rather than mistake a different answer format for sufficient novelty.
- `func-cand-03`, `func-cand-04`, and `func-cand-05` are relatively direct manipulation/composition exercises. Answer checks alone do not establish exam-level difficulty; evaluate or replace them.
- More generally several drafts use direct one-step identities, fixed finite arithmetic counts, or standard textbook exercises. None is approved merely because its checker passes. The portfolio is not yet sufficiently diverse, rigorous or sized to form twelve sets.

## Still required

Independently verify every stem, solution, domains, options and unique answers; compare every item mathematically against the local and live catalog banks and each other; review difficulty and mixture against Indore and CAT calibration; replace rejected/weak items; assemble exactly 20 MCQ and 5 SA per set; validate, publish and register only after all gates. The first Linear selection has undergone the limited review in `LINEAR01-REVIEW.md`; the first set is now published, while the other eleven sets remain outstanding.

## Live catalogue reconnaissance

The Supabase mock catalogue contained 15 published B2 assets (14 Arithmetic sets and the earlier pilot). All 15 were fetched read-only through `site-content`; each response matched its SHA-256 asset name, and their banks contain 360 questions in total. A preliminary word-overlap check of the six `weave-*` stems against those banks and a targeted search for courier/parcel/crate/voucher wording were performed. These narrow checks are **not** an exhaustive semantic or full-draft B2 duplication review; compare every candidate with all 360 published questions before assembling sets. No live content was modified.

The screen flagged `weave-logs-01` against `sec-qa-m7-q15`: the latter uses a sum of same-base logs in one variable, whereas the draft chains two logarithm bases and an additional ratio; the text match alone does not establish a clone. It also flagged `weave-seq-01` against `depth-seq-01`: one is an order-two recurrence whose residue pairs cycle, the other is a triangular-number congruence. Both still require broader mathematical/quality review.

`novel-poly-01` and `quad-cand-06` use related polynomial-remainder interpolation; avoid placing both in the same paper until the conceptual overlap has been reviewed. `linear-review-05` and `lin-draft-15` both use functional equations but different substitutions; likewise review their placement. The sequence drafts `further-seq-01`, `depth-seq-01` and `weave-seq-01` all count periodic divisibility from a recurrence, so a set must not be padded with these merely because their algebra differs.
