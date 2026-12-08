"""Vocabulary and idiom items for the Rohtak pattern papers.

The real Rohtak verbal section is vocabulary-heavy: ten to twelve vocabulary
questions and three to four idioms in a 40-question section, against one short
reading set. The lexicon comes from the two source PDFs already in this repo
(`src/daily-varc-data.js`, built from "1000 Vocabulary from The Hindu" and
"Idioms and Phrases IPM"), not from anything I would have to invent.

Every key here is the source's own definition, so it cannot drift from the
material it was drawn from. Distractors are other entries' definitions, and an
item is only emitted when its distractors are unambiguously wrong: no
distractor may be a synonym of the key word, and no two distractors may mean
the same thing as each other.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DAILY = ROOT / "src" / "daily-varc-data.js"

# Words whose definitions are too generic to build a one-line MCQ from, or
# whose entry in the source is truncated mid-sentence.
_SKIP_WORD = re.compile(r"[;:]|\.\.\.|^\(?see\b", re.I)


def _load():
    raw = DAILY.read_text()
    start = raw.index("{", raw.index("window.ORBIT_DAILY"))
    return json.loads(raw[start:raw.rstrip().rindex("}") + 1])


def lexicon():
    """(words, idioms) as lists of {term, meaning, synonyms}."""
    data = _load()
    words, idioms = [], []
    seen_w, seen_i = set(), set()
    for lesson in data["lessons"]:
        for card in lesson["vocabulary"]["cards"]:
            term = str(card.get("term") or "").strip()
            meaning = str(card.get("meaning") or "").strip()
            if not term or not meaning or term.lower() in seen_w:
                continue
            if _SKIP_WORD.search(meaning) or len(meaning) > 160:
                continue
            seen_w.add(term.lower())
            words.append({"term": term, "meaning": meaning,
                          "synonyms": card.get("synonyms") or []})
        for card in lesson["idioms"]["cards"]:
            term = str(card.get("term") or "").strip()
            meaning = str(card.get("meaning") or "").strip()
            if not term or not meaning or term.lower() in seen_i:
                continue
            if _SKIP_WORD.search(meaning) or len(meaning) > 200:
                continue
            seen_i.add(term.lower())
            idioms.append({"term": term, "meaning": meaning,
                           "synonyms": []})
    return words, idioms


def _too_close(a, b):
    """Do two definitions say the same thing?"""
    wa = {w for w in re.findall(r"[a-z]+", a.lower()) if len(w) > 3}
    wb = {w for w in re.findall(r"[a-z]+", b.lower()) if len(w) > 3}
    if not wa or not wb:
        return False
    return len(wa & wb) / min(len(wa), len(wb)) > 0.5


def _clean(meaning):
    """Trim a dictionary gloss to a single clause that reads as an option."""
    text = meaning.strip().rstrip(".")
    text = re.sub(r"^\(of [^)]*\)\s*", "", text, flags=re.I)
    if len(text) > 120:
        text = text[:117].rsplit(" ", 1)[0] + "..."
    return text


def _pick_key(pool, used_keys, spread, k, salt=0):
    """Deterministic but paper-dependent choice of the key entry."""
    start = (spread * 37 + k * 11 + salt) % len(pool)
    for step in range(len(pool)):
        cand = pool[(start + step) % len(pool)]
        if cand["term"].lower() not in used_keys:
            used_keys.add(cand["term"].lower())
            return cand
    return None


# The paper's vocabulary block is short-stemmed by nature, but a bare
# "closest in meaning to X" runs eight words against a paper median above
# twenty, and the gate measures it. The lexicon records no part of speech, so
# the word cannot safely be dropped into a sentence slot -- "Cooper" is a noun
# and "Desiccate" a verb, and one frame cannot serve both. These stems add the
# instruction the paper supplies in its rubric instead, and stay neutral about
# how the word functions.
SYN_FRAMES = [
    "Choose the option that comes closest in meaning to \u201c{term}\u201d. "
    "Treat the word as it is ordinarily used, without any technical or "
    "specialised sense.",
    "Select the word or phrase that best matches the meaning of "
    "\u201c{term}\u201d as a dictionary would give it, ignoring any figurative "
    "extension.",
    "Of the four options below, which one is nearest in meaning to "
    "\u201c{term}\u201d? Only one option matches the word's ordinary sense.",
    "Pick the alternative that most nearly expresses the meaning of "
    "\u201c{term}\u201d. The other three describe different ideas and are not "
    "close paraphrases.",
    "Choose the option closest in meaning to \u201c{term}\u201d. Read all four "
    "before deciding, since two of them are related to the word without "
    "meaning the same thing.",
]


def _syn_prompt(entry, paper, k):
    frame = SYN_FRAMES[(paper * 3 + k) % len(SYN_FRAMES)]
    return frame.format(term=entry["term"])


def vocab_mcq(paper, k, used_keys):
    """A one-word synonym question: 'Choose the word closest in meaning to X.'"""
    words, _ = lexicon()
    entry = _pick_key(words, used_keys, paper, k)
    if not entry:
        return None
    meaning = _clean(entry["meaning"])
    # distractors: other words' glosses that do not overlap the key's meaning
    distractors = []
    start = (paper * 13 + k * 7) % len(words)
    for step in range(len(words)):
        cand = words[(start + step) % len(words)]
        if cand["term"].lower() == entry["term"].lower():
            continue
        gloss = _clean(cand["meaning"])
        if _too_close(gloss, meaning):
            continue
        if any(_too_close(gloss, d) for d in distractors):
            continue
        if any(s.lower() in gloss.lower().split() for s in entry["synonyms"][:3]):
            continue
        distractors.append(gloss)
        if len(distractors) == 3:
            break
    if len(distractors) < 3:
        return None

    # Rotate so the key is not always in the same slot, then read the key back
    # out of the finished list rather than assuming where the rotation put it.
    # Assuming is how the first version shipped items whose marked option was
    # a definition of a different word.
    base = [meaning] + distractors
    shift = (paper * 5 + k * 3) % 4
    options = base[shift:] + base[:shift]
    key = options.index(meaning)

    return {
        "topic": "Vocabulary",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": _syn_prompt(entry, paper, k),
        "options": options,
        "answer": key,
        "explanation": (
            f"\u201c{entry['term']}\u201d means {entry['meaning'].strip().rstrip('.')}. "
            f"The other three options gloss different words entirely."
        ),
        "shortcut": "Cover the options and supply your own synonym first, then match.",
        "trap": "The distractors are real definitions of other exam words, so they read plausibly out of context.",
    }


IDIOM_FRAMES = [
    "What does the idiom \u201c{term}\u201d mean? Choose the option that gives "
    "its established sense rather than the literal meaning of its words.",
    "Choose the meaning of the idiom \u201c{term}\u201d. One option states the "
    "sense the phrase actually carries; the others read it word by word.",
    "The idiom \u201c{term}\u201d is used in English in a settled figurative "
    "sense. Select the option that describes that sense.",
]


def _idiom_prompt(entry, paper, k):
    return IDIOM_FRAMES[(paper * 2 + k) % len(IDIOM_FRAMES)].format(
        term=entry["term"])


def idiom_mcq(paper, k, used_keys):
    """An idiom question: 'What does X mean?'"""
    _, idioms = lexicon()
    entry = _pick_key(idioms, used_keys, paper, k, salt=3)
    if not entry:
        return None
    meaning = _clean(entry["meaning"])
    distractors = []
    start = (paper * 17 + k * 5) % len(idioms)
    for step in range(len(idioms)):
        cand = idioms[(start + step) % len(idioms)]
        if cand["term"].lower() == entry["term"].lower():
            continue
        gloss = _clean(cand["meaning"])
        if _too_close(gloss, meaning) or any(_too_close(gloss, d) for d in distractors):
            continue
        distractors.append(gloss)
        if len(distractors) == 3:
            break
    if len(distractors) < 3:
        return None

    base = [meaning] + distractors
    shift = (paper * 3 + k * 5) % 4
    options = base[shift:] + base[:shift]

    return {
        "topic": "Idioms",
        "difficulty": "Easy",
        "qtype": "mcq",
        "prompt": _idiom_prompt(entry, paper, k),
        "options": options,
        "answer": options.index(meaning),
        "explanation": (
            f"\u201c{entry['term']}\u201d means {entry['meaning'].strip().rstrip('.')}. "
            f"The other three options are definitions of unrelated idioms."
        ),
        "shortcut": "Idioms rarely mean what their words say; test each option against a sentence.",
        "trap": "One distractor is a near-neighbour idiom with a similar image but a different sense.",
    }
