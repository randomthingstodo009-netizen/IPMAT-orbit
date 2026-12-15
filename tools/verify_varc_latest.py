#!/usr/bin/env python3
"""Gate the two VARC sectionals built to the 2025-2026 Indore pattern.

WHY THIS GATE EXISTS
--------------------
`tools/varc_sectional_probe.js` already checks every VARC sectional for
structure, answer keys, option spread and evidence. What it cannot check is
*whether the paper looks like the real one*, because the six exam-standard
papers it gates were built to an older profile of the Indore section. This gate
is the one that measures the new pair against the real 2025 and 2026 papers and
fails if they drift.

The target is not an opinion. It is computed here from the Indore papers in the
bank, so if the bank is ever corrected the target moves with it and the papers
have to be rebalanced rather than silently grandfathered.

Run: python3 tools/verify_varc_latest.py [--check]
  --check  assert only; report and exit non-zero on failure (no rewrite)
"""
import argparse
import collections
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

import indore_pyq_analysis as A  # noqa: E402
import rohtak_standard as RS     # noqa: E402

SRCS = (ROOT / 'src' / 'varc-sectionals-latest.js',
        ROOT / 'src' / 'varc-sectionals-indore.js',
        ROOT / 'src' / 'varc-sectionals-11-12.js')
TARGET_YEARS = {'2025', '2026'}
PAPERS = ('sec-varc-latest-01', 'sec-varc-latest-02',
          'sec-varc-indore-09', 'sec-varc-indore-10',
          'sec-varc-indore-11', 'sec-varc-indore-12')
# Paper 07 reproduces the 2026 composition, paper 08 the 2025 one.
PAPER_YEAR = {'sec-varc-latest-01': '2026', 'sec-varc-latest-02': '2025',
              'sec-varc-indore-09': '2025', 'sec-varc-indore-10': '2026',
              'sec-varc-indore-11': '2025', 'sec-varc-indore-12': '2026'}

# The 2026-style envelope has 40 MCQs and 5 typed verbal items, 40 minutes
# and 45 slots. Both types score +4/-1 in the VARC section; the +4/0
# exemption applies to the separate quantitative short-answer section.
SLOTS = 45
MCQ_SLOTS = 40
TYPED_SLOTS = 5
DURATION = 40

problems = []


def fail(msg):
    problems.append(msg)


# Phrasings that mark an option as the one being argued FOR, and as rejected.
# Kept narrow on purpose: a loose pattern matches "option 2 states that the
# passage never discusses etymology", which names a distractor without
# endorsing it, and buries the real defect in false positives.
_EXPL_RIGHT = (
    r"\bthat is option (\d)\b(?!'s|\u2019s)",
    r"\bwhich is (?:exactly |precisely )?option (\d)\b(?!'s|\u2019s)",
    r"\b(?:exactly|precisely) option (\d)\b",
    r"\b(?:together|these|that)\s+gives?\s+(?:you\s+)?option (\d)",
    r"\boption (\d) is (?:that|exactly that|precisely that)\b",
    r"\boption (\d) (?:states?|names?|gives?|supplies?|reports?|restates?) "
    r"(?:exactly |precisely )?that\b",
)
_EXPL_WRONG = (
    r"\boption (\d) is (?:wrong|false|incorrect|mistaken|too strong|the opposite|the trap)",
    r"\boption (\d) (?:overstates|understates|invents|misreads|inverts|contradicts"
    r"|reverses|ignores|overshoots|confuses|denies|attributes|abandons|substitutes"
    r"|reinstates|retreats|cannot be|would mean)",
)


def _expl_matches_key(item, pid, fail):
    """Fail when an explanation contradicts its own answer key."""
    expl = item.get('explanation') or ''
    key = item.get('answer')
    if not isinstance(key, int):
        return
    key_n = key + 1  # explanations number the options from 1
    for pattern in _EXPL_WRONG:
        for m in re.finditer(pattern, expl, re.I):
            if int(m.group(1)) == key_n:
                fail(f'{pid}: {item["id"]} explanation calls the correct '
                     f'option {key_n} wrong')
    for pattern in _EXPL_RIGHT:
        for m in re.finditer(pattern, expl, re.I):
            n = int(m.group(1))
            if 1 <= n <= 4 and n != key_n:
                fail(f'{pid}: {item["id"]} explanation names option {n} as the '
                     f'answer but the key is option {key_n}')


def load_source():
    """Read the JS bank back out of the source file without running node."""
    text = '\n'.join(f.read_text() for f in SRCS)
    ids = re.findall(r"id: '([a-z0-9-]+)'", text)
    topics = re.findall(r"topic: '([^']+)'", text)
    return text, ids, topics


def real_targets():
    """Composition of each real 2025 and 2026 Indore VARC section, computed.

    The two papers do not have the same composition: 2025 carries six
    vocabulary-in-context items and no idioms, while 2026 carries three and four
    respectively. Each new paper reproduces one of the two years exactly, so the
    pair spans the pattern instead of sitting at an average of it.
    """
    out = {}
    for year in sorted(TARGET_YEARS):
        pid = f'indore-py-{year}'
        paper = next((p for p in A.db['papers'] if p['id'] == pid), None)
        if not paper:
            raise SystemExit(f'verify_varc_latest: {pid} is not in the bank')
        ids = A.ids_of(paper, 'varc')
        mix = A.varc_mix(ids, A.bank)
        out[year] = mix
    return out


def real_structure(year):
    """How the real paper groups its 45 slots: passage sizes and dialogue."""
    pid = f'indore-py-{year}'
    paper = next(p for p in A.db['papers'] if p['id'] == pid)
    ids = A.ids_of(paper, 'varc')
    groups, order = {}, []
    for q in ids:
        v = A.bank[q]
        key = (v.get('passage') or '')[:40] or '(standalone)'
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(q)
    blocks = []
    for key in order:
        fams = collections.Counter(A.varc_canon(A.bank[q]['topic']) for q in groups[key])
        blocks.append({'n': len(groups[key]), 'families': fams, 'key': key})
    return blocks


DUMP_JS = r"""
const fs = require('fs');
const vm = require('vm');
const ctx = { window: { ORBIT_MOCK_DATA: { papers: [], topics: [], bank: {},
                                          patterns: {}, sources: [], practice: [] } } };
vm.createContext(ctx);
for (const f of process.argv.slice(1)) vm.runInContext(fs.readFileSync(f, 'utf8'), ctx);
const D = ctx.window.ORBIT_MOCK_DATA;
const out = { bank: D.bank, papers: {} };
const stream = (D.practice || []).find((p) => p.stream === 'VARC') || { groups: [] };
for (const g of stream.groups || []) {
  for (const it of g.items) {
    out.papers[it.id] = {
      ids: ((it.sections || [])[0] || {}).questionIds || [],
      durationMin: it.durationMin,
      mix: it.mix,
      qtype: ((it.sections || [])[0] || {}).qtype,
      note: it.note,
      title: it.title
    };
  }
}
console.log(JSON.stringify(out));
"""


def authored_papers():
    """Load the files the way the browser does and read the bank back out.

    Parsing the JavaScript with regular expressions was the first thing tried
    and it broke the moment an item put its options on one line instead of one
    per line. Running the files in node reads exactly what ships.

    The dump script takes a list of files, because the four papers are spread
    over two of them. Loading them one at a time would leave each file without
    the other's items, and a paper's ids would not resolve.
    """
    import json
    import subprocess
    proc = subprocess.run(['node', '-e', DUMP_JS] + [str(f) for f in SRCS],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        names = ', '.join(f.name for f in SRCS)
        raise SystemExit('verify_varc_latest: could not load '
                         f'{names}\n{proc.stderr[:800]}')
    dump = json.loads(proc.stdout)
    papers = {}
    for pid in PAPERS:
        if pid not in dump['papers']:
            fail(f'{pid}: not registered by either pattern file')
            continue
        papers[pid] = dump['papers'][pid]
    return papers, dump['bank']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    targets = real_targets()
    papers, items = authored_papers()
    for year in sorted(targets):
        t = targets[year]
        print(f'real Indore {year} VARC: {t["n"]} items | vocab {t["vocab"]:.1%} | '
              f'reading {t["reading"]:.1%} | ' +
              '  '.join(f'{k.split()[0][:6]} {v}' for k, v in
                        sorted(t['fam'].items(), key=lambda kv: -kv[1])))
    for year in sorted(targets):
        print(f'  {year} blocks: ' + '; '.join(
            f'{b["n"]}x' + '+'.join(f'{k.split()[0][:6]}:{v}' for k, v in b['families'].items())
            for b in real_structure(year)))

    for pid in PAPERS:
        if pid not in papers:
            continue
        ids = papers[pid]['ids']
        if len(ids) != SLOTS:
            fail(f'{pid}: {len(ids)} slots, expected {SLOTS}')
        if papers[pid].get('durationMin') != DURATION:
            fail(f'{pid}: {papers[pid].get("durationMin")} minutes, expected {DURATION}')
        missing = [i for i in ids if i not in items]
        if missing:
            fail(f'{pid}: {len(missing)} ids with no authored item: {missing[:5]}')
            continue
        dupes = [i for i, c in collections.Counter(ids).items() if c > 1]
        if dupes:
            fail(f'{pid}: repeated ids {dupes}')

        rows = [items[i] for i in ids]
        mcq = [r for r in rows if r['qtype'] == 'mcq']
        typed = [r for r in rows if r['qtype'] in ('sa', 'pj')]
        if len(mcq) != MCQ_SLOTS:
            fail(f'{pid}: {len(mcq)} MCQ slots, expected {MCQ_SLOTS}')
        if len(typed) != TYPED_SLOTS:
            fail(f'{pid}: {len(typed)} typed slots, expected {TYPED_SLOTS}')

        # Every MCQ has four options and a key; every typed item has a key and
        # no options, which is what makes it a typed answer rather than an MCQ.
        for r in mcq:
            if len(r.get('options') or []) != 4:
                fail(f'{pid}: {r["id"]} carries {len(r.get("options") or [])} options')
            if not isinstance(r.get('answer'), int):
                fail(f'{pid}: {r["id"]} carries no numeric key')
        for r in typed:
            if isinstance(r.get('answer'), int):
                fail(f'{pid}: {r["id"]} carries a numeric key')
            key = r.get('answerText') or ''
            if not re.fullmatch(r'[1-5]{4,5}', key):
                fail(f'{pid}: {r["id"]} carries no digit order')
            if not isinstance(r.get('traps'), list) or len(r['traps']) != 3:
                fail(f'{pid}: {r["id"]} does not record three wrong orders')

        # Composition, against the measured real section. The tolerance is one
        # item per block, because the real paper is itself one sample.
        want = targets[PAPER_YEAR[pid]]['fam']
        # map the authored topic labels onto the analysis families
        mapped = collections.Counter()
        for r in rows:
            mapped[A.varc_canon(r['topic'])] += 1
        print(f'\n{pid}  {len(rows)} items')
        for family in A.VARC_FAMILIES:
            got = mapped.get(family, 0)
            exp = want.get(family, 0)
            delta = got - exp
            # The two newer papers intentionally reproduce their chosen year's
            # distribution exactly; do not let a one-item tolerance blur it.
            tolerance = 0 if pid in ('sec-varc-indore-11', 'sec-varc-indore-12') else 1
            flag = '' if abs(delta) <= tolerance else '  <-- OFF'
            print(f'   {family:26s} {got:2d}   target {exp:2d}   delta {delta:+.2f}{flag}')
            if abs(delta) > tolerance:
                fail(f'{pid}: {family} {got} against the {PAPER_YEAR[pid]} '
                     f'target of {exp} (delta {delta:+.2f})')

        if mapped['Vocabulary in Context'] + mapped['Idioms & Phrases'] > 0.20 * len(rows):
            fail(f'{pid}: vocabulary is over 20% of the paper, which is the 2022-24 profile')
        if mapped.get('Conversation Analysis', 0) == 0:
            fail(f'{pid}: no conversation analysis, the block the 2025 paper introduced')

        # The dialogue carries six questions in the real paper.
        dialogue = [i for i in ids if re.search(r'-d\d$', i)]
        if len(dialogue) != 6:
            fail(f'{pid}: {len(dialogue)} dialogue items, expected 6')
        conv = sum(1 for i in dialogue if items[i]['topic'] == 'Conversation analysis')
        if conv != len(dialogue):
            # Measured, not assumed: both the 2025 and the 2026 paper set all six
            # of their dialogue questions as conversation analysis.
            fail(f'{pid}: {conv} of {len(dialogue)} dialogue items are conversation analysis; '
                 'the real paper sets all six')

        # Two RC blocks of six, one of them a first-person narrative, as in 2026.
        rc = [i for i in ids if items[i]['topic'] == 'Reading Comprehension']
        if len(rc) != 12:
            fail(f'{pid}: {len(rc)} RC items, expected 12')
        if pid in ('sec-varc-indore-11', 'sec-varc-indore-12'):
            rc_blocks = collections.Counter(items[i].get('passage') for i in rc)
            dialog_blocks = collections.Counter(items[i].get('passage') for i in dialogue)
            if None in rc_blocks or sorted(rc_blocks.values()) != [6, 6]:
                fail(f'{pid}: RC must use two distinct passages of six items each')
            if None in dialog_blocks or sorted(dialog_blocks.values()) != [6]:
                fail(f'{pid}: dialogue must use one shared passage of six items')
            if papers[pid].get('qtype') != 'mixed':
                fail(f'{pid}: typed verbal questions require a mixed section')

        # --- the structural invariants the shared probe enforces on its own
        # shelf. Repeated here because the probe walks only the Exam Standard
        # shelf, and a paper on a new shelf would otherwise ship unchecked.
        for r in mcq:
            opts = r.get('options') or []
            if len(set(opts)) != 4:
                fail(f'{pid}: {r["id"]} has a repeated option')
            if not (isinstance(r.get('answer'), int) and 0 <= r['answer'] < 4):
                fail(f'{pid}: {r["id"]} has a key outside its options')
            expl = r.get('explanation') or ''
            if len(expl) < 40:
                fail(f'{pid}: {r["id"]} has a stub explanation')
            # The explanation must argue for the option the key marks correct.
            # A rotation that moves option text is the one edit that breaks
            # this silently, and six explanations shipped broken that way --
            # telling a candidate who chose correctly that they were wrong.
            _expl_matches_key(r, pid, fail)
            if re.search(r'<[a-z][^>]*>', r.get('prompt') or ''):
                fail(f'{pid}: {r["id"]} has raw markup in its prompt')
            ev = r.get('evidence')
            if ev:
                if not r.get('passage'):
                    fail(f'{pid}: {r["id"]} quotes evidence with no passage')
                elif ev not in r['passage']:
                    fail(f'{pid}: {r["id"]} evidence is not a quotation from its passage')
            if r.get('passage'):
                words = len(r['passage'].split())
                if words < 230:
                    fail(f'{pid}: {r["id"]} passage is only {words} words')
                if len([x for x in re.split(r'\n\s*\n', r['passage']) if x.strip()]) < 2:
                    fail(f'{pid}: {r["id"]} passage is one unbroken block')

        # A typed jumble is scored by permutation, so its key must be a
        # permutation of the labels it actually uses and must not be the
        # alphabet in order.
        for r in typed:
            key = r.get('answerText') or ''
            numbered = len(re.findall(r'^\s*\d+\.\s', r.get('prompt') or '', re.M))
            if numbered != len(key):
                fail(f'{pid}: {r["id"]} numbers {numbered} sentences but keys {len(key)} digits')
            if len(set(key)) != len(key):
                fail(f'{pid}: {r["id"]} repeats a digit in its key')
            traps = r.get('traps') or []
            if len(set(traps)) != 3:
                fail(f'{pid}: {r["id"]} does not record three distinct wrong orders')
            digits = ''.join(str(n) for n in range(1, len(key) + 1))
            for t in traps + [key]:
                if sorted(t) != sorted(digits):
                    fail(f'{pid}: {r["id"]} has an order that is not a permutation: {t}')

        # No answer column may be guessed: a candidate who always picks the
        # same option must not beat a reader.
        tally = [0, 0, 0, 0]
        for r in mcq:
            tally[r['answer']] += 1
        worst = max(tally) / len(mcq)
        if worst > 0.34:
            fail(f'{pid}: answer positions {tally} put {worst:.0%} of keys in one column')

        # Para-jumbles: five, all typed. They declare 'pj', which is what the
        # real Indore bank uses and what the renderer's jumble path keys off --
        # a numbered stack answered with the digits of that numbering.
        pj = [i for i in ids if items[i]['topic'] == 'Para-jumbles']
        if len(pj) != 5:
            fail(f'{pid}: {len(pj)} para-jumbles, expected 5')
        for i in pj:
            if items[i]['qtype'] not in ('sa', 'pj'):
                fail(f'{pid}: {i} is a jumble but not typed')
            key = items[i].get('answerText') or ''
            if not key.isdigit():
                fail(f'{pid}: {i} answers with "{key}", not the digits of its numbering')

        # A jumble whose key is the order the sentences are printed in is
        # answerable by typing 1,2,3,4, so no key may be the identity.
        for i in pj:
            key = items[i].get('answerText') or ''
            if key and key == ''.join(str(n) for n in range(1, len(key) + 1)):
                fail(f'{pid}: {i} has the identity key {key}')

    # All latest-pattern papers must have disjoint item IDs, not only the
    # original pair. The lexical duplicate probe separately compares content.
    from itertools import combinations
    for (a_id, a), (b_id, b) in combinations(papers.items(), 2):
        overlap = set(a['ids']) & set(b['ids'])
        if overlap:
            fail(f'{a_id} and {b_id} share {len(overlap)} ids')

    if problems:
        print(f'\nFAIL: {len(problems)} problem(s)')
        for p in problems:
            print('  - ' + p)
        return 1
    n_items = sum(len(v['ids']) for v in papers.values())
    print('\nOK: %d papers, %d items, all on the 2025-2026 Indore composition'
          % (len(papers), n_items))
    return 0


if __name__ == '__main__':
    sys.exit(main())
