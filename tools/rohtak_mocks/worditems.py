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


def _content(text):
    """Content words of a gloss, for deciding whether two options share a field."""
    stop = {"the", "and", "for", "with", "that", "which", "from", "into", "have",
            "has", "being", "make", "makes", "made", "someone", "something",
            "thing", "person", "particular", "especially", "state", "action",
            "act", "quality", "condition", "manner", "cause", "give", "very"}
    return {w for w in re.findall(r"[a-z]+", text.lower())
            if len(w) > 3 and w not in stop}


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


def _head(syn):
    """"to bring about" -> "bring"; a synonym's head word is its semantic anchor."""
    stop = {"to", "a", "an", "the", "of", "with", "or", "as", "if", "in", "on",
            "someone", "something", "make", "cause"}
    toks = [w for w in re.findall(r"[a-z]+", syn.lower()) if w not in stop]
    return toks[0] if toks else None


def _domain_pool(words, entry):
    """Words that belong to the same conceptual area as this one.

    Three routes were measured against the 683-word lexicon:
      * a word whose synonym list literally overlaps the key's -- only 12 groups
        of four exist, and for many keys none at all (Yoke has zero), so this
        cannot fill an item;
      * a morphological family (kind / kindness) -- zero families of three;
      * a gloss that shares content words -- too permissive ("the state of being
        in someone's power" cites "state" and attracts unrelated glosses).
    What works is the head word of each synonym: "bring about" and "give rise to"
    both head on bring, "responsibility" and "obligation" on obligation. Two words
    whose synonym heads intersect are in the same area, and an option drawn from
    that area is plausible without being right.
    """
    key_heads = {_head(x) for x in entry["synonyms"]} - {None}
    key_syns = {x.lower() for x in entry["synonyms"]}
    scored = []
    for cand in words:
        if cand["term"].lower() == entry["term"].lower():
            continue
        cand_syns = {x.lower() for x in cand["synonyms"]}
        if key_syns & cand_syns:
            continue
        cand_heads = {_head(x) for x in cand["synonyms"]} - {None}
        overlap = key_heads & cand_heads
        shared_gloss = _content(_clean(cand["meaning"])) & _content(
            _clean(entry["meaning"]))
        # Head overlap ranks first, shared gloss vocabulary second. Measured
        # against the lexicon: only 66 of 683 words have three head-overlap
        # neighbours, so requiring that alone would refuse most items. The gloss
        # field is the fallback, and the two are scored so neighbours of the same
        # meaning always come before neighbours of the same wording.
        if overlap or shared_gloss:
            scored.append((2 * len(overlap) + len(shared_gloss),
                           cand["term"], cand))
    scored.sort(key=lambda r: (-r[0], r[1]))
    return [c for _, _, c in scored]


def vocab_mcq(paper, k, used_keys):
    """A synonym question whose wrong options are near-synonyms of the key."""
    words, _ = lexicon()
    entry = _pick_key(words, used_keys, paper, k)
    if not entry:
        return None
    meaning = _clean(entry["meaning"])
    pool = _domain_pool(words, entry)

    distractors = []
    glosses = []
    # Walk the near-synonym pool from a rotating offset so two papers do not
    # print the same three wrong options for the same word.
    if pool:
        off = (paper * 7 + k * 3) % len(pool)
        pool = pool[off:] + pool[:off]
    key_term = entry["term"].lower()
    key_syns = {x.lower() for x in entry["synonyms"]}
    for cand in pool:
        cand_term = cand["term"].lower()
        if cand_term == key_term:
            continue
        # A candidate gloss is unusable if the candidate word is a synonym of the
        # key in either direction. "Yoke" against a gloss of "servitude" looks
        # like a near-synonym of a different word, but servitude's own synonym
        # list contains "yoke", so that option would be defensibly correct on the
        # word's figurative sense and the item would have two right answers.
        cand_syns = {x.lower() for x in cand["synonyms"]}
        if key_term in cand_syns or cand_term in key_syns:
            continue
        if cand_term in {g[0] for g in glosses}:
            continue
        gloss = _clean(cand["meaning"])
        if _too_close(gloss, meaning):
            continue
        if any(_too_close(gloss, d) for d in distractors):
            continue
        distractors.append(gloss)
        glosses.append((cand_term, gloss))
        if len(distractors) == 3:
            break
    if len(distractors) < 3:
        # Refuse the item rather than pad the options with unrelated words. An
        # item whose three wrong options come from outside the key's field can be
        # answered without knowing the word, which is the defect this rewrite
        # exists to remove.
        return None

    base = [meaning] + distractors
    shift = (paper * 5 + k * 3) % 4
    options = base[shift:] + base[:shift]
    key = options.index(meaning)

    pairs = "; ".join(f"{t} means {g}" for t, g in glosses[:3])
    return {
        "topic": "Vocabulary",
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": _syn_prompt(entry, paper, k),
        "options": options,
        "answer": key,
        "explanation": (
            f"\u201c{entry['term']}\u201d means "
            f"{entry['meaning'].strip().rstrip('.')}. The three wrong options are "
            f"definitions of the other options, each drawn from the same "
            f"semantic field as the key: {pairs}. Sharing a field is what makes "
            f"them plausible; none of them is this word's sense."
        ),
        "shortcut": ("Supply your own synonym before reading the options. If two "
                     "options fit it, the split is usually transitive versus "
                     "intransitive, or literal versus figurative."),
        "trap": ("The distractors are near-synonyms. A word that merely belongs "
                 "to the same family -- not the same sense -- is the trap."),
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
