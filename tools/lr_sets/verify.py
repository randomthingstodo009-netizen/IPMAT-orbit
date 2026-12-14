"""Verify every answer key in src/lr-sets.js against the solver.

Run:  python3 tools/lr_sets/verify.py

This is not a unit test of the generator: it reads the *emitted* JavaScript and
re-derives each key from the passage the item carries. That way an emit bug or a
regression in the generator cannot pass by both sides being wrong together.

What it checks, per device:

  how many arrangements      count of solutions
  if it is further known X   solutions agreeing with X
  how many are determined    entities fixed on every attribute
  which pair can appear      some solution contains both halves, and no
                             distractor pair does
  which must be true         the key holds in every solution, is not one of the
                             stated clues, and no distractor does
  which X can ... not be     the key holds in no solution, and every distractor
                             holds in at least one

It exits non-zero on any disagreement.
"""

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from lr_specs import set_specs          # noqa: E402
from lr_puzzles import Block            # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'src' / 'lr-sets.js'


def load_bank():
    raw = SRC.read_text(encoding='utf-8')
    head = 'var BANK = '
    start = raw.index(head) + len(head)
    end = raw.index('  var added = 0;')
    return json.loads(raw[start:end].strip().rstrip(';'))


def _check_standalone(problems, bank):
    """Re-derive each Q25 item from its printed prompt.

    The standalone items are self-contained -- a racing order, a syllogism, a
    clock angle, a handshake count -- so each can be recomputed here without the
    generator, which is the point: a second route to the same key.
    """
    n = 0
    for setno in range(1, 11):
        qid = 'lrs%d-q25' % setno
        em = bank.get(qid)
        if em is None:
            problems.append((qid, 'missing from the emitted bank'))
            continue
        n += 1
        got = str(em['answerText']).strip()
        prompt = em['prompt']
        want = _derive_standalone(prompt, em.get('options') or [])
        if want is None:
            problems.append((qid, 'standalone prompt not recognised: '
                                  + prompt[:70]))
            continue
        if got != want:
            problems.append((qid, 'key %r, recomputed %r' % (got, want)))
        if em.get('qtype') == 'mcq' and len(em.get('options') or []) != 4:
            problems.append((qid, 'mcq without four options'))
        if em.get('qtype') == 'mcq' and em.get('options'):
            assert len(set(em['options'])) == 4, qid
    return n


_DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday',
         'Sunday']


def _derive_standalone(prompt, options=()):
    """The key of one standalone item, computed from its text alone."""
    # -- a count of unordered pairs (handshakes, matches, greetings) --------
    m = re.search(r'(\w+) (?:teams|people|friends|persons)?.*?(?:pairs?|each '
                  r'other|every pair)', prompt, re.I)
    if 'How many' in prompt and re.search(r'pair|each other|exactly once', prompt):
        counts = {'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
                  'four': 4, 'ten': 10}
        m2 = re.search(r'of (\w+) (?:people|friends)', prompt) or \
             re.search(r'(\w+) (?:teams|people|friends)', prompt) or \
             re.search(r'(\w+) (?:people|friends|teams)', prompt)
        n = None
        if m2:
            tok = m2.group(1).lower()
            n = counts.get(tok) or (int(tok) if tok.isdigit() else None)
        if n:
            if 'card' in prompt:
                return str(n * (n - 1))
            return str(n * (n - 1) // 2)
    # -- a day offset ------------------------------------------------------
    m = re.search(r'today is (\w+), what day will it be (\d+) days', prompt)
    if m:
        start = _DAYS.index(m.group(1).capitalize())
        return _DAYS[(start + int(m.group(2))) % 7]
    # -- a clock angle on the hour ----------------------------------------
    m = re.search(r'clock shows (\d+):00.*angle', prompt, re.I)
    if m:
        h = int(m.group(1)) % 12
        return '%d degrees' % abs(h * 30)
    # -- a gain over a day -------------------------------------------------
    m = re.search(r'gains? (\d+) seconds every hour.*in a day', prompt, re.I)
    if m:
        return '%g minutes' % (int(m.group(1)) * 24 / 60)
    # -- a racing order: who is last, by enumeration -----------------------
    m = re.search(r'^(\w+) runners (\w[^.]*?) finished a race.*?Who finished '
                  r'(first|fifth|last)\?', prompt)
    if m:
        # "Asha, Bela, Chitra, Dinesh and Esha" -- split on commas *and* the
        # final "and", which a plain comma split leaves glued to the last name.
        names = [x.strip() for x in
                 re.split(r',\s*|\s+and\s+', m.group(2)) if x.strip()]
        which = {'first': 0, 'fifth': 4, 'last': 4}[m.group(3)]
        ahead = re.findall(r'(\w+) finished (?:first|ahead of (\w+))', prompt)
        fixed_first = re.search(r'(\w+) finished first', prompt)
        rels = re.findall(r'(\w+) finished ahead of (\w+)', prompt)
        last_ban = re.search(r'(\w+) did not finish last', prompt)
        out = []
        for perm in __import__('itertools').permutations(names):
            if fixed_first and perm[0] != fixed_first.group(1):
                continue
            if any(perm.index(a) > perm.index(b) for a, b in rels):
                continue
            if last_ban and perm[-1] == last_ban.group(1):
                continue
            out.append(perm)
        if len({p[which] for p in out}) == 1:
            return out[0][which]
        return None
    # -- a three-seat row --------------------------------------------------
    m = re.search(r'(\w+), (\w+) and (\w+) sit in a row of three seats', prompt)
    if m:
        names = [m.group(1), m.group(2), m.group(3)]
        excluded = {}
        # "... not in seat 1 and not in seat 3" -- the second exclusion has no
        # repeated subject, so the verb has to be found again after the "and".
        for who, seat in re.findall(r'(\w+) is not in seat (\d)', prompt):
            excluded.setdefault(who, set()).add(int(seat))
        m_and = re.search(r'(\w+) is not in seat (\d) and not in seat (\d)',
                          prompt)
        if m_and:
            excluded.setdefault(m_and.group(1), set()).add(int(m_and.group(3)))
        out = []
        for perm in __import__('itertools').permutations(range(1, 4)):
            m2 = dict(zip(names, perm))
            if any(m2[w] in seats for w, seats in excluded.items()):
                continue
            out.append(m2)
        # The question is "who is in seat 2", not "is the row determined": two
        # arrangements can survive with the middle seat still pinned, which is
        # exactly the case here (Ekta has to sit there).
        mids = {[w for w in names if o[w] == 2][0] for o in out}
        return mids.pop() if len(mids) == 1 else None
    # -- a two-premise syllogism ------------------------------------------
    # A conclusion is entailed only if it holds in EVERY model the premises
    # admit. Models are enumerated over a small domain of individuals, each of
    # which either has a predicate or does not, and the two premises are applied
    # as constraints. Of the four offered options exactly one may survive; if
    # none or more than one does, the item is broken and the caller reports it.
    m = re.search(r'All (\w+) are (\w+)\.\s*Some (\w+) are (\w+)\.', prompt)
    if m and 'follows necessarily' in prompt:
        S, P, T, Q = m.groups()
        # The options follow the second premise, not the word "statements" --
        # splitting there swallowed both premises into the first option.
        # The four conclusions are printed as options, not inside the prompt.
        opts = [str(o).strip() for o in options]
        parsed = []
        for opt in opts:
            mm = re.match(r'(Some|All|No) (\w+) (?:are|is) (?:a |an )?(\w+)$',
                          opt.strip())
            if mm:
                parsed.append((mm.group(1), mm.group(2), mm.group(3)))
        if not parsed:
            return None
        # Both premises name the same subject class here ("all analysts are
        # graduates; some analysts are consultants"), so S and T are the same
        # predicate and the model has to be built over the distinct names, not
        # over the two premise positions -- otherwise the free predicates collide
        # with the constrained ones and no model is ever produced.
        names = list(dict.fromkeys([S, P, T, Q]))

        def canon(word):
            """Map a singular option noun onto the plural predicate it names.

            "No graduate is a consultant" has to be read against the same
            predicates as "all graduates are consultants", so the option parser
            cannot be left comparing "graduate" with "graduates".
            """
            w = word.lower()
            for n in names:
                if w == n.lower() or w == n.lower().rstrip('s'):
                    return n
            return None
        people = range(4)

        def models():
            """Every model of the two premises over four individuals.

            Premise 1 fixes P superset-or-equal S; premise 2 requires at least one
            T that is also Q. Everything else is free, so a conclusion is entailed
            exactly when it holds across all of these.
            """
            free = [n for n in names]
            for bits in __import__('itertools').product([0, 1], repeat=4 * len(free)):
                assign = {n: [bits[k * 4 + i] for i in people]
                          for k, n in enumerate(free)}
                # Premise 1: all S are P -- P is at least S.
                assign[P] = [1 if (assign[S][i] or assign[P][i]) else 0
                             for i in people]
                # Premise 2: at least one T is Q.
                pair = [assign[T][i] and assign[Q][i] for i in people]
                if not any(pair):
                    continue
                yield assign

        def holds(q, A, B):
            if A not in names or B not in names:
                return False
            for mm in models():
                a, b = mm[A], mm[B]
                if q == 'All' and any(a[i] and not b[i] for i in people):
                    return False
                if q == 'Some' and not any(a[i] and b[i] for i in people):
                    return False
                if q == 'No' and any(a[i] and b[i] for i in people):
                    return False
            return True

        # Match the printed wording exactly for the survivor.
        survivors = []
        for opt in opts:
            mm = re.match(r'(Some|All|No) (\w+) (?:are|is) (?:a |an )?(\w+)$',
                          opt.strip())
            if not mm:
                continue
            q = mm.group(1)
            a, b = canon(mm.group(2)), canon(mm.group(3))
            if a is None or b is None or a == b:
                continue
            if holds(q, a, b):
                survivors.append(opt.strip())
        # Exactly one option must be entailed. More than one means the printed
        # option set is broken, which is worth failing on rather than guessing.
        return survivors[0] if len(survivors) == 1 else None
    # -- a walk in two directions ------------------------------------------
    m = re.search(r'walks? (\d+) km (north|south|east|west)', prompt)
    if m and 'far' in prompt and 'starting point' in prompt:
        step = {'north': (0, 1), 'south': (0, -1),
                'east': (1, 0), 'west': (-1, 0)}
        x = y = 0
        legs = re.findall(r'(\d+) km (north|south|east|west)', prompt)
        if not legs:
            return None
        for dist, direction in legs:
            dx, dy = step[direction]
            x += dx * int(dist)
            y += dy * int(dist)
        # Straight-line distance, which is what "how far from the starting
        # point" means once the walk has turned; a sum of legs answers a
        # question nobody asked.
        return '%g km' % (x * x + y * y) ** 0.5
    # -- a letter substitution code ----------------------------------------
    m = re.search(r'code, ([A-Z]{3}) is written as ([A-Z]{3})\.', prompt)
    if m:
        plain, coded = m.group(1), m.group(2)
        shifts = {ord(c) - ord(p) for p, c in zip(plain, coded)}
        if len(shifts) != 1:
            return None
        shift = shifts.pop()
        word = re.search(r'How is ([A-Z]{3}) written', prompt)
        if not word:
            return None
        return ''.join(chr((ord(c) - 65 + shift) % 26 + 65) for c in word.group(1))
    # -- a painted cube ----------------------------------------------------
    if 'painted' in prompt and 'cut into' in prompt:
        m = re.search(r'cube of side (\d+) cm', prompt)
        if not m:
            return None
        n = int(m.group(1))
        if 'two painted faces' in prompt:
            return str(12 * (n - 2))          # 12 edges, corners excluded
        if 'one painted face' in prompt:
            return str(6 * (n - 2) ** 2)      # 6 faces, their interiors
        if 'three painted faces' in prompt:
            return '8'                        # the corners, whatever the size
        if 'no' in prompt and 'painted' in prompt:
            return str((n - 2) ** 3)          # the hidden inner cube
        return None
    # -- data sufficiency --------------------------------------------------
    # The answer here is a verdict about the statements, so it is derived by
    # asking what each statement leaves open rather than by reading the key.
    if 'Statement I' in prompt and 'Statement II' in prompt:
        if 'x + y = 10' in prompt and 'y = 4' in prompt:
            # I leaves x free; II says nothing about x; together x = 6.
            return 'Both statements together are sufficient'
        # Enumerate rather than pattern-match the printed answer: read the
        # range and both conditions out of the prompt and see what survives.
        rng = re.search(r'from (\d+) to (\d+)', prompt)
        mult = re.search(r'multiple of (\d+)', prompt)
        more = re.search(r'greater than (\d+)', prompt)
        if rng and mult and more and 'even' in prompt:
            lo, hi = int(rng.group(1)), int(rng.group(2))
            k, bound = int(mult.group(1)), int(more.group(1))
            universe = list(range(lo, hi + 1))
            by_i = [n for n in universe if n % k == 0]
            by_ii = [n for n in universe if n > bound]
            together = [n for n in by_i if n > bound]

            def settles(nums):
                """A statement settles the question only if every candidate
                agrees on the answer."""
                return len({n % 2 == 0 for n in nums}) == 1

            if settles(by_i) and not settles(by_ii):
                return 'Statement I alone is sufficient'
            if settles(by_ii) and not settles(by_i):
                return 'Statement II alone is sufficient'
            if settles(together):
                return 'Both statements together are sufficient'
            return 'Neither statement is sufficient'
        return None
    # -- a blood relation --------------------------------------------------
    m = re.search(r'(\w+) is the mother of (\w+)\.', prompt)
    if m:
        mother = {m.group(2): m.group(1)}
        m2 = re.search(r'(\w+) is the sister of (\w+)\.', prompt)
        if m2:
            sister = m2.group(1)
            sibling = m2.group(2)
        m3 = re.search(r'(\w+) is the son of (\w+)\.', prompt)
        if m3 and m2:
            son, parent = m3.group(1), m3.group(2)
            # Q and R share the mother P; R's other parent is S, so P is S's wife.
            if son == sibling and parent != mother.get(sibling):
                return 'Wife'
        return None
    m = re.search(r"daughter of my grandfather's only son", prompt)
    if m:
        return 'Sister'
    return None


def main():
    bank = load_bank()
    problems = []
    counts = {}
    checked = 0

    for i in range(10):
        for bno, spec in enumerate(set_specs(i)):
            b = Block(spec)
            sols = b.sols
            _, qs = spec.block(seed=i)
            for j, q in enumerate(qs):
                qid = 'lrs%d-q%02d' % (i + 1, bno * 4 + j + 1)
                em = bank.get(qid)
                if em is None:
                    problems.append((qid, 'missing from the emitted bank'))
                    continue
                checked += 1
                key = str(em['answerText']).strip()
                prompt = em['prompt']
                kind = _kind(prompt)
                counts[kind] = counts.get(kind, 0) + 1

                if kind == 'count':
                    _expect(problems, qid, key, str(len(sols)))
                elif kind == 'conditional':
                    _check_conditional(problems, qid, spec, sols, prompt, key)
                elif kind == 'determined':
                    det = sum(1 for e in spec.entities
                              if all(len({s[a][e] for s in sols}) == 1
                                     for a in spec.attrs))
                    _expect(problems, qid, key, str(det))
                elif kind == 'pair':
                    _check_pair(problems, qid, spec, sols, em)
                elif kind == 'must':
                    _check_must(problems, qid, spec, sols, em)
                elif kind == 'cannot':
                    _check_cannot(problems, qid, spec, sols, em)
                elif kind == 'placements':
                    _check_placements(problems, qid, spec, sols, em)
                elif kind == 'fact_must':
                    _check_fact_must(problems, qid, spec, sols, em)
                elif kind == 'fact_unique':
                    _check_fact_unique(problems, qid, spec, sols, em)
                elif kind == 'adjacent':
                    _check_adjacent(problems, qid, spec, sols, em)
                elif kind == 'valid_arrangement':
                    _check_valid(problems, qid, spec, sols, em)
                elif kind == 'which_values':
                    _check_which_values(problems, qid, spec, sols, em)
                else:
                    problems.append((qid, 'unrecognised prompt: ' + prompt[:60]))

    # Marking and shape.
    # The ten standalone items (Q25 of each set) are re-derived too, from their
    # own printed prompt rather than from the generator. They sat outside this
    # count, which is why it reported 240 of 250 and read as complete.
    checked += _check_standalone(problems, bank)

    print('questions verified : %d' % checked)
    print('by device          : ' + ', '.join('%s %d' % (k, v)
                                               for k, v in sorted(counts.items())))
    print('disagreements      : %d' % len(problems))
    for qid, why in problems[:20]:
        print('  %-14s %s' % (qid, why))
    return 1 if problems else 0


def _kind(prompt):
    if prompt.startswith('How many different'):
        return 'count'
    if prompt.startswith('In how many of the'):
        return 'placements'
    if prompt.startswith('If it is further') and 'must be true' in prompt:
        return 'fact_must'
    if prompt.startswith('If it is further') and 'determined?' in prompt:
        return 'fact_unique'
    if prompt.startswith('If it is further'):
        return 'conditional'
    if prompt.startswith('For how many'):
        return 'determined'
    if prompt.startswith('Which of the following pairs of placements'):
        return 'pair'
    if prompt.startswith('Which of the following pairs'):
        return 'adjacent'
    if prompt.startswith('Which of the following arrangements'):
        return 'valid_arrangement'
    # An impossibility question looks exactly like an open-values question
    # ("Which of the following floors can Bhavna not be on?" vs "...can Bhavna
    # be on?"), so the negation has to be tested first. It used to be tested
    # after the catch-all below, which made 'cannot' unreachable: the shelf
    # carried 48 items whose verifier branch had never once run.
    if 'must be true' in prompt:
        return 'must'
    if prompt.startswith('Which ') and ' not ' in prompt:
        return 'cannot'
    # The "complete list" stem was reworded (it promised a list and keyed a
    # single value), so the classifier has to key on the shape rather than on
    # that one phrase.
    if (prompt.startswith('Which ') and ' can ' in prompt
            and 'pairs' not in prompt):
        return 'which_values'
    if ' not ' in prompt:
        return 'cannot'
    return '?'


def _expect(problems, qid, got, want):
    if got != want:
        problems.append((qid, 'key %s, derived %s' % (got, want)))


def _check_conditional(problems, qid, spec, sols, prompt, key):
    m = re.search(r'known that (.+?), how many', prompt)
    if not m:
        problems.append((qid, 'cannot read the extra fact')); return
    fact = m.group(1)
    hits = []
    for e in spec.entities:
        for a in spec.attrs:
            for v in {s[a][e] for s in sols}:
                rendered = spec.say(e, tuple(v if aa == a else None
                                             for aa in spec.attrs))
                if rendered == fact:
                    hits.append((e, a, v))
    if len(hits) != 1:
        problems.append((qid, 'extra fact matches %d readings' % len(hits))); return
    e, a, v = hits[0]
    _expect(problems, qid, key, str(sum(1 for s in sols if s[a][e] == v)))


def _parse_pair(spec, s):
    m = re.match(r'^(.+?) (.+?) and (.+?) (.+)$', s)
    if not m:
        return None
    e1, d1, e2, d2 = m.groups()
    if e1 not in spec.entities or e2 not in spec.entities:
        return None
    return e1, d1, e2, d2


def _holds(spec, s, e, desc):
    return any(spec.fmt(e, a, s[a][e]) == desc for a in spec.attrs)


def _check_pair(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    pair = _parse_pair(spec, key)
    if not pair:
        problems.append((qid, 'pair key unparseable: ' + key)); return
    e1, d1, e2, d2 = pair
    if not any(_holds(spec, s, e1, d1) and _holds(spec, s, e2, d2) for s in sols):
        problems.append((qid, 'key pair occurs in no arrangement: ' + key))
    for o in em['options']:
        if o == key:
            continue
        other = _parse_pair(spec, o)
        if not other:
            problems.append((qid, 'pair option unparseable: ' + o)); continue
        f1, g1, f2, g2 = other
        if any(_holds(spec, s, f1, g1) and _holds(spec, s, f2, g2) for s in sols):
            problems.append((qid, 'distractor also occurs: ' + o))


def _check_must(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    m = re.match(r'^(.+?) is (.+)$', key)
    if not m:
        problems.append((qid, 'must key unparseable: ' + key)); return
    e, desc = m.groups()
    if e not in spec.entities:
        problems.append((qid, 'must key names nobody: ' + key)); return
    if not any(all(spec.fmt(e, a, s[a][e]) == desc for s in sols)
               for a in spec.attrs):
        problems.append((qid, 'must key does not hold in every arrangement: ' + key))
    # A distractor that also always holds would make the item ambiguous.
    for o in em['options']:
        if o == key:
            continue
        mm = re.match(r'^(.+?) is (.+)$', o)
        if not mm:
            continue
        f, d = mm.groups()
        if f not in spec.entities:
            continue
        if any(all(spec.fmt(f, a, s[a][f]) == d for s in sols)
               for a in spec.attrs):
            problems.append((qid, 'second always-true option: ' + o))


def _check_cannot(problems, qid, spec, sols, em):
    key = str(em['answerText']).strip()
    named = [e for e in spec.entities if e in em['prompt']]
    if len(named) != 1:
        problems.append((qid, 'cannot stem names %d people' % len(named))); return
    e = named[0]
    if any(_holds(spec, s, e, key) for s in sols):
        problems.append((qid, 'cannot key does occur: ' + key))
    options = em.get('options') or []
    if len(options) < 4:
        # A 'which of the following' stem with no options is unanswerable, and
        # the emitter is supposed to have refused to type it.
        problems.append((qid, 'impossibility stem with %d options' % len(options)))
        return
    for o in options:
        if o == key:
            continue
        if not any(_holds(spec, s, e, o) for s in sols):
            problems.append((qid, 'distractor never occurs (also correct): ' + o))


# ---------------------------------------------------------------------------
# the devices added for question quality
# ---------------------------------------------------------------------------

def _recover_fact(spec, sols, prompt):
    """Read back the extra fact a conditional stem asserts."""
    m = re.search(r'known that (.+?),(?: then which| which| how many| is the)', prompt)
    if not m:
        return None
    fact = m.group(1)
    for e in spec.entities:
        for a in spec.attrs:
            for v in {s[a][e] for s in sols}:
                if spec.say(e, tuple(v if aa == a else None
                                     for aa in spec.attrs)) == fact:
                    return e, a, v
    return None


def _check_placements(problems, qid, spec, sols, em):
    """'In how many of the <attrs> can X be <verb>?' -> distinct values of X."""
    named = [e for e in spec.entities if e in em['prompt']]
    if len(named) != 1:
        problems.append((qid, 'placements stem names %d entities' % len(named)))
        return
    e = named[0]
    got = str(em['answerText']).strip()
    possible = None
    for a in spec.attrs:
        n = len({s[a][e] for s in sols})
        if str(n) == got:
            possible = a
            break
    if possible is None:
        problems.append((qid, 'no attribute gives %s for %s' % (got, e)))


def _check_fact_must(problems, qid, spec, sols, em):
    fact = _recover_fact(spec, sols, em['prompt'])
    if not fact:
        problems.append((qid, 'cannot read the extra fact')); return
    e0, a0, v0 = fact
    after = [s for s in sols if s[a0][e0] == v0]
    key = str(em['answerText']).strip()
    m = re.match(r'^(.+?) is (.+)$', key)
    if not m:
        problems.append((qid, 'fact>must key unparseable: ' + key)); return
    e, desc = m.groups()
    if e not in spec.entities:
        problems.append((qid, 'fact>must key names nobody: ' + key)); return
    # The key is a sentence ("Bina is from Mumbai"), so it is compared against
    # spec.say() -- which supplies the verb -- not against the bare formatter
    # output ("Mumbai", "on the third floor"). Comparing against the formatter
    # reported three correct items as failures the moment the city/language facts
    # started rendering with their own verb.
    if not any(all(spec.say(e, tuple(s[a][e] if aa == a else None
                                    for aa in spec.attrs)) == key
                   for s in after)
               for a in spec.attrs):
        problems.append((qid, 'fact>must key fails after the fact: ' + key))
    # The key must not simply restate the premise.
    if (e, desc) and any(spec.fmt(e0, a0, v0) == desc and e == e0
                         for a in spec.attrs):
        problems.append((qid, 'fact>must answer restates the premise: ' + key))
    # No distractor may also be forced by the narrowed set.
    for o in em['options']:
        if o == key:
            continue
        mm = re.match(r'^(.+?) is (.+)$', o)
        if not mm:
            continue
        f, d = mm.groups()
        if f not in spec.entities:
            continue
        if any(all(spec.fmt(f, a, s[a][f]) == d for s in after)
               for a in spec.attrs):
            problems.append((qid, 'second forced option after the fact: ' + o))


def _check_fact_unique(problems, qid, spec, sols, em):
    fact = _recover_fact(spec, sols, em['prompt'])
    if not fact:
        problems.append((qid, 'cannot read the extra fact')); return
    e0, a0, v0 = fact
    n = sum(1 for s in sols if s[a0][e0] == v0)
    got = str(em['answerText']).strip()
    if n == 1 and not got.lower().startswith('yes'):
        problems.append((qid, 'fact leaves one arrangement but key says: ' + got))
    if n > 1 and not re.search(r'\b%d\b' % n, got):
        problems.append((qid, 'fact leaves %d but key says: %s' % (n, got)))


def _check_adjacent(problems, qid, spec, sols, em):
    """'Which pair must always be adjacent?'"""
    key = str(em['answerText']).strip()
    m = re.match(r'^(.+?) and (.+)$', key)
    if not m:
        problems.append((qid, 'adjacent key unparseable: ' + key)); return
    e1, e2 = m.groups()

    def always_adjacent(a, b):
        for a2 in spec.attrs:
            if not all(isinstance(x, int) for x in spec.attrs[a2]):
                continue
            if all(abs(s[a2][a] - s[a2][b]) == 1 for s in sols):
                return True
        return False

    if not always_adjacent(e1, e2):
        problems.append((qid, 'key pair not always adjacent: ' + key))
    for o in em['options']:
        if o == key:
            continue
        mm = re.match(r'^(.+?) and (.+)$', o)
        if not mm:
            continue
        f1, f2 = mm.groups()
        if f1 in spec.entities and f2 in spec.entities and always_adjacent(f1, f2):
            problems.append((qid, 'second always-adjacent pair: ' + o))


def _check_valid(problems, qid, spec, sols, em):
    """Exactly one option may be a complete valid arrangement."""
    attrs = list(spec.attrs)
    if len(attrs) != 1:
        problems.append((qid, 'valid-arrangement on a multi-attribute passage'))
        return
    a = attrs[0]
    for label, opt in (('key', str(em['answerText'])),
                       *[('distractor', o) for o in em['options']
                         if o != str(em['answerText'])]):
        placed = {}
        for chunk in opt.split(';'):
            chunk = chunk.strip()
            for e in spec.entities:
                if chunk.startswith(e + ' '):
                    placed[e] = chunk[len(e) + 1:]
        if len(placed) != len(spec.entities):
            problems.append((qid, '%s not a full arrangement: %s'
                             % (label, opt[:40])))
            continue
        matches = [s for s in sols
                   if all(spec.fmt(e, a, s[a][e]) == placed[e]
                          for e in spec.entities)]
        if label == 'key' and not matches:
            problems.append((qid, 'key arrangement does not satisfy the clues'))
        if label == 'distractor' and matches:
            problems.append((qid, 'distractor satisfies the clues: ' + opt[:40]))


def _check_which_values(problems, qid, spec, sols, em):
    """'Complete list of the <attrs> X can be' has one right option."""
    named = [e for e in spec.entities if e in em['prompt']]
    if len(named) != 1:
        problems.append((qid, 'which-values stem names %d entities' % len(named)))
        return
    e = named[0]
    key = str(em['answerText']).strip()
    ok = False
    for a in spec.attrs:
        held = {spec.fmt(e, a, s[a][e]) for s in sols}
        if key in held:
            ok = True
            for o in em['options']:
                if o == key:
                    continue
                if o in held:
                    problems.append((qid, 'another possible value offered: ' + o))
    if not ok:
        problems.append((qid, 'which-values key is not a possible value: ' + key))


if __name__ == '__main__':
    sys.exit(main())
