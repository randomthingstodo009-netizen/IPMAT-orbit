"""Emit src/lr-sets.js: ten 25-question LR-only sectional sets.

Everything in the emitted file is mechanical. The questions come from
`lr_specs.set_specs()`, whose answers are computed by the constraint solver in
`lr_solver.py`, and from `lr_standalone.standalone()` for the single-question
items. Nothing is typed in by hand here; if this file and the solver ever
disagree, the emitted paper is wrong, not the solver.

Shape of one set, which is the Indore LRDI shape rather than an invented one:

    blocks 1-6   4 questions each, one passage each, "Directions for Q n-m"
    Q25          1 standalone item

That is 6 * 4 + 1 = 25 questions in 38 minutes. Only block boundaries carry
a passage, so the reader's instruction line stays true.

Marking is +4 / -1 with short answers free, and the mix is mostly MCQ with a few
typed items: each block's fourth question is typed, which gives five typed
questions per set out of twenty-five.
"""

import json
import os
from pathlib import Path

from lr_puzzles import reroll_mcq
from lr_specs import set_specs
from lr_standalone import standalone

ROOT = Path(__file__).resolve().parents[2]
# The output path is overridable so the reproducibility check can write to a
# scratch file instead of rewriting the tracked shelf as a side effect.
OUT = Path(os.environ.get('ORBIT_LR_OUT', ROOT / 'src' / 'lr-sets.js'))

GROUP = 'Logical Reasoning \u2014 25-Question Sectional Sets'
BLURB = ('Ten LR-only sectionals: six blocks of puzzles per paper, 25 questions in 38 minutes, '
         '+4 / \u22121 with short answers free. No charts, no tables \u2014 pure logic.')

def _is_typed_able(q):
    """True only for counting questions whose answer is a bare number.

    A short-answer item opens a number pad, so its key has to be something a
    candidate can type. The counting questions ("how many arrangements", "for
    how many is the seat determined") qualify; a "which floor can X not be on"
    item does not, however tempting it is to spread the typed items around.

    Two conditions, not one, because a numeric key on its own is not enough:
    the room questions are keyed "401", which is a room's name rather than a
    count, yet `int()` accepts it happily. Two such items shipped as typed
    questions whose stem read "Which of the following rooms can Uday not live
    in?" with the options stripped -- a question asking a candidate to choose
    from a list that was no longer there.
    """
    if 'which of the following' in q['prompt'].lower():
        return False
    if not q['prompt'].lower().startswith(
            ('how many', 'in how many', 'for how many')):
        return False
    try:
        int(str(q['answerText']).strip())
        return True
    except ValueError:
        return False


def _pick_sa(qs, prefer):
    """Index of the question in this block to make typed, or None.

    `prefer` is the slot the rotation asked for; if that question is not
    type-able, take the nearest type-able one so a block still carries a typed
    item where it can.
    """
    order = [prefer] + [i for i in range(len(qs)) if i != prefer]
    for i in order:
        if _is_typed_able(qs[i]):
            return i
    return None

DIRECTION = ('Directions for questions %d to %d: Study the information given '
             'below and answer the questions that follow.')

ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI']

# Preferred slot for the typed item in each block. The counting questions sit
# at 0 and 2, so asking for 0 or 2 normally succeeds; a block that cannot supply
# one carries four MCQs instead of a question nobody could answer.
SA_SLOT = [0, 2, 0, 2, 0, 2]


def _bank_item(set_no, idx, q, passage, block_no):
    """One bank entry. `section` is QADI because that is the LRDI block key."""
    qid = 'lrs%d-q%02d' % (set_no, idx)
    item = {
        'id': qid,
        'section': 'QADI',
        'qtype': q['qtype'],
        'topic': 'Logical Reasoning',
        'difficulty': 'IPMAT Indore - exam standard',
        'prompt': q['prompt'],
        'answerText': q['answerText'],
        'explanation': q['explanation'],
        'shortcut': q.get('shortcut', ''),
        'trap': q.get('trap', ''),
        'tags': q.get('tags', ['BOUND']),
    }
    if q['qtype'] == 'mcq':
        item['options'] = q['options']
        item['answer'] = q['answer']
    if passage:
        item['passage'] = passage
    item['block'] = block_no
    return qid, item


def build_set(set_no):
    """Return (bank_items, paper) for one 1-based set number."""
    specs = set_specs(set_no - 1)
    bank = {}
    sections = []
    taken = set()
    idx = 0
    qnum = 1

    # Six passages of four questions: six blocks of four is twenty-four, and
    # the standalone item below takes the paper to twenty-five.
    for bno, spec in enumerate(specs):
        passage = spec.passage()
        _, qs = spec.block(seed=set_no - 1)
        sa_at = _pick_sa(qs, SA_SLOT[bno])
        ids = []
        for j, q in enumerate(qs):
            if q['qtype'] == 'mcq':
                q = reroll_mcq(q, taken)
            if j == sa_at:
                # typed: no options, and the key stays as written
                q = dict(q)
                q['qtype'] = 'sa'
                q.pop('options', None)
                q.pop('answer', None)
            idx += 1
            qid, item = _bank_item(set_no, idx, q, passage, bno + 1)
            bank[qid] = item
            ids.append(qid)
            qnum += 1
        sections.append({
            'key': 'b%d' % (bno + 1),
            'short': 'Block %s' % ROMAN[bno],
            'label': spec.title,
            'qtype': 'mixed',
            'direction': DIRECTION % (qnum - 4, qnum - 1),
            'count': 4,
            'durationMin': 6,
            'questionIds': ids,
        })

    # Q25: the standalone item that takes the paper to 25.
    q = standalone(set_no - 1, 0)
    if q['qtype'] == 'mcq':
        q = reroll_mcq(q, taken)
    q = dict(q)
    if _is_typed_able(q):
        q['qtype'] = 'sa'
        q.pop('options', None)
        q.pop('answer', None)
    idx += 1
    qid, item = _bank_item(set_no, idx, q, '', 7)
    bank[qid] = item
    sections.append({
        'key': 'b7',
        'short': 'Q25',
        'label': 'Standalone',
        'qtype': 'sa',
        'direction': 'Directions for question 25: Answer the single question '
                     'below.',
        'count': 1,
        'durationMin': 2,
        'questionIds': [qid],
    })

    total = sum(len(s['questionIds']) for s in sections)
    assert total == 25, 'set %d has %d questions, not 25' % (set_no, total)

    paper = {
        'id': 'lr-sectional-%02d' % set_no,
        'title': 'LR Sectional %02d \u2014 Six Puzzles' % set_no,
        'subtitle': 'Six puzzles of four questions, then one standalone | '
                    '25 questions | 38 minutes',
        'note': ('Six passages of pure logic: %s. No table or chart appears '
                 'anywhere in the paper.'
                 % ', '.join(s.title for s in specs)),
        'sections': sections,
        'questionCount': total,
        'durationMin': 38,
    }
    return bank, paper


def main():
    all_bank = {}
    papers = []
    for n in range(1, 11):
        bank, paper = build_set(n)
        assert not (set(bank) & set(all_bank)), 'duplicate question id in set %d' % n
        all_bank.update(bank)
        papers.append(paper)

    assert len(papers) == 10
    assert len(all_bank) == 250, 'expected 250 questions, generated %d' % len(all_bank)

    lines = []
    a = lines.append
    a('/*')
    a(' * ORBIT LR SECTIONALS \u2014 ten 25-question logical-reasoning sets')
    a(' *')
    a(' * Generated by tools/lr_sets/emit.py. Do not edit by hand: every answer in')
    a(' * here was computed by the constraint solver in tools/lr_sets/lr_solver.py,')
    a(' * which enumerates the arrangements consistent with each passage and reads')
    a(' * the key off that set. A hand edit would put the key and the passage out of')
    a(' * step, which is precisely the failure this file is generated to prevent.')
    a(' *')
    a(' * Each paper is 25 questions in 38 minutes: six passages of four questions')
    a(' * (each with its own "Directions for questions n to m" line) plus one')
    a(' * standalone item. Marking is +4 / \u22121 and typed answers carry no penalty.')
    a(' *')
    a(' * This file is additive. It creates one shelf on Practice -> LRDI and pushes')
    a(' * into it; no existing group, paper or bank item is read, moved or rewritten.')
    a(' */')
    a('(function () {')
    a('  var DATA = window.ORBIT_MOCK_DATA;')
    a('  if (!DATA) return; // built after mock-data.js; absent only in a partial build')
    a('  DATA.bank = DATA.bank || {};')
    a('')
    a('  var BANK = %s;' % json.dumps(all_bank, indent=2, ensure_ascii=False))
    a('')
    a('  var added = 0;')
    a('  Object.keys(BANK).forEach(function (k) {')
    a('    if (DATA.bank[k]) return;   // never overwrite an existing item')
    a('    DATA.bank[k] = BANK[k];')
    a('    added += 1;')
    a('  });')
    a('')
    a('  var PAPERS = %s;' % json.dumps(papers, indent=2, ensure_ascii=False))
    a('')
    a('  DATA.practice = DATA.practice || [];')
    a('  var stream = null;')
    a('  for (var i = 0; i < DATA.practice.length; i++) {')
    a("    if (DATA.practice[i].stream === 'LRDI') { stream = DATA.practice[i]; break; }")
    a('  }')
    a('  if (!stream) {')
    a("    stream = { id: 'lrdi', stream: 'LRDI', title: 'Logic & Data Interpretation', groups: [] };")
    a('    DATA.practice.push(stream);')
    a('  }')
    a('  stream.groups = stream.groups || [];')
    a('')
    a('  var GROUP = %s;' % json.dumps(GROUP, ensure_ascii=False))
    a('  var BLURB = %s;' % json.dumps(BLURB, ensure_ascii=False))
    a('')
    a('  var shelf = null;')
    a('  for (var g = 0; g < stream.groups.length; g++) {')
    a('    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }')
    a('  }')
    a('  if (!shelf) {')
    a('    shelf = { group: GROUP, blurb: BLURB, items: [] };')
    a('    stream.groups.push(shelf);')
    a('  }')
    a('')
    a('  PAPERS.forEach(function (paper) {')
    a('    var exists = shelf.items.some(function (it) { return it.id === paper.id; });')
    a('    if (exists) return;')
    a('    shelf.items.push({')
    a('      id: paper.id,')
    a("      kind: 'practice',")
    # Deliberately NOT a shortSectional: those are filed on the Sectional tab as
    # a practice paper and must declare a single type. These carry five mixed
    # blocks, so they belong on the Practice shelf where each block is listed.
    a('      blocks: [\'lr\'],')
    a("      stream: 'LRDI',")
    a('      title: paper.title,')
    a('      subtitle: paper.subtitle,')
    a('      questionCount: paper.questionCount,')
    a('      durationMin: paper.durationMin,')
    a("      subject: 'LRDI',")
    a("      category: 'LRDI',")
    a("      subcategory: 'Logical reasoning',")
    a("      subtopicGroup: 'Sectional Set',")
    a('      correct: 4,')
    a('      negative: 1,')
    a('      negativeSA: 0,')
    a('      locked: false,')
    a('      note: paper.note,')
    a("      difficulty: 'IPMAT Indore level \u00b7 LR sectional \u00b7 20 MCQ + 5 SA',")
    a('      sections: paper.sections')
    a('    });')
    a('  });')
    a('')
    a('  // Exposed for the content probe: what this file actually contributed, so a')
    a('  // silent failure to merge is visible rather than an empty shelf.')
    a('  window.ORBIT_LR_SETS = { sets: PAPERS.length, questions: added };')
    a('})();')

    OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    mcq = sum(1 for k, v in all_bank.items() if v['qtype'] == 'mcq')
    sa = sum(1 for k, v in all_bank.items() if v['qtype'] == 'sa')
    try:
        shown = OUT.relative_to(ROOT)
    except ValueError:          # the reproducibility check writes to scratch
        shown = OUT
    print('wrote %s' % shown)
    print('  papers  : %d' % len(papers))
    print('  questions: %d  (mcq %d, sa %d)' % (len(all_bank), mcq, sa))


if __name__ == '__main__':
    main()
