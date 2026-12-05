/*
 * ORBIT DI SECTIONALS — six 12-question data-interpretation sets
 *
 * Built from the two IMS libraries in Drive rather than invented: the
 * `MAINS MIXED DI` paper (chart pairs, a stated total, the perturbation item)
 * and `Advanced DI 1` / `DI 5` (two linked charts, count-of-X across a panel,
 * derived ratios, minimum and maximum bounds). Every question shape in these
 * sets is one of the devices those papers use, and each bank item records the
 * device in its tags so the mapping can be checked.
 *
 * Each set is TWO data sets, as asked: the first carries all six short-answer
 * items and the second all six multiple-choice items, so the qtype changes once,
 * at the boundary between the two charts.
 *
 * Every answer here was computed from the same table that is printed in the
 * question stem, by tools/di_sectionals/, so a key cannot drift from the data
 * it claims to read. The data is synthetic; no source figure is reproduced.
 *
 * This file is additive. It creates one shelf on Practice -> LRDI and pushes into
 * it; no existing group, paper or bank item is read, moved or rewritten.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build
  DATA.bank = DATA.bank || {};

  var BANK = {
  "di1-sa-1": {
    "id": "di1-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many applications were received for the Analytics programme across the four institutes?",
    "answerText": "11600",
    "explanation": "Key Concept: The Analytics column is a whole column of the chart, not one cell in it.\nStep-by-Step Solution: Indore 2400 + Rohtak 3100 + Mumbai 4200 + Kozhikode 1900 = 11600.\nExam Trap: Reading down the Analytics row of one institute gives a number in the thousands; the question asks for all four campuses together.",
    "shortcut": "Add the four Analytics cells: 2400 + 3100 + 4200 + 1900.",
    "trap": "Answering with Kozhikode's 1900 or Mumbai's 4200 - a single column entry - instead of the column total.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di1-sa-2": {
    "id": "di1-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many applications did the Indore institute receive in all five programmes together?",
    "answerText": "14000",
    "explanation": "Key Concept: A row total, computed before any percentage is applied.\nStep-by-Step Solution: 4200 + 2600 + 1800 + 2400 + 3000 = 14000.\nExam Trap: The shortlist percentages apply to the row, so the row total is the base every Indore question needs.",
    "shortcut": "Sum the Indore row once and reuse it.",
    "trap": "Using the grand total of all four institutes where the question asks for one.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di1-sa-3": {
    "id": "di1-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Applications to HRM at Rohtak exceeded applications to Finance at Mumbai by how many?",
    "answerText": "2000",
    "explanation": "Key Concept: Two cells from different rows and different columns; read each from its own row and column heading.\nStep-by-Step Solution: Rohtak HRM 3200 - Mumbai Finance 1200 = 2000.\nExam Trap: Rohtak Finance is 1500 and Mumbai HRM is 1800, and pairing either of those gives a different difference.",
    "shortcut": "3200 - 1200.",
    "trap": "Taking both values from the same row, which they are not.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di1-sa-4": {
    "id": "di1-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The programme that drew the most applications across the four institutes exceeded the programme that drew the fewest by how many applications?",
    "answerText": "7600",
    "explanation": "Key Concept: Rank the five column totals, then subtract the ends - not the row extremes.\nStep-by-Step Solution: Column totals are BM 14700, HRM 9600, Finance 7100, Analytics 11600, Marketing 9800. The highest is 14700 and the lowest is 7100, so the gap is 7600.\nExam Trap: Comparing single cells instead of column totals.",
    "shortcut": "Only the highest and lowest column totals are needed; the middle three are irrelevant.",
    "trap": "Naming the highest programme and stopping, without the subtraction.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di1-sa-5": {
    "id": "di1-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many candidates were shortlisted for interview in the Analytics programme across the four institutes?",
    "answerText": "1233",
    "explanation": "Key Concept: A percentage taken from each row, then summed - the percentages differ by institute, so the total cannot be a single percentage of the column.\nStep-by-Step Solution: Indore 10% of 2400 = 240; Rohtak 12% of 3100 = 372; Mumbai 8% of 4200 = 336; Kozhikode 15% of 1900 = 285. Total = 1233.\nExam Trap: Averaging the four percentages and applying that to the column total gives a number that matches none of the four institutes.",
    "shortcut": "240 + 372 + 336 + 285.",
    "trap": "Applying a single blended shortlist percentage to the Analytics column.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di1-sa-6": {
    "id": "di1-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Applications received by Rohtak and Mumbai together were what percentage of the applications received by Indore and Kozhikode together? (nearest integer)",
    "answerText": "91",
    "explanation": "Key Concept: Two separate group totals, then one ratio - the denominator is not the overall total.\nStep-by-Step Solution: Rohtak + Mumbai = 13500 + 11600 = 25100. Indore + Kozhikode = 14000 + 13700 = 27700. The ratio is 25100/27700 = 90.61%, i.e. 91%.\nExam Trap: Dividing by the grand total of 52800 answers a different question and lands near 45%.",
    "shortcut": "25100 / 27700, then round.",
    "trap": "Using the grand total as the denominator.",
    "passage": "Four institutes published the applications they received for five MBA programmes, and the percentage of their applicants to each programme who were shortlisted for interview.\n\nApplications received:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 4200 | 2600 | 1800 | 2400 | 3000\nRohtak | 3900 | 3200 | 1500 | 3100 | 1800\nMumbai | 3000 | 1800 | 1200 | 4200 | 1400\nKozhikode | 3600 | 2000 | 2600 | 1900 | 3600\n\nPercentage shortlisted for interview:\nInstitute | BM | HRM | Finance | Analytics | Marketing\nIndore | 15% | 12% | 20% | 10% | 18%\nRohtak | 10% | 15% | 25% | 12% | 20%\nMumbai | 12% | 18% | 25% | 8% | 22%\nKozhikode | 14% | 10% | 18% | 15% | 16%\n\nEvery shortlisted candidate was interviewed at their own institute. Offers were made to 20% of Indore's interviewees, 25% of Rohtak's, 30% of Mumbai's and 22% of Kozhikode's, taken over the whole intake rather than programme by programme.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di1-mcq-1": {
    "id": "di1-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which zone had the highest percentage of its trains running on time?",
    "options": [
      "WR",
      "NR",
      "CR",
      "SR"
    ],
    "answer": 0,
    "explanation": "Key Concept: Punctuality is a ratio of the two given columns, not the number of on-time trains. NR has the most on-time trains in a large fleet; ER has fewest in a small one.\nStep-by-Step Solution: NR 78.0%; WR 80.0%; SR 75.0%; CR 78.0%; ER 76.0%; NFR 74.0%. WR is highest, marginally ahead of NR and CR.\nExam Trap: SR has the largest absolute number of on-time trains and the largest absolute number of late trains; neither makes it the most punctual.",
    "shortcut": "Compare the two columns as a ratio, not the on-time column alone.",
    "trap": "Choosing SR because 900 on-time trains is the biggest number in that column.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di1-mcq-2": {
    "id": "di1-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Trains that ran late in SR were what percentage of all trains that ran late across the six zones?",
    "options": [
      "20.0%",
      "75.0%",
      "24.2%",
      "26.3%"
    ],
    "answer": 3,
    "explanation": "Key Concept: The base is the total of late trains, so the late column has to be built first.\nStep-by-Step Solution: Late trains are NR 198, WR 150, SR 300, CR 231, ER 144, NFR 117, totalling 1140. SR contributes 300, so 300/1140 = 26.3%.\nExam Trap: 75% is SR's punctuality, and 300 is SR's late count - both are answers to different questions.",
    "shortcut": "Build the late column as run minus on-time, then take the SR share.",
    "trap": "Quoting the punctuality figure as though it were a share of late trains.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di1-mcq-3": {
    "id": "di1-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Trains that ran late in CR exceeded those that ran late in WR by",
    "options": [
      "150",
      "381",
      "81",
      "231"
    ],
    "answer": 2,
    "explanation": "Key Concept: Late is a derived column: run minus on-time. Neither stated column gives it.\nStep-by-Step Solution: CR 1050 - 819 = 231 late; WR 750 - 600 = 150 late. The difference is 81.\nExam Trap: 150 and 231 are the two late counts themselves, and 381 is their sum; the question asks for the gap.",
    "shortcut": "231 - 150.",
    "trap": "Subtracting on-time counts from different fleets from each other.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di1-mcq-4": {
    "id": "di1-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "In how many zones was the percentage of trains running on time greater than 77%?",
    "options": [
      "2",
      "3",
      "4",
      "1"
    ],
    "answer": 1,
    "explanation": "Key Concept: A counting question over a ratio, so the ratio has to be computed for every zone before the count can start.\nStep-by-Step Solution: The punctuality figures are 78.0%, 80.0%, 75.0%, 78.0%, 76.0%, 74.0%. Those above 77% are WR (80.0), NR (78.0) and CR (78.0), so the count is 3. SR sits at 75.0 and ER and NFR below that.\nExam Trap: Reading the table as though it already ranks the zones.",
    "shortcut": "Only the ratio column matters; three of the six clear 77%.",
    "trap": "Counting on-time trains instead of on-time percentages, which gives 1 or 2 depending on the threshold used.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "COUNT"
    ]
  },
  "di1-mcq-5": {
    "id": "di1-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If the number of trains run in ER rises by 33 1/3% while its punctuality percentage stays exactly the same, by how many does the number of late trains in ER increase?",
    "options": [
      "144",
      "192",
      "36",
      "48"
    ],
    "answer": 3,
    "explanation": "Key Concept: A rise in the fleet at constant punctuality scales the late count by the same factor, because late is a fixed fraction of the fleet.\nStep-by-Step Solution: ER runs 600 at 76% on time, so 144 are late. A rise of 33 1/3% takes the fleet to 800, of which 24% is 192 late. The increase is 192 - 144 = 48.\nExam Trap: 192 is the new late count, not the increase; 144 is the old one.",
    "shortcut": "One third of 144 is 48, and the late count scales with the fleet.",
    "trap": "Answering with the new late total instead of the change in it.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di1-mcq-6": {
    "id": "di1-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Trains that ran on time in SR and CR together were what percentage of all the trains run in those two zones?",
    "options": [
      "76.4%",
      "78.0%",
      "76.9%",
      "75.0%"
    ],
    "answer": 0,
    "explanation": "Key Concept: A percentage of a combined base, which is not the average of the two percentages unless the fleets are equal.\nStep-by-Step Solution: On time = 900 + 819 = 1719. Trains run = 1200 + 1050 = 2250. So 1719/2250 = 76.4%.\nExam Trap: Averaging 75.0% and 78.0% gives 76.5%, which is close enough to look right and is not the answer, because the two zones do not run the same number of trains.",
    "shortcut": "Add both columns for the two zones, then divide.",
    "trap": "Averaging the two punctuality figures instead of pooling the bases.",
    "passage": "Six railway zones reported the trains they ran during a month and how many of those arrived on time.\n\nZone | Trains run | Trains on time\nNR | 900 | 702\nWR | 750 | 600\nSR | 1200 | 900\nCR | 1050 | 819\nER | 600 | 456\nNFR | 450 | 333\n\nA train that is not on time is counted as late. Of the late trains in each zone, the percentage that were late by more than an hour was: NR 18%, WR 25%, SR 15%, CR 30%, ER 22%, NFR 20%.",
    "tags": [
      "Data Interpretation",
      "INDEX"
    ]
  },
  "di2-sa-1": {
    "id": "di2-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total average generation of all six sources together, in MW?",
    "answerText": "36450",
    "explanation": "Key Concept: Convert each source separately through its own plant load factor, then add; the factors differ, so no single blended rate works.\nStep-by-Step Solution: Coal 15600; Gas 3600; Nuclear 4500; Hydro 5400; Solar 3600; Wind 3750. Total = 36450 MU.\nExam Trap: Applying an average load factor to the total capacity is the classic collapse here and produces a total no source supports.",
    "shortcut": "Capacity times factor, source by source, then add.",
    "trap": "Averaging the six load factors and applying that to 84000 MW of capacity.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di2-sa-2": {
    "id": "di2-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How much average generation did the coal stations deliver to the grid, in MW?",
    "answerText": "14352",
    "explanation": "Key Concept: Two percentages in sequence - load factor first, auxiliary consumption second - and they apply to different bases.\nStep-by-Step Solution: Coal generates 24000 x 65% = 15600 MW on average. It consumes 8% of that itself, so it delivers 14352 MW.\nExam Trap: Taking 8% of the installed capacity, or taking 57% (65 - 8) of capacity, both give answers that miss the order of operations.",
    "shortcut": "15600 x 0.92 = 14352.",
    "trap": "Applying auxiliary consumption to capacity rather than to generation.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di2-sa-3": {
    "id": "di2-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The installed capacity of solar and wind together was what percentage of the total installed capacity of all six sources? (nearest integer)",
    "answerText": "39",
    "explanation": "Key Concept: A share of the *capacity* total; generation shares are different numbers because the load factors differ.\nStep-by-Step Solution: Solar + wind = 18000 + 15000 = 33000 MW. Total capacity = 84000 MW. The share is 33000/84000 = 39.3%.\nExam Trap: Their share of energy *generated* is 7350/36450, about 20.2%, which is far smaller and is the answer to a question that was not asked.",
    "shortcut": "33000 / 84000.",
    "trap": "Quoting the generation share when the question says installed capacity.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di2-sa-4": {
    "id": "di2-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total average generation delivered to the grid by all six sources, in MW?",
    "answerText": "34445",
    "explanation": "Key Concept: The delivered total is the sum of six separately converted values, not the generated total less one blended auxiliary allowance.\nStep-by-Step Solution: 14352 + 3420 + 4050 + 5346 + 3564 + 3713 = 34445 MW.\nExam Trap: Subtracting a flat percentage from the generated total in Q1 gives a different figure, because coal and nuclear carry most of the auxiliary load.",
    "shortcut": "Sum the six delivered figures from the previous steps.",
    "trap": "Reusing the generated total and deducting an average auxiliary percentage.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di2-sa-5": {
    "id": "di2-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The source that delivered the most to the grid exceeded the source that delivered the second most by how many MW?",
    "answerText": "9006",
    "explanation": "Key Concept: Rank the *delivered* column, which is not the same ranking as capacity: hydro overtakes nuclear once both are converted.\nStep-by-Step Solution: Delivered figures are Coal 14352, Gas 3420, Nuclear 4050, Hydro 5346, Solar 3564, Wind 3713. The top two are coal 14352 and hydro 5346, so the gap is 9006 MW.\nExam Trap: Ranking on installed capacity puts nuclear above hydro, which changes the second-placed source and the answer.",
    "shortcut": "Only two values are needed: the largest and the runner-up.",
    "trap": "Taking the second-highest capacity instead of the second-highest delivered energy.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di2-sa-6": {
    "id": "di2-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Generation delivered to the grid by nuclear stations was what percentage of generation delivered by coal stations? (one decimal place)",
    "answerText": "28.2",
    "explanation": "Key Concept: A comparison of delivered energy, so both numerator and denominator carry their own auxiliary deduction.\nStep-by-Step Solution: Nuclear delivers 4050 MW, coal delivers 14352 MW, so the ratio is 28.2%.\nExam Trap: Using generated rather than delivered energy changes both terms, and the result drifts by more than a percentage point.",
    "shortcut": "4050 / 14352.",
    "trap": "Mixing a delivered figure with a generated one in the same ratio.",
    "passage": "A state grid reported the installed capacity of six generation sources and, for each, the plant load factor - the percentage of that capacity actually generated over the year. Average generation, in MW, is installed capacity multiplied by the plant load factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\nSource | Installed capacity (MW) | Plant load factor | Auxiliary consumption\nCoal | 24000 | 65% | 8%\nGas | 9000 | 40% | 5%\nNuclear | 6000 | 75% | 10%\nHydro | 12000 | 45% | 1%\nSolar | 18000 | 20% | 1%\nWind | 15000 | 25% | 1%\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in MU. Auxiliary consumption is the percentage of the energy generated that the plant consumes itself; only the remainder is delivered to the grid.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di2-mcq-1": {
    "id": "di2-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which format earned the highest revenue per store?",
    "options": [
      "Super",
      "Value",
      "Hyper",
      "Express"
    ],
    "answer": 2,
    "explanation": "Key Concept: Revenue per store divides each format's revenue by its own store count, so the biggest total revenue is not automatically the answer.\nStep-by-Step Solution: Hyper 1560/24 = Rs 65 crore; Super 980/35 = Rs 28 crore; Express 720/160 = Rs 4.5 crore; Value 1340/67 = Rs 20 crore. Hyper is highest.\nExam Trap: Online earned the most revenue of any channel (1950 crore) and has no stores, so its per-store revenue is not a number at all.",
    "shortcut": "Divide the two columns row by row, then compare four values.",
    "trap": "Picking the format with the highest revenue overall.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di2-mcq-2": {
    "id": "di2-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which format earned the most revenue per square foot of floor area?",
    "options": [
      "Value",
      "Hyper",
      "Super",
      "Express"
    ],
    "answer": 0,
    "explanation": "Key Concept: A rate whose denominator is the *small* number: Value has a modest revenue on a small floor area, which pushes the rate up.\nStep-by-Step Solution: Hyper 14444, Super 23333, Express 18000, Value 25000 rupees per square foot. Value is highest.\nExam Trap: Hyper has the largest revenue and the largest floor area, and its rate is the lowest of the four.",
    "shortcut": "Revenue divided by floor area, per format.",
    "trap": "Assuming the format with the largest floor area must also have the highest rate.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di2-mcq-3": {
    "id": "di2-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The revenue of the Express format was what percentage of the revenue of the Value format?",
    "options": [
      "20.5%",
      "53.7%",
      "186.1%",
      "11.0%"
    ],
    "answer": 1,
    "explanation": "Key Concept: Express as a percentage of Value - the smaller over the larger, so the answer is under 100 and the direction matters.\nStep-by-Step Solution: 720/1340 = 53.7%.\nExam Trap: Inverting the ratio gives 186.1%, which is Value as a percentage of Express; the other two options are each format's share of the whole chain.",
    "shortcut": "720 / 1340.",
    "trap": "Dividing the wrong way round.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di2-mcq-4": {
    "id": "di2-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If ten Express stores were shut and their revenue were lost in proportion, the chain's total revenue would fall to",
    "options": [
      "Rs 6270 crore",
      "Rs 6550 crore",
      "Rs 6478 crore",
      "Rs 6505 crore"
    ],
    "answer": 3,
    "explanation": "Key Concept: A per-store figure is the only way to price the closures, and the base is the whole chain, not the Express format.\nStep-by-Step Solution: Express revenue per store is 720/160 = Rs 4.5 crore, so ten stores carry Rs 45 crore. Total revenue is Rs 6550 crore, leaving Rs 6505 crore.\nExam Trap: Deducting 10 per cent of the Express format's revenue treats the store count as a percentage, and deducting a Super store's Rs 28 crore each overstates the loss sixfold.",
    "shortcut": "Ten times Rs 4.5 crore, subtracted from Rs 6550 crore.",
    "trap": "Deducting a percentage of format revenue rather than a per-store amount.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di2-mcq-5": {
    "id": "di2-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which format held the greatest stock per store?",
    "options": [
      "Express",
      "Hyper",
      "Value",
      "Super"
    ],
    "answer": 1,
    "explanation": "Key Concept: Stock per store divides each format's stock by its own store count; the largest total stock is not the same thing.\nStep-by-Step Solution: Hyper 900/24 = 37.5 tonnes; Super 240/35 = 6.9 tonnes; Value 110/67 = 1.6 tonnes; Express 40/160 = 0.25 tonnes. Hyper holds far the most.\nExam Trap: Value holds more total stock than Super and Express but far less per store, because it has more stores than either.",
    "shortcut": "Three divisions, then compare.",
    "trap": "Comparing total stock across formats.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di2-mcq-6": {
    "id": "di2-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The combined revenue of the four store formats was what percentage of the online channel's revenue?",
    "options": [
      "29.8%",
      "42.4%",
      "235.9%",
      "70.2%"
    ],
    "answer": 2,
    "explanation": "Key Concept: Two totals that exclude each other, so neither is a share of the whole chain; one is a multiple of the other.\nStep-by-Step Solution: Store formats total 1560 + 980 + 720 + 1340 = 4600 crore. Online is 1950 crore. So 4600/1950 = 235.9%.\nExam Trap: The store formats are 70.2% of the chain and online is 29.8%, and both are offered as options because both are the natural misreadings.",
    "shortcut": "4600 / 1950.",
    "trap": "Using the chain total as the denominator when the question names one channel as the base.",
    "passage": "A retail chain reported the revenue, the number of stores and the floor area of its four store formats, and the revenue of its online channel, which has no stores.\n\nFormat | Revenue (Rs crore) | Stores | Floor area (sq ft) | Stock (tonnes)\nHyper | 1560 | 24 | 1080000 | 900\nSuper | 980 | 35 | 420000 | 240\nExpress | 720 | 160 | 400000 | 40\nValue | 1340 | 67 | 536000 | 110\nOnline | 1950 | 0 | 0 | 0\n\nThe online channel has no stores and no floor area. Revenue per square foot is annual revenue divided by annual floor area.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di3-sa-1": {
    "id": "di3-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many patients did the Oncology department treat during the year?",
    "answerText": "7200",
    "explanation": "Key Concept: The pie gives a share, so it needs the stated total before it yields a count.\nStep-by-Step Solution: 15% of 48,000 = 7200.\nExam Trap: Reading the 15% as a count, or applying it to the bed-day total instead of the patient total.",
    "shortcut": "0.15 x 48000.",
    "trap": "Multiplying the percentage by the bed-day figure.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di3-sa-2": {
    "id": "di3-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which department had the longest average length of stay, and what was it, in days? Answer with the number of days only.",
    "answerText": "7.5",
    "explanation": "Key Concept: Average length of stay is bed days divided by patients - a derived rate, not either column.\nStep-by-Step Solution: Cardiology 65700/12000 = 5.47; Orthopaedics 38400/9600 = 4.00; Oncology 50400/7200 = 7.00; Paediatrics 43200/14400 = 3.00; Neurology 36000/4800 = 7.50. The longest is Neurology at 7.50 days.\nExam Trap: Paediatrics has the most patients and Oncology the second-largest bed-day total; neither is the longest stay, because the two columns move in opposite directions.",
    "shortcut": "Divide the two columns row by row; the largest quotient wins.",
    "trap": "Taking the department with the most patients or the most bed days.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di3-sa-3": {
    "id": "di3-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the average length of stay across all five departments together, in days? (two decimal places)",
    "answerText": "4.87",
    "explanation": "Key Concept: A pooled average, so the numerator is the total bed days and the denominator the total patients - not the average of the five departmental averages.\nStep-by-Step Solution: Total bed days = 233700; total patients = 48000. So 233700/48000 = 4.87 days.\nExam Trap: Averaging the five departmental figures gives 5.40, which is lower because the large, short-stay Paediatrics department is only one fifth of that average.",
    "shortcut": "Add both columns, then divide once.",
    "trap": "Averaging the five departmental averages equally.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di3-sa-4": {
    "id": "di3-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The number of patients treated in Paediatrics exceeded those treated in Neurology by how many?",
    "answerText": "9600",
    "explanation": "Key Concept: Two shares of the same stated total, so the difference is the difference of the shares applied to that total.\nStep-by-Step Solution: Paediatrics 30% of 48,000 = 14400; Neurology 10% = 4800. The difference is 9600.\nExam Trap: Paediatrics and Neurology are the two ends of the pie, so their difference is the largest in the table - check that you have not answered with their sum (19200).",
    "shortcut": "30% - 10% = 20% of 48000.",
    "trap": "Adding the two shares together instead of subtracting them.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di3-sa-5": {
    "id": "di3-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which department had the highest bed occupancy, and what was it, as a percentage rounded to one decimal place? Answer with the percentage only.",
    "answerText": "98.6",
    "explanation": "Key Concept: Occupancy compares bed days consumed with bed days available, so the sanctioned bed count is part of the base.\nStep-by-Step Solution: Cardiology 65700/(200x365) = 90.0%; Orthopaedics 38400/(120x365) = 87.7%; Oncology 50400/(150x365) = 92.1%; Paediatrics 43200/(140x365) = 84.5%; Neurology 36000/(100x365) = 98.6%. Neurology is highest at 98.6%.\nExam Trap: Cardiology has the largest bed-day total, but it also has the most beds, so its occupancy is not the highest.",
    "shortcut": "Divide bed days by beds, then by 365.",
    "trap": "Ranking on total bed days instead of on bed days per sanctioned bed.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di3-sa-6": {
    "id": "di3-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Bed days consumed by Paediatrics were what percentage of the bed days available in that department? (one decimal place)",
    "answerText": "84.5",
    "explanation": "Key Concept: The same occupancy calculation as above, but asked for one named department.\nStep-by-Step Solution: Available bed days = 140 x 365 = 51100. Paediatrics consumed 43200, so 43200/51100 = 84.5%.\nExam Trap: Dividing by the year's 365 days alone, which gives patients per bed rather than the occupancy the question asks for.",
    "shortcut": "43200 / 51100.",
    "trap": "Omitting the bed count from the denominator.",
    "passage": "A hospital treated 48,000 patients in a year across five departments, in the proportions below. The second column gives the bed days each department consumed over the same year.\n\nDepartment | Share of patients | Patients | Bed days | Beds sanctioned\nCardiology | 25% | 12000 | 65700 | 200\nOrthopaedics | 20% | 9600 | 38400 | 120\nOncology | 15% | 7200 | 50400 | 150\nPaediatrics | 30% | 14400 | 43200 | 140\nNeurology | 10% | 4800 | 36000 | 100\n\nThe year is taken as 365 days. Average length of stay is bed days divided by patients. Bed occupancy is bed days divided by the bed-days available, which is beds multiplied by 365.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di3-mcq-1": {
    "id": "di3-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which state recorded the largest departure from its normal rainfall, ignoring sign?",
    "options": [
      "Kerala",
      "Karnataka",
      "Maharashtra",
      "Odisha"
    ],
    "answer": 0,
    "explanation": "Key Concept: A departure is relative to each state's own normal, so a big absolute shortfall in a wet state can be a small percentage one.\nStep-by-Step Solution: Kerala -15.0%; Karnataka +14.0%; Maharashtra -10.0%; Gujarat -5.0%; Odisha +8.0%; Assam +0.0%. Kerala's -15.0% is the largest magnitude.\nExam Trap: Kerala's absolute shortfall is 420 mm and Karnataka's surplus is 140 mm, so the largest gap in millimetres and the largest departure in percentage are different states.",
    "shortcut": "Divide each deviation by its own normal before comparing.",
    "trap": "Comparing the raw millimetre deviations.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di3-mcq-2": {
    "id": "di3-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many states received rainfall below their normal?",
    "options": [
      "2",
      "4",
      "3",
      "1"
    ],
    "answer": 2,
    "explanation": "Key Concept: A sign test on the computed departure - the two rainfall columns have to be compared, not the storage column.\nStep-by-Step Solution: Departures are -15.0%, +14.0%, -10.0%, -5.0%, +8.0%, +0.0%. Below normal are Kerala (-15.0), Maharashtra (-10.0) and Gujarat (-5.0), so the count is 3. Assam is exactly at its normal and does not count.\nExam Trap: Assam at 2100 mm against a normal of 2100 mm is a departure of 0%, neither above nor below, and counting it gives 4.",
    "shortcut": "Compare the two columns row by row and count the negatives.",
    "trap": "Treating a zero departure as a deficit.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "COUNT"
    ]
  },
  "di3-mcq-3": {
    "id": "di3-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Reservoir storage in Maharashtra was what percentage of reservoir storage in Karnataka?",
    "options": [
      "56.5%",
      "176.9%",
      "137.1%",
      "36.4%"
    ],
    "answer": 1,
    "explanation": "Key Concept: Storage in bcm is a derived column - the percentage applied to each state's own capacity - and the ratio is taken between two of those derived values.\nStep-by-Step Solution: Maharashtra holds 85% of 24.0 = 20.4 bcm; Karnataka holds 62% of 18.6 = 11.5 bcm. So 20.4/11.5 = 176.9%.\nExam Trap: Dividing the two storage percentages (85/62) compares fullness without regard to how much each reservoir holds, and gives 137.1%.",
    "shortcut": "Convert both to bcm first, then divide.",
    "trap": "Dividing the two percentage-full figures directly.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "INDEX"
    ]
  },
  "di3-mcq-4": {
    "id": "di3-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which state held the greatest volume of water in absolute terms?",
    "options": [
      "Assam",
      "Karnataka",
      "Kerala",
      "Maharashtra"
    ],
    "answer": 3,
    "explanation": "Key Concept: The fullest reservoir and the largest reservoir are different questions. Storage in bcm is the percentage applied to capacity.\nStep-by-Step Solution: Kerala 9.67 bcm; Karnataka 11.53 bcm; Maharashtra 20.40 bcm; Gujarat 4.20 bcm; Odisha 4.40 bcm; Assam 5.85 bcm. Maharashtra holds the most at 20.40 bcm.\nExam Trap: Assam is 90% full, the highest percentage of any state, on the smallest capacity in the table, so it holds the least.",
    "shortcut": "Multiply percentage by capacity for all six, then rank.",
    "trap": "Picking the state with the highest percentage full.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di3-mcq-5": {
    "id": "di3-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If Gujarat's rainfall were to rise by 25% over this season's figure, its departure from normal would become",
    "options": [
      "a surplus of 30.0%",
      "a deficit of 5.0%",
      "a surplus of 25.0%",
      "a deficit of 25.0%"
    ],
    "answer": 0,
    "explanation": "Key Concept: The perturbation applies to the *rainfall*, and the departure is then recomputed against the unchanged normal.\nStep-by-Step Solution: Gujarat received 760 mm against a normal of 800 mm. A rise of 25% gives 950 mm, so the departure becomes (950 - 800)/800 = +30.0%.\nExam Trap: Adding 25 percentage points to the existing -5% departure gives +20%, which is not the same operation and is not offered - the two options offered are the ones that arise from adding 25 to the departure or from reading the sign backwards.",
    "shortcut": "Rise the rainfall by a quarter, then recompute against the normal.",
    "trap": "Adding the percentage rise to the departure instead of to the rainfall.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di3-mcq-6": {
    "id": "di3-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Storage in Kerala and Karnataka together was what percentage of the combined capacity of the two states?",
    "options": [
      "70.0%",
      "37.2%",
      "68.4%",
      "171.0%"
    ],
    "answer": 2,
    "explanation": "Key Concept: A pooled percentage, so both the water and the capacity are summed before the division.\nStep-by-Step Solution: Water = 9.67 + 11.53 = 21.20 bcm. Capacity = 12.4 + 18.6 = 31.0 bcm. So 21.20/31.0 = 68.4%.\nExam Trap: Averaging the two fullness figures gives 70.0%, which is close but wrong, because Karnataka's reservoir is larger than Kerala's.",
    "shortcut": "Add both columns for the two states, then divide.",
    "trap": "Averaging the two percentages instead of pooling the bases.",
    "passage": "Six states reported the rainfall they received this season, their long-period average for the same season, and the storage in their reservoirs as a percentage of total capacity.\n\nState | Rainfall (mm) | Normal (mm) | Storage (% of capacity) | Capacity (bcm)\nKerala | 2380 | 2800 | 78% | 12.4\nKarnataka | 1140 | 1000 | 62% | 18.6\nMaharashtra | 1620 | 1800 | 85% | 24.0\nGujarat | 760 | 800 | 40% | 10.5\nOdisha | 1458 | 1350 | 55% | 8.0\nAssam | 2100 | 2100 | 90% | 6.5\n\nA departure is measured as the deviation from the normal, as a percentage of the normal. Storage in bcm is the stated percentage applied to that state's capacity.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di4-sa-1": {
    "id": "di4-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the wheat output of Punjab, in thousand tonnes?",
    "answerText": "21840",
    "explanation": "Key Concept: Output is the product of the area column and the yield cell at the intersection of the Punjab column and the Wheat row.\nStep-by-Step Solution: 4200 thousand hectares x 5.2 tonnes per hectare = 21840 thousand tonnes.\nExam Trap: Using Punjab's rice yield of 4.0 instead of its wheat yield changes the answer by more than a fifth.",
    "shortcut": "4200 x 5.2.",
    "trap": "Reading the yield from the wrong crop row.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di4-sa-2": {
    "id": "di4-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total wheat output of all five states together, in thousand tonnes?",
    "answerText": "101040",
    "explanation": "Key Concept: Five separate products, summed - the yields differ by state, so a single blended yield cannot be applied to the total area.\nStep-by-Step Solution: Punjab 4200 x 5.2 = 21840; Haryana 2600 x 4.8 = 12480; UP 9600 x 3.4 = 32640; MP 7400 x 2.6 = 19240; Bihar 5300 x 2.8 = 14840. Total = 101040 thousand tonnes.\nExam Trap: Multiplying the total area of 29100 thousand hectares by one state's yield overstates or understates the total, depending on which yield is chosen.",
    "shortcut": "Five products, then add.",
    "trap": "Applying one state's yield to the combined area.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di4-sa-3": {
    "id": "di4-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The state with the highest wheat output produced how many thousand tonnes more than the state with the second-highest wheat output?",
    "answerText": "10800",
    "explanation": "Key Concept: Rank the outputs, not the yields. Punjab has the best yield, but UP has more than twice its area.\nStep-by-Step Solution: Wheat outputs are Punjab 21840, Haryana 12480, UP 32640, MP 19240, Bihar 14840. The top two are UP 32640 and Punjab 21840, a gap of 10800 thousand tonnes.\nExam Trap: Ranking on yield per hectare puts Punjab first and Haryana second, which is the opposite order to the output ranking.",
    "shortcut": "Two products are enough: the largest and the runner-up.",
    "trap": "Ranking by yield per hectare instead of by total output.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di4-sa-4": {
    "id": "di4-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Wheat procured from Punjab was what percentage of the wheat output of Punjab? (nearest integer)",
    "answerText": "85",
    "explanation": "Key Concept: The procurement percentage is stated in the stem and applies to that state's output, which has already been computed.\nStep-by-Step Solution: Punjab's output is 21840 thousand tonnes and its procurement rate is 85%, so procured quantity is 18564 thousand tonnes. As a percentage of output this is simply the stated rate, 85%.\nExam Trap: The question is deliberately answerable without the tonnage - but only once you have confirmed that the percentage applies to output rather than to area.",
    "shortcut": "The stated procurement rate is the answer once the base is confirmed.",
    "trap": "Applying the procurement rate to area instead of to output.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di4-sa-5": {
    "id": "di4-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which state produced the largest rice output, and what was it, in thousand tonnes? Answer with the tonnage only.",
    "answerText": "15080",
    "explanation": "Key Concept: A second crop row, a fresh set of products - the wheat ranking does not carry over.\nStep-by-Step Solution: Rice outputs are Punjab 2600 x 4.0 = 10400; Haryana 1600 x 3.2 = 5120; UP 5800 x 2.6 = 15080; MP 4200 x 2.2 = 9240; Bihar 4800 x 2.4 = 11520. UP leads at 15080 thousand tonnes.\nExam Trap: Punjab's rice yield of 4.0 is the highest in the rice row, but its area under rice is less than half UP's, so yield and output rank differently.",
    "shortcut": "Multiply the rice row by the area column, then rank.",
    "trap": "Carrying the wheat ranking across to rice.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di4-sa-6": {
    "id": "di4-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Wheat output in MP was what percentage of wheat output in Bihar? (one decimal place)",
    "answerText": "129.6",
    "explanation": "Key Concept: A ratio of two computed outputs, so both products have to be formed first.\nStep-by-Step Solution: MP output is 7400 x 2.6 = 19240; Bihar output is 5300 x 2.8 = 14840. So 19240/14840 = 129.6%.\nExam Trap: Comparing the yields directly (2.6 against 2.8) inverts the answer, because MP's area is larger than Bihar's.",
    "shortcut": "Form both outputs, then divide.",
    "trap": "Comparing yields rather than outputs.",
    "passage": "Five states reported the area under each of three crops and the yield per hectare for each crop in each state.\n\nArea under each crop (thousand hectares):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 4200 | 2600 | 9600 | 7400 | 5300\nRice | 2600 | 1600 | 5800 | 4200 | 4800\nPulses | 1800 | 900 | 3200 | 5400 | 2100\n\nYield (tonnes per hectare):\nCrop | Punjab | Haryana | UP | MP | Bihar\nWheat | 5.2 | 4.8 | 3.4 | 2.6 | 2.8\nRice | 4.0 | 3.2 | 2.6 | 2.2 | 2.4\nPulses | 1.1 | 0.9 | 1.0 | 0.8 | 1.2\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in tonnes per hectare. The procurement agency bought the stated percentage of each state's wheat output.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di4-mcq-1": {
    "id": "di4-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which circle earned the highest annual revenue?",
    "options": [
      "Maharashtra",
      "UP-E",
      "Delhi",
      "Karnataka"
    ],
    "answer": 1,
    "explanation": "Key Concept: Revenue is a product of two columns, so it is not read off either one. Delhi has by far the highest ARPU and by far the smallest base.\nStep-by-Step Solution: UP-E Rs 7680.0 crore; Maharashtra Rs 6960.0 crore; Gujarat Rs 4560.0 crore; TN Rs 4968.0 crore; Karnataka Rs 6300.0 crore; Delhi Rs 4200.0 crore. UP-E leads at Rs 7680.0 crore.\nExam Trap: Ranking on ARPU puts Delhi first and UP-E last of the six, which is the exact reverse of the revenue ranking.",
    "shortcut": "Multiply the two columns, then compare six products.",
    "trap": "Picking the circle with the highest ARPU.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di4-mcq-2": {
    "id": "di4-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Revenue from the Gujarat circle was what percentage of revenue from the Karnataka circle?",
    "options": [
      "138.2%",
      "71.4%",
      "101.3%",
      "72.4%"
    ],
    "answer": 3,
    "explanation": "Key Concept: Two derived revenues, so both products must be formed before the ratio is taken.\nStep-by-Step Solution: Gujarat Rs 4560.0 crore and Karnataka Rs 6300.0 crore, so 4560.0/6300.0 = 72.4%.\nExam Trap: The subscriber ratio is 71.4% and the ARPU ratio is 101.3%; the revenue ratio is their product, and it matches neither.",
    "shortcut": "Ratios of revenue are ratios of the products.",
    "trap": "Taking a single column's ratio as the revenue ratio.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di4-mcq-3": {
    "id": "di4-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many circles had more than 300 lakh subscribers and an ARPU above Rs 140?",
    "options": [
      "3",
      "2",
      "4",
      "5"
    ],
    "answer": 1,
    "explanation": "Key Concept: Two conditions at once, so each circle has to be checked against both columns rather than counted once per column.\nStep-by-Step Solution: Above 300 lakh subscribers are UP-E (500), Maharashtra (400), TN (300) and Karnataka (350); Gujarat and Delhi fall short. Of those four, ARPU above Rs 140 leaves only Maharashtra (Rs 145) and Karnataka (Rs 150); UP-E is at Rs 128 and TN at Rs 138. The count is 2.\nExam Trap: Counting UP-E because it has the largest base, or TN because 138 is close to the threshold, gives 3 or 4. Both conditions have to hold at once.",
    "shortcut": "Filter on the first column, then apply the second.",
    "trap": "Adding the counts for the two conditions instead of intersecting them.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "COUNT"
    ]
  },
  "di4-mcq-4": {
    "id": "di4-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If the Maharashtra circle's subscriber base fell by 25% while its ARPU rose by 20%, its annual revenue would",
    "options": [
      "fall by 5%",
      "rise by 10%",
      "fall by 10%",
      "stay the same"
    ],
    "answer": 2,
    "explanation": "Key Concept: Revenue is a product, so the two percentage changes multiply rather than add: 0.75 x 1.20 = 0.90.\nStep-by-Step Solution: New revenue = (0.75 x subscribers) x (1.20 x ARPU) x 12 = 0.90 of the old revenue, a fall of 10%.\nExam Trap: Taking 20% rise against 25% fall and reporting a 5% fall treats percentages as additive when they act on factors.",
    "shortcut": "Multiply 0.75 by 1.2.",
    "trap": "Subtracting the two percentage changes.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di4-mcq-5": {
    "id": "di4-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which circle had the most postpaid subscribers in absolute terms?",
    "options": [
      "Delhi",
      "UP-E",
      "Maharashtra",
      "Karnataka"
    ],
    "answer": 1,
    "explanation": "Key Concept: The postpaid share is a percentage of each circle's own base, so the largest base can carry the largest postpaid count despite the smallest share.\nStep-by-Step Solution: UP-E 500 x 6% = 30 lakh; Maharashtra 400 x 9% = 36 lakh; Gujarat 250 x 10% = 25 lakh; TN 300 x 8% = 24 lakh; Karnataka 350 x 12% = 42 lakh; Delhi 200 x 15% = 30 lakh. UP-E leads.\nExam Trap: Delhi has the highest postpaid share at 15% and the smallest base, so it has the fewest postpaid subscribers of the six.",
    "shortcut": "Apply each circle's own share to its own base.",
    "trap": "Picking the circle with the highest postpaid percentage.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di4-mcq-6": {
    "id": "di4-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Revenue from the three circles with the fewest subscribers was what percentage of revenue from the three circles with the most subscribers?",
    "options": [
      "65.6%",
      "152.5%",
      "60.0%",
      "39.6%"
    ],
    "answer": 0,
    "explanation": "Key Concept: The split is made on the subscriber column, but the sums that are compared are revenues - so the grouping and the quantity come from different columns.\nStep-by-Step Solution: Fewest three by subscribers are Delhi (180), Gujarat (250) and TN (300); their revenue is Rs 13728.0 crore. The other three total Rs 20940.0 crore. So the ratio is 65.6%.\nExam Trap: Splitting on revenue instead of subscribers regroups the circles entirely, and taking the subscriber share gives 60.0%.",
    "shortcut": "Group by subscribers, then sum revenues for each group.",
    "trap": "Sorting on the revenue column when the question sorts on subscribers.",
    "passage": "Six telecom circles reported their subscriber base and the average revenue per user (ARPU) per month.\n\nCircle | Subscribers (lakh) | ARPU (Rs/month) | Postpaid share | Data users per 100 subscribers\nUP-E | 500 | 128 | 6% | 54\nMaharashtra | 400 | 145 | 9% | 61\nGujarat | 250 | 152 | 10% | 58\nTN | 300 | 138 | 8% | 63\nKarnataka | 350 | 150 | 12% | 66\nDelhi | 200 | 175 | 15% | 72\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by twelve. Subscribers are in lakh, so the product is in lakh rupees per month.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di5-sa-1": {
    "id": "di5-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total tonnage handled by Mundra across all four categories, in thousand tonnes?",
    "answerText": "44000",
    "explanation": "Key Concept: A column total across the category rows.\nStep-by-Step Solution: 18000 + 21000 + 3000 + 2000 = 44000 thousand tonnes.\nExam Trap: Mundra's container figure alone is 21000, which is the largest single cell in the table and none of the total.",
    "shortcut": "Add the Mundra column.",
    "trap": "Reading one category row and stopping.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di5-sa-2": {
    "id": "di5-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the revenue from container cargo at JNPT, in Rs crore?",
    "answerText": "17360",
    "explanation": "Key Concept: Convert units before multiplying: thousand tonnes x Rs per tonne, then divide by 1,00,00,000 to reach crore.\nStep-by-Step Solution: 28000 thousand tonnes = 28,000,000 tonnes. At Rs 6200 per tonne that is Rs 173,600,000,000, i.e. Rs 17360 crore.\nExam Trap: Multiplying 28000 by 6200 and calling the result crore overstates the answer by a factor of a thousand.",
    "shortcut": "28000 x 6200 / 10000 = Rs crore.",
    "trap": "Forgetting the thousand-tonne conversion.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di5-sa-3": {
    "id": "di5-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which port earned the most revenue in total across the four categories, and what was it, in Rs crore? Answer with the revenue only.",
    "answerText": "18480",
    "explanation": "Key Concept: Each category is priced differently, so a port's revenue is a sum of four products, not its tonnage times an average rate.\nStep-by-Step Solution: Kandla 9410; Mundra 15530; JNPT 18480; Chennai 9710; Vizag 5560; Paradip 5680. JNPT leads at about Rs 18480 crore.\nExam Trap: Paradip handles more tonnage than JNPT (38000 against 37000 thousand tonnes) but almost all of it is coal at Rs 850 a tonne, so its revenue is a fraction of JNPT's.",
    "shortcut": "Price each category, sum per port, then compare.",
    "trap": "Ranking ports on tonnage instead of revenue.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di5-sa-4": {
    "id": "di5-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total revenue earned by all six ports from coal, in Rs crore?",
    "answerText": "7990",
    "explanation": "Key Concept: One category, priced at that category's single rate, summed across ports.\nStep-by-Step Solution: Coal tonnages sum to 94000 thousand tonnes. At Rs 850 per tonne that is Rs 7990 crore.\nExam Trap: Applying the container rate to coal tonnage produces a figure nearly seven times too large.",
    "shortcut": "Sum the coal row, then price it once.",
    "trap": "Using the wrong rate row.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di5-sa-5": {
    "id": "di5-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Revenue from container cargo at JNPT was what percentage of revenue from container cargo at Mundra? (nearest integer)",
    "answerText": "133",
    "explanation": "Key Concept: Both figures share the container rate, so the ratio of revenues equals the ratio of tonnages - which is the shortcut.\nStep-by-Step Solution: JNPT 28000 thousand tonnes against Mundra 21000, so the ratio is 28000/21000 = 28000.0%, i.e. 21000%.\nExam Trap: JNPT handles 133 thousand tonnes of containers against Mundra's 133, so an answer above 100% is right: JNPT is the larger of the two container ports, and 133.3% is the exact ratio.",
    "shortcut": "Same rate on both sides, so compare tonnages.",
    "trap": "Assuming equal rates make the volumes interchangeable - they do here, but only within one category.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di5-sa-6": {
    "id": "di5-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Revenue from fertiliser at Chennai was what percentage of revenue from iron ore at Vizag? (one decimal place)",
    "answerText": "102.6",
    "explanation": "Key Concept: Two different categories at two different rates, so both products are needed - this is where the shared-rate shortcut stops working.\nStep-by-Step Solution: Chennai fertiliser is 5000 x 2400 = Rs 1,200 crore. Vizag iron ore is 9000 x 1300 = Rs 1,170 crore. So 1,200/1,170 = 102.6%.\nExam Trap: Comparing the tonnages (5000 against 9000) gives 55.6%, which ignores that fertiliser earns nearly twice the rate of iron ore.",
    "shortcut": "Price both cells, then divide.",
    "trap": "Comparing volumes across categories with different rates.",
    "passage": "Six ports reported the tonnage they handled by cargo category, and the revenue earned per tonne in each category.\n\nCargo handled (thousand tonnes):\nCategory | Kandla | Mundra | JNPT | Chennai | Vizag | Paradip\nCoal | 22000 | 18000 | 6000 | 8000 | 14000 | 26000\nContainer | 9000 | 21000 | 28000 | 12000 | 4000 | 3000\nFertiliser | 6000 | 3000 | 2000 | 5000 | 3000 | 4000\nIron ore | 4000 | 2000 | 1000 | 3000 | 9000 | 5000\n\nRevenue per tonne (Rs):\nCategory | Rate\nCoal | 850\nContainer | 6200\nFertiliser | 2400\nIron ore | 1300\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are 1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di5-mcq-1": {
    "id": "di5-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which type of vehicle contributed the highest revenue?",
    "options": [
      "Hatchback",
      "Sedan",
      "Commercial",
      "SUV"
    ],
    "answer": 3,
    "explanation": "Key Concept: Revenue is units multiplied by price, so the most numerous type need not contribute the most revenue.\nStep-by-Step Solution: Hatchback Rs 5304 crore; Sedan Rs 6864 crore; SUV Rs 7560 crore; MUV Rs 3456 crore; Commercial Rs 2160 crore. SUV leads at about Rs 7560 crore.\nExam Trap: Hatchbacks are the most numerous at 81,600 units and contribute the least revenue per unit, so they finish third.",
    "shortcut": "Multiply the units column by the price for each type.",
    "trap": "Ranking on units produced.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di5-mcq-2": {
    "id": "di5-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Revenue from SUVs was what percentage of total revenue from all five types?",
    "options": [
      "20.9%",
      "29.8%",
      "27.1%",
      "18.0%"
    ],
    "answer": 1,
    "explanation": "Key Concept: SUV is 18% of units, but the revenue share is higher because it carries the second-highest price.\nStep-by-Step Solution: SUV revenue is Rs 7560 crore against a total of Rs 25344 crore, so 29.8%.\nExam Trap: 18.0% is the production share and is offered as an option precisely because a student who does not weight by price will take it.",
    "shortcut": "Revenue share is units x price, over the same for everything.",
    "trap": "Quoting the production share.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di5-mcq-3": {
    "id": "di5-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many more petrol vehicles than diesel vehicles were produced?",
    "options": [
      "100,800",
      "43,200",
      "28,800",
      "-28,800"
    ],
    "answer": 2,
    "explanation": "Key Concept: A difference between two cells of the fuel table, which sums to the same total as the type table.\nStep-by-Step Solution: Petrol 100,800 and diesel 72,000, so the difference is 28,800.\nExam Trap: The two counts are large and the difference is small; the trap is answering with one of the counts rather than their difference.",
    "shortcut": "42% - 30% = 12% of 240000.",
    "trap": "Subtracting the percentages from 100 instead of from each other.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di5-mcq-4": {
    "id": "di5-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If the share of electric vehicles doubles while the total output stays the same, the number of electric vehicles produced becomes",
    "options": [
      "38,400",
      "33,600",
      "24,000",
      "19,200"
    ],
    "answer": 0,
    "explanation": "Key Concept: Doubling a share of a fixed total doubles the count; the other fuel shares are not mentioned and the total does not move.\nStep-by-Step Solution: Electric is 8% of 240,000 = 19,200. Doubling the share to 16% gives 38,400, exactly twice.\nExam Trap: 10% of the total is the commercial-vehicle share from the type table and has nothing to do with this question.",
    "shortcut": "Doubling a percentage of a fixed total doubles the count.",
    "trap": "Adding the electric and hybrid counts instead of doubling.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di5-mcq-5": {
    "id": "di5-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The number of commercial vehicles produced was what percentage of the number of diesel vehicles produced?",
    "options": [
      "300.0%",
      "10.0%",
      "23.8%",
      "33.3%"
    ],
    "answer": 3,
    "explanation": "Key Concept: Two different tables, one row each - the type table and the fuel table - so the two numbers come from unrelated breakdowns of the same total.\nStep-by-Step Solution: Commercial 24,000 against diesel 72,000 gives 33.3%.\nExam Trap: 100% is the tempting reading, because commercial vehicles are often thought of as diesel; the table gives no such link, and 10% is the commercial share of the total, not of diesel.",
    "shortcut": "Two rows, two tables, one ratio.",
    "trap": "Assuming the two breakdowns are related.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di5-mcq-6": {
    "id": "di5-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "The average price of all the vehicles produced was closest to",
    "options": [
      "Rs 11.20 lakh",
      "Rs 17.50 lakh",
      "Rs 10560.00 lakh",
      "Rs 10.56 lakh"
    ],
    "answer": 3,
    "explanation": "Key Concept: A weighted average, using units as weights - not the plain average of the five prices, which overweights the expensive types.\nStep-by-Step Solution: Total revenue is Rs 25344 crore on 240,000 units, so the average price is Rs 10.56 lakh.\nExam Trap: The unweighted mean of the five prices is Rs 11.20 lakh, and it is higher because the two cheapest types are also the two most numerous.",
    "shortcut": "Revenue divided by units.",
    "trap": "Averaging the five prices without weighting by volume.",
    "passage": "A manufacturer produced 240,000 vehicles in a year, in the proportions shown below. Each vehicle was sold in the fuel variant shown in the second column.\n\nProduction by type:\nType | Share | Units\nHatchback | 34% | 81600\nSedan | 26% | 62400\nSUV | 18% | 43200\nMUV | 12% | 28800\nCommercial | 10% | 24000\n\nProduction by fuel:\nFuel | Share | Units\nPetrol | 42% | 100800\nDiesel | 30% | 72000\nCNG | 14% | 33600\nElectric | 8% | 19200\nHybrid | 6% | 14400\n\nAverage selling price, Rs lakh: Hatchback 6.5, Sedan 11.0, SUV 17.5, MUV 12.0, Commercial 9.0.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di6-sa-1": {
    "id": "di6-sa-1",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many Management graduates were placed?",
    "answerText": "496",
    "explanation": "Key Concept: Two percentages in sequence, applied to different bases - appeared, then placed out of appeared.\nStep-by-Step Solution: 90% of 600 appeared = 540. Of those, 92% were placed = 496.\nExam Trap: Applying 92% to the whole batch of 600 gives 552, which is not the number placed.",
    "shortcut": "600 x 0.90 x 0.92.",
    "trap": "Applying the placed percentage to the graduate count.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di6-sa-2": {
    "id": "di6-sa-2",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total number of offers received by placed students of the Engineering discipline?",
    "answerText": "1020",
    "explanation": "Key Concept: Offers per placed student multiplies the placed count, which itself needed two percentage steps.\nStep-by-Step Solution: 80% of 1200 appeared = 960; 85% of those placed = 816. At 1.25 offers each that is 1020 offers.\nExam Trap: Multiplying offers per student by the batch size instead of the placed count overstates the total.",
    "shortcut": "816 x 1.25.",
    "trap": "Using the graduate count as the base for offers.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di6-sa-3": {
    "id": "di6-sa-3",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which discipline had the highest placement rate - that is, the highest proportion of its graduating batch that was placed - and what was that rate as a percentage, rounded to one decimal place? Answer with the percentage only.",
    "answerText": "82.7",
    "explanation": "Key Concept: The rate over the *whole batch* compounds the two stated percentages; it is not the stated placed-of-appeared figure.\nStep-by-Step Solution: Engineering 816/1200 = 68.0%; Management 496/600 = 82.7%; Science 388/900 = 43.1%; Commerce 357/1100 = 32.5%; Design 153/200 = 76.5%. Management leads at 82.7%.\nExam Trap: Management also has the highest placed-of-appeared figure (92%), so the ranking happens to agree - but Design, at 90% of appeared, falls to 76.5% of its batch because only 85% of its graduates appeared.",
    "shortcut": "Multiply the two percentages, then compare across disciplines.",
    "trap": "Quoting the stated placed percentage instead of the batch rate.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di6-sa-4": {
    "id": "di6-sa-4",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Highest package in Management exceeded the highest package in Commerce by what percentage? (one decimal place)",
    "answerText": "166.7",
    "explanation": "Key Concept: A percentage *increase* uses the smaller figure as the base.\nStep-by-Step Solution: The gap is 32.0 - 12.0 = 20.0 lakh. As a percentage of the Commerce figure that is 20.0/12.0 = 166.7%.\nExam Trap: Dividing by the Management figure instead gives 62.5%, which is the percentage by which Commerce is below Management - a different question.",
    "shortcut": "20 / 12.",
    "trap": "Dividing the gap by the larger figure.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di6-sa-5": {
    "id": "di6-sa-5",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "What was the total number of placed students across all five disciplines?",
    "answerText": "2210",
    "explanation": "Key Concept: A five-step sum, each step being the two-percentage cascade - the batch rate is useful for ranking but the counts still have to be added.\nStep-by-Step Solution: Placed counts are Engineering 816, Management 496, Science 388, Commerce 357, Design 153. Total = 2210.\nExam Trap: Summing only the appeared counts gives 2760, which answers a different question and is the figure most often reported by mistake.",
    "shortcut": "Add the five placed counts from the previous step.",
    "trap": "Summing those who appeared instead of those who were placed.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "AVERAGE"
    ]
  },
  "di6-sa-6": {
    "id": "di6-sa-6",
    "section": "QADI",
    "qtype": "sa",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Placed students of Science were what percentage of the placed students of Engineering? (nearest integer)",
    "answerText": "48",
    "explanation": "Key Concept: A ratio of two cascaded counts, so both cascades must be run first.\nStep-by-Step Solution: Science placed 388; Engineering placed 816. So 388/816 = 47.5%, i.e. 48%.\nExam Trap: Science has 900 graduates against Engineering's 1200, so an answer near 50% looks plausible; the percentages applied along the way pull it lower.",
    "shortcut": "388 / 816.",
    "trap": "Comparing graduate counts instead of placed counts.",
    "passage": "A university reported, for each discipline, its graduating batch, the share who appeared for placements, the share of those who were placed, and the offers each placed student received.\n\nDiscipline | Graduates | Appeared | Placed | Offers per placed student | Highest package (lakh) | Median package (lakh)\nEngineering | 1200 | 80% | 85% | 1.25 | 46.0 | 12.0\nManagement | 600 | 90% | 92% | 1.75 | 32.0 | 16.5\nScience | 900 | 60% | 72% | 1.5 | 18.0 | 6.5\nCommerce | 1100 | 50% | 65% | 2.0 | 12.0 | 4.5\nDesign | 200 | 85% | 90% | 2.0 | 24.0 | 8.0\n\nThe placed percentage applies to those who appeared, not to the whole batch.",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di6-mcq-1": {
    "id": "di6-mcq-1",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Which city processed the greatest quantity of waste?",
    "options": [
      "A",
      "B",
      "D",
      "E"
    ],
    "answer": 2,
    "explanation": "Key Concept: Processed tonnage is a product of the generated figure and two percentages, so the city that generates the most is the natural first guess - and here it is right, but only because it clears both rates.\nStep-by-Step Solution: A 1386; B 1785; C 624; D 2592; E 1296; F 126. D processes the most at 2592 tonnes.\nExam Trap: E has the best process rate of any city (90% of segregated, 72% overall) on the second-smallest volume, so it is fifth by tonnage processed.",
    "shortcut": "Compute the two-stage product for each city.",
    "trap": "Picking the city with the highest processing percentage.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "RANK"
    ]
  },
  "di6-mcq-2": {
    "id": "di6-mcq-2",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Waste processed in city E was what percentage of the waste it generated?",
    "options": [
      "80.0%",
      "72.0%",
      "90.0%",
      "170.0%"
    ],
    "answer": 1,
    "explanation": "Key Concept: Two percentages in cascade compound; they do not add.\nStep-by-Step Solution: E segregates 80% of 1800 = 1440 tonnes, and processes 90% of that = 1296 tonnes. Against the 1800 generated, that is 72.0%.\nExam Trap: Adding 80 and 90 gives 170, which is meaningless; taking either figure alone answers a question about one stage rather than both.",
    "shortcut": "0.80 x 0.90.",
    "trap": "Adding the two percentages instead of multiplying them.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "PERCENT"
    ]
  },
  "di6-mcq-3": {
    "id": "di6-mcq-3",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "How many cities processed more than half of the waste they generated?",
    "options": [
      "3",
      "1",
      "4",
      "2"
    ],
    "answer": 3,
    "explanation": "Key Concept: The two percentages must be compounded for every city before the threshold can be tested; neither column alone decides it.\nStep-by-Step Solution: Overall processing rates are A 33.0%, B 57.6%, C 24.0%, D 48.0%, E 72.0%, F 14.0%. Only B (57.6%) and E (72.0%) clear 50%, so the count is 2.\nExam Trap: City A segregates 55% and processes 60% of it, which lands at 33.0% - each figure is above half of its own base but the product is not.",
    "shortcut": "Multiply the two rates and compare with 50%.",
    "trap": "Comparing one column against 50% instead of the product.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "COUNT"
    ]
  },
  "di6-mcq-4": {
    "id": "di6-mcq-4",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Waste sent to landfill by city A exceeded that sent to landfill by city F by how many tonnes per day?",
    "options": [
      "2,040",
      "2,814",
      "774",
      "3,300"
    ],
    "answer": 0,
    "explanation": "Key Concept: Landfill is a derived quantity - generated minus processed - for each city before the difference is taken.\nStep-by-Step Solution: A landfills 4200 - 1386 = 2814 tonnes. F landfills 900 - 126 = 774 tonnes. The difference is 2040.\nExam Trap: Subtracting the generated figures alone gives 3300, which assumes neither city processes anything.",
    "shortcut": "Landfill = generated minus processed, for each city.",
    "trap": "Differencing the generated totals and ignoring processing.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  },
  "di6-mcq-5": {
    "id": "di6-mcq-5",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "If city C raised its segregation share to 60% while its processing rate stayed the same, the waste it processed would rise by",
    "options": [
      "624 tonnes per day",
      "936 tonnes per day",
      "156 tonnes per day",
      "312 tonnes per day"
    ],
    "answer": 2,
    "explanation": "Key Concept: Raising the first rate lifts the base the second rate acts on, so the gain is only part of the extra segregated tonnage.\nStep-by-Step Solution: C now segregates 1248 tonnes and processes 624. At 60% it would segregate 1560 tonnes and process 780, a rise of 156 tonnes.\nExam Trap: The extra segregated waste is 312 tonnes, but only 50% of it is processed, so answering with the segregation gain overstates the processing gain twofold.",
    "shortcut": "Reprocess at the new segregation share, then subtract.",
    "trap": "Reporting the extra segregated tonnage as the extra processed tonnage.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "PERTURB"
    ]
  },
  "di6-mcq-6": {
    "id": "di6-mcq-6",
    "section": "QADI",
    "qtype": "mcq",
    "topic": "Data Interpretation",
    "difficulty": "IPMAT Indore - exam standard",
    "prompt": "Waste processed by B was what percentage of waste processed by D?",
    "options": [
      "68.9%",
      "145.2%",
      "57.4%",
      "48.0%"
    ],
    "answer": 0,
    "explanation": "Key Concept: Both processed figures must be computed first; neither the generated ratio nor either city's rate is the answer.\nStep-by-Step Solution: B processes 1785 tonnes, D processes 2592, so 1785/2592 = 68.9%.\nExam Trap: The generated ratio is 57.4%, and D's own overall processing rate is 48.0% - both are offered because both are the natural wrong turn.",
    "shortcut": "1785 / 2592.",
    "trap": "Quoting one city's processing rate as a ratio between cities.",
    "passage": "Six cities reported the municipal solid waste they generate each day, the share that is segregated at source, and the share of the segregated waste that is processed. Waste that is generated but not processed goes to landfill.\n\nCity | Waste generated (tonnes/day) | Segregated at source | Processed of segregated\nA | 4200 | 55% | 60%\nB | 3100 | 72% | 80%\nC | 2600 | 48% | 50%\nD | 5400 | 64% | 75%\nE | 1800 | 80% | 90%\nF | 900 | 35% | 40%",
    "tags": [
      "Data Interpretation",
      "RATIO"
    ]
  }
};

  var SETS = [
  {
    "id": "di-sectional-01",
    "title": "DI Sectional 01 \u2014 Applications & Railway Zones",
    "subtitle": "Two charts of applications and shortlist rates, then six zones of punctuality",
    "note": "First data set is a bar chart of applications with a second table of shortlist rates: a column total, a row total, a two-cell difference, a rank across column totals, a percentage applied row by row and a group ratio. Second data set derives the late column from the two given columns, then asks for a share of late trains, a difference, a count above a threshold, a perturbation at constant punctuality and a pooled percentage.",
    "durationMin": 19,
    "ids": [
      "di1-sa-1",
      "di1-sa-2",
      "di1-sa-3",
      "di1-sa-4",
      "di1-sa-5",
      "di1-sa-6",
      "di1-mcq-1",
      "di1-mcq-2",
      "di1-mcq-3",
      "di1-mcq-4",
      "di1-mcq-5",
      "di1-mcq-6"
    ],
    "first": "Applications to four institutes",
    "second": "Trains run and on time, six zones"
  },
  {
    "id": "di-sectional-02",
    "title": "DI Sectional 02 \u2014 Generation & Retail Formats",
    "subtitle": "Capacity converted through a load factor, then revenue per store and per square foot",
    "note": "First data set converts installed capacity through a plant load factor and then through auxiliary consumption - the same two-stage conversion the source library uses - before ranking on delivered output and taking a ratio between two converted values. Second data set is the retail table where the ranking flips: the largest revenue has neither the highest revenue per store nor the highest revenue per square foot, and one channel has no stores at all.",
    "durationMin": 19,
    "ids": [
      "di2-sa-1",
      "di2-sa-2",
      "di2-sa-3",
      "di2-sa-4",
      "di2-sa-5",
      "di2-sa-6",
      "di2-mcq-1",
      "di2-mcq-2",
      "di2-mcq-3",
      "di2-mcq-4",
      "di2-mcq-5",
      "di2-mcq-6"
    ],
    "first": "Installed capacity and load factors",
    "second": "Revenue, stores and floor area"
  },
  {
    "id": "di-sectional-03",
    "title": "DI Sectional 03 \u2014 Hospital & Monsoon",
    "subtitle": "A pie of patients against bed days, then rainfall departures and reservoir storage",
    "note": "First data set is a pie needing the stated total before it yields counts, then pooled and per-department rates against a bed count - the difference between an average of averages and a pooled average is the whole item. Second data set measures each state against its own normal, so the largest shortfall in millimetres is not the largest departure, and storage has to be converted to volume before two states can be compared.",
    "durationMin": 19,
    "ids": [
      "di3-sa-1",
      "di3-sa-2",
      "di3-sa-3",
      "di3-sa-4",
      "di3-sa-5",
      "di3-sa-6",
      "di3-mcq-1",
      "di3-mcq-2",
      "di3-mcq-3",
      "di3-mcq-4",
      "di3-mcq-5",
      "di3-mcq-6"
    ],
    "first": "Patients and bed days",
    "second": "Rainfall against normal, reservoir storage"
  },
  {
    "id": "di-sectional-04",
    "title": "DI Sectional 04 \u2014 Agriculture & Telecom",
    "subtitle": "Area against yield by crop, then subscribers against ARPU",
    "note": "First data set is the classic area x yield grid: the best yield is not the largest output, and the ranking changes when the crop row changes. Second data set makes revenue a product of two columns, so the circle with the highest ARPU earns least; the counting item intersects two conditions rather than adding them, and the perturbation multiplies 0.75 by 1.20 rather than subtracting.",
    "durationMin": 19,
    "ids": [
      "di4-sa-1",
      "di4-sa-2",
      "di4-sa-3",
      "di4-sa-4",
      "di4-sa-5",
      "di4-sa-6",
      "di4-mcq-1",
      "di4-mcq-2",
      "di4-mcq-3",
      "di4-mcq-4",
      "di4-mcq-5",
      "di4-mcq-6"
    ],
    "first": "Area by crop and yield per hectare",
    "second": "Subscribers and average revenue per user"
  },
  {
    "id": "di-sectional-05",
    "title": "DI Sectional 05 \u2014 Port Cargo & Vehicles",
    "subtitle": "Tonnage against rate per tonne, then a dual-pie production mix",
    "note": "First data set prices four cargo categories at four rates, so the port handling the most tonnage is not the port earning the most; inside one category a shared rate lets the tonnages be compared directly, and across categories it does not. Second data set is a dual pie on a stated total, where the revenue share of a type differs from its production share and the average price has to be weighted by volume.",
    "durationMin": 19,
    "ids": [
      "di5-sa-1",
      "di5-sa-2",
      "di5-sa-3",
      "di5-sa-4",
      "di5-sa-5",
      "di5-sa-6",
      "di5-mcq-1",
      "di5-mcq-2",
      "di5-mcq-3",
      "di5-mcq-4",
      "di5-mcq-5",
      "di5-mcq-6"
    ],
    "first": "Cargo tonnage and revenue per tonne",
    "second": "Production by type and by fuel"
  },
  {
    "id": "di-sectional-06",
    "title": "DI Sectional 06 \u2014 Placements & Municipal Waste",
    "subtitle": "Two percentages in sequence, twice: placements, then segregation and processing",
    "note": "Both data sets turn on a percentage cascade, which is the device the advanced source uses most: the placement rate over a whole batch compounds appeared and placed, and the overall processing rate compounds segregation and processing. In each case the stated single figure is offered as an option, because reading one stage as the whole is the error the item is built to catch.",
    "durationMin": 19,
    "ids": [
      "di6-sa-1",
      "di6-sa-2",
      "di6-sa-3",
      "di6-sa-4",
      "di6-sa-5",
      "di6-sa-6",
      "di6-mcq-1",
      "di6-mcq-2",
      "di6-mcq-3",
      "di6-mcq-4",
      "di6-mcq-5",
      "di6-mcq-6"
    ],
    "first": "Graduates, appeared, placed, offers",
    "second": "Waste generated, segregated, processed"
  }
];

  /* ---------------------------------------------------------------------
   * Merge. Additive only: an id that already exists is left untouched.
   * ------------------------------------------------------------------- */
  var added = 0;
  for (var qid in BANK) {
    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;
    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }
  }

  DATA.practice = DATA.practice || [];
  var stream = null;
  for (var i = 0; i < DATA.practice.length; i++) {
    if (DATA.practice[i].stream === 'LRDI') { stream = DATA.practice[i]; break; }
  }
  if (!stream) {
    stream = { id: 'lrdi', stream: 'LRDI', title: 'Logic & Data Interpretation', groups: [] };
    DATA.practice.push(stream);
  }
  stream.groups = stream.groups || [];

  var GROUP = "Data Interpretation \u2014 12-Question Sectional Sets";
  var BLURB = "Two data sets per paper: six typed answers on the first, six options on the second. 19 minutes, +4 / \u22121, short answers carry no penalty.";

  // Appended last, so the five topic areas keep the order students already know.
  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = { group: GROUP, blurb: BLURB, items: [] };
    stream.groups.push(shelf);
  }

  SETS.forEach(function (set) {
    var exists = shelf.items.some(function (it) { return it.id === set.id; });
    if (exists) return;
    shelf.items.push({
      id: set.id,
      kind: 'practice',
      shortSectional: true,
      blocks: ['di'],
      stream: 'LRDI',
      title: set.title,
      subtitle: set.subtitle,
      questionCount: set.ids.length,
      durationMin: set.durationMin,
      subject: 'LRDI',
      category: 'LRDI',
      subcategory: 'Data interpretation',
      // Becomes the topic chip; topicKey() truncates past 34 characters.
      subtopicGroup: 'Sectional Set',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: set.note,
      difficulty: 'IPMAT Indore level \u00b7 DI sectional \u00b7 6 SA + 6 MCQ',
      // Two sections, declared in exam order, so the block reads SA first and
      // MCQ second the way a candidate would meet it.
      sections: [
        {
          key: 'sa',
          short: 'SA',
          label: set.first,
          qtype: 'sa',
          count: 6,
          durationMin: set.durationMin,
          questionIds: set.ids.slice(0, 6)
        },
        {
          key: 'mcq',
          short: 'MCQ',
          label: set.second,
          qtype: 'mcq',
          count: 6,
          durationMin: set.durationMin,
          questionIds: set.ids.slice(6)
        }
      ]
    });
  });

  // Exposed for the content probe: what this file actually contributed, so a
  // silent failure to merge is visible rather than an empty shelf.
  window.ORBIT_DI_SECTIONALS = { sets: SETS.length, questions: added };
})();
