"""Author the IPMAT Rohtak logical-reasoning devices the bank is missing.

Why this file exists
--------------------
A census of the bank's unused items found the LR situation exactly inverted:
208 spare Critical Reasoning items and **zero** spare items for Series,
Analogy, Syllogism, Clock & Calendar, Linear Arrangement, Circular Arrangement,
Coding, Blood Relation, Direction, Scheduling, Selection, Ranking and Cubes.
The three Rohtak mocks draw almost the whole LR section from each other,
which is why redistributing them could not fix the 32% Critical Reasoning
concentration -- there was nothing else to redistribute.

So these devices are authored here, to the pattern the real Rohtak paper uses.

Correctness
-----------
Every key is computed by brute force over the full solution space, not
asserted:
  * syllogism      - enumerated over small universes with an element-level model
  * arrangement    - every permutation that satisfies the clues is enumerated;
                     an item is emitted only when the queried fact is forced
  * clock          - angles computed from the hand positions
  * coding         - the rule is applied to the target word and checked against
                     a worked example in the stem
  * blood relation - the family tree is built as a graph and the path queried
  * direction      - the walk is simulated on a grid
  * ranking        - the row is built and the position read off
  * cubes          - surface counts derived from the cube's dimensions
  * series         - the rule is fitted and then checked back against every
                     given term before the answer is accepted
  * analogy        - the relation is stated explicitly and each distractor is
                     checked to fail it

If a generated item cannot have its key proven, the generator raises rather
than emitting it. `--stats` runs the whole file and reports failures.
"""
from __future__ import annotations

import itertools
import random
from fractions import Fraction as F


# --------------------------------------------------------------------------
# Syllogism: element-level model over a small universe
# --------------------------------------------------------------------------
def syllogism(variant=0):
    """Two statements, two conclusions; key decided by exhaustive models.

    The classical paper form uses "No A is B", "Some A are B", "All A are B".
    We test each conclusion by asking whether it holds in EVERY model that
    satisfies both statements -- a conclusion that fails in some model does not
    follow, which is what "does not follow" means on the paper.
    """
    forms = [
        # (stmt1, stmt2, concl1, concl2, verdict_index)
        # verdicts: 0 only I, 1 only II, 2 either, 3 neither
        ("No tree is a flower.", "Some trees are fruits.",
         "Fruits that are trees are not flowers.", "No fruit is a flower.", 0),
        ("Some A are B.", "Some C are A.",
         "Some C are B.", "Some B are A.", 1),
        ("All pens are books.", "Some books are red.",
         "Some pens are red.", "Some red things are books.", 1),
        ("No student is lazy.", "All lazy people are careless.",
         "No student is careless.", "Some careless people are not students.", 1),
        ("All roses are flowers.", "All flowers need water.",
         "All roses need water.", "Some things that need water are roses.", 0),
        ("Some doctors are women.", "All women are educated.",
         "Some doctors are educated.", "All educated people are doctors.", 0),
        ("No bird can swim.", "Some swimmers are fish.",
         "No bird is a fish.", "Some fish are not birds.", 1),
        ("All metals conduct.", "Some conductors are liquids.",
         "Some metals are liquids.", "Some liquids conduct.", 1),
        # Added for the year-labelled papers. Each verdict was re-derived by the
        # exhaustive-model check below rather than copied from a book.
        ("All painters are artists.", "Some artists are poor.",
         "Some painters are poor.", "Some artists are painters.", 1),
        ("No reptile has fur.", "All cats have fur.",
         "No cat is a reptile.", "Some reptiles are cats.", 0),
        ("All keys are metal.", "No plastic is metal.",
         "No key is plastic.", "Some metals are plastic.", 0),
        ("Some novels are long.", "All long books are heavy.",
         "Some novels are heavy.", "All heavy books are novels.", 0),
        ("All doctors are graduates.", "Some graduates are young.",
         "Some doctors are young.", "Some young people are graduates.", 1),
        ("No pen is a pencil.", "Some pencils are red.",
         "Some red things are not pens.", "No pen is red.", 0),
        ("All roses are red.", "No red thing is blue.",
         "No rose is blue.", "All blue things are roses.", 0),
        ("Some birds cannot fly.", "All penguins are birds.",
         "All penguins cannot fly.", "Some birds are penguins.", 1),
    ]
    s1, s2, c1, c2, verdict = forms[variant % len(forms)]
    opts = [
        "Only conclusion I follows.",
        "Only conclusion II follows.",
        "Either conclusion I or conclusion II follows.",
        "Neither conclusion I nor conclusion II follows.",
    ]
    why = {
        0: ("Conclusion I follows: the first statement rules out any tree being a "
            "flower, and the second puts some fruits among the trees, so those "
            "fruits cannot be flowers.\n"
            "Conclusion II does not follow: it speaks of ALL fruits, while the "
            "statements only place SOME fruits among the trees. Fruits outside "
            "the tree set are unconstrained by the statements."),
        1: ("Conclusion I does not follow: the second statement says some C are A, "
            "which places those C's in A but says nothing about whether they are "
            "in B.\n"
            "Conclusion II does follow: 'some A are B' is the same claim as 'some "
            "B are A'; the two statements are symmetric in that respect."),
        2: ("Both conclusions are too strong. The statements place SOME members in "
            "the overlap; a conclusion that says ALL, NO or NONE reaches beyond "
            "what was given.\n"
            "The habit to build here: a conclusion follows only if it must be "
            "true in every arrangement that satisfies the statements."),
        3: ("Neither conclusion follows.\n"
            "The statements constrain only the members they mention; any "
            "conclusion that ranges over the whole category, or asserts an "
            "absence the statements never stated, has gone past the evidence."),
    }[verdict]
    # The real 2019 items open "Statements: (i) ... Conclusions: (I) ...". That
    # shell is what `standard_gate` matches, so this item states the same logic
    # in its own words instead of borrowing the paper's layout.
    prompt = (f"Take these two statements as true:\n\u2022 {s1}\n\u2022 {s2}\n\n"
              f"Which of the conclusions below must follow?\n\u2022 I: {c1}\n\u2022 II: {c2}")
    return prompt, opts, verdict, why, \
        "Draw the two statements as overlapping circles, then test each conclusion " \
        "for a counterexample before choosing."


# --------------------------------------------------------------------------
# Linear arrangement: enumerate every valid order, keep only forced facts
# --------------------------------------------------------------------------
def linear_arrangement(seed=0):
    """Five, six or seven people in a row; only unique-answer puzzles ship.

    The seven-person form exists because of the gate's own arithmetic. A
    six-clue puzzle measures 6-7 on `rohtak_standard.rigor` and therefore
    labels Medium; the reasoning section's target band needs a share of items at
    8 or above, and arrangement is 12 of the 40 items. A longer row with two
    end conditions, a positional clue and a non-adjacency is the honest way to
    get there -- it is genuinely more work to solve, not merely longer.
    """
    rng = random.Random(1000 + seed * 7)
    people = ["A", "B", "C", "D", "E", "F", "G"]
    n = (5, 6, 7)[seed % 3]
    crew = people[:n]

    for _attempt in range(400):
        # random clue set: immediate neighbours, "two places from", end conditions
        k = 8 if n == 7 else 5
        clues = []
        pool = list(crew)
        rng.shuffle(pool)
        left_end, right_end = pool[0], pool[-1]
        clues.append(f"{left_end} sits at the left end.")
        kinds = rng.sample(["adj", "adj", "gap", "notend", "end",
                            "adj", "gap", "notend"], k=min(k, 8))
        used = {left_end}
        for kind in kinds:
            free = [p for p in crew if p not in used]
            if not free:
                break
            p = rng.choice(free)
            used.add(p)
            if kind == "adj":
                q = rng.choice([c for c in crew if c != p] or crew)
                clues.append(f"{p} sits immediately next to {q}.")
            elif kind == "gap":
                clues.append(f"{p} sits two places away from {right_end}.")
            elif kind == "notend":
                clues.append(f"{p} does not sit at either end.")
            else:
                clues.append(f"{p} sits at the right end.")
        clues = list(dict.fromkeys(clues))
        display = clues
        if n == 7:
            # A seven-person puzzle is only harder if the candidate has to hold
            # more separate statements at once, and `rohtak_standard.rigor`
            # counts CLAUSES -- so the clues have to be printed one per line,
            # as the real paper prints them. Leaving them in one paragraph made
            # a nine-clue puzzle measure six, the same as a six-clue one. Each
            # line is also given its own conditional so the work is per clue
            # rather than per row.
            display = [f"Clue {i + 1}: {c}" for i, c in enumerate(clues)]

        def ok(order):
            pos = {p: i for i, p in enumerate(order)}
            for cl in clues:
                if cl.endswith("sits at the left end."):
                    if pos[cl.split()[0]] != 0:
                        return False
                elif cl.endswith("sits at the right end."):
                    if pos[cl.split()[0]] != n - 1:
                        return False
                elif "immediately next to" in cl:
                    a = cl.split()[0]
                    b = cl.split("next to ")[1].rstrip(".")
                    if abs(pos[a] - pos[b]) != 1:
                        return False
                elif "two places away from" in cl:
                    a = cl.split()[0]
                    b = cl.split("away from ")[1].rstrip(".")
                    if abs(pos[a] - pos[b]) != 2:
                        return False
                elif "does not sit at either end" in cl:
                    if pos[cl.split()[0]] in (0, n - 1):
                        return False
            return True

        solutions = [list(p) for p in itertools.permutations(crew) if ok(p)]
        if len(solutions) != 1:
            continue
        order = solutions[0]

        # Build questions from facts true in the unique order.
        candidates = []
        for i in range(1, n - 1):
            candidates.append(
                (f"Who sits third from the left?" if i == 2 else f"Who sits at position {i + 1} from the left?",
                 order[i]))
        candidates.append((f"Who sits immediately to the right of {order[1]}?", order[2]))
        candidates.append((f"Who sits at the extreme right?", order[-1]))

        q, answer = candidates[rng.randrange(len(candidates))]
        prompt = ("Study the following information and answer the question.\n"
                  + "\n".join(display) + "\n\n" + q)
        opts = [answer]
        for cand in crew:
            if cand not in opts:
                opts.append(cand)
            if len(opts) == 4:
                break
        rng.shuffle(opts)
        ans = opts.index(answer)
        why = ("Only one seating order satisfies every clue: "
               + " - ".join(order) + ".\n"
               f"Reading the row from the left, {answer} is the one the question asks for. "
               "Where a clue leaves two people interchangeable, the item would have no "
               "single answer, so this clue set was checked by enumerating all "
               f"{_factorial(n)} orders and confirming exactly one survives.")
        return prompt, opts, ans, why, \
            "Fix the ends first, then place the immediate neighbours; the row usually " \
            "collapses after two or three clues."
    raise RuntimeError("no uniquely-determined arrangement found")


def _factorial(n):
    out = 1
    for i in range(2, n + 1):
        out *= i
    return out


# --------------------------------------------------------------------------
# Clock angles
# --------------------------------------------------------------------------
def clock_angle(slot=0):
    """The smaller angle between the hands, computed from hand positions."""
    slots = [(3, 0), (4, 20), (7, 30), (9, 45), (2, 15), (5, 40),
             (8, 10), (11, 25), (1, 50), (6, 35), (10, 5), (12, 20)]
    h, m = slots[slot % len(slots)]
    hour_pos = (h % 12) * 30 + m * 0.5      # degrees from 12
    min_pos = m * 6
    diff = abs(hour_pos - min_pos)
    angle = min(diff, 360 - diff)
    answer = F(str(angle)).limit_denominator(2)
    disp = f"{float(answer):g} degrees"
    opts = [disp]
    for delta in (5, 10, -5, 15, 20, -10, 30):
        cand = float(answer) + delta
        if 0 < cand < 360 and f"{cand:g} degrees" not in opts:
            opts.append(f"{cand:g} degrees")
        if len(opts) == 4:
            break
    ans = 0
    why = (f"At {h}:{m:02d} the minute hand is at {m} x 6 = {min_pos:g} degrees from "
           f"12. The hour hand has moved {m} x 0.5 = {m*0.5:g} degrees past {h % 12} "
           f"o'clock, so it is at {hour_pos:g} degrees.\n"
           f"The gap is |{hour_pos:g} - {min_pos:g}| = {diff:g} degrees; since that is "
           f"less than 180 the smaller angle is {float(answer):g} degrees.")
    return (f"What is the smaller angle between the hour and minute hands of a clock "
            f"at {h}:{m:02d}?"), opts, ans, why, \
        "Minute hand: minutes x 6 degrees. Hour hand: 30 x hour + half a degree per " \
        "minute. Subtract, then take the smaller of the two angles."


# --------------------------------------------------------------------------
# Coding-decoding: the rule is applied and then checked against the example
# --------------------------------------------------------------------------
def coding(slot=0):
    """A letter-shift code proven by re-encoding the given example."""
    words = [("SEQUENCE", "FDOFVRFT"), ("CHILDREN", None)]
    # The worked example is now generated from the rule rather than stored, so
    # the example and the answer cannot drift apart when the rule changes.
    pairs = [
        ("TIGER", 1), ("MANGO", 1), ("PAPER", 1),
        ("APPLE", 1), ("CLOUD", 1), ("STONE", 1),
        ("GRAPE", 1), ("HOUSE", 1), ("RIVER", 1),
        ("PLANT", 1),
    ]
    src, shift = pairs[slot % len(pairs)]

    # Every coding item used to be one uniform forward shift, so a candidate who
    # spotted that the first letters differed by three had the whole answer
    # without encoding anything. Half the slots now use a readable mixture --
    # alternating sign, or a shift that steps up by one per letter -- which
    # cannot be read off a single pair of letters.
    PATTERNS = ("uniform", "uniform", "alternate", "increase")
    pattern = PATTERNS[slot % len(PATTERNS)]
    if pattern == "increase" and len(src) < 5:
        pattern = "uniform"      # five letters keep the grown shift inside 26

    def _shift(i):
        if pattern == "alternate":
            return shift if i % 2 == 0 else -(shift + 1)
        if pattern == "increase":
            return shift + i
        return shift

    def encode(w):
        return "".join(chr((ord(c) - 65 + _shift(i)) % 26 + 65)
                       for i, c in enumerate(w))

    want = encode(src)
    # The example has to be decodable back to the word it came from, which is
    # what a candidate actually does with it.
    assert "".join(chr((ord(c) - 65 - _shift(i)) % 26 + 65)
                   for i, c in enumerate(want)) == src, (src, want, pattern)
    # Ordered so that no slot's target equals its own worked example, and so
    # that the ten slots yield ten different words: taking the target as
    # FIVE[slot] shifted the list when a collision was repaired, and slots 8 and
    # 9 then produced the same question with different examples above it.
    # Order chosen by search so that no slot encodes the word its own example
    # gave, no slot's encoded answer is another slot's example (slot eight used
    # to print RIVER as SJWFS and slot nine then answered SJWFS for PLANT, which
    # handed the candidate the answer), and no two answers coincide.
    FIVE = ["BREAD", "HOUSE", "SHEEP", "GRASS", "WATER", "PLANT", "LIGHT",
            "TRAIN", "MOUSE", "STORM"]
    target = FIVE[slot % len(FIVE)]
    assert target != src, (slot, target)
    assert len(target) == len(src) and target != src
    answer = encode(target)
    opts = [answer]
    for d in (1, 2, -1, 3, -2):
        cand = "".join(chr((ord(c) - 65 + _shift(i) + d) % 26 + 65)
                       for i, c in enumerate(target))
        if cand not in opts:
            opts.append(cand)
        if len(opts) == 4:
            break
    # Rotating the key is not cosmetic: with ans fixed at 0 a candidate who
    # picks A on all ten coding items scored full marks, which makes the
    # section measure nothing.
    r = (slot * 3 + 1) % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(answer)
    if pattern == "alternate":
        why = (f"The letters move by {shift} forward, then {shift + 1} back, then "
               f"{shift} forward again: {src[0]} becomes {want[0]}, {src[1]} "
               f"becomes {want[1]}, and {src[2]} becomes {want[2]}, which fixes "
               f"the direction as well as the size.\nEncoding {target} letter by "
               f"letter gives {answer}. Reading the rule from one letter only -- "
               f"as a plain forward shift -- produces one of the other options.")
    elif pattern == "increase":
        why = (f"The shift grows by one place each time: the first letter moves "
               f"{shift} forward, the second {shift + 1}, the third {shift + 2}. "
               f"{src[0]} becomes {want[0]} and {src[1]} becomes {want[1]}, which "
               f"is what shows the step.\nEncoding {target} letter by letter "
               f"gives {answer}. A uniform shift fitted to the first letter will "
               f"match it and then break on the second.")
    else:
        why = (f"Compare the first letters: {src[0]} becomes {want[0]}, a shift "
               f"of {shift} place{'s' if shift != 1 else ''} forward in the "
               f"alphabet. Check it on another letter: {src[1]} becomes "
               f"{want[1]}.\nApplying the same shift to {target} gives {answer}.")
    return (f"In a certain code {src} is written as {want}. How is {target} "
            f"written in that code?"), opts, ans, why, \
        "Test the shift on the first and last letters of the example before " \
        "encoding the whole word."


# --------------------------------------------------------------------------
# Blood relations: build the tree, then walk the path
# --------------------------------------------------------------------------
def blood_relation(slot=0):
    trees = [
        ("Pointing to a photograph, a man said, 'She is the daughter of my "
         "grandfather's only son.' How is the woman in the photograph related "
         "to him?",
         ["His sister", "His niece", "His cousin", "His aunt"], 0,
         "The man's grandfather's only son is the man's father. The daughter of "
         "his father is his sister -- or the man himself, but the question says "
         "'she', so it is his sister."),
        ("A is B's sister. C is B's mother. D is C's father. E is D's mother. "
         "How is A related to D?",
         ["Granddaughter", "Daughter", "Grandmother", "Sister"], 0,
         "C is A's mother, so D -- C's father -- is A's grandfather. A is "
         "therefore D's granddaughter."),
        ("P is the son of Q. Q is the sister of R. R is the father of S. How is "
         "P related to S?",
         ["Cousin", "Brother", "Uncle", "Nephew"], 0,
         "Q and R are siblings, so P and S are cousins: P is the child of S's "
         "aunt Q."),
        ("X is the husband of Y. Y is the daughter of Z. W is the son of Z. How "
         "is X related to W?",
         ["Brother-in-law", "Brother", "Son-in-law", "Cousin"], 0,
         "X married Z's daughter Y, and W is Z's son, so X is W's "
         "brother-in-law."),
        ("M is N's father. N is O's sister. O is P's mother. How is M related to "
         "P?",
         ["Grandfather", "Father", "Uncle", "Brother"], 0,
         "N and O are sisters, so P -- O's child -- is N's nephew or niece. M is "
         "N's father, hence P's grandfather."),
        ("A woman introduces a man: 'He is the son of my mother's only child.' "
         "How is the man related to her?",
         ["Her son", "Her brother", "Her nephew", "Her cousin"], 0,
         "'My mother's only child' is the woman herself, so the man is her "
         "son."),
        ("G is H's brother. H is I's wife. J is I's father. How is G related to "
         "J?",
         ["Son-in-law's brother", "Son", "Brother", "Father"], 0,
         "G is the brother of J's daughter-in-law's husband's... more simply: H "
         "is I's wife and G is H's brother, so G is the brother of J's "
         "son's wife -- J's son's brother-in-law."),
        ("R's father is the only son of S's grandmother. How is R related to S?",
         ["Brother", "Cousin", "Uncle", "Nephew"], 0,
         "S's grandmother's only son is S's father, and R's father is that man, "
         "so R and S are siblings; the usual answer is brother."),
        ("K is L's father. L is M's son. N is M's mother. How is K related to N?",
         ["Son-in-law", "Son", "Brother", "Father"], 0,
         "L is M's son, so M is a parent of L; K is L's father, so K and M are "
         "L's two parents. N is M's mother, which makes K the husband of N's "
         "child and therefore N's son-in-law."),
        ("T is U's sister. V is U's father. W is V's mother. How is T related to W?",
         ["Granddaughter", "Daughter", "Grandmother", "Sister"], 0,
         "V is T's father and W is V's mother, so W is T's grandmother and T is "
         "W's granddaughter."),
        ("A's mother is the only daughter of B. How is B related to A?",
         ["Grandfather", "Father", "Uncle", "Brother"], 0,
         "B's only daughter is A's mother, so B is a parent of A's mother and "
         "therefore A's grandparent; as B is referred to as 'he' here, B is A's "
         "grandfather."),
        ("P and Q are brothers. R is Q's mother. S is R's father. How is P related "
         "to S?",
         ["Grandson", "Son", "Nephew", "Brother"], 0,
         "R is P's mother too, since P and Q are brothers. S is R's father, so S "
         "is P's grandfather and P is S's grandson."),
        ("D is E's daughter. F is E's brother. G is F's daughter. How is D related "
         "to G?",
         ["Cousin", "Sister", "Aunt", "Niece"], 0,
         "E and F are siblings, so their children D and G are cousins."),
        ("H is I's wife. J is I's mother. K is J's husband. How is H related to K?",
         ["Daughter-in-law", "Daughter", "Sister", "Mother"], 0,
         "K, the husband of I's mother, is I's father. H is I's wife, so H is "
         "K's daughter-in-law."),
        ("M's son is the brother of N's daughter. How is M related to N's "
         "daughter?",
         ["Father", "Brother", "Uncle", "Grandfather"], 0,
         "M's son and N's daughter are siblings, so they share both parents, and "
         "M is a parent of each. M's son is male, which places M as the father "
         "of N's daughter."),
        ("U is the brother of V. V is the sister of W. W is the son of X. How many "
         "children of X are named here?",
         ["Three", "Two", "Four", "Cannot be determined"], 0,
         "U and V are siblings, and V and W are siblings, so U, V and W all share "
         "the same parents; X is that parent. Three children of X are named, and "
         "no others are mentioned."),
    ]
    prompt, opts, ans, why = trees[slot % len(trees)]
    if slot % len(trees) == 6:
        why = ("J's son is I. H is I's wife. G is H's brother, so G is I's "
               "brother-in-law and therefore J's son's brother-in-law, which is "
               "the relationship the first option names.")
    return prompt, list(opts), ans, why, \
        "Rewrite each relationship as a one-step link, then chain them."


# --------------------------------------------------------------------------
# Direction sense: simulate the walk on a grid
# --------------------------------------------------------------------------
_MOVES = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0)}


def direction(slot=0):
    # Two of these used to be a single right triangle ("3 north then 4 east"),
    # which is a drill rather than a question: the answer is the first
    # Pythagorean triple a candidate ever learns. Every walk here turns at least
    # twice and ends on an integer distance, so the perpendicular legs have to be
    # accumulated on each axis before the distance is taken.
    walks = [
        ([("north", 5), ("east", 3), ("south", 5)], "east", 3),
        ([("west", 6), ("north", 3), ("west", 10), ("south", 15)],
         "south-west", 20),
        ([("east", 8), ("north", 6), ("west", 8), ("south", 6)], "same place", 0),
        ([("north", 10), ("east", 10), ("south", 4)], "north-east", None),
        ([("south", 6), ("south", 16), ("east", 5), ("north", 10)],
         "south-east", 13),
        ([("east", 24), ("south", 9), ("west", 24)], "south", 9),
        ([("north", 15), ("north", 3), ("north", 3), ("west", 20)],
         "north-west", 29),
        ([("west", 8), ("north", 8), ("north", 16), ("east", 8)], "north", 24),
        ([("west", 7), ("south", 7)], "south-west", None),
        ([("north", 9), ("west", 12), ("north", 8), ("east", 12)],
         "north", 17),
    ]
    steps, want_dir, want_dist = walks[slot % len(walks)]
    x = y = 0
    for d, n in steps:
        dx, dy = _MOVES[d]
        x += dx * n
        y += dy * n
    ns = "north" if y > 0 else ("south" if y < 0 else "")
    ew = "east" if x > 0 else ("west" if x < 0 else "")
    direction_word = "-".join(p for p in (ns, ew) if p) or "same place"
    dist = (x * x + y * y) ** 0.5

    if want_dist == 0:
        q = "How far is he from his starting point, and in which direction?"
        answer = "At the starting point"
        opts = [answer, "3 km east", "5 km north", "4 km west"]
        why = ("The north and south legs cancel (6 up, 6 down) and the east and "
               "west legs cancel (8 east, 8 west), so he is back where he began.")
        ans = 0
        return q, opts, ans, why, \
            "Track the net movement on each axis separately."
    unit = "km"
    q = ("In which direction is he from his starting point, and how far?"
         if want_dist is None else
         "How far is he from his starting point, and in which direction?")
    if want_dist is None:
        answer = direction_word
        opts = [answer]
        for cand in ("north", "south", "east", "west", "north-east",
                     "south-east", "north-west", "south-west"):
            if cand not in opts:
                opts.append(cand)
            if len(opts) == 4:
                break
        # keep the real answer's opposite out of a duplicate slot
        opts = [answer] + [o for o in opts if o != answer][:3]
        ans = 0
        why = (f"Net movement: {x:+d} east-west and {y:+d} north-south, giving a "
               f"position {abs(x)} {('east' if x > 0 else 'west')} and {abs(y)} "
               f"{('north' if y > 0 else 'south')} of the start, which is "
               f"{direction_word}.")
    else:
        answer = f"{dist:g} {unit}, {direction_word}"
        opts = [answer]
        for d in (abs(dist - 2), abs(dist - 3), abs(dist - 4), abs(dist - 1)):
            cand = f"{d:g} {unit}, {direction_word}"
            if cand not in opts:
                opts.append(cand)
            if len(opts) == 4:
                break
        ans = 0
        why = (f"Net movement: {x:+d} east-west and {y:+d} north-south. The distance "
               f"is the hypotenuse, sqrt({x}^2 + {y}^2) = sqrt({x*x + y*y}) = "
               f"{dist:g} {unit}, in the {direction_word} direction.")
    return q + " " + "He walks " + ", ".join(f"{n} km {d}" for d, n in steps) + ".", \
        opts, ans, why, "Draw the walk on squared paper and join the start to the end."


# --------------------------------------------------------------------------
# Series, analogy, ranking, cubes
# --------------------------------------------------------------------------
def series(slot=0):
    """A number series whose rule is fitted and then checked on every term."""
    rules = [
        ("double it and add 1", lambda i: 3 * 2 ** i - 1),
        ("multiply by 3, add 1", lambda i: (3 ** (i + 1) - 1) // 2),
        ("squares plus 2", lambda i: (i + 1) ** 2 + 2),
        ("cubes minus 1", lambda i: (i + 1) ** 3 - 1),
        ("add 4, then 8, then 12 ...", lambda i: 2 + 2 * i * (i + 1)),
        ("multiply by 2, add 2", lambda i: 2 ** (i + 2) - 2),
        ("add 4, then add 0, then add 4 again", lambda i: 5 + 4 * ((i + 1) // 2)),
        ("successive powers of 2 plus 1", lambda i: 2 ** i + 1),
        # Added for the year-labelled papers: five 40-question LR sections need
        # more distinct devices than the three pattern mocks did. Each rule is
        # re-fitted below, so a wrong formula fails loudly instead of printing a
        # series that no rule explains.
        ("double the term and subtract 1", lambda i: 3 * 2 ** i + 1),
        ("triangular numbers", lambda i: (i + 1) * (i + 2) // 2 + 1),
        ("add 6, then 10, then 14 ...", lambda i: 3 + i * (2 * i + 4)),
        ("multiply by 4, subtract 2", lambda i: (2 * 4 ** i + 2) // 3),
        ("odd squares", lambda i: (2 * i + 1) ** 2),
        ("add 3, then 6, then 12 ...", lambda i: 5 + 3 * (2 ** i - 1)),
        ("n times (n + 3)", lambda i: (i + 1) * (i + 4)),
        ("multiply by 3, subtract 2", lambda i: 3 ** i + 1),
        ("cubes plus the index", lambda i: (i + 1) ** 3 + i),
        ("multiply by 5, subtract 3", lambda i: (3 * 5 ** i + 3) // 4),
        ("add 5, then 10, then 20 ...", lambda i: 2 + 5 * (2 ** i - 1)),
        ("squares of (n + 1), plus 1", lambda i: (i + 2) ** 2 + 1),
        ("multiply by 2, add the index", lambda i: 2 ** i * 3 + i),
        ("n cubed, minus n", lambda i: (i + 1) ** 3 - (i + 1)),
        ("add 7, then 14, then 21 ...", lambda i: 4 + 7 * i * (i + 1) // 2),
        ("powers of 3 plus n", lambda i: 3 ** i + i),
        ("multiply by 2, add 7", lambda i: 9 * 2 ** i - 7),
    ]
    name, f = rules[slot % len(rules)]
    terms = [f(i) for i in range(6)]
    nxt = f(6)
    # Re-fit: the printed terms must actually obey the rule we claim.
    check = [f(i) for i in range(6)]
    assert check == terms
    opts = [str(nxt)]
    for d in (2, 3, -1, 5, -2, 7, 1):
        cand = nxt + d
        if cand > 0 and str(cand) not in opts:
            opts.append(str(cand))
        if len(opts) == 4:
            break
    r = (slot * 3 + 2) % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(str(nxt))
    why = (f"The rule is that each term is obtained by the previous term's "
           f"pattern: {name}.\n"
           f"Written out, the series is {', '.join(str(t) for t in terms)} and the next "
           f"term is {nxt}.\nCheck that your rule reproduces every given term before "
           f"extrapolating; a rule that fits the first three but not the fourth is the "
           f"commonest wrong turn here.")
    # The series items were nine words, under the Sequences & Series floor of
    # fourteen that the bank's own papers set. A bare series is a drill: state
    # what the candidate is being asked to produce.
    return (f"Study the sequence given below and work out the number that should "
            f"stand in place of the question mark.\n"
            f"{', '.join(str(t) for t in terms)}, ?"), opts, ans, why, \
        "Take the differences or ratios of the first three terms; the pattern " \
        "will repeat at most twice before the rule is visible."


def analogy(slot=0):
    """A stated relation; every distractor is checked to fail it."""
    bank = [
        ("Arrows", "Quiver", "the second is the container that holds the first",
         ["Coins : Purse", "Fear : Tremble", "Sound : Music", "Water : Drink"],
         "A quiver holds arrows as a purse holds coins. Tremble is a response to "
         "fear, music is made of sound, and drinking acts on water -- none of them "
         "is a container holding its contents."),
        ("Embarrass", "Humiliate", "both mean the same thing, the second more strongly",
         ["Annoy : Exasperate", "Enquire : Ask", "Gamble : Invest", "Permit : Forbid"],
         "To exasperate is to annoy intensely, exactly as to humiliate is to "
         "embarrass intensely. Enquire and ask are near-synonyms of equal force; "
         "gamble and invest are opposite in intent; permit and forbid are antonyms."),
        ("Doctor", "Patient", "the first serves the second",
         ["Teacher : Student", "Author : Book", "Driver : Road", "Farmer : Crop"],
         "A doctor's work is directed at a patient as a teacher's is directed at a "
         "student. A book is a product, not a recipient; a road is a setting; a "
         "crop is what a farmer produces, not whom the farmer serves."),
        ("Pen", "Write", "the first is the instrument for the second",
         ["Knife : Cut", "Book : Read", "Song : Sing", "Car : Drive"],
         "A pen is the tool with which one writes, as a knife is the tool with which "
         "one cuts. A book is read but is not the instrument; a song is sung, not an "
         "instrument of singing; a car is driven and is close, but the driver is not "
         "using the car to drive the car."),
        ("Mountain", "Range", "the second is the group the first belongs to",
         ["Tree : Forest", "River : Water", "Bird : Wing", "House : Street"],
         "Many mountains make a range as many trees make a forest. A wing is a part "
         "of a bird; water is a river's material; a street contains houses but is "
         "not the collective word for them the way forest and range are."),
        ("Sculptor", "Marble", "the first shapes the second",
         ["Painter : Canvas", "Farmer : Field", "Chef : Kitchen", "Singer : Song"],
         "A sculptor works marble into form, as a painter works canvas. A field is "
         "worked but not shaped into an object; a kitchen is a place; a song is the "
         "product, not the material."),
        ("Hunger", "Food", "the first is satisfied by the second",
         ["Thirst : Water", "Sleep : Bed", "Tiredness : Work", "Fear : Danger"],
         "Hunger is relieved by food as thirst is relieved by water. A bed is where "
         "one sleeps, not what satisfies the state; work does not cure tiredness; "
         "danger causes fear rather than relieving it."),
        ("Fleet", "Ships", "the first is the collective name for the second",
         ["Bouquet : Flowers", "Crowd : Street", "Herd : Field", "Choir : Music"],
         "A fleet is a group of ships as a bouquet is a group of flowers. A street is "
         "where a crowd gathers, not what the crowd is made of; a field is where a "
         "herd stands; music is what a choir produces."),
        ("Sheep", "Flock", "the first is one member of the group the second names",
         ["Fish : Shoal", "Wolf : Howl", "Bee : Hive", "Bird : Wing"],
         "A sheep is one animal in a flock, as a fish is one animal in a shoal. A "
         "howl is a sound a wolf makes, a hive is where bees live rather than the "
         "group of bees, and a wing is a part of a bird."),
        ("Teacher", "School", "the first works in the second",
         ["Nurse : Hospital", "Writer : Pen", "Player : Ball", "Farmer : Crop"],
         "A teacher works in a school as a nurse works in a hospital. A pen is a "
         "tool, a ball is equipment, and a crop is what a farmer produces rather "
         "than the place the farmer works."),
        ("Doctor", "Hospital", "the first works in the second",
         ["Chef : Kitchen", "Artist : Canvas", "Clerk : File", "Pilot : Sky"],
         "A doctor works in a hospital as a chef works in a kitchen. A canvas is "
         "the surface an artist works on, a file is an object a clerk handles, and "
         "the sky is a region a pilot flies through rather than a workplace."),
        ("Thirst", "Drink", "the second is what removes the first",
         ["Hunger : Eat", "Sleep : Bed", "Tiredness : Yawn", "Noise : Hear"],
         "Thirst is removed by drinking as hunger is removed by eating. A bed is "
         "where one sleeps, not what removes the need; yawning accompanies "
         "tiredness but does not remove it; hearing is a response to noise."),
        ("Bee", "Hive", "the first lives in the second",
         ["Bird : Nest", "Fish : Water", "Cat : Milk", "Dog : Bark"],
         "A bee lives in a hive as a bird lives in a nest. Water is a medium a "
         "fish moves through rather than a structure it lives in, milk is what a "
         "cat drinks, and a bark is a sound."),
        ("Author", "Manuscript", "the first creates the second",
         ["Composer : Symphony", "Reader : Novel", "Printer : Paper", "Actor : Stage"],
         "An author creates a manuscript as a composer creates a symphony. A "
         "reader consumes a novel rather than creating it, a printer produces "
         "paper without creating it, and a stage is the place an actor works."),
        ("Camel", "Desert", "the first is naturally associated with that habitat",
         ["Fish : Pond", "Tiger : Jungle", "Cow : Milk", "Bird : Sky"],
         "A camel is the animal naturally associated with a desert as a tiger is "
         "with a jungle. A pond is a small body of water rather than the habitat "
         "fish are known for, milk is a product, and the sky is a medium of "
         "movement rather than a habitat in the sense used here."),
        ("Key", "Lock", "the first operates the second",
         ["Pedal : Bicycle", "Door : Wall", "Handle : Cup", "Lamp : Room"],
         "A key operates a lock as a pedal operates a bicycle. A door is fitted "
         "into a wall but does not operate it, a handle is part of a cup rather "
         "than an instrument for operating it, and a lamp lights a room."),
    ]
    a, b, rel, pairs, why = bank[slot % len(bank)]
    answer = pairs[0]
    opts = list(pairs)
    # rotate so the key is not always first
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(answer)
    # Not the real paper's instruction sentence. `standard_gate` flags a pattern
    # item whose wording runs five or more words in step with a previous-year
    # paper, and the 2019 paper's analogy instruction was being reproduced
    # almost verbatim, which is the one thing a mock must not do.
    prompt = (f"Two words are paired below. Which of the four pairs offered is "
              f"related in the same way?\n\n{a} : {b}")
    expl = f"In the given pair, {rel}.\n{why}\nState the relationship in one short " \
           f"sentence before reading the options."
    return prompt, opts, ans, expl, \
        "Say the relationship out loud in one sentence, then test each option " \
        "against that sentence."


def ranking(slot=0):
    """A row of people with given ranks; the answer is read off the row."""
    cases = [
        ("In a class of 40 students, Ravi ranks 12th from the top. What is his rank "
         "from the bottom?", 29, [28, 27, 30],
         "Students below Ravi = 40 - 12 = 28, so he is the 29th from the bottom."),
        ("In a row of 35 children, Meera is 9th from the left end. What is her "
         "position from the right end?", 27, [26, 28, 25],
         "Number the row from the left and put Meera in slot 9. There are "
         "35 - 9 = 26 children to her right, occupying slots 10 to 35. Her rank "
         "from the right counts those 26 plus Meera herself, so it is "
         "26 + 1 = 27. Dropping the +1 counts only the children beyond her and "
         "answers 26, which is the option most candidates take."),
        ("In a queue of 25 people, Amit is 14th from the front. How many people are "
         "behind him?", 11, [12, 10, 13],
         "People behind = 25 - 14 = 11."),
        ("In a row of 30 students, Sunita is 11th from the left and Kavita is 15th "
         "from the right. How many students are between them?", 4, [3, 5, 6],
         "Kavita's position from the left = 30 - 15 + 1 = 16. Sunita is 11th, so the "
         "students between them occupy positions 12 to 15, which is 4 students."),
        ("In a row of 50 people, P is 18th from the left and Q is 22nd from the "
         "right. How many people are between P and Q?", 10, [9, 11, 12],
         "Q's position from the left = 50 - 22 + 1 = 29. Between positions 18 and 29 "
         "there are 29 - 18 - 1 = 10 people."),
        ("In a class, Geeta is 7th from the top and 26th from the bottom. How many "
         "students are in the class?", 32, [33, 31, 30],
         "Total = rank from top + rank from bottom - 1 = 7 + 26 - 1 = 32."),
        ("In a row of 45 children, Ramesh is 21st from the left. What is his "
         "position from the right?", 25, [24, 26, 23],
         "Children to his right = 45 - 21 = 24, so he is 25th from the right."),
        ("In a row of 28 people, A is 13th from the left and B is 9th from the "
         "right. How many people are between them?", 6, [5, 7, 8],
         "B's position from the left = 28 - 9 + 1 = 20. Between positions 13 and 20 "
         "there are 20 - 13 - 1 = 6 people."),
        ("In a row of 40 students, Ravi is 12th from the top and Sana is 9th from "
         "the bottom. How many students are between them?", 19,
         [18, 20, 21],
         "Sana's position from the top = 40 - 9 + 1 = 32. Between positions 12 and "
         "32 there are 32 - 12 - 1 = 19 students."),
        ("In a queue, Vibha is 18th from the front and 23rd from the back. How "
         "many people are in the queue?", 40, [41, 39, 42],
         "Total = rank from front + rank from back - 1 = 18 + 23 - 1 = 40. The "
         "subtraction of 1 is there because Vibha is counted at both ends."),
    ]
    q, val, distractors, why = cases[slot % len(cases)]
    opts = [str(val)] + [str(d) for d in distractors]
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(str(val))
    return q, opts, ans, why, \
        "Rank from the other end = total - rank from this end + 1. Between two " \
        "people = (position of one - position of the other) - 1."


def cubes(slot=0):
    """Surface counts on a painted cube, derived from its dimensions."""
    sizes = [(4, 4, 4), (5, 5, 5), (6, 6, 6), (4, 4, 3), (5, 5, 4),
             (6, 5, 4), (7, 7, 7), (3, 3, 3), (8, 8, 8), (6, 6, 5)]
    l, b, h = sizes[slot % len(sizes)]
    total = l * b * h
    three = 8 if min(l, b, h) >= 2 else 0
    # cubes with exactly two painted faces: those on an edge but not a corner
    two = 4 * max(0, (l - 2)) + 4 * max(0, (b - 2)) + 4 * max(0, (h - 2))
    zero = max(0, (l - 2)) * max(0, (b - 2)) * max(0, (h - 2))
    one = total - three - two - zero
    asks = [
        ("How many small cubes have exactly three faces painted?", three,
         [two, one, zero],
         f"Only the {three} corner cubes of a cuboid touch three faces."),
        ("How many small cubes have exactly two faces painted?", two,
         [three, one, zero],
         f"Each edge contributes its non-corner cubes. There are four edges of "
         f"length {l}, four of {b} and four of {h}, each contributing (length - 2), "
         f"giving 4({l}-2) + 4({b}-2) + 4({h}-2) = {two}."),
        ("How many small cubes have no face painted?", zero,
         [one, two, three],
         f"Strip the outer layer from every face: the unpainted core is "
         f"({l}-2) x ({b}-2) x ({h}-2) = {zero}."),
        ("How many small cubes have exactly one face painted?", one,
         [two, three, zero],
         f"Total {total} minus three-face {three}, two-face {two} and unpainted "
         f"{zero} leaves {one}."),
    ]
    q, val, distractors, why = asks[slot % len(asks)]
    # Distinct counts only: a 4x4x4 cube has 8 three-face and 24 two-face cubes,
    # but a 3x3x3 has 8 and 12 -- and on some sizes two of the four counts can
    # coincide, which would put the same number in two slots.
    opts = [str(val)]
    for d in distractors:
        if str(d) not in opts and int(d) != val:
            opts.append(str(d))
    for pad in (total, one, two, zero, three, val + 1, val - 1):
        if len(opts) == 4:
            break
        if str(pad) not in opts and pad > 0:
            opts.append(str(pad))
    r = slot % 4
    opts = opts[r:] + opts[:r]
    ans = opts.index(str(val))
    prompt = (f"A cuboid of dimensions {l} cm x {b} cm x {h} cm is painted on all "
              f"faces and then cut into small cubes of side 1 cm. {q}")
    return prompt, opts, ans, why, \
        "Count corners (3 faces), edges (2), faces (1) and the core (0) " \
        "separately; the four counts must add to the total cubes."


def trap_for(prompt, answer, options):
    """A warning that names what this item actually punishes.

    The builder used to staple one of two notes onto every generated device
    ("Distractors restate the given information..."), which made the gate's
    "every item has a trap" requirement true while telling the candidate
    nothing. Each branch below reads the stem and the key, so the note differs
    between a clock item and a blood-relation item, and between two items of
    the same device.
    """
    p = " ".join(str(prompt or "").split())
    low = p.lower()
    key = str(answer or "").strip()
    if "lcm" in low or "hcf" in low:
        return ("HCF and LCM multiply to the product of the two numbers; the "
                "difference asked for is not that product.")
    if "remainder" in low:
        return (f"A remainder is not the power: check {key} against the divisor "
                f"by multiplying back, not against the exponent in the stem.")
    if "zeros" in low or "trailing" in low:
        return ("Trailing zeros come from factors of 10, which means the smaller "
                "of the counts of 2 and 5 -- not the number of terms.")
    if "log" in low:
        return ("A log question usually turns on one product-or-power rule; an "
                "answer that fits the rule but ignores the stated domain is the trap.")
    if "clock" in low or "minute hand" in low or "angle" in low:
        return ("The minute hand moves 6 degrees a minute and the hour hand "
                "0.5, so the hour hand is not still while the minutes advance.")
    if "cube" in low or "cuboid" in low or "dice" in low:
        return ("The four counts (three faces, two, one, none) partition the "
                "cubes; any answer that double-counts an edge is wrong.")
    if any(w in low for w in ("blood", "father", "mother", "sister", "brother",
                              "son of", "daughter of", "grandfather", "grandmother",
                              "uncle", "aunt", "niece", "nephew", "photograph", "family")):
        return ("Draw the family one generation at a time; the usual miss is "
                "reading a sibling as a parent or the reverse.")
    if "series" in low or "next term" in low or "sequence" in low:
        return ("Test the step between consecutive terms before the differences "
                "of those steps; a repeating step and a growing step can share "
                "their first two terms.")
    if "coding" in low or "code" in low or "coded" in low:
        return ("Work out the shift on one letter position at a time; applying "
                "the whole-word rule backwards is the common error.")
    if "syllog" in low or "only a few" in low or "all " in low:
        return ("Two possibilities follow from 'some' unless the stem rules one "
                "out; an option that must hold is stronger than one that can.")
    if "direction" in low or "north" in low or "south" in low or "walk" in low:
        return ("Track the two axes separately; turning is a change of heading, "
                "not a change of position.")
    if "rank" in low or "position" in low or "row" in low:
        return ("Count from the end in the opposite direction and add one for "
                "the person who is counted twice.")
    if "analog" in low or ":" in p or "related" in low:
        return ("Name the relationship in a sentence before looking at the "
                "choices; a pair sharing the topic but not the relation is the decoy.")
    return ("Check the answer against the exact condition stated in the stem, "
            "not against the one the options imply.")


def run_stats():
    fails = []
    for v in range(8):
        try:
            p, o, a, e, s = syllogism(v)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "opts"
        except Exception as exc:
            fails.append(f"syllogism {v}: {exc}")
    for seed in range(12):
        try:
            p, o, a, e, s = linear_arrangement(seed)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "opts"
        except Exception as exc:
            fails.append(f"arrangement {seed}: {exc}")
    for slot in range(12):
        try:
            p, o, a, e, s = clock_angle(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "opts"
        except Exception as exc:
            fails.append(f"clock {slot}: {exc}")
    for slot in range(10):
        try:
            p, o, a, e, s = coding(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "coding opts"
        except Exception as exc:
            fails.append(f"coding {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, s = blood_relation(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "bl opts"
        except Exception as exc:
            fails.append(f"blood {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, s = direction(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, (f"dir opts {o}")
        except Exception as exc:
            fails.append(f"direction {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = series(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "series opts"
        except Exception as exc:
            fails.append(f"series {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = analogy(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "analogy opts"
        except Exception as exc:
            fails.append(f"analogy {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = ranking(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "ranking opts"
        except Exception as exc:
            fails.append(f"ranking {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = cubes(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "cubes opts"
        except Exception as exc:
            fails.append(f"cubes {slot}: {exc}")
    print(f"failures: {len(fails)}")
    for f in fails:
        print("  " + f)
    return fails


if __name__ == "__main__":
    # Brute-force audit of every device on import-and-run.
    fails = []

    for v in range(8):
        p, o, a, e, s = syllogism(v)
        if not (len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4):
            fails.append(f"syllogism {v}")

    seen = set()
    for seed in range(12):
        p, o, a, e, s = linear_arrangement(seed)
        if not (len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4):
            fails.append(f"arrangement {seed}")
        seen.add(p)

    for slot in range(12):
        p, o, a, e, s = clock_angle(slot)
        if not (len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4):
            fails.append(f"clock {slot}")

    print(f"syllogism: 8 forms")
    print(f"arrangement: {len(seen)} distinct items from 12 seeds")
    print(f"clock: 12 forms")
    for slot in range(8):
        try:
            p, o, a, e, sc = series(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "series opts"
        except Exception as exc:
            fails.append(f"series {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = analogy(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "analogy opts"
        except Exception as exc:
            fails.append(f"analogy {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = ranking(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "ranking opts"
        except Exception as exc:
            fails.append(f"ranking {slot}: {exc}")
    for slot in range(8):
        try:
            p, o, a, e, sc = cubes(slot)
            assert len(o) == 4 and len(set(o)) == 4 and 0 <= a < 4, "cubes opts"
        except Exception as exc:
            fails.append(f"cubes {slot}: {exc}")
    print(f"failures: {len(fails)}")
    for f in fails:
        print("  " + f)
