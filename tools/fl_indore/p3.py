"""Paper 03 — the paper record that ties the three sections together."""

PAPER = dict(
    id="indore-exam-03",
    title="IPMAT Indore Pattern — Full Length Exam Mock 03",
    subtitle=(
        "The paper I should have written the first time. Built question by question from the 2026 "
        "Indore paper and a hard all-India IMS mock: multi-case short answers, a Vandermonde "
        "determinant, a trace series, an infinite circle sum and a conditioning problem."
    ),
    difficulty="Exam standard · calibrated to the 2026 paper and to a hard national mock",
    notes=[
        "90 questions · 360 marks · 120 minutes across three 40-minute sections.",
        "+4 for a correct answer, −1 for a wrong multiple-choice answer, no negative marking on short answers.",
        "Section order follows the real paper: QA (SA) → QA (MCQ) → VARC. The sections are locked in that order.",
        "Difficulty: of the 25 standalone quant MCQs, 12 are hard, 10 medium and 3 easy; 14 of the 15 short "
        "answers are hard. Hardness comes from a rule that must be discovered — a cycle length, a "
        "Vandermonde, a reduction to one variable — not from larger arithmetic.",
        "Verbal Ability follows the 2026 block structure: reading comprehension 12, vocabulary and idiom 7, "
        "error correction 5, paragraph completion 4, multi-blank completion 6, conversation analysis 6, and "
        "five typed paragraph jumbles last.",
        "Every key was computed by a script before the question was written; the arithmetic is repeated in "
        "each explanation so you can check it without trusting me.",
    ],
    sourceIds=[],
    blueprint={
        "qa-sa": (
            "15 short answers, 14 of them hard. Every one needs a rule to be found before arithmetic "
            "can start: cycle lengths for exponents, a squared factor that cannot change sign, a series "
            "recognised as geometric once BC is seen to be the identity, a Vandermonde determinant, and "
            "four counting problems with a case split."
        ),
        "qa-mcq": (
            "30 MCQs: 25 standalone in the 2026 proportions — modern maths, algebra, geometry, number "
            "system and arithmetic — of which 12 are hard, 10 medium and 3 easy, followed by a five-question "
            "food-and-nutrients table that asks for rounded-up servings, a cost minimisation and a "
            "percentage comparison."
        ),
        "varc": (
            "Two passages of six questions each (numbers as targets; the digitised archive), then "
            "vocabulary and idiom in context 7, error correction 5, paragraph completion 4, multi-blank "
            "completion 6, a conversation-analysis set of 6 on one admissions exchange, and five typed "
            "paragraph jumbles. All prose is new to this paper."
        ),
    },
)

# The tool imports ITEMS and PAPER from one module, so collect them here.
from fl_indore import fl3_sa, fl3_mcq, fl3_varc  # noqa: E402

ITEMS = list(fl3_sa.ITEMS) + list(fl3_mcq.ITEMS) + list(fl3_varc.ITEMS)
