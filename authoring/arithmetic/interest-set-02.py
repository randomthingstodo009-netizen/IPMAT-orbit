"""Original second SI/CI practice set."""
import json
from pathlib import Path
mcq = [('Two deposits have equal maturity amounts. The first earns 10% simple interest per annum for three years, and the second earns 10% '
  'compound interest per annum for two years, compounded annually. What is the ratio of the first initial principal to the second?',
  ['11:13', '121:130', '130:121', '13:11'],
  1,
  'If principals are P and Q, equal maturities give 1.30P = 1.21Q. Hence P:Q = 1.21:1.30 = 121:130.'),
 ('A savings account pays 8% simple interest per annum on the first ₹10,000 of principal and 12% per annum on any principal above ₹10,000. '
  'If the interest after one year is ₹2,000, what was the principal?',
  ['₹15,000', '₹18,000', '₹20,000', '₹25,000'],
  2,
  'The first ₹10,000 earns ₹800. The excess must earn ₹1,200 at 12%, so it is ₹10,000. Total principal is ₹20,000.'),
 ('A loan charges 10% compound interest annually. It is repaid in two equal instalments of ₹12,100, paid at the ends of years one and two. '
  "Each instalment is applied to the balance after that year's interest. What was the original loan?",
  ['₹20,000', '₹21,000', '₹22,000', '₹24,200'],
  1,
  'Immediately before the second payment the balance is ₹12,100, so immediately after the first it was 12100/1.1 = ₹11,000. Before the '
  'first payment it was 11000 + 12100 = ₹23,100. The original loan was 23100/1.1 = ₹21,000.'),
 ('A worker earns a fixed daily wage for each of 12 days and spends 20% of the total wages. The remainder is invested for two years at 10% '
  'compound interest per annum, compounded annually. If that investment earns ₹2,016 interest, what is the daily wage?',
  ['₹800', '₹900', '₹1,000', '₹1,200'],
  2,
  'Two-year interest is 21% of the invested sum, so the sum is 2016/0.21 = ₹9,600. This is 80% of total wages; wages are ₹12,000. The '
  'daily wage is 12000/12 = ₹1,000.'),
 ('₹10,000 earns 10% compound interest during year one and 20% compound interest during year two. How much more interest is earned than if '
  'both yearly rates were applied as simple interest to the original principal?',
  ['₹100', '₹200', '₹300', '₹320'],
  1,
  'Compounding gives 10000(1.1 × 1.2 − 1) = ₹3,200. Applying both yearly rates to the original principal gives 10000(0.10 + 0.20) = '
  '₹3,000. The excess is ₹200.'),
 ('A trader finances the full cost of some goods with a loan at 12% simple interest per annum for eight months. The repayment at maturity '
  'is ₹10,800. She sells the goods for ₹12,000 and pays ₹200 in other expenses. What is her net profit as a percentage of the original '
  'cost of the goods?',
  ['8%', '10%', '12%', '15%'],
  1,
  "Eight months' interest is 12% × 8/12 = 8% of principal. Thus the original loan and cost are 10800/1.08 = ₹10,000. Net profit is 12000 − "
  '10800 − 200 = ₹1,000, or 10% of cost.'),
 ("A deposit earns 20% interest each year, compounded annually. At every year-end, tax equal to 10% of that year's interest is deducted "
  'immediately and the remainder is reinvested. What total interest net of these taxes accumulates on ₹10,000 in two years?',
  ['₹3,600', '₹3,924', '₹4,000', '₹4,400'],
  1,
  'The account retains 90% of each 20% interest credit, so its annual multiplier is 1.18. Its value after two years is 10000 × 1.18² = '
  '₹13,924, an increase of ₹3,924.'),
 ('₹25,000 is split 3:2 between deposits paying 8% and 12% simple interest per annum. Both run for one year. A fee equal to 5% of their '
  'combined interest is paid. What is the interest left after the fee?',
  ['₹2,160', '₹2,280', '₹2,300', '₹2,400'],
  1,
  'The deposits are ₹15,000 and ₹10,000; their interest is 1200 + 1200 = ₹2,400. After a 5% interest-based fee, 0.95 × 2400 = ₹2,280 '
  'remains.'),
 ("A sum at fixed simple interest amounts to 1.24 times its principal after three years. At the end of year one, that year's interest is "
  'paid out and invested in a separate account at 10% simple interest per annum for two years. If the separate account earns ₹160 '
  'interest, what was the original principal? Assume the original principal remains unchanged.',
  ['₹8,000', '₹10,000', '₹12,000', '₹15,000'],
  1,
  'The original annual rate is 24%/3 = 8%. For original principal P, the paid-out interest is 0.08P. The second account earns 0.08P × 0.10 '
  '× 2 = 0.016P = 160, so P = ₹10,000.'),
 ('A machine bought for ₹10,000 depreciates by 10% at the end of each of two years. It is then sold for its depreciated value, and all the '
  'proceeds are invested for one year at 20% simple interest. Compared with the original machine cost, what is the net result after the '
  'investment matures?',
  ['2.8% loss', '2% loss', '2.8% gain', '8% gain'],
  0,
  'The sale proceeds are 10000 × 0.9² = ₹8,100. After one year at 20% the investment is ₹9,720. The difference from the original ₹10,000 '
  'is a ₹280 loss, or 2.8%.'),
 ('A loan of ₹12,000 charges r% simple interest per annum for the first two years and 2r% per annum for the third year, always on the '
  'original principal. Total interest over three years is ₹4,800. Find r.',
  ['8', '10', '12', '15'],
  1,
  'Total interest is 12000(2r + 2r)/100 = 4800. Thus 480r = 4800 and r = 10.'),
 ('A principal invested at simple interest becomes 1.4 times itself in four years. An equal principal is instead invested at the same '
  'annual rate compounded yearly for two years. What percentage of that second principal is earned as interest?',
  ['20%', '21%', '22%', '24%'],
  1,
  'Simple interest of 40% over four years implies r = 10% per year. Two-year compound interest is 1.1² − 1 = 21% of principal.'),
 ('A trader borrows the full cost C of goods at 18% simple interest per annum for six months. The goods are sold for 20% above cost, and a '
  'selling fee equal to 2% of the selling price is paid. If net profit after loan repayment and fee is ₹860, what is C?',
  ['₹8,000', '₹10,000', '₹12,000', '₹15,000'],
  1,
  'The loan repayment is 1.09C. Sale proceeds after the fee are 1.20 × 0.98C = 1.176C. Thus net profit is 0.086C = 860, so C = ₹10,000.'),
 ('₹40,000 is invested for one year. Three quarters earns 8% simple interest and the rest earns an unknown simple rate. The total interest '
  'is ₹3,600. What is the unknown annual rate?',
  ['10%', '12%', '15%', '18%'],
  1,
  'The first ₹30,000 earns ₹2,400. The remaining ₹10,000 earns ₹1,200, so its annual rate is 1200/10000 = 12%.'),
 ("An account's balance immediately after the first annual interest credit is ₹11,000; immediately after the second credit and a "
  'withdrawal of ₹1,100 it is ₹11,000 again. Assuming a fixed annual compound rate and no other transactions, what is the rate?',
  ['5%', '8%', '10%', '11%'],
  2,
  'The second-year interest must exactly replace the ₹1,100 withdrawal to return the balance to ₹11,000. Therefore r = 1100/11000 = 10%.'),
 ('An investment grows by 10% compounded annually for two years. Over the same period prices rise by 10% in the first year and 20% in the '
  "second. What happens to the investment's purchasing power?",
  ['It falls by 8 1/3%', 'It falls by 10%', 'It rises by 8 1/3%', 'It is unchanged'],
  0,
  'The nominal investment multiplier is 1.1² = 1.21; the price-index multiplier is 1.1 × 1.2 = 1.32. Real value changes by 1.21/1.32 = '
  '11/12, a decrease of 1/12 = 8 1/3%.'),
 ('₹20,000 is split between one-year simple-interest deposits paying 8% and 12% per annum. What is the least amount that must be placed at '
  '12% to obtain total interest of at least ₹2,200?',
  ['₹12,000', '₹14,000', '₹15,000', '₹16,000'],
  2,
  'If x is invested at 12%, total interest is 0.12x + 0.08(20000 − x) = 1600 + 0.04x. Requiring this to be at least 2200 gives x ≥ '
  '₹15,000.'),
 ('Two equal principals earn simple interest. The first is invested at 10% per annum for t whole years; the second is invested at 12% per '
  'annum for t − 1 years. If their interest amounts are equal and t is greater than one, find t.',
  ['4', '5', '6', '7'],
  2,
  'Equal principals and equal interest give 10t = 12(t − 1). Therefore 2t = 12 and t = 6.'),
 ('Two accounts each begin with ₹10,000. Account A credits 10% annual compound interest for two years. Account B credits 20% compound '
  "interest in year one and then loses 5% of its balance in year two. What is A's balance minus B's balance after the two years?",
  ['−₹700', '₹0', '₹700', '₹1,000'],
  2,
  'A ends with 10000 × 1.1² = ₹12,100. B ends with 10000 × 1.2 × 0.95 = ₹11,400. The difference A − B is ₹700.'),
 ("A ₹10,000 deposit earns annual compound interest at 10%. A fixed maintenance fee of ₹100 is deducted immediately after each year's "
  'interest credit. What is the balance immediately after the second fee?',
  ['₹11,790', '₹11,890', '₹11,900', '₹12,000'],
  1,
  'After year one the balance is 10000 × 1.1 − 100 = ₹10,900. After year two interest and the second fee it is 10900 × 1.1 − 100 = '
  '₹11,890.')]
sa = [('A sum invested at a fixed positive simple-interest rate becomes 3/2 of its principal after t years, and twice its principal four years '
  'later. Find t.',
  '4',
  'Let the annual rate be r as a fraction. Then rt = 1/2 and r(t + 4) = 1. Subtracting gives 4r = 1/2, so r = 1/8 and t = 4.'),
 ("A deposit earns 10% compound interest in year one. A ₹500 fee is deducted immediately after that year's interest. In year two it earns "
  '20% on the remaining balance, and the year-two interest is ₹2,100. Find the original principal in rupees.',
  '10000',
  'The year-two opening balance is 2100/0.20 = ₹10,500. Before the fee, the year-one closing balance was ₹11,000. Dividing by 1.10 gives '
  'initial principal ₹10,000.'),
 ('A sum is invested for four years at 5% simple interest per annum. At maturity the entire amount is reinvested for two years at 10% '
  'compound interest per annum, compounded annually. If the final amount is ₹14,520, what was the original sum in rupees?',
  '10000',
  'The first maturity multiplier is 1 + 4 × 0.05 = 1.20. The second is 1.10² = 1.21. Thus P × 1.20 × 1.21 = 14520 and P = ₹10,000.'),
 ('A person saves 30% of annual income and deposits all the savings for one year at 10% simple interest. At maturity the deposit is '
  '₹13,200. What was the annual income in rupees?',
  '40000',
  'The original savings were 13200/1.10 = ₹12,000. Since these are 30% of income, income is 12000/0.30 = ₹40,000.'),
 ('A sum is divided in the ratio 3:2 between one-year simple-interest deposits at 5% and 10% per annum respectively. If the total interest '
  'is ₹1,400, what is the total sum in rupees?',
  '20000',
  'The weighted annual rate is (3/5) × 5% + (2/5) × 10% = 7%. Hence the total principal is 1400/0.07 = ₹20,000.')]
assert len(mcq)==20 and len(sa)==5
ids=[f'b2-arith-int-exam02-q{i:02d}' for i in range(1,26)]
paper={'id':'b2-arith-interest-exam-02','kind':'practice','subject':'QA','area':'Arithmetic','subtopic':'SI & CI','exam':'IIM Indore level practice','title':'SI & CI | Indore Practice 02','subtitle':'25 original questions · 20 MCQs + 5 short answer · 42 minutes','note':'Original practice inspired by IIM Indore arithmetic styles, not official questions. One shared 42-minute timer. MCQ: +4, -1; short answer: +4, no negative marking.','durationMin':42,'questionCount':25,'sections':[{'key':'mcq','short':'MCQ','label':'SI & CI: multiple choice','qtype':'mcq','count':20,'durationMin':27,'questionIds':ids[:20]},{'key':'sa','short':'SA','label':'SI & CI: short answer','qtype':'sa','count':5,'durationMin':15,'questionIds':ids[20:]}]}
bank={}
for i,(prompt,options,answer,explanation) in enumerate(mcq):
 qid=ids[i];shift=(answer-i%4)%4;options=options[shift:]+options[:shift];answer=(answer-shift)%4
 bank[qid]={'id':qid,'qtype':'mcq','topic':'SI & CI','prompt':prompt,'options':options,'answer':answer,'explanation':explanation}
for i,(prompt,answer,explanation) in enumerate(sa,20):
 qid=ids[i];bank[qid]={'id':qid,'qtype':'sa','topic':'SI & CI','prompt':prompt,'answerText':answer,'explanation':explanation}
Path(__file__).with_suffix('.json').write_text(json.dumps({'version':1,'paper':paper,'bank':bank},ensure_ascii=False,indent=2)+'\n')
