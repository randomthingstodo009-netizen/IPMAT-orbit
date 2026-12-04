"""Paper 02 wrapper: the three section modules assembled into one paper."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fl_indore import fl2_sa, fl2_mcq, fl2_varc  # noqa: E402
from fl_indore import _opts  # noqa: E402

# The five data-interpretation items are the last five of the QA (MCQ) section.
# Same shuffle discipline as Mock 01, with its own seed.
_SALT = _opts.balanced_salt(fl2_mcq.ITEMS + fl2_varc.ITEMS)
_SHUFFLED = _opts.permute_all(fl2_mcq.ITEMS + fl2_varc.ITEMS, _SALT)
_DI = [dict(it, section="qa-mcq") for it in _SHUFFLED if it["section"] == "qa-di"]
_MCQ = [it for it in _SHUFFLED if it["section"] == "qa-mcq"]
_VARC = [it for it in _SHUFFLED if it["section"] == "varc"]

ITEMS = fl2_sa.ITEMS + _MCQ + _DI + _VARC

PAPER = dict(
    id="indore-exam-02",
    title="IPMAT Indore Pattern — Full Length Exam Mock 02",
    subtitle=(
        "A second paper in the real block order: QA short answers, then thirty MCQ including a "
        "placement table, then Verbal Ability. Different passages, different numbers, same standard."
    ),
    notes=[
        "90 questions \u00b7 360 marks \u00b7 120 minutes across three 40-minute sections.",
        "+4 for a correct answer, \u22121 for a wrong multiple-choice answer, no negative marking on short answers.",
        "Section order follows the real paper: QA (SA) \u2192 QA (MCQ) \u2192 VARC, and the sections are locked in that order.",
        "Verbal Ability uses the 2025 and 2026 block structure: two passages of six, vocabulary and idiom 7, "
        "error correction 5, paragraph completion 4, multi-blank completion 6, conversation analysis 6, and "
        "five typed jumbles at the end.",
        "No question, passage or conversation repeats anything from Mock 01; the two papers share a standard, "
        "not a question bank.",
    ],
    difficulty="Exam standard \u00b7 calibrated to the 2026 paper",
    sourceIds=["indore"],
    blueprint={
        "qa-sa": "15 short answers spanning profit and loss, mixtures, divisors, remainders, combinations, "
                 "probability, series, roots, geometry, matrices, pipes, sets, averages and last digits.",
        "qa-mcq": "30 MCQs: 25 standalone in the 2026 proportions (modern maths 8, algebra 6, geometry 4, "
                  "number system 4, arithmetic 3, with 10 hard, 11 medium and 4 easy), followed by one "
                  "placement table with five read-offs: call rate, offer rate, a percentage-of-called "
                  "comparison, a hypothetical call-rate change and an overall selection percentage.",
        "varc": "Two passages of six, then vocabulary, correction, paragraph completion, multi-blank "
                "completion, a conversation-analysis set on publishing teaching evaluations, and five typed "
                "jumbles. All prose is new to this paper.",
    },
)
