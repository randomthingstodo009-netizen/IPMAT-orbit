"""Modern Maths sets: probability, permutations and combinations, statistics,
matrices and elementary functions.

Values are computed where a formula is available (combinations, factorials,
probability) and carefully hand-derived where the reasoning is the point.
"""

from fractions import Fraction
from math import comb, factorial, sqrt

from lib import mcq, sa, slot_for

TOPIC = "Modern Maths"


def _mk():
    state = {"n": 0}

    def q(qid, prompt, correct, d1, d2, d3, concept, steps, shortcut, trap):
        item = mcq(qid, TOPIC, prompt, correct, [d1, d2, d3],
                   concept, steps, shortcut, trap, slot=slot_for(state["n"]))
        state["n"] += 1
        return item

    def s(qid, prompt, ans, concept, steps, shortcut, trap):
        return sa(qid, TOPIC, prompt, ans, concept, steps, shortcut, trap)

    return q, s


# --------------------------------------------------------------------------- #
# Set 1 — probability
# --------------------------------------------------------------------------- #

def probability():
    q, s = _mk()
    out = []

    out.append(q("mmx-prob-m1-q01",
        "Two fair dice are thrown. What is the probability that the sum is greater than 9?",
        "1/6", "1/9", "5/36", "1/4",
        "Count the favourable ordered pairs out of the 36 equally likely outcomes.",
        "Sums above 9 are 10, 11 and 12. They occur 3 + 2 + 1 = 6 times, so the probability is 6/36 = 1/6.",
        "Count from the top: (4,6),(5,5),(6,4) for 10, then (5,6),(6,5), then (6,6).",
        "5/36 forgets that 5+5 counts once and 6+4 twice. 1/4 uses 9 outcomes."))

    out.append(q("mmx-prob-m1-q02",
        "Three fair coins are tossed. What is the probability of getting at least two heads?",
        "1/2", "3/8", "1/4", "5/8",
        "List the eight equally likely outcomes, or use the binomial distribution.",
        "Exactly 2 heads: C(3,2) = 3 ways. Exactly 3 heads: 1 way. Total 4 favourable out of 8, giving 1/2.",
        "By symmetry, at least two heads and at least two tails are equally likely and exhaustive, so each is 1/2.",
        "3/8 counts only exactly two heads and omits the all-heads case."))

    out.append(q("mmx-prob-m1-q03",
        "A fair die is rolled four times. What is the probability of getting at least one 6?",
        "1 − (5/6)⁴", "(1/6)⁴", "4/6", "1 − (1/6)⁴",
        "Use the complement: no 6 in any of the four rolls.",
        "P(no 6) = (5/6)⁴, so P(at least one 6) = 1 − (5/6)⁴.",
        "Always compute the complement for 'at least one' questions.",
        "(1/6)⁴ is the probability of four sixes — the opposite extreme. 4/6 adds the single-roll probability four times, which double-counts overlaps."))

    out.append(q("mmx-prob-m1-q04",
        "Two cards are drawn without replacement from a standard 52-card deck. What is the probability that both are kings?",
        "1/221", "1/169", "2/221", "1/13",
        "Multiply the probability of the first draw by the conditional probability of the second.",
        "(4/52) × (3/51) = 12/2652 = 1/221.",
        "Shrink both numerator and denominator: 4/52 × 3/51 reduces to 1/221.",
        "1/169 comes from drawing with replacement (4/52 × 4/52). 2/221 doubles the correct value."))

    out.append(q("mmx-prob-m1-q05",
        "A bag has 5 red and 3 blue balls. Two are drawn without replacement. What is the probability that they are the same colour?",
        "13/28", "15/28", "25/64", "1/2",
        "Add the two disjoint same-colour cases.",
        "Both red: (5/8)(4/7) = 20/56. Both blue: (3/8)(2/7) = 6/56. Total 26/56 = 13/28.",
        "C(5,2) + C(3,2) over C(8,2) = (10 + 3)/28.",
        "25/64 assumes replacement. 15/28 is the probability of one red and one blue, the complement."))

    out.append(q("mmx-prob-m1-q06",
        "A and B are independent events with P(A) = 0.3 and P(B) = 0.5. What is the probability that exactly one of them occurs?",
        0.5, 0.15, 0.65, 0.8,
        "Exactly one means A without B, or B without A — two disjoint cases.",
        "P(A)P(Bᶜ) + P(Aᶜ)P(B) = 0.3 × 0.5 + 0.7 × 0.5 = 0.15 + 0.35 = 0.5.",
        "For independent events, exactly one = P(A) + P(B) − 2P(A)P(B) = 0.8 − 0.3 = 0.5.",
        "0.15 is both occurring. 0.65 is the union, which includes the both-case."))

    out.append(q("mmx-prob-m1-q07",
        "In a class, 60% of students passed Maths and 50% passed English, with 30% passing both. A student is chosen at random. What is the probability that the student passed exactly one subject?",
        0.5, 0.8, 0.3, 0.6,
        "Exactly one is the union minus the intersection.",
        "Union = 0.6 + 0.5 − 0.3 = 0.8, so exactly one = 0.8 − 0.3 = 0.5.",
        "Add the two single-subject regions: (0.6 − 0.3) + (0.5 − 0.3) = 0.5.",
        "0.8 is the union and includes students who passed both. 0.3 is the intersection itself."))

    out.append(q("mmx-prob-m1-q08",
        "A five-digit number is formed using digits 1, 2, 3, 4, 5 without repetition. What is the probability that it is divisible by 4?",
        "1/5", "1/4", "2/5", "1/10",
        "Divisibility by 4 depends only on the last two digits.",
        "The last two digits must form a multiple of 4 from the set: 12, 24, 32, 52 — four valid ordered endings out of 5 × 4 = 20 possible endings. So the probability is 4/20 = 1/5.",
        "Only the final pair matters; the leading three digits are irrelevant.",
        "1/4 counts three endings by mistake. 2/5 treats 12 and 21 as both valid."))

    out.append(q("mmx-prob-m1-q09",
        "If P(A) = 0.4, P(B) = 0.5 and A, B are mutually exclusive, what is P(A ∪ B)?",
        0.9, 0.2, 0.7, 0.1,
        "Mutually exclusive events have empty intersection.",
        "P(A ∪ B) = 0.4 + 0.5 − 0 = 0.9.",
        "With no overlap, just add.",
        "0.2 is the product, which is only relevant when the events are independent — mutually exclusive events with nonzero probability cannot be independent."))

    out.append(q("mmx-prob-m1-q10",
        "A card is drawn from a standard deck. Given that it is a face card (J, Q, K), what is the probability that it is a king?",
        "1/3", "1/13", "4/13", "1/4",
        "Conditioning restricts the sample space to the 12 face cards.",
        "There are 12 face cards and 4 kings, so the probability is 4/12 = 1/3.",
        "Count only within the given condition; the rest of the deck is irrelevant.",
        "1/13 ignores the conditioning entirely and uses all 52 cards."))

    out.append(q("mmx-prob-m1-q11",
        "A fair coin is tossed until the first head appears. What is the probability that it takes more than 3 tosses?",
        "1/8", "1/4", "1/16", "1/2",
        "More than three tosses means the first three are all tails.",
        "P(TTT) = (1/2)³ = 1/8.",
        "Translate 'more than 3 tosses' into 'first three are all tails'.",
        "1/16 is the probability of the first four being tails, which answers a different question."))

    out.append(q("mmx-prob-m1-q12",
        "Two numbers are chosen at random from {1, 2, 3, 4, 5} without replacement. What is the probability that their sum is even?",
        "2/5", "1/2", "3/10", "1/5",
        "An even sum needs both numbers odd or both even.",
        "Odds are {1,3,5} and evens are {2,4}. Both odd: C(3,2) = 3. Both even: C(2,2) = 1. Total 4 out of C(5,2) = 10, giving 2/5.",
        "C(3,2)/C(5,2) + C(2,2)/C(5,2) = 3/10 + 1/10.",
        "1/2 assumes a 50-50 split, which fails because there are more odd numbers."))

    out.append(q("mmx-prob-m1-q13",
        "In a group of 5 people, what is the probability that at least two share a birthday? (Assume 365 equally likely birthdays.)",
        "1 − (365·364·363·362·361)/365⁵", "5/365", "1 − (364/365)⁵", "1/365",
        "Use the complement: all five birthdays distinct.",
        "P(all distinct) = (365/365)(364/365)(363/365)(362/365)(361/365). The answer is 1 minus this product.",
        "Multiply the shrinking fractions for distinct birthdays, then subtract from 1.",
        "1 − (364/365)⁵ treats the five people as independent of each other's specific dates, which undercounts the collision probability."))

    out.append(q("mmx-prob-m1-q14",
        "Three fair dice are rolled. What is the probability that the product of the three numbers is even?",
        "7/8", "1/2", "3/4", "1/8",
        "The product is odd only if all three dice show odd numbers.",
        "P(all odd) = (1/2)³ = 1/8, so P(even product) = 1 − 1/8 = 7/8.",
        "Complement again: odd product requires three odd rolls.",
        "3/4 uses two dice instead of three. 1/2 assumes parity splits evenly per roll ignoring the product."))

    out.append(q("mmx-prob-m1-q15",
        "P(A) = 0.6, P(B) = 0.4 and P(A ∩ B) = 0.2. What is P(A | B)?",
        0.5, 0.33, 0.2, 0.8,
        "Conditional probability: P(A | B) = P(A ∩ B) / P(B).",
        "0.2 / 0.4 = 0.5.",
        "Divide the intersection by the conditioning event.",
        "0.33 divides by P(A) instead of P(B). 0.2 reports the intersection without dividing."))

    out.append(q("mmx-prob-m1-q16",
        "A bag contains 4 white and 6 black balls. Three balls are drawn at random. What is the probability that all three are white?",
        "1/30", "1/20", "2/15", "1/6",
        "Count combinations of the same size from the favourable and total groups.",
        "C(4,3)/C(10,3) = 4/120 = 1/30.",
        "4/120 reduces in one step; no need to expand C(10,3) fully.",
        "1/20 uses C(4,3)/C(8,3), the answer if the bag had 2 black balls."))

    out.append(q("mmx-prob-m1-q17",
        "What is the probability of getting exactly one head when three fair coins are tossed?",
        "3/8", "1/8", "1/2", "1/3",
        "Exactly one head means choosing which of the three coins shows heads.",
        "C(3,1)/2³ = 3/8.",
        "Three positions for the head, eight total outcomes.",
        "1/3 divides by the number of coins rather than by the number of outcomes."))

    out.append(q("mmx-prob-m1-q18",
        "A die is rolled twice. What is the probability that the second roll is strictly greater than the first?",
        "5/12", "1/2", "1/3", "7/12",
        "By symmetry, the cases 'second greater' and 'first greater' are equal, and 'equal' has probability 1/6.",
        "P(equal) = 6/36 = 1/6, leaving 30/36 split evenly between the two strict orderings: 15/36 = 5/12.",
        "Treat the symmetric cases together instead of counting 36 pairs.",
        "1/2 ignores the six tie outcomes. 7/12 is the probability that the second is greater or equal."))

    out.append(q("mmx-prob-m1-q19",
        "If P(A) = 0.5, P(B) = 0.4 and A, B are independent, what is P(A ∪ B)?",
        0.7, 0.9, 0.2, 0.45,
        "For independent events, P(A ∩ B) = P(A)P(B).",
        "P(A ∩ B) = 0.5 × 0.4 = 0.2, so the union is 0.5 + 0.4 − 0.2 = 0.7.",
        "Union = sum − product for independent events.",
        "0.9 subtracts nothing. 0.2 is the intersection, not the union."))

    out.append(q("mmx-prob-m1-q20",
        "Two dice are rolled. What is the probability that the sum is 7 or 11?",
        "2/9", "1/6", "1/9", "1/4",
        "Count the ordered pairs giving each sum and add, since the events are disjoint.",
        "Sum 7: 6 ways. Sum 11: 2 ways. Total 8/36 = 2/9.",
        "6/36 + 2/36; disjoint sums never overlap, so simply add.",
        "1/6 counts only sum 7. 1/4 uses 9 outcomes, double-counting the overlap that does not exist."))

    out.append(s("mmx-prob-m1-s01",
        "Three cards are drawn without replacement from a standard 52-card deck. What is the probability that all three are red? (Give a fraction in lowest terms.)",
        "2/17",
        "Count combinations: favourable draws over all draws of the same size.",
        "C(26,3)/C(52,3) = 2600/22100 = 2/17.",
        "Cancel early: (26/52)(25/51)(24/50) = (1/2)(25/51)(12/25) = 2/17.",
        "Writing 1/8 assumes replacement; without replacement the deck shrinks each draw."))

    out.append(s("mmx-prob-m1-s02",
        "Two fair dice are thrown. What is the probability that the product of the two numbers is a perfect square? (Give a fraction in lowest terms.)",
        "2/9",
        "A product of two positive integers is a perfect square exactly when every prime appears to an even total power, so the square-free parts of the two numbers must cancel.",
        "Of the 36 ordered pairs, exactly eight give a square product: (1,1), (1,4), (2,2), (3,3), (4,1), (4,4), (5,5), (6,6). So the probability is 8/36 = 2/9.",
        "The diagonal gives six pairs, and (1,4), (4,1) add two more because 1 × 4 = 4 is itself a square.",
        "Counting only equal pairs gives 6/36 = 1/6 and misses (1,4) and (4,1). The 'both square or both non-square' rule gives 5/9 and is simply wrong here."))

    out.append(s("mmx-prob-m1-s03",
        "P(A) = 0.7, P(B) = 0.6 and P(A ∪ B) = 0.9. Find P(A | B), giving a fraction in lowest terms.",
        "2/3",
        "Recover the intersection from the union, then condition.",
        "P(A ∩ B) = 0.7 + 0.6 − 0.9 = 0.4. Then P(A | B) = 0.4/0.6 = 2/3.",
        "Union first, then divide by P(B) — never by P(A).",
        "0.4 is the intersection, not the conditional probability."))

    out.append(s("mmx-prob-m1-s04",
        "A bag has 5 red and 3 blue balls. Two are drawn without replacement. What is the probability that one is red and one is blue? (Give a fraction in lowest terms.)",
        "15/28",
        "The two orders (red then blue, blue then red) are disjoint and both count.",
        "C(5,1)C(3,1)/C(8,2) = 15/28.",
        "15/56 counts one order only; double it for the two possible orders.",
        "15/64 assumes replacement and so allows the same ball twice."))

    out.append(s("mmx-prob-m1-s05",
        "A fair die is rolled and the number showing is X. Find the expected value of X. (Give a decimal.)",
        "3.5",
        "Expected value is the sum of each outcome times its probability.",
        "(1 + 2 + 3 + 4 + 5 + 6)/6 = 21/6 = 3.5.",
        "The mean of the faces 1..6 is the midpoint, 3.5.",
        "3 is the median face, not the mean. 6 is the maximum."))

    return out


SETS_MM_1 = [
    {
        "id": "topic-qa-mm-prob",
        "title": "Probability & Counting Outcomes",
        "subtitle": "Complements, conditioning, independence and without-replacement draws",
        "durationMin": 45,
        "note": "Mixed: complement method for 'at least one', conditional probability, independence, same-colour and same-sum draws, and geometric-style waiting questions.",
        "items": probability,
    },
]


# --------------------------------------------------------------------------- #
# Set 2 — permutations and combinations
# --------------------------------------------------------------------------- #

def counting():
    q, s = _mk()
    out = []

    out.append(q("mmx-perm-m1-q01",
        "How many distinct arrangements are there of the letters of MISSISSIPPI?",
        factorial(11) // (factorial(4) * factorial(4) * factorial(2)),
        11 * 10 * 9 * 8, 39916800, 3465,
        "Divide the total permutations by the factorials of the repeated letter counts.",
        "11 letters with M once, I four times, S four times, P twice: 11!/(4!·4!·2!) = 39916800/1152 = 34650.",
        "Write the denominator first: 1!·4!·4!·2! = 1152, then divide 11!.",
        "11! forgets the repeats entirely. 3465 drops a factor of 10 in the cancellation."))

    out.append(q("mmx-perm-m1-q02",
        "How many ways can a committee of 3 be chosen from 5 men and 4 women so that it contains at least one woman?",
        comb(9, 3) - comb(5, 3), 84, 64, 30,
        "Count all committees and subtract the all-men ones.",
        "C(9,3) = 84 total committees. All-men committees number C(5,3) = 10. So 84 − 10 = 74 contain at least one woman.",
        "Complement counting: total minus the forbidden case in one subtraction.",
        "84 is the total without removing the all-men case. 30 counts only the all-women case, and 64 counts only one woman at a time."))

    out.append(q("mmx-perm-m1-q03",
        "How many 5-digit numbers can be formed using the digits 1 to 5, each exactly once, with even digits always in even positions?",
        12, 24, 48, 6,
        "Positions 2 and 4 must take the even digits 2 and 4; positions 1, 3 and 5 take the odds.",
        "Even digits in even positions: 2! = 2 ways. Odd digits in the remaining three positions: 3! = 6 ways. Total 12.",
        "Treat the two groups separately and multiply: 2! × 3! = 12.",
        "24 ignores the even-position constraint, giving 4! for the free positions."))

    out.append(q("mmx-perm-m1-q04",
        "In how many ways can 5 people be seated around a circular table?",
        factorial(4), factorial(5), factorial(5) // 2, factorial(4) // 2,
        "Circular arrangements fix one person, since rotations are equivalent.",
        "(5 − 1)! = 4! = 24.",
        "For n people around a circle, the answer is (n − 1)!; divide by 2 as well if reflections also count as the same.",
        "5! counts linear arrangements. 4!/2 applies reflection symmetry that ordinary circular seating does not use."))

    out.append(q("mmx-perm-m1-q05",
        "How many diagonals does a regular decagon have?",
        comb(10, 2) - 10, comb(10, 2), 50, 40,
        "Subtract the sides from all pairs of vertices.",
        "C(10,2) = 45 pairs of vertices, of which 10 are sides.",
        "Every polygon with n sides has n(n−3)/2 diagonals = 10 × 7/2 = 35.",
        "45 counts the sides as well. 40 uses n(n−4)/2, a slip in the formula."))

    out.append(q("mmx-perm-m1-q06",
        "In how many ways can 3 letters be posted into 4 post boxes?",
        4 ** 3, 3 ** 4, 4 * 3 * 2, comb(4, 3),
        "Each letter independently chooses one of the four boxes.",
        "4 choices per letter, three letters: 4³ = 64.",
        "Letters are distinct and boxes may repeat, so raise the box count to the letter count.",
        "3⁴ swaps the roles. 4 × 3 × 2 forbids two letters in the same box."))

    out.append(q("mmx-perm-m1-q07",
        "How many distinct permutations are there of the letters of the word STATISTICS?",
        factorial(10) // (factorial(3) * factorial(3) * factorial(2)),
        10 * 9 * 8, 3628800, 5041,
        "Divide 10! by the factorial of each repeated letter count.",
        "Letters: S three times, T three times, I two times, A once, C once. 10!/(3!·3!·2!) = 3628800/72 = 50400.",
        "Denominator 3!·3!·2! = 72; divide 10! once.",
        "10! forgets every repeat. 5041 is an arithmetic slip on the division."))

    out.append(q("mmx-perm-m1-q08",
        "How many ways can 2 vowels be selected from the 5 vowels?",
        comb(5, 2), 20, 25, 10 * 5,
        "Selection without order is a combination.",
        "C(5,2) = 5 × 4 / 2 = 10.",
        "Divide the ordered count by 2!.",
        "20 is P(5,2), which counts each pair in both orders."))

    out.append(q("mmx-perm-m1-q09",
        "How many handshakes take place if 10 people each shake hands with every other person exactly once?",
        comb(10, 2), 100, 90, 55,
        "Each handshake is an unordered pair of people.",
        "C(10,2) = 45.",
        "n(n−1)/2 with n = 10 gives 45.",
        "90 counts each handshake twice, and 100 allows people to shake their own hand."))

    out.append(q("mmx-perm-m1-q10",
        "A committee of 4 is chosen from 6 men and 5 women. In how many ways can it be chosen with exactly 2 men and 2 women?",
        comb(6, 2) * comb(5, 2), comb(11, 4), 120, comb(6, 2) + comb(5, 2),
        "Choose the men and the women independently, then multiply.",
        "C(6,2) = 15 and C(5,2) = 10, so 15 × 10 = 150.",
        "Multiply the two group choices; never add them.",
        "C(11,4) = 330 ignores the composition requirement. 120 keeps the women at C(5,2) but under-counts the men, and adding the two group sizes gives 25."))

    out.append(q("mmx-perm-m1-q11",
        "How many 4-digit numbers can be formed from the digits 1, 2, 3, 4, 5, 6 if repetition is allowed?",
        6 ** 4, 4 ** 6, 6 * 5 * 4 * 3, comb(6, 4),
        "Each of the four positions is chosen independently from six digits.",
        "6 × 6 × 6 × 6 = 1296.",
        "Repetition allowed means multiply the same count four times.",
        "6 × 5 × 4 × 3 is the without-repetition answer. 4⁶ swaps roles."))

    out.append(q("mmx-perm-m1-q12",
        "In how many ways can the letters of ORBIT be arranged so that both vowels occupy odd positions?",
        36, 12, 48, 120,
        "Choose the odd positions for the vowels first, then arrange each group.",
        "Odd positions are 1, 3 and 5. Choose 2 of those 3 for the vowels O and I: C(3,2) = 3 sets, arranged in 2! = 2 ways. The three consonants fill the remaining three positions in 3! = 6 ways. Total 3 × 2 × 6 = 36.",
        "Multiply three separate choices: which odd slots, vowel order, consonant order.",
        "12 assumes the vowels must take positions 1 and 3 specifically, ignoring the third odd slot. 120 is every arrangement with no constraint."))

    out.append(q("mmx-perm-m1-q13",
        "How many ways can 4 books be selected from 9 distinct books and arranged in a row?",
        9 * 8 * 7 * 6, comb(9, 4), factorial(4), 9 ** 4,
        "Selection followed by arrangement is a permutation, P(9,4).",
        "P(9,4) = 9 × 8 × 7 × 6 = 3024.",
        "P(n,r) = n!/(n−r)!; write out the r descending factors.",
        "C(9,4) = 126 selects but does not arrange. 4! arranges only the four already chosen."))

    out.append(q("mmx-perm-m1-q14",
        "A password consists of 4 distinct letters chosen from the 26-letter alphabet. How many passwords are possible?",
        26 * 25 * 24 * 23, 26 ** 4, comb(26, 4), 26 * 25 * 24,
        "Order matters and letters cannot repeat, so this is P(26,4).",
        "26 × 25 × 24 × 23 = 358800.",
        "Shrink the pool by one for each position.",
        "26⁴ allows repeats. C(26,4) ignores order."))

    out.append(q("mmx-perm-m1-q15",
        "In how many ways can 3 identical red balls and 2 identical blue balls be arranged in a row?",
        factorial(5) // (factorial(3) * factorial(2)), factorial(5), 20, 5,
        "Divide the total arrangements by the factorial of each identical group.",
        "5!/(3!·2!) = 120/12 = 10.",
        "Choosing the 3 positions for red determines everything: C(5,3) = 10.",
        "5! treats identical balls as distinct. 20 divides by only one of the two factorials, and 5 divides by both and then loses a factor."))

    out.append(q("mmx-perm-m1-q16",
        "How many ways can 6 people be divided into two groups of 3?",
        comb(6, 3) // 2, comb(6, 3), 6 * 5 * 4, 15,
        "Choosing one group of 3 determines the other, and the two groups are not labelled.",
        "C(6,3) = 20, but each division is counted twice (group A then B, or B then A), so 20/2 = 10.",
        "Halve when the groups are interchangeable.",
        "20 counts every division twice. 120 is 6 x 5 x 4, an ordered selection, and 15 answers the split-into-2-and-4 version instead."))

    out.append(q("mmx-perm-m1-q17",
        "A team of 5 is selected from 8 players. In how many ways can a captain be chosen from the team?",
        comb(8, 5) * 5, comb(8, 5), 5, comb(8, 5) + 5,
        "Choose the team, then choose one of its five members as captain.",
        "C(8,5) = 56 teams, each with 5 captain choices: 280.",
        "Multiply the team count by the team size.",
        "56 selects teams without naming a captain. 5 is only the captain count for one fixed team."))

    out.append(q("mmx-perm-m1-q18",
        "How many arrangements of the letters of LEVEL are there?",
        factorial(5) // factorial(2), factorial(5), 30, 20,
        "LEVEL has five letters with L repeated twice.",
        "5!/2! = 120/2 = 60.",
        "Only the repeated L needs dividing out.",
        "5! treats the two Ls as distinguishable. 30 divides by 2! twice, wrongly also treating E as repeated, and 20 divides by 3!."))

    out.append(q("mmx-perm-m1-q19",
        "In how many ways can 3 prizes be distributed among 5 students if each student may win at most one prize and the prizes are identical?",
        comb(5, 3), 5 ** 3, 5 * 4 * 3, 15,
        "Identical prizes make this a selection, not an arrangement.",
        "Choose 3 of the 5 students: C(5,3) = 10.",
        "Identical prizes remove order entirely; only the set of winners matters.",
        "5 x 4 x 3 gives distinct prizes. 5^3 allows a student to win multiple prizes, and 15 is C(5,3) doubled."))

    out.append(q("mmx-perm-m1-q20",
        "How many 4-letter sequences with all letters distinct can be formed from the letters of EXAMINATION, starting with a vowel?",
        840, 210, 5040, 240,
        "EXAMINATION contains the distinct letters E, X, A, M, I, N, T, O — four vowels (E, A, I, O) and four consonants (X, M, N, T).",
        "First letter: 4 vowel choices. The remaining three positions take any 3 of the 7 unused distinct letters, ordered: 7 × 6 × 5 = 210. Total 4 × 210 = 840.",
        "4 × P(7,3) = 4 × 210.",
        "210 arranges the last three letters only and forgets the four vowel choices for the first. 240 uses 4 × 60, dividing by 3! when order does matter."))

    out.append(s("mmx-perm-m1-s01",
        "In how many ways can a committee of 4 be chosen from 9 people?",
        126,
        "Choosing a committee is a selection where order is irrelevant.",
        "C(9,4) = 9 × 8 × 7 × 6 / 24 = 3024/24 = 126.",
        "Cancel before multiplying: 9·8·7·6/24 reduces to 3·7·6 = 126.",
        "3024 is P(9,4), which counts each committee in 4! orders."))

    out.append(s("mmx-perm-m1-s02",
        "How many distinct arrangements are there of the letters of BANANA?",
        60,
        "Divide the total permutations by the factorial of each repeated letter count.",
        "BANANA has 6 letters: A three times and N twice. 6!/(3!·2!) = 720/12 = 60.",
        "Denominator 3!·2! = 12; divide once at the end.",
        "720 treats identical letters as distinguishable. Dividing by 3! only gives 120."))

    out.append(s("mmx-perm-m1-s03",
        "A true-false test has 6 questions. In how many ways can a student answer all six?",
        64,
        "Each question has two independent choices.",
        "2 × 2 × 2 × 2 × 2 × 2 = 2⁶ = 64.",
        "Raise the number of choices to the number of questions.",
        "12 adds the choices instead of multiplying them."))

    out.append(s("mmx-perm-m1-s04",
        "In how many ways can 5 people be arranged in a queue?",
        120,
        "An ordered line of distinct people is a straight permutation.",
        "5! = 120.",
        "5 × 4 × 3 × 2 × 1 = 120.",
        "24 would be the answer for a circle, where rotations are equivalent."))

    out.append(s("mmx-perm-m1-s05",
        "How many 3-digit numbers can be formed from the digits 1, 2, 3, 4 without repeating any digit?",
        24,
        "Order matters and digits cannot repeat, so this is P(4,3).",
        "4 × 3 × 2 = 24.",
        "Three descending factors starting at 4.",
        "64 allows repetition; C(4,3) = 4 ignores order."))

    return out


# --------------------------------------------------------------------------- #
# Set 3 — statistics and averages
# --------------------------------------------------------------------------- #

def statistics():
    q, s = _mk()
    out = []

    out.append(q("mmx-stat-m1-q01",
        "The mean of 5 numbers is 20. If one number is removed, the mean of the remaining 4 becomes 18. What number was removed?",
        28, 22, 26, 20,
        "Totals, not means, are what you subtract.",
        "Original total 5 × 20 = 100. New total 4 × 18 = 72. Removed number 100 − 72 = 28.",
        "Removed value = old total − new total.",
        "22 subtracts the means (20 − 18) and adds it to 20 — the single most common slip here."))

    out.append(q("mmx-stat-m1-q02",
        "The average of 10 numbers is 15. If each number is increased by 3, what is the new average?",
        18, 45, 15, 16.5,
        "Adding a constant to every observation adds that constant to the mean.",
        "New mean = 15 + 3 = 18.",
        "Shift all observations equally and the mean shifts identically.",
        "45 adds 30 to the total and then forgets to divide by 10; 16.5 adds 3/2 instead."))

    out.append(q("mmx-stat-m1-q03",
        "In a class of 30 students, the average marks of boys is 60 and of girls is 70. If the overall average is 64, how many boys are there?",
        18, 12, 20, 15,
        "Set up a weighted-average equation in one unknown.",
        "Let boys be b, girls 30 − b. Then 60b + 70(30 − b) = 64 × 30 = 1920, so 2100 − 10b = 1920 and b = 18.",
        "The gap form: average sits 4 above the boys' mean and 6 below the girls', so boys : girls = 6 : 4 = 3 : 2.",
        "12 is the number of girls, not boys — the commonest inversion in mixture problems."))

    out.append(q("mmx-stat-m1-q04",
        "The median of the data set 4, 7, 9, 11, 15, 20, 25 is:",
        11, 9, 12, 15,
        "With an odd count the median is the middle value of the sorted list.",
        "There are 7 values, so the median is the 4th: 11.",
        "Count in from both ends; with 7 values the 4th from either end is the same.",
        "12 is the mean, not the median. 9 is the 3rd value, one place short."))

    out.append(q("mmx-stat-m1-q05",
        "The average age of a group of 8 people is 25 years. A 20-year-old leaves and a 30-year-old joins. What is the new average age?",
        26.25, 25, 26, 25.5,
        "Track the total, then apply the two changes.",
        "Total = 8 × 25 = 200. New total = 200 − 20 + 30 = 210. New average = 210/8 = 26.25.",
        "The net change is +10 over 8 people, so the mean rises by 10/8.",
        "25 assumes the swap cancels out. 26 divides by 9, as if the group size changed."))

    out.append(q("mmx-stat-m1-q06",
        "The mean of the first 20 natural numbers is:",
        10.5, 10, 11, 21,
        "Consecutive integers have their mean at the midpoint of the extremes.",
        "(1 + 20)/2 = 10.5.",
        "For 1 to n the mean is (n+1)/2.",
        "10 is the median of 1..19, not 1..20. 11 assumes 21 numbers."))

    out.append(q("mmx-stat-m1-q07",
        "A student scores 60, 70 and 80 in three tests. What must be scored in the fourth test to raise the average to 75?",
        90, 80, 85, 95,
        "Work with the required total, not the required average.",
        "Target total = 4 × 75 = 300. Current total = 210. Required score = 90.",
        "Required = (new average × new count) − current total.",
        "80 is exactly the third score, so the total becomes 290 and the average only 72.5. 85 is a rounding slip on the required total."))

    out.append(q("mmx-stat-m1-q08",
        "The mean of 6 numbers is 12. If one number equal to 12 is removed, the new mean is:",
        12, 10, 14, 11,
        "Removing a value equal to the mean leaves the mean unchanged.",
        "Total = 72, remove 12, leaving 60 over 5 numbers = 12.",
        "Deleting the mean value never moves the mean.",
        "10 guesses that fewer observations give a smaller mean."))

    out.append(q("mmx-stat-m1-q09",
        "The average of 5 consecutive odd numbers is 13. What is the largest of them?",
        17, 15, 19, 21,
        "The mean of consecutive odd numbers is the middle one.",
        "The middle value is 13, so the five are 9, 11, 13, 15, 17 and the largest is 17.",
        "Middle ± 2 steps: 13 + 2 + 2 = 17.",
        "15 adds only one step. 19 uses five steps instead of two."))

    out.append(q("mmx-stat-m1-q10",
        "The average weight of 10 people is 60 kg. When two people leave, the average of the remaining 8 rises to 62 kg. What is the total weight of the two who left?",
        104, 110, 120, 96,
        "Use totals: original total minus remaining total.",
        "Original 600, remaining 8 × 62 = 496, so the two leavers weigh 104 kg.",
        "Leavers' total = old total − new total.",
        "110 assumes the mean rose by the full number of leavers. 120 ignores the mean change entirely."))

    out.append(q("mmx-stat-m1-q11",
        "If the mean of a, b, c is 10 and the mean of c, d, e is 20, what is the mean of a, b, c, d, e given that c = 15?",
        15, 12, 18, 14,
        "Convert each mean to its total before combining.",
        "a + b + c = 30 so a + b = 15. c + d + e = 60 so d + e = 45. Sum of all five = 15 + 15 + 45 = 75, mean 15.",
        "Total the two sums, subtract the shared c once.",
        "18 averages the two means (10 and 20) and ignores the shared element."))

    out.append(q("mmx-stat-m1-q12",
        "The mean score of a group of 7 is 40. If the highest score, 82, is removed, what is the mean of the remaining 6?",
        33, 30, 35, 36,
        "Convert to totals and divide by the new count.",
        "Total = 280, minus 82 leaves 198, and 198/6 = 33.",
        "198/6 halves cleanly: 6 × 33 = 198.",
        "30 subtracts the mean change but forgets to divide by 6. 35 leaves the total at 280."))

    out.append(q("mmx-stat-m1-q13",
        "In a data set, the mean is 50 and the median is 45. Which of the following is most consistent with a right-skewed distribution?",
        "The mean exceeds the median", "The median exceeds the mean", "The mean equals the median", "The mode exceeds the mean",
        "Skewness pulls the mean toward the long tail.",
        "In a right-skewed distribution a few large values drag the mean above the median, so mean > median fits.",
        "Right skew means a long right tail, that is, large outliers.",
        "'Median exceeds mean' describes left skew. Equal mean and median indicates symmetry."))

    out.append(q("mmx-stat-m1-q14",
        "The average of the squares of the first 5 natural numbers is:",
        11, 9, 15, 55,
        "Average the squares, do not square the average.",
        "(1 + 4 + 9 + 16 + 25)/5 = 55/5 = 11.",
        "The sum of the first five squares is 55.",
        "9 squares the mean 3. 55 forgets to divide by 5."))

    out.append(q("mmx-stat-m1-q15",
        "The mean of 4 observations is 25. When a fifth observation is added, the mean becomes 26. What is the fifth observation?",
        30, 26, 28, 32,
        "Find both totals and subtract.",
        "4 × 25 = 100 and 5 × 26 = 130, so the new value is 30.",
        "New value = new total − old total.",
        "26 assumes the new observation equals the new mean. 28 adds only the first increment."))

    out.append(q("mmx-stat-m1-q16",
        "What is the mode of the data set 3, 5, 5, 7, 9, 9, 9?",
        9, 5, 7, 3,
        "The mode is the most frequent value.",
        "9 appears three times, more than any other value.",
        "Count frequencies rather than looking at size.",
        "5 is the second most frequent value, 7 appears once, and 3 is the minimum — none of them is the mode."))

    out.append(q("mmx-stat-m1-q17",
        "The mean of 20 numbers is 18. If the number 15 is replaced by 45, what is the new mean?",
        19.5, 19, 18.75, 20,
        "Adjust the total, then redivide by the same count.",
        "Total = 360, change is +30, giving 390, so the mean is 19.5.",
        "A total increase of 30 across 20 items means +1.5 on the mean.",
        "19 adds 30/20 incorrectly rounded; 20 adds 30 to the mean itself."))

    out.append(q("mmx-stat-m1-q18",
        "The average of the first n natural numbers is 15.5. What is n?",
        30, 31, 29, 15,
        "Use the closed form (n+1)/2 for the mean of 1..n.",
        "(n + 1)/2 = 15.5 gives n + 1 = 31, so n = 30.",
        "Double the mean and subtract 1.",
        "31 forgets to subtract 1 after doubling."))

    out.append(q("mmx-stat-m1-q19",
        "A cricketer has a batting average of 40 after 20 innings. In his next innings he scores 100. What is his average after 21 innings?",
        42.86, 45, 40, 41,
        "Convert the average to a total, add the new score, and divide.",
        "Runs = 800, plus 100 gives 900, and 900/21 = 42.857, about 42.86.",
        "900/21 = 300/7.",
        "45 divides by 20, keeping the old innings count."))

    out.append(q("mmx-stat-m1-q20",
        "The mean of 5 numbers is 40. If each number is multiplied by 2 and then 5 is subtracted from each, what is the new mean?",
        75, 85, 80, 70,
        "Scaling multiplies the mean; shifting adds to it.",
        "New mean = 2 × 40 − 5 = 75.",
        "Apply the operations to the mean in the same order as to the data.",
        "80 applies only the multiplication. 85 subtracts before doubling."))

    out.append(s("mmx-stat-m1-s01",
        "The mean of 8 numbers is 15. What is their sum?",
        120,
        "Total = mean × count.",
        "8 × 15 = 120.",
        "Work backwards from the mean whenever a total is needed.",
        "7.5 divides instead of multiplying — the mean is the total divided by the count."))

    out.append(s("mmx-stat-m1-s02",
        "The average of 4 consecutive even numbers is 11. What is the largest of them?",
        14,
        "Consecutive even numbers average to the middle pair's mean.",
        "The four numbers are 2k, 2k+2, 2k+4, 2k+6 with mean 2k+3 = 11, so k = 4 and the numbers are 8, 10, 12, 14.",
        "Largest = mean + 3 (that is 1.5 gaps above the middle for four terms).",
        "13 adds 2 only, which is correct for three terms but not four."))

    out.append(s("mmx-stat-m1-s03",
        "The mean of 10 observations is 20 and the mean of another 15 observations is 30. What is the combined mean?",
        26,
        "Weight each mean by its count.",
        "(10 × 20 + 15 × 30)/25 = (200 + 450)/25 = 650/25 = 26.",
        "The combined mean is always closer to the mean of the larger group.",
        "25 simply averages 20 and 30, ignoring the group sizes."))

    out.append(s("mmx-stat-m1-s04",
        "What is the median of 12, 5, 8, 19, 7, 3, 15?",
        8,
        "Sort first, then take the middle of an odd-sized list.",
        "Sorted: 3, 5, 7, 8, 12, 15, 19. The 4th of 7 values is 8.",
        "For 7 values the median is the 4th, so only the four smallest matter.",
        "12 takes the 4th value of the unsorted list, the classic median error."))

    out.append(s("mmx-stat-m1-s05",
        "A student's average over 5 tests is 64. What total must the next 3 tests give so that the average over all 8 tests becomes 70?",
        240,
        "Work with target totals rather than with averages.",
        "Target total for 8 tests = 8 x 70 = 560. Current total for 5 tests = 5 x 64 = 320. Required total for the last 3 = 560 - 320 = 240.",
        "Required total = (new average x new count) - (old average x old count).",
        "210 comes from 3 x 70, which assumes the last three must themselves average 70 - they must average 80. 70 is the target mean, not the required total."))

    return out


# --------------------------------------------------------------------------- #
# Set 4 — matrices and determinants
# --------------------------------------------------------------------------- #

def matrices():
    q, s = _mk()
    out = []

    out.append(q("mmx-mat-m1-q01",
        "If A is a 2 × 3 matrix and B is a 3 × 4 matrix, what is the order of AB?",
        "2 × 4", "3 × 3", "4 × 2", "2 × 3",
        "The product keeps the outer dimensions when the inner ones agree.",
        "A is 2 × 3 and B is 3 × 4; the inner 3s cancel, leaving 2 × 4.",
        "Outer dims win: (rows of A) × (columns of B).",
        "3 × 3 assumes square multiplication. 4 × 2 reverses the order, which would be BA."))

    out.append(q("mmx-mat-m1-q02",
        "If A = [[1, 2], [3, 4]], what is the determinant of A?",
        -2, 2, 10, -10,
        "For a 2 × 2 matrix the determinant is ad − bc.",
        "det = 1 × 4 − 2 × 3 = 4 − 6 = −2.",
        "Diagonal product minus anti-diagonal product.",
        "2 reverses the subtraction. 10 adds instead of subtracting."))

    out.append(q("mmx-mat-m1-q03",
        "If A is a 3 × 3 matrix with det(A) = 5, what is det(2A)?",
        40, 10, 15, 30,
        "Scaling a 3 × 3 matrix scales the determinant by the cube of the factor.",
        "det(2A) = 2³ × det(A) = 8 × 5 = 40.",
        "det(kA) = kⁿ det(A) for an n × n matrix.",
        "10 multiplies by 2 once, which is the rule for 1 × 1 matrices only."))

    out.append(q("mmx-mat-m1-q04",
        "For square matrices A and B of the same order, which statement is always true?",
        "det(AB) = det(A)det(B)", "AB = BA", "(A + B)² = A² + 2AB + B²", "A + B is always invertible",
        "The determinant is multiplicative even though matrix multiplication is not commutative.",
        "det(AB) = det(A)det(B) holds for all conformable square matrices. AB = BA fails in general, the binomial expansion needs AB = BA, and A + B can be singular.",
        "Determinants turn multiplication into ordinary multiplication.",
        "The binomial identity looks familiar from algebra but requires commutativity, which matrices lack."))

    out.append(q("mmx-mat-m1-q05",
        "If A = [[2, 0], [0, 3]], what is A²?",
        "[[4, 0], [0, 9]]", "[[2, 0], [0, 3]]", "[[4, 0], [0, 6]]", "[[0, 0], [0, 0]]",
        "For a diagonal matrix, square each diagonal entry.",
        "Multiplying row by column: 2 × 2 = 4 and 3 × 3 = 9, off-diagonals stay 0.",
        "Diagonal matrices multiply entrywise.",
        "[[4, 0], [0, 6]] doubles the second entry instead of squaring it."))

    out.append(q("mmx-mat-m1-q06",
        "A matrix has 12 elements. How many possible orders can it have?",
        6, 12, 4, 3,
        "Each order must be a factor pair of the element count.",
        "12 = 1 × 12 = 2 × 6 = 3 × 4 and their reversals, so 6 orders: 1×12, 12×1, 2×6, 6×2, 3×4, 4×3.",
        "Count unordered factor pairs and double, unless the pair is square.",
        "3 counts only the unordered factor pairs and forgets that order matters. 12 answers with the element count itself."))

    out.append(q("mmx-mat-m1-q07",
        "If A is a 2 × 2 matrix with det(A) = 0, then A is:",
        "singular and has no inverse", "always the zero matrix", "always symmetric", "invertible",
        "A zero determinant is exactly the condition for non-invertibility.",
        "det(A) = 0 means no inverse exists, but A need not be the zero matrix: [[1, 2], [2, 4]] has determinant 0.",
        "Determinant zero is the test for singularity.",
        "'No inverse' does not mean 'all zeros' — a common confusion."))

    out.append(q("mmx-mat-m1-q08",
        "If A is a 3 × 3 matrix with det(A) = 2, what is det(A⁻¹)?",
        "1/2", 2, -2, 1/8,
        "The determinant of an inverse is the reciprocal.",
        "det(A)det(A⁻¹) = det(I) = 1, so det(A⁻¹) = 1/2.",
        "Reciprocate the determinant; do not cube it.",
        "1/8 applies the scaling rule to the inverse by mistake."))

    out.append(q("mmx-mat-m1-q09",
        "What is the trace of the matrix [[5, 1, 2], [0, -3, 4], [7, 8, 6]]?",
        8, 14, 11, 21,
        "The trace is the sum of the main-diagonal entries.",
        "5 + (−3) + 6 = 8.",
        "Read only the diagonal; ignore every other entry.",
        "14 sums the first row. 21 sums the last column."))

    out.append(q("mmx-mat-m1-q10",
        "If A is symmetric then Aᵀ equals:",
        "A", "-A", "A⁻¹", "I",
        "Symmetry means the matrix equals its own transpose.",
        "By definition aᵢⱼ = aⱼᵢ, so Aᵀ = A.",
        "Symmetry across the main diagonal is the transpose test.",
        "-A describes a skew-symmetric matrix, where Aᵀ = −A."))

    out.append(q("mmx-mat-m1-q11",
        "The number of 2 × 2 matrices with entries from {0, 1} is:",
        16, 8, 4, 32,
        "Each of the four positions is filled independently.",
        "2 choices per entry across 4 entries: 2⁴ = 16.",
        "Count positions, then raise the entry count to that power.",
        "8 raises 2 to 3, using three entries. 32 doubles 16."))

    out.append(q("mmx-mat-m1-q12",
        "If A = [[1, 2], [3, 4]] and B = [[1, 0], [0, 1]], what is AB?",
        "[[1, 2], [3, 4]]", "[[1, 0], [0, 1]]", "[[2, 2], [4, 4]]", "[[0, 0], [0, 0]]",
        "The identity matrix leaves any matrix unchanged.",
        "Multiplying row by column gives back the original entries, so AB = A.",
        "BI = IB = B for every matrix B.",
        "[[2, 2], [4, 4]] doubles each entry instead of applying the identity."))

    out.append(q("mmx-mat-m1-q13",
        "If det([[k, 2], [3, k]]) = 0, then k equals:",
        "±√6", "6", "±6", "3",
        "Set the determinant to zero and solve the quadratic.",
        "k² − 6 = 0, so k = ±√6.",
        "A singular 2 × 2 matrix with symmetric structure gives a quadratic in the parameter.",
        "6 forgets the square root; ±6 solves k² = 36 instead."))

    out.append(q("mmx-mat-m1-q14",
        "If A is 3 × 3 with det(A) = 4, what is det(adj A)?",
        16, 4, 64, 8,
        "For an n × n matrix, det(adj A) = det(A)ⁿ⁻¹.",
        "det(adj A) = 4^(3−1) = 16.",
        "Adjust A = |A|ⁿ⁻¹ A⁻¹ gives the result directly.",
        "64 uses the exponent 3 instead of 2."))

    out.append(q("mmx-mat-m1-q15",
        "If A is a skew-symmetric matrix of odd order, then det(A) equals:",
        0, 1, "det(Aᵀ)", "det(A²)",
        "Skew-symmetry forces det(A) = (−1)ⁿ det(A), which pins it to zero for odd n.",
        "Aᵀ = −A gives det(A) = det(−A) = (−1)ⁿ det(A). With n odd, det(A) = −det(A), so det(A) = 0.",
        "Odd order plus skew-symmetry always means singular.",
        "1 would imply invertibility, impossible for a skew-symmetric matrix of odd order."))

    out.append(q("mmx-mat-m1-q16",
        "If A is a 2 × 2 matrix with eigenvalues 3 and 5, what is the trace of A?",
        8, 15, 2, -2,
        "The trace is the sum of the eigenvalues.",
        "3 + 5 = 8.",
        "Trace = sum, determinant = product.",
        "15 is the determinant, the product of the eigenvalues."))

    out.append(q("mmx-mat-m1-q17",
        "If A and B are 2 × 2 matrices with det(A) = 3 and det(B) = 4, what is det(A⁻¹B)?",
        "4/3", 12, "3/4", 7,
        "Combine the inverse rule and the product rule.",
        "det(A⁻¹B) = det(A⁻¹)det(B) = (1/3)(4) = 4/3.",
        "Detach the inverse as a reciprocal first.",
        "12 ignores the inverse. 7 adds the determinants."))

    out.append(q("mmx-mat-m1-q18",
        "If A² = A and A is 2 × 2, which of the following must be true?",
        "det(A) is 0 or 1", "det(A) = 0", "A = I", "A is the zero matrix",
        "Take determinants of both sides of A² = A.",
        "det(A)² = det(A), so det(A)(det(A) − 1) = 0, giving 0 or 1. Projections give 0, the identity gives 1.",
        "Determinants turn A² = A into an ordinary quadratic.",
        "Idempotent matrices need not be the identity or zero: [[1,0],[0,0]] satisfies A² = A."))

    out.append(q("mmx-mat-m1-q19",
        "If the determinant of a 3 × 3 matrix is 0, then its rows are:",
        "linearly dependent", "linearly independent", "orthogonal", "unit vectors",
        "A zero determinant is equivalent to row dependence.",
        "det = 0 means one row is a combination of the others, so the rows are dependent.",
        "Singular and row-dependent are the same condition for a square matrix.",
        "Independent rows always give a nonzero determinant."))

    out.append(q("mmx-mat-m1-q20",
        "If A = [[0, 1], [-1, 0]], what is A²?",
        "[[-1, 0], [0, -1]]", "[[1, 0], [0, 1]]", "[[0, -1], [1, 0]]", "[[0, 0], [0, 0]]",
        "This is a 90° rotation; applying it twice is a 180° rotation.",
        "Row 1 times column 1 gives 0×0 + 1×(−1) = −1; the off-diagonals cancel, giving −I.",
        "Recognise the rotation matrix and double the angle.",
        "[[1, 0], [0, 1]] assumes A² = I, which would need a reflection, not a quarter-turn."))

    out.append(s("mmx-mat-m1-s01",
        "If A = [[2, 1], [1, 3]], what is the trace of A?",
        5,
        "The trace is the sum of the main-diagonal entries.",
        "2 + 3 = 5.",
        "Read only the diagonal; the off-diagonal 1s are irrelevant to the trace.",
        "4 doubles the first entry and 3 takes only the corner entry."))

    out.append(s("mmx-mat-m1-s02",
        "If A = [[3, 1], [2, 4]], what is the determinant of A?",
        10,
        "Use ad − bc for a 2 × 2 determinant.",
        "3 × 4 − 1 × 2 = 12 − 2 = 10.",
        "Diagonal product 12 minus anti-diagonal product 2.",
        "14 adds the two products instead of subtracting."))

    out.append(s("mmx-mat-m1-s03",
        "If A is a 2 × 2 matrix with det(A) = 6, what is det(3A)?",
        54,
        "Scaling a 2 × 2 matrix multiplies the determinant by the square of the factor.",
        "det(3A) = 3² × 6 = 54.",
        "det(kA) = kⁿ det(A) with n = 2.",
        "18 multiplies by 3 once, applying the 1 × 1 rule."))

    out.append(s("mmx-mat-m1-s04",
        "For A = [[1, 2], [3, 4]], what is the sum of all four entries of A squared (that is, of A x A)?",
        54,
        "Multiply rows by columns to get A x A, then add its entries.",
        "A x A = [[1x1 + 2x3, 1x2 + 2x4], [3x1 + 4x3, 3x2 + 4x4]] = [[7, 10], [15, 22]]. The four entries sum to 7 + 10 + 15 + 22 = 54.",
        "Each entry of A x A is a row of A times a column of A; do not square the original entries.",
        "30 squaring each entry and adding (1 + 4 + 9 + 16) ignores matrix multiplication entirely."))

    out.append(s("mmx-mat-m1-s05",
        "If A = [[2, 0], [0, 5]], what is the determinant of A squared?",
        100,
        "Determinants are multiplicative, including for powers.",
        "det(A) = 2 x 5 = 10, so det(A x A) = det(A) x det(A) = 100.",
        "det(A squared) = det(A) squared.",
        "20 doubles the determinant instead of squaring it, and 25 squares only one diagonal entry."))

    return out


# --------------------------------------------------------------------------- #
# Set 5 — functions, logs and series
# --------------------------------------------------------------------------- #

def functions():
    q, s = _mk()
    out = []

    out.append(q("mmx-fun-m1-q01",
        "If f(x) = 2x + 3 and g(x) = x², what is f(g(2))?",
        11, 49, 14, 7,
        "Work from the inside out: evaluate g first.",
        "g(2) = 4, then f(4) = 2(4) + 3 = 11.",
        "Inner function first, always.",
        "49 evaluates g(f(2)) = g(7) instead. 7 computes f(2) and stops."))

    out.append(q("mmx-fun-m1-q02",
        "If f(x) = x² − 4x + 7, what is the minimum value of f?",
        3, 7, -3, 4,
        "Complete the square to read off the vertex.",
        "f(x) = (x − 2)² + 3, so the minimum is 3 at x = 2.",
        "Minimum of a(x − h)² + k is k when a > 0.",
        "7 is f(0), the value at the origin, not the minimum."))

    out.append(q("mmx-fun-m1-q03",
        "What is log₂ 32 + log₃ 81?",
        9, 7, 13, 6,
        "Convert each logarithm to the exponent it represents.",
        "log₂32 = 5 and log₃81 = 4, so the sum is 9.",
        "Ask 'what power?' for each term.",
        "7 multiplies instead of adding the exponents. 13 adds the bases by mistake."))

    out.append(q("mmx-fun-m1-q04",
        "If f(x) = 3x − 2, what is f⁻¹(7)?",
        3, 19, 7/3, 5,
        "Swap and solve, or undo the operations in reverse.",
        "3x − 2 = 7 gives 3x = 9, so x = 3.",
        "Undo subtraction first, then division.",
        "19 computes f(7) instead of the inverse."))

    out.append(q("mmx-fun-m1-q05",
        "The sum of the first 20 terms of the arithmetic sequence 3, 7, 11, … is:",
        820, 800, 840, 780,
        "Use Sₙ = (n/2)(2a + (n−1)d).",
        "S₂₀ = (20/2)(2(3) + 19(4)) = 10(6 + 76) = 820.",
        "Sum = n × (average of first and last term) = 20 × 41.",
        "800 rounds the average. 840 adds one extra term of 4."))

    out.append(q("mmx-fun-m1-q06",
        "If log x + log 5 = 2, what is x? (Base 10)",
        20, 95, 100, 500,
        "Combine the logs, then exponentiate.",
        "log(5x) = 2, so 5x = 100 and x = 20.",
        "log a + log b = log ab, then drop the log.",
        "95 subtracts 5 from 100 instead of dividing. 100 forgets the log 5 term."))

    out.append(q("mmx-fun-m1-q07",
        "The 10th term of the geometric sequence 2, 6, 18, … is:",
        "2 · 3⁹", "2 · 3¹⁰", "3¹⁰", "2 · 10³",
        "Use aₙ = a·rⁿ⁻¹, not a·rⁿ.",
        "a = 2, r = 3, so a₁₀ = 2 × 3⁹.",
        "The exponent is one less than the term number.",
        "2 · 3¹⁰ uses n instead of n − 1, and 2 · 10³ swaps the base and the exponent."))

    out.append(q("mmx-fun-m1-q08",
        "If f(x) = x/(x + 1), what is f(f(1))?",
        "1/3", "1/2", "2/3", 1,
        "Compose carefully: evaluate the inner value first.",
        "f(1) = 1/2, then f(1/2) = (1/2)/(3/2) = 1/3.",
        "Substitute the fraction directly rather than clearing denominators.",
        "2/3 adds the two outputs. 1/2 is f(1), not the composition."))

    out.append(q("mmx-fun-m1-q09",
        "The sum of the infinite geometric series 1 + 1/3 + 1/9 + … is:",
        "3/2", "3", "9/8", "2/3",
        "Use S = a/(1 − r) for |r| < 1.",
        "a = 1 and r = 1/3, so S = 1/(2/3) = 3/2.",
        "Divide by (1 − r), not by r.",
        "3 inverts the fraction. 9/8 adds only the first three terms."))

    out.append(q("mmx-fun-m1-q10",
        "If f(x) = x² + 1, what is f(f(2))?",
        26, 17, 10, 5,
        "Evaluate the inner function first, then apply f again.",
        "f(2) = 5, then f(5) = 26.",
        "Two applications, not one squaring.",
        "17 squares the inner expression by mistake. 10 doubles instead of composing."))

    out.append(q("mmx-fun-m1-q11",
        "If 2ˣ = 8 and 3ʸ = 27, what is x + y?",
        6, 5, 35, 9,
        "Match powers of the same base.",
        "2ˣ = 2³ gives x = 3, and 3ʸ = 3³ gives y = 3, so x + y = 6.",
        "Write both sides with the same base; the exponents then match.",
        "5 subtracts rather than adds. 35 multiplies the right-hand sides."))

    out.append(q("mmx-fun-m1-q12",
        "The function f(x) = x² on the interval (−∞, ∞) is:",
        "neither one-one nor onto", "one-one but not onto", "onto but not one-one", "both one-one and onto",
        "Test horizontals for one-one and coverage for onto.",
        "f(−2) = f(2) = 4 breaks one-one, and no negative value is attained, so it is not onto R either.",
        "A parabola fails the horizontal line test.",
        "'One-one' is refuted by the symmetric pair ±2; do not check only positive inputs."))

    out.append(q("mmx-fun-m1-q13",
        "What is the value of log₅ 1 + log₇ 7?",
        1, 0, 2, 12,
        "Use the two elementary log identities.",
        "log₅1 = 0 and log₇7 = 1, so the sum is 1.",
        "log of 1 is always 0; log of the base is always 1.",
        "2 assumes both terms are 1. 12 adds the bases."))

    out.append(q("mmx-fun-m1-q14",
        "The number of terms in the arithmetic sequence 5, 9, 13, …, 101 is:",
        25, 24, 26, 27,
        "Solve n from the last term formula.",
        "101 = 5 + (n − 1)4, so n − 1 = 24 and n = 25.",
        "(last − first)/d + 1 is the term count.",
        "24 forgets the +1 — the commonest off-by-one error in sequences."))

    out.append(q("mmx-fun-m1-q15",
        "If f(x) = 2x + 1 and g(x) = x − 3, what is g(f(4))?",
        6, 9, 8, 12,
        "Evaluate the inner function before the outer one.",
        "f(4) = 9, then g(9) = 6.",
        "Inner first, always — the notation is not left to right.",
        "9 stops after f(4). 8 applies g before f."))

    out.append(q("mmx-fun-m1-q16",
        "The sum of the first 10 odd natural numbers is:",
        100, 55, 90, 110,
        "Sums of odd numbers are perfect squares.",
        "1 + 3 + … + 19 = 10² = 100.",
        "The sum of the first n odd numbers is n².",
        "55 is the sum of the first 10 natural numbers, not the odds."))

    out.append(q("mmx-fun-m1-q17",
        "If f(x) = |x − 3|, what is f(−1) + f(7)?",
        8, 4, 6, 10,
        "Apply the modulus to each difference separately.",
        "f(−1) = |−4| = 4 and f(7) = |4| = 4, so the sum is 8.",
        "Both answers are positive distances from 3.",
        "4 reports only one of the two terms. 6 cancels the signs instead of adding."))

    out.append(q("mmx-fun-m1-q18",
        "If the sum of the first n natural numbers is 210, what is n?",
        20, 21, 19, 42,
        "Solve n(n+1)/2 = 210.",
        "n(n+1) = 420, and 20 × 21 = 420, so n = 20.",
        "Look for consecutive integers whose product is twice the sum.",
        "21 factors 420 as 21 × 20 but then takes the larger factor."))

    out.append(q("mmx-fun-m1-q19",
        "What is the domain of f(x) = √(x − 5)?",
        "x ≥ 5", "x > 5", "x ≤ 5", "all real x",
        "The expression under an even root must be non-negative.",
        "x − 5 ≥ 0 gives x ≥ 5, and x = 5 is allowed since √0 = 0.",
        "Include the endpoint where the radicand is zero.",
        "x > 5 excludes the valid endpoint and is the most common domain error."))

    out.append(q("mmx-fun-m1-q20",
        "If f(x) = x³, what is f⁻¹(27)?",
        3, 9, 27, 81,
        "Reverse the cubing operation.",
        "x³ = 27 gives x = 3.",
        "Take the cube root, not the square root.",
        "9 squares instead of cubing. 81 raises to a fourth power."))

    out.append(s("mmx-fun-m1-s01",
        "If f(x) = 3x + 1, what is f(5)?",
        16,
        "Substitute the input into the rule.",
        "f(5) = 3(5) + 1 = 16.",
        "Multiply first, then add.",
        "18 forgets the +1 and computes only 3 x 5 plus a slip; 15 drops the constant entirely."))

    out.append(s("mmx-fun-m1-s02",
        "What is log₂ 64?",
        6,
        "Ask which power of 2 gives 64.",
        "2⁶ = 64, so log₂64 = 6.",
        "Count the doublings: 2, 4, 8, 16, 32, 64 is six steps.",
        "5 stops one doubling early. 32 answers with the value of 2⁵."))

    out.append(s("mmx-fun-m1-s03",
        "The sum of the first 30 natural numbers is:",
        465,
        "Use n(n+1)/2.",
        "30 x 31/2 = 465.",
        "Pair the first and last terms: 30 pairs averaging 15.5.",
        "435 sums the first 29 numbers; 480 uses 30 x 32/2."))

    out.append(s("mmx-fun-m1-s04",
        "If f(x) = 2x and g(x) = x + 3, what is f(g(2))?",
        10,
        "Evaluate the inner function first.",
        "g(2) = 5, then f(5) = 10.",
        "Composition reads inside out.",
        "7 applies f first. 8 adds instead of multiplying at the end."))

    out.append(s("mmx-fun-m1-s05",
        "The 5th term of the sequence 4, 7, 10, ... is:",
        16,
        "Use aₙ = a + (n - 1)d.",
        "a = 4 and d = 3, so the 5th term is 4 + 4 x 3 = 16.",
        "Add the common difference four times, not five.",
        "19 adds d five times. 12 stops at the 4th term."))

    return out


# --------------------------------------------------------------------------- #
# Set 6 — multi-topic hybrids (Number System x Modern Maths)
# --------------------------------------------------------------------------- #

def hybrids():
    q, s = _mk()
    out = []

    out.append(q("mmx-hyb-m1-q01",
        "How many of the numbers 1 to 100 are divisible by 2 but not by 3?",
        34, 50, 33, 17,
        "Count multiples of 2, then subtract those also divisible by 3 (i.e. by 6).",
        "Multiples of 2: 50. Multiples of 6: 16. Answer 50 − 16 = 34.",
        "Divisible by 2 but not 3 means divisible by 2 and not by 6.",
        "33 subtracts 17, miscounting the multiples of 6 as ⌊100/6⌋ = 16."))

    out.append(q("mmx-hyb-m1-q02",
        "A number leaves remainder 3 when divided by 5 and remainder 4 when divided by 6. What is the smallest such positive integer?",
        28, 23, 34, 13,
        "A single number must satisfy two congruences at once: n = 5a + 3 and n = 6b + 4. Solve by substitution or by listing.",
        "From n = 5a + 3, substitute into the second: 5a + 3 = 6b + 4, so 5a = 6b + 1. With b = 4, 6b + 1 = 25 which is divisible by 5, giving a = 5 and n = 28. Check: 28 = 5(5) + 3 and 28 = 6(4) + 4.",
        "List the numbers that are 4 more than a multiple of 6 (4, 10, 16, 22, 28) and test each mod 5: 28 is the first with remainder 3.",
        "23 gives 3 mod 5 but 5 mod 6. 34 gives 4 mod 5 but 4 mod 6 - only half the conditions satisfied. 13 fails both."))

    out.append(q("mmx-hyb-m1-q03",
        "How many 3-digit numbers are divisible by both 4 and 6?",
        75, 150, 37, 41,
        "Divisible by both means divisible by their least common multiple.",
        "lcm(4,6) = 12. Three-digit multiples of 12 run from 108 to 996, and (996 - 108)/12 + 1 = 75.",
        "Count multiples of the lcm, never of the product.",
        "150 uses 24 = 4 x 6 and forgets the lcm. 37 counts only multiples of 24 that are even, and 41 halves 75 roughly."))

    out.append(q("mmx-hyb-m1-q04",
        "How many arrangements of the letters of NUMBER have the vowel E in neither of the two end positions?",
        480, 600, 240, 720,
        "Place the constrained letter first, then arrange the rest freely.",
        "E must sit in one of the 4 middle positions. Then the remaining 5 distinct letters fill the other 5 places in 5! = 120 ways. Total 4 x 120 = 480.",
        "4 choices for E times 5! for everything else.",
        "600 subtracts only one endpoint. 720 is every arrangement with no restriction, and 240 counts only the arrangements where E is at one specific end."))

    out.append(q("mmx-hyb-m1-q05",
        "A three-digit number is chosen at random. What is the probability that it is divisible by 9?",
        "1/9", "1/10", "1/11", "1/8",
        "Count three-digit multiples of 9 in the 900 three-digit numbers.",
        "Three-digit multiples of 9 run from 108 to 999: (999 - 108)/9 + 1 = 100, so the probability is 100/900 = 1/9.",
        "Roughly one in nine numbers is divisible by 9, and the boundaries align here.",
        "1/10 misreads the count. 1/11 divides by the wrong total."))

    out.append(q("mmx-hyb-m1-q06",
        "How many subsets of {1, 2, 3, 4, 5} contain at least one even number?",
        24, 32, 16, 20,
        "Use the complement: subsets with no even number.",
        "Total subsets 2^5 = 32. Subsets of the three odds {1,3,5} number 2^3 = 8. So 32 - 8 = 24.",
        "Complement again - the fastest route whenever 'at least one' appears.",
        "16 assumes half of all subsets. 20 subtracts 12, confusing the count of odds with subsets."))

    out.append(q("mmx-hyb-m1-q07",
        "The product of the digits of a two-digit number is 12 and their sum is 7. The number could be:",
        "34 or 43", "26", "34 only", "43 only",
        "Find the digit pair from the sum and product, then consider both orders.",
        "Digits with sum 7 and product 12: 3 and 4. Either order gives a valid two-digit number, so 34 or 43.",
        "Solve the pair as roots of t^2 - 7t + 12 = 0.",
        "34 only ignores the reversed number, which satisfies the same data."))

    out.append(q("mmx-hyb-m1-q08",
        "In how many ways can 3 distinct numbers be chosen from {1, 2, ..., 10} so that their sum is even?",
        comb(5, 3) + comb(5, 1) * comb(5, 2),
        comb(10, 3), 10, 50,
        "An even sum needs either three even numbers or one even and two odds.",
        "From five odds and five evens: three evens C(5,3) = 10, or one even and two odds C(5,1) x C(5,2) = 50. Total 60.",
        "Split by parity pattern and add the disjoint cases.",
        "C(10,3) = 120 counts every triple. 10 counts only the three-even triples, and 50 only the one-even-two-odds triples - the answer needs both cases."))

    out.append(q("mmx-hyb-m1-q09",
        "The average of 5 consecutive integers is 12. What is the product of the smallest and largest?",
        140, 144, 132, 156,
        "The mean of consecutive integers is the middle one.",
        "The middle is 12, so the numbers run 10 to 14. The product of the extremes is 10 x 14 = 140.",
        "Extremes are mean ± 2 for five terms.",
        "144 is 12 x 12, squaring the middle. 132 uses 11 x 12."))

    out.append(q("mmx-hyb-m1-q10",
        "A two-digit number equals 3 times the sum of its digits. The number is:",
        27, 36, 45, 18,
        "Write the number as 10a + b and impose the condition, then check which solutions are genuinely two-digit.",
        "10a + b = 3(a + b) gives 7a = 2b. Since a and b are digits, a = 2 and b = 7 is the only solution, so the number is 27. Check: 27 = 3 x 9.",
        "Match the coefficient of a to the remaining factor: 7a = 2b forces a = 2.",
        "36 satisfies 36 = 4 x 9, which is the wrong multiplier. 45 = 5 x 9. 18 = 2 x 9. Only 27 triples its digit sum."))

    out.append(q("mmx-hyb-m1-q11",
        "If the product of two positive integers is 60 and their sum is 19, what is the difference of their squares?",
        209, 161, 121, 341,
        "Difference of squares factorises as (a + b)(a - b), so the sum is already half the answer.",
        "The pair with product 60 and sum 19 is 15 and 4. Then a^2 - b^2 = (a + b)(a - b) = 19 x 11 = 209. Check directly: 225 - 16 = 209.",
        "Once you know the sum is 19, you only need the difference 11 - no need to square anything.",
        "161 uses 19 x 9, taking the digit difference instead of the number difference. 121 forgets the factor of 19 entirely."))

    out.append(q("mmx-hyb-m1-q12",
        "The sum of a two-digit number and the number formed by reversing its digits is 121. The difference of the two numbers is 27. The original number is:",
        74, 47, 83, 63,
        "Set up both conditions in terms of the tens digit a and units digit b.",
        "Sum: 11(a + b) = 121 gives a + b = 11. Difference: 9(a - b) = 27 gives a - b = 3. So a = 7 and b = 4, and the original number is 74.",
        "The digit sum is 11 and the digit difference is 3 - read them off almost immediately.",
        "47 is the reversed number. 83 has digit sum 11 but digit difference 5."))

    out.append(q("mmx-hyb-m1-q13",
        "How many integers between 1 and 300 are divisible by 3 or 5 but not by 15?",
        120, 140, 160, 100,
        "Use inclusion-exclusion, then remove the ones counted by both.",
        "Multiples of 3: 100. Multiples of 5: 60. Multiples of 15: 20. Divisible by 3 or 5: 100 + 60 - 20 = 140. Those not divisible by 15: 140 - 20 = 120.",
        "Two-step inclusion-exclusion: combine the sets, then strip the intersection.",
        "140 stops after inclusion-exclusion and forgets to strip the multiples of 15. 160 adds the intersection a second time instead of a first."))

    out.append(q("mmx-hyb-m1-q14",
        "A bag has 4 red and 6 black balls. Two are drawn without replacement. What is the probability that at least one is red?",
        "2/3", "4/15", "2/5", "8/15",
        "Use the complement: both black.",
        "P(both black) = (6/10)(5/9) = 30/90 = 1/3, so P(at least one red) = 1 - 1/3 = 2/3.",
        "Complement of 'at least one' is 'none'.",
        "8/15 is C(4,1)C(6,1)/C(10,2), the probability of exactly one red."))

    out.append(q("mmx-hyb-m1-q15",
        "If n is the smallest positive integer such that n! is divisible by 1000, what is n?",
        15, 10, 12, 20,
        "Count the factors of 5 in n!, since factors of 2 are always more plentiful.",
        "We need at least three factors of 5. Up to 10! there are floor(10/5) = 2, and 15! contributes floor(15/5) = 3. So n = 15.",
        "Only the exponent of 5 matters; 2s are never the bottleneck.",
        "10 has only two factors of 5, so 10! is divisible by 200 but not by 1000."))

    out.append(q("mmx-hyb-m1-q16",
        "The mean of 3 numbers is 20. If the largest is 4 more than the smallest and the middle equals their average, what is the largest number?",
        22, 24, 26, 20,
        "Express all three in terms of the smallest, then use the total.",
        "Let the three be s, (2s+4)/2 = s+2, and s+4. Their sum is 3s + 6 = 60, so s = 18 and the largest is 22.",
        "Three terms in arithmetic progression have mean equal to the middle term, which is 20.",
        "24 keeps the gaps of 4 but forgets to subtract 2 from the middle term, giving a total of 66 instead of 60."))

    out.append(q("mmx-hyb-m1-q17",
        "How many distinct arrangements of the digits 1, 2, 3, 4, 5 are divisible by 4?",
        24, 12, 30, 120,
        "Divisibility by 4 depends only on the last two digits.",
        "The last two digits must be 12, 24, or 52 (the pair itself must be a multiple of 4, and 32 also works). Valid endings: 12, 24, 32, 52 - four. For each, the first three digits arrange in 3! = 6 ways, giving 24.",
        "Fix the ending, arrange the rest: 4 endings x 6.",
        "12 counts only two endings. 120 is every permutation with no restriction."))

    out.append(q("mmx-hyb-m1-q18",
        "A number when divided by 7 leaves remainder 4, and when divided by 5 leaves remainder 2. What is the least such two-digit number?",
        32, 17, 46, 11,
        "Search numbers congruent to 2 mod 5 and test the other condition.",
        "Numbers 2 more than a multiple of 5: 7, 12, 17, 22, 27, 32. Testing mod 7: 7→0, 12→5, 17→3, 22→1, 27→6, 32→4. So 32 works, and it is two-digit.",
        "Step by 5 from 2 and check the remainder mod 7 each time.",
        "17 gives 3 mod 7; 46 gives 4 mod 7 but is 2 less than 48, not the least two-digit. 11 gives 4 mod 7 but 1 mod 5."))

    out.append(q("mmx-hyb-m1-q19",
        "The sum of the digits of a two-digit number is 9, and the number obtained by reversing the digits exceeds the original by 27. The original number is:",
        36, 63, 45, 54,
        "Use the digit-difference form: reversing changes the number by 9 times the digit difference.",
        "a + b = 9 and 9(b - a) = 27, so b - a = 3. Solving with a + b = 9 gives b = 6 and a = 3, so the number is 36.",
        "Reversal changes the value by 9 x (difference of digits).",
        "63 is the reversed number: it exceeds 36 by 27, so it satisfies the reversal, not the original. 45 has digit sum 9 but reversing it gives a difference of 9, not 27."))

    out.append(q("mmx-hyb-m1-q20",
        "In how many ways can 2 cards be drawn from a deck so that both are of the same suit?",
        312, 169, 286, 78,
        "Choose a suit, then choose two cards within it.",
        "4 suits x C(13,2) = 4 x 78 = 312.",
        "For each suit C(13,2) = 78, and there are four suits.",
        "286 stops four short of 4 x 78 in a rounding slip. 169 squares 13, treating the two card choices as independent."))

    out.append(s("mmx-hyb-m1-s01",
        "How many integers from 1 to 60 are divisible by 4 but not by 8?",
        8,
        "Count multiples of 4, then remove those that are also multiples of 8.",
        "Multiples of 4 up to 60: floor(60/4) = 15. Multiples of 8 up to 60: floor(60/8) = 7. Answer 15 - 7 = 8.",
        "Strip exactly the multiples of 8 - every one of them is a multiple of 4, so no other adjustment is needed.",
        "7 answers the number of multiples of 8 itself. 15 forgets to remove them at all."))

    out.append(s("mmx-hyb-m1-s02",
        "A bag has 3 red and 7 blue balls. Two are drawn without replacement. What is the probability that both are the same colour? (Give a fraction in lowest terms.)",
        "8/15",
        "Add the two disjoint same-colour cases.",
        "Both red: C(3,2)/C(10,2) = 3/45. Both blue: C(7,2)/C(10,2) = 21/45. Total 24/45 = 8/15.",
        "Same colour = red-red plus blue-blue, never the product of the totals.",
        "2/9 uses the with-replacement product. 7/15 answers the different-colour case instead."))

    out.append(s("mmx-hyb-m1-s03",
        "The average of the first 20 natural numbers is:",
        "10.5",
        "For consecutive integers the mean is the midpoint of the extremes.",
        "(1 + 20)/2 = 10.5.",
        "For 1 to n the mean is (n + 1)/2.",
        "10 is the median of 1 to 19, and 11 assumes 21 terms."))

    out.append(s("mmx-hyb-m1-s04",
        "How many 2-digit numbers have digits whose sum is 10?",
        9,
        "List the digit pairs (a, b) with a from 1 to 9 and b from 0 to 9 that add to 10.",
        "The valid pairs are 19, 28, 37, 46, 55, 64, 73, 82, 91 - nine numbers.",
        "For tens digit a from 1 to 9 the units digit is forced, and a = 0 is excluded because it would not be a two-digit number.",
        "10 forgets that the pair (0, 10) is impossible since 10 is not a digit."))

    out.append(s("mmx-hyb-m1-s05",
        "How many 5-card hands from a standard 52-card deck contain all four suits?",
        685464,
        "The suit pattern must be 2-1-1-1: one suit contributes two cards and the other three contribute one each.",
        "Choose the doubled suit in 4 ways, its two cards in C(13,2) = 78 ways, and one card from each of the other three suits in 13^3 = 2197 ways. Total 4 x 78 x 2197 = 685,464.",
        "Fix the pattern first, then multiply the independent choices.",
        "2,598,960 is C(52,5), every hand with no suit restriction at all."))

    return out
