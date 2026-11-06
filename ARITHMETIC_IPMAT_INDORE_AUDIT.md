# Arithmetic suite — IIM Indore recalibration and audit log

## Scope preserved

- The production suite remains **16 mocks / 480 questions**: 14 topic mocks (25 MCQ + 5 short-answer each) and 2 master mocks (20 MCQ + 10 short-answer each).
- No question IDs, paper lengths, answer formats, scoring rules, or app architecture were changed.
- The Arithmetic Power Drill remains separate from these 16 mocks.
- New material is original practice content; no new items are represented as PYQs.

## Recalibration applied

- Replaced all **70 short-answer items** in the 14 topic mocks that were the clearest routine/filler questions, with multi-step, topic-specific items and worked solutions.
- Replaced **35 routine MCQs** identified in the content screen with multi-step questions while retaining four options and the existing MCQ scoring.
- Corrected/reworked four additional legacy MCQ items found during the answer/solution audit:
  - `tw2-mcq-16`: its stated schedule implied zero days late, not the keyed 6.67; the prompt now describes the actual completed job and makes 6.67 days the valid counterfactual.
  - `tsd2-mcq-16`: the old prompt included its own solution and did not provide enough information; it now has two independent escalator observations and a valid 30-second answer.
  - `arith2-mcq-11`: strict ordering was needed to make the keyed minimum of 93 unique; that condition is now explicit and the optimization proof is rewritten.
  - `rpv1-mcq-05`: replaced an option-testing explanation with an algebraic derivation.

**Total content entries changed: 109** (70 SA + 35 targeted MCQs + 4 additional audit fixes). All other items were retained.

## Checks run

- `python tools/verify_480.py`: passes against production `src/mock-data.js`, not the stale generator side-effects.
- `python tools/verify_final_build.py`: passes structure/count/tier checks for the embedded build (480 unique question IDs, correct mock compositions, no carets, complete explanation tiers).
- `python tools/verify_indore_arithmetic.py`: independently checks the numerical keys, answer formats, and four-tier explanations for the 70 revised SA and 35 revised MCQs, plus schema and mock composition across all 480.
- `python build.py`: successful; self-contained `index.html` rebuilt.
- `node tools/test_node_render.js`: passed; all 16 mocks / 480 questions load, MCQ schema valid.
- `node tools/test_exam_session.js`: passed; exam-session simulation completed.

## Scope limitation (stated plainly)

The production-data checks validate structure and selected answer keys; they do **not** constitute a formal independent mathematical re-solve of every one of the 371 unchanged questions. The broader content screen did inspect prompt/solution consistency and found the defects above, but untouched keys remain subject to a question-by-question hand audit before claiming all 480 answers are independently certified. The rebuilt app is integrated and regression-tested; no PYQs were added or mislabeled.
