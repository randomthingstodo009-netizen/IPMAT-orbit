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
