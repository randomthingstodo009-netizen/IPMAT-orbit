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
# --------------------------------------------------------------------------
def filler_words(count, pool, avoid):
    """Other headwords of the same length band, used as the wrong options in a
    fill-the-blank question. Real words read better than scraped fragments."""
    avoid = {a.lower() for a in avoid}
    cands = []
    for e in pool:
        w = norm(e['w'])
        if not re.fullmatch(r"[A-Za-z][a-z'\-]{2,12}", w):
            continue
        if w.lower() in avoid:
            continue
        cands.append(w)
    random.shuffle(cands)
    picked = []
    for w in cands:
        if w.lower() not in {p.lower() for p in picked}:
            picked.append(w)
        if len(picked) == count:
            break
    return picked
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
        # avoid options that share too much wording: they cannot be cleanly wrong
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


def pick_synonyms(word, syns, pool, n=3):
    """Three words that are NOT synonyms of the headword."""
    banned = {word.lower()} | {s.lower() for s in syns}
    banned |= {s.lower().rstrip('sd') for s in syns}
    out = []
    for e in random.sample(pool, min(len(pool), 600)):
        cand = norm(e['w']).lower()
        if len(cand.split()) > 2 or not cand:
            continue
        if cand in banned or any(cand in s or s in cand for s in banned):
            continue
        if cand in out:
            continue
        out.append(cand)
        if len(out) == n:
            break
    return [c.capitalize() for c in out]


def mask(word, sentence):
    return re.sub(r'\b' + re.escape(word) + r'\w*', '________', sentence, flags=re.I)


def build_word_lessons(entry, pool, cue):
    """The teaching screen for one word: what it means, how it sounds, what it
    is doing in a sentence -- then four questions on it."""
    w = entry['w']
    pos = pos_of(entry)
    meaning = tidy(entry['m'], 160)
    bare = meaning.rstrip('.')
    syns = clean_synonyms(entry)
    usage = sentence_of(w, entry['u'])
    pos_label = pos if pos and pos != 'unknown' else ''
    lessons = []

    # 1. meaning
    distractors = pick_meanings(meaning, pool, 3, 'm')
    if len(distractors) == 3:
        opts = distractors + [meaning]
        random.shuffle(opts)
        lessons.append({
            'q': f'What does "{w}"{" (" + pos_label + ")" if pos_label else ""} mean?',
            'options': opts, 'answer': opts.index(meaning),
            'why': f'{w} means {bare[0].lower() + bare[1:]}.'
                   + (f' It is used in the sentence: "{usage}"' if usage else ''),
        })

    # 2. usage: the sentence with the word blanked out
    if usage:
        masked = mask(w, usage)
        if masked != usage:
            others = filler_words(3, pool, [w])
            if len(others) == 3:
                opts = [w] + others
                random.shuffle(opts)
                lessons.append({
                    'q': 'Which word completes this sentence?\n\n' + masked,
                    'options': opts,
                    'answer': [o.lower() for o in opts].index(w.lower()),
                    'why': f'The sentence is: "{usage}" The word {w} fits because it means '
                           f'{bare[0].lower() + bare[1:]}.',
                })

    # 3. synonym
    if syns:
        distractors = pick_synonyms(w, syns, pool, 3)
        if len(distractors) == 3:
            correct = syns[0].capitalize()
            opts = distractors + [correct]
            random.shuffle(opts)
            lessons.append({
                'q': f'Which word is closest in meaning to "{w}"?',
                'options': opts, 'answer': opts.index(correct),
                'why': f'{w} means {bare[0].lower() + bare[1:]}, so {correct.lower()} is the closest. '
                       f'Other good synonyms: {", ".join(syns[1:4]) or correct.lower()}.',
                'synonyms': syns[:6],
            })

    # 4. spelling, said aloud by the app
    lessons.append({
        'q': 'Spell the word you hear. Press play as many times as you like.',
        'spoken': w,
        'cue': f'v{cue:02d}',
        'say': pronounce(w),
        'answerText': w,
        'why': f'{w} is spelt {"-".join(w.upper())}'
               + (f' and is pronounced roughly {pronounce(w)}.' if pronounce(w) else '.'),
    })
    return lessons


def build_idiom_lessons(entry, pool, idx):
    idiom, meaning = entry['i'], tidy(entry['m'], 190)
    lessons = []
    distractors = pick_meanings(meaning, pool, 3, 'm')
    if len(distractors) == 3:
        opts = distractors + [meaning]
        random.shuffle(opts)
        lessons.append({
            'q': f'What does the idiom "{idiom}" mean?',
            'options': opts, 'answer': opts.index(meaning),
            'why': f'"{idiom}" means {meaning.rstrip(".")[0].lower() + meaning.rstrip(".")[1:]}.',
        })
    # second question: same idiom, asked from the other direction
    idioms_near = [e for e in pool if e['i'] != idiom and len(e['i'].split()) <= 6]
    if len(idioms_near) >= 3:
        wrong = []
        for e in random.sample(idioms_near, min(len(idioms_near), 400)):
            if len(wrong) == 3:
                break
            if e['i'] not in wrong:
                wrong.append(e['i'])
        if len(wrong) == 3:
            opts = wrong + [idiom]
            random.shuffle(opts)
            lessons.append({
                'q': 'Which idiom carries this meaning?\n\n"' + meaning + '"',
                'options': opts, 'answer': opts.index(idiom),
                'why': f'"{idiom}" is the idiom for that meaning: {meaning.rstrip(".")[0].lower() + meaning.rstrip(".")[1:]}.',
            })
    return lessons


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

    # A stable shuffle, then deal one word per alphabetical bucket each lesson.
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

    make_cues(8)

    lessons = []
    wpos = 0
    ipos = 0
    taught_words = []
    taught_idioms = []

    def word_item(entry, slot, revision=False):
        return {
            'kind': 'word', 'term': entry['w'], 'pos': pos_of(entry),
            'spoken': entry['w'], 'say': pronounce(entry['w']),
            'cue': f'v{(slot % 8) + 1:02d}', 'revised': revision,
            'meaning': tidy(entry['m'], 160),
            'synonyms': clean_synonyms(entry)[:6],
            'usage': sentence_of(entry['w'], entry['u']),
            'questions': build_word_lessons(entry, words, (slot % 8) + 1),
        }

    def idiom_item(entry):
        return {
            'kind': 'idiom', 'term': entry['i'], 'spoken': entry['i'],
            'meaning': tidy(entry['m'], 190),
            'questions': build_idiom_lessons(entry, idioms, 0),
        }

    def revision_item(entry, slot, is_idiom):
        if is_idiom:
            return {
                'kind': 'idiom', 'term': entry['i'], 'spoken': entry['i'],
                'meaning': tidy(entry['m'], 190),
                'questions': build_idiom_lessons(entry, idioms, 0)[:1],
            }
        return {
            'kind': 'word', 'term': entry['w'], 'spoken': entry['w'],
            'say': pronounce(entry['w']), 'cue': f'v{(slot % 8) + 1:02d}',
            'meaning': tidy(entry['m'], 160),
            'questions': build_word_lessons(entry, words, (slot % 8) + 1)[:2],
        }

    for day in range(1, DAYS + 1):
        if wpos >= len(ordered) and ipos >= len(idiom_pool):
            break

        fresh_words = ordered[wpos:wpos + WORDS_PER_DAY]
        wpos += len(fresh_words)
        fresh_idioms = idiom_pool[ipos:ipos + IDIOMS_PER_DAY]
        ipos += len(fresh_idioms)

        word_items = [word_item(e, i) for i, e in enumerate(fresh_words)]

        # The word bank runs out around day 42. From then on the word half of
        # the day becomes spaced revision of words already taught -- which is
        # what a student needs by then -- while new idioms keep arriving.
        if len(word_items) < WORDS_PER_DAY and taught_words:
            fills = spaced_picks(taught_words, day, WORDS_PER_DAY - len(word_items))
            word_items += [word_item(e, len(fresh_words) + k, revision=True)
                           for k, e in enumerate(fills)]

        idiom_items = [idiom_item(e) for e in fresh_idioms]

        rev_words = spaced_picks(taught_words, day + 1, REVISION_WORDS) if taught_words else []
        rev_idioms = spaced_picks(taught_idioms, day + 2, REVISION_IDIOMS) if taught_idioms else []
        revision = [revision_item(e, day + k, False) for k, e in enumerate(rev_words)]
        revision += [revision_item(e, day + k, True) for k, e in enumerate(rev_idioms)]

        taught_words.extend(fresh_words)
        taught_idioms.extend(fresh_idioms)

        # Any word item without a cue (an older data path, or a copy) gets one
        # here, so the probe's invariant holds for the whole file.
        for k, item in enumerate(word_items + revision):
            if item['kind'] == 'word' and not item.get('cue'):
                item['cue'] = f'v{(k % 8) + 1:02d}'

        lessons.append({
            'day': day,
            'title': f'Day {day}',
            'words': word_items,
            'idioms': idiom_items,
            'revision': revision,
            'newWords': len(fresh_words),
            'newIdioms': len(fresh_idioms),
        })

    payload = {
        'generated': 'tools/build_daily_varc.py',
        'source': ['1000 Vocabulary from The Hindu.pdf', 'Idioms and Phrases IPM.pdf'],
        'totalWords': len(ordered),
        'totalIdioms': len(idiom_pool),
        'lessons': lessons,
    }
    js = '/* Generated by tools/build_daily_varc.py — do not edit by hand. */\n'
    js += 'window.ORBIT_DAILY = ' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
    OUT.write_text(js)
    qcount = sum(len(it['questions']) for l in lessons for it in l['words'] + l['idioms'] + l['revision'])
    print(f'{len(lessons)} lessons · {len(ordered)} words · {len(idiom_pool)} idioms · '
          f'{qcount} questions · {OUT.stat().st_size / 1024:.0f} KB')


if __name__ == '__main__':
    main()
