"""Repair items whose explanations still contain drafting artefacts.

Two things are wrong with these items in the source data:

  * the explanation narrates the author's own drafting ("Wait, let me recompute…",
    "Let options be: ['1.5', '2.5', …]", "Answer is 121 (index 1)"), which leaks
    the key and reads like an unfinished worksheet;
  * in most of them the stored key disagrees with the value the solution derives,
    and sometimes the derived value is not even among the options.

`repair_item` resolves both: it reads the value the solution actually arrives at,
makes sure that value is one of the options, points the key at it, and rewrites
the explanation as clean prose. Items where the value cannot be recovered are
reported rather than silently rewritten.

Every change is recorded in tools/content-repairs.json so the audit log can list
exactly which questions were touched.
"""
from __future__ import annotations

import re

LEAK = re.compile(
    r"(Let options be"
    r"|Options:\s*\["
    r"|\bLet's |\bLet us |\bWait[,!:]|\bLet me "
    r"|\bAnswer is |\bCorrect answer is|\bCorrect is "
    r"|\bIf option [A-D]|\bAnswer was [A-D]|\blet's |\blet us )"
)

# "= 121", "⇒ r = 5/11", "Total = 18!" and similar value statements
VALUE_PATTERNS = [
    re.compile(r"(?:Correct answer is|Correct is|Answer is)\s*[:\s]*([^(\n.]{1,24})"),
    re.compile(r"=\s*(-?[\d,]+(?:\.\d+)?(?:\s*/\s*\d+)?(?:\s*%|\s*(?:crore|lakh|million|seconds|hours|days|cm|m|units))?)"),
    re.compile(r"= \$?([\d,\.]+ ?(?:million|crore))"),
]


def _clean_number(token: str) -> str:
    token = token.strip()
    token = re.sub(r"^(?:is|are|the|option|ans\.?|Answer:?)\s*", "", token, flags=re.I)
    token = token.strip().strip(".,;:!?")
    token = token.strip("'\" ")
    return token


ANSWER_STATEMENT = re.compile(
    r"(?:Correct answer is|Correct is|Answer is|The answer is|Hence the answer is|Therefore the answer is)\s*[:\s]*",
)


def claimed_value(explanation: str):
    """(value, option index) that the worked solution explicitly names as the answer.

    Only explicit statements ("Answer is 121 (index 1)", "Correct answer is
    37,800") are read. Intermediate quantities are never promoted to the key.
    """
    text = explanation.replace("\n", " ")
    matches = list(ANSWER_STATEMENT.finditer(text))
    if not matches:
        return None, None
    tail = text[matches[-1].end():]
    m = re.match(r"[\s:]*(?:(?:₹|Rs\.?|\$)\s*)?(-?\d[\d,]*(?:\.\d+)?(?:\s*/\s*\d+)?)"
                 r"(\s*%)?(\s*(?:crore|cr|lakh|million|billion|seconds|s|hours|days|units|metres?))?",
                 tail)
    if not m:
        return None, None
    value = m.group(1).replace(",", "").strip()
    if m.group(2):
        value += "%"
    elif m.group(3):
        value += " " + m.group(3).strip()
    idx = re.search(r"\(index\s*(\d)\)", tail[: len(m.group(0)) + 24])
    return value, (int(idx.group(1)) if idx else None)


def _norm(token: str) -> str:
    s = str(token).strip().lower()
    s = s.replace("−", "-").replace(",", "").replace("\u20b9", "").replace("$", "")
    s = s.replace(" ", "")
    s = re.sub(r"\.0*$", "", s)
    s = s.replace("crore", "cr")
    return s


def match_option(value: str, options):
    """Index of the option equal to `value`, or None."""
    if value is None:
        return None
    v = _norm(value)
    for i, opt in enumerate(options):
        if _norm(opt) == v:
            return i
    # tolerate "28" vs "₹2.8 crore" style mismatch by comparing the leading number
    num = re.match(r"-?\d+(?:\.\d+)?", v)
    if num:
        for i, opt in enumerate(options):
            o = _norm(opt)
            if re.search(r"(?<![\d.])" + re.escape(num.group(0)) + r"(?![\d.])", o):
                return i
    return None


def clean_explanation(text: str, answer_text: str) -> str:
    """Drop drafting sentences; keep the working; state the answer plainly."""
    text = text.replace("\r", "")
    # split on sentence boundaries but keep the maths
    parts = re.split(r"(?<=[.;!?])\s+|\n+", text)
    kept = [p for p in parts if p.strip() and not LEAK.search(p)]
    body = " ".join(kept).strip()
    body = re.sub(r"\s{2,}", " ", body)
    body = re.sub(r"\s+([.,;])", r"\1", body)
    if not body.endswith((".", "!", "?")):
        body += "."
    if _norm(answer_text) not in _norm(body):
        body += f" Answer: {answer_text}."
    return body


def repair_item(q: dict):
    """Return (patched fields, note). fields is None when nothing could be done.

    Only two shapes are handled, both of them unambiguous:

      * a short-answer item whose prose contains drafting notes -> the notes are
        stripped and the keyed value kept;
      * an MCQ whose prose ends with "Answer is X (index N)" -> X must be an
        option and N must be its position; the prose is cleaned.

    Items whose explanation never states a final answer are reported, not
    guessed at.
    """
    expl = q.get("explanation", "") or ""
    if q.get("qtype") == "sa":
        if not LEAK.search(expl):
            return None, "clean"
        clean = clean_explanation(expl, q["answerText"])
        return {"explanation": clean}, "sa: explanation cleaned"

    options = list(q.get("options") or [])
    value, index = claimed_value(expl)
    if value is None:
        return None, "no explicit answer statement"
    if len(options) != 4:
        return None, "unexpected option count"
    idx = match_option(value, options)
    if idx is None or (index is not None and idx != index):
        return None, f"stated answer {value!r} does not match option {index}"

    notes = []
    if idx != q["answer"]:
        notes.append(f"answer moved {chr(65 + q['answer'])} -> {chr(65 + idx)}")
    clean = clean_explanation(expl, options[idx])
    fields = {"explanation": clean}
    if notes:
        fields["answer"] = idx
    return fields, "; ".join(notes) or "explanation cleaned"


def needs_repair(q: dict) -> bool:
    return bool(LEAK.search(q.get("explanation", "")))
