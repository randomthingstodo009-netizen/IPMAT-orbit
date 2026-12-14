"""Verify QA sectionals 11–12 against shipped keys and drawn caselet tables.

Standalone computations are in the two independent draft verifiers. This
also checks that the built bank retains their questions, options and keys, and
recomputes the ten caselet answers from the actual figure shown to candidates.
"""
import json
import re
import runpy
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT/'tools/indore_mocks/drafts'
sys.path.insert(0, str(DRAFT))
for name in ('verify_sectional_11_standalones.py','verify_sectional_12_standalones.py',
             'verify_caselets_11_12.py'):
    runpy.run_path(str(DRAFT/name), run_name='__main__')
from sectional_11_standalones import ITEMS as Q11
from sectional_12_standalones import ITEMS as Q12
raw=(ROOT/'src/mock-data.js').read_text(encoding='utf-8')
prefix='window.ORBIT_MOCK_DATA = '
assert raw.startswith(prefix)
data=json.loads(raw[len(prefix):].rstrip().rstrip(';'))
bank=data['bank']

def numeric(s):
    s=s.replace(',','').replace('Rs ','').replace(' litres/minute','').replace(' litres','').replace('%','').strip()
    return F(s)

def check_options(qid, val):
    q=bank[qid]
    matches=[i for i,o in enumerate(q['options']) if numeric(o)==val]
    assert matches == [q['answer']],(qid,val,q['options'],q['answer'],matches)

for n,items in ((11,Q11),(12,Q12)):
    for i,(_,prompt,options,explanation,shortcut,trap) in enumerate(items,1):
        q=bank[f'sec-qa-m{n}-q{i:02d}']
        assert (q['prompt'],q['explanation'],q['shortcut'],q['trap'])==(prompt,explanation,shortcut,trap),q['id']
        assert sorted(q['options'])==sorted(options) and q['options'][q['answer']]==options[0],q['id']
    figs=[bank[f'sec-qa-m{n}-q{i:02d}']['figures'] for i in range(26,31)]
    assert all(f['kind']=='data-table' and f['spec']['columns']==figs[0]['spec']['columns']
               and f['spec']['rows']==figs[0]['spec']['rows'] for f in figs)
    rows=figs[0]['spec']['rows']
    vals=[[int(x.replace(',','')) for x in row[1:]] for row in rows]
    if n==11:
        assert figs[0]['spec']['columns']==['Campus','Students','Bursary (%)','Listed fee (Rs)']
        receipts=[students*fee*(1-F(pct,200)) for students,pct,fee in vals]
        expected=[receipts[1], sum(receipts)/sum(v[0] for v in vals),receipts[4]/receipts[2],
                  receipts[0]/(vals[3][0]*(1-F(vals[3][1],200))),
                  F(vals[2][1])+F(100000, vals[2][2]//2*vals[2][0])*100]
    else:
        assert figs[0]['spec']['columns']==['Pump','Gross flow (litres/minute)','Running time (hours)','Loss (%)']
        gross=[flow*60*hours for flow,hours,pct in vals]
        delivered=[g*(1-F(row[2],100)) for g,row in zip(gross,vals)]
        expected=[sum(delivered),delivered[2]/sum(delivered),gross[1]*F(5,100),
                  delivered[2]/(vals[3][1]*60*(1-F(vals[3][2],100))),gross[3]-gross[4]]
        assert delivered[3]==delivered[4] and len(set(delivered))==4
    for i,value in enumerate(expected,26): check_options(f'sec-qa-m{n}-q{i:02d}',value)
    s=next(x for stream in data['practice'] for group in stream.get('groups',[])
           for x in group.get('items',[]) if x.get('id')==f'sec-qa-mock-{n:02d}')
    assert s['durationMin']==40 and s['correct']==4 and s['negative']==1
    assert s['sections'][0]['questionIds']==[f'sec-qa-m{n}-q{i:02d}' for i in range(1,31)]
print('All 60 keys match independently checked drafts and the actual drawn caselets; both sets use +4/−1 and 40 minutes')
