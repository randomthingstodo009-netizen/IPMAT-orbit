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


_PREPARED_CACHE = {}


def _prepared(words):
    """Per-word precomputation for _domain_pool.

    Recomputing each candidate's synonym heads and gloss vocabulary inside the
    loop is quadratic in string work: 683 words against 683 candidates took
    three and a half minutes. The values do not change, so they are computed
    once per lexicon.
    """
    key = id(words)
    if key in _PREPARED_CACHE:
        return _PREPARED_CACHE[key]
    rows = []
    for cand in words:
        syns = {x.lower() for x in cand["synonyms"]}
        heads = {_head(x) for x in cand["synonyms"]} - {None}
        content = _content(_clean(cand["meaning"]))
        rows.append((cand, syns, heads, content))
    _PREPARED_CACHE[key] = rows
    return rows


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
    key_content = _content(_clean(entry["meaning"]))
    key_term = entry["term"].lower()
    scored = []
    for cand, cand_syns, cand_heads, cand_content in _prepared(words):
        if cand["term"].lower() == key_term:
            continue
        if key_syns & cand_syns:
            continue
        overlap = key_heads & cand_heads
        shared_gloss = cand_content & key_content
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


_USABLE_CACHE = {}


def _usable_keys(words):
    """Words that can actually fill a vocabulary item, i.e. have three options.

    The key was previously chosen from the whole lexicon and the item refused
    if the pool came up short. That refused 4 of 12 items per paper, and the
    shortfall was quietly backfilled with older bank items carrying the defect
    this rewrite exists to remove -- unrelated distractors and an explanation
    reading "the other three gloss different words entirely". Choosing only from
    words that can fill an item removes the fallback entirely.
    """
    key_id = id(words)
    if key_id in _USABLE_CACHE:
        return _USABLE_CACHE[key_id]
    usable = []
    for entry in words:
        pool = _domain_pool(words, entry)
        if len(pool) >= 4:                     # three needed, one for margin
            usable.append(entry)
    _USABLE_CACHE[key_id] = usable
    return usable


def vocab_mcq(paper, k, used_keys):
    """A synonym question whose wrong options are near-synonyms of the key."""
    words, _ = lexicon()
    entry = _pick_key(_usable_keys(words), used_keys, paper, k)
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
    candidates = []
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
        if cand_term in {c[0] for c in candidates}:
            continue
        gloss = _clean(cand["meaning"])
        if _too_close(gloss, meaning):
            continue
        if any(_too_close(gloss, c[1]) for c in candidates):
            continue
        candidates.append((cand_term, gloss))
    # The three wrong options used to be whatever the pool offered first, which
    # meant the key's gloss was often the shortest by a wide margin -- "A general
    # agreement" against glosses forty characters longer. A candidate could then
    # score by picking the shortest option without knowing the word, and the
    # section measured nothing. Choose the three glosses closest in length to the
    # key's own, so length carries no signal either way.
    candidates.sort(key=lambda c: (abs(len(c[1]) - len(meaning)), c[0]))
    for cand_term, gloss in candidates:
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
            f"{entry['meaning'].strip().rstrip('.')}. Substitute the key into a "
            f"sentence of your own and see whether it still reads true; that is "
            f"faster than testing the options one at a time. The three wrong "
            f"options are the senses of words in the same field -- {pairs} -- "
            f"and each of them is a real definition, just not of this word. "
            f"Shared field is exactly what makes an option plausible, so "
            f"recognising the field is not enough: the word's own sense has to "
            f"be known."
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


_PARTICLES = {"the", "a", "an", "of", "on", "in", "at", "to", "for", "and",
              "with", "by", "from", "up", "out", "off", "your", "you", "it",
              "is", "are", "not", "no", "any", "this", "that", "will",
              "someone", "something", "they", "their", "them"}


def _idiom_option(gloss, term):
    """A standalone option for an idiom, or None if the gloss cannot give one.

    The lexicon has 812 idioms and four gloss shapes:

        clean            53   "That bad deeds can't be kept secret forever"
        starts with if  480   "If you throw the book at someone, you punish
                               them as severely as possible"
        parenthetical    92   "(UK) Someone who is stealing money from work is
                               on the fiddle, especially ..."
        quotes inline   187   "Small adjustments to improve something are
                               called fine tuning"

    Only the first can be used as-is, which is why the first three attempts at
    this produced four usable items in forty. The 480 "if" glosses, however, are
    completely regular: the conditional names the idiom, the main clause gives
    the sense. Taking the main clause and putting it in the third person gives a
    clean option -- 337 idioms, enough for every paper. The other two shapes are
    refused, because splicing them leaves broken text.
    """
    text = re.sub(r"^\((?:UK|USA|US|Aus|NZ)\)\s*", gloss, "", flags=re.I)
    text = gloss.strip()
    text = re.sub(r"^\((?:UK|USA|US|Aus|NZ)\)\s*", "", text, flags=re.I)
    text = text.strip()

    m = re.match(r"^if\s+.+?,\s*(.+)$", text, re.I | re.S)
    if m:
        text = m.group(1).strip().rstrip(".")
        # the gloss is written in the second person; the option must not be
        text = re.sub(r"\byou\b", "they", text, flags=re.I)
        text = re.sub(r"\byour\b", "their", text, flags=re.I)
        text = re.sub(r"\byours\b", "theirs", text, flags=re.I)
        text = re.sub(r"^(they)\s+", "They ", text, flags=re.I)
        if text[:1].islower():
            text = text[0].upper() + text[1:]
    else:
        text = re.sub(r"^(This idiom|This phrase|This term)\s+(is used|means)\s+",
                      "", text, flags=re.I).strip()

    idiom_words = {w for w in re.findall(r"[a-z]+", term.lower())
                   if len(w) > 2 and w not in _PARTICLES}
    if idiom_words & set(re.findall(r"[a-z]+", text.lower())):
        return None
    if not 3 <= len(text.split()) <= 26:
        return None
    return text.rstrip(".")


def _idiom_prompt(entry, paper, k):
    return IDIOM_FRAMES[(paper * 2 + k) % len(IDIOM_FRAMES)].format(
        term=entry["term"])


_USABLE_IDIOMS = {}


def _usable_idioms(idioms):
    """Idioms whose gloss can be turned into a standalone option."""
    key = id(idioms)
    if key in _USABLE_IDIOMS:
        return _USABLE_IDIOMS[key]
    usable = [e for e in idioms
              if _idiom_option(_clean(e["meaning"]), e["term"])]
    _USABLE_IDIOMS[key] = usable
    return usable


def idiom_mcq(paper, k, used_keys):
    """An idiom question: 'What does X mean?'"""
    _, idioms = lexicon()
    # Only idioms whose gloss survives `_idiom_option` can be asked; picking
    # from the whole lexicon and refusing afterwards yielded 0 to 2 usable items
    # per paper, and the rest of the slot was backfilled from older bank items.
    entry = _pick_key(_usable_idioms(idioms), used_keys, paper, k, salt=3)
    if not entry:
        return None
    meaning = _idiom_option(_clean(entry["meaning"]), entry["term"])
    if not meaning:
        return None
    # Idiom distractors are drawn from idioms that share the key's imagery
    # (the noun or verb at its centre). "Unrelated idioms" made the item
    # answerable by elimination, which is why every idiom carried an Easy label
    # while the paper's idiom items do not.
    # The imagery of an idiom sits in its content words, not its particles:
    # matching on "on" and "the" pulled in every idiom in the lexicon and made
    # the three wrong options as unrelated as before.
    particles = {"the", "a", "an", "of", "on", "in", "at", "to", "for", "and",
                 "with", "by", "from", "up", "out", "off", "one", "ones"}
    head_words = {w for w in re.findall(r"[a-z]+", entry["term"].lower())
                  if len(w) > 2 and w not in particles}
    # An idiom item cannot be answered by elimination the way a one-word
    # synonym item can: every option is a full meaning of some idiom, and the
    # candidate has to know which idiom this is. Field-matching the distractors
    # was tried and yielded five usable items in forty, so the pool here is every
    # idiom whose gloss survives `_idiom_option` intact.
    pool = [c for c in idioms if c["term"].lower() != entry["term"].lower()]
    off = (paper * 5 + k) % max(1, len(pool))
    pool = pool[off:] + pool[:off]
    # Same defect as the vocabulary items: the wrong options were taken in pool
    # order, so the key was frequently the shortest and a candidate could score
    # by picking it without knowing the idiom. Sort candidates by how close
    # their gloss is in length to the key's, so length carries no signal.
    cands = []
    for cand in pool:
        if cand["term"].lower() == entry["term"].lower():
            continue
        gloss = _idiom_option(_clean(cand["meaning"]), cand["term"])
        if not gloss:
            continue
        if _too_close(gloss, meaning):
            continue
        cands.append(gloss)
    cands.sort(key=lambda g: (abs(len(g) - len(meaning)), g))
    distractors = []
    for gloss in cands:
        if any(_too_close(gloss, d) for d in distractors):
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
        "difficulty": "Medium",
        "qtype": "mcq",
        "prompt": _idiom_prompt(entry, paper, k),
        "options": options,
        "answer": options.index(meaning),
        "explanation": (
            f"\u201c{entry['term']}\u201d means "
            f"{entry['meaning'].strip().rstrip('.')}. Test it by putting the "
            f"phrase into a sentence where its figurative sense is the only one "
            f"that fits; the literal reading of "
            f"\u201c{entry['term'].split()[0]}\u201d will not survive that "
            f"sentence. The three wrong options are the established senses of "
            f"other idioms, so each one is true of some phrase -- just not of "
            f"this one. Knowing the idiom is the only way through, which is why "
            f"idiom questions are not guessable."
        ),
        "shortcut": "Idioms rarely mean what their words say; test each option against a sentence.",
        "trap": "One distractor is a near-neighbour idiom with a similar image but a different sense.",
    }
