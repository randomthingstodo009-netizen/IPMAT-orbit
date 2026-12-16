"""Original Profit & Loss practice, set 02."""
import json
from pathlib import Path
mcq = [("A retailer marks each item 50% above its cost. For an integer k, the promotion is 'buy k items at marked price and get one identical "
  "item free'. What is the smallest value of k that yields at least 20% profit on each complete bundle?",
  ['3', '4', '5', '6'],
  1,
  'With cost c per item, a complete bundle costs (k + 1)c and earns 1.5kc. Requiring 1.5k ≥ 1.2(k + 1) gives 0.3k ≥ 1.2. Thus the least '
  'integer is k = 4.'),
 ('Two products have total costs in the ratio 3:2. The first earns p% profit on its cost and the second earns 2p% profit on its cost. An '
  'extra expense equals 10% of their combined cost. If net profit is 18% of combined cost, what is p?',
  ['15', '20', '25', '30'],
  1,
  'Take the costs as 3C and 2C. The gross profit rate is (3p + 4p)/5 = 7p/5 percent. After deducting 10 percentage points of combined '
  'cost, 7p/5 − 10 = 18. Hence p = 20.'),
 ('Each item costs ₹100 and is marked 80% above cost. In a promotion, a customer receives one free item for every two purchased; the two '
  'payable items also receive a 10% discount on their marked prices. What is the profit percentage on a complete three-item bundle?',
  ['5%', '8%', '10%', '20%'],
  1,
  'For each bundle, receipts are 2 × 180 × 0.90 = ₹324 and cost is 3 × 100 = ₹300. Profit is 24/300 × 100 = 8%.'),
 ('A bookseller orders 250 identical books at ₹80 each and pays ₹1,000 freight. Some books are damaged and unsaleable. If every saleable '
  'book is sold at ₹120, what is the fewest books that must be sold to earn at least 20% profit on the total outlay?',
  ['200', '205', '210', '220'],
  2,
  'The outlay is 250 × 80 + 1000 = ₹21,000. At least ₹25,200 revenue is needed. Since 25200/120 = 210, at least 210 books must be sold.'),
 ('A merchant adds free water to milk costing ₹60 per litre and sells the mixture at ₹55 per litre. If profit is 10% on the milk cost, '
  'what percentage of the final mixture is water? Assume additive volumes and no other costs.',
  ['10%', '15%', '16 2/3%', '20%'],
  2,
  'For L litres of milk, cost is 60L and target receipts are 66L. At ₹55 per litre, the mixture has volume 66L/55 = 1.2L. Water is 0.2L '
  'out of 1.2L, or 16 2/3%.'),
 ('A seller marks an article 25% above cost. The seller gives a 10% discount and then a fixed ₹45 coupon reduction. The resulting sale '
  'yields 5% profit. What is the cost price?',
  ['₹400', '₹500', '₹600', '₹750'],
  2,
  'If cost is C, the price before the coupon is 1.25 × 0.90C = 1.125C. Thus 1.125C − 45 = 1.05C; 0.075C = 45 and C = ₹600.'),
 ('A vendor buys 100 identical items for ₹72 each. Twenty items are unsaleable. Of the revenue from the remaining items, 10% is donated. '
  'What uniform price per saleable item yields a 20% net profit on the entire purchase after the donation?',
  ['₹100', '₹110', '₹120', '₹125'],
  2,
  'Total cost is ₹7,200 and net receipts must be ₹8,640. If p is the price, 80p × 0.90 = 8640, giving p = ₹120.'),
 ("A retailer's item costs ₹2,000. It is sold at an 18% discount on its marked price. Had the discount been 10% instead, the sale proceeds "
  'would have been ₹192 higher. What is the actual result on the sale?',
  ['₹32 loss', '₹32 profit', '₹160 profit', '₹192 loss'],
  0,
  'The proceeds differ by 8% of marked price M, so 0.08M = 192 and M = ₹2,400. Actual proceeds are 0.82 × 2400 = ₹1,968, a loss of ₹32 '
  'against cost ₹2,000.'),
 ('A and B buy identical items for the same cost. A marks hers 40% above cost and discounts the marked price by 10%. B marks his 60% above '
  'cost. If both receive the same selling price, what discount does B give?',
  ['18.75%', '20%', '21.25%', '25%'],
  2,
  "A's selling price is 1.4 × 0.9 = 1.26 times cost. For B the multiplier after discount must be 1.26/1.6 = 0.7875, so B's discount is "
  '21.25%.'),
 ('An art dealer buys a painting for ₹20,000 and pays ₹2,500 for restoration. An auctioneer keeps 10% of the sale price as commission. '
  "What sale price is required to earn 20% net profit on the dealer's total outlay?",
  ['₹27,000', '₹28,500', '₹30,000', '₹32,000'],
  2,
  'Total outlay is ₹22,500; net receipts must be 1.2 × 22500 = ₹27,000. If the sale price is S, the dealer retains 0.9S. Hence S = '
  '₹30,000.'),
 ('A workshop pays a fixed setup cost of ₹6,000 and spends ₹40 per unit produced. All units are sold for ₹70 each. How many units must be '
  'produced and sold to make a profit of ₹3,000?',
  ['250', '300', '350', '400'],
  1,
  'For n units, profit is 70n − (6000 + 40n) = 30n − 6000. Setting this to 3000 gives n = 300.'),
 ('A manufacturer sells an article to a retailer at 20% profit on manufacturing cost. The retailer marks it at twice the manufacturing '
  "cost, then gives the customer a 10% discount. If the customer pays ₹1,800, what is the retailer's profit percentage on the retailer's "
  'cost?',
  ['40%', '50%', '60%', '80%'],
  1,
  'Manufacturing cost is 1800/(2 × 0.9) = ₹1,000. The retailer buys for ₹1,200 and sells for ₹1,800, earning 600/1200 × 100 = 50%.'),
 ('A retailer sells 100 identical units at ₹150 each. The cost is ₹100 per unit. Five customers return their units and receive a full '
  'refund; all returned units are worthless. What is the net profit percentage on the entire purchase, ignoring other costs?',
  ['40%', '42.5%', '45%', '50%'],
  1,
  'The retailer keeps revenue from 95 units, or 95 × 150 = ₹14,250. Total cost is ₹10,000, including the returned goods. Net profit is '
  '4250/10000 × 100 = 42.5%.'),
 ('A seller has 100 identical items. Forty are sold on day one at a price p each. The other 60 are sold on day two at 25% less than p. If '
  'the total revenue is ₹10,200, what was p?',
  ['₹100', '₹110', '₹120', '₹125'],
  2,
  'The total revenue is 40p + 60 × 0.75p = 85p. Thus p = 10200/85 = ₹120.'),
 ('A retailer raises a marked price by 25% and simultaneously increases the discount from 10% to 20%. What is the percentage increase in '
  'the actual sale price?',
  ['10%', '100/9%', '12.5%', '25%'],
  1,
  'With original marked price M, the old sale price is 0.90M and the new sale price is 1.25 × 0.80M = M. The increase relative to the old '
  'sale price is 0.10/0.90 × 100 = 100/9%.'),
 ('A dealer buys a used machine for ₹10,000, spends an unknown sum on repairs and sells it to a second dealer at 20% profit on total '
  "outlay. The second dealer sells it for ₹11,520 at a 20% loss on the second dealer's purchase price. What did the first dealer spend on "
  'repairs?',
  ['₹1,000', '₹1,500', '₹2,000', '₹2,500'],
  2,
  "The first sale price is 11520/0.8 = ₹14,400. This is 1.2 times the first dealer's total outlay, which was ₹12,000. Repairs cost 12000 − "
  '10000 = ₹2,000.'),
 ('A trader has ₹9,000 to spend on identical units. When the cost per unit falls by 10%, the trader can buy 10 more units for exactly the '
  'same total amount. At what price per unit should the trader sell the units to earn 25% profit on the original unit cost?',
  ['₹100', '₹112.50', '₹125', '₹150'],
  2,
  'If n units were originally affordable, the 10% price fall permits n/0.9 units, an increase of n/9 = 10. Thus n = 90 and original cost '
  'is 9000/90 = ₹100. A 25% profit requires ₹125.'),
 ('A supplier offers either 12 units for the listed price of 10 units, or a 20% discount on the listed price of every unit with no free '
  'units. By what percentage is the effective unit cost under the second offer lower than under the first?',
  ['2%', '4%', '5%', '20%'],
  1,
  'If the listed unit price is p, the first offer costs 10p/12 = 5p/6 per unit; the second costs 4p/5 per unit. The reduction relative to '
  'the first is [(5/6) − (4/5)]/(5/6) = 1/25 = 4%.'),
 ('A seller can choose between selling 100 units at ₹100 each or 150 units at ₹80 each. The cost is ₹50 per unit actually sold; there are '
  'no other costs. How do the total profits compare?',
  ['The first is ₹500 higher', 'The second is ₹500 higher', 'The profits are equal', 'The first is ₹1,000 higher'],
  0,
  'The first profit is 100(100 − 50) = ₹5,000; the second is 150(80 − 50) = ₹4,500. The first is ₹500 higher.'),
 ('A trader mixes two varieties priced at ₹40 and ₹60 per kg and sells the mixture at ₹66 per kg for a 20% profit. What is the ratio of '
  'the quantity of the cheaper variety to the dearer variety?',
  ['1:2', '1:3', '2:3', '3:1'],
  1,
  'The required mixture cost is 66/1.2 = ₹55 per kg. If cheaper and dearer quantities are x and y, 40x + 60y = 55(x + y), so 5y = 15x and '
  'x:y = 1:3.')]
sa = [('A trader buys n identical items for ₹100 each. Forty are sold at ₹150 each and all the remaining items at ₹120 each. If the total '
  'profit is ₹3,200, find n.',
  '100',
  'Revenue is 40 × 150 + 120(n − 40); cost is 100n. The profit equation is 6000 + 120(n − 40) − 100n = 3200, giving n = 100.'),
 ('Two outlets each incur the same purchase cost. The first earns 20% profit on its purchase cost and the second incurs 10% loss on its '
  "purchase cost. After a common shipping expense of ₹800, their combined net profit is ₹1,200. What is each outlet's purchase cost in "
  'rupees?',
  '20000',
  'Let each purchase cost be C. Combined gross profit is 0.20C − 0.10C = 0.10C. Thus 0.10C − 800 = 1200, giving C = ₹20,000.'),
 ('A retailer buys an item for ₹1,200, marks it at M rupees and sells it at a 20% discount. After paying a commission of 10% of the '
  'discounted sale price, the net profit is ₹240. Find M.',
  '2000',
  'Net receipts are 0.80 × 0.90M = 0.72M. These must equal 1200 + 240 = ₹1,440, so M = 1440/0.72 = ₹2,000.'),
 ('A trader buys 80 kg of goods at ₹100 per kg. Some quantity is sold at ₹150 per kg and the rest at ₹50 per kg. If the total profit is '
  '₹1,000, how many kilograms are sold at the higher price?',
  '50',
  'If x kg is sold at ₹150, revenue is 150x + 50(80 − x). Cost is ₹8,000 and target revenue is ₹9,000. Thus 100x + 4000 = 9000 and x = '
  '50.'),
 ('A and B share a business profit in proportion to capital multiplied by time invested. A invests ₹25,000 for 12 months and B invests '
  '₹15,000 for 8 months. Total sales are ₹120,000, purchase costs are ₹80,000 and other business expenses are ₹12,000. What is B’s share '
  'of net profit in rupees?',
  '8000',
  'The net profit is 120000 − 80000 − 12000 = ₹28,000. The capital-time ratio A:B is 25000 × 12 : 15000 × 8 = 5:2. B receives 2/7 × 28000 '
  '= ₹8,000.')]
assert len(mcq)==20 and len(sa)==5
ids=[f'b2-arith-pl-exam02-q{i:02d}' for i in range(1,26)]
paper={'id':'b2-arith-profit-loss-exam-02','kind':'practice','subject':'QA','area':'Arithmetic','subtopic':'Profit & Loss','exam':'IIM Indore level practice','title':'Profit & Loss | Indore Practice 02','subtitle':'25 original questions · 20 MCQs + 5 short answer · 42 minutes','note':'Original practice inspired by IIM Indore arithmetic styles, not official questions. One shared 42-minute timer. MCQ: +4, -1; short answer: +4, no negative marking.','durationMin':42,'questionCount':25,'sections':[{'key':'mcq','short':'MCQ','label':'Profit & Loss: multiple choice','qtype':'mcq','count':20,'durationMin':27,'questionIds':ids[:20]},{'key':'sa','short':'SA','label':'Profit & Loss: short answer','qtype':'sa','count':5,'durationMin':15,'questionIds':ids[20:]}]}
bank={}
for i,(prompt,options,answer,explanation) in enumerate(mcq):
 qid=ids[i];bank[qid]={'id':qid,'qtype':'mcq','topic':'Profit & Loss','prompt':prompt,'options':options,'answer':answer,'explanation':explanation}
for i,(prompt,answer,explanation) in enumerate(sa,20):
 qid=ids[i];bank[qid]={'id':qid,'qtype':'sa','topic':'Profit & Loss','prompt':prompt,'answerText':answer,'explanation':explanation}
Path(__file__).with_suffix('.json').write_text(json.dumps({'version':1,'paper':paper,'bank':bank},ensure_ascii=False,indent=2)+'\n')
