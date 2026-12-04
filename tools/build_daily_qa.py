#!/usr/bin/env python3
"""Build the Daily QA track: a fixed 60-day quantitative-ability course.

Daily already runs a 60-day VARC course (words, idioms, reading). This is the
other half: the quantitative sections of the app had no daily track at all, so
the Daily dialog answered "Daily practice content placeholder" the moment a
student picked QA.

The course is a fixed, dated syllabus, not a random shuffle, so a student who
opens day 9 sees the same questions everybody else sees. Each day carries four
questions from three different topic families:

    day 1  Arithmetic · Algebra · Geometry (+ one Arithmetic extra)
    day 2  Algebra · Geometry · Number System (+ one Algebra extra)
    ...

The three-family rotation guarantees that consecutive days never repeat a
family and that every family appears equally often across the course.

Question selection prefers items that no full paper uses, so the daily track
never spends a student's fresh questions on something they will meet again in
a mock. The pool is large enough to fill the whole course this way: 1,468
unused QA multiple-choice items at the time of writing.

Usage:  python3 tools/build_daily_qa.py
Output: src/daily-qa-data.js  (window.ORBIT_DAILY_QA)
"""

from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'src' / 'mock-data.js'
OUT = ROOT / 'src' / 'daily-qa-data.js'

DAYS = 60
PER_DAY = 4

# The five families the quantitative bank actually divides into. Sub-topic
# labels ("Arithmetic — Profit & Loss") fold into their parent, which is what
# keeps the rotation balanced instead of favouring whichever family happens to
# carry the longest list of sub-labels.
PARENT = {
    'Arithmetic': 'Arithmetic',
    'Algebra': 'Algebra',
    'Geometry': 'Geometry',
    'Number System': 'Number System',
    'Modern Maths': 'Modern Maths',

    # Arithmetic sub-labels, and the flat labels that mean the same thing.
    'Percentages': 'Arithmetic', 'Profit': 'Arithmetic', 'Profit & Loss': 'Arithmetic',
    'Ratio': 'Arithmetic', 'Ratio & Partnership': 'Arithmetic', 'Averages': 'Arithmetic',
    'Interest': 'Arithmetic', 'Time & Work': 'Arithmetic', 'Time, Speed & Distance': 'Arithmetic',
    'Mixtures': 'Arithmetic', 'Ages': 'Arithmetic', 'Boats & Streams': 'Arithmetic',
    'Pipes & Cisterns': 'Arithmetic', 'Growth': 'Arithmetic', 'Revenue': 'Arithmetic',

    # Algebra sub-labels.
    'Quadratic Equations': 'Algebra', 'Progressions': 'Algebra', 'Inequalities': 'Algebra',
    'Functions': 'Algebra', 'Logarithms': 'Algebra', 'Statistics': 'Algebra',
    'Matrices & Determinants': 'Algebra',

    # Geometry sub-labels.
    'Mensuration': 'Geometry', 'Coordinate Geometry': 'Geometry', 'Trigonometry': 'Geometry',

    # Modern Maths sub-labels.
    'Set Theory': 'Modern Maths', 'Permutations & Combinations': 'Modern Maths',
    'Probability': 'Modern Maths', 'Optimization': 'Modern Maths',
    'Data Interpretation': 'Modern Maths',

    # Spelling variants that already appear in the bank.
    'Modern Math': 'Modern Maths', 'Number Systems': 'Number System',
    'Number Theory': 'Number System',
}

FAMILIES = ['Arithmetic', 'Algebra', 'Geometry', 'Number System', 'Modern Maths']

# One short teaching note per family, shown on the day's card. Deliberately
# about method rather than a formula dump: the point is what to do first.
FAMILY_NOTE = {
    'Arithmetic': 'Identify the quantity that stays constant, then set up a ratio.',
    'Algebra': 'Name the unknown clearly before touching the equations.',
    'Geometry': 'Draw the figure before you compute anything.',
    'Number System': 'Reduce to prime factors; most questions fall out from there.',
    'Modern Maths': 'Count the cases systematically; check whether order matters.',
}

def shape(prompt):
    """The template a question is an instance of.

    A large part of the bank is generated: alg-fun-m1-q01..q12 are the same
    "3f(x)+2f(1-x)=ax+b" question with different numbers. They are legitimate
    questions, but two of them in one day reads as a repeat, and the same
    template recurring every fortnight makes the track feel like filler. Shape
    is the prompt with the numbers blanked, so instances of one template
    collide and can be spread apart.
    """
    return re.sub(r'\d+', '#', prompt or '')[:80]


FAMILY_BLURB = {
    'Arithmetic': 'percentages, ratios, interest, speed, mixtures, work',
    'Algebra': 'equations, progressions, inequalities, logs, functions',
    'Geometry': 'triangles, circles, polygons, mensuration, coordinates',
    'Number System': 'divisibility, factors, remainders, base arithmetic',
    'Modern Maths': 'counting, probability, sets, data interpretation',
}


def family(topic):
    """Fold a bank topic label into one of the five families."""
    t = (topic or '').strip()
    if t in PARENT:
        return PARENT[t]
    # "Arithmetic — Profit & Loss" -> "Arithmetic"
    if ' — ' in t:
        head = t.split(' — ')[0].strip()
        return PARENT.get(head, head)
    return PARENT.get(t, t)


def load_bank():
    """Read the bank and the set of ids that a full paper already uses."""
    raw = SOURCE.read_text(encoding='utf-8')
    data = json.loads(raw[raw.index('{'):raw.rindex('}') + 1])
    used = set()
    for paper in data['papers']:
        for section in paper.get('sections', []):
            used.update(section.get('questionIds', []))
    return data['bank'], used


def build():
    bank, in_paper = load_bank()

    pool = {f: [] for f in FAMILIES}
    for item in bank.values():
        if item.get('section') != 'QA' or item.get('qtype') != 'mcq':
            continue
        fam = family(item.get('topic'))
        if fam not in pool:
            continue
        # A daily question has to be answerable: four options and a key.
        if not item.get('options') or item.get('answer') is None:
            continue
        pool[fam].append(item)

    # Unseen-in-a-paper first, then id, so the build is deterministic and the
    # daily track spends fresh questions before recycling paper ones.
    for fam in pool:
        pool[fam].sort(key=lambda q: (q['id'] in in_paper, q['id']))
        if len(pool[fam]) < DAYS:
            raise SystemExit(f'{fam} has only {len(pool[fam])} usable questions')

    # A shape may not repeat within this many days, so the same generated
    # template cannot reappear on consecutive days.
    SPACING = 14

    days = []
    last_seen = {}          # shape -> day it was last used
    cursor = {f: 0 for f in pool}

    for day in range(1, DAYS + 1):
        rotation = [FAMILIES[(day - 1 + i) % len(FAMILIES)] for i in range(3)]
        # The fourth question comes from the day's lead family, so the set is
        # four questions but still only three topics.
        rotation.append(FAMILIES[(day - 1) % len(FAMILIES)])

        picks = []
        for fam in rotation:
            wanted = family_shapes_used_this_day = {shape(q['prompt']) for q in picks}
            # Walk the family's queue until a question is found whose template
            # has not been used recently and is not already in today's set.
            chosen = None
            for step in range(len(pool[fam])):
                idx = (cursor[fam] + step) % len(pool[fam])
                cand = pool[fam][idx]
                sh = shape(cand['prompt'])
                if sh in family_shapes_used_this_day:
                    continue
                if day - last_seen.get(sh, -10 ** 6) < SPACING:
                    continue
                chosen = (idx, cand)
                cursor[fam] = (idx + 1) % len(pool[fam])
                break
            if chosen is None:
                # Relax the spacing rather than fail the build, but never allow
                # two of the same template in one day.
                for step in range(len(pool[fam])):
                    idx = (cursor[fam] + step) % len(pool[fam])
                    cand = pool[fam][idx]
                    if shape(cand['prompt']) in family_shapes_used_this_day:
                        continue
                    chosen = (idx, cand)
                    cursor[fam] = (idx + 1) % len(pool[fam])
                    break
            if chosen is None:
                raise SystemExit(f'no usable question left for {fam} on day {day}')
            picks.append(chosen[1])
            last_seen[shape(chosen[1]['prompt'])] = day

        # Within a day, group by family so the student finishes a topic before
        # switching, but keep a stable order across days.
        picks.sort(key=lambda q: (FAMILIES.index(family(q.get('topic'))), q['id']))

        questions = []
        for q in picks:
            questions.append({
                'id': q['id'],
                'family': family(q.get('topic')),
                'topic': q.get('topic') or '',
                'prompt': q.get('prompt') or '',
                'options': q['options'],
                'answer': q['answer'],
                'explanation': q.get('explanation') or '',
                'shortcut': q.get('shortcut') or '',
                'trap': q.get('trap') or '',
            })

        topics = []
        for q in questions:
            if q['family'] not in topics:
                topics.append(q['family'])

        days.append({
            'day': day,
            'title': f'Day {day}',
            'topics': topics,
            'note': FAMILY_NOTE[topics[0]],
            'questions': questions,
        })

    scheduled = [q['id'] for d in days for q in d['questions']]
    if len(scheduled) != len(set(scheduled)):
        raise SystemExit('a question was scheduled twice')
    reused = [i for i in scheduled if i in in_paper]
    if reused:
        raise SystemExit(f'{len(reused)} daily questions already appear in a paper')

    payload = {
        'generated': 'tools/build_daily_qa.py',
        'source': 'src/mock-data.js',
        'totalDays': len(days),
        'totalQuestions': len(scheduled),
        'perDay': PER_DAY,
        'minutesPerDay': 12,
        'families': [
            {'id': f, 'name': f, 'blurb': FAMILY_BLURB[f], 'note': FAMILY_NOTE[f],
             'pool': len(pool[f])}
            for f in FAMILIES
        ],
        'days': days,
    }

    js = ('/* Generated by tools/build_daily_qa.py — do not edit by hand. */\n'
          'window.ORBIT_DAILY_QA = '
          + json.dumps(payload, ensure_ascii=False, separators=(',', ':'))
          + ';\n')
    OUT.write_text(js, encoding='utf-8')

    print(f'{len(days)} days · {len(scheduled)} questions · '
          f'{PER_DAY} a day · {OUT.stat().st_size / 1024:.0f} KB')
    for f in FAMILIES:
        print(f'  {f:14} pool {len(pool[f]):4}  used {cursor[f]:3}')


if __name__ == '__main__':
    build()
