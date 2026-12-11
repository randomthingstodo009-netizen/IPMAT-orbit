# What IPMAT Indore asks, year by year, 2019–2026

Measured from the eight Indore papers in this repository (`tools/pypapers/indore2019.py`
… `indore2026.py`, VARC section). Every number below is reproducible:

    python3 - <<'PY'
    import sys, importlib
    from collections import Counter
    sys.path.insert(0, 'tools/pypapers')
    for y in range(2019, 2027):
        m = importlib.import_module('indore%d' % y)
        rows = [q for q in m.VARC_MCQ if '____' in q['prompt']]
        blanks = Counter(q['prompt'].count('____') for q in rows)
        semi = sum(1 for q in rows if all(';' in o for o in q['options']))
        print(y, len(rows), dict(blanks), 'semicolon options:', semi)
    PY

## 1. How many blanks an item carries

| year | items | 1 blank | 2 blanks | 3 blanks | 4 blanks |
|---|---|---|---|---|---|
| 2019 | 14 | 9 | 2 | 3 | 0 |
| 2020 | 13 | 8 | 0 | 5 | 0 |
| 2021 | 13 | 8 | 1 | 4 | 0 |
| 2022 | 17 | 11 | 0 | 4 | 2 |
| 2023 | 17 | 11 | 2 | 4 | 0 |
| 2024 | 17 | 11 | 0 | 6 | 0 |
| 2025 | 17 | 11 | 1 | 5 | 0 |
| 2026 | 17 | 10 | 1 | 6 | 0 |

What the eight years say:

- **One blank is the floor, not the average.** Eight or more of every paper's items
  are single blanks, and from 2022 it is 10–11 of them.
- **Three blanks is the growth area.** It runs 3, 5, 4, 4, 4, 6, 5, 6 — the last two
  papers carry the heaviest load.
- **Two blanks is nearly extinct.** Two items in 2019, one or none in every year since —
  five papers have zero or one. It survives as an occasional item, not a section.
- **Four blanks happened once**, in 2022, and never again.
- The paper's size rose from 13–14 items to 17 in 2022 and has stayed there.

## 2. How a multi-blank option is printed

This is the finding that matters most for anyone writing practice items, and it is the
one I got wrong at first.

| year | semicolon options | comma options | plain options |
|---|---|---|---|
| 2019 | 0 | 5 | 9 |
| 2020 | 0 | 5 | 8 |
| 2021 | 0 | 5 | 8 |
| 2022 | **6** | 2 | 9 |
| 2023 | **6** | 0 | 11 |
| 2024 | **6** | 0 | 11 |
| 2025 | **6** | 0 | 11 |
| 2026 | **6** | 2 | 9 |

**The exam changed its printing convention in 2022 and has kept it.** Up to 2021 a
multi-blank option was comma-separated; from 2022 it is semicolon-separated:

```
2021  the true situation. The question is one of ____ and ____ at
      (a) timing, money        (b) money, timing

2023  In its early stages, dementia is often ____ from normal ageing ...
      (a) indistinguishable; reversible
      (b) irreversible; manageable
```

So a student sitting the exam now should practise the semicolon form, and the earlier
papers should not be treated as the model for it. Every set in this shelf from here on
uses the semicolon, which is also what the first four sets already did.

## 3. The four families

Counting all 125 items across the eight papers:

| family | items | share | shape |
|---|---|---|---|
| Vocabulary in context | 46 | 37% | usually 3 blanks; same-register near-misses |
| Idioms & phrases | 38 | 30% | 1 blank; distractors are malformed variants |
| Paragraph completion | 27 | 22% | 1 blank; ~79-word stem; whole-sentence options |
| Sentence completion | 13 | 10% | 1 blank, phrasal verbs |

Its year-by-year shape, which is uneven in a way worth seeing:

| family | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|
| Vocabulary in context | 5 | 5 | 7 | 8 | 6 | 6 | 6 | 3 |
| Idioms | 6 | 6 | 4 | 5 | 6 | 7 | **0** | 4 |
| Paragraph completion | 3 | 2 | 2 | 4 | 4 | 4 | 4 | 4 |
| Sentence completion | 0 | 0 | 0 | 0 | 0 | 0 | 7 | 6 |

Two things worth noticing. **2025 has no idiom item at all**, and the same paper has
seven sentence-completion items — the paper simply renamed and reorganised the family
rather than dropping it (its sentence-completion items are phrasal verbs: "put up with
him", "usher in"). And **vocabulary in context is falling** while sentence completion
rises: the exam is moving from "which of these four words fits" towards "which of these
four phrases completes the sentence".

## 4. What the items look like

### One blank, idioms — the distractors are built, not chosen

```
After all the alliances and arithmetic, the party is likely to ____ a majority.
  (a) scrape through   (b) scrape together   (c) tape together   (d) shape together
```
Two real idioms and two inventions, differing by one word or one particle. The same
construction appears in "pass muster / past muster / pass most errors" and
"hang in there / hang in up there / hang on there".

The other one-blank idiom type asks for the idiom that fits a described situation,
with four different idioms competing on meaning rather than on form ("play it by ear"
against "face the music", "break the ice", "count on my fingers").

### Three blanks, vocabulary in context — the clause settles one word, then the next

```
One who is ____ gets on with his job in spite of obstacles, while the one who is ____
hardly shows any progress. The latter spends all his time ____ about his troubles.
  (a) artful, doubtful, speaking      (b) assiduous, querulous, whining
  (c) hardworking, dishonest, gossiping  (d) hotheaded, scared, crying
```
Every option is grammatical. The item is settled by the contrast between the two
clauses and by what the third clause says the second person does.

Later papers take the same shape into a topical register — dementia, work from home,
curcumin in turmeric, the ethics of a philosopher's beehive — rather than the older
maxims. That is the direction practice items should follow.

### Paragraph completion — the blank is a whole sentence

The 27 items average a 79-word stem. The blank sits at the start (a topic sentence),
in the middle (a link in the argument) or at the end (the conclusion). Distractors are
usually true statements on the same subject that make a different move.

## 5. What this changed in the shelf

The shelf's first four sets were built before any of this was measured. They hold up
in format — one blank, two blanks, three blanks, paragraph, semicolon options — but
they were written in a literary register the papers do not use.

The sets added from 2022's format onward are built to the tables above:

| sets | shape | built as |
|---|---|---|
| 05–08 | one blank | fixed expressions and vocabulary in context, phrase options |
| 09–12 | two blanks | semicolon pairs, the exam's (rare) two-blank form |
| 13–16 | three blanks | semicolon triples, the exam's growth shape |
| 17–20 | paragraph | ~79-word stems, whole-sentence options |

**Two corrections recorded here, because they were my errors and someone will repeat
them.** I first read the separator as commas, having counted with a script that split on
commas and so missed the semicolons entirely; the sample above shows the exam moved to
semicolons in 2022. And I first made every three-blank item use options that were
2×2×2 recombinations of the same words — the real papers almost never do that (22 of 24
comma triples and 2 of 3 comma pairs do not recombine), and a recombined option lets a
candidate eliminate two answers by settling one blank.
