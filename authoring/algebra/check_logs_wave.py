"""Exact and numeric checks for unpublished logs/surds drafts, not approval."""
import json,math
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('logs-wave-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']]
assert ans('logs-wave-01')=='2^(17/4)'
for x in (16,2**.25): assert abs(math.log2(math.log2(x))*math.log(math.log2(x),4)-2)<1e-10
for x in (math.log(5+math.sqrt(21),4),math.log(5-math.sqrt(21),4)): assert abs(4**x+4**(1-x)-10)<1e-9
assert ans('logs-wave-02')=='1'
assert sum((n.bit_length()-1)%2==0 for n in range(1,101))==58 and ans('logs-wave-03')=='58'
assert 2**2+2**4==20 and 2**(2+4)==64 and ans('logs-wave-04')=='20'
sol=[n for n in range(2,101) if any(n**k==100 for k in range(1,8))]
assert sol==[10,100] and ans('logs-wave-05')=='2'
assert [x for x in range(-10,11) if 2**(2*abs(x))-5*2**abs(x)+4==0]==[-2,0,2] and ans('logs-wave-06')=='8'
for t in (2-math.sqrt(3),2+math.sqrt(3)):assert abs(math.sqrt(t)+math.sqrt(4-t)-math.sqrt(6))<1e-12
assert ans('logs-wave-07')=='16'
roots=[(5-math.sqrt(17))/2,(5+math.sqrt(17))/2]
assert all(x+1>0 and abs((x*x-4*x+3)-(x+1))<1e-10 for x in roots) and abs(sum(roots)-5)<1e-10 and ans('logs-wave-08')=='5'
x=(math.sqrt(73)-5)/4
assert abs(math.sqrt(x+1)+math.sqrt(2*x+3)-math.sqrt(3*x+10))<1e-12 and ans('logs-wave-09')=='(√73 − 5)/4'
assert [x for x in range(-3,8) if math.sqrt(x+3)+math.sqrt(7-x)>=4-1e-12]==list(range(-2,7)) and ans('logs-wave-10')=='9'
assert sum((pow(2,2*n,13)+pow(3,2*n,13))%13==0 for n in range(1,61))==30 and ans('logs-wave-11')=='30'
assert sum(pow(2,n,7)==(-1)**n%7 for n in range(1,1001))==166 and q['logs-wave-12']['answerText']=='166'
assert sum(1 for k in range(1,21) if 1<k<8)==6 and ans('logs-wave-13')=='6'
x=12-4*math.sqrt(5)
assert 0<x<4 and abs(math.log(x/(8-x),2)+math.log(2*x/(8-2*x),2)-1)<1e-10 and ans('logs-wave-14')=='12 − 4√5'
for x in (-3,1):assert 3**abs(x-1)==9**(abs(x)-1)
assert ans('logs-wave-15')=='−2'
a=math.log(36,2);b=math.log(36,3)
assert abs((a-2)*(b-2)-4)<1e-10 and ans('logs-wave-16')=='4'
assert 6==2+3+1 and ans('logs-wave-17')=='1'
assert [n for n in range(1,1001) if n&(n-1)==0 and (n.bit_length()-1)%2==0]==[1,4,16,64,256] and q['logs-wave-18']['answerText']=='5'
assert sum(any(n<=2**k<n+3 for k in range(11)) for n in range(1,1001))==25 and ans('logs-wave-19')=='25'
assert [10**a for a in range(1,4) if a%3]!=[1000] and [10**a for a in range(1,4) if a%3]==[10,100] and ans('logs-wave-20')=='2'
from math import isqrt
div=[d for d in range(1,46) if 2025%d==0 and d<2025//d]
assert len(div)==7 and all(isqrt(((2025//d-d)//2)**2+2025)-(2025//d-d)//2==d for d in div) and q['logs-wave-21']['answerText']=='7'
disc=math.sqrt(9+4*math.sqrt(10));roots=[(5-disc)/2,(5+disc)/2]
assert all(abs(math.log2(x*x-5*x+7)+math.log2(x*x-5*x+1))<1e-10 for x in roots)
assert abs(sum(x*x for x in roots)-(17+2*math.sqrt(10)))<1e-10 and ans('logs-wave-22')=='17 + 2√10'
A={2**i*3**j for i in range(9) for j in range(9-i)}
assert len(A)==45 and sum(isqrt(a)**2==a for a in A)==15 and q['logs-wave-23']['answerText']=='15'
assert [(m,n,k) for m in range(1,12) for n in range(1,12) for k in range(1,12) if 2**m-2**n==96 and 3**n-3**k==216]==[(7,5,3)] and q['logs-wave-24']['answerText']=='15'
print('Twenty-four logs/surds candidates screened; novelty and quality review remain open.')
