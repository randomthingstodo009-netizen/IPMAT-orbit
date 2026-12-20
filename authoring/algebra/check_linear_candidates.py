"""Independent calculations for fifteen unpublished linear-equation candidates.

This is a key check, not a complete review or a certificate of novelty/difficulty.
"""
import json
from fractions import Fraction
from pathlib import Path

items = json.loads(Path(__file__).with_name('linear-candidates.json').read_text())['items']

# Enumerate within proven bounds; for the real-variable questions, use separate
# exact rational algebra/case calculations instead of the printed explanation.
tests = [
    len([(x, y, z) for x in range(1, 25) for y in range(1, 25)
         for z in [x+y] if 5*x+7*y+4*z == 221 and x != y]),
    len([(x, y) for x in range(-12, 13) for y in range(-12, 13)
         if 5*x+3*y == 31 and abs(x)+abs(y) <= 12]),
    len([(x, y, z) for x in range(1, 31) for y in range(1, 31)
         for z in range(1, 31) if x+y+z == 30 and x+2*y+3*z == 68 and x < y < z]),
    '3 and 5',
    len([(x, y) for x in range(1, 48) for y in range(1, 31)
         if 7*x+11*y == 330 and (x+y) % 2 == 0]),
    len({x+y for x in range(1, 26) for y in range(1, 16) if 3*x+5*y == 77}),
    sum(2*n+7-(4 if n % 3 == 0 else 0) < 3*n-5 for n in range(1, 21)),
    len({Fraction(7-5, 2), Fraction(7+5, 2)}),
    str(Fraction(101+106, 7)),
    len([(x, y) for x in range(1, 26) for y in range(1, 15)
         if 4*x+7*y == 100 and x > y]),
    len({8*x+5*(20-x) for x in range(1,20) if (8*x+5*(20-x))%7 == 0}),
    (12//3)+1,
    sum((1010*a+101*b)%36 == 0 for a in range(1,10) for b in range(10)),
    (17-5)//(5-1)*6+5,
    (2*15-6)//3,
]
assert len(items) == len(tests) == 15
for item, expected in zip(items, tests):
    if item.get('qtype') == 'sa':
        actual = item['answerText']
    else:
        options, answer = item['options'], item['answer']
        assert len(options) == len(set(options)) == 4, item['id']
        actual = options[answer]
    assert actual == str(expected), (item['id'], actual, expected)

# Cross-check consistency of candidate 09's example and q04's limiting cases.
a, b, c = Fraction(51, 14), 10, Fraction(223, 14)
assert 2*a+3*b+4*c == 101 and 5*a+4*b+3*c == 106 and min(a,b,c) > 0
for k, x, y in [(3, 5, 0), (5, 0, 5)]:
    assert x+y == 5 and (k-1)*x+2*y == 10 and 3*x+(k-2)*y == 15
print('15 draft keys and consistency examples checked; no difficulty or novelty claim.')
