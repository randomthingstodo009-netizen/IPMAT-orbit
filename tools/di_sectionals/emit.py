"""Emit src/di-sectionals.js from di_questions.py.

The output is an additive module in the same style as src/varc-rc-sets.js: it
registers one new shelf on Practice -> LRDI and pushes six sets into it, without
reading, moving or rewriting any existing group, paper or bank item.

Each set is two data sets, and the split is the point:

    data set 1  ->  six short-answer items (typed into the number pad)
    data set 2  ->  six multiple-choice items

so a candidate works one chart by typing numbers and then a second chart by
picking options, which is the shape the student asked for and the shape the
sections of the real paper take.
"""

import json
from pathlib import Path

import di_questions as Q

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'src' / 'di-sectionals.js'

GROUP = 'Data Interpretation \u2014 12-Question Sectional Sets'
BLURB = ('Two data sets per paper: six typed answers on the first, six options on the second. '
         '19 minutes, +4 / \u22121, short answers carry no penalty.')

# id, title, subtitle, note, and the two data sets the twelve questions come from.
SETS = [
    {
        'id': 'di-sectional-01',
        'title': 'DI Sectional 01 \u2014 Applications & Railway Zones',
        'subtitle': 'Two charts of applications and shortlist rates, then six zones of punctuality',
        'note': ('First data set is a bar chart of applications with a second table of shortlist '
                 'rates: a column total, a row total, a two-cell difference, a rank across column '
                 'totals, a percentage applied row by row and a group ratio. Second data set '
                 'derives the late column from the two given columns, then asks for a share of '
                 'late trains, a difference, a count above a threshold, a perturbation at '
                 'constant punctuality and a pooled percentage.'),
        'sa': 'Applications to four institutes',
        'mcq': 'Trains run and on time, six zones',
    },
    {
        'id': 'di-sectional-02',
        'title': 'DI Sectional 02 \u2014 Generation & Retail Formats',
        'subtitle': 'Capacity converted through a load factor, then revenue per store and per square foot',
        'note': ('First data set converts installed capacity through a plant load factor and then '
                 'through auxiliary consumption - the same two-stage conversion the source library '
                 'uses - before ranking on delivered output and taking a ratio between two '
                 'converted values. Second data set is the retail table where the ranking flips: '
                 'the largest revenue has neither the highest revenue per store nor the highest '
                 'revenue per square foot, and one channel has no stores at all.'),
        'sa': 'Installed capacity and load factors',
        'mcq': 'Revenue, stores and floor area',
    },
    {
        'id': 'di-sectional-03',
        'title': 'DI Sectional 03 \u2014 Hospital & Monsoon',
        'subtitle': 'A pie of patients against bed days, then rainfall departures and reservoir storage',
        'note': ('First data set is a pie needing the stated total before it yields counts, then '
                 'pooled and per-department rates against a bed count - the difference between an '
                 'average of averages and a pooled average is the whole item. Second data set '
                 'measures each state against its own normal, so the largest shortfall in '
                 'millimetres is not the largest departure, and storage has to be converted to '
                 'volume before two states can be compared.'),
        'sa': 'Patients and bed days',
        'mcq': 'Rainfall against normal, reservoir storage',
    },
    {
        'id': 'di-sectional-04',
        'title': 'DI Sectional 04 \u2014 Agriculture & Telecom',
        'subtitle': 'Area against yield by crop, then subscribers against ARPU',
        'note': ('First data set is the classic area x yield grid: the best yield is not the '
                 'largest output, and the ranking changes when the crop row changes. Second data '
                 'set makes revenue a product of two columns, so the circle with the highest ARPU '
                 'earns least; the counting item intersects two conditions rather than adding '
                 'them, and the perturbation multiplies 0.75 by 1.20 rather than subtracting.'),
        'sa': 'Area by crop and yield per hectare',
        'mcq': 'Subscribers and average revenue per user',
    },
    {
        'id': 'di-sectional-05',
        'title': 'DI Sectional 05 \u2014 Port Cargo & Vehicles',
        'subtitle': 'Tonnage against rate per tonne, then a dual-pie production mix',
        'note': ('First data set prices four cargo categories at four rates, so the port handling '
                 'the most tonnage is not the port earning the most; inside one category a shared '
                 'rate lets the tonnages be compared directly, and across categories it does not. '
                 'Second data set is a dual pie on a stated total, where the revenue share of a '
                 'type differs from its production share and the average price has to be weighted '
                 'by volume.'),
        'sa': 'Cargo tonnage and revenue per tonne',
        'mcq': 'Production by type and by fuel',
    },
    {
        'id': 'di-sectional-06',
        'title': 'DI Sectional 06 \u2014 Placements & Municipal Waste',
        'subtitle': 'Two percentages in sequence, twice: placements, then segregation and processing',
        'note': ('Both data sets turn on a percentage cascade, which is the device the advanced '
                 'source uses most: the placement rate over a whole batch compounds appeared and '
                 'placed, and the overall processing rate compounds segregation and processing. '
                 'In each case the stated single figure is offered as an option, because reading '
                 'one stage as the whole is the error the item is built to catch.'),
        'sa': 'Graduates, appeared, placed, offers',
        'mcq': 'Waste generated, segregated, processed',
    },
]

# The twelve ids of a set, in exam order: the six typed items first.
def ids_for(n):
    return ['di%d-sa-%d' % (n, i) for i in range(1, 7)] + \
           ['di%d-mcq-%d' % (n, i) for i in range(1, 7)]


def js(obj):
    return json.dumps(obj, ensure_ascii=True, indent=2)


# ---------------------------------------------------------------------------
# Answer-position balance
#
# Six MCQs per set is a short block, so a slot holding three of the six keys is
# guessable without reading the chart. The authored order is kept wherever it is
# already even, and where it is not, the whole option list is rotated by a fixed
# amount -- which moves the key without reordering the distractors relative to
# each other, so an explanation that names a distractor by its value stays true.
# No explanation in this bank refers to an option by its letter.
# ---------------------------------------------------------------------------
from collections import Counter

def rotation_for(positions, running):
    """Pick the rotation that leaves the shelf so far most evenly spread.

    A set whose six keys are three-of-a-kind, one, one, one cannot be evened out
    by rotating it -- rotation moves the multiset round the four slots but does
    not change it. What rotation *can* do is stop every such set putting its
    triple in the same slot, so the shelf as a whole is balanced. `running`
    counts the keys already placed by earlier sets.
    """
    best, best_cost = 0, None
    for r in range(4):
        total = Counter(running)
        total.update((p + r) % 4 for p in positions)
        cost = max(total.values()) - min(total.values())
        if best_cost is None or cost < best_cost:
            best, best_cost = r, cost
    return best


def rotate(q, r):
    """Rotate the option list by r places, keeping the key on the same text."""
    if not r:
        return q
    opts = q['options']
    n = len(opts)
    new = [opts[(i - r) % n] for i in range(n)]
    q = dict(q)
    q['options'] = new
    q['answer'] = (q['answer'] + r) % n
    return q


def main():
    bank = {}
    for qid in Q.ORDER:
        bank[qid] = Q.BANK[qid]

    # Balance the MCQ keys across the six sets. The rotations are also balanced
    # across each set's own six where that is possible at all.
    running = Counter()
    for n in range(1, 7):
        ids = ['di%d-mcq-%d' % (n, i) for i in range(1, 7)]
        r = rotation_for([bank[i]['answer'] for i in ids], running)
        if r:
            for i in ids:
                bank[i] = rotate(bank[i], r)
        running.update(bank[i]['answer'] for i in ids)

    sets_js = []
    for n, meta in enumerate(SETS, start=1):
        ids = ids_for(n)
        missing = [i for i in ids if i not in bank]
        assert not missing, 'set %d missing %s' % (n, missing)
        sets_js.append({
            'id': meta['id'],
            'title': meta['title'],
            'subtitle': meta['subtitle'],
            'note': meta['note'],
            'durationMin': 19,
            'ids': ids,
            'first': meta['sa'],
            'second': meta['mcq'],
        })

    assert len(bank) == 72, len(bank)

    body = []
    body.append('/*')
    body.append(' * ORBIT DI SECTIONALS \u2014 six 12-question data-interpretation sets')
    body.append(' *')
    body.append(' * Built from the two IMS libraries in Drive rather than invented: the')
    body.append(' * `MAINS MIXED DI` paper (chart pairs, a stated total, the perturbation item)')
    body.append(' * and `Advanced DI 1` / `DI 5` (two linked charts, count-of-X across a panel,')
    body.append(' * derived ratios, minimum and maximum bounds). Every question shape in these')
    body.append(' * sets is one of the devices those papers use, and each bank item records the')
    body.append(' * device in its tags so the mapping can be checked.')
    body.append(' *')
    body.append(' * Each set is TWO data sets, as asked: the first carries all six short-answer')
    body.append(' * items and the second all six multiple-choice items, so the qtype changes once,')
    body.append(' * at the boundary between the two charts.')
    body.append(' *')
    body.append(' * Every answer here was computed from the same table that is printed in the')
    body.append(' * question stem, by tools/di_sectionals/, so a key cannot drift from the data')
    body.append(' * it claims to read. The data is synthetic; no source figure is reproduced.')
    body.append(' *')
    body.append(' * This file is additive. It creates one shelf on Practice -> LRDI and pushes into')
    body.append(' * it; no existing group, paper or bank item is read, moved or rewritten.')
    body.append(' */')
    body.append('(function () {')
    body.append('  var DATA = window.ORBIT_MOCK_DATA;')
    body.append('  if (!DATA) return; // built after mock-data.js; absent only in a partial build')
    body.append('  DATA.bank = DATA.bank || {};')
    body.append('')
    body.append('  var BANK = ' + js(bank) + ';')
    body.append('')
    body.append('  var SETS = ' + js(sets_js) + ';')
    body.append('')
    body.append('  /* ---------------------------------------------------------------------')
    body.append('   * Merge. Additive only: an id that already exists is left untouched.')
    body.append('   * ------------------------------------------------------------------- */')
    body.append('  var added = 0;')
    body.append('  for (var qid in BANK) {')
    body.append('    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;')
    body.append('    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }')
    body.append('  }')
    body.append('')
    body.append('  DATA.practice = DATA.practice || [];')
    body.append('  var stream = null;')
    body.append('  for (var i = 0; i < DATA.practice.length; i++) {')
    # Data interpretation sits in the LRDI section, which is where a student
    # looks for it and where IPMAT Indore examines it.
    body.append("    if (DATA.practice[i].stream === 'LRDI') { stream = DATA.practice[i]; break; }")
    body.append('  }')
    body.append('  if (!stream) {')
    body.append("    stream = { id: 'lrdi', stream: 'LRDI', title: 'Logic & Data Interpretation', groups: [] };")
    body.append('    DATA.practice.push(stream);')
    body.append('  }')
    body.append('  stream.groups = stream.groups || [];')
    body.append('')
    body.append('  var GROUP = ' + json.dumps(GROUP) + ';')
    body.append('  var BLURB = ' + json.dumps(BLURB) + ';')
    body.append('')
    body.append('  // Appended last, so the five topic areas keep the order students already know.')
    body.append('  var shelf = null;')
    body.append('  for (var g = 0; g < stream.groups.length; g++) {')
    body.append('    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }')
    body.append('  }')
    body.append('  if (!shelf) {')
    body.append('    shelf = { group: GROUP, blurb: BLURB, items: [] };')
    body.append('    stream.groups.push(shelf);')
    body.append('  }')
    body.append('')
    body.append('  SETS.forEach(function (set) {')
    body.append('    var exists = shelf.items.some(function (it) { return it.id === set.id; });')
    body.append('    if (exists) return;')
    body.append('    shelf.items.push({')
    body.append('      id: set.id,')
    body.append("      kind: 'practice',")
    # These are full-section papers that happen to be short, so the Sectional
    # tab is told to list them: it otherwise only takes 25+ question papers.
    body.append('      shortSectional: true,')
    body.append("      blocks: ['di'],")
    body.append("      stream: 'LRDI',")
    body.append('      title: set.title,')
    body.append('      subtitle: set.subtitle,')
    body.append('      questionCount: set.ids.length,')
    body.append('      durationMin: set.durationMin,')
    body.append("      subject: 'LRDI',")
    body.append("      category: 'LRDI',")
    body.append("      subcategory: 'Data interpretation',")
    body.append("      // Becomes the topic chip; topicKey() truncates past 34 characters.")
    body.append("      subtopicGroup: 'Sectional Set',")
    body.append('      correct: 4,')
    body.append('      negative: 1,')
    body.append('      negativeSA: 0,')
    body.append('      locked: false,')
    body.append('      note: set.note,')
    body.append("      difficulty: 'IPMAT Indore level \\u00b7 DI sectional \\u00b7 6 SA + 6 MCQ',")
    body.append('      // Two sections, declared in exam order, so the block reads SA first and')
    body.append('      // MCQ second the way a candidate would meet it.')
    body.append('      sections: [')
    body.append('        {')
    body.append("          key: 'sa',")
    body.append("          short: 'SA',")
    body.append('          label: set.first,')
    body.append("          qtype: 'sa',")
    body.append('          count: 6,')
    body.append('          durationMin: set.durationMin,')
    body.append('          questionIds: set.ids.slice(0, 6)')
    body.append('        },')
    body.append('        {')
    body.append("          key: 'mcq',")
    body.append("          short: 'MCQ',")
    body.append('          label: set.second,')
    body.append("          qtype: 'mcq',")
    body.append('          count: 6,')
    body.append('          durationMin: set.durationMin,')
    body.append('          questionIds: set.ids.slice(6)')
    body.append('        }')
    body.append('      ]')
    body.append('    });')
    body.append('  });')
    body.append('')
    body.append('  // Exposed for the content probe: what this file actually contributed, so a')
    body.append('  // silent failure to merge is visible rather than an empty shelf.')
    body.append('  window.ORBIT_DI_SECTIONALS = { sets: SETS.length, questions: added };')
    body.append('})();')
    body.append('')

    OUT.write_text('\n'.join(body), encoding='utf-8')
    print('wrote %s  (%d questions, %d sets)' % (OUT, len(bank), len(sets_js)))


if __name__ == '__main__':
    main()
