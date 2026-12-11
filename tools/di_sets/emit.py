"""Emit src/di-sets.js: ten 18-question DI sets and three 6-question drills.

Shape of one set, which is what the student asked for and what the 2026 paper's
own DI block looks like:

    block 1   6 questions on one data set
    block 2   6 questions on a second data set
    block 3   6 questions on a third data set

18 questions, three caselets, one marking scheme. The three drills are a single
block of six on one caselet.

Nothing here is typed by hand. A block asks the caselet for six distinct
*devices*, each device computes its answer from the table it was given, and the
option list is built around that computed answer. The verifier then re-parses the
printed table and re-derives every key with its own arithmetic.

This file replaces the six 12-question DI sectionals. That shelf was withdrawn:
its items read a cell and stopped there, which is why none of them survives a
comparison with Q41-45 of the 2026 paper.
"""

import json
import random
from pathlib import Path

from di_caselets import CASELETS
from di_devices import (
    biggest_drop, composite_cost, count_above_mean, count_below, least_satisfied,
    min_is_at_most, one_item_servings, one_item_servings_mcq, perturbation,
    rank_on_derived, ratio_of_totals, row_gap, share_of_column,
    shortfall_after_fixed, shortfall_after_fixed_mcq, twin_condition, weighted_mean,
)
from di_model import Unsupported, fmt_int

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'src' / 'di-sets.js'

GROUP18 = 'Data Interpretation \u2014 18-Question Sets'
BLURB18 = ('Ten DI papers: three caselets per paper, six questions on each, 18 questions in '
           '30 minutes. +4 / \u22121. Threshold, bound and derived-column items, which is '
           'how IPMAT Indore actually asks DI.')
GROUP6 = 'Data Interpretation \u2014 6-Question Drills'
BLURB6 = ('Single-caselet drills: six questions on one data set in 10 minutes. Use them '
          'when one device keeps costing you marks, not as a full paper.')

# A table without a requirement row cannot carry the three threshold devices.
MCQ_DEVICES = [
    share_of_column, twin_condition, rank_on_derived, count_below,
    min_is_at_most, composite_cost, weighted_mean, count_above_mean,
    ratio_of_totals, biggest_drop,
]
# These compute a numeric key; the block wraps them as MCQ so the sets stay
# all-MCQ, using the same computed answer rather than a second calculation.
NUMERIC_DEVICES = [row_gap, perturbation, one_item_servings]
REF_DEVICES = [one_item_servings_mcq, least_satisfied, shortfall_after_fixed_mcq]

# The devices that carry the 2026 paper's difficulty -- a requirement to be met,
# a shortfall to be measured, a total that has to be weighted. A block on a
# threshold caselet is required to spend at least two of its six questions here,
# which is what stops the shelf drifting back to cell-reading.
HARD_DEVICES = ['one_item_servings_mcq', 'least_satisfied',
                'shortfall_after_fixed_mcq', 'twin_condition', 'weighted_mean']


def as_mcq(item, rng):
    """Wrap a typed-answer item as a four-option MCQ around its own key.

    The key is untouched; the three distractors are the usual wrong first moves
    for a numeric DI answer -- off by one step, the unit error, and the total
    where the question wanted a difference. Duplicates are dropped, which is why
    the deltas are spread rather than adjacent.
    """
    key = int(item['answerText'])
    out, seen = [], {str(key)}
    for d in (1, -1, 2, -2, 10, -10, 100, -100, 3, -3):
        v = key + d
        if v >= 0 and str(v) not in seen:
            seen.add(str(v))
            out.append(fmt_int(v))
        if len(out) == 3:
            break
    assert len(out) == 3, 'could not build three distractors for %r' % key
    q = dict(item)
    q.pop('answerText', None)
    q['options'] = [fmt_int(key)] + out
    q['answer'] = 0
    return q


def pool_for(table):
    """Every device this caselet can attempt, in a fixed order."""
    pool = list(MCQ_DEVICES) + list(NUMERIC_DEVICES)
    if table.refs:
        pool += list(REF_DEVICES)
    return pool


def build_block(table, intro, rng, seed_label, wanted=6):
    """Six distinct devices on one table, or a build failure.

    Distinct *devices*, not distinct answers: two questions that both read a
    difference teach nothing, and the shelf that preceded this one was made of
    twelve of those.

    On a threshold caselet the hard devices are placed first, so a paper cannot
    spend all its six questions on read-offs and leave the requirement row
    untouched. On any caselet, two full passes over the pool are made before a
    block is declared short, which is what keeps the weighting balanced.
    """
    pool = pool_for(table)
    hard = [fn for fn in pool if fn.__name__ in HARD_DEVICES]
    soft = [fn for fn in pool if fn.__name__ not in HARD_DEVICES]
    rng.shuffle(hard)
    rng.shuffle(soft)

    if table.refs:
        # The requirement devices go first, not just somewhere in the hard set:
        # they are the only items that use the requirement row, and a soft
        # device can fill the block before the pool ever reaches them.
        refs = [fn for fn in hard if fn.__name__ in HARD_DEVICES and
                fn.__name__ in ('one_item_servings_mcq', 'least_satisfied',
                                'shortfall_after_fixed_mcq')]
        rest = [fn for fn in hard if fn not in refs]
        order = refs + rest + soft
    else:
        # No requirement row, so twin_condition and weighted_mean lead: they are
        # the two that still demand a share or a weight rather than a cell.
        order = hard + soft

    items, used = [], set()
    for _ in range(2):
        for fn in order:
            if len(items) == wanted:
                break
            if fn.__name__ in used:
                continue
            try:
                q = fn(table, rng)
            except Unsupported:
                continue
            used.add(fn.__name__)
            if 'options' not in q:
                q = as_mcq(q, rng)
            q['qtype'] = 'mcq'
            items.append((fn.__name__, q))
        if len(items) == wanted:
            break

    assert len(items) == wanted, '%s carried only %d devices: %s' % (
        seed_label, len(items), [n for n, _ in items])
    if table.refs:
        spent = sum(1 for n, _ in items if n in HARD_DEVICES)
        assert spent >= 2, '%s asked only %d hard devices on a threshold caselet' % (
            seed_label, spent)
    return items


def rotate_to(q, pos):
    """Move the key to option slot `pos`, keeping the distractors' order.

    Every option is text; a rotation only moves it, so an explanation that
    quotes a distractor by its value stays true. No explanation in this bank
    names an option by its letter.
    """
    n = len(q['options'])
    assert n == 4
    shift = (pos - q['answer']) % n
    if not shift:
        return q
    opts = q['options']
    q = dict(q)
    q['options'] = [opts[(i - shift) % n] for i in range(n)]
    q['answer'] = pos
    return q


def table_figure(table, caption):
    """The exhibit this caselet's grid is drawn as, in the bank's shape.

    The grid is printed in the passage as well: `tools/di_sets/verify.py` reads
    it back out of the text, which is what makes each key re-derivable from the
    passage a candidate sees. What the figure adds is the joint -- a candidate
    should not have to rebuild a nine-column grid in their head to compare one
    column of it with another, and every device on these caselets does exactly
    that kind of comparison.
    """
    cols = [table.rowhead] + list(table.cols)
    rows = [[lab] + [fmt_int(v) for v in vals] for lab, vals in table.rows]
    rows += [[lab] + [fmt_int(v) for v in vals] for lab, vals in table.refs]
    return {
        'kind': 'data-table',
        'spec': {
            'columns': cols,
            'rows': rows,
            'alt': '%s: %d rows over the columns %s.' % (
                caption.rstrip('.:'), len(rows), ', '.join(cols[1:])),
            'caption': caption,
        },
        'caption': caption,
    }


def bank_item(qid, device, item, passage, difficulty, figure=None):
    out = {
        'id': qid,
        'section': 'QADI',
        'qtype': 'mcq',
        'topic': 'Data Interpretation',
        'difficulty': difficulty,
        'prompt': item['prompt'],
        'options': item['options'],
        'answer': item['answer'],
        'explanation': item['explanation'],
        'shortcut': item['shortcut'],
        'trap': item['trap'],
        'passage': passage,
        'tags': ['Data Interpretation'] + list(item.get('tags', [])[1:]) + ['device:' + device],
    }
    if figure:
        out['figures'] = figure
    return out


def main():
    # A fixed permutation, so the file is reproducible and the caselets are not
    # shared between papers.
    order = list(range(len(CASELETS)))
    random.Random(20261205).shuffle(order)
    picked = [CASELETS[i] for i in order]

    need = 10 * 3 + 3
    assert len(picked) >= need, 'need %d caselets, have %d' % (need, len(picked))

    bank, papers = {}, []
    cursor = 0

    for p in range(1, 11):
        paper_caselets = picked[cursor:cursor + 3]
        cursor += 3
        pid = 'di18-%02d' % p
        sections, ids_all = [], []
        rng = random.Random(1000 + p)
        for b, caselet in enumerate(paper_caselets, start=1):
            table = caselet['table']
            passage = caselet['intro'] + '\n\n' + table.text()
            figure = table_figure(table, caselet['intro'].split('.')[0] + '.')
            items = build_block(table, caselet['intro'], rng, '%s block %d' % (pid, b))
            qids = []
            # Six keys spread over four slots without a fixed pattern: a block
            # that always runs A B C D A B is guessable without the table.
            slots = (list(range(4)) + [rng.randrange(4), rng.randrange(4)])
            rng.shuffle(slots)
            for j, (device, item) in enumerate(items):
                qid = '%s-q%02d' % (pid, (b - 1) * 6 + j + 1)
                # Slot the key round A-D inside the block, so six keys cannot
                # sit in one position and be guessed without reading the table.
                item = rotate_to(item, slots[j])
                bank[qid] = bank_item(qid, device, item, passage,
                                      'IPMAT Indore - exam standard', figure)
                qids.append(qid)
            ids_all += qids
            sections.append({
                'key': 'b%d' % b,
                'short': 'DI-%d' % b,
                'label': caselet['title'] if 'title' in caselet else _label(caselet),
                'qtype': 'mcq',
                'count': 6,
                'durationMin': 10,
                'questionIds': qids,
                'caselet': caselet['key'],
            })
        papers.append({
            'id': pid,
            'title': 'DI Paper %02d' % p,
            'subtitle': _subtitle(paper_caselets),
            'durationMin': 30,
            'ids': ids_all,
            'sections': sections,
            'caselets': [c['key'] for c in paper_caselets],
        })

    for d in range(1, 4):
        caselet = picked[cursor]
        cursor += 1
        pid = 'di6-%02d' % d
        rng = random.Random(2000 + d)
        table = caselet['table']
        passage = caselet['intro'] + '\n\n' + table.text()
        figure = table_figure(table, caselet['intro'].split('.')[0] + '.')
        items = build_block(table, caselet['intro'], rng, '%s' % pid)
        qids = []
        slots = (list(range(4)) + [rng.randrange(4), rng.randrange(4)])
        rng.shuffle(slots)
        for j, (device, item) in enumerate(items):
            qid = '%s-q%02d' % (pid, j + 1)
            item = rotate_to(item, slots[j])
            bank[qid] = bank_item(qid, device, item, passage,
                                  'IPMAT Indore - exam standard', figure)
            qids.append(qid)
        papers.append({
            'id': pid,
            'title': 'DI Drill %02d' % d,
            'subtitle': _label(caselet),
            'durationMin': 10,
            'ids': qids,
            'sections': [{
                'key': 'b1',
                'short': 'DI',
                'label': _label(caselet),
                'qtype': 'mcq',
                'count': 6,
                'durationMin': 10,
                'questionIds': qids,
                'caselet': caselet['key'],
            }],
            'caselets': [caselet['key']],
        })

    assert len(bank) == 10 * 18 + 3 * 6, len(bank)
    assert cursor == need, cursor
    _write(bank, papers)
    print('wrote %s  (%d questions, %d papers)' % (OUT, len(bank), len(papers)))


def _label(caselet):
    """A readable block name, taken from the caselet's own key."""
    return caselet['key'].replace('-', ' ').replace('_', ' ').title()


def _subtitle(paper_caselets):
    return ' \u00b7 '.join(_label(c) for c in paper_caselets)


def _write(bank, papers):
    body = []
    body.append('/*')
    body.append(' * ORBIT DI \u2014 ten 18-question papers and three 6-question drills')
    body.append(' *')
    body.append(' * Built from the IPMAT Indore 2026 paper in Drive (Q41-45, the nutrition')
    body.append(' * caselet: a grid with a requirement row, asked for thresholds, minimum')
    body.append(' * servings and shortfalls), from the IMS Advanced DI library (count with two')
    body.append(' * conditions, "the minimum is at most", chart times distribution, composite')
    body.append(' * cost) and from the Mains Mixed DI library (rank on a derived total, a')
    body.append(' * stated total in the stem, the perturbation item).')
    body.append(' *')
    body.append(' * Every answer was computed from the table printed in the question stem by')
    body.append(' * tools/di_sets/, and tools/di_sets/verify.py re-parses that printed table')
    body.append(' * and re-derives every key with its own arithmetic. The data is synthetic;')
    body.append(' * no source figure is reproduced.')
    body.append(' *')
    body.append(' * This file replaces the six 12-question DI sectionals, which were withdrawn')
    body.append(' * as not exam-standard. It is otherwise additive: it appends two shelves to')
    body.append(' * Practice -> LRDI and pushes papers into them.')
    body.append(' */')
    body.append('(function () {')
    body.append('  var DATA = window.ORBIT_MOCK_DATA;')
    body.append('  if (!DATA) return; // built after mock-data.js; absent only in a partial build')
    body.append('  DATA.bank = DATA.bank || {};')
    body.append('')
    body.append('  var BANK = ' + json.dumps(bank, ensure_ascii=True, indent=1) + ';')
    body.append('')
    body.append('  var PAPERS = ' + json.dumps(papers, ensure_ascii=True, indent=1) + ';')
    body.append('')
    body.append('  /* --------------------------------------------------------------------')
    body.append('   * Merge. Additive only: an id that already exists is left untouched.')
    body.append('   * ------------------------------------------------------------------ */')
    body.append('  var added = 0;')
    body.append('  for (var qid in BANK) {')
    body.append('    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;')
    body.append('    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }')
    body.append('  }')
    body.append('')
    body.append('  DATA.practice = DATA.practice || [];')
    body.append('  var stream = null;')
    body.append('  for (var i = 0; i < DATA.practice.length; i++) {')
    body.append("    if (DATA.practice[i].stream === 'LRDI') { stream = DATA.practice[i]; break; }")
    body.append('  }')
    body.append('  if (!stream) {')
    body.append("    stream = { id: 'lrdi', stream: 'LRDI', title: 'Logic & Data Interpretation', groups: [] };")
    body.append('    DATA.practice.push(stream);')
    body.append('  }')
    body.append('  stream.groups = stream.groups || [];')
    body.append('')
    body.append('  function shelfFor(name, blurb) {')
    body.append('    for (var g = 0; g < stream.groups.length; g++) {')
    body.append('      if (stream.groups[g].group === name) return stream.groups[g];')
    body.append('    }')
    body.append('    var made = { group: name, blurb: blurb, items: [] };')
    body.append('    stream.groups.push(made);')
    body.append('    return made;')
    body.append('  }')
    body.append('')
    body.append('  function push(shelf, paper) {')
    body.append('    var exists = shelf.items.some(function (it) { return it.id === paper.id; });')
    body.append('    if (exists) return;')
    body.append('    shelf.items.push({')
    body.append('      id: paper.id,')
    body.append("      kind: 'practice',")
    body.append('      // Sectionals in every sense except length, so the Sectional tab')
    body.append('      // lists them without the length floor being lowered for everything.')
    body.append('      shortSectional: true,')
    body.append("      blocks: ['di'],")
    body.append("      stream: 'LRDI',")
    body.append('      title: paper.title,')
    body.append('      subtitle: paper.subtitle,')
    body.append('      questionCount: paper.ids.length,')
    body.append('      durationMin: paper.durationMin,')
    body.append("      subject: 'LRDI',")
    body.append("      category: 'LRDI',")
    body.append("      subcategory: 'Data interpretation',")
    body.append("      subtopicGroup: 'Sectional Set',")
    body.append('      correct: 4,')
    body.append('      negative: 1,')
    body.append('      negativeSA: 0,')
    body.append('      locked: false,')
    body.append("      note: 'Three caselets, six questions each. Every item needs the table ' +")
    body.append("            'read as a whole: a threshold, a bound or a derived column, never a ' +")
    body.append("            'single cell.',")
    body.append("      difficulty: 'IPMAT Indore level \\u00b7 DI \\u00b7 advanced',")
    body.append('      sections: paper.sections.map(function (sec) {')
    body.append('        return {')
    body.append('          key: sec.key,')
    body.append('          short: sec.short,')
    body.append('          label: sec.label,')
    body.append("          qtype: 'mcq',")
    body.append('          count: sec.count,')
    body.append('          durationMin: sec.durationMin,')
    body.append('          questionIds: sec.questionIds')
    body.append('        };')
    body.append('      })')
    body.append('    });')
    body.append('  }')
    body.append('')
    body.append('  var shelf18 = shelfFor(' + json.dumps(GROUP18) + ', ' + json.dumps(BLURB18) + ');')
    body.append('  var shelf6 = shelfFor(' + json.dumps(GROUP6) + ', ' + json.dumps(BLURB6) + ');')
    body.append('  PAPERS.forEach(function (paper) {')
    body.append("    push(paper.ids.length === 18 ? shelf18 : shelf6, paper);")
    body.append('  });')
    body.append('')
    body.append('  // Exposed for the content probe: what this file actually contributed, so a')
    body.append('  // silent failure to merge is visible rather than an empty shelf.')
    body.append('  window.ORBIT_DI_SETS = {')
    body.append('    papers: PAPERS.length,')
    body.append('    questions: added,')
    body.append('    long: PAPERS.filter(function (p) { return p.ids.length === 18; }).length,')
    body.append('    short: PAPERS.filter(function (p) { return p.ids.length === 6; }).length')
    body.append('  };')
    body.append('})();')
    body.append('')
    OUT.write_text('\n'.join(body), encoding='utf-8')


if __name__ == '__main__':
    main()
