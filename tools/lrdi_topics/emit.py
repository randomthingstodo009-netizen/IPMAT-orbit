"""Emit src/lrdi-topics.js: one shelf per topic on Practice -> LRDI.

Shape, per the request and per the source papers:

    Calendar      2 papers x 25 questions
    Clock         2 papers x 25 questions
    Arrangement   2 papers x 25 questions (planned)

Each paper is a set of named blocks; a block is a passage the reader meets once
plus the questions that hang off it. Every answer in the emitted file was
computed by the generator for that topic -- clock and calendar keys by
`clockcal_model`, arrangement keys by `arrange_model` enumerating every valid
seating. A hand edit would put the key and the passage out of step, which is the
failure this file exists to prevent.

Nothing here is copied from a paper. The *device* is reused, the instance is not.
"""

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# A scratch destination lets tools/lrdi_topics/check_reproducible.py run the
# emitter without rewriting the tracked file it is checking.
OUT = Path(os.environ.get('ORBIT_LRDI_OUT', ROOT / 'src' / 'lrdi-topics.js'))

# shelf name -> blurb. The blurb is what a student reads above the two papers, so
# it says what the papers drill rather than how they were built.
TOPICS = {
    'Calendar': ('Calendar \u2014 2 sets of 25',
                 'Two 25-question calendar sets: weekday of a date, odd days, '
                 'calendar repeats, the century rule, leap counts, and a birth date '
                 'narrowed by two remembered windows. Every key computed from the '
                 'Gregorian cycle.'),
    'Clock': ('Clock \u2014 2 sets of 25',
              'Two 25-question clock sets: angles between the hands, coincidence '
              'and right-angle times, degree sweeps back to a reading, mirror '
              'times, and watches that lose or gain uniformly.'),
    'Blood Relations': ('Blood Relations \u2014 2 sets of 25',
                        'Two 25-question blood-relation sets: cousins, uncles and '
                        'aunts read in both directions, in-laws, a four-generation '
                        'line, and the pairs where only one word is defensible. '
                        'Every key is a walk over the family tree.'),
    'Coding\u2013Decoding': ('Coding\u2013Decoding \u2014 2 sets of 25',
                              'Two 25-question coding sets: fixed letter shifts, '
                              'positional codes, reversals, keyboard neighbours, '
                              'digit codes and letter-value codes, each '
                              'established by an example and then applied. Every '
                              'key is a real cipher run on the word.'),
    'Matrix / Attribute': ('Matrix / Attribute \u2014 2 sets of 25',
                           'Two 25-question sets that alternate between clue '
                           'passages and number tables. Each passage is the '
                           'smallest clue set that leaves exactly one grid, and '
                           'each table has one cell or total missing.'),
    'Dice & Cubes': ('Dice & Cubes \u2014 2 sets of 25',
                      'Two 25-question sets on dice and cubes: opposite faces, '
                      'the third face of a die from two given ones, cubes '
                      'painted and cut, and the faces hidden in a row of dice. '
                      'Every answer is read off the die or counted cube by cube.'),
    'Ranking & Sequence': ('Ranking & Sequence \u2014 2 sets of 25',
                           'Two 25-question sets on ranks and series: both-end '
                           'totals, ranks from the far end, the gap between two '
                           'places, a swap and a middle seat, then arithmetic, '
                           'geometric, square-stepped, interleaved and letter '
                           'series asked for the next term, a distant term, and '
                           'the term that breaks the rule.'),
    'Directions': ('Directions \u2014 2 sets of 25',
                   'Two 25-question direction sets: three-leg walks answered by '
                   'direction, four-leg walks where opposite legs cancel, and '
                   'walks asked for the final facing. Every key is the vector sum '
                   'of the legs.'),
    'Arrangement': ('Seating Arrangement \u2014 2 sets of 25',
                    'Two 25-question arrangement sets: linear rows, circular tables '
                    'facing the centre, floors, and stacking. Every key is the '
                    'property of the whole set of valid arrangements, so "cannot be '
                    'determined" is proved rather than assumed.'),
}


def _bank_item(paper, idx, q, passage, block_no, topic):
    qid = '%s-q%02d' % (paper['id'], idx)
    item = {
        'id': qid,
        'section': 'QADI',
        'qtype': q['qtype'],
        'topic': topic,
        'difficulty': 'IPMAT Indore level - exam standard',
        'prompt': q['prompt'],
        'answerText': str(q['answerText']) if q['qtype'] == 'sa' else
                      q['options'][q['answer']],
        'explanation': q['explanation'],
        'shortcut': q.get('shortcut', ''),
        'trap': q.get('trap', ''),
        'tags': q.get('tags', ['DEDUCE']),
    }
    if q['qtype'] == 'mcq':
        item['options'] = q['options']
        item['answer'] = q['answer']
    if passage:
        item['passage'] = passage
    item['block'] = block_no
    return qid, item


def _passage_for(label, topic, paper_title, indices):
    """The block's opening instruction, and any shared set-up line.

    Only the blocks that genuinely share a passage get one; a calendar block of
    independent weekday items has no set-up, so it carries the instruction line
    alone rather than a fake stem.
    """
    return ('Directions for questions %d to %d: %s'
            % (indices[0], indices[1], label))


# what a paper is made of, used in the subtitle
_WORK = {'Calendar': 'calendar work', 'Clock': 'clock work',
         'Arrangement': 'seating', 'Blood Relations': 'family trees',
         'Directions': 'walks', 'Ranking & Sequence': 'ranks and series',
         'Coding\u2013Decoding': 'ciphers', 'Dice & Cubes': 'dice and cubes',
         'Matrix / Attribute': 'grids and tables'}


def build_paper(spec, topic, paper_no, typed_slot):
    """Turn one spec paper into (bank items, paper entry)."""
    bank = {}
    sections = []
    idx = 0
    qnum = 1
    for bno, block in enumerate(spec['blocks'], start=1):
        label, items = block[0], block[1]
        passage = block[2] if len(block) > 2 else None
        first, last = qnum, qnum + len(items) - 1
        if passage:
            # A seating block prints its clues as the passage, and the direction
            # line only tells the reader how many questions hang off it.
            direction = ('Directions for questions %d to %d: Study the information '
                         'given below and answer the questions that follow.'
                         % (first, last))
            body_text = direction + '\n\n' + passage
        else:
            direction = ('Directions for questions %d to %d: %s.'
                          % (first, last, label))
            body_text = direction
        ids = []
        for j, q in enumerate(items):
            # rotate a typed item into the block so a set is not uniformly MCQ
            if j == typed_slot % len(items) and q['qtype'] == 'mcq' and \
                    _typeable(q):
                q = dict(q)
                q['qtype'] = 'sa'
                q['answerText'] = _sa_text(q['options'][q['answer']])
                q.pop('options', None)
                q.pop('answer', None)
            idx += 1
            qid, item = _bank_item(spec, idx, q, body_text, bno, topic)
            bank[qid] = item
            ids.append(qid)
            qnum += 1
        sections.append({
            'key': 'b%d' % bno,
            'short': 'Block %s' % _roman(bno),
            'label': label,
            'qtype': 'mixed',
            'direction': direction,
            'count': len(ids),
            'durationMin': max(2, len(ids) * 2),
            'questionIds': ids,
        })

    total = sum(s['count'] for s in sections)
    assert total == 25, '%s/%s has %d questions' % (topic, spec['id'], total)
    paper = {
        'id': spec['id'],
        'title': spec['title'],
        'subtitle': '%d blocks of %s | 25 questions | 40 minutes'
                    % (len(sections), _WORK[topic]),
        'note': spec.get('note', ''),
        'topic': topic,
        'sections': sections,
        'questionCount': total,
        'durationMin': 40,
    }
    return bank, paper


def _roman(n):
    return ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'][n - 1]


def _typeable(q):
    """True when the correct option can be typed as a bare number.

    A typed item opens a number pad, so the key must be digits only. Weekdays,
    years and clock strings stay MCQ; a plain count or a degree value can be
    typed.
    """
    return _sa_text(q['options'][q['answer']]) is not None


def _sa_text(text):
    t = str(text).strip()
    if t.endswith('\u00b0'):
        t = t[:-1].strip()
    try:
        float(t)
        return t.rstrip('0').rstrip('.') if '.' in t else t
    except ValueError:
        return None


def _arrangement_specs():
    """Arrangement papers carry their passage on the puzzle, not the block label.

    A seating passage is the clue list; printing it as a one-line "Directions"
    heading would lose every clue, so these blocks are converted here into the
    same shape the calendar papers use.
    """
    import arr_sets
    out = []
    for p in arr_sets.PAPERS:
        blocks = []
        for label, (pz, items) in p['blocks']:
            blocks.append((label, items, pz.passage()))
        out.append({'id': p['id'], 'topic': p['topic'], 'title': p['title'],
                    'note': p.get('note', ''), 'blocks': blocks})
    return out


def main():
    import cal_sets
    import code_sets
    import dice_sets
    import mtx_sets
    import rank_sets
    import rel_sets

    papers = []
    all_bank = {}

    specs = []
    for spec in cal_sets.PAPERS:
        specs.append({'id': spec['id'], 'topic': spec['topic'],
                      'title': spec['title'], 'note': spec.get('note', ''),
                      'blocks': [(label, items, None)
                                 for label, items in spec['blocks']]})
    specs += _arrangement_specs()
    # Blood relations and directions travel in the same shape as calendar: a
    # block is (label, items) or (label, items, passage).
    for module in (rel_sets, rank_sets, code_sets, dice_sets, mtx_sets):
        for spec in module.PAPERS:
            specs.append({'id': spec['id'], 'topic': spec['topic'],
                          'title': spec['title'], 'note': spec.get('note', ''),
                          'blocks': spec['blocks']})

    for n, spec in enumerate(specs, start=1):
        bank, paper = build_paper(spec, spec['topic'], n, typed_slot=2)
        assert not (set(bank) & set(all_bank)), 'duplicate id in %s' % spec['id']
        all_bank.update(bank)
        papers.append(paper)

    assert len(all_bank) == 450, 'expected 450 questions, got %d' % len(all_bank)

    body = _render(all_bank, papers)
    OUT.write_text(body, encoding='utf-8')
    try:
        shown = OUT.relative_to(ROOT)
    except ValueError:
        shown = OUT          # a scratch path from check_reproducible.py
    print('wrote %s: %d papers, %d questions, %d bytes'
          % (shown, len(papers), len(all_bank), len(body)))


def _render(bank, papers):
    L = []
    a = L.append
    a('/*')
    a(' * ORBIT LRDI TOPIC SETS \u2014 two 25-question papers per topic')
    a(' *')
    a(' * Generated by tools/lrdi_topics/emit.py. Do not edit by hand: every answer')
    a(' * here was computed by the generator for its topic. The clock and calendar')
    a(' * keys come from clockcal_model.py (hand angles, odd days, the Gregorian')
    a(' * cycle); the arrangement keys come from arrange_model.py, which enumerates')
    a(' * every valid seating. A hand edit would put a key and its question out of')
    a(' * step, and there is no way to see that by reading the file.')
    a(' */')
    a('')
    a('(function () {')
    a("  var DATA = window.ORBIT_MOCK_DATA;")
    a('  if (!DATA) return;')
    a('')
    a('  var BANK = ' + json.dumps(bank, ensure_ascii=True, indent=1) + ';')
    a('')
    a('  var PAPERS = ' + json.dumps(papers, ensure_ascii=True, indent=1) + ';')
    a('')
    a('  /* ----------------------------------------------------------------')
    a('   * Merge, additive only: an id that already exists is left alone, so')
    a('   * loading this file twice cannot duplicate a question.')
    a('   * -------------------------------------------------------------- */')
    a('  var added = 0;')
    a('  DATA.bank = DATA.bank || {};')
    a('  for (var qid in BANK) {')
    a('    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;')
    a('    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }')
    a('  }')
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
    a('  function shelfFor(name, blurb) {')
    a('    for (var g = 0; g < stream.groups.length; g++) {')
    a('      if (stream.groups[g].group === name) return stream.groups[g];')
    a('    }')
    a('    var made = { group: name, blurb: blurb, items: [] };')
    a('    stream.groups.push(made);')
    a('    return made;')
    a('  }')
    a('')
    for topic, (name, blurb) in TOPICS.items():
        # The local must be a legal JS identifier: "Blood Relations" once produced
        # `var shelfBlood Relations = ...`, which is a syntax error and took the
        # whole merge down with it -- every shelf vanished, including the three
        # that had been working. A shelf name is display text, not a variable.
        ident = 'shelf_' + re.sub(r'[^A-Za-z0-9]', '_', topic)
        a('  var %s = shelfFor(%s, %s);'
          % (ident, json.dumps(name, ensure_ascii=True),
             json.dumps(blurb, ensure_ascii=True)))
    a('')
    a('  var SHELVES = {')
    for i, topic in enumerate(TOPICS):
        ident = 'shelf_' + re.sub(r'[^A-Za-z0-9]', '_', topic)
        a("    '%s': %s%s" % (topic, ident, ',' if i < len(TOPICS) - 1 else ''))
    a('  };')
    a('')
    a('  PAPERS.forEach(function (paper) {')
    a('    var shelf = SHELVES[paper.topic];')
    a('    if (!shelf) return;')
    a('    var exists = shelf.items.some(function (it) { return it.id === paper.id; });')
    a('    if (exists) return;')
    a('    shelf.items.push({')
    a('      id: paper.id,')
    a("      kind: 'practice',")
    a('      // Sectionals in every sense except length, so the Sectional tab lists')
    a('      // them without the length floor being lowered for everything.')
    a('      shortSectional: true,')
    a("      blocks: ['lr'],")
    a("      stream: 'LRDI',")
    a('      title: paper.title,')
    a('      subtitle: paper.subtitle,')
    a('      questionCount: paper.questionCount,')
    a('      durationMin: paper.durationMin,')
    a("      subject: 'LRDI',")
    a("      category: 'LRDI',")
    a("      subcategory: 'Logical reasoning',")
    a("      subtopicGroup: paper.topic,")
    a('      correct: 4,')
    a('      negative: 1,')
    a('      negativeSA: 0,')
    a('      locked: false,')
    a('      note: paper.note,')
    a("      difficulty: 'IPMAT Indore / Rohtak / JIPMAT level \\u00b7 ' + "
      "paper.topic.toLowerCase(),")
    a('      sections: paper.sections.map(function (sec) {')
    a('        return {')
    a('          key: sec.key,')
    a('          short: sec.short,')
    a('          label: sec.label,')
    a("          qtype: 'mixed',")
    a('          direction: sec.direction,')
    a('          count: sec.count,')
    a('          durationMin: sec.durationMin,')
    a('          questionIds: sec.questionIds')
    a('        };')
    a('      })')
    a('    });')
    a('  });')
    a('')
    a('  // Exposed for the content probe: what this file actually contributed, so')
    a('  // a silent failure to merge shows up as an empty shelf rather than as a')
    a('  // page that looks fine.')
    a('  window.ORBIT_LRDI_TOPICS = {')
    a('    papers: PAPERS.length,')
    a('    questions: added,')
    a('    topics: Object.keys(SHELVES).filter(function (k) {')
    a('      return SHELVES[k].items.length > 0;')
    a('    })')
    a('  };')
    a('})();')
    a('')
    return '\n'.join(L)


if __name__ == '__main__':
    main()
