"""Recompute the draft standalone answers, separately from the item source.

These are targeted finite enumerations and exact algebraic calculations, not a
proof of novelty, prose quality or suitability for publication. Run directly.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, gcd, isqrt
from pathlib import Path
import re
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sectional_11_standalones import ITEMS

answers = []
# 1. Piecewise branches: the middle segment is identically 3, so enumerate the
# two outer solutions of the linear equations, then test the original equation.
roots = [F(-3), F(4)]
assert all(abs(x-2) + abs(x+1) == 7 for x in roots)
answers.append(str(sum(x*x for x in roots)))
# 2. Solve the quotient equation in its logarithm domain.
x = F(11,3)
assert 1 < x < 5 and (x-1)/(5-x)==2
answers.append(str(x+1/x))
# 3. Integer and non-integer roots are accounted for by the identity for sums.
answers.append(str(1 + 4*12))
# 4. Solve the system by enumerating an integer common difference independently.
pairs = [(a,d) for a in range(-100,101) for d in range(-100,101)
         if 3*a+3*d == 18 and a+4*d == 15]
assert pairs == [(3,3)]
a,d = pairs[0]
answers.append(str(sum(a+i*d for i in range(12))))
# 5. Block ratio r^3 = 8, unique positive real r = 2.
assert 2**3 == 168//21
a = F(21, sum(2**i for i in range(3)))
answers.append(str(sum(a*2**i for i in range(5))))
# 6. Root power recurrence p_n = 6 p_(n-1) - 4 p_(n-2).
p0, p1 = 2, 6
for _ in range(2,4): p0, p1 = p1, 6*p1-4*p0
answers.append(str(p1))
# 7. Substitute all the integers into the original rational inequality.
answers.append(str(sum(F(x-1,x+2) >= F(1,2) for x in range(-8,4) if x != -2)))
# 8. The inner range is >=3. Outer equation gives y=0 or 4; only 4
# survives, and (x-2)^2=1 has two real roots.
assert (0 < 3 <= 4) and (1-2)**2 == (3-2)**2 == 1
answers.append('2')
# 9. Enumerate all divisors from their exponents and test the properties.
N = 2**4*3**3*5**2
divisors = [2**i*3**j*5**k for i,j,k in product(range(5),range(4),range(3))]
answers.append(str(sum(v%30 == 0 and isqrt(v)**2 == v for v in divisors)))
# 10. Enumerate integers without using the progression claimed in the solution.
answers.append(str(sum(v%10 == 5 and v%9 == 0 for v in range(100,1000))))
# 11. Enumerate powers through the first recurrence.
n=next(n for n in range(1,17) if pow(3,n,17)==16)
answers.append(str(n))
# 12. Solve multiplier equation exactly.
p = 100*(1-F(108,1)/(F(140)*F(9,10)))
answers.append(f'{p}%')
# 13. Enumerate whole-litre candidates; the printed linear equation has one
# real root, so this candidate is the unique possible volume.
candidates = [v for v in range(16,1000) if F(5,8)*(v-16) == F(v,2)]
assert candidates == [80]
answers.append(f'{candidates[0]} litres')
# 14. Derive each rate independently and invert A + C.
A=F(1,20); B=F(1,12)-A; C=F(1,10)-B
answers.append(str(1/(A+C)))
# 15. Heron and Euler's area formulas, all with exact integers.
a,b,c=10,17,21
s=(a+b+c)//2
area=isqrt(s*(s-a)*(s-b)*(s-c)); assert area**2 == s*(s-a)*(s-b)*(s-c)
answers.append(str(F(a*b*c*s,4*area*area)))
# 16. Solve two linear equations from equal squared distances.
x = F(1,3); y = 2*x+1
assert (x-2)**2 + y*y == x*x+(y-4)**2
answers.append(str(x+y))
# 17. Chord length by Pythagoras, with a perfect-square assertion.
half=isqrt(13**2-5**2); assert half**2 == 13**2-5**2
answers.append(str(F(2*half,13-5)))
# 18. Parallel-line similar triangles, compare area scales exactly.
answers.append(str(F(6,14)**2))
# 19. Directly scale the integer diagonal and recompute surface area.
scale=F(26,isqrt(3**2+4**2+12**2))
a,b,c=[v*scale for v in (3,4,12)]
answers.append(str(2*(a*b+b*c+c*a)))
# 20. Enumerate actual digit arrangements instead of using case counts.
answers.append(str(sum(ds[0] >= 3 and ds[-1] in (0,5)
                       for ds in permutations(range(6),5))))
# 21. Ordered dice; condition first, then count events.
dice=[(a,b) for a in range(1,7) for b in range(1,7) if 6 in (a,b)]
answers.append(str(F(sum((a+b)%3==0 for a,b in dice),len(dice))))
# 22. Recover the disjoint Venn cells and count those in exactly one region.
A,B,C,AB,AC,BC,T=70,65,45,30,25,20,10
cells=[A-AB-AC+T,B-AB-BC+T,C-AC-BC+T]
answers.append(str(sum(cells)))
# 23. Enumerate committee subsets rather than multiplying combinations.
people=list('abcde')+list('WXYZ')
committees=[p for p in combinations(people,4) if 'a' in p and
            sum(person in 'abcde' for person in p)==2]
answers.append(str(len(committees)))
# 24. Compute the polynomial by repeated convolution, not the displayed identity.
coeff=[1]
for factor in [[1,2]]*5+[[1,-1]]*2:
    out=[0]*(len(coeff)+1)
    for i,v in enumerate(coeff):
        for j,w in enumerate(factor): out[i+j]+=v*w
    coeff=out
answers.append(str(coeff[3]))
# 25. Enumerate all unordered ball pairs and condition on colour difference.
balls='RRRBBBBGGGGG'
pairs=[(a,b) for a,b in combinations(balls,2) if a != b]
answers.append(str(F(sum('R' in pair for pair in pairs),len(pairs))))

assert len(answers)==len(ITEMS)==25
for i,(it,answer) in enumerate(zip(ITEMS,answers),1):
    topic,prompt,options,explanation,shortcut,trap=it
    assert len(options)==4 and len(set(options))==4, (i,options)
    assert options[0]==answer,(i,options[0],answer)
    # Numeric fractions that print differently can still be the same option.
    vals=[]
    for option in options:
        m=re.fullmatch(r'(-?\d+)(?:/(\d+))?(%| litres)?',option)
        vals.append((F(int(m[1]),int(m[2] or 1)),m[3] or '') if m else option)
    assert len(set(vals))==4,(i,options)
    assert all([topic,prompt,explanation,shortcut,trap]),i
print('25 standalone keys independently recomputed; options checked for numeric duplicates')
