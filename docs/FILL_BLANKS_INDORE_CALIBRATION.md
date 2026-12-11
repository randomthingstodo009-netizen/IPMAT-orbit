# Fill in the blanks: what IPMAT Indore actually asks

Measured from the eight Indore papers already in this repository
(`tools/pypapers/indore2019.py` … `indore2026.py`, VARC section). The census below
is reproducible with:

    python3 - <<'PY'
    import sys, importlib
    from collections import Counter
    sys.path.insert(0, 'tools/pypapers')
    rows = []
    for y in range(2019, 2027):
        m = importlib.import_module('indore%d' % y)
        for q in getattr(m, 'VARC_MCQ', []):
            if '____' in q.get('prompt', ''):
                rows.append((y, q))
    print(len(rows))
    print(Counter(q['topic'] for y, q in rows))
    PY

## The census

125 blank-based items across eight papers — 13 to 17 in every paper, year on year.

| family | items | share |
|---|---|---|
| Vocabulary in context | 46 | 37% |
| Idioms & phrases | 38 | 30% |
| Paragraph completion | 27 | 22% |
| Sentence completion | 13 | 10% |

Not one item in eight years is a literary-register blank of the kind ("the memoir is
____ about its own unreliability"). That register is what an Indian MBA entrance of a
different school tests. Indore tests three things: **whether you know the fixed
expression**, **whether you can place a word in its context**, and **whether you can
follow an argument far enough to write its ending**.

## The four shapes, in the exam's own terms

### 1. Idioms and phrasal verbs — 38 items, one blank

- Stem: about 23 words, a single sentence, blank usually at or near the end.
- Options: short verb phrases, about 3 words.
- The distractors are the exam's signature move: **malformed variants of the same
  idiom**, differing by one preposition or one noun.

```
After all the alliances and arithmetic, the party is likely to ____ a majority.
  (a) scrape through  (b) scrape together  (c) tape together  (d) shape together
```
Two real idioms, two inventions, and one preposition doing the whole job.
The same trick appears in "pass muster / past muster / pass most errors" and
"hang in there / hang in up there / hang on there".

Some items instead ask for the idiom that fits a described situation, with four
different idioms competing on meaning rather than on form ("play it by ear" against
"face the music", "break the ice", "count on my fingers").

### 2. Vocabulary in context — 46 items, usually three blanks

- 31 of the 46 have exactly three blanks, 6 have two, 7 have one, 2 have four.
- Stem: about 43 words, often two clauses set against each other with "while".
- Options: **comma-separated triples**, one word per blank, in blank order:

```
One who is ____ gets on with his job in spite of obstacles, while the one who is
____ hardly shows any progress. The latter spends all his time ____ his troubles.
  (a) artful, doubtful, speaking     (b) assiduous, querulous, whining
  (c) hardworking, dishonest, gossiping  (d) hotheaded, scared, crying
```

Every option is grammatically possible. The item is settled by the contrast between
the two clauses and by the register of the third verb. Distractors are same-register
near-misses, and often the wrong word is wrong only because the *second* blank
breaks the contrast the first one set up.

### 3. Paragraph completion — 27 items, one blank

- Stem: about **79 words**, a short paragraph.
- The blank is a whole sentence, placed at the beginning (a topic sentence), in the
  middle (a link in the argument), or at the end (the conclusion).
- Options: full sentences averaging 16 words.

The answer has to continue the paragraph's own argument. Distractors are usually
true statements that belong to a different paragraph — they are about the same
subject but make a different move.

### 4. Sentence completion — 13 items

Split between one blank (7) and three blanks (6), about 30 words, short phrase
options. The one-blank items are phrasal: "put up with him", "usher in",
"to have it appraised".

## What this means for the shelf

The shelf's first four sets were written to a literary register with semicolon
triples. Measured against the papers above, that is the wrong target: it puts a
vocabulary the exam does not use in front of a student who is sitting the exam.

Sets 05 onward are therefore built to the census:

| sets | shape | built as |
|---|---|---|
| 05–08 | one blank | idioms, phrasal verbs and vocabulary in context, phrase options |
| 09–12 | two blanks | comma pairs, the exam's own two-word format |
| 13–16 | three blanks | comma triples, the exam's dominant shape |
| 17–20 | paragraph | 79-word stems, whole-sentence options |

Every item still carries the signal in its explanation, because the exam's
explanations for these items name the fixed expression or the contrast that decides
them, and a student who only learns the answer to one sentence learns nothing.
