#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Measure the IPMAT Indore previous-year papers, and hold the sectionals to them.

Everything here is computed from `indore-py-2019` … `indore-py-2026` in
src/mock-data.js. **Indore only**: no Rohtak, JIPMAT, IIM-B or IIM-K paper
contributes to a single figure, because those exams set different papers and
averaging them together would describe no exam at all.

Why it exists
-------------
`tools/sectional_qa_indore.py` says "Indore standard" and, until this file, meant
it as a claim rather than a measurement. Its docstring said arithmetic carries
the most weight; measured against the real papers, arithmetic is the *smallest*
of the five subjects (14%) while modern maths and algebra are 60% between them.
It also sat at a median rigor of 5.0 against the real 8.0, with a hard share of
6% against 24%. None of that was visible to any gate, because the only gate that
measured difficulty (`rohtak_standard.py`) looked at the Rohtak mocks.

What it does
------------
* prints the analysis and writes docs/indore-pyq-analysis.md;
* with --check, fails if the six sectional QA papers drift outside the bands the
  real papers set: share per subject, median rigor, and hard share.

Bands are two-sided and generous. The point is to catch the drift an authored
mock actually exhibits -- arithmetic creeping up, difficulty creeping down --
not to demand that a 30-question paper reproduce a 225-question pooled mix to
the point.

Run from the repo root:  python3 tools/indore_pyq_analysis.py [--check]
"""

from __future__ import annotations

import collections
import json
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib
RS = importlib.import_module('rohtak_standard')

ROOT = Path(__file__).resolve().parent.parent
P='window.ORBIT_MOCK_DATA = '
s=(ROOT/'src'/'mock-data.js').read_text(encoding='utf-8')
db=json.loads(s[len(P): s.rindex('}')+1]); bank=db['bank']

SUB={'data interpretation':'Modern Maths','statistics':'Modern Maths','probability':'Modern Maths',
'permutation & combination':'Modern Maths','permutations and combinations':'Modern Maths',
'sets':'Modern Maths','sets and counting':'Modern Maths','sets (venn diagrams)':'Modern Maths',
'sets (inclusion-exclusion)':'Modern Maths','binomial theorem':'Modern Maths',
'games & tournaments':'Modern Maths','tournaments':'Modern Maths','logical reasoning':'Modern Maths',
'logarithms':'Algebra','functions':'Algebra','quadratic equations':'Algebra','polynomials':'Algebra',
'inequalities':'Algebra','matrices & determinants':'Algebra','matrices':'Algebra',
# The 2026 paper labels this item "Matrices and determinants" -- the same
# topic as the line above with a lowercase 'and' instead of an ampersand.
# Missing it left one real short answer mapped to no subject at all, which
# quietly shrank the SA block's denominator from 75 to 74 and inflated every
# remaining share; see the note in docs/indore-pyq-analysis.md.
'matrices and determinants':'Algebra',
'sequences & series':'Algebra','progressions':'Algebra','rational functions':'Algebra',
'modulus':'Algebra','linear equations':'Algebra','algebra':'Algebra',
'functions and graphs':'Algebra','inequalities and modulus':'Algebra',
'progressions (infinite gp)':'Algebra',
'number system':'Number System','number theory':'Number System',
'coordinate geometry':'Geometry','straight lines':'Geometry','geometry':'Geometry',
'geometry (circles)':'Geometry','mensuration':'Geometry','trigonometry':'Geometry',
'heights & distances':'Geometry',
'ratio & proportion':'Arithmetic','averages':'Arithmetic','profit & loss':'Arithmetic',
'speed time & distance':'Arithmetic','time & work':'Arithmetic','percentages':'Arithmetic',
'simple & compound interest':'Arithmetic','compound interest':'Arithmetic',
'ratio and proportion':'Arithmetic','time, speed and distance':'Arithmetic',
'profit and loss':'Arithmetic','time and work':'Arithmetic'}
# The real papers label at topic level ("logarithms") while our own items already
# carry the family name ("Algebra"). Both have to fold to the same five buckets,
# so the family names are identity mappings here -- otherwise a sectional shows
# up as 0% arithmetic purely because it was labelled the way we wanted it.
FAMILY_NAMES={'arithmetic':'Arithmetic','number system':'Number System',
 'algebra':'Algebra','geometry':'Geometry','modern maths':'Modern Maths',
 'modern math':'Modern Maths'}
# The bank files labels three ways and all three have to fold to one subject:
#   "Logarithms"                          -- how the real papers name a topic
#   "Algebra - Logarithms"                -- family, dash, subtopic
#   "Logical Reasoning - Arrangement"     -- a group, not a subject
# Missing any of them does not merely lose a question, it silently shrinks the
# denominator and makes the remaining shares look larger than they are, which is
# how the four full mocks first measured at 42% unmapped.
SUB.update({
 'permutations & combinations':'Modern Maths','permutation and combination':'Modern Maths',
 'set theory':'Modern Maths','data sufficiency':'Modern Maths','odd one out':'Modern Maths',
 'logical reasoning - arrangement':'Modern Maths','logical reasoning - series':'Modern Maths',
 'logical reasoning - analogy':'Modern Maths','logical reasoning - syllogism':'Modern Maths',
 'averages':'Arithmetic','average':'Arithmetic','profit & loss':'Arithmetic',
 'profit and loss':'Arithmetic','simple interest':'Arithmetic','compound interest':'Arithmetic',
 'time & work':'Arithmetic','time and work':'Arithmetic','speed, time & distance':'Arithmetic',
 'mixtures & alligations':'Arithmetic','ratio, proportion & variation':'Arithmetic',
 'linear equations':'Algebra','quadratics & polynomials':'Algebra','quadratic equations':'Algebra',
 'logarithms':'Algebra','functions & graphs':'Algebra','maxima & minima':'Algebra',
 'triangles & similarity':'Geometry','circles & tangency':'Geometry','2d mensuration':'Geometry',
 '3d mensuration':'Geometry','straight lines':'Geometry','circles':'Geometry',
})
def canon(t):
    k=re.sub(r'\s+',' ',(t or '').strip().lower())
    k=k.replace('\u2014','-').replace('\u2013','-')
    if k in FAMILY_NAMES: return FAMILY_NAMES[k]
    if k in SUB: return SUB[k]
    # "Algebra - Logarithms" / "Geometry - Circles & Tangency": the head before
    # the dash is the family the bank itself uses.
    head=re.split(r'\s+-\s+|\s*-\s*', k)[0].strip()
    if head in FAMILY_NAMES: return FAMILY_NAMES[head]
    if head in SUB: return SUB[head]
    return SUB.get(k,'UNMAPPED')

# --------------------------------------------------------------------------- #
# VARC: a second canon, because the verbal labels are not the quant ones
# --------------------------------------------------------------------------- #
# `canon()` folds a QA topic into one of five maths families. The VARC section has
# a different vocabulary entirely -- "Vocabulary in Context", "Para Jumbles",
# "Conversation Analysis" -- and NONE of those labels exists in `SUB`, so `canon()`
# returned UNMAPPED for every VARC item in the bank.
#
# That mattered twice over. The document table that was supposed to show the
# verbal composition printed 0% for every real paper and 0% for ours, because a
# counter of UNMAPPED is not a measurement; and the `--check` gate then declared
# VARC fine on the strength of a comparison in which both sides were zero. A
# vacuous check reports success, which is worse than having no check, because it
# is quoted as evidence. This canon exists so that cannot happen again, and
# `varc_canon()` raises on an unmapped label rather than folding it silently into
# a bucket nobody reads.
#
# The six buckets are the ones the papers actually set, and the split follows the
# bank's own labels rather than a tidier taxonomy: "Idioms & Phrases" and
# "Phrasal Verbs" are one device, "Sentence Correction" and "Error Correction" are
# another, and "Word Usage" is vocabulary in context by another name -- the real
# papers use both names in the same year, so treating them as different topics
# would split one device's share in half and hide it.
VARC_FAMILIES = ('Reading Comprehension', 'Vocabulary in Context', 'Idioms & Phrases',
                 'Para Jumbles', 'Sentence Correction', 'Completion',
                 'Grammar & Structure', 'Conversation Analysis')

VARC_SUB = {
    'reading comprehension': 'Reading Comprehension',
    'vocabulary in context': 'Vocabulary in Context',
    'word usage': 'Vocabulary in Context',
    'vocabulary': 'Vocabulary in Context',
    'confusing words': 'Vocabulary in Context',
    'synonym': 'Vocabulary in Context',
    'antonym': 'Vocabulary in Context',
    'one word substitution': 'Vocabulary in Context',
    'spelling': 'Vocabulary in Context',
    'idioms': 'Idioms & Phrases',
    'idioms & phrases': 'Idioms & Phrases',
    'idioms & phrasal verbs': 'Idioms & Phrases',
    'phrasal verbs': 'Idioms & Phrases',
    'phrases': 'Idioms & Phrases',
    'vocabulary & idioms': 'Idioms & Phrases',
    'para jumbles': 'Para Jumbles',
    'para-jumbles': 'Para Jumbles',
    'parajumbles': 'Para Jumbles',
    'para-jumbles & critical reasoning': 'Para Jumbles',
    'sentence correction': 'Sentence Correction',
    'error correction': 'Sentence Correction',
    'error spotting': 'Sentence Correction',
    'grammatical error': 'Sentence Correction',
    'sentence completion': 'Completion',
    'paragraph completion': 'Completion',
    'paragraph cloze': 'Completion',
    'paragraph summary': 'Completion',
    'conversation analysis': 'Conversation Analysis',
    'grammar': 'Grammar & Structure',
    'grammar & usage': 'Grammar & Structure',
    'parts of speech': 'Grammar & Structure',
    'active & passive': 'Grammar & Structure',
    'active & passive voice': 'Grammar & Structure',
    'direct & indirect': 'Grammar & Structure',
    'direct & indirect speech': 'Grammar & Structure',
    'subject verb agreement': 'Grammar & Structure',
    'tenses': 'Grammar & Structure',
    'punctuation': 'Grammar & Structure',
    'punctuations': 'Grammar & Structure',
    'figures of speech': 'Grammar & Structure',
    'verbal ability': 'Grammar & Structure',
    'critical reasoning': 'Grammar & Structure',
}

# The three buckets the guidance is stated in. Kept explicit because the gate
# below is written against these and a rename must not silently widen it.
VARC_VOCAB = ('Vocabulary in Context', 'Idioms & Phrases')
VARC_READING = ('Reading Comprehension',)


def varc_canon(t):
    """A VARC topic label as one of VARC_FAMILIES. Raises on anything unknown."""
    k = re.sub(r'\s+', ' ', (t or '').strip().lower()).replace('\u2014', '-').replace('\u2013', '-')
    if k in VARC_SUB:
        return VARC_SUB[k]
    # The papers capitalise inconsistently ("Sentence completion" and "Sentence
    # Completion" both appear, in the same paper), which the lowercasing above
    # already folds; a trailing qualifier is the only other shape in the bank.
    head = re.split(r'\s+-\s+|\s*-\s*', k)[0].strip()
    if head in VARC_SUB:
        return VARC_SUB[head]
    raise KeyError(f"VARC topic label not mapped: {t!r}. Add it to VARC_SUB rather "
                   f"than letting it fall into a bucket nothing reads.")


def varc_mix(ids, source=None):
    """Counts by VARC family for a set of question ids, and the vocabulary and
    reading shares the guidance is stated in."""
    source = source if source is not None else bank
    c = collections.Counter(varc_canon(source[q]['topic']) for q in ids)
    n = sum(c.values())
    return dict(n=n, fam=c,
                vocab=sum(c[k] for k in VARC_VOCAB) / n,
                reading=sum(c[k] for k in VARC_READING) / n)


TARGET_YEARS = ('2022', '2023', '2024', '2025', '2026')
SHARE_TOLERANCE = 0.12      # absolute percentage points

ind=sorted([p for p in db['papers'] if p['id'].startswith('indore-py-')],key=lambda p:p['id'])
def ids_of(p,prefix='qa'):
    return [q for sec in p['sections'] if sec['key'].startswith(prefix)
            for q in sec['questionIds'] if q in bank]

rows=[]
for p in ind:
    qa=ids_of(p,'qa'); va=ids_of(p,'varc')
    rig=[RS.rigor(bank[q],'qa') for q in qa]
    hard=sum(1 for q in qa if RS.is_hard(RS.hardness_label(bank[q],'qa')))
    wl=[len((bank[q].get('prompt') or '').split()) for q in qa]
    fam=collections.Counter(canon(bank[q]['topic']) for q in qa)
    rows.append(dict(id=p['id'],year=p['id'][-4:],n=len(qa),nsa=len(ids_of(p,'qa-sa')),
        nmcq=len(ids_of(p,'qa-mcq')),va=len(va),rig=statistics.median(rig),
        hard=hard,hp=hard/len(qa),words=statistics.median(wl),fam=fam))

recent=[r for r in rows if r['year']>='2022']
def pooled(rs):
    c=collections.Counter()
    for r in rs: c.update(r['fam'])
    return c
pool=pooled(recent); tot=sum(pool.values())
order=['Arithmetic','Number System','Algebra','Geometry','Modern Maths']

sec=[q for q in bank if q.startswith('sec-qa-m')]
secfam=collections.Counter(canon(bank[q]['topic']) for q in sec)
sectot=len(sec)
secrig=statistics.median(RS.rigor(bank[q],'qa') for q in sec)
sechard=sum(1 for q in sec if RS.is_hard(RS.hardness_label(bank[q],'qa')))
realrig=statistics.median(RS.rigor(bank[q],'qa') for r in recent for q in ids_of(next(p for p in ind if p['id']==r['id']),'qa'))
realhard=sum(1 for r in recent for q in ids_of(next(p for p in ind if p['id']==r['id']),'qa') if RS.is_hard(RS.hardness_label(bank[q],'qa')))
realn=sum(r['n'] for r in recent)

L=[]
w=L.append
w("# IPMAT Indore — previous-year paper analysis, 2019 to 2026\n")
w("Every number here is computed from the eight Indore previous-year papers held in")
w("`src/mock-data.js` (`indore-py-2019` … `indore-py-2026`), **Indore only** — no Rohtak,")
w("JIPMAT, IIM-B or IIM-K paper contributes to any figure. Reproduce with")
w("`python3 tools/indore_pyq_analysis.py`.\n")
w("## 1. Paper shape, year by year\n")
w("| Paper | Questions | QA (SA) | QA (MCQ) | VARC | Minutes |")
w("|---|---|---|---|---|---|")
for r,p in zip(rows,ind):
    w(f"| {r['id']} | {p.get('questionCount')} | {r['nsa']} | {r['nmcq']} | {r['va']} | {p.get('durationMin')} |")
w("")
w("Two regimes, and they are not interchangeable. 2019 set 100 questions in 120")
w("minutes; 2020 and 2021 set 60 in 90; **2022 onwards has been stable at 90 in 120**")
w("— 15 short answers, 30 MCQs, 45 VARC. A mock built to the 2019 shape is not a")
w("rehearsal for the paper a candidate will sit.\n")
w("Marking is uniform across all eight: **+4 correct, −1 wrong on MCQ, 0 negative on")
w("short answer** (`DATA.patterns.indore`).\n")
w("## 2. Where the marks actually are — question counts by subject\n")
w("Pooled over the five papers in the current shape (2022-2026, %d QA questions).\n"%tot)
w("| Subject | 2022-2026 | Share | 2019-2026 | Share |")
w("|---|---|---|---|---|")
allpool=pooled(rows); alltot=sum(allpool.values())
for k in order:
    w(f"| {k} | {pool[k]} | {pool[k]/tot:.1%} | {allpool[k]} | {allpool[k]/alltot:.1%} |")
w("")
w("**This is the finding that contradicts what the sectional generator assumed.** That")
w('docstring says "arithmetic carries the most weight … then number system, then')
w('algebra, then modern maths and geometry". Measured, arithmetic is the *smallest* of')
w("the five, at %.0f%%, and modern maths and algebra together are %.0f%% of the QA section."%
  (pool['Arithmetic']/tot*100,(pool['Modern Maths']+pool['Algebra'])/tot*100))
w("The real paper is an algebra-and-counting paper that happens to contain some")
w("arithmetic, not an arithmetic paper.\n")
w("## 3. The same mix, at the level the paper actually labels topics\n")
w("The table above folds labels into five bank families. What the papers themselves")
w("name, pooled 2019-2026:\n")
w("| Topic as labelled | Count | Share |")
w("|---|---|---|")
# Case differs between papers ("data interpretation" in 2019, "Data
# Interpretation" later), so the same device would otherwise appear twice and
# halve its own share.
DISPLAY={}
fine=collections.Counter()
for p in ind:
    for q in ids_of(p,'qa'):
        raw=bank[q]['topic'].strip()
        key=raw.lower()
        DISPLAY.setdefault(key, raw)
        fine[key]+=1
ft=sum(fine.values())
for k,v in fine.most_common(14):
    w(f"| {DISPLAY[k]} | {v} | {v/ft:.1%} |")
w("")
top_key, top_n = fine.most_common(1)[0]
w("Data interpretation is the single largest labelled topic at {:.0f}%, and it is the".format(
  fine.get('data interpretation',0)/ft*100))
w("only one above {:.0f}%; logarithms, coordinate geometry and geometry each hold about".format(
  top_n/ft*100))
w("6%. No single device can carry a paper.\n")
w("## 4. How hard the real questions are\n")
w("`rigor()` counts rate/change terms, distinct quantities and separate conditions —")
w("it does not count the length of the worked solution, which would measure the")
w("author rather than the question. `hard` is the same threshold `rohtak_standard.py`")
w("audits the full mocks with.\n")
w("| Paper | QA questions | Median rigor | Hard | Hard share | Median words |")
w("|---|---|---|---|---|---|")
for r in rows:
    w(f"| {r['id']} | {r['n']} | {r['rig']:.1f} | {r['hard']} | {r['hp']:.0%} | {r['words']:.0f} |")
w("")
w("Difficulty has **risen sharply since 2023**. Median rigor sat at 6.0-7.0 through")
w("2022 and has been 8.0 for each of 2024, 2025 and 2026; the hard share went from 9%")
w("(2022) to 31-36% (2024-2026). A mock calibrated to the 2019-2021 papers would be")
w("about a third as hard at the top end as the paper candidates now sit.\n")
w("Pooled 2022-2026: **median rigor %.1f, hard share %.0f%% of %d questions**."%
  (realrig, realhard/realn*100, realn))
w("\n## 5. Where our QA sectionals stand against that\n")
w("| Measure | Real 2022-2026 | Our sectionals | Verdict |")
w("|---|---|---|---|")
for k in order:
    w(f"| {k} share | {pool[k]/tot:.0%} | {secfam[k]/sectot:.0%} | {'short' if secfam[k]/sectot < pool[k]/tot - 0.05 else ('over' if secfam[k]/sectot > pool[k]/tot + 0.05 else 'close')} |")
w(f"| Median rigor | {realrig:.1f} | {secrig:.1f} | {'below' if secrig < realrig else 'at or above'} |")
w(f"| Hard share | {realhard/realn:.1%} | {sechard/sectot:.1%} | {'below' if sechard/sectot < realhard/realn else 'at or above'} |")
w("\nEach QA sectional is also checked on its own: its median rigor must be at "
  "least the real MCQ median, and its hard share must exceed the recent real MCQ "
  "block by about four percentage points, allowing half an item for rounding. "
  "The drawn caselet is excluded from this text-based difficulty comparison and "
  "remains separately checked against its table.")
w("")
# The prose is COMPUTED from the same numbers as the table above, because it was
# hardcoded and went stale the moment the sectionals were rebuilt: after the
# re-authoring the table read "at or above" in all seven rows while the three
# paragraphs under it still said the papers were too easy and too arithmetic --
# a document contradicting itself in the same section that publishes the evidence.
# Only the verdicts are fixed here; every figure in the sentences is measured.
_gaps = []
if realrig - secrig > 0.5 or (realhard/realn - sechard/sectot) > 0.02:
    _gaps.append(("Difficulty",
        "the sectionals sit at median rigor %.1f against the real %.1f, and a hard "
        "share of %.0f%% against %.0f%%. Right shape, too easy to be a rehearsal."
        % (secrig, realrig, sechard/sectot*100, realhard/realn*100)))
if abs(secfam['Modern Maths']/sectot - pool['Modern Maths']/tot) > SHARE_TOLERANCE:
    _gaps.append(("Modern maths",
        "%.0f%% of the sectionals against %.0f%% of the real paper, and modern maths "
        "is the plurality subject in every recent paper."
        % (secfam['Modern Maths']/sectot*100, pool['Modern Maths']/tot*100)))
if abs(secfam['Arithmetic']/sectot - pool['Arithmetic']/tot) > SHARE_TOLERANCE:
    _gaps.append(("Arithmetic",
        "%.0f%% of the sectionals against %.0f%% of the real paper. It is the easiest "
        "of the five to write and the least rewarded by the real paper, which is "
        "exactly the direction an authored mock drifts when nothing measures it."
        % (secfam['Arithmetic']/sectot*100, pool['Arithmetic']/tot*100)))
if _gaps:
    w("Gaps that are still open, in order of size:\n")
    for _i, (_name, _text) in enumerate(_gaps, 1):
        w("%d. **%s.** %s" % (_i, _name, _text))
    w("")
else:
    w("No gap is open: every subject share is inside \u00b1%.0f%% of the real mix and the" % (SHARE_TOLERANCE*100))
    w("difficulty remains within the stated tolerances of the real papers. The hard-share")
    w("verdict above uses unrounded figures; `--check` fails if a figure moves out of band --")
    w("so the table, this paragraph and the gate are one statement, not three.\n")
w("The papers are built to these figures rather than edited towards them. "
  "`tools/indore_mix.py`")
w("allocates each of the six across the measured rigor histogram and writes "
  "`tools/sectional_qa_indore.json`;")
w("`tools/indore_modern.py` supplies the modern-maths items the old papers were "
  "short of; and a")
w("reproducibility gate in verify.yml fails if the committed payload stops "
  "matching the builder.\n")
# --------------------------------------------------------------------------- #
# The VARC section, measured the same way
# --------------------------------------------------------------------------- #
# This section did not exist. The document covered the QA half of the paper in
# five tables and never once showed the verbal half, in a paper where the verbal
# half is 45 of 90 questions. A candidate reading it would have concluded, wrongly,
# that nothing was known about VARC.
w("## 6. The VARC section, year by year\n")
w("Counted with `varc_canon()`. A topic label that is not in `VARC_SUB` raises")
w("rather than folding into an unmapped bucket, because the first version of this")
w("measurement used the QA canon -- in which no verbal label exists -- and printed")
w("0% for every paper and every mock. Both sides of that comparison were zero, so")
w("it reported agreement.\n")
w("| Paper | VARC questions | Vocabulary | Reading | Jumbles | Grammar |")
w("|---|---|---|---|---|---|")
_vs = {}
for p_ in ind:
    _ids = ids_of(p_, 'varc')
    _vm = varc_mix(_ids)
    _vs[p_['id']] = _vm
    _v = _vm['fam']
    w(f"| {p_['id']} | {_vm['n']} | {_vm['vocab']:.0%} | "
      f"{_v.get('Reading Comprehension', 0)} | {_v.get('Para Jumbles', 0)} | "
      f"{_v.get('Grammar & Structure', 0)} |")
w("")
w("**The verbal section changed shape in 2025.** Through 2024 the papers put")
w("40-60% of VARC on vocabulary and idioms; from 2025 it is 13-16%, with the")
w("difference moved into paragraph completion, sentence completion and the")
w("conversation-analysis block. A mock built to the 2019-2024 weighting is not")
w("wrong for 2019-2024, but it is a rehearsal for a paper that is no longer set.")
w("`--check` gates this one-sidedly: a paper may sit anywhere between the newest")
w("and the oldest regime, and may not exceed the oldest.\n")
_target_varc = varc_mix([q for p_ in ind if p_['id'][-4:] in TARGET_YEARS
                         for q in ids_of(p_, 'varc')])
w(f"Pooled 2022-2026: {_target_varc['n']} VARC questions, vocabulary "
  f"{_target_varc['vocab']:.0%}, reading {_target_varc['reading']:.0%}.\n")
w("## 7. What this does *not* establish\n")
w("- Section **durations** in the sectional tab (30 questions, 40 minutes) are ours, not")
w("  copied from a real section; Indore does not publish per-section timing.")
w("- The eight papers are the ones held in this repository. If a paper is added, the")
w("  figures above move and this document should be regenerated, not edited.")
w("- MCQ and short-answer items are pooled. The two sub-sections differ (a short")
w("  answer cannot be guessed), and splitting them further gives 15-30 items a year,")
w("  which is too few to support a share.\n")
DOC=ROOT/'docs'/'indore-pyq-analysis.md'
open(DOC,'w',encoding='utf-8').write('\n'.join(L)+'\n')
print(f"wrote {DOC}")





# --------------------------------------------------------------------------- #
# --check: hold the sectional QA papers to what the real papers measure
# --------------------------------------------------------------------------- #
#
# Target is the pooled 2022-2026 shape, because 2022 is the first year of the
# 90/120 pattern and a candidate now sits that pattern, not the 2019 one.
#
# The tolerance is deliberately wide. A 30-question paper cannot reproduce a
# 225-question pooled mix exactly, and demanding it would make the paper
# unwritable rather than better. What these bands catch is the drift an authored
# mock actually exhibits: arithmetic creeping above a third of the paper because
# it is the easiest to write, and difficulty creeping down because hard items
# take longer to author. Both were true of these six papers.
# How far a VARC sectional may exceed the real papers' vocabulary share. This is
# one-sided, and deliberately so: the regime shift is real (the 2019-2024 papers
# put 40-60% of the VARC section on vocabulary, the 2025-2026 papers put 13-16%,
# because what was one word-and-idiom block is now mostly paragraph completion and
# conversation analysis). A mock may follow either regime, but it may not carry
# more vocabulary than the OLDEST regime did, because that is not calibration to
# any paper that exists -- it is a drill wearing a paper's shape. The upper figure
# is the 2022-2024 mean of 44% rounded to the tolerance.
VARC_VOCAB_TOLERANCE = 0.20
RIGOR_FLOOR = 7.0           # real pooled median is 8.0
HARD_FLOOR = 0.15           # real pooled hard share is 24%
QA_SECTIONAL_HARD_MARGIN = 0.04  # each MCQ sectional should be modestly tougher than real


varc_bank = {}


def _surface_ids():
    """Every Indore surface in the app, as (name, [question ids], section key).

    The `--check` below used to measure only the six QA sectionals. The user's
    question was whether every Indore paper we author holds the real paper's mix,
    so every surface is measured: the six SA sectionals, the four full mocks, and
    the VARC sectionals. A surface that is short of the real mix is named, not
    averaged away into a pooled figure that hides it.
    """
    out = []
    out.append(("six QA sectionals (sec-qa-mock-01..06)", sec, "qa"))
    # Each of the six on its own, as well as pooled. The pooled line is what the
    # subject-mix gate below reads, and a pooled figure cannot fail for a reason
    # any single paper is responsible for: five papers can sit under the real
    # hard share while the sixth carries the average over the line.
    # `sec-qa-m10-q07` and `sec-qa-m1-q01` both begin with "m1"; slicing the
    # paper number to two characters therefore folded paper 10 into paper 1 and
    # reported a surface that is no paper at all. Read the whole number.
    def _paper_key(q):
        return q.split("-")[2]

    for k in sorted({_paper_key(q) for q in sec}, key=lambda x: int(x[1:])):
        ids = [q for q in sec if _paper_key(q) == k]
        out.append((f"QA sectional {k}", ids, "qa"))

    for t in db["topics"]:
        if str(t.get("id", "")).startswith("indore-sa-"):
            ids = [q for s in t.get("sections") or [] for q in s.get("questionIds") or []
                   if q in bank]
            if ids:
                out.append((f"SA sectional {t['id']}", ids, "qa"))

    for p_ in db["papers"]:
        pid = str(p_.get("id", ""))
        if pid.startswith("indore-exam-") and not pid.startswith("indore-py-"):
            ids = [q for s in p_["sections"] if str(s.get("key", "")).startswith("qa")
                   for q in s.get("questionIds") or [] if q in bank]
            if ids:
                out.append((f"full mock {pid}", ids, "qa"))
            # The VARC half of a full mock is 45 of its 90 questions and used to
            # go entirely unmeasured: the surface was registered once, under "qa",
            # so the verbal block was invisible to every check here. A paper can
            # have a perfect QA mix and a verbal section made of nothing but
            # reading comprehension.
            vids = [q for s in p_["sections"] if str(s.get("key", "")).startswith("varc")
                    for q in s.get("questionIds") or [] if q in bank]
            if vids:
                out.append((f"full mock {pid} VARC", vids, "varc"))

    # The VARC sectionals are not in src/mock-data.js: they live in
    # src/varc-sectionals.js, which registers itself onto the same global after
    # the bank has loaded. Reading the bank alone therefore missed every one of
    # them -- the first version of this function silently measured nothing on the
    # VARC surface the user asked for, which is worse than not measuring it.
    # A sectional in src/varc-sectionals.js carries its own question ids. The
    # section may list them either in `sections[].questionIds` or directly as
    # `ids`, and the real shape has to be read rather than assumed -- the first
    # version of this loop read only `sections` and found nothing, silently.
    missing = 0
    for iid, item in _varc_sectionals().items():
        ids = [q for sec_ in item.get("sections") or []
               for q in sec_.get("questionIds") or []]
        if not ids:
            ids = list(item.get("ids") or item.get("questionIds") or [])
        ids = [q for q in ids if q in varc_bank]
        if ids:
            out.append((f"VARC sectional {iid}", ids, "varc"))
        else:
            missing += 1
    assert not missing, (
        f"{missing} VARC sectionals list no question id present in their own bank; "
        f"the surface is not being measured")
    return out


def _varc_sectionals():
    """Every sectional in src/varc-sectionals.js, by id, with its bank.

    Executed, not parsed. The file is a factory that registers its papers onto
    `window.ORBIT_MOCK_DATA` at load time, so the only way to read what it
    actually publishes is to run it the way the browser does. This is the same
    approach `tools/rc_sets_probe.js` takes.
    """
    import shutil
    import subprocess

    node = shutil.which("node")
    assert node, "node is required to read src/varc-sectionals.js"
    script = """
    global.window = {};
    const fs = require('fs'), vm = require('vm');
    const ctx = { window: global.window, console };
    vm.createContext(ctx);
    vm.runInContext(fs.readFileSync('src/mock-data.js', 'utf8'), ctx);
    vm.runInContext(fs.readFileSync('src/varc-sectionals.js', 'utf8'), ctx);
    const D = global.window.ORBIT_MOCK_DATA;
    const out = { papers: {}, bank: {} };
    for (const stream of D.practice || []) {
      for (const group of stream.groups || []) {
        for (const item of group.items || []) {
          if (item.kind === 'sectional' && String(item.id).startsWith('sec-varc')) {
            out.papers[item.id] = item;
          }
        }
      }
    }
    for (const qid of Object.keys(D.bank)) out.bank[qid] = D.bank[qid];
    process.stdout.write(JSON.stringify(out));
    """
    r = subprocess.run([node, "-e", script], cwd=str(ROOT), capture_output=True, text=True)
    assert r.returncode == 0, f"node could not read the VARC sectionals: {r.stderr[-2000:]}"
    blob = json.loads(r.stdout)
    global varc_bank
    varc_bank = blob["bank"]
    return blob["papers"]


def _measure(ids, section):
    """Subject mix (QA only), median rigor and hard share for one surface.

    The data caselet is dropped from every QA surface, on both sides. Its
    numbers live in a drawn table that `rigor()` cannot read, so leaving it in
    compares a table on one side against a paragraph on the other -- and it
    holds down any paper that carries one, which is why full mock 09 measured a
    point under the real papers here while measuring at or above them under
    tools/indore_rigor_gate.py. The caselet is still gated by that file's key
    verifier, which re-derives its keys from the exhibit as printed.
    """
    src = varc_bank if section == "varc" else bank
    if section == "qa":
        ids = [q for q in ids
               if canon(src[q]["topic"]) != "Modern Maths"
               or "data" not in str(src[q]["topic"]).lower()]
    rig = [RS.rigor(src[q], section) for q in ids]
    # Counted off `rig`, not off `ids`. The first version counted `hard` over the
    # unfiltered list while `n` came from the filtered one, so every QA surface
    # that carried a data caselet reported a hard share divided by the wrong
    # denominator -- a fallback measure that made papers look weaker than they
    # were, which is the direction that gets a real defect papered over.
    hard = sum(1 for r in rig if r >= RS.HARD_CUT.get(section, 9))
    fam = collections.Counter(canon(src[q]["topic"]) for q in ids)
    return dict(n=len(ids), rig=statistics.median(rig), hard=hard / len(ids), fam=fam)


def check() -> int:
    # Both sides of the comparison drop the data caselet. The real papers carry
    # one too, and `rigor()` cannot read a drawn table, so leaving it in on the
    # real side while dropping it from ours compared a table against a paragraph
    # -- and made the target look harder than the text it is measured from.
    recent_ids = [q for p in ind if p['id'][-4:] in TARGET_YEARS
                  for q in ids_of(p, 'qa')
                  if "data" not in str(bank[q].get("topic") or "").lower()]
    target = collections.Counter(canon(bank[q]['topic']) for q in recent_ids)
    n_target = sum(target.values())
    target_rig = statistics.median(RS.rigor(bank[q], 'qa') for q in recent_ids)
    target_hard = sum(1 for q in recent_ids
                      if RS.is_hard(RS.hardness_label(bank[q], 'qa'))) / n_target

    # The two QA blocks are not the same paper. Measured across 2022-2026 the
    # real short-answer block runs a median rigor of 8.0 with 23.7% hard items,
    # while the real multiple-choice block runs 7.0 with 19.6%. Holding an SA
    # sectional to the QA section's *pooled* 7.0/21% therefore asks less of it
    # than the real paper does -- the SA block is the harder of the two in the
    # real papers -- and holding an MCQ sectional to the pooled figure asks more.
    # Each sectional is compared to its own block from here.
    def block_ref(key):
        ids = [q for p_ in ind if p_['id'][-4:] in TARGET_YEARS
               for q in ids_of(p_, key)
               if "data" not in str(bank[q].get("topic") or "").lower()]
        assert ids, f"no real {key} items in the target window"
        rigs = [RS.rigor(bank[q], 'qa') for q in ids]
        return dict(n=len(ids),
                    rig=statistics.median(rigs),
                    hard=sum(1 for x in rigs if x >= RS.HARD_CUT['qa']) / len(rigs))

    ref_by_block = {"sa": block_ref("qa-sa"), "mcq": block_ref("qa-mcq")}

    have = collections.Counter(canon(bank[q]['topic']) for q in sec)
    n_have = sum(have.values())
    have_rig = statistics.median(RS.rigor(bank[q], 'qa') for q in sec)
    have_hard = sum(1 for q in sec
                    if RS.is_hard(RS.hardness_label(bank[q], 'qa'))) / n_have

    # The VARC target, measured over the same window and with the same discipline:
    # Indore papers only, `indore-py-2022`..`2026`, no other institute pooled in.
    real_varc_ids = [q for p_ in ind if p_['id'][-4:] in TARGET_YEARS
                     for q in ids_of(p_, 'varc')]
    varc_target = varc_mix(real_varc_ids)
    assert varc_target['n'] >= 200, (
        f"only {varc_target['n']} real VARC questions in the target window; the "
        f"VARC target would be too small to gate anything")

    problems = []
    print(f"real 2022-2026: {n_target} QA questions | "
          f"median rigor {target_rig:.1f} | hard {target_hard:.0%}")
    print(f"                {varc_target['n']} VARC questions | "
          f"vocabulary {varc_target['vocab']:.0%} | reading {varc_target['reading']:.0%}")
    print(f"  real SA block : median {ref_by_block['sa']['rig']:.1f} | "
          f"hard {ref_by_block['sa']['hard']:.0%} (n={ref_by_block['sa']['n']})")
    print(f"  real MCQ block: median {ref_by_block['mcq']['rig']:.1f} | "
          f"hard {ref_by_block['mcq']['hard']:.0%} (n={ref_by_block['mcq']['n']})")
    print(f"our sectionals: {n_have} questions | "
          f"median rigor {have_rig:.1f} | hard {have_hard:.0%}")
    print()
    print(f"{'subject':16s} {'real':>6s} {'ours':>6s} {'drift':>7s}")
    for k in ('Arithmetic', 'Number System', 'Algebra', 'Geometry', 'Modern Maths'):
        a = target[k] / n_target
        b = have[k] / n_have
        drift = b - a
        flag = ""
        if abs(drift) > SHARE_TOLERANCE:
            flag = "  <-- outside the band"
            problems.append(
                f"{k} is {b:.0%} of the sectionals against {a:.0%} of the real "
                f"paper (drift {drift:+.0%}, allowed ±{SHARE_TOLERANCE:.0%})")
        print(f"{k:16s} {a:6.0%} {b:6.0%} {drift:+7.0%}{flag}")

    if have_rig < RIGOR_FLOOR:
        problems.append(
            f"the sectionals' median rigor is {have_rig:.1f}; the real papers "
            f"pool at {target_rig:.1f} and anything under {RIGOR_FLOOR:.1f} is a "
            f"paper that drills rather than rehearses")
    if have_hard < HARD_FLOOR:
        problems.append(
            f"only {have_hard:.0%} of sectional items are hard; the real papers "
            f"run {target_hard:.0%} and the floor is {HARD_FLOOR:.0%}")

    # ---- every other Indore surface, reported and banded ------------------ #
    # The six sectionals are gated on the bands above. The other surfaces are
    # REPORTED here and gated on the difficulty floors only, because a 15-question
    # SA sectional cannot reproduce a five-subject mix (15 items at 8% modern
    # maths is 1.2 questions) and demanding it would trade a real defect for a
    # rounding artefact. What is gated is what is measurable at that size:
    # difficulty, and the share of arithmetic, which is the one subject an
    # authored paper can drift on without noticing.
    print()
    print("Every Indore surface, measured the same way (all Indore, no other institute):")
    print(f"{'surface':42s} {'n':>4s} {'rigor':>6s} {'hard':>5s}  "
          f"{'Arit':>5s} {'Numb':>5s} {'Alge':>5s} {'Geom':>5s} {'Mode':>5s}")
    for name, ids, section in _surface_ids():
        m = _measure(ids, section)

        # ---- print the surface, in the columns that fit it ------------------ #
        if section == "varc":
            vm = varc_mix(ids, varc_bank)
            parts = " ".join(f"{k.split()[0][:5]} {v}" for k, v in vm['fam'].most_common(4))
            print(f"{name:42s} {m['n']:4d} {m['rig']:6.1f} {m['hard']:5.0%}  "
                  f"vocab {vm['vocab']:4.0%}  {parts}")
        else:
            fams = " ".join(f"{m['fam'][k] / m['n']:5.0%}" for k in
                            ('Arithmetic', 'Number System', 'Algebra',
                             'Geometry', 'Modern Maths'))
            print(f"{name:42s} {m['n']:4d} {m['rig']:6.1f} {m['hard']:5.0%}  {fams}")

        # ---- then gate it --------------------------------------------------- #
        # Printing and gating are separate passes on purpose. The first version
        # of this loop printed the VARC composition and then `continue`d, so the
        # composition check below it was unreachable; a mutation that made the
        # tolerance impossible to satisfy still printed OK, which is how it was
        # found. A gate nobody can fail is not a gate.
        if section == "varc":
            if m["n"] < 25:
                problems.append(f"{name}: only {m['n']} questions; not a whole section")
                continue
            # A VARC item's rigor is measured off its passage and its question, so
            # the QA floor of 7.0 is the wrong yardstick -- `rohtak_standard.py`
            # puts the verbal hard cut at 3. What is gated is the composition,
            # one-sidedly: see VARC_VOCAB_TOLERANCE.
            vm = varc_mix(ids, varc_bank)
            surplus = vm["vocab"] - varc_target["vocab"]
            if surplus > VARC_VOCAB_TOLERANCE:
                problems.append(
                    f"{name}: vocabulary is {vm['vocab']:.0%} of it against "
                    f"{varc_target['vocab']:.0%} of the real 2022-2026 papers "
                    f"({surplus:+.0%}, allowed +{VARC_VOCAB_TOLERANCE:.0%})")
            continue

        # ---- held against the real papers themselves ------------------------ #
        # RIGOR_FLOOR (7.0) and HARD_FLOOR (15%) are floors measured against the
        # real papers' *pooled* figures, and the pooled figures flatter a paper
        # that is thin: the six sectionals pooled to a median of 8.0 while five
        # of the six papers were individually at or below the real mean, because
        # one strong paper carried the average. The user asked for these to be
        # at Indore level, so each surface is now compared to the real papers
        # rather than to a floor under them.
        #
        # Two tolerances, both sized to the question count:
        #  * median rigor is compared exactly. A 15-item paper has a median an
        #    item wide, so it can sit half a point either side and still be
        #    indistinguishable; a full point below is a real shortfall.
        #  * the hard share is compared with half an item of slack, because one
        #    item is 100/15 = 6.7 points in an SA sectional and 3.3 in a 30-item
        #    one. Demanding an exact share at that size trades a real defect for
        #    a rounding artefact.
        slack = 0.5 / m["n"]
        # Which block of the real paper this surface is a sectional of. A
        # surface whose name says SA is an SA sectional; a full mock's QA half
        # is compared to the two blocks together, which is what it is.
        if "SA sectional" in name:
            ref = ref_by_block["sa"]
        elif name.startswith("QA sectional"):
            ref = ref_by_block["mcq"]
        else:
            ref = dict(rig=target_rig, hard=target_hard)
        rig_slack = 0.0 if name.startswith("QA sectional") else 0.5
        if m["rig"] < ref["rig"] - rig_slack:
            problems.append(
                f"{name}: median rigor {m['rig']:.1f} against the real "
                f"{'short-answer' if ref is ref_by_block['sa'] else 'MCQ' if name.startswith('QA sectional') else 'paper'} "
                f"figure {ref['rig']:.1f} (allowed {rig_slack:g} points)")
        # A QA sectional is deliberate practice, so simply tying the real MCQ
        # hard share is not enough: it should be about four percentage points
        # harder. Keep the half-item resolution allowance for small samples; it
        # prevents a one-question rounding boundary from making the gate noisy.
        hard_target = ref["hard"]
        if name.startswith("QA sectional"):
            hard_target += QA_SECTIONAL_HARD_MARGIN
        if m["hard"] < hard_target - slack:
            problems.append(
                f"{name}: {m['hard']:.0%} hard ({round(m['hard'] * m['n'])}/"
                f"{m['n']}) against the real "
                f"{'short-answer' if ref is ref_by_block['sa'] else 'MCQ' if name.startswith('QA sectional') else 'paper'} "
                f"figure {ref['hard']:.0%}"
                f"{' + 4 percentage points for a tougher sectional' if name.startswith('QA sectional') else ''} "
                "(allowed half an item of slack)")

    print()
    if problems:
        print(f"FAIL: the Indore papers are not Indore standard on {len(problems)} count(s)")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("OK: every Indore surface sits inside the real papers' bands")
    return 0


if __name__ == "__main__":
    raise SystemExit(check() if '--check' in sys.argv else 0)
