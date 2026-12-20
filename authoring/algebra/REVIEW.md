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

Independently verify every stem, solution, domains, options and unique answers; compare every item mathematically against the local and live catalog banks and each other; review difficulty and mixture against Indore and CAT calibration; replace rejected/weak items; assemble exactly 20 MCQ and 5 SA per set; validate, publish and register only after all gates. The first Linear selection has undergone the limited review in `LINEAR01-REVIEW.md`; the first set is now published, while the other eleven sets were outstanding at that review; Sequences 01 has since been published and ten sets remain outstanding.

## Live catalogue reconnaissance

The Supabase mock catalogue contained 15 published B2 assets (14 Arithmetic sets and the earlier pilot). All 15 were fetched read-only through `site-content`; each response matched its SHA-256 asset name, and their banks contain 360 questions in total. A preliminary word-overlap check of the six `weave-*` stems against those banks and a targeted search for courier/parcel/crate/voucher wording were performed. These narrow checks are **not** an exhaustive semantic or full-draft B2 duplication review; compare every candidate with all 360 published questions before assembling sets. No live content was modified.

The screen flagged `weave-logs-01` against `sec-qa-m7-q15`: the latter uses a sum of same-base logs in one variable, whereas the draft chains two logarithm bases and an additional ratio; the text match alone does not establish a clone. It also flagged `weave-seq-01` against `depth-seq-01`: one is an order-two recurrence whose residue pairs cycle, the other is a triangular-number congruence. Both still require broader mathematical/quality review.

`novel-poly-01` and `quad-cand-06` use related polynomial-remainder interpolation; avoid placing both in the same paper until the conceptual overlap has been reviewed. `linear-review-05` and `lin-draft-15` both use functional equations but different substitutions; likewise review their placement. The sequence drafts `further-seq-01`, `depth-seq-01` and `weave-seq-01` all count periodic divisibility from a recurrence, so a set must not be padded with these merely because their algebra differs.

## Additional connected-source comparison

Read the Drive Algebra documents **Integral Solution 2**, **Linear Equation 1**, **Polynomial 2**, and **Special Series 2** as reference material. These are not necessarily reliable official previous-year papers; some stems and keys are incomplete or inconsistent, so they are not answer-key authority. Compared them with the first four additional drafts in `next-batch-candidates.json` and independently screened the calculations of all six in `check_next_batch.py`.

- Reject `next-seq-01`: Special Series 2 already uses the sum of odd-indexed and even-indexed terms and an AP endpoint difference. Changing which quantity is requested would be a superficial variant.
- Reject `next-seq-02`: Special Series 2 already uses the sum and the sum of squares of an infinite GP. Changing the numbers and adding a threshold count is not sufficient novelty.
- `next-quad-01` and `next-ineq-01` remain **unapproved**. Their proposed keys are independently screened; compare structurally to all local and live questions and assess difficulty before selecting. In particular `next-quad-01` and `novel-quad-02` both involve parameter-dependent root locations and should not be treated as interchangeable proof of diverse coverage. The digit-masked similarities for `next-ineq-01` are to other inequality/constraint problems but do not themselves establish that the mathematical problem is unique.

This is a partial source review, not a comprehensive comparison to Drive, all existing B2 items or all other published content. Two further drafts (`next-func-01` and `next-seq-03`) have since been added and computationally screened, but also require full novelty and difficulty review. None of the four retained candidates has been published or approved.

## Sequences 01 publication

See `SEQUENCES01-REVIEW.md` for its mathematical and scoped novelty checks, difficulty heuristic caveat, publication, proxy SHA/counts and anonymous discovery. Three more candidates are rejected: `cont-seq-19` repeats local `ind19-sa-18` with a different index; `cont-seq-06` is too close to `sa-p8-q13`; and `cont-seq-20` duplicates the telescoping product technique in `cont-seq-10`. `further-seq-01` remains unapproved due to an overlap concern. The remaining ten sets are not finished.

## Quadratics 01 publication

`QUADRATICS01-REVIEW.md` records the calculation screens, targeted duplicate review, quality heuristic and verified publication. Three of twelve sets are now published; nine remain.

## Inequalities 01 publication

`INEQUALITIES01-REVIEW.md` records the calculation screens, targeted duplicate review, quality heuristic and verified publication. Four of twelve sets are now published; eight remain.

## Functions 01 publication

`FUNCTIONS01-REVIEW.md` records calculation screens, targeted duplicate review, heuristic caveats and verified publication. Five of twelve sets are now published; seven remain.

## Logs 01 publication

`LOGS01-REVIEW.md` records its calculation and targeted novelty checks, remaining concerns about variety and independent difficulty certification, and verified publication. Six of twelve sets are published; the second set in each topic remains outstanding.

## Second Linear set — draft work only

`linear-wave02-candidates.json` contains three new computationally screened drafts, none approved or published. The digit-masked shortlist is `linear-wave02-similarity-review.txt`. Compare `linear-wave02-03` carefully with published Linear 01 Q15 before any selection: both count parameter values for which a modulus-constrained line has two outcomes, although the constraints and requested outcomes differ. Avoid it if the distinction is judged insufficient. The new functional equation uses a shift/period recurrence rather than the reflection equations flagged by the screen; broader local and live semantic checks remain open. The three-digit candidate also requires comparison with the published digit question and source material. More original MCQs and SA items are still needed for every second set.

## Linear 02 publication

`LINEAR02-REVIEW.md` records its calculation, scoped novelty comparisons, rigor proxy caveats and verified publication. Seven of the twelve Algebra sets are now published. Practice 02 is still outstanding for Quadratics, Inequalities, Logs, Sequences and Functions. The live catalogue now includes 18 CAT QA assets that were not present during the earlier six set reviews; future novelty reviews must include them.

## Sequences 02 — draft work only

Seven additional candidates are in `sequences-wave02-candidates.json`; computational screens pass in `check_sequences_wave02.py`, but none is approved or published. The digit-masked screen is `sequences-wave02-similarity-review.txt`. The alternating-product sum and the older alternating-square draft both use pairing, so avoid treating them as automatically distinct. The quadratic recurrence/divisibility draft must be compared with the first Sequences paper's recurrence/modular items and with the CAT QA assets. More MCQs and SA items, scoped structural novelty reviews, calibration, assembly and publication remain necessary.

The Sequences 02 wave was expanded to sixteen drafts and independently screened. These remain unpublished and unapproved. In addition to the earlier flags, `sequences-wave02-13` and `sequences-wave02-15` both reduce to sums of the same quadratic-polynomial form and should not both be used merely with altered coefficients. `sequences-wave02-04` versus `cont-seq-10` requires a structural telescoping-product comparison; `sequences-wave02-11` and `cont-seq-21` are both factorial-series items. Distinctness and quality are still to be reviewed against all other candidates, prior Algebra sets and the newly discovered live CAT QA assets.

## Sequences 02 publication

`SEQUENCES02-REVIEW.md` records its calculation and scoped novelty checks, rigor-heuristic limitations, and verified B2 publication. Eight of twelve Algebra sets are published. Practice 02 remains outstanding for Quadratics, Inequalities, Logs and Functions.

## Quadratics 02 — initial draft work only

`quadratics-wave02-candidates.json` contains seven newly screened, unpublished candidates; `check_quadratics_wave02.py` and `quadratics-wave02-similarity-review.txt` are preliminary screens only. These are not an approved paper and no new Quadratics set has been published. In particular, compare the reciprocal polynomial equation (`quadratics-wave02-06`) with the first Quadratics paper's reciprocal-quartic and reciprocal-expression questions, and the composition question (`quadratics-wave02-07`) with existing Functions/Extrema compositions. Check the reflected-quartic question against the first paper's reciprocal symmetry before selecting. Additional original MCQs and short-answer problems, live B2/CAT checks, calibration, assembly and publication remain necessary.

## Quadratics 02 — expanded draft and provisional assembly

The unpublished candidate shelf now has 27 screened items. A provisional 20-MCQ/5-SA selection and mocked runner test exist; see `QUADRATICS02-DRAFT-REVIEW.md` for its open originality, variety, difficulty and independent-key-review concerns. It is not approved, has not been uploaded, and must not be represented as a finished set. Inequalities 02, Logs 02 and Functions 02 also remain outstanding.

## Quadratics 02 publication

`QUADRATICS02-REVIEW.md` records the revised selection, scoped comparison and verified B2 publication. Nine of twelve Algebra sets are published; Inequalities 02, Logs 02 and Functions 02 remain outstanding.

## Inequalities 02 publication

`INEQUALITIES02-REVIEW.md` records the selection, checks, limitations and verified B2 publication. Ten of twelve Algebra sets are published; Logs 02 and Functions 02 remain outstanding.

## Logs 02 publication

`LOGS02-REVIEW.md` records the selection, checks, material difficulty-calibration limitation, and verified B2 publication. Eleven of twelve Algebra sets are published; Functions 02 remains outstanding.

## Functions 02 publication and final Algebra catalog check

`FUNCTIONS02-REVIEW.md` records its selection, checks, material difficulty-calibration limitation, and verified B2 publication. An `anon` role catalog query found all twelve requested Algebra practice papers exactly once; each catalog row specifies 25 questions, comprising 20 MCQs and 5 short answers. The four newly published Practice 02 assets were individually fetched through the public proxy and their SHA-256 hashes matched the reviewed Git assets. The individual reviews record the limited novelty comparisons, low text-rigor proxy scores, mocked UI checks and absence of an independent examiner or actual signed-in production sitting. The Linear Challenge Q03 correction also remains unconfirmed in production.
