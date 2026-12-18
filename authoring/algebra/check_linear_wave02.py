"""Screen the new second-Linear drafts; not a novelty or difficulty certification."""
import json
from fractions import Fraction
from pathlib import Path

q = {x['id']: x for x in json.loads(Path(__file__).with_name('linear-wave02-candidates.json').read_text())['items']}
ans = lambda ident: q[ident]['options'][q[ident]['answer']]
f = {0: 3}
for n in range(101): f[n + 1] = 2*n + 1 - f[n]
assert f[101] == 98 and ans('linear-wave02-01') == '98'
values = [100*a+10*b+c for a in range(1, 10) for b in range(10) for c in range(10)
          if len({a,b,c}) == 3 and 100*a+10*b+c == 27*(a+b+c)]
assert values == [243,486] and q['linear-wave02-02']['answerText'] == str(sum(values))
counts = []
for t in range(13):
    pairs = [(Fraction(2*t+3,3),Fraction(t-3,3)),(Fraction(2*t-3,3),Fraction(t+3,3))]
    products = {x*y for x,y in pairs if x>=0 and y>=0}
    if len(products) == 2: counts.append(t)
assert counts == list(range(3,13)) and ans('linear-wave02-03') == '10'
print('Three second-Linear draft keys screened; novelty, calibration and broader review remain open.')
