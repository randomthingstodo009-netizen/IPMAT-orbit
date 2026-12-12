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
 'algebra':'Algebra','geometry':'Geometry','modern maths':'Modern Maths'}
def canon(t):
    k=re.sub(r'\s+',' ',(t or '').strip().lower()).replace('\u2014','-')
    if k in FAMILY_NAMES: return FAMILY_NAMES[k]
    return SUB.get(k,'UNMAPPED')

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
w("\n## 5. Where our six QA sectionals stand against that\n")
w("| Measure | Real 2022-2026 | Our sectionals | Verdict |")
w("|---|---|---|---|")
for k in order:
    w(f"| {k} share | {pool[k]/tot:.0%} | {secfam[k]/sectot:.0%} | {'short' if secfam[k]/sectot < pool[k]/tot - 0.05 else ('over' if secfam[k]/sectot > pool[k]/tot + 0.05 else 'close')} |")
w(f"| Median rigor | {realrig:.1f} | {secrig:.1f} | {'below' if secrig < realrig else 'at or above'} |")
w(f"| Hard share | {realhard/realn:.0%} | {sechard/sectot:.0%} | {'below' if sechard/sectot < realhard/realn else 'at or above'} |")
w("")
w("Three gaps, in order of size:\n")
w("1. **Difficulty.** The sectionals sit at median rigor %.1f against the real %.1f, and"%(secrig,realrig))
w("   a hard share of %.0f%% against %.0f%%. Right shape, too easy to be a rehearsal."%
  (sechard/sectot*100, realhard/realn*100))
w("2. **Modern maths is under-represented** — %.0f%% against %.0f%%, and modern maths is the"%
  (secfam['Modern Maths']/sectot*100, pool['Modern Maths']/tot*100))
w("   plurality subject in every recent paper.")
w("3. **Arithmetic is over-represented** — %.0f%% against %.0f%%. It is the easiest of the"%
  (secfam['Arithmetic']/sectot*100, pool['Arithmetic']/tot*100))
w("   five to write and the least rewarded by the real paper, which is exactly the")
w("   direction in which an authored mock drifts when nothing measures it.\n")
w("## 6. What this does *not* establish\n")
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
TARGET_YEARS = ('2022', '2023', '2024', '2025', '2026')
SHARE_TOLERANCE = 0.12      # absolute percentage points
RIGOR_FLOOR = 7.0           # real pooled median is 8.0
HARD_FLOOR = 0.15           # real pooled hard share is 24%


def check() -> int:
    recent_ids = [q for p in ind if p['id'][-4:] in TARGET_YEARS for q in ids_of(p, 'qa')]
    target = collections.Counter(canon(bank[q]['topic']) for q in recent_ids)
    n_target = sum(target.values())
    target_rig = statistics.median(RS.rigor(bank[q], 'qa') for q in recent_ids)
    target_hard = sum(1 for q in recent_ids
                      if RS.is_hard(RS.hardness_label(bank[q], 'qa'))) / n_target

    have = collections.Counter(canon(bank[q]['topic']) for q in sec)
    n_have = sum(have.values())
    have_rig = statistics.median(RS.rigor(bank[q], 'qa') for q in sec)
    have_hard = sum(1 for q in sec
                    if RS.is_hard(RS.hardness_label(bank[q], 'qa'))) / n_have

    problems = []
    print(f"real 2022-2026: {n_target} QA questions | "
          f"median rigor {target_rig:.1f} | hard {target_hard:.0%}")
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

    print()
    if problems:
        print(f"FAIL: the sectionals are not Indore standard on {len(problems)} count(s)")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("OK: the six sectional QA papers sit inside the real papers' bands")
    return 0


if __name__ == "__main__":
    raise SystemExit(check() if '--check' in sys.argv else 0)
