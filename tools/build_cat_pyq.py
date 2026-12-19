#!/usr/bin/env python3
"""Import the CAT PYQ text exports migrated to dropbox/ as the site's test-bank add-on.

The source exports are kept outside Git. The generated in-app bank lives in
src/cat-pyq-data.js; rerun this importer after replacing the Dropbox copies.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dropbox"
OUT = ROOT / "src" / "cat-pyq-data.js"

FILES = {
    2020: "CAT PYQ 2020.txt",
    2021: "CAT PYQ 2021.txt",
    2023: "CAT PYQ 2023.txt",
    2024: "CAT PYQ 2024.txt",
}
FILE_2025 = "CAT PYQ 2025 all slots.txt"
SECTION_LABELS = {
    "varc": ("VARC", "Verbal Ability & Reading Comprehension"),
    "dilr": ("DILR", "Data Interpretation & Logical Reasoning"),
    "qa": ("QA", "Quantitative Aptitude"),
}
EXPLANATION = "Answer key transcribed from the supplied CAT PYQ source. A worked solution was not included in that export."


def clean_lines(value: str) -> list[str]:
    value = value.replace("\f", "\n").replace("\u200b", "").replace("\u200b", "")
    value = value.replace("CAREERS360", "\n")
    out = []
    for raw in value.splitlines():
        line = raw.strip()
        if not line or line.startswith("http://") or line.startswith("https://"):
            continue
        if re.fullmatch(r"\d{1,3}", line):
            continue
        if re.match(r"CAT 20\d\d (?:QUESTION PAPER|Question Paper)", line, re.I):
            continue
        if line.startswith("Online CAT Courses:"):
            continue
        out.append(line)
    return out


def clean_text(value: str) -> str:
    lines = clean_lines(value)
    # Preserve line breaks between paragraphs and table rows; join hard-wrapped
    # prose lines within a paragraph for a readable question stem.
    paragraphs: list[str] = []
    current: list[str] = []
    for line in lines:
        if not line:
            if current:
                paragraphs.append(" ".join(current))
                current = []
        else:
            current.append(line)
    if current:
        paragraphs.append(" ".join(current))
    text = "\n\n".join(paragraphs)
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def locate_sections(year: int, text: str) -> list[tuple[str, str, str]]:
    """Return (section key, section label, raw section text) in exam order."""
    if year == 2020:
        marks = [
            ("varc", "Verbal Ability and Reading Comprehension (VARC)"),
            ("qa", "Quantitative Aptitude"),
            ("dilr", "Logical Reasoning and Data Interpretation"),
        ]
    elif year == 2021:
        marks = [
            ("qa", "CAT 2021 Question Paper Slot 1 | CAT Quants"),
            ("dilr", "CAT 2021 Question Paper Slot 1 | CAT DILR"),
            ("varc", "CAT 2021 Question Paper Slot 1 | CAT VARC"),
        ]
    elif year == 2023:
        marks = [
            ("varc", "Section 01: Verbal Ability and Reading Comprehension"),
            ("dilr", "Section 02: Data interpretation and Logical Reasoning"),
            ("qa", "Section 03: Quantitative Aptitude"),
        ]
    elif year == 2024:
        marks = [("varc", "Section: VARC"), ("dilr", "Section: DILR"), ("qa", "Section: Quant")]
    else:
        raise ValueError(year)
    found = []
    for key, marker in marks:
        at = text.find(marker)
        if at < 0:
            raise ValueError(f"CAT {year}: could not locate section heading {marker!r}")
        found.append((at, key, marker))
    found.sort()
    sections = []
    for i, (at, key, marker) in enumerate(found):
        end = found[i + 1][0] if i + 1 < len(found) else len(text)
        sections.append((key, SECTION_LABELS[key][1], text[at:end]))
    # 2023/24 append answer tables after the final section, so the question
    # parser will stop at the answer-key marker before scanning.
    return sections


def question_pattern(year: int) -> re.Pattern[str]:
    if year in (2020, 2021):
        return re.compile(r"(?i)Question\s+(\d+)\s*[-–:]")
    return re.compile(r"(?i)Q\s*[.>]\s*(\d+)\s*[).:-]")


def answer_tables_2023(text: str) -> dict[str, dict[int, str]]:
    marker = text.find("Answer Keys")
    if marker < 0:
        raise ValueError("CAT 2023 answer table missing")
    table = text[marker:]
    result = {"varc": {}, "dilr": {}, "qa": {}}
    header = next(i for i, line in enumerate(table.splitlines()) if "Q. No." in line)
    for line in table.splitlines()[header + 1:]:
        if not line.strip():
            continue
        parts = line.split()
        if not parts or not parts[0].isdigit():
            continue
        qn = int(parts[0])
        vals = parts[1:]
        if qn <= 20:
            if len(vals) >= 3:
                result["varc"][qn], result["dilr"][qn], result["qa"][qn] = vals[0], vals[1], vals[2]
            elif len(vals) == 2:
                # No DILR question exists after Q20; rows 21–24 have VARC and
                # QA only, and the extracted table collapses the empty cell.
                result["varc"][qn], result["qa"][qn] = vals[0], vals[1]
        else:
            if vals:
                result["varc"][qn] = vals[0]
            if len(vals) > 1:
                result["qa"][qn] = vals[-1]
    return result


def answer_tables_2024(text: str) -> dict[str, dict[int, str]]:
    result = {"varc": {}, "dilr": {}, "qa": {}}
    markers = [("varc", "Answer Key: VARC Section"), ("dilr", "Answer Key: DILR Section"), ("qa", "Answer Key: Quant Section")]
    for i, (key, marker) in enumerate(markers):
        start = text.find(marker)
        if start < 0:
            raise ValueError(f"CAT 2024 missing {marker}")
        end = text.find(markers[i + 1][1], start + len(marker)) if i + 1 < len(markers) else len(text)
        chunk = text[start:end]
        for line in chunk.splitlines():
            # Tables repeat (question, answer) pairs across each printed row.
            pairs = re.findall(r"(?<!\S)(\d{1,2})\s+([a-zA-Z]|\d{1,5})(?=\s|$)", line)
            for qn, answer in pairs:
                # Do not mistake the header's Q.No/Answer text for a row.
                n = int(qn)
                if 1 <= n <= 24:
                    result[key][n] = answer.lower()
    return result


def split_q_blocks(year: int, section_text: str, answer_at_end: bool) -> list[dict]:
    marker_re = question_pattern(year)
    if answer_at_end:
        stops = [m.start() for m in re.finditer(r"(?im)^\s*Answer Keys\s*$|^\s*Answer Key:\s", section_text)]
        if stops:
            section_text = section_text[:min(stops)]
    starts = list(marker_re.finditer(section_text))
    blocks = []
    for i, marker in enumerate(starts):
        start = marker.start()
        end = starts[i + 1].start() if i + 1 < len(starts) else len(section_text)
        blocks.append({"number": int(marker.group(1)), "start": start, "end": end,
                       "raw": section_text[start:end], "prefix": section_text[starts[i-1].end():start] if i else section_text[:start]})
    return blocks


OPTION_RE = re.compile(r"(?im)^\s*([A-D])\s*[.)]\s*")
ANSWER_RE = re.compile(r"(?i)Correct\s+Answer\s*(?:[-:]\s*)?(.*)")


def parse_inline_key(raw: str) -> str | None:
    m = ANSWER_RE.search(raw)
    if not m:
        return None
    # The key sometimes wraps onto a second line. Preserve numeric answers:
    # clean_text deliberately removes page-number-only lines, which a key such
    # as "19" would otherwise look exactly like.
    tail = raw[m.end():]
    tail = re.split(r"(?im)(?:^|\n)\s*(?:CAREERS360|CAT 20\d\d|\d{1,3})\s*$", tail)[0]
    parts = [m.group(1).strip()]
    if not parts[0]:
        parts.extend(line.strip() for line in tail.splitlines() if line.strip())
    else:
        parts.extend(line.strip() for line in tail.splitlines() if line.strip())
    return " ".join(parts).strip() or None


def find_options_and_prompt(raw: str) -> tuple[str, list[str]]:
    # The answer key is not part of the question stem.
    raw = ANSWER_RE.split(raw, maxsplit=1)[0]
    starts = list(OPTION_RE.finditer(raw))
    if len(starts) < 2:
        return clean_text(raw), []
    # Remove the section/page footer and any next-question context that occurs
    # after the last answer choice. The option list itself is retained intact.
    labels = [m.group(1).upper() for m in starts]
    if labels[:4] != ["A", "B", "C", "D"]:
        # Ignore numbered prose and partial option-like text rather than
        # assigning an unreliable answer index.
        return clean_text(raw), []
    prompt = clean_text(raw[:starts[0].start()])
    options = []
    for i, m in enumerate(starts[:4]):
        end = starts[i + 1].start() if i + 1 < 4 else len(raw)
        value = clean_text(raw[m.end():end])
        # A next passage sometimes follows the last answer in the same extracted
        # question block. Trim it rather than folding it into option D.
        value = re.split(r"(?im)(?:^|\n\n)(?:The passage below|The passage given below|Comprehension:|DIRECTIONS for questions|A journal plans|A visa processing office|The following information is also known)", value)[0].strip()
        options.append(value)
    return prompt, options


def key_to_answer(key: str | None, options: list[str]) -> tuple[str, int | None, str | None, bool]:
    """Return qtype, answer index, answer text, void."""
    if key is None:
        return ("sa", None, None, True)
    key = key.strip().strip(" .")
    letter = re.match(r"^\(?([A-Da-d])\)?(?:\s*[).:-].*|\s+.*)?$", key)
    if letter and options:
        return ("mcq", ord(letter.group(1).upper()) - 65, None, False)
    if options:
        # The inline-key exports often repeat the answer wording after its
        # letter ("(B) wording"), while the table-key exports may contain only
        # the letter. Either form maps directly to the same option index.
        with_text = re.match(r"^\(?([A-Da-d])\)?\s*[).:-]\s*(.+)$", key)
        if with_text:
            return ("mcq", ord(with_text.group(1).upper()) - 65, None, False)
        norm = re.sub(r"[^\w]+", "", key.casefold())
        for i, option in enumerate(options):
            onorm = re.sub(r"[^\w]+", "", option.casefold())
            if norm and (norm == onorm or norm in onorm or onorm in norm):
                return ("mcq", i, None, False)
        # Answer tables use plain digits for TITA, even when OCR turned a
        # nearby line into an option-like fragment. Prefer a numeric key as a
        # typed answer unless the choice text itself matches it.
        if key.isdigit():
            return ("sa", None, key, False)
        return ("mcq", None, None, True)
    if re.fullmatch(r"\(?[A-Da-d]\)?", key):
        return ("sa", None, None, True)
    return ("sa", None, key, False)


def set_count_from_context(context: str) -> int:
    m = re.search(r"(?i)(?:questions|question)\s+(\d+)\s*[–-]\s*(\d+)", context)
    if m:
        return max(1, int(m.group(2)) - int(m.group(1)) + 1)
    m = re.search(r"(?i)\b(one|two|three|four|five|six)\s+questions?\b", context)
    if m:
        return {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6}[m.group(1).lower()]
    return 4


def clean_context(value: str) -> str:
    value = re.sub(r"(?im)^\s*(?:CAT 20\d\d[^\n]*|Question Paper[^\n]*|CAREERS360|Online CAT Courses:[^\n]*|https?://[^\n]*|\d{1,3})\s*$", "", value)
    value = re.sub(r"\f", "\n", value)
    return clean_text(value)


def context_after_block(raw: str, inline_key: bool) -> str:
    if inline_key:
        match = ANSWER_RE.search(raw)
        return raw[match.end():] if match else ""
    # With end-of-document key tables, a new passage/set appears after the
    # previous question's options. The text export often places it in the same
    # block; recognize its own directions rather than mistaking option D for a
    # passage.
    cues = re.compile(
        r"(?im)(?:^|\n)\s*(?:The passage below|The passage given below|"
        r"Comprehension:|DIRECTIONS for questions|The following information|"
        r"The following facts|The chart below|The table below|A journal plans|"
        r"A visa processing office|A company |A group of |A round table|"
        r"Six web surfers|Five countries|A set of |The data below|"
        r"The information below|A factory |A tournament |A research journal)"
    )
    hits = list(cues.finditer(raw))
    return raw[hits[-1].start():] if hits else ""


def parse_section(year: int, key: str, label: str, raw_section: str, key_map: dict | None) -> list[dict]:
    blocks = split_q_blocks(year, raw_section, answer_at_end=year in (2023, 2024))
    out = []
    active_passage = ""
    remaining = 0
    previous_raw = ""
    for i, block in enumerate(blocks):
        raw = block["raw"]
        inline_source = year in (2020, 2021)
        inline_key = parse_inline_key(raw) if inline_source else None
        raw_question = ANSWER_RE.split(raw, maxsplit=1)[0] if inline_source else raw
        if i == 0:
            context_candidate = clean_context(raw_section[:block["start"]])
        else:
            context_candidate = clean_context(context_after_block(previous_raw, inline_source))
        if len(context_candidate) > 180 and re.search(
            r"(?i)(passage|following information|following table|following chart|following figure|"
            r"the chart|the table|additional facts|following facts|following data|read the information|"
            r"comprehension|set of questions|question below|directions for questions|a journal|"
            r"visa processing office|round table|web surfers|countries engage|train travels)", context_candidate
        ):
            active_passage = context_candidate
            remaining = set_count_from_context(context_candidate)
        elif remaining <= 0:
            active_passage = ""
            remaining = 0

        prompt, options = find_options_and_prompt(raw_question)
        prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
        prompt = re.sub(r"(?is)^Question\s+\d+\s*[-–:]\s*", "", prompt).strip()
        answer_key = inline_key if inline_source else (key_map or {}).get(key, {}).get(block["number"])
        # Para-jumbles use four labelled sentences as the question data, not
        # four selectable alternatives. Rejoin them into the stem and score the
        # ordered sequence as a typed answer.
        para_jumble = bool(re.search(r"(?i)(?:sentences? .*properly sequenced|sentences? .*sequenced|sequence of the sentences|sequence of number)", prompt))
        if para_jumble and options:
            prompt += "\n\n" + "\n".join(f"{label}. {text}" for label, text in zip("ABCD", options))
            options = []
        # A few 2023 quantitative answer choices lost their letter labels in
        # the text extraction, but the four choices remain unambiguous.
        if year == 2023 and key == "qa" and not options and block["number"] in (17, 18):
            if block["number"] == 17:
                found = list(re.finditer(r"\(\s*6\s*,\s*\d+\s*\)", raw_question))
                if len(found) == 4:
                    options = [clean_text(m.group(0)) for m in found]
                    prompt = clean_text(raw_question[:found[0].start()])
                    prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
            else:
                found = list(re.finditer(r"\b\d+\s*:\s*\d+\b", raw_question))
                if len(found) >= 6:
                    found = found[-4:]
                    options = [clean_text(m.group(0)) for m in found]
                    prompt = clean_text(raw_question[:found[0].start()])
                    prompt = re.sub(r"(?is)^Q\s*[.>]\s*\d+\s*[).:-]\s*", "", prompt).strip()
        passage = active_passage if remaining > 0 else ""
        if passage:
            remaining -= 1
        if not prompt:
            prompt = clean_text(raw_question)
        answer_key = inline_key if inline_source else (key_map or {}).get(key, {}).get(block["number"])
        qtype, answer, answer_text, void = key_to_answer(answer_key, options)
        qid = f"cat-pyq-{year}-{key}-{block['number']:02d}"
        item = {
            "id": qid, "section": key.upper(), "topic": f"CAT {year} {label}",
            "difficulty": "CAT previous-year question",
            "qtype": qtype, "prompt": prompt,
            "explanation": EXPLANATION,
        }
        if passage:
            item["passage"] = passage
        if options:
            item["options"] = options
        if answer is not None:
            item["answer"] = answer
        if answer_text is not None:
            item["answerText"] = answer_text
        if void:
            item["void"] = True
            item["explanation"] = "The supplied export does not provide a reliable answer for this question, so it is shown but not scored."
        out.append(item)
        previous_raw = raw
    return out


def locate_2025_sections(text: str, slot: int) -> list[tuple[str, str, str]]:
    starts = list(re.finditer(rf"(?im)^\s*CAT 2025 SLOT {slot} QUESTION PAPER\s*$", text))
    if not starts:
        raise ValueError(f"CAT 2025 Slot {slot}: heading missing")
    # The extract begins with a table of contents, then repeats the headings in
    # the full paper. Use the final occurrence of this slot heading.
    start_match = starts[-1]
    next_matches = list(re.finditer(rf"(?i)CAT 2025 SLOT {slot + 1} QUESTION PAPER", text[start_match.end():])) if slot < 3 else []
    end = start_match.end() + next_matches[0].start() if next_matches else len(text)
    slot_text = text[start_match.start():end]
    marks = [(key, f"CAT 2025 Slot {slot} {name}") for key, name in
             (("varc", "VARC"), ("dilr", "DILR"), ("qa", "QA"))]
    found = []
    for key, marker in marks:
        pos = slot_text.find(marker)
        if pos < 0:
            raise ValueError(f"CAT 2025 Slot {slot}: section heading {marker!r} missing")
        found.append((pos, key, marker))
    found.sort()
    return [(key, SECTION_LABELS[key][1], slot_text[pos:(found[i + 1][0] if i + 1 < len(found) else len(slot_text))])
            for i, (pos, key, _marker) in enumerate(found)]


def numeric_options(raw: str) -> tuple[str, list[str]]:
    """Split an extracted CAT 2025 block if it ends with four numbered options."""
    raw = raw.replace("\u200b", "")
    starts = list(re.finditer(r"(?m)(?:^|(?<=\s))([1-4])[.)]\s+", raw))
    groups = []
    for i in range(len(starts) - 3):
        group = starts[i:i + 4]
        if [int(m.group(1)) for m in group] == [1, 2, 3, 4]:
            groups.append(group)
    if not groups:
        return clean_text(raw), []
    group = groups[-1]
    options = []
    for i, match in enumerate(group):
        start = match.end()
        end = group[i + 1].start() if i < 3 else len(raw)
        options.append(clean_text(raw[start:end]))
    return clean_text(raw[:group[0].start()]), options


VARC_QUESTION_CUE = re.compile(
    r"(?i)^(?:which|what|how|why|who|when|where|in |all of the following|according to|"
    r"based on|the author|the passage|the given sentence|sentence:|the four sentences|"
    r"five jumbled|the goal|the mention|from the context|in the context|choose|identify|"
    r"select|the return|the question|the following|the best|the last paragraph|"
    r"the passage suggests|the passage refers|the passage compares|the statement)"
)


def parse_2025_section(key: str, label: str, raw_section: str, slot: int) -> list[dict]:
    if key == "varc":
        marker_re = re.compile(r"(?m)^\s*(\d{1,2})[.)]\s+(.+)$")
        low, high = 1, 24
    elif key == "dilr":
        marker_re = re.compile(r"(?m)^\s*(\d{2})[.)]\s+(.+)$")
        low, high = 25, 46
    else:
        marker_re = re.compile(r"(?m)^\s*(\d{2})[.:)]\s+(.+)$")
        low, high = 47, 68
    candidates = []
    for match in marker_re.finditer(raw_section):
        number = int(match.group(1))
        if not low <= number <= high:
            continue
        first_line = match.group(2).strip()
        if key == "varc" and not VARC_QUESTION_CUE.match(first_line):
            continue
        candidates.append((number, match.start(), match.end()))
    # A repeated number can be an answer choice or a page-layout artifact.
    # Keep the first prompt-like occurrence for each printed question number.
    unique = []
    seen = set()
    for candidate in candidates:
        if candidate[0] not in seen:
            unique.append(candidate)
            seen.add(candidate[0])
    if not unique:
        raise ValueError(f"CAT 2025 Slot {slot} {key}: no question prompts could be extracted")

    # Set up shared reading/caselet text using the printed range in its direction.
    group_passages: dict[int, str] = {}
    direction_re = re.compile(r"(?im)^\s*DIRECTIONS for (?:the )?questions?\s+(\d+)(?:\s*[–-]\s*(\d+))?[^\n]*")
    for direction in direction_re.finditer(raw_section):
        first = int(direction.group(1))
        last = int(direction.group(2) or direction.group(1))
        next_direction = direction_re.search(raw_section, direction.end())
        end = next_direction.start() if next_direction else len(raw_section)
        first_q = next((pos for num, pos, _ in unique if first <= num <= last), end)
        context = clean_context(raw_section[direction.start():first_q])
        if len(context) > 120:
            for num in range(first, last + 1):
                group_passages[num] = context

    out = []
    for i, (number, start, end_marker) in enumerate(unique):
        end = unique[i + 1][1] if i + 1 < len(unique) else len(raw_section)
        raw = raw_section[start:end]
        typed_sequence = bool(re.search(
            r"(?i)(?:jumbled sentences|sentences .*properly sequenced|odd sentence out|"
            r"key in (?:the )?(?:sequence|number)|properly sequenced|sequence of the sentences)", raw))
        prompt, options = (clean_text(raw), []) if typed_sequence else numeric_options(raw)
        prompt = re.sub(r"(?is)^\s*\d{1,2}[.:)]\s*", "", prompt).strip()
        if not prompt:
            continue
        qid = f"cat-pyq-2025-slot-{slot}-{key}-{number:02d}"
        item = {
            "id": qid, "section": key.upper(), "topic": f"CAT 2025 Slot {slot} {label}",
            "difficulty": "CAT previous-year question", "qtype": "mcq" if options else "sa",
            "prompt": prompt, "explanation": "The supplied 2025 text export contains no answer key; this item is shown but not scored.",
            "void": True,
        }
        if options:
            item["options"] = options
        if number in group_passages:
            item["passage"] = group_passages[number]
        out.append(item)
    out.sort(key=lambda item: int(item["id"].rsplit("-", 1)[1]))
    return out


def make_papers(year: int, sections: list[tuple[str, str, list[dict]]], slot: str = "") -> tuple[list[dict], dict]:
    paper_id = f"cat-pyq-{year}" + (f"-{slot.lower().replace(' ', '-') }" if slot else "")
    bank: dict = {}
    section_defs = []
    for key, label, questions in sections:
        question_ids = [q["id"] for q in questions]
        bank.update({q["id"]: q for q in questions})
        section_defs.append({
            "key": key, "short": SECTION_LABELS[key][0], "label": label,
            "qtype": "mixed", "count": len(question_ids), "durationMin": 40,
            "typedNoPenalty": True, "questionIds": question_ids,
        })
    count = sum(len(s["questionIds"]) for s in section_defs)
    title = f"CAT {year}" + (f" {slot}" if slot else "") + " — Previous-Year Paper"
    paper = {
        "id": paper_id, "kind": "full", "patternKey": "cat",
        "exam": "CAT previous year", "title": title,
        "subtitle": f"{year} CAT PYQ transcribed from the supplied source export · {count} available questions.",
        "difficulty": "Actual CAT previous-year questions",
        "durationMin": 120, "questionCount": count,
        "sections": section_defs,
        "notes": [
            "This is a CAT previous-year paper, separate from Orbit’s original CAT-pattern practice mock.",
            "+3 for correct MCQ, −1 for incorrect MCQ; typed answers carry no penalty.",
            "The supplied text export omits some question content and/or answer keys; omitted or unkeyed items are not scored.",
        ] + (["The supplied 2025 text extract contains questions but no answer key; all extracted items are unscored."] if year == 2025 else []),
        "sourceIds": ["cat-format"],
    }
    return [paper], bank


def build() -> tuple[list[dict], dict]:
    papers: list[dict] = []
    bank: dict = {}
    for year, filename in FILES.items():
        path = SOURCE / filename
        if not path.exists():
            raise SystemExit(f"Missing Drive export: {path}")
        text = path.read_text(encoding="utf-8", errors="replace")
        section_texts = locate_sections(year, text)
        if year == 2023:
            key_map = answer_tables_2023(text)
        elif year == 2024:
            key_map = answer_tables_2024(text)
        else:
            key_map = None
        parsed_sections = []
        for key, label, raw in section_texts:
            questions = parse_section(year, key, label, raw, key_map)
            parsed_sections.append((key, label, questions))
        created, new_bank = make_papers(year, parsed_sections, "Slot 1" if year in (2021, 2023, 2024) else "")
        papers.extend(created)
        bank.update(new_bank)
    path_2025 = SOURCE / FILE_2025
    if not path_2025.exists():
        raise SystemExit(f"Missing Dropbox export: {path_2025}")
    text_2025 = path_2025.read_text(encoding="utf-8", errors="replace")
    for slot in range(1, 4):
        parsed_sections = []
        for key, label, raw in locate_2025_sections(text_2025, slot):
            parsed_sections.append((key, label, parse_2025_section(key, label, raw, slot)))
        created, new_bank = make_papers(2025, parsed_sections, f"Slot {slot}")
        papers.extend(created)
        bank.update(new_bank)
    return papers, bank


def validate(papers: list[dict], bank: dict) -> None:
    referenced: list[str] = []
    for paper in papers:
        for section in paper["sections"]:
            referenced.extend(section["questionIds"])
    if len(referenced) != len(set(referenced)):
        raise ValueError("Duplicate CAT PYQ question IDs")
    if set(referenced) != set(bank):
        raise ValueError("CAT PYQ papers and question bank do not match")
    for qid, question in bank.items():
        if not question.get("prompt", "").strip():
            raise ValueError(f"{qid}: empty question prompt")
        if question["qtype"] == "mcq" and not question.get("void"):
            options = question.get("options", [])
            if len(options) != 4 or not isinstance(question.get("answer"), int) or not 0 <= question["answer"] < 4:
                raise ValueError(f"{qid}: invalid scored MCQ options/key")
        if question["qtype"] in ("sa", "pj") and not question.get("void") and not question.get("answerText"):
            raise ValueError(f"{qid}: missing scored typed answer")


def main() -> None:
    papers, bank = build()
    validate(papers, bank)
    summary = []
    for paper in papers:
        summary.append({"paper": paper["title"], "count": paper["questionCount"],
                        "void": sum(1 for sec in paper["sections"] for qid in sec["questionIds"] if bank[qid].get("void")),
                        "sections": {s["key"]: len(s["questionIds"]) for s in paper["sections"]}})
    if "--check" in sys.argv:
        print(json.dumps(summary, indent=2))
        return
    payload = {"papers": papers, "bank": bank}
    OUT.write_text("/* Generated by tools/build_cat_pyq.py from private Dropbox exports. */\n" +
                   "(function () {\n  const data = window.ORBIT_MOCK_DATA;\n" +
                   "  if (!data) throw new Error('Mock data must load before CAT PYQ data');\n" +
                   "  data.papers.push(..." + json.dumps(papers, ensure_ascii=False, separators=(",", ":")) + ");\n" +
                   "  Object.assign(data.bank, " + json.dumps(bank, ensure_ascii=False, separators=(",", ":")) + ");\n})();\n",
                   encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} with {len(papers)} papers and {len(bank)} questions")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
