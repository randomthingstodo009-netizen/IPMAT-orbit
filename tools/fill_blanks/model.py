"""Authoring model for the Fill in the Blanks shelf.

The shelf's four shapes are each decided by a signal already in the text, and the
existing probe (tools/fill_blank_probe.js) enforces that mechanically:

  * one blank / two blanks / three blanks in the stem, and for three blanks every
    option a comma-separated triple with four different words in each slot, which is
    the format IPMAT Indore itself uses (see docs/FILL_BLANKS_INDORE_CALIBRATION.md);
  * a paragraph stem of 60+ words with whole-sentence options for the paragraph
    shape;
  * an explanation over 120 characters that names its signal;
  * no more than about a quarter of items may have the key as the longest option --
    measured at 22% in the eight Indore papers, so a flat ban would be stricter than
    the exam and would force one-word-away distractors into unnatural lengths. The
    check is a rate over the set, not a veto on the item (see check_set).

Nothing here invents content: an item is written by hand in items_*.py and this
module only checks it before emit.py turns it into the emitted JS.
"""


def blanks_in(prompt):
    return prompt.count('____')


def check_item(item, shape):
    """Return a list of problems with one item, in the probe's own terms."""
    problems = []
    qid = item['id']
    if blanks_in(item['prompt']) != shape['blanks']:
        problems.append('%s: %d blank(s), expected %d'
                        % (qid, blanks_in(item['prompt']), shape['blanks']))
    opts = item['options']
    if len(opts) != 4:
        problems.append('%s: %d options' % (qid, len(opts)))
    if len({o.lower() for o in opts}) != 4:
        problems.append('%s: duplicate option' % qid)
    if not (0 <= item['answer'] < 4):
        problems.append('%s: key out of range' % qid)
    expl = item['explanation']
    if len(expl) <= 120:
        problems.append('%s: explanation is %d chars' % (qid, len(expl)))
    if 'Signal:' not in expl:
        problems.append('%s: explanation does not name its signal' % qid)

    if shape['blanks'] == 2:
        # Semicolon is the current convention; a comma pair is accepted for the
        # older papers' format, but every option must use the same separator.
        pairs = [o for o in opts if len(o.replace(',', ';').split(';')) == 2]
        if len(pairs) != 4:
            problems.append('%s: not every option is a pair' % qid)
        if len({';' in o for o in opts}) != 1:
            problems.append('%s: options mix separators' % qid)
    if shape['blanks'] == 3:
        # The distractors must not be combinations of the same words. If option (a)
        # and option (b) share their first and second words, the item can be
        # answered by eliminating one slot rather than by reading the sentence.
        if sum(len(o.split(',')) == 3 for o in opts) != 4:
            problems.append('%s: not every option is a comma triple' % qid)
        for slot in range(3):
            col = [o.split(',')[slot].strip().lower() for o in opts]
            if len(set(col)) != 4:
                problems.append('%s: slot %d repeats a word (%s)'
                                % (qid, slot + 1, ' / '.join(col)))
            if any(not c for c in col):
                problems.append('%s: empty slot %d' % (qid, slot + 1))

    if shape['mode'] == 'paragraph':
        # Indore's paragraph items average 79 words; the probe's floor is 60.
        words = len([w for w in item['prompt'].replace('—', ' ').split() if w])
        if words < 60:
            problems.append('%s: stem is %d words, needs 60' % (qid, words))
        for o in opts:
            if not o.strip().endswith('.'):
                problems.append('%s: option is not a sentence: %r' % (qid, o[:40]))
            elif len(o.split()) < 6:
                problems.append('%s: option is a fragment: %r' % (qid, o[:40]))

    if shape['blanks'] in (2, 3):
        # IPMAT Indore prints a multi-blank option semicolon-separated from 2022 on
        # ("indistinguishable; reversible", ind23-va-76). A comma pair is accepted
        # too, so the older papers' format still validates.
        sep = ';'
        parts = [o.split(sep) for o in opts]
        if not all(len(p) == shape['blanks'] for p in parts):
            sep = ','
            parts = [o.split(sep) for o in opts]
        if all(len(p) == shape['blanks'] for p in parts):
            for slot in range(shape['blanks']):
                col = [p[slot].strip().lower() for p in parts]
                if len(set(col)) != len(col):
                    problems.append('%s: option words are recombined in slot %d'
                                    % (qid, slot + 1))
    return problems


def longest_key(item):
    """True when the key is strictly longer than every other option."""
    lens = [len(o) for o in item['options']]
    others = [l for i, l in enumerate(lens) if i != item['answer']]
    return lens[item['answer']] > max(others)


def check_set(items, shape, cap=None):
    """Check a whole set: every item, plus the two properties that only make sense
    over a set -- how often the key is the longest option, and how the keys spread.

    The cap defaults to 30% of the set, just above the 22% measured in the real
    papers, so a set can contain some long keys without being readable from the
    length of the options alone.
    """
    problems = []
    if not items:
        return problems
    for item in items:
        problems += check_item(item, shape)
    limit = cap if cap is not None else max(1, round(len(items) * 0.3))
    longest = sum(1 for q in items if longest_key(q))
    ids = [q['id'] for q in items]
    if longest > limit:
        problems.append('%s..%s: the key is the longest option in %d of %d items (cap %d)'
                        % (ids[0], ids[-1], longest, len(items), limit))
    counts = spread(items)
    if max(counts) - min(counts) > 2 or min(counts) < len(items) // 8:
        problems.append('%s..%s: keys are spread %s' % (ids[0], ids[-1], counts))
    return problems


def spread(items):
    return [sum(1 for q in items if q['answer'] == i) for i in range(4)]


def balance(items):
    """Spread the keys across A-D by moving each key to a planned slot.

    Authoring has a strong pull towards one position, and a set whose answers sit
    mostly in the same column teaches the wrong thing. This permutes each item's
    options so the keys are dealt round the four slots, keeping every option's
    text untouched -- so an item that was already free of the longest-key trap
    stays free of it. Deterministic: the same items always give the same layout.
    """
    order = sorted(range(len(items)), key=lambda i: items[i]['id'])
    counts = [0, 0, 0, 0]
    for n, i in enumerate(order):
        item = items[i]
        # Take the least used slot, breaking ties by the item's own position so
        # the pattern does not repeat in a visible four-beat cycle.
        target = min(range(4), key=lambda s: (counts[s], (s - n) % 4))
        src = item['answer']
        opts = item['options']
        opts[src], opts[target] = opts[target], opts[src]
        item['options'] = opts
        item['answer'] = target
        counts[target] += 1
    return counts
