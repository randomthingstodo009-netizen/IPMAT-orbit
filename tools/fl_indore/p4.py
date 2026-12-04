"""Paper 04 — the paper record that ties the three sections together.

Options are authored with the correct choice first, so the permutation is applied
here at a salt chosen to spread the keys across the four slots. The permutation
is seeded from each item id, so the bank stays byte-stable across runs.
"""

from fl_indore import fl4_sa, fl4_mcq, fl4_varc
from fl_indore._opts import permute_all

PAPER = dict(
    id="indore-exam-04",
    title="IPMAT Indore Pattern — Exam Mock 02",
    subtitle=(
        "The second paper built to the 2026 standard: a caselet in the real position, 30 short-answer "
        "and multiple-choice questions that each hide a rule, and a verbal section in the exact 2026 "
        "block split."
    ),
    difficulty="Exam standard · calibrated to the 2026 paper and to a hard national mock",
    notes=[
        "90 questions · 360 marks · 120 minutes across three 40-minute sections.",
        "+4 for a correct answer, −1 for a wrong multiple-choice answer, no negative marking on short answers.",
        "Section order follows the real paper: QA (SA) → QA (MCQ) → VARC. The sections are locked in that order.",
        "Difficulty: 12 of the 25 standalone quant MCQs are hard, 11 medium and 2 easy; 12 of the 15 short "
        "answers are hard or multi-step. Hardness comes from a rule that must be discovered — a valuation "
        "formula, a Vandermonde, a self-similar radical, an even-power factor that cannot change sign.",
        "Verbal Ability follows the 2026 block structure exactly: reading comprehension 12, vocabulary and "
        "idiom 7, error correction 5, paragraph completion 4, multi-blank completion 6, conversation "
        "analysis 6, and five typed paragraph jumbles last.",
        "Every key was computed independently by tools/fl4_keys.py before the prose was written, and the "
        "working is repeated in each explanation so you can check it without trusting me.",
        "Six keys disagreed with the first draft of this paper and were corrected: the arrangement "
        "count, the diagonal count, two caselet figures and a percentage direction.",
    ],
    sourceIds=[],
    blueprint={
        "qa-sa": (
            "15 short answers, 12 of them hard. Divisor counting by prime shape with an upper bound, "
            "an odd-sum count over thirty integers, the period of 3 modulo 100, a pair of self-similar "
            "radicals, a Vandermonde determinant read off a cubic's coefficients, a conditional "
            "probability reduced to lowest terms, and an even-power factor that only controls where the "
            "expression vanishes."
        ),
        "qa-mcq": (
            "30 MCQs: 25 standalone across modern maths, algebra, geometry, number system and arithmetic — "
            "12 hard, 11 medium, 2 easy — then a four-branch admissions table in the real position as the "
            "last five questions, asking for a pooled ratio, a weighted mean, a gap in percentage points, "
            "a ratio and a rescaled rate."
        ),
        "varc": (
            "Two passages of six questions each (the economics of repair; the language of probability), "
            "then vocabulary and idiom in context 7, error correction 5 including two genuine 'no error' "
            "items, paragraph completion 4, multi-blank completion 6, a conversation-analysis set of 6 on "
            "one school-committee exchange, and five typed paragraph jumbles. All prose is new to this paper."
        ),
    },
)

ITEMS = list(fl4_sa.ITEMS) + list(fl4_mcq.ITEMS) + list(fl4_varc.ITEMS)

# Salt chosen by sweeping 200 seeds and scoring key balance, run length and
# five-question blocks that share one key. Salt 22 gives 6/8/8/8 across the four
# slots in the quant section and 11/10/13/11 in verbal, with no degenerate block.
SALT = 22
ITEMS = permute_all(ITEMS, SALT)
