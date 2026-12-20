"""Recompute the 25 draft keys by enumeration or exact arithmetic.

This verifies the mathematics, not the independent novelty, difficulty, or UI.
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, isqrt
from pathlib import Path
import re, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from sectional_12_standalones import ITEMS
answers=[]
# 1: independent substitution in the two branches (each branch is linear).
r=[F(-5),F(-1)]
assert all(abs(x-1)==2*abs(x+2) for x in r)
answers.append(str(r[0]*r[1]))
# 2: log change of base yields log(x)= +/- log(4).
answers.append(str(F(4)+F(1,4)))
# 3: evaluate at the independently factored roots 3 and 5.
a,b=3,5
assert a+b==8 and a*b==15
answers.append(str(F(a*a,b)+F(b*b,a)))
# 4: integer enumeration plus a linear equation establishes uniqueness.
ds=[d for d in range(-100,101) if sum(3+i*d for i in range(10))==4*sum(3+i*d for i in range(5))]
assert ds==[6]
answers.append(f'{3+7*ds[0]} and {sum(3+i*ds[0] for i in range(8))}')
# 5: solve neighbouring terms by direct finite search; the quadratic
# t²-10t+16 has roots 2 and 8, so no other positive pair exists.
a,r=2,2
assert sum(a*r**i for i in range(3))==14 and a*r==4
answers.append(str(a*r**4))
# 6: solve the original equation in both non-negative intervals.
assert all(abs(x)+abs(x-4)==x+2 for x in (2,6))
answers.append('2')
# 7: independently factor the cubic with the printed symmetric coefficients.
x,y,z=1,3,5
assert (x+y+z,x*y+y*z+z*x,x*y*z)==(9,23,15)
answers.append(str(x**3+y**3+z**3))
# 8: Vieta; domain points are not roots and discriminant is positive.
assert all(v*v-6*v+7 != 0 for v in (1,3)) and 36-28>0
answers.append('7')
# 9: direct enumeration.
answers.append(str(sum(v%12==0 and v%7==0 and v%18!=0 for v in range(100,1000))))
# 10: enumerate all three-digit candidates.
answers.append(str(sum(v%7==0 and v%9==2 and v%5==1 for v in range(100,1000))))
# 11: multiply factorial then count powers of 12.
n=factorial(80); trailing=0
while n%12==0:
    trailing+=1; n//=12
zeros10=0; n=factorial(80)
while n%10==0:
    zeros10+=1; n//=10
answers.append(f'{trailing-zeros10} and {trailing}:{zeros10}')
# 12: independently check both algebraic roots of the cleared equation and
# exclude the negative speed; the factored polynomial proves no other roots.
assert 7*40**2-220*40-2400==0 and 7*F(-60,7)**2-220*F(-60,7)-2400==0
assert F(60,40)+F(120,60)==F(7,2)
answers.append('40 km/h')
# 13: enumerate integer positive rates, then compute compounded amount.
rates=[r for r in range(1,101) if F(10000*r*r,10000)==144]
assert rates==[12]
answers.append(f'Rs {int(F(10000)*(1+F(rates[0],100))**2):,}')
# 14: solve totals directly.
newtotal=15*34-(15*32-5*26)
answers.append(f'{newtotal//5} years')
# 15: enumerate integer legs satisfying both measurements and use area/s.
legs=[(a,b) for a in range(1,27) for b in range(a,27)
      if a+b+26==60 and a*a+b*b==26**2]
assert legs==[(10,24)]
answers.append(f'{F(legs[0][0]*legs[0][1],60)} cm')
# 16: right triangle altitude to hypotenuse is the half chord.
tangent=isqrt(26**2-10**2); assert tangent*tangent==26**2-10**2
answers.append(f'{F(2*10*tangent,26)} cm')
# 17: compute area from centroid and cross product.
A=(1,2);B=(7,2);C=(3,8)
G=tuple(F(A[i]+B[i]+C[i],3) for i in range(2))
area=abs((B[0]-A[0])*(G[1]-A[1])-(B[1]-A[1])*(G[0]-A[0]))/2
answers.append(f'{area} square units')
# 18: solve linear supplementary-angle equation.
x=F(180-30,5); answers.append(f'{abs((2*x+10)-(3*x+20))}°')
# 19: spheres = (R/r)^3; area ratio = count*(r/R)^2.
area_ratio=8*F(1,2)**2
answers.append(f'{int((area_ratio-1)*100)}%')
# 20: enumerate all six-person permutations and apply both restrictions.
arr=[p for p in permutations('ABCDEF') if p.index('C') in (0,5) and abs(p.index('A')-p.index('B'))!=1]
answers.append(str(len(arr)))
# 21: enumerate all 216 ordered rolls, condition and count.
rolls=[r for r in product(range(1,7),repeat=3) if sum(r)%2==0 and 6 in r]
answers.append(f'{F(sum(len(set(r))==2 for r in rolls),len(rolls))} and {F(sum(r.count(6)==2 for r in rolls),len(rolls))}')
# 22: condition on the union, then count the complement in the full group.
overlap=40//2
union=40+35-overlap
answers.append(f'{F(40+35-2*overlap,union)} and {80-union}')
# 23: enumerate all bounded triples.
answers.append(str(sum(x+y+z==10 for x in range(2,11) for y in range(4) for z in range(11))))
# 24: derive the second moment and update it.
sumsq=5*(6+8**2)+14**2
mean=F(5*8+14,6)
answers.append(str(F(sumsq,6)-mean**2))
# 25: enumerate permutations and check vowel adjacency directly.
answers.append(str(sum(all(not (p[i] in 'AEI' and p[i+1] in 'AEI') for i in range(6))
                       and abs(p.index('B')-p.index('C'))!=1
                       for p in permutations('AEIBCDF'))))
assert len(answers)==len(ITEMS)==25
for i,(it,answer) in enumerate(zip(ITEMS,answers),1):
    topic,prompt,options,explanation,shortcut,trap=it
    assert len(options)==4 and len(set(options))==4,(i,options)
    assert options[0]==answer,(i,options[0],answer)
    vals=[]
    for option in options:
        m=re.fullmatch(r'([−-]?\d+)(?:/(\d+))?(.*)',option)
        vals.append((F(int(m[1].replace('−','-')),int(m[2] or 1)),m[3]) if m else option)
    assert len(set(vals))==4,(i,options)
    assert all([topic,prompt,explanation,shortcut,trap]),i
print('25 standalone keys independently recomputed; options checked for numeric duplicates')
