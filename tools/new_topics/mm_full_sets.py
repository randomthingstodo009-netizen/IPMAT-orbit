"""Complete 25-question Modern Maths topic sets for the QA shelf.

The original full set is retained for the five topics that already had one.
This builder adds two fresh 20-MCQ/5-SA variants to those topics, and three
full variants for Sets and synthetic-table Data Interpretation. No questions
are PYQ transcriptions. Values are generated deterministically and solution
keys are calculated in the builders.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import mcq, sa, slot_for
import mm_core

DURATION = 40
EXPLANATIONS = (
    "The examination rewards a precise model before calculation.",
    "Use the stated constraint to identify the valid count, then simplify. The result is {answer}.",
    "Write the governing formula first; it prevents unnecessary casework.",
    "Do not count an excluded, repeated, or overlapping case twice.",
)


def fmt(value):
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, float):
        return f"{value:.4f}".rstrip("0").rstrip(".")
    return str(value)


def distractors(value):
    if isinstance(value, Fraction):
        candidates = [value + 1, value - 1, value + Fraction(1, max(2, value.denominator))]
    elif isinstance(value, (int, float)):
        candidates = [value + 1, value - 1, value * 2 if value else 2]
    else:
        candidates = [f"{value} (I)", f"{value} (II)", f"{value} (III)"]
    out = []
    for candidate in candidates:
        text = fmt(candidate)
        if text != fmt(value) and text not in out:
            out.append(text)
    bump = 2
    while len(out) < 3:
        out.append(fmt(value + bump))
        bump += 1
    return out[:3]


class Paper:
    def __init__(self, topic, version, prefix):
        self.topic, self.version, self.prefix = topic, version, prefix
        self.items = []
        self.mcq_no = self.sa_no = 0

    def m(self, prompt, answer, concept, steps, shortcut, trap, *, figures=None, wrong=None):
        self.mcq_no += 1
        qid = f"{self.prefix}-m{self.version}-q{self.mcq_no:02d}"
        q = mcq(qid, "Modern Maths", prompt, fmt(answer), wrong if wrong is not None else distractors(answer),
                concept, steps, shortcut, trap,
                slot=slot_for(self.mcq_no - 1))
        if figures:
            q["figures"] = figures
        self.items.append(q)

    def s(self, prompt, answer, concept, steps, shortcut, trap, *, figures=None):
        self.sa_no += 1
        qid = f"{self.prefix}-m{self.version}-s{self.sa_no:02d}"
        q = sa(qid, "Modern Maths", prompt, fmt(answer), concept, steps, shortcut, trap)
        if figures:
            q["figures"] = figures
        self.items.append(q)

    def finish(self):
        if (len(self.items), self.mcq_no, self.sa_no) != (25, 20, 5):
            raise ValueError(f"{self.prefix} set {self.version}: bad shape")
        return self.items


def _committee(p, i, rep):
    men, women, seats = 6 + i % 3, 5 + (i + rep) % 3, 4 + i % 2
    required_women = 2 + i % 2
    answer = comb(women, required_women) * comb(men, seats - required_women)
    p.m(f"A {seats}-person committee is selected from {men} men and {women} women. Exactly {required_women} members must be women. How many committees are possible?",
        answer, "Choose the required composition independently from the two groups.",
        f"Choose {required_women} women and {seats-required_women} men: C({women},{required_women}) × C({men},{seats-required_women}) = {answer}.",
        "Fix the gender composition before applying combinations.",
        "Permutations overcount because a committee has no internal order.")


def _pair_apart(p, i, rep):
    version = rep - i // 10
    n = 5 + (i % 10 + 2 * version + 3 * (i // 10)) % 6
    all_ways = factorial(n)
    adjacent = 2 * factorial(n - 1)
    p.m(f"{n} distinct speakers are arranged in a row. Two specified speakers must not stand next to each other. How many line-ups are possible?",
        all_ways - adjacent, "Use the complement of the forbidden adjacent block.",
        f"All line-ups={n}!={all_ways}. Treating the pair as one block gives 2×({n-1})!={adjacent}. The required count is {all_ways}−{adjacent}={all_ways-adjacent}.",
        "Count all orders and subtract the two orientations of the block.",
        f"Subtracting only ({n-1})! forgets that the pair can be internally reversed.")


def _pair_together(p, i, rep):
    version = rep - i // 10
    n = 6 + (i % 10 + 2 * version + 3 * (i // 10)) % 6
    answer = 2 * factorial(n - 1)
    p.m(f"{n} distinct books are placed on a shelf. Two specified books must be adjacent. How many arrangements satisfy this?",
        answer, "Treat the adjacent pair as one object, then restore its two internal orders.",
        f"The block and the other {n-2} books give {n-1} objects: ({n-1})! orders. The pair has 2 orders, so the count is 2×({n-1})!={answer}.",
        "Collapse the pair to a block before arranging.",
        f"({n-1})! omits the internal order of the two specified books.")


def _word_arrangements(p, i, rep):
    a, b, c = 2 + i % 2, 2 + (i + rep) % 2, 1 + (i // 2) % 2
    n = a + b + c
    answer = factorial(n) // (factorial(a) * factorial(b) * factorial(c))
    p.m(f"How many distinct arrangements can be made from {a} identical A-tiles, {b} identical B-tiles and {c} identical C-tiles, using every tile?",
        answer, "Repeated objects make permutations indistinguishable within each letter.",
        f"There are {n} positions; divide {n}! by {a}!{b}!{c}!: {n}!/({a}!{b}!{c}!)={answer}.",
        "Use the multinomial coefficient.",
        f"{n}! counts labelings of identical tiles as if each were different.")


def _circular(p, i, rep):
    version = rep - i // 10
    n = 6 + (i % 10 + 2 * version + 3 * (i // 10)) % 6
    answer = factorial(n - 1)
    p.m(f"In how many ways can {n} distinct people sit around a circular table if rotations are considered identical?",
        answer, "Circular arrangements identify rotations, so fix one person as an anchor.",
        f"Fix one seat to remove rotational duplicates. Arrange the remaining {n-1} people in ({n-1})!={answer} ways.",
        "For n distinct people around a circle, use (n−1)!.",
        f"Using {n}! counts each circular seating {n} times.")


def _positive_compositions(p, i, rep):
    boxes, total = 4 + i % 2, 13 + 2 * i + rep
    answer = comb(total - 1, boxes - 1)
    p.m(f"In how many ways can {total} identical tokens be distributed among {boxes} labelled boxes if every box receives at least one token?",
        answer, "Positive integer solutions are stars and bars after reserving one token per box.",
        f"Reserve {boxes} tokens, leaving {total-boxes}. The count is C({total-1},{boxes-1})={answer}.",
        f"For positive allocations, place {boxes-1} dividers among {total-1} positions.",
        f"C({total+boxes-1},{boxes-1}) is the non-negative version and allows empty boxes.")


def _choose_at_least(p, i, rep):
    w, m, seats, lower = 6 + i % 2, 5 + rep + i // 10, 4 + i % 2, 2
    answer = sum(comb(w, k) * comb(m, seats-k) for k in range(lower, min(w, seats)+1) if 0 <= seats-k <= m)
    p.m(f"A panel of {seats} is selected from {w} women and {m} men. At least {lower} women must be on the panel. How many panels are possible?",
        answer, "Split the count by the number of women selected.",
        f"Sum C({w},k)C({m},{seats}-k) for k={lower} through {seats}; the terms total {answer}.",
        "List only feasible group compositions before adding.",
        f"C({w+m},{seats}) ignores the minimum-women condition.")


def _distinct_letters(p, i, rep):
    version = rep - i // 10
    n = 7 + (i % 10 + 2 * version + 3 * (i // 10)) % 5
    r = 3 + (i % 10 + 2 * version + 3 * (i // 10)) % 4
    answer = factorial(n) // factorial(n-r)
    p.m(f"A {r}-letter code is formed from {n} distinct letters, with no letter repeated. How many codes are possible?",
        answer, "A code is ordered, so use permutations rather than combinations.",
        f"There are {n} choices for the first position, then {n-1}, and so on: {n}P{r}={answer}.",
        f"Multiply the decreasing choice counts for {r} ordered positions.",
        f"C({n},{r}) ignores the order of the code.")


def _nonnegative_solutions(p, i, rep):
    total = 9 + i + rep
    answer = comb(total + 2, 2)
    p.m(f"How many non-negative integer triples (x,y,z) satisfy x+y+z={total}?",
        answer, "Stars and bars counts non-negative integer solutions.",
        f"Place 2 dividers among {total+2} positions: C({total+2},2)={answer}.",
        f"For three non-negative variables summing to {total}, use C({total+2},2).",
        f"C({total-1},2) is the positive-solution count, not the non-negative count.")


def _groups(p, i, rep):
    a, b = 4 + i % 3, 5 + rep + i % 2
    answer = a * b
    p.m(f"A project requires one analyst from a team of {a} and one designer from a different team of {b}. How many pairs of representatives can be chosen?",
        answer, "The choices come from distinct roles and multiply by the product rule.",
        f"Choose one analyst in {a} ways and one designer in {b} ways: {a}×{b}={answer}.",
        "Independent choices from the two teams multiply.",
        "Adding the group sizes counts single people, not analyst-designer pairs.")


def _pnc_mcq(p, i, rep):
    (_committee, _pair_apart, _pair_together, _word_arrangements, _circular,
     _positive_compositions, _choose_at_least, _distinct_letters,
     _nonnegative_solutions, _groups)[i % 10](p, i, rep)


def _pnc_sa(p, i, rep):
    if i == 0:
        n = 8 + rep
        ans = factorial(n) // 2
        p.s(f"{n} distinct runners line up for a photograph. How many line-ups place runner A somewhere before runner B?", ans,
            "For two specified distinct people, symmetry divides all permutations equally between the two relative orders.",
            f"There are {n}! total orders. Exactly half have A before B: {n}!/2={ans}.",
            "Use the equal-probability relative order of A and B.",
            "Do not multiply by 2: A-before-B is one of the two equally sized cases.")
    elif i == 1:
        boxes, total = 5, 15 + rep
        ans = comb(total - 1, boxes - 1)
        p.s(f"How many positive integer solutions are there to x₁+x₂+x₃+x₄+x₅={total}?", ans,
            "Positive solutions use stars and bars after assigning one to each variable.",
            f"The count is C({total-1},4)={ans}.", "Apply C(n−1,k−1) for k positive parts.", "The non-negative formula would overcount solutions containing zeros.")
    elif i == 2:
        n = 7 + rep
        ans = comb(n, 3)
        p.s(f"A committee of 3 is selected from {n} eligible volunteers. How many committees are possible?", ans,
            "A committee is an unordered selection.", f"C({n},3)={ans}.", "Use combinations when order has no meaning.", "nP3 counts each committee in six internal orders.")
    elif i == 3:
        n = 7 + rep
        ans = factorial(n - 1)
        p.s(f"How many circular seatings are possible for {n} distinct guests if rotations are identical?", ans,
            "Fix one guest to eliminate rotational duplicates.", f"The remaining {n-1} guests can be ordered in ({n-1})!={ans} ways.", "Anchor one person, then permute the rest.", "Using n! counts each rotation as new.")
    else:
        a, b = 3 + rep, 4 + rep
        ans = comb(a+b, a)
        p.s(f"How many shortest paths move {a} steps east and {b} steps north, in any order?", ans,
            "A path is an arrangement of identical east and north moves.",
            f"Choose the {a} east-move positions among {a+b}: C({a+b},{a})={ans}.",
            "Choose where one direction occurs; the other positions are forced.",
            "(a+b)! treats identical moves in the same direction as distinct.")


def _build_pnc(version):
    p = Paper("pnc", version, "mmf-pnc")
    for i in range(20): _pnc_mcq(p, i, version + i // 10)
    for i in range(5): _pnc_sa(p, i, version)
    return p.finish()


# Probability questions use exact fractions throughout. Each MCQ rotates among
# conditional spaces, complements, hypergeometric counting and independence.
def _prob_mcq(p, i, rep):
    t = i % 10
    if t == 0:
        threshold = 7 + rep + i // 10
        fav = sum(1 for a in range(1,7) for b in range(1,7) if a+b >= threshold)
        ans = Fraction(fav,36)
        p.m(f"Two fair dice are rolled. What is the probability their sum is at least {threshold}?", ans,
            "The ordered outcomes of two fair dice are equally likely.", f"There are {fav} ordered pairs meeting the condition out of 36, so the probability is {fmt(ans)}.",
            "Count pairs by the first die, or list the small upper-triangle region.", "The outcomes (a,b) and (b,a) are distinct unless a=b.")
    elif t == 1:
        r,b,g = 4+i%3, 3+rep, 2+(i+rep)%3
        ans=Fraction(comb(r,2)+comb(b,2)+comb(g,2),comb(r+b+g,2))
        p.m(f"A box contains {r} red, {b} blue and {g} green counters. Two are drawn without replacement. What is the probability they match in colour?",ans,
            "Same-colour pairs are disjoint cases; count pairs in each colour.", f"Favourable pairs=C({r},2)+C({b},2)+C({g},2)={comb(r,2)+comb(b,2)+comb(g,2)}. Total pairs=C({r+b+g},2)={comb(r+b+g,2)}; probability={fmt(ans)}.",
            "Use combinations to avoid ordered-draw bookkeeping.", "Do not assume replacement; the second draw has a smaller pool.")
    elif t == 2:
        pa, pb = Fraction(1,50), Fraction(3,50+10*rep+10*(i//10))
        wa, wb = 3, 2
        num=wa*pa; den=wa*pa+(5-wa)*pb; ans=num/den
        p.m(f"Two suppliers deliver {wa} and {5-wa} equal-sized crates. A crate from the first supplier has defect probability {fmt(pa)}; from the second it is {fmt(pb)}. Given a defective item came from a randomly chosen crate, what is the probability it was from the first supplier?",ans,
            "Bayes' rule compares each source's contribution to all defective items.", f"The weighted defective rates are {wa}×{fmt(pa)} and {5-wa}×{fmt(pb)}. The required share is {fmt(num)}/({fmt(num)}+{fmt((5-wa)*pb)})={fmt(ans)}.",
            "Imagine equal crate counts and compare expected defects by source.", "The source share alone is not the posterior after observing a defect.")
    elif t == 3:
        version=rep-i//10
        n=5+(i%10+2*version+3*(i//10))%6
        ans=1-Fraction(5,6)**n
        p.m(f"A fair die is rolled {n} times. What is the probability of seeing at least one 6?",ans,
            "The complement of at least one success is no successes.", f"P(no 6)=(5/6)^{n}; hence P(at least one 6) = 1−(5/6)^{n}={fmt(ans)}.",
            "Use the complement rather than splitting overlapping cases.", "n/6 is not valid because multiple sixes can occur in one trial sequence.")
    elif t == 4:
        total=36; lo=9+(i%2)+(rep%2)+2*(i//10)
        conditioned=[(a,b) for a in range(1,7) for b in range(1,7) if a+b>=lo]
        good=sum(1 for a,b in conditioned if max(a,b)==6)
        ans=Fraction(good,len(conditioned))
        p.m(f"Two fair dice are rolled. Given that their sum is at least {lo}, what is the probability that at least one die shows 6?",ans,
            "Conditioning replaces the full sample space with only outcomes satisfying the given sum.", f"There are {len(conditioned)} outcomes with sum at least {lo}; {good} contain a 6. Thus the conditional probability is {fmt(ans)}.",
            "Restrict the denominator first, then count favourable ordered outcomes.", "Using 36 as denominator ignores the condition.")
    elif t == 5:
        suit=("hearts","spades","clubs","diamonds")[(i//10+rep)%4]
        ans=Fraction(comb(13,2),comb(52,2))
        p.m(f"Two cards are drawn without replacement from a standard deck. What is the probability both are {suit}?",ans,
            "Count two-card hands within the suit over all two-card hands.", f"There are C(13,2) heart pairs among C(52,2) total pairs; after simplifying the probability is {fmt(ans)}.",
            "The sequential form (13/52)(12/51) gives the same result.", "The denominator is not 13×13 because the draw is without replacement.")
    elif t == 6:
        a=Fraction(2+rep%2,5)
        b=Fraction(1,2+(rep+i//10)%2)
        ans=a*(1-b)+(1-a)*b
        p.m(f"Independent events A and B have probabilities {fmt(a)} and {fmt(b)}. What is the probability exactly one occurs?",ans,
            "Exactly one is A without B, or B without A.", f"P(A)P(not B)+P(not A)P(B)={fmt(a)}×{fmt(1-b)}+{fmt(1-a)}×{fmt(b)}={fmt(ans)}.",
            "For independent events use p(1−q)+(1−p)q.", "P(A)+P(B) includes the both-event case twice.")
    elif t == 7:
        version=rep-i//10
        n=4+(i%10+2*version+3*(i//10))%6; ans=Fraction(sum(comb(n,k) for k in range(2,n+1)),2**n)
        p.m(f"A fair coin is tossed {n} times. What is the probability of at least two heads?",ans,
            "Outcomes with k heads are counted by combinations.", f"Favourable outcomes are Σ C({n},k) for k=2,…,{n}, totaling {sum(comb(n,k) for k in range(2,n+1))} of 2^{n} equally likely outcomes; probability={fmt(ans)}.",
            "Subtract the zero-head and one-head cases from all outcomes.", "At least two includes exactly two and every larger head count.")
    elif t == 8:
        red,blue=4+i%2,5+rep+i//10
        ans=Fraction(comb(red,2)*comb(blue,1),comb(red+blue,3))
        p.m(f"A bag holds {red} red and {blue} blue balls. Three are drawn without replacement. What is the probability of exactly two red?",ans,
            "Use the hypergeometric count for exactly two of one colour.", f"Favourable hands=C({red},2)C({blue},1); all hands=C({red+blue},3). The probability reduces to {fmt(ans)}.",
            "Choose the red pair and blue singleton, then divide by all 3-ball hands.", "(red/total)^2×(blue/total) assumes replacement and misses combinations.")
    else:
        # Conditional ordered outcomes with a die face specified.
        bound=7+(i%10+rep+i//10)%5
        outcomes=[(a,b) for a in range(1,7) for b in range(1,7) if a+b>=bound]
        fav=sum(1 for a,b in outcomes if a==b)
        ans=Fraction(fav,len(outcomes))
        p.m(f"Two fair dice are rolled. Given that the total is at least {bound}, what is the probability that the dice show the same number?",ans,
            "Use only the outcomes that satisfy the condition.", f"{fav} of the {len(outcomes)} ordered outcomes at or above the threshold are doubles; probability={fmt(ans)}.",
            "Filter the sample space first, then count its diagonal outcomes.", "The unconditional double probability 1/6 is not generally preserved after conditioning.")


def _prob_sa(p,i,rep):
    if i==0:
        n=4+rep%2; ans=1-Fraction(4,5)**n
        p.s(f"A fair spinner lands on blue with probability 1/5 on each independent spin. It is spun {n} times. Give the probability of at least one blue as a reduced fraction.",ans,
            "The complement event is no blue on every spin.", f"P(no blue)=(4/5)^{n}; so the answer is 1−(4/5)^{n}={fmt(ans)}.", "Subtract the all-failure probability from 1.", "The probability of exactly one blue is not the requested event.")
    elif i==1:
        white,black=4+rep%3,7
        ans=Fraction(comb(white,2),comb(white+black,2))
        p.s(f"A box contains {white} white and {black} black tokens. Two are drawn without replacement. What is the probability both are white? Give a reduced fraction.",ans,
            "Count favourable unordered pairs over all unordered pairs.", f"C({white},2)/C({white+black},2)={comb(white,2)}/{comb(white+black,2)}={fmt(ans)}.", "Combinations keep order out of the count.", f"The chance is not ({white}/{white+black})² because there is no replacement.")
    elif i==2:
        target=7+rep
        outcomes=[(a,b) for a in range(1,7) for b in range(1,7) if a+b==target]
        ans=Fraction(sum(1 for a,b in outcomes if a==b),len(outcomes))
        p.s(f"Two fair dice are rolled. Given that their sum is {target}, what is the probability they show the same number? Give a reduced fraction.",ans,
            "The condition limits the equally likely outcomes to pairs with the stated sum.", f"There are {len(outcomes)} ordered pairs summing to {target}; {sum(1 for a,b in outcomes if a==b)} is a double, so the probability is {fmt(ans)}.", "Enumerate only the conditioned outcomes.", "The 36-outcome denominator is no longer appropriate once the sum is fixed.")
    elif i==3:
        rank=("jack","queen","king")[rep%3]
        ans=Fraction(4,12)
        p.s(f"A card is drawn from a standard deck. Given it is a face card, what is the probability it is a {rank}? Give a reduced fraction.",ans,
            "Conditioning restricts the deck to 12 face cards.", f"There are 4 {rank}s among 12 face cards, so 4/12={fmt(ans)}.", "Count the target within the conditioned group.", f"4/52 answers the unconditional probability of drawing a {rank}.")
    else:
        green,yellow=5+rep%2,4+rep%3
        ans=Fraction(comb(green,2)+comb(yellow,2),comb(green+yellow,2))
        p.s(f"A bag has {green} green and {yellow} yellow counters. Two are drawn without replacement. What is the probability that they have the same colour? Give a reduced fraction.",ans,
            "Same-colour outcomes are disjoint green-green and yellow-yellow pairs.", f"[C({green},2)+C({yellow},2)]/C({green+yellow},2)=({comb(green,2)}+{comb(yellow,2)})/{comb(green+yellow,2)}={fmt(ans)}.", "Add the same-colour combinations before dividing.", "The complement is mixed colours, not another same-colour case.")


def _build_prob(version):
    p=Paper("prob",version,"mmf-prob")
    for i in range(20): _prob_mcq(p,i,version+i//10)
    for i in range(5): _prob_sa(p,i,version)
    return p.finish()


# Set theory / survey counting.
def _sets_mcq(p,i,rep):
    t=i%10
    if t==0:
        a,b,ab=70+2*i,55+2*rep,20+i%7; ans=a+b-2*ab
        p.m(f"In a survey, {a} people use service A, {b} use B and {ab} use both. How many use exactly one service?",ans,
            "Exactly one consists of the A-only and B-only regions.", f"A-only={a}−{ab}; B-only={b}−{ab}; total exactly one={a}+{b}−2({ab})={ans}.", "Remove the overlap from both set totals.", "The union adds the shared group once; exactly one removes it twice.")
    elif t==1:
        a,b,c=65+i,58+rep,42+i%5; ab,ac,bc=18+i%4,15+rep,12+i%3; abc=6+i%3
        ans=a+b+c-ab-ac-bc+abc
        p.m(f"Among {a+b+c+20} respondents, {a} use A, {b} use B and {c} use C. The pairwise intersections AB, AC, BC are {ab}, {ac}, {bc}; {abc} use all three. How many use at least one?",ans,
            "Three-set inclusion-exclusion adds singles, subtracts pair intersections and restores the triple intersection.", f"|A∪B∪C|={a}+{b}+{c}−{ab}−{ac}−{bc}+{abc}={ans}.", "Write the alternating sign pattern before substituting.", "The triple overlap must be added once after the three pairwise subtractions.")
    elif t==2:
        total,a,b,ab=180+i,80+i,73+rep,30+i%6; ans=total-(a+b-ab)
        p.m(f"Of {total} students, {a} study economics, {b} study statistics and {ab} study both. How many study neither?",ans,
            "Find the union, then subtract it from the full population.", f"At least one={a}+{b}−{ab}={a+b-ab}; neither={total}−{a+b-ab}={ans}.", "Use the two-set union formula once.", "Subtracting the intersection twice gives exactly one, not the union.")
    elif t==3:
        a,b,c=70+i,62+rep,48+i%4; ab,ac,bc=20+i%3,16+rep,14+i%4; abc=7+i%3
        ans=ab+ac+bc-3*abc
        p.m(f"In a three-club survey, the pairwise intersection counts AB, AC and BC are {ab}, {ac} and {bc}; {abc} students belong to all three clubs. How many belong to exactly two clubs?",ans,
            "Each pair intersection includes the triple members, so remove those three times.", f"Exactly two=(AB+AC+BC)−3(ABC)={ab}+{ac}+{bc}−3×{abc}={ans}.", "Pair intersections count a triple member in all three pairs.", "Subtracting the triple only once leaves two extra copies of every triple member.")
    elif t==4:
        a,b,c,ab,ac,bc,abc=82+i,67+rep,51+i%3,24+i%4,18+rep,15+i%5,8+i%2
        ans=a-ab-ac+abc
        p.m(f"Of {a+b+c+40} respondents, {a} read A; {ab} read both A and B, {ac} read both A and C, and {abc} read all three. How many read A only?",ans,
            "To isolate A-only, subtract both pair overlaps and restore the triple overlap once.", f"A-only={a}−{ab}−{ac}+{abc}={ans}.", "Use inclusion-exclusion inside set A.", "The triple intersection was removed twice, so add it back once.")
    elif t==5:
        total=220+i; a,b,c=92+i,86+rep,74+i%4; ab,ac,bc=32+i%5,27+rep,25+i%3; abc=14+i%3
        union=a+b+c-ab-ac-bc+abc; ans=total-union
        p.m(f"A group has {total} members. {a}, {b} and {c} members take courses A, B and C; pair overlaps AB, AC, BC are {ab}, {ac}, {bc}, and {abc} take all three. How many take none?",ans,
            "Apply three-set inclusion-exclusion to find the union, then take its complement.", f"Union={a}+{b}+{c}−{ab}−{ac}−{bc}+{abc}={union}; none={total}−{union}={ans}.", "Compute the union before taking the complement.", "The total population is not the union; the neither group is what remains.")
    elif t==6:
        n=160+4*i+20*rep; a=n//2; b=n//3; ab=n//6; ans=a+b-ab
        p.m(f"Among the integers from 1 to {n}, {a} are divisible by 2, {b} are divisible by 3 and {ab} are divisible by both. How many are divisible by 2 or 3?",ans,
            "Divisibility by either condition is a union of two sets.", f"|A∪B|={a}+{b}−{ab}={ans}.", "Subtract the common multiples once.", "Adding the two counts alone double-counts multiples of 6.")
    elif t==7:
        total=150+i+rep; a,b,ab=70+i+rep,65+rep,28+i%5+rep; ans=a-ab
        p.m(f"In a poll of {total} people, {a} selected option A and {ab} selected both A and B. How many selected A but not B?",ans,
            "A-only is the A total with the A-and-B overlap removed.", f"A-only={a}−{ab}={ans}.", "Subtract only the shared group from A.", "The B-only count is irrelevant to A-only.")
    elif t==8:
        total=120+i; a,b,ab=58+i,49+rep,21+i%6; ans=total-(a+b-ab)
        p.m(f"At a college with {total} students, {a} study French, {b} study German and {ab} study both. How many study neither language?",ans,
            "Use inclusion-exclusion for the union and subtract from the total.", f"Neither={total}−({a}+{b}−{ab})={ans}.", "The overlap is counted in both subject totals, so subtract it once.", "Adding the two subject totals without correcting the overlap overstates the union.")
    else:
        total=200+i; a,b,ab=90+i,80+rep,36+i%7; ans=a+b-2*ab
        p.m(f"Among {total} households, {a} subscribe to A, {b} to B and {ab} to both. How many subscribe to exactly one?",ans,
            "Exactly-one regions exclude the shared group from both sets.", f"Exactly one={a}−{ab}+{b}−{ab}={ans}.", "Use |A|+|B|−2|A∩B|.", "The union includes both-subscribers and is not the requested exactly-one count.")


def _sets_sa(p,i,rep):
    if i==0:
        a,b,ab=78+rep,64+rep,25+rep; ans=a+b-2*ab
        p.s(f"A survey has {a} users of A, {b} users of B and {ab} users of both. How many use exactly one?",ans,
            "Exactly one is the two exclusive regions combined.", f"{a}−{ab}+{b}−{ab}={ans}.", "Subtract the overlap twice.", "The union subtracts the overlap once and answers a different question.")
    elif i==1:
        a,b,c=80+rep,70+rep,60+rep; ab,ac,bc,abc=25+rep,20+rep,18+rep,8+rep
        ans=a+b+c-ab-ac-bc+abc
        p.s(f"Counts for sets A, B and C are {a}, {b} and {c}; pairwise overlaps AB, AC and BC are {ab}, {ac} and {bc}; {abc} are in all three. How many are in at least one set?",ans,
            "Use three-set inclusion-exclusion.", f"{a}+{b}+{c}−{ab}−{ac}−{bc}+{abc}={ans}.", "Follow +++---+.", "Do not omit the final triple-intersection correction.")
    elif i==2:
        total,a,b,ab=200+rep,92+rep,84+rep,34+rep; ans=total-a-b+ab
        p.s(f"In a group of {total}, {a} study A, {b} study B and {ab} study both. How many study neither?",ans,
            "The complement of the union is neither.", f"Neither={total}−({a}+{b}−{ab})={ans}.", "Subtract the union from the population.", "The overlap belongs in the union once.")
    elif i==3:
        ab,ac,bc,abc=30+rep,26+rep,22+rep,9+rep; ans=ab+ac+bc-3*abc
        p.s(f"Pairwise overlap counts are AB={ab}, AC={ac}, BC={bc}; {abc} people are in all three. How many are in exactly two sets?",ans,
            "The three pair counts each include the all-three group.", f"Exactly two={ab}+{ac}+{bc}−3×{abc}={ans}.", "Subtract the triple group from every pair intersection.", "Subtracting only once still counts each triple member twice.")
    else:
        total,a,b,ab=150+rep,74+rep,61+rep,27+rep; ans=total-a-b+ab
        p.s(f"There are {total} people; {a} use A, {b} use B, and {ab} use both. How many use neither?",ans,
            "Find the two-set union, then take its complement.", f"{total}−({a}+{b}−{ab})={ans}.", "Take the complement only after correcting the overlap.", "Subtracting both set sizes without adding back their shared members double-subtracts them.")


def _build_sets(version):
    p=Paper("sets",version,"mmf-sets")
    for i in range(20): _sets_mcq(p,i,version+i//10)
    for i in range(5): _sets_sa(p,i,version)
    return p.finish()


# Statistics: total-based averages, corrections, ordered data, and dispersion.
def _stat_mcq(p,i,rep):
    t=i%10
    if t==0:
        n1,n2=12+i%3,8+rep; m1,m2=64+i,76+rep; ans=Fraction(n1*m1+n2*m2,n1+n2)
        p.m(f"A group of {n1} candidates has mean score {m1}; another group of {n2} has mean {m2}. What is the combined mean?",ans,
            "A combined mean is weighted by the group sizes.", f"Combined total={n1}×{m1}+{n2}×{m2}={n1*m1+n2*m2}; divide by {n1+n2} to obtain {fmt(ans)}.", "Combine totals, then divide by the total count.", "A simple average of the two group means gives each group equal weight.")
    elif t==1:
        n=8+i%4; old=11+i; correct=old+7+rep; ans=Fraction(n*old-old+correct,n)
        p.m(f"The mean of {n} observations was calculated as {old}. One entry was recorded as {old} but should have been {correct}. What is the corrected mean?",ans,
            "Correct the sum by the error in the one entry.", f"Old total={n}×{old}. Replace the entry: new total={n*old}−{old}+{correct}. Divide by {n}; corrected mean={fmt(ans)}.", "Adjust the mean by (correct−recorded)/n.", "Changing the mean by the full entry error forgets to spread the change over n observations.")
    elif t==2:
        n=9+i%5; mean=48+i+rep; known=[mean-7,mean-3,mean+2,mean+6]; missing=n*mean-sum(known); ans=missing
        p.m(f"The mean of {n} test scores is {mean}. Four scores are {known[0]}, {known[1]}, {known[2]} and {known[3]}. What is the sum of the remaining {n-4} scores?",ans,
            "The mean fixes the total; subtract known values only when asking for the unknown total.", f"The total score is {n}×{mean}. The four displayed scores sum to {sum(known)}; the rest sum to {missing}.", "Use total = count × mean.", "The unknown group average and its sum differ by the number of students.")
    elif t==3:
        n=10+i%3; mean=42+2*i; remove=mean+3+rep; ans=Fraction(n*mean-remove,n-1)
        p.m(f"The mean of {n} values is {mean}. One value {remove} is removed. What is the mean of the remaining values?",ans,
            "Remove the value from the total before dividing by the new count.", f"Original total={n}×{mean}. Remaining mean=({n}×{mean}−{remove})/({n-1})={fmt(ans)}.", "Track the total, not the old mean.", "Subtracting the removed value directly from the mean has the wrong scale.")
    elif t==4:
        vals=sorted([5+i, 12+rep, 18+i%4, 23+rep, 31+i, 38+rep, 45+i%5]); ans=vals[3]
        p.m(f"Find the median of the seven observations {', '.join(map(str,reversed(vals)))}.",ans,
            "For an odd number of observations, the median is the central value after sorting.", f"In ascending order the fourth value is {ans}.", "Sort first and select position (n+1)/2.", "The middle value in the displayed order is not necessarily the median.")
    elif t==5:
        vals=[4+i%4, 10+i, 17+rep, 25+i%5, 33+rep]; ans=max(vals)-min(vals)
        p.m(f"A data set is {', '.join(map(str,vals))}. What is its range?",ans,
            "Range is maximum minus minimum.", f"Largest={max(vals)}, smallest={min(vals)}; range={max(vals)}−{min(vals)}={ans}.", "Only the two extremes matter.", "The range is not the number of observations or their sum.")
    elif t==6:
        n=12+i%4; avg1=68+i; addn=3+rep; avg2=avg1+6; ans=Fraction(n*avg1+addn*avg2,n+addn)
        p.m(f"The average of {n} employees' scores is {avg1}. A new group of {addn} employees averages {avg2}. What is the new overall average?",ans,
            "Use each group's contribution to the total.", f"Total={n}×{avg1}+{addn}×{avg2}; divide by {n+addn} to get {fmt(ans)}.", "Weight each mean by its group size.", f"Averaging {avg1} and {avg2} equally ignores the different group sizes.")
    elif t==7:
        version=rep-i//10
        n=5+(i%10+2*version+3*(i//10))%6; start=2+(i%10+version+2*(i//10))%5; vals=list(range(start,start+2*n,2)); mean=Fraction(sum(vals),n); ans=mean
        p.m(f"What is the mean of the {n} consecutive even integers from {vals[0]} through {vals[-1]}?",ans,
            "An arithmetic sequence has mean equal to the midpoint of its first and last terms.", f"Mean=({vals[0]}+{vals[-1]})/2={fmt(ans)}.", "Use the endpoint midpoint for equally spaced values.", "The count is n terms, not n+1.")
    elif t==8:
        n=5+i%3; x=4+i%5+rep; vals=[x+2*j for j in range(n)]; mean=Fraction(sum(vals),n); ans=sum((v-mean)**2 for v in vals)/n
        p.m(f"For the population data {', '.join(map(str,vals))}, what is the population variance?",ans,
            "Population variance is the mean of squared deviations from the mean.", f"Mean={fmt(mean)}. Squared deviations sum to {fmt(sum((v-mean)**2 for v in vals))}; divide by {n} to get {fmt(ans)}.", "Use σ²=Σ(x−μ)²/N.", "Sample variance divides by N−1; the question asks for population variance.")
    else:
        n=6+(i+rep)%3; total=72+2*i+6*rep; ans=Fraction(total,n)
        p.m(f"A delivery team completes {total} packages over {n} working days. What is its mean daily output?",ans,
            "Mean output is total output divided by the number of days.", f"{total}/{n}={fmt(ans)} packages per day.", "Keep the units with the mean.", "Do not use elapsed calendar days when working days are specified.")


def _stat_sa(p,i,rep):
    if i==0:
        n=12+rep; old=70+rep; increase=10+rep; ans=old+Fraction(increase,n)
        p.s(f"The mean of {n} observations is {old}. One observation is increased by {increase}. What is the new mean?",ans,
            "An increase in one item changes the total by that amount.", f"New mean={old}+{increase}/{n}={fmt(ans)}.", "Spread the total change across n observations.", "Adding the whole change to the mean is incorrect.")
    elif i==1:
        n=8+rep; mean=25+rep; known=[mean-4,mean-1,mean+3]; ans=n*mean-sum(known)
        p.s(f"The mean of {n} values is {mean}. Three values are {known[0]}, {known[1]} and {known[2]}. What is the sum of all the other values?",ans,
            "Subtract the known values from the total sum.", f"Total={n}×{mean}; known sum={sum(known)}; remaining sum={ans}.", "Find total before subtracting.", "Dividing the remaining sum again would give a mean, not the requested sum.")
    elif i==2:
        vals=[7+rep, 12+rep, 19+rep, 25+rep, 41+rep]; ans=vals[2]
        p.s(f"Find the median of {', '.join(map(str,vals))}.",ans,
            "The median of five ordered observations is the third one.", f"The values are already in order; the middle value is {ans}.", "For five values choose position three.", "The mean need not equal the median.")
    elif i==3:
        n=10; mean=42+rep; addn=2; addmean=mean+9; ans=Fraction(n*mean+addn*addmean,n+addn)
        p.s(f"Ten workers average {mean} units per shift. Two workers averaging {addmean} units join them. What is the combined average?",ans,
            "Combine totals across groups before dividing.", f"({n}×{mean}+{addn}×{addmean})/{n+addn}={fmt(ans)}.", "Weight each average by its group size.", "The simple average of the two group averages ignores 10 versus 2 workers.")
    else:
        n=6; mean=50+rep; x=mean+8; ans=Fraction(n*mean-x,n-1)
        p.s(f"The mean of {n} readings is {mean}. The reading {x} is removed. What is the new mean?",ans,
            "Subtract from the old total, then divide by the remaining count.", f"({n}×{mean}−{x})/({n-1})={fmt(ans)}.", "Work with the sum before and after removal.", "Subtracting x from the old mean does not update the sample size.")


def _build_stat(version):
    p=Paper("stat",version,"mmf-stat")
    for i in range(20): _stat_mcq(p,i,version+i//10)
    for i in range(5): _stat_sa(p,i,version)
    return p.finish()


# Matrices and determinants: matrix rules, small determinants, and systems.
def _mat_mcq(p,i,rep):
    t=i%10
    if t==0:
        a,b,c,d=2+i%5,1+rep,3+i%4,5+i%3; ans=a*d-b*c
        p.m(f"Find the determinant of [[{a}, {b}], [{c}, {d}]].",ans,
            "For a 2×2 matrix, determinant is ad−bc.", f"{a}×{d}−{b}×{c}={ans}.", "Multiply the main diagonal and subtract the other diagonal.", "Reversing the subtraction changes the sign.")
    elif t==1:
        a,b,c=2+i%5,3+rep,4+i%4; ans=a*b*c
        p.m(f"A triangular 3×3 matrix has diagonal entries {a}, {b} and {c}. What is its determinant?",ans,
            "The determinant of a triangular matrix is the product of its diagonal entries.", f"{a}×{b}×{c}={ans}.", "Only diagonal entries are needed for a triangular matrix.", "Off-diagonal entries do not change this determinant rule.")
    elif t==2:
        det=3+i%7; k=2+rep; ans=k*k*det
        p.m(f"A 2×2 matrix A has determinant {det}. What is det({k}A)?",ans,
            "Scaling an n×n matrix by k scales its determinant by kⁿ.", f"For n=2, det({k}A)={k}²det(A)={k*k}×{det}={ans}.", "Apply the scale factor once per row.", "Multiplying det(A) by k only is the rule for a one-dimensional matrix.")
    elif t==3:
        d=2+(i+rep+i//10)%5; ans=Fraction(1,d)
        p.m(f"If A is an invertible 2×2 matrix and det(A)={d}, what is det(A⁻¹)?",ans,
            "The determinant of an inverse is the reciprocal determinant.", f"det(A)det(A⁻¹)=det(I)=1, so det(A⁻¹)=1/{d}={fmt(ans)}.", "Use det(A⁻¹)=1/det(A).", "The inverse determinant is not equal to det(A) unless det(A)=±1.")
    elif t==4:
        a,b=2+i%4,3+rep; c,d=1+rep,4+i%3; ans=(a*d-b*c)
        p.m(f"Matrices A and B are 2×2 with det(A)={a*d-b*c} and det(B)=2. What is det(AB)?",2*ans,
            "Determinants multiply across a matrix product.", f"det(AB)=det(A)det(B)=({a*d-b*c})×2={2*ans}.", "Use multiplicativity without multiplying the entries.", "det(A+B) is not generally det(A)+det(B).")
    elif t==5:
        a,b=2+i%4,1+rep; c,d=1+rep,3+i%5; rhs1,rhs2=2+i%4,1+rep; det=a*d-b*c
        while det==0: d+=1; det=a*d-b*c
        solx=Fraction(rhs1*d-b*rhs2,det)
        p.m(f"Solve for x in the system {a}x+{b}y={rhs1}, {c}x+{d}y={rhs2}.",solx,
            "Cramer's rule or elimination solves the two linear equations.", f"The determinant is {a}×{d}−{b}×{c}={det}. Replacing the first column gives numerator {rhs1}×{d}−{b}×{rhs2}={rhs1*d-b*rhs2}; hence x={fmt(solx)}.",
            "Eliminate y, then divide by the coefficient of x.", "Do not swap the coefficient columns when calculating the determinant.")
    elif t==6:
        tr=8+i; eig1=3+rep; eig2=tr-eig1; ans=eig2
        p.m(f"A 2×2 matrix has eigenvalues {eig1} and λ. Its trace is {tr}. Find λ.",ans,
            "The trace equals the sum of eigenvalues, counted with multiplicity.", f"{eig1}+λ={tr}; therefore λ={tr}−{eig1}={ans}.", "Use the trace-eigenvalue sum directly.", "The determinant is the product of eigenvalues, not their sum.")
    elif t==7:
        a,b,c,d=1+i%4,2+rep,3+i%3,1+rep; ans=a*d-b*c
        p.m(f"Let A=[[{a},{b}],[{c},{d}]]. What is det(A)?",ans,
            "Use the 2×2 determinant rule.", f"{a}×{d}−{b}×{c}={ans}.", "Calculate the two diagonal products separately.", "A zero determinant would mean the rows are dependent; verify before assuming singularity.")
    elif t==8:
        a,b,c,d=2+i%3,1+rep,1+rep,3+i%4; ans=a*d-b*c
        p.m(f"For M=[[{a},{b}],[{c},{d}]], find the determinant of M².",ans*ans,
            "The determinant of a square of a matrix is the square of its determinant.", f"det(M)={a}×{d}−{b}×{c}={ans}; det(M²)=det(M)²={ans*ans}.", "Find det(M) first, then square it.", "Squaring each entry is not how a matrix square or its determinant is found.")
    else:
        a,b,c=2+i%4,1+rep,3+i%4; x=Fraction(b*c,a)
        # determinant of [[a,b],[c,x]] vanishes at this parameter.
        p.m(f"For which value of t is the matrix [[{a},{b}],[{c},t]] singular?",x,
            "A 2×2 matrix is singular exactly when its determinant is zero.", f"at−bc=0, so t=bc/a={b}×{c}/{a}={fmt(x)}.", "Set the determinant equal to zero.", "The matrix is singular when its determinant is zero, not when a diagonal entry vanishes.")


def _mat_sa(p,i,rep):
    if i==0:
        a,b,c,d=4+rep,2,3,5+rep; ans=a*d-b*c
        p.s(f"Find det([[{a},2],[3,{d}]]).",ans,"For a 2×2 matrix use ad−bc.",f"{a}×{d}−2×3={ans}.","Multiply diagonals and subtract.","The determinant is signed; order matters.")
    elif i==1:
        d=5+rep; ans=Fraction(1,d)
        p.s(f"An invertible matrix A has determinant {d}. What is det(A⁻¹)? Give a fraction in lowest terms.",ans,
            "An inverse matrix has the reciprocal determinant.",f"det(A⁻¹)=1/det(A)=1/{d}={fmt(ans)}.","Use the multiplicative identity det(A)det(A⁻¹)=1.","Do not report det(A) itself.")
    elif i==2:
        k=3+rep; det=4+rep; ans=k*k*det
        p.s(f"For a 2×2 matrix A with det(A)={det}, find det({k}A).",ans,
            "Scaling both rows by k scales the determinant by k².",f"{k}²×{det}={ans}.","The determinant scales by the square of the scalar.","Multiplying by k once misses the second row.")
    elif i==3:
        e1=2+rep; tr=11+rep; ans=tr-e1
        p.s(f"A 2×2 matrix has trace {tr} and eigenvalues {e1} and λ. Find λ.",ans,
            "The trace is the sum of eigenvalues.",f"{e1}+λ={tr}, so λ={ans}.","Subtract the known eigenvalue from the trace.","The product of eigenvalues equals determinant, not trace.")
    else:
        a,b,c,d=3+rep,2,1,4+rep; det=a*d-b*c; ans=det*det
        p.s(f"If det(A)={det} for a square matrix A, find det(A²).",ans,
            "Determinants are multiplicative under matrix products.",f"det(A²)=det(A)det(A)={det}²={ans}.","Square the determinant.","Do not square each matrix entry separately.")


def _build_mat(version):
    p=Paper("mat",version,"mmf-mat")
    for i in range(20): _mat_mcq(p,i,version+i//10)
    for i in range(5): _mat_sa(p,i,version)
    return p.finish()


# Functions, logarithms and sequences.
def _fun_mcq(p,i,rep):
    t=i%10
    if t==0:
        a,b,x=2+i%4,3+rep,4+i%5; ans=a*x+b
        p.m(f"If f(x)={a}x+{b}, find f({x}).",ans,"Substitute the input into the function rule.",f"f({x})={a}×{x}+{b}={ans}.","Multiply before adding the constant.","The input is not the function value; evaluate the full expression.")
    elif t==1:
        a,b,x=2+i%3,1+rep,3+i%4; ans=a*(x+b)
        p.m(f"Let f(x)={a}x and g(x)=x+{b}. Find (f∘g)({x}).",ans,"Composition applies the inner function first.",f"g({x})={x+b}; f({x+b})={a}×{x+b}={ans}.","Evaluate the bracketed inner function before the outer one.","g∘f reverses the order and gives a different result.")
    elif t==2:
        a,b,y=2+i%4,3+rep,17+i; ans=Fraction(y-b,a)
        p.m(f"For f(x)={a}x+{b}, what is f⁻¹({y})?",ans,"The inverse undoes the original linear mapping.",f"Solve {a}x+{b}={y}; x=({y}−{b})/{a}={fmt(ans)}.","Set the output equal to y and solve for the input.",f"Evaluating f({y}) is not the inverse operation.")
    elif t==3:
        base=2+i%3; exponent=3+rep; ans=base**exponent
        p.m(f"Solve log_{base}(x)={exponent} for x.",ans,"Convert the logarithmic equation to exponential form.",f"x={base}^{exponent}={ans}.","A logarithm is the exponent on its base.","base×exponent is not the power value.")
    elif t==4:
        a,b,n=3+i%5,5+rep,12+i; ans=a+(n-1)*b
        p.m(f"An arithmetic sequence has first term {a} and common difference {b}. Find its {n}th term.",ans,"The nth term of an AP is a+(n−1)d.",f"a_{n}={a}+({n}−1)×{b}={ans}.","There are n−1 jumps after the first term.","Using n×d adds one extra common difference.")
    elif t==5:
        a,d,n=4+i%4,3+rep,10+i; ans=n*(2*a+(n-1)*d)//2
        p.m(f"Find the sum of the first {n} terms of the arithmetic progression with first term {a} and common difference {d}.",ans,"Use the arithmetic-series sum n/2 times the first-plus-last term.",f"Last term={a}+({n}−1)×{d}={a+(n-1)*d}; sum={n}/2×({a}+{a+(n-1)*d})={ans}.","Find the last term, then average the endpoints and multiply by n.","Do not confuse the nth term with the sum of n terms.")
    elif t==6:
        a,r,n=2+i%3,2+rep,5+i%3; ans=a*r**(n-1)
        p.m(f"A geometric progression starts at {a} with common ratio {r}. Find its {n}th term.",ans,"The nth term of a GP is ar^(n−1).",f"a_{n}={a}×{r}^{n-1}={ans}.","The exponent is one less than the term number.","Using r^n shifts the sequence by one term.")
    elif t==7:
        version=rep-i//10
        a,r,n=3+(i%10+2*version+3*(i//10))%6,2,5+(i%10+version+2*(i//10))%4; ans=a*(r**n-1)//(r-1)
        p.m(f"A geometric series has first term {a} and common ratio {r}. Find the sum of its first {n} terms.",ans,"For r≠1, S_n=a(r^n−1)/(r−1).",f"S_{n}={a}×({r}^{n}−1)/({r}−1)={ans}.","Use the finite-series formula, not just the last term.","The exponent is n because the sum contains n terms.")
    elif t==8:
        base=3+i%4; power=2+rep; value=base**power
        p.m(f"Evaluate log_{base}({value}).",power,"log_b(b^k)=k for a positive base b≠1.",f"Since {base}^{power}={value}, log_{base}({value})={power}.","Rewrite the argument as a power of the base.","The logarithm is the exponent, not the base or argument.")
    else:
        n=5+i+rep; ans=Fraction(n*(n+1),2)
        p.m(f"Find 1+2+3+⋯+{n}.",ans,"The first n positive integers sum to n(n+1)/2.",f"{n}×({n}+1)/2={fmt(ans)}.","Pair the first and last terms.","There are n terms, not n−1.")


def _fun_sa(p,i,rep):
    if i==0:
        a,b,x=3+rep,2,7+rep; ans=a*x+b
        p.s(f"If f(x)={a}x+{b}, find f({x}).",ans,"Substitute the given input.",f"{a}×{x}+{b}={ans}.","Multiply first, then add.","Do not substitute the output as the input.")
    elif i==1:
        base=2+rep; k=4; ans=base**k
        p.s(f"Solve log_{base}(x)={k} for x.",ans,"Convert to exponential form.",f"x={base}^{k}={ans}.","The log value is the exponent.","Multiplying the base and exponent is not exponentiation.")
    elif i==2:
        a,d,n=5+rep,4,12; ans=a+(n-1)*d
        p.s(f"An AP has first term {a} and common difference {d}. Find its {n}th term.",ans,"Use a+(n−1)d.",f"{a}+({n}−1)×{d}={ans}.","Count the gaps after the first term.","The nth term is not the sum of the first n terms.")
    elif i==3:
        a,r,n=3+rep,2,6; ans=a*(r**n-1)//(r-1)
        p.s(f"Find the sum of the first {n} terms of a GP with first term {a} and common ratio {r}.",ans,
            "Use S_n=a(r^n−1)/(r−1).",f"{a}×({r}^{n}−1)/({r}−1)={ans}.","Use the finite sum, not the nth term.","The last term is not the sum.")
    else:
        n=10+rep; ans=Fraction(n*(n+1),2)
        p.s(f"Find the sum of the first {n} positive integers.",ans,"Use n(n+1)/2.",f"{n}×{n+1}/2={fmt(ans)}.","Pair terms from the ends.","There are n terms in the series.")


def _build_fun(version):
    p=Paper("fun",version,"mmf-fun")
    for i in range(20): _fun_mcq(p,i,version+i//10)
    for i in range(5): _fun_sa(p,i,version)
    return p.finish()


# Synthetic DI. Five independent table caselets per paper; each contributes
# four MCQs and one typed response. Every question carries the same accessible
# data-table exhibit as its caselet.
DI_CONTEXTS = [
    ("regional bookshops", "copies sold"), ("training centres", "enrolments"),
    ("delivery hubs", "parcels handled"), ("mobile app teams", "active users"),
    ("city clinics", "appointments"), ("campus stores", "orders"),
    ("solar plants", "units generated"), ("travel desks", "bookings"),
    ("sports academies", "registrations"), ("service branches", "tickets closed"),
    ("district libraries", "borrowings"), ("water utilities", "connections served"),
    ("manufacturing units", "components produced"), ("railway counters", "tickets issued"),
    ("recycling depots", "kilograms processed"),
]


def _di_table(version, caselet):
    k=version*5+caselet
    shift=20*k
    bases=[80+shift,160+shift,120+shift,100+shift]
    growth=[Fraction(1,5),Fraction(1,2),Fraction(1,5),Fraction(1,10)]
    rows=[]
    for name,base,g in zip(("A","B","C","D"),bases,growth):
        mid=base*(1+g/2); end=base*(1+g)
        if mid.denominator != 1 or end.denominator != 1: raise ValueError("DI table values must be whole numbers")
        rows.append([name,str(base),str(mid.numerator),str(end.numerator)])
    label, unit=DI_CONTEXTS[k % len(DI_CONTEXTS)]
    figure={"kind":"data-table","caption":f"{unit.title()} reported by four {label} in three months.","spec":{"columns":[f"{unit.title()} unit","April","May","June"],"rows":rows,"caption":"Monthly comparison","alt":f"Four rows A to D with April, May and June totals for {label}."}}
    return bases, growth, figure, label, unit


def _build_di(version):
    p=Paper("di",version,"mmf-di")
    for caselet in range(5):
        bases,growth,figure,label,unit=_di_table(version,caselet)
        total_april=sum(bases); total_june=sum(int(row[3]) for row in figure["spec"]["rows"])
        # Four rows have 10%, 20%, 20%, and 50% increases.
        idx=caselet+1
        p.m(f"Use the table of monthly {unit} for the four {label}. What is the total in April?",total_april,
            "A column total is found by adding all four row values.",f"April total={'+'.join(map(str,bases))}={total_april}.","Add down the requested month column only.","Do not mix April values with later-month data.",figures=[figure])
        growth_row=(caselet+1)%4; row_name="ABCD"[growth_row]; pct=int(growth[growth_row]*100)
        p.m(f"For the {label}, what is the percentage increase from April to June in row {row_name}?",pct,
            "Percentage increase is (new−old)/old × 100%.",f"Row {row_name} increases by {pct}% of its April value, so the percentage increase is {pct}%.","Compare the change with the starting value, not the ending value.",f"A {pct}% increase is not the same as June being {pct}% of April.",figures=[figure])
        ratio=Fraction(sum(int(row[2]) for row in figure["spec"]["rows"]),total_june)
        ratio_text=f"{ratio.numerator}:{ratio.denominator}"
        p.m(f"What is the ratio of the combined May {unit} to the combined June {unit}, in lowest terms?",ratio_text,
            "Aggregate each month before reducing the ratio.",f"May total={sum(int(row[2]) for row in figure['spec']['rows'])}; June total={total_june}; after dividing by their gcd the ratio is {ratio_text}.","Reduce the two column totals by their greatest common divisor.","Comparing a single row instead of the combined totals changes the ratio.",figures=[figure],wrong=[f"{ratio.denominator}:{ratio.numerator}",f"{ratio.numerator+1}:{ratio.denominator}",f"{ratio.numerator}:{ratio.denominator+1}"])
        p.m(f"Which row recorded the greatest absolute increase in {unit} from April to June?", "B",
            "Absolute increase is the later value minus the earlier value.","The absolute increases are 20% of A, 50% of B, 20% of C and 10% of D. B has the largest starting value and the largest percentage increase, so its increase is greatest.","Compare row differences rather than percentage rates alone.","The greatest percentage rise and greatest absolute rise can differ; use the table's values.",figures=[figure],wrong=["A","C","D"])
        diff=int(figure["spec"]["rows"][2][3])-bases[2]
        p.s(f"How many more {unit} did row C record in June than in April?",diff,
            "Absolute change is final value minus initial value.",f"For C, June−April={int(figure['spec']['rows'][2][3])}−{bases[2]}={diff}.","Use only row C and the April/June columns.","The difference is a count, not a percentage.",figures=[figure])
    return p.finish()


BASES = [
    ("pnc", "Permutation & Combination", "topic-qa-mm-perm", mm_core.counting,
     "Permutations & Combinations", "Arrangements with repeats, committees, circular order and gaps"),
    ("prob", "Probability", "topic-qa-mm-prob", mm_core.probability,
     "Probability", "Complements, conditioning, independence and without-replacement draws"),
    ("stat", "Statistics & Averages", "topic-qa-mm-stat", mm_core.statistics,
     "Statistics & Averages", "Weighted means, shift-and-scale rules, medians and skew"),
    ("mat", "Matrices & Determinants", "topic-qa-mm-mat", mm_core.matrices,
     "Matrices & Determinants", "Order, determinant rules, adjoint, inverse, trace and eigenvalues"),
    ("fun", "Functions, Logs & Series", "topic-qa-mm-fun", mm_core.functions,
     "Composition, inverses, logarithm laws and AP/GP sums", "Composition, inverses, logarithm laws and AP/GP sums"),
]
TOPICS = [
    {"key":"pnc","title":"Permutations & Combinations","prefix":"topic-qa-mm-perm","subtopic":"Arrangements with repeats, committees, circular order and gaps","builder":_build_pnc,"versions":[2,3]},
    {"key":"prob","title":"Probability & Counting Outcomes","prefix":"topic-qa-mm-prob","subtopic":"Complements, conditioning, independence and without-replacement draws","builder":_build_prob,"versions":[2,3]},
    {"key":"sets","title":"Sets & Inclusion–Exclusion","prefix":"topic-qa-mm-sets-full","subtopic":"Three-set inclusion-exclusion, exact regions and complements","builder":_build_sets,"versions":[1,2,3]},
    {"key":"stat","title":"Statistics & Averages","prefix":"topic-qa-mm-stat","subtopic":"Weighted means, correction, median, range and dispersion","builder":_build_stat,"versions":[2,3]},
    {"key":"mat","title":"Matrices & Determinants","prefix":"topic-qa-mm-mat","subtopic":"Order, determinant rules, inverse, trace and linear systems","builder":_build_mat,"versions":[2,3]},
    {"key":"di","title":"Data Interpretation","prefix":"topic-qa-mm-di-full","subtopic":"Table caselet: synthetic tables, totals, ratios, percentage change and comparisons","builder":_build_di,"versions":[1,2,3]},
    {"key":"fun","title":"Functions, Logs & Series","prefix":"topic-qa-mm-fun","subtopic":"Composition, inverses, logarithms and AP/GP series","builder":_build_fun,"versions":[2,3]},
]

NOTE = (
    "Original Orbit practice, not a previous-year question. Calibrated against "
    "the checked-in IPMAT Indore QA PYQ analysis and scored CAT QA records; "
    "CAT 2025 partial/unscored extracts are not used as scored evidence."
)


def _question_order(items):
    mcqs=[q["id"] for q in items if q["qtype"]=="mcq"]
    sas=[q["id"] for q in items if q["qtype"]=="sa"]
    # Keep the five typed questions evenly spaced through the 25-item test.
    slots=[4,9,14,19,24]
    out=[]; m=s=0
    for pos in range(25):
        if pos in slots: out.append(sas[s]); s+=1
        else: out.append(mcqs[m]); m+=1
    return out


def record(topic, version, items):
    set_id=f"{topic['prefix']}-{version:02d}"
    title=f"{topic['title']} — Mock {version:02d}"
    ids=_question_order(items)
    return {
        "id":set_id,"kind":"sectional","title":title,"subject":"QA","category":"QA",
        "subcategory":"Modern Maths","subtopicGroup":topic["subtopic"],"durationMin":DURATION,
        "questionCount":25,"correct":4,"negative":1,"negativeSA":0,"locked":False,
        "note":NOTE,"difficulty":"IPMAT Indore / CAT QA calibration · Topic Mock",
        "sections":[{"key":"main","short":"QA","label":title,"qtype":"mixed","count":25,
                     "durationMin":DURATION,"questionIds":ids}],"stream":"QA"
    }


def build_all():
    rows=[]
    for topic in TOPICS:
        for version in topic["versions"]:
            items=topic["builder"](version)
            rows.append((topic,version,record(topic,version,items),items))
    return rows


def legacy_rows():
    """Expected first-version full sets already installed by add_sets.py."""
    out=[]
    for key,title,prefix,builder,subtopic,subgroup in BASES:
        topic={"key":key,"title":title,"prefix":prefix,"subtopic":subgroup}
        items=builder()
        # Match the stable legacy set records generated by tools/new_topics/add_sets.py.
        set_id=prefix
        title_full={"pnc":"Permutations & Combinations — Mock 01","prob":"Probability & Counting Outcomes — Mock 01","stat":"Averages, Mean-Median-Mode & Dispersion — Mock 01","mat":"Matrices & Determinants — Mock 01","fun":"Functions, Logs & Series — Mock 01"}[key]
        ids=_question_order(items)
        record_legacy={"id":set_id,"kind":"sectional","title":title_full,"subject":"QA","category":"QA","subcategory":"Modern Maths","subtopicGroup":subgroup,
            "durationMin":40,"questionCount":25,"correct":4,"negative":1,"negativeSA":0,"locked":False,
            "sections":[{"key":"main","short":"QA","label":title_full,"qtype":"mixed","count":25,"questionIds":ids}],"stream":"QA"}
        out.append((topic,1,record_legacy,items))
    return out


def all_rows():
    return legacy_rows()+build_all()


def main():
    rows=all_rows()
    ids=[q["id"] for _,_,_,items in rows for q in items]
    set_ids=[r["id"] for _,_,r,_ in rows]
    if len(set(set_ids))!=21: raise SystemExit(f"expected 21 sets, found {len(set(set_ids))}")
    if len(ids)!=525 or len(set(ids))!=525: raise SystemExit("question IDs are not 525 unique")
    for topic,version,r,items in rows:
        assert len(items)==25 and sum(q["qtype"]=="mcq" for q in items)==20 and sum(q["qtype"]=="sa" for q in items)==5
        assert len(r["sections"][0]["questionIds"])==25
    print(f"built {len(rows)} Modern Maths full sets / {len(ids)} unique questions; each set is 20 MCQ + 5 SA")

if __name__=="__main__": main()
