"""Paper 1 wrapper: the items are the three section modules, assembled here."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fl_indore import fl1_sa, fl1_mcq, fl1_varc  # noqa: E402
from fl_indore import _opts  # noqa: E402

# The five data-interpretation items are the last five questions of the QA (MCQ)
# section, so they are labelled with that section and kept at the end of it.
# Shuffle so the correct option is not always the first one; the seed is chosen
# so the four answer positions are evenly used across the paper.
_SALT = _opts.balanced_salt(fl1_mcq.ITEMS + fl1_varc.ITEMS)
_SHUFFLED = _opts.permute_all(fl1_mcq.ITEMS + fl1_varc.ITEMS, _SALT)
_DI = [dict(it, section="qa-mcq") for it in _SHUFFLED if it["section"] == "qa-di"]
_MCQ = [it for it in _SHUFFLED if it["section"] == "qa-mcq"]
_VARC = [it for it in _SHUFFLED if it["section"] == "varc"]
ITEMS = fl1_sa.ITEMS + _MCQ + _DI + _VARC

PAPER = dict(
    id="indore-exam-01",
    title="IPMAT Indore Pattern — Full Length Exam Mock 01",
    subtitle=(
        "Ninety questions in the block order of the 2025 and 2026 papers: QA short answers first, "
        "then QA multiple choice ending in a data-interpretation caselet, then Verbal Ability."
    ),
    notes=[
        "90 questions \u00b7 360 marks \u00b7 120 minutes across three 40-minute sections.",
        "+4 for a correct answer, \u22121 for a wrong multiple-choice answer, no negative marking on short answers.",
        "Section order follows the real paper: QA (SA) \u2192 QA (MCQ) \u2192 VARC. The sections are locked in that order.",
        "Verbal Ability follows the 2025 and 2026 block structure: reading comprehension 12, vocabulary and "
        "idiom 7, error correction 5, paragraph completion 4, multi-blank completion 6, conversation "
        "analysis 6, and five typed paragraph jumbles last.",
        "Difficulty is calibrated to the 2026 paper, where eleven of the twenty-five standalone quant MCQs "
        "are hard and the data-interpretation caselet is easy but requires careful reading.",
    ],
    difficulty="Exam standard \u00b7 calibrated to the 2026 paper",
    sourceIds=["indore"],
    blueprint={
        "qa-sa": "15 short answers: one three-question reasoning set, then arithmetic, ratio, number theory, "
                 "combinatorics, geometry and matrices.",
        "qa-mcq": "30 MCQs: 25 standalone in the 2026 proportions (modern maths 8, algebra 6, geometry 3, "
                  "number system 4, arithmetic 4, with 8 hard and 12 medium), followed by one "
                  "placement-cell table with five read-offs: offer rate, turnout, half-of-registration, "
                  "the largest drop, and a percentage-greater comparison.",
        "varc": "Two passages of six, then vocabulary in context, error correction, paragraph completion, "
                "multi-blank completion, a conversation-analysis set on the printing press, and five typed jumbles.",
    },
)
