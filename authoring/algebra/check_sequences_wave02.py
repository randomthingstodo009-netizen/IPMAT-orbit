"""Computational screens for unpublished Sequence 02 drafts, not certification."""
import json
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('sequences-wave02-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']] if x['qtype']=='mcq' else x['answerText']
common=[x for x in range(1,500) if x>=7 and (x-7)%5==0 and x>=9 and (x-9)%7==0]
assert len(common)==14 and common[0]==37 and common[-1]==492 and str(sum(common))==ans('sequences-wave02-01')
S=sum(F(k,2**k) for k in range(1,7))
assert S==F(15,8) and S+F(7,128)>S and ans('sequences-wave02-02')=='7'
terms=list(range(1,20,2));assert sum(terms)==100 and sum(x*x for x in terms)==1330 and sum(terms[::2])==45 and ans('sequences-wave02-03')=='45'
p=F(1);threshold=[]
for k in range(1,15):
 p*=F(k*(k+3),(k+1)*(k+2))
 if p<F(2,5):threshold.append(k)
assert min(threshold)==10 and ans('sequences-wave02-04')=='10'
assert sum(n*((n+1)//3-n//3) for n in range(1,101))==1650 and ans('sequences-wave02-05')=='1650'
assert sum((-1)**k*k*(k+1) for k in range(1,41))==840 and ans('sequences-wave02-06')=='840'
assert sum((n*n+3)%7==0 for n in range(1,101))==29 and ans('sequences-wave02-07')=='29'
print('Seven Sequence 02 draft keys screened; novelty, quality and live-bank comparisons remain open.')
from math import factorial
assert ans('sequences-wave02-08')=='216' and F(1,3)+F(1,6)+F(1,12)==F(7,12)
assert [n for n in range(1,100) if sum((k+1)//2 for k in range(1,n+1))==420]==[40] and ans('sequences-wave02-09')=='40'
def prime(n):return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
ds=[d for d in range(1,11) if prime(11-d) and prime(11+d)]
assert ds==[6,8] and int(ans('sequences-wave02-10'))==sum(ds)
assert sum(sum(factorial(k) for k in range(1,n+1))%10==3 for n in range(1,101))==98 and ans('sequences-wave02-11')=='98'
assert [n for n in range(1,101) if (n*(3*n+1)//2)%(n+2)==0]==[3,8] and ans('sequences-wave02-12')=='2'
print('Twelve Sequence 02 draft keys screened; qualitative review remains open.')
assert sum(sum(3+4*i for i in range(k)) for k in range(1,11))==825 and ans('sequences-wave02-13')=='825'
assert [n for n in range(1,20) if sum((-2)**k for k in range(n))>1000][0]==13 and ans('sequences-wave02-14')=='13'
assert [n for n in range(1,20) if sum(3*k*(k+1) for k in range(1,n+1))==504]==[7] and ans('sequences-wave02-15')=='7'
assert [n for n in range(1,25) if (n*(n+1)//2)//2+1==19]==[8] and ans('sequences-wave02-16')=='8'
print('Sixteen Sequence 02 draft keys screened; qualitative review remains open.')
assert sum(2**((n-1).bit_length()) for n in range(1,101))==7339 and ans('sequences-wave02-17')=='7339'
r=F(1,2);h=64
assert h*(1+2*r)==128 and h*(1+2*r+2*r*r)==160 and h*(1+2*r+2*r*r+2*r**3)==176 and ans('sequences-wave02-18')=='176 m'
assert sum((7*n+4)%11 for n in range(1,101))==495 and ans('sequences-wave02-19')=='495'
powers=[2**n for n in range(1,10) if 2**n>=7 and (2**n-7)%5==0]
assert powers==[32,512] and ans('sequences-wave02-20')=='544'
print('Twenty Sequence 02 draft keys screened; qualitative review remains open.')
triples=[(a,b,42-a-b) for a in range(1,42) for b in range(1,42-a) if len({a,b,42-a-b})==3 and b*b==a*(42-a-b)]
assert triples==[(2,8,32),(6,12,24),(24,12,6),(32,8,2)] and ans('sequences-wave02-21')=='4'
a=F(0)
for _ in range(5):a=(3*a+2)/(a+2)
assert (a-2)/(a+1)==F(-1,512) and ans('sequences-wave02-22')=='−1/512'
assert [n for n in range(1,100) if 3*n*(3*n+5)==6*n*(n+5)]==[5] and ans('sequences-wave02-23')=='50'
assert [(a,b) for a in range(1,10) for b in range(1,10) if 10*a+b==9*(a+b)]==[(8,1)] and ans('sequences-wave02-24')=='81'
assert sum(n*n%12==0 and n*n%75==0 for n in range(1,101))==3 and ans('sequences-wave02-25')=='3'
print('Twenty-five Sequence 02 draft keys screened; qualitative review remains open.')
assert (2-2*(2**.5))*(2+2*(2**.5)) < -3.999999 and ans('sequences-wave02-26')=='−4'
assert F(1,2-F(1,3))==F(3,5) and (F(2,3)**2)*F(1,3)==F(4,27) and ans('sequences-wave02-27')=='4/27'
print('Twenty-seven Sequence 02 draft keys screened; qualitative review remains open.')
