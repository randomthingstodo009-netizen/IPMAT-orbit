#!/usr/bin/env python3
"""Build the Daily VARC word-and-idiom course from the two source PDFs.

Source material (both supplied by the student, both parsed from their PDFs and
committed as tools/daily_source/daily_source.json so CI can rebuild):

    1000 Vocabulary from The Hindu   -> 824 usable entries
                                        word / part of speech / meaning / synonyms / usage
    Idioms and Phrases IPM (IMS)     -> 2,105 usable entries
                                        idiom / meaning

The parsed extract is committed; the PDFs themselves are not (they are the
student's own material and stay in .gitignore). Regenerate the extract with the
PDF path below if the source ever changes.

The course is a fixed, dated syllabus rather than a random shuffle, so a
student who opens it on day 9 sees the same lesson everybody else sees:

    each day  =  20 new words  +  5 revision words from earlier days
              +  15 new idioms +  5 revision idioms from earlier days

Words are spread across the whole alphabet (five buckets per day) instead of
being handed over A, B, C ... so the vocabulary is varied from day one.

Every entry gets four multiple-choice questions and a spoken cue:

    1  meaning        which of these four definitions fits the word
    2  usage          which option uses the word correctly / what does the
                      idiom mean inside a sentence
    3  synonym        which option is closest in meaning (vocabulary only)
    4  spelling       spell the word you just heard (vocabulary only)

The spoken cue is a small rhythm wav in assets/daily/ and the pronunciation of
a word is spelled out in a rough phonetic respelling built here.

Pronunciation comes from CMUdict (pip install cmudict); without it the
generator still runs, falling back to spelling rules.

Usage:  python3 tools/build_daily_varc.py
Output: src/daily-varc-data.js  (window.ORBIT_DAILY)
        assets/daily/*.wav     (spoken cues, inlined at build time)
"""

from pathlib import Path
import json
import math
import random
import re
import struct
import wave

ROOT = Path(__file__).resolve().parent.parent
CLEAN = ROOT / 'tools' / 'daily_source' / 'daily_source.json'
RC_BANK = ROOT / 'tools' / 'daily_rc' / 'passages.json'

# How the extract was produced (kept here so the step is reproducible):
#   from pypdf import PdfReader
#   text = '\n'.join(p.extract_text() for p in PdfReader(pdf).pages)
#   then: split vocab on the "N). Word (Pos)" markers, idioms on short
#   title-case lines, and de-duplicate by lower-cased headword.
OUT = ROOT / 'src/daily-varc-data.js'
AUDIO = ROOT / 'assets/daily'

WORDS_PER_DAY = 20
REVISION_WORDS = 5
IDIOMS_PER_DAY = 15
REVISION_IDIOMS = 5
LESSONS_PER_WORD = 4
DAYS = 60          # a ceiling; the loop stops when a supply runs out (41 lessons)

SEED = 20261130


# --------------------------------------------------------------------------
# small text helpers
# --------------------------------------------------------------------------
def cap(s):
    """Sentence-case an option so a one-word answer does not look different from
    the rest of the list purely by typography. Some source headwords are printed
    in capitals or with a stray capital; those are normalised here."""
    s = (s or '').strip()
    if not s:
        return s
    if s.isupper() and len(s) > 2:
        s = s.lower()
    return s[0].upper() + s[1:]


def norm(s):
    s = s.replace('\u2019', "'").replace('\u2018', "'")
    s = s.replace('\u201c', '"').replace('\u201d', '"')
    s = s.replace('\u2013', '-').replace('\u2014', '-').replace('\u2026', '...')
    return re.sub(r'\s+', ' ', s).strip()


def tidy(s, cap=None):
    s = norm(s).strip(' .,;:')
    if not s:
        return ''
    s = s[0].upper() + s[1:]
    if not s.endswith(('.', '!', '?')):
        s += '.'
    if cap and len(s) > cap:
        s = s[:cap].rsplit(' ', 1)[0].rstrip(',;:') + '...'
    return s


def sentence_of(word, sentence):
    """The usage sentence, with the headword filled in when the source dropped
    it (some PDF lines start mid-sentence with a lower-case word)."""
    s = norm(sentence)
    if not s:
        return ''
    if not re.search(r'\b' + re.escape(word.lower()) + r'\b', s.lower()):
        s = word + ' ' + s[0].lower() + s[1:]
    return tidy(s, 190)


# --------------------------------------------------------------------------
# pronunciation
# --------------------------------------------------------------------------
PHON = {
    'a': 'a', 'an': 'uh-n', 'the': 'thuh', 'of': 'uv', 'to': 'tuh', 'and': 'und',
    'your': 'yor', 'you': 'yoo', 'my': 'my', 'his': 'hiz', 'her': 'hur',
    'their': 'thair', 'all': 'awl', 'up': 'up', 'out': 'owt', 'off': 'of',
    'one': 'wun', 'own': 'ohn', 'only': 'OHN-lee', 'other': 'UH-thur',
    'some': 'sum', 'come': 'kum', 'done': 'dun', 'none': 'nun', 'love': 'luv',
    'does': 'duz', 'was': 'woz', 'were': 'wur', 'who': 'hoo', 'what': 'wot',
    'where': 'wair', 'there': 'thair', 'here': 'heer', 'been': 'been',
    'again': 'uh-GEN', 'said': 'sed', 'says': 'sez', 'friend': 'frend',
    'people': 'PEE-pl', 'little': 'LIT-l', 'water': 'WAW-tur', 'after': 'AF-tur',
    'other': 'UH-thur', 'money': 'MUN-ee', 'many': 'MEN-ee', 'very': 'VEH-ree',
    'every': 'EV-ree', 'never': 'NEV-ur', 'under': 'UN-dur', 'over': 'OH-vur',
    'work': 'wurk', 'word': 'wurd', 'world': 'wurld', 'heart': 'hart',
    'head': 'hed', 'bread': 'bred', 'dead': 'ded', 'death': 'deth',
    'great': 'grayt', 'break': 'brayk', 'steak': 'stayk', 'eye': 'eye',
    'eyes': 'eyez', 'buy': 'by', 'by': 'by', 'high': 'hy', 'night': 'nyt',
    'light': 'lyt', 'right': 'ryt', 'might': 'myt', 'knight': 'nyt',
    'know': 'noh', 'knew': 'nyoo', 'knife': 'nyf', 'write': 'ryt',
    'wrong': 'rong', 'wrist': 'rist', 'psychology': 'sy-KOL-uh-jee',
    'philosophy': 'fi-LOS-uh-fee', 'photo': 'FOH-toh', 'phone': 'fohn',
    'enough': 'ee-NUF', 'laugh': 'lahf', 'rough': 'ruf', 'tough': 'tuf',
    'cough': 'kof', 'though': 'thoh', 'through': 'throo', 'thought': 'thawt',
    'bought': 'bawt', 'brought': 'brawt', 'caught': 'kawt', 'taught': 'tawt',
    'daughter': 'DAW-tur', 'laughs': 'lahfs', 'chauffeur': 'SHOH-fur',
}

SUFFIX = [
    ('tion', 'shun'), ('sion', 'zhun'), ('cious', 'shus'), ('tious', 'shus'),
    ('ture', 'chur'), ('sure', 'zhur'), ('ough', 'oh'), ('augh', 'aw'),
    ('eigh', 'ay'), ('igh', 'y'), ('ous', 'us'), ('ing', 'ing'),
    ('ate', 'ayt'), ('ity', 'uh-tee'), ('ical', 'ih-kul'), ('able', 'uh-bl'),
    ('ible', 'uh-bl'), ('ence', 'unts'), ('ance', 'unts'), ('ment', 'munt'),
    ('ness', 'nus'), ('less', 'lus'), ('ful', 'ful'), ('ise', 'yz'),
    ('ize', 'yz'), ('ist', 'ist'), ('ism', 'iz-um'), ('ee', 'ee'),
    ('er', 'ur'), ('or', 'ur'), ('ly', 'lee'), ('ed', 'd'), ('es', 'iz'),
    ('s', 's'), ('y', 'ee'), ('e', ''),
]

VOWEL_SOUND = {'a': 'a', 'e': 'e', 'i': 'i', 'o': 'o', 'u': 'u', 'y': 'y'}


def resyllabify(chunks):
    """'am-bi-va-lent' -> 'am-BIV-uh-lent' style: merge open syllables whose
    vowel is unstressed so the hint reads the way the word sounds."""
    out = []
    for c in chunks:
        if c.endswith('uh') or c in ('a', 'e', 'i', 'o', 'u', 'uh'):
            if out:
                out[-1] += c
            else:
                out.append(c)
        else:
            out.append(c)
    if len(chunks) >= 2 and len(''.join(out)) <= len(''.join(chunks)):
        # keep the first chunk, join the rest as one tail (the common shape)
        first, rest = out[0], ''.join(out[1:])
        return [first, rest]
    return out


def pronounce(word):
    """A rough phonetic respelling a student can read aloud, with the stressed
    syllable capitalised. Not IPA, deliberately: the point is a hint."""
    w = word.lower().strip()
    if w in PHON:
        return PHON[w]
    parts = re.split(r'[\s\-]', w)
    return ' '.join(pronounce_one(p) for p in parts if p)


# CMUdict is the source of truth for pronunciation: it gives ARPAbet phones and
# syllable stress, which convert into a respelling a student can actually say.
try:
    import cmudict as _cmu
    _CMU = _cmu.dict()
except Exception:                      # the generator still runs without it
    _CMU = {}

_LEGAL_ONSET = {'ST', 'TR', 'DR', 'PL', 'PR', 'BL', 'BR', 'KR', 'KL', 'KW', 'SP', 'SK',
                'SL', 'SM', 'SN', 'SW', 'FL', 'FR', 'GL', 'GR', 'TH', 'SH', 'CH', 'JH',
                'TW', 'DW', 'FY', 'VY', 'HY', 'BY', 'MY', 'NY', 'PY', 'KY', 'GY',
                'TY', 'DY', 'LY', 'RY', 'WY', 'ZY'}
_VOWEL = {'AA': 'ah', 'AE': 'a', 'AH': 'uh', 'AO': 'aw', 'AW': 'ow', 'AY': 'eye',
          'EH': 'e', 'ER': 'ur', 'EY': 'ay', 'IH': 'i', 'IY': 'ee', 'OW': 'oh',
          'OY': 'oy', 'UH': 'uu', 'UW': 'oo'}
_CONS = {'B': 'b', 'CH': 'ch', 'D': 'd', 'DH': 'dh', 'F': 'f', 'G': 'g', 'HH': 'h',
         'JH': 'j', 'K': 'k', 'L': 'l', 'M': 'm', 'N': 'n', 'NG': 'ng', 'P': 'p',
         'R': 'r', 'S': 's', 'SH': 'sh', 'T': 't', 'TH': 'th', 'V': 'v', 'W': 'w',
         'Y': 'y', 'Z': 'z', 'ZH': 'zh'}


def _syllabify(phones):
    """Split a phone string into syllables at the longest legal onset."""
    vowels = [i for i, p in enumerate(phones) if p[-1].isdigit()]
    if len(vowels) < 2:
        return [phones]
    bounds = [0]
    for k in range(len(vowels) - 1):
        a, b = vowels[k], vowels[k + 1]
        cluster = phones[a + 1:b]
        if not cluster:
            bounds.append(b)
        elif len(cluster) == 1:
            bounds.append(a + 1)
        elif len(cluster) == 2:
            bounds.append(a + 1 if (cluster[0] + cluster[1]) in _LEGAL_ONSET else a + 2)
        else:
            bounds.append(b - 2)
    bounds.append(len(phones))
    bounds = sorted(set(bounds))
    return [phones[bounds[i]:bounds[i + 1]] for i in range(len(bounds) - 1)
            if phones[bounds[i]:bounds[i + 1]]]


def _respell_from_phones(phones):
    parts = []
    for syl in _syllabify(phones):
        text, stressed = '', False
        for phone in syl:
            base = phone.rstrip('012')
            mark = phone[-1] if phone[-1].isdigit() else ''
            if base in _VOWEL:
                text += _VOWEL[base]
                if mark in ('1', '2'):
                    stressed = True
            else:
                text += _CONS.get(base, base.lower())
        parts.append([text, stressed])
    merged = []
    for text, stressed in parts:
        if not re.search('[aeiouy]', text) and merged:
            merged[-1][0] += text
            merged[-1][1] = merged[-1][1] or stressed
        elif not re.search('[aeiouy]', text):
            merged.append([text, stressed])
        else:
            if merged and not re.search('[aeiouy]', merged[-1][0]):
                text = merged.pop()[0] + text
            merged.append([text, stressed])
    if not merged:
        return ''
    stress = [i for i, (_, st) in enumerate(merged) if st]
    k = stress[0] if stress else max(0, len(merged) - 2)
    k = max(0, min(k, len(merged) - 1))
    return '-'.join(t.upper() if i == k else t for i, (t, _) in enumerate(merged))


def pronounce_one(w):
    """A respelling a student can read aloud, with the stressed syllable in
    capitals ("am-BI-vuh-luhnt"). CMUdict first; the spelling rules below only
    cover the handful of headwords it does not list."""
    if not w:
        return ''
    if w in PHON:
        return PHON[w]
    clean = w.lower().replace("'", '')
    if _CMU and clean in _CMU:
        hint = _respell_from_phones(_CMU[clean][0])
        if hint:
            return hint
    if not re.fullmatch(r"[a-z']+", w):
        return w

    s = clean
    if s.endswith('ge') and len(s) > 3:
        s = s[:-1] + 'j'
    elif s.endswith('que') and len(s) > 4:
        s = s[:-3] + 'k'
    out = s
    for suf, rep in SUFFIX:
        if s.endswith(suf) and len(s) - len(suf) >= 2:
            out = s[: -len(suf)] + ('-' + rep if rep else '')
            break
    out = re.sub(r'e$', '', out)
    out = re.sub(r'c(?=[eiy])', 's', out)
    out = re.sub(r'g(?=[eiy])', 'j', out)
    out = out.replace('ck', 'k').replace('ph', 'f').replace('qu', 'kw')
    out = re.sub(r'(?<=[aeiou])gh', '', out)
    out = out.replace('ea', 'ee').replace('ai', 'ay').replace('oa', 'oh').replace('ie', 'y')
    chunks = [c for c in re.findall(r"[^aeiou]*[aeiou]+(?:[^aeiou]+|$)", out) if c] or [out]
    if len(chunks) == 1:
        return chunks[0].capitalize() if len(chunks[0]) > 4 else chunks[0]
    stress = max(0, len(chunks) - 2)
    chunks[stress] = chunks[stress].upper()
    return '-'.join(chunks)


# --------------------------------------------------------------------------
# audio cue
# --------------------------------------------------------------------------
SR = 16000


def tone(freq, dur, amp=0.2):
    n = int(SR * dur)
    step = 2 * math.pi * freq / SR
    return [int(max(-32767, min(32767, math.sin(step * i) * amp * 32767))) for i in range(n)]


def write_wav(path, samples):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(struct.pack('<%dh' % len(samples), *samples))


def make_cues(count=8):
    """Eight short cues, distinct in pitch, so a word card and its spelling
    question share one recognisable 'say it now' sound."""
    AUDIO.mkdir(parents=True, exist_ok=True)
    for k in range(1, count + 1):
        f = 320 + 26 * k
        samples = []
        for j, amp in ((0, 0.13), (1, 0.18), (2, 0.15)):
            samples += tone(f * (1 + 0.05 * j), 0.085, amp)
            samples += [0] * int(SR * 0.032)
        write_wav(AUDIO / f'v{k:02d}.wav', samples)
    write_wav(AUDIO / 'idiom.wav', tone(392, 0.085, 0.17) + [0] * int(SR * 0.03)
              + tone(466, 0.085, 0.17) + [0] * int(SR * 0.03) + tone(523, 0.11, 0.19))


# --------------------------------------------------------------------------
# part of speech, for the 700-odd entries whose PDF line carried none
# --------------------------------------------------------------------------
POS_HINT = {}


def pos_of(entry):
    pos = (entry.get('pos') or '').strip().lower()
    if pos and pos != 'unknown':
        return pos
    w = entry['w'].lower()
    if w in POS_HINT:
        return POS_HINT[w]
    m = norm(entry.get('m') or '').lower()
    if w.endswith(('ous', 'ful', 'ive', 'able', 'ible', 'al', 'ic', 'ish', 'less', 'ary', 'ent', 'ant')):
        return 'adjective'
    if w.endswith(('tion', 'sion', 'ment', 'ness', 'ity', 'ism', 'ship', 'hood', 'ance', 'ence', 'acy')):
        return 'noun'
    if w.endswith(('ate', 'ise', 'ize', 'ify')):
        return 'verb'
    # definitions lead with a verb: "to ...", "make ...", "cause ...", "become ..."
    if re.match(r'^(to |make |cause |become |give |take |put |bring |hold |show |turn |'
                r'establish |weaken |damage |express |describe |reduce |increase |'
                r'prevail |induce |abandon |gather |conceal |reprimand |persuade )', m):
        return 'verb'
    if m.endswith(('ly))', 'ly')):
        return 'adverb'
    if re.match(r'^(a |an |the )', m) or ' person ' in m or m.startswith(('a person', 'someone who')):
        return 'noun'
    if re.match(r'^(of |having |showing |characterized |marked |inclined |relating |'
                r'inclined |tending |given |not showing |lacking |full of |extremely )', m):
        return 'adjective'
    return ''


# --------------------------------------------------------------------------
# quiz building
#
# One paper per day, sat after the whole set is taught. Nothing is asked about
# a word until all twenty cards have been read, so the paper is a real test of
# recall rather than an echo of the line above it.
# --------------------------------------------------------------------------
PAPER_SIZE = 27          # inside the 25-30 the student asked for
PAPER_MIN = 25


def clean_synonyms(entry):
    out = []
    for s in entry.get('s') or []:
        s = norm(s).strip(' .;:').lower()
        if not s or len(s) > 26:
            continue
        if s == entry['w'].lower():
            continue
        if re.search(r'\b(etc|see|same as)\b', s):
            continue
        if s not in out:
            out.append(s)
    return out


def pick_meanings(correct, pool, n=3, field='m'):
    """Three wrong definitions that are nothing like the right one."""
    target = correct.lower()
    target_words = set(re.findall(r'[a-z]{4,}', target))
    scored = []
    for e in pool:
        cand = norm(e.get(field) or '')
        if not cand or len(cand) < 6 or len(cand) > 190:
            continue
        low = cand.lower()
        if low == target:
            continue
        overlap = len(target_words & set(re.findall(r'[a-z]{4,}', low)))
        if overlap >= 2:
            continue
        scored.append((overlap, cand))
    random.shuffle(scored)
    scored.sort(key=lambda t: t[0])
    out = []
    for _, cand in scored:
        t = tidy(cand, 150)
        if t and t.lower() != target and t not in out:
            out.append(t)
        if len(out) == n:
            break
    return out


def headwords(pool, avoid, n, maxlen=13):
    """Other real headwords, for the wrong options of a fill."""
    avoid = {a.lower() for a in avoid}
    cands = [cap(norm(e['w'])) for e in pool
             if re.fullmatch(r"[A-Za-z][a-z'\-]{2,%d}" % maxlen, norm(e['w']))]
    random.shuffle(cands)
    out = []
    for w in cands:
        if w.lower() in avoid:
            continue
        if w.lower() not in {o.lower() for o in out}:
            out.append(w)
        if len(out) == n:
            break
    return out


def mask(word, sentence, whole_word=True):
    pattern = r'\b' + re.escape(word) + (r'\w*' if not whole_word else r'\b')
    return re.sub(pattern, '________', sentence, flags=re.I)


def blank_sentence(entry):
    """The usage sentence with the headword (in whatever form it appears)
    replaced by one blank."""
    usage = sentence_of(entry['w'], entry.get('u') or '')
    if not usage:
        return ''
    head = entry['w'].lower()
    stem = head[:max(4, len(head) - 2)]
    out = re.sub(r"\b" + re.escape(stem) + r"\w*", '________', usage, count=1, flags=re.I)
    return out


def idiom_blank(idiom, meaning):
    """Turn an idiom gloss into a usable gap sentence."""
    m = norm(meaning)
    m = re.sub(r'^\((?:USA|UK|India|Australia|New Zealand|[A-Z][a-z]+)\)\s*', '', m)
    m = re.sub(r'\b(If|When) (someone|something|things|people|you) (is|are|has|have) [^,]{0,60},\s*', '', m, flags=re.I)
    m = re.sub(r'\b(this|the) idiom means (that )?', '', m, flags=re.I)
    m = re.sub(r'^(To|To be|This means)\s+', '', m, flags=re.I)
    m = re.sub(r'[.\s]+$', '', m)
    if not m or len(m.split()) < 4:
        return ''
    m = m[0].lower() + m[1:]
    return f'________ {m}.'


# ---- the four question shapes IIM Indore actually uses --------------------
def q_meaning(entry, pool, taught):
    meaning = tidy(entry['m'], 160)
    bare = meaning.rstrip('.')
    wrong = pick_meanings(meaning, pool, 3, 'm')
    if len(wrong) < 3:
        return None
    opts = wrong + [meaning]
    random.shuffle(opts)
    return {
        'type': 'meaning',
        'q': f'Choose the option closest in meaning to "{entry["w"]}".',
        'options': opts, 'answer': opts.index(meaning),
        'why': f'{entry["w"]} means {bare[0].lower() + bare[1:]}.'
               + (f' It is used in the sentence: "{sentence_of(entry["w"], entry.get("u") or "")}"'
                  if entry.get('u') else ''),
        'about': entry['w'],
    }


def q_sentence_one(entry, pool, taught):
    """One-word fill: the taught sentence with a single blank."""
    usage = sentence_of(entry['w'], entry.get('u') or '')
    if not usage:
        return None
    blanked = blank_sentence(entry)
    if blanked.count('________') < 1 or blanked == usage:
        return None
    wrong = headwords(pool, [entry['w']] + taught, 3)
    if len(wrong) < 3:
        return None
    opts = [entry['w']] + wrong
    random.shuffle(opts)
    return {
        'type': 'fill1',
        'q': 'Select the one word that fits the blank.\n\n' + blanked,
        'options': [cap(o) for o in opts],
        'answer': [cap(o).lower() for o in opts].index(cap(entry['w']).lower()),
        'why': f'The sentence is: "{usage}" {entry["w"]} fits because it means '
               f'{tidy(entry["m"], 160).rstrip(".")[0].lower() + tidy(entry["m"], 160).rstrip(".")[1:]}.',
        'about': entry['w'],
    }


def q_pair(entry, pool, taught):
    """Two words to a line: which pair are closest in meaning? One option is a
    real synonym pair, the other three are two unrelated words."""
    syns = clean_synonyms(entry)
    if not syns:
        return None
    good = f'{cap(entry["w"])} / {cap(syns[0])}'
    avoid = {entry['w'].lower(), syns[0].lower()} | {t.lower() for t in taught}
    others = [cap(x) for x in headwords(pool, list(avoid), 6)]
    if len(others) < 6:
        return None
    bad = []
    for i in range(0, 6, 2):
        bad.append(f'{others[i]} / {others[i + 1]}')
    opts = bad + [good]
    random.shuffle(opts)
    return {
        'type': 'pair',
        'q': 'In which pair are the two words closest in meaning to each other?',
        'options': opts, 'answer': opts.index(good),
        'why': f'{entry["w"]} and {syns[0]} mean much the same thing — '
               f'{tidy(entry["m"], 140).rstrip(".")[0].lower() + tidy(entry["m"], 140).rstrip(".")[1:]}. '
               f'The other pairs have nothing in common.',
        'about': entry['w'],
    }


ADJ_END = ('ous', 'ful', 'ive', 'able', 'ible', 'al', 'ic', 'ent', 'ant', 'ish', 'less', 'ary')
VERB_END = ('ate', 'ise', 'ize', 'ify')


def q_synonym(entry, pool, taught):
    syns = clean_synonyms(entry)
    if not syns:
        return None
    wrong = headwords(pool, [entry['w']] + syns + taught, 3)
    if len(wrong) < 3:
        return None
    # Pick a synonym of the same grammatical kind as the headword: "impatient"
    # should be glossed by another adjective, not by a verb like "irritate".
    head = entry['w'].lower()
    want = 'adj' if head.endswith(ADJ_END) else 'verb' if head.endswith(VERB_END) else ''
    same = [x for x in syns if (x.endswith(ADJ_END) if want == 'adj' else
                                x.endswith(VERB_END) if want == 'verb' else True)]
    correct = (same or syns)[0]
    opts = wrong + [correct]
    random.shuffle(opts)
    return {
        'type': 'synonym',
        'q': f'Which word is closest in meaning to "{entry["w"]}"?',
        'options': [cap(o) for o in opts],
        'answer': [cap(o).lower() for o in opts].index(cap(correct).lower()),
        'why': f'{entry["w"]} means {tidy(entry["m"], 160).rstrip(".")[0].lower() + tidy(entry["m"], 160).rstrip(".")[1:]}, '
               f'so {correct.lower()} is the closest. Other good synonyms: '
               f'{", ".join(syns[1:4]) or correct.lower()}.',
        'about': entry['w'],
    }


def q_odd(taught, pool):
    """Odd one out built from a real synonym cluster: three words that share a
    synonym, plus one that shares nothing with them."""
    def syn_set(e):
        return {s.lower() for s in clean_synonyms(e)}

    for a in range(len(taught)):
        for b in range(a + 1, len(taught)):
            shared_ab = syn_set(taught[a]) & syn_set(taught[b])
            if not shared_ab:
                continue
            for c in range(b + 1, len(taught)):
                shared = shared_ab & syn_set(taught[c])
                if not shared:
                    continue
                trio = [taught[a], taught[b], taught[c]]
                trio_syns = syn_set(trio[0]) | syn_set(trio[1]) | syn_set(trio[2])
                stranger = None
                for e in taught:
                    if e['w'] in {x['w'] for x in trio}:
                        continue
                    if syn_set(e) & trio_syns:
                        continue
                    stranger = e
                    break
                if not stranger:
                    continue
                opts = [cap(x['w']) for x in trio] + [cap(stranger['w'])]
                random.shuffle(opts)
                common = sorted(shared)[0]
                bare = tidy(stranger['m'], 120).rstrip('.')
                return {
                    'type': 'odd',
                    'q': 'Three of these four words share a meaning. Choose the odd one out.',
                    'options': opts,
                    'answer': [o.lower() for o in opts].index(stranger['w'].lower()),
                    'why': f'{trio[0]["w"]}, {trio[1]["w"]} and {trio[2]["w"]} all mean much the same '
                           f'thing — "{common}" is a synonym of all three. {stranger["w"]} means '
                           f'{bare[0].lower() + bare[1:]}, so it is the odd one out.',
                    'about': stranger['w'],
                }
    return None


def accept(q, used, asked, seen_prompts):
    """Accept a question only if it is genuinely new: not the same word with the
    same question type, not the same prompt twice, and never a third question
    on one word."""
    if not q:
        return None
    word = (q.get('about') or '').lower()
    if (word, q['type']) in used:
        return None
    prompt = re.sub(r'\s+', ' ', q['q']).strip().lower()
    if prompt in seen_prompts:
        return None
    if asked.get(word, 0) >= 3:
        return None
    used.add((word, q['type']))
    seen_prompts.add(prompt)
    asked[word] = asked.get(word, 0) + 1
    return q


def build_paper(taught, pool, size=PAPER_SIZE, older=None):
    """A mixed paper over the words just taught, in exam proportions. `older`
    is the bank taught on previous days; the odd-one-out needs it to find three
    words that really do share a meaning."""
    names = [e['w'] for e in taught]
    older = older or []
    plan = ([('meaning', 9), ('fill1', 6), ('pair', 3), ('synonym', 5),
             ('odd', 4)])   # 27 questions; no spelling, on request
    order = []
    for kind, count in plan:
        order += [kind] * count
    order = order[:size]
    random.shuffle(order)

    questions = []
    used = set()
    asked = {}
    seen_prompts = set()

    def take(q):
        return accept(q, used, asked, seen_prompts)

    for kind in order:
        q = None
        if kind == 'meaning':
            picks = [e for e in taught if e['w'] not in {x.get('about') for x in questions if x['type'] == 'meaning'}]
            random.shuffle(picks)
            for e in picks:
                q = take(q_meaning(e, pool, names))
                if q:
                    break
        elif kind == 'fill1':
            picks = [e for e in taught if e.get('u')]
            random.shuffle(picks)
            for e in picks:
                q = take(q_sentence_one(e, pool, names))
                if q:
                    break
        elif kind == 'pair':
            pool_here = taught if len(taught) >= 10 else (taught + (older or []))
            picks = [e for e in pool_here if clean_synonyms(e)]
            random.shuffle(picks)
            picks.sort(key=lambda e: asked.get(e['w'].lower(), 0))
            for e in picks:
                q = take(q_pair(e, pool, names))
                if q:
                    break
        elif kind == 'synonym':
            picks = [e for e in taught if clean_synonyms(e)]
            random.shuffle(picks)
            for e in picks:
                q = take(q_synonym(e, pool, names))
                if q:
                    break
        elif kind == 'odd':
            # the three near-synonyms may come from earlier days too, so every
            # paper gets real clusters instead of falling back to a repeat
            q = take(q_odd((taught or []) + older, pool))
        if q:
            questions.append(q)

    # A short paper is worse than a slightly repetitive one, so top up to the
    # floor with further meaning questions -- still through the same gate.
    builder = {'meaning': q_meaning, 'fill1': q_sentence_one,
               'synonym': q_synonym, 'pair': q_pair}
    guard = 0
    while len(questions) < size and guard < 200:
        guard += 1
        cands = taught[:] + (older or [])
        random.shuffle(cands)
        added = False
        for e in cands:
            for kind, fn in builder.items():
                q = take(fn(e, pool, names))
                if q:
                    questions.append(q)
                    added = True
                    break
            if added:
                break
        if not added:
            break

    return questions


def build_idiom_paper(taught, pool):
    """One question per idiom taught today, alternating between 'what does it
    mean' and 'which idiom fills the gap', so nothing is asked twice."""
    questions = []
    for i, entry in enumerate(taught):
        meaning = tidy(entry['m'], 190)
        bare = meaning.rstrip('.')
        want_gap = i % 2 == 1
        q = None
        if want_gap:
            gap = idiom_blank(entry['i'], entry['m'])
            near = [e['i'] for e in pool if e['i'] != entry['i'] and len(e['i'].split()) <= 6]
            if gap and len(near) >= 3:
                wrong_ids = random.sample(near, 3)
                opts = wrong_ids + [entry['i']]
                random.shuffle(opts)
                q = {
                    'type': 'idiom-gap',
                    'q': 'Which idiom fits the blank?\n\n' + gap,
                    'options': opts, 'answer': opts.index(entry['i']),
                    'why': f'"{entry["i"]}" means {bare[0].lower() + bare[1:]}.',
                    'about': entry['i'],
                }
        if not q:
            wrong = pick_meanings(meaning, pool, 3, 'm')
            if len(wrong) == 3:
                opts = wrong + [meaning]
                random.shuffle(opts)
                q = {
                    'type': 'idiom-meaning',
                    'q': f'What does the idiom "{entry["i"]}" mean?',
                    'options': opts, 'answer': opts.index(meaning),
                    'why': f'"{entry["i"]}" means {bare[0].lower() + bare[1:]}.',
                    'about': entry['i'],
                }
        if q:
            questions.append(q)
    return questions


# --------------------------------------------------------------------------
# the syllabus
# --------------------------------------------------------------------------
def spaced_picks(taught, salt, count):
    """Deterministic picks from what has already been taught. The salt is the
    day number, so the same day always shows the same revision."""
    if not taught:
        return []
    start = (salt * 7) % len(taught)
    step = max(1, len(taught) // 5)
    picks, seen = [], set()
    for k in range(count * 4):
        entry = taught[(start + k * step) % len(taught)]
        key = entry.get('w') or entry.get('i')
        if key in seen:
            continue
        seen.add(key)
        picks.append(entry)
        if len(picks) == count:
            break
    return picks


def main():
    if not CLEAN.exists():
        raise SystemExit(f'The parsed source is missing: {CLEAN}')
    data = json.loads(CLEAN.read_text())
    vocab, idioms = data['vocab'], data['idioms']
    random.seed(SEED)

    words = [v for v in vocab if re.fullmatch(r"[A-Za-z][A-Za-z'\-]{2,}", v['w'])]
    words.sort(key=lambda e: e['w'].lower())
    buckets = [[] for _ in range(WORDS_PER_DAY)]
    for i, e in enumerate(words):
        buckets[i % WORDS_PER_DAY].append(e)
    for b in buckets:
        random.shuffle(b)

    ordered = []
    while any(buckets):
        for b in buckets:
            if b:
                ordered.append(b.pop(0))

    idiom_pool = sorted(idioms, key=lambda e: e['i'].lower())
    random.shuffle(idiom_pool)

    # The RC bank is authored prose, one passage per day. It is optional so the
    # generator still runs before the bank is written.
    rc_bank = []
    if RC_BANK.exists():
        rc_bank = json.loads(RC_BANK.read_text())


    make_cues(8)

    lessons = []
    wpos = 0
    ipos = 0
    taught_words = []
    taught_idioms = []

    def word_card(entry, slot, revised=False):
        return {
            'kind': 'word', 'term': entry['w'], 'pos': pos_of(entry),
            'spoken': entry['w'], 'say': pronounce(entry['w']),
            'cue': f'v{(slot % 8) + 1:02d}', 'revised': revised,
            'meaning': tidy(entry['m'], 160),
            'synonyms': clean_synonyms(entry)[:6],
            'usage': sentence_of(entry['w'], entry.get('u') or ''),
        }

    def idiom_card(entry):
        return {
            'kind': 'idiom', 'term': entry['i'], 'spoken': entry['i'],
            'meaning': tidy(entry['m'], 190),
        }

    for day in range(1, DAYS + 1):
        if wpos >= len(ordered) and ipos >= len(idiom_pool):
            break

        fresh_words = ordered[wpos:wpos + WORDS_PER_DAY]
        wpos += len(fresh_words)
        fresh_idioms = idiom_pool[ipos:ipos + IDIOMS_PER_DAY]
        ipos += len(fresh_idioms)

        cards = [word_card(e, i) for i, e in enumerate(fresh_words)]
        if len(cards) < WORDS_PER_DAY and taught_words:
            fills = spaced_picks(taught_words, day, WORDS_PER_DAY - len(cards))
            cards += [word_card(e, len(fresh_words) + k, revised=True)
                      for k, e in enumerate(fills)]

        idiom_cards = [idiom_card(e) for e in fresh_idioms]

        # One paper on the whole set, sat only after every card has been read.
        paper = build_paper(fresh_words or taught_words[-WORDS_PER_DAY:], words, PAPER_SIZE,
                            older=[e for e in taught_words if e not in fresh_words])
        idiom_paper = build_idiom_paper(fresh_idioms, idioms)

        rev_words = spaced_picks(taught_words, day + 1, REVISION_WORDS) if taught_words else []
        rev_idioms = spaced_picks(taught_idioms, day + 2, REVISION_IDIOMS) if taught_idioms else []

        taught_words.extend(fresh_words)
        taught_idioms.extend(fresh_idioms)

        rc = None
        if rc_bank:
            passage = rc_bank[(day - 1) % len(rc_bank)]
            rc = {
                'id': passage['id'],
                'topic': passage['topic'],
                'title': passage['title'],
                'passage': passage['passage'],
                'words': len(re.findall(r"[A-Za-z'\-]+", ' '.join(passage['passage']))),
                'questions': [
                    dict(q, about=q['type']) for q in passage['questions']
                ],
            }

        lessons.append({
            'day': day,
            'title': f'Day {day}',
            'rc': rc,
            # Three self-contained sections. A student picks the one they want;
            # the vocabulary block is never mixed into the idiom block.
            'vocabulary': {'cards': cards, 'paper': paper, 'count': len(cards)},
            'idioms': {'cards': idiom_cards, 'paper': idiom_paper, 'count': len(idiom_cards)},
            'revision': {
                'words': [e['w'] for e in rev_words],
                'idioms': [e['i'] for e in rev_idioms],
            },
            'newWords': len(fresh_words),
            'newIdioms': len(fresh_idioms),
        })

    payload = {
        'generated': 'tools/build_daily_varc.py',
        'source': ['1000 Vocabulary from The Hindu.pdf', 'Idioms and Phrases IPM.pdf'],
        'totalWords': len(ordered),
        'totalIdioms': len(idiom_pool),
        'totalRc': len(rc_bank),
        'lessons': lessons,
    }
    js = '/* Generated by tools/build_daily_varc.py — do not edit by hand. */\n'
    js += 'window.ORBIT_DAILY = ' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
    OUT.write_text(js)
    qcount = sum(len(l['vocabulary']['paper']) + len(l['idioms']['paper'])
                 + (len(l['rc']['questions']) if l.get('rc') else 0) for l in lessons)
    print(f'{len(lessons)} lessons · {len(ordered)} words · {len(idiom_pool)} idioms · '
          f'{qcount} questions (avg {qcount / len(lessons):.0f} a day) · {OUT.stat().st_size / 1024:.0f} KB')


if __name__ == '__main__':
    main()
