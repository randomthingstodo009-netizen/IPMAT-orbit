#!/usr/bin/env python3
"""Audit the DI mock against the real Indore DI questions, and gate it.

WHY THIS EXISTS
---------------
The DI shelf was built from a stated model of the exam -- "a requirement row,
thresholds, minimum servings" -- taken from **one** caselet, Q41-45 of the 2026
paper. That model is not the exam. Read all 38 DI questions the papers actually
contain across 2019-2026 and a different picture emerges: they are mostly a
single read of the table, a comparison between two rows, or an ordering. Two
devices the shelf was built around -- a weighted mean of one column over
another, and "what if one cell rose by 10%" -- the papers do not ask once.

Both sides are classified here by the SAME pattern set, from the questions
themselves. Nothing is hardcoded: the real side's shares are computed from the
real items on every run, so this gate cannot drift out of step with the bank the
way a typed-in table would.

The gate encodes the measured distribution rather than a preference, so the
shelf cannot drift back to a single device -- which is exactly how the
twelve-question shelf it replaced was withdrawn.

Run:  python3 tools/di_sets/audit_mock.py            # report
      python3 tools/di_sets/audit_mock.py --check    # gate
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DUMP = r'''
const fs=require("fs"),vm=require("vm");
const ctx={window:{ORBIT_MOCK_DATA:{papers:[],topics:[],bank:{},patterns:{},sources:[],practice:[]}}};
vm.createContext(ctx);
for(const f of ["src/mock-data.js","src/di-sets.js"])
  vm.runInContext(fs.readFileSync(f,"utf8"),ctx,{filename:f});
const D=ctx.window.ORBIT_MOCK_DATA,B=D.bank;
const out={real:[],mine:[]};
for(const p of D.papers.filter(p=>/^indore-py-/.test(p.id)))
  for(const s of (p.sections||[])) for(const id of s.questionIds)
    if(B[id]&&/Data Interpretation/i.test(B[id].topic||""))
      out.real.push({paper:p.id,id,q:{prompt:B[id].prompt,options:B[id].options,
        passage:B[id].passage}});
const s=(D.practice||[]).find(p=>p.stream==="LRDI");
for(const g of ((s&&s.groups)||[]).filter(g=>/Data Interpretation/.test(g.group)))
  for(const it of g.items) for(const sec of (it.sections||[]))
    for(const id of sec.questionIds)
    if(B[id]) out.mine.push({paper:it.id,id,q:{prompt:B[id].prompt,
      options:B[id].options,passage:B[id].passage},
      note:it.note||'', caselets:(it.sections||[]).length,
      difficulty:it.difficulty||'', blurb:g.blurb||''});
console.log(JSON.stringify(out));
'''

# ---------------------------------------------------------------------------
# The taxonomy. One set of patterns, applied to both sides.
#
# Ordered narrowest-first: a "which month had the highest percentage decline"
# is a change and an extreme at once, and the papers ask it as a change, so
# CHANGE is tested before EXTREME.
# ---------------------------------------------------------------------------
TAXONOMY = [
    ('change',   r'(?:percentage (?:decline|increase|rise|fall)|by what percentage'
                 r'|what percentage did .{0,60}(?:rise|fall|increase|decline))'),
    ('threshold', r'(?:at least \d+% of the (?:row total|requirement)|'
                  r'below \d+% of the base|smallest number of units|'
                  r'furthest from being met|satisfied by the smallest|'
                  r'shortfall|requirement)'),
    ('average',  r'(?:average .{0,50}(?:over the|for the given period)|'
                 r'the average .{0,50} over the|median .{0,50} across|'
                 r'arithmetic mean)'),
    ('extreme',  r'(?:which \w+ had the (?:highest|lowest)|'
                 r'(?:highest|lowest) (?:number|percentage)|'
                 r'highest number of|the maximum .{0,30}is\b|'
                 r'(?:maximum|minimum) during|rank(?:ing)? the)'),
    # "By how many X did A exceed B" is a subtraction, not a tally, so compare
    # is tested before count.
    ('compare',  r'(?:exceed|difference between|ratio of the|greater than|'
                  r'compared to both|lower number .{0,40}compared)'),
    ('count',    r'(?:^how many|in how many|the number of \w+ (?:having|with|that)|'
                  r'how many \w+ (?:were|had|is|are))'),
    # A constraint grid names its subject and leaves the object for the
    # candidate, so the prompt ends on its verb or preposition with nothing
    # after it. Matching the scene's actual words ("works on", "can be treated
    # with") recognised one grid out of six and left the other five to be
    # counted as reads, understating the shelf by two thirds.
    ('matrix',   r'(?:can be \w+(?: with| by| in)\s*$'
                 r'|\b(?:works on|delivers to|calls at|handles|grows in'
                 r'|is placed in|can support)\s*$'
                 r'|\bwas defeated by|\bnot defeated by'
                 r'|\bof these \w+ (?:\w+ )?is \(are\))'),
    ('read',     r'.*'),   # catch-all: a direct read of a cell, share or total
]

# Devices that no paper in 2019-2026 asks, in either section. A shelf may carry
# one as a change of pace; it may not be built out of them.
INVENTED = r'(?:taking the .{0,40} together, the total .{0,40} divided by the total|'
INVENTED += r'if the .{0,40}figure for .{0,10} rose by \d+%)'


def classify(prompt):
    p = prompt or ''
    for name, pat in TAXONOMY:
        if re.search(pat, p, re.I):
            return name
    return 'read'


def load():
    proc = subprocess.run(['node', '-e', DUMP], capture_output=True, text=True,
                          cwd=str(ROOT))
    if proc.returncode != 0:
        raise SystemExit('audit_mock: could not load the banks\n' + proc.stderr[:800])
    return json.loads(proc.stdout)


def shares(items):
    c = Counter(classify(it['q']['prompt']) for it in items)
    n = max(1, len(items))
    return {k: 100.0 * v / n for k, v in c.items()}, c, len(items)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    data = load()
    real, mine = data['real'], data['mine']
    rs, rc, rn = shares(real)
    ms, mc, mn = shares(mine)

    print('DI mock vs the real Indore DI questions')
    print('  real: %d items, 2019-2026   mock: %d items' % (rn, mn))
    print()
    print('  %-12s %9s %9s' % ('decision', 'real', 'mock'))
    print('  ' + '-' * 32)
    for name, _ in TAXONOMY:
        print('  %-12s %8.1f%% %8.1f%%' % (name, rs.get(name, 0), ms.get(name, 0)))
    print()

    invented = sum(1 for it in mine if re.search(INVENTED, it['q']['prompt'] or '', re.I))
    print('  invented devices (no paper asks these): %d of %d  (%.1f%%)'
          % (invented, mn, 100.0 * invented / max(1, mn)))
    print()

    # ---- repetition ----
    per_paper = {}
    for it in mine:
        per_paper.setdefault(it['paper'], []).append(classify(it['q']['prompt']))
    sigs = {}
    for paper, devs in per_paper.items():
        sigs.setdefault(tuple(sorted(devs)), []).append(paper)
    dup = {k: v for k, v in sigs.items() if len(v) > 1}
    print('  %d papers, %d distinct decision-sets' % (len(per_paper), len(sigs)))
    for k, v in sorted(dup.items(), key=lambda x: -len(x[1]))[:4]:
        print('    %d papers share one set: %s' % (len(v), ', '.join(sorted(v))))
    print()

    if not args.check:
        return 0

    problems = []

    # 1. Invented devices stay a rarity.
    if 100.0 * invented / max(1, mn) > 8:
        problems.append('%.1f%% of the mock is built from devices no paper asks '
                        '(cap 8%%)' % (100.0 * invented / mn))

    # 2. The papers' spine -- a direct read, a comparison, an ordering -- has to
    #    be the mock's spine too.
    mine_read = ms.get('read', 0) + ms.get('compare', 0)
    if mine_read < 40:
        problems.append('reads and comparisons are only %.0f%% of the mock; a '
                        'DI shelf has to be built on them' % mine_read)

    # 3. No single decision may dominate. The cap is the papers' own share plus
    #    a generous 18 points, because a mock should drill each family harder
    #    than the exam sets it -- what it must not do is spend a third of a paper
    #    on one shape, which is what the first version of this shelf did.
    for name, _ in TAXONOMY:
        if name == 'read':
            continue
        cap = rs.get(name, 0) + 18
        if ms.get(name, 0) > cap:
            problems.append('%s is %.0f%% of the mock; the papers run %.0f%% '
                            '(cap %.0f%%)' % (name, ms.get(name, 0),
                                              rs.get(name, 0), cap))

    # 4. Papers must not be near-reprints. Six items drawn from eight decisions
    #    cannot give thirteen distinct multisets, so the demand is the one that
    #    matters to a candidate: no two papers may carry the same decisions in
    #    the same order -- which is what makes a paper feel like the last one.
    seq = {}
    for it in mine:
        seq.setdefault(it['paper'], []).append(classify(it['q']['prompt']))
    by_order = {}
    for paper, devs in seq.items():
        by_order.setdefault(tuple(devs), []).append(paper)
    exact = {k: v for k, v in by_order.items() if len(v) > 1}
    if exact:
        problems.append('%d papers ask their decisions in the same order as '
                        'another paper' % sum(len(v) for v in exact.values()))
    # And no single decision may carry more than half a paper.
    #
    # This was coded as `n > 3`, which on an 18-item paper is a quarter, not a
    # half -- and it rejected the very thing the exam does. A real Indore block is
    # five or six items on ONE caselet, so it is one decision throughout: the 2023
    # paper is 5 of its 5 DI items matrix, and the 2026 paper is 5 of its 5 read.
    # The guard is written now as what it says, half the items in the paper, which
    # still stops a paper being all one family while allowing a block to be.
    for paper, devs in seq.items():
        c = Counter(devs)
        name, n = c.most_common(1)[0]
        # A single-block drill is exempt for the same reason a real block is one
        # decision deep: it is six items on one caselet, so it cannot be mixed
        # without printing two caselets, and the real exam prints exactly that
        # shape. The len > 6 test is what makes this apply to a drill and not to
        # an 18-item paper that happens to be all one family.
        if len(devs) <= 6:
            continue
        if name != 'read' and n > len(devs) // 2:
            problems.append('%s asks %d of its %d items as %s'
                            % (paper, n, len(devs), name))

    # 5. The shelf copy must describe the shelf it sits on. The blurb claimed
    #    "threshold, bound and derived-column items, which is how IPMAT Indore
    #    actually asks DI" -- a claim this very audit disproves -- and the
    #    per-paper note said "three caselets" on the one-caselet drills.
    copy = {}
    for it in mine:
        copy.setdefault(it['paper'], it)
    for paper, it in copy.items():
        n = it.get('caselets', 0)
        note = (it.get('note') or '').lower()
        if n == 1 and 'three caselets' in note:
            problems.append('%s has one caselet but its note says three' % paper)
        if n == 3 and 'one caselet' in note:
            problems.append('%s has three caselets but its note says one' % paper)
        if 'advanced' in (it.get('difficulty') or ''):
            problems.append('%s is labelled advanced rather than exam mix' % paper)

    if problems:
        print('FAIL: %d problem(s)' % len(problems))
        for p in problems:
            print('  - ' + p)
        return 1
    print('OK: the DI mock asks what the Indore papers ask, at their spread.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
