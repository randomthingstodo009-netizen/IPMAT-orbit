/*
 * ORBIT DI — ten 18-question papers and three 6-question drills
 *
 * Built from the IPMAT Indore 2026 paper in Drive (Q41-45, the nutrition
 * caselet: a grid with a requirement row, asked for thresholds, minimum
 * servings and shortfalls), from the IMS Advanced DI library (count with two
 * conditions, "the minimum is at most", chart times distribution, composite
 * cost) and from the Mains Mixed DI library (rank on a derived total, a
 * stated total in the stem, the perturbation item).
 *
 * Every answer was computed from the table printed in the question stem by
 * tools/di_sets/, and tools/di_sets/verify.py re-parses that printed table
 * and re-derives every key with its own arithmetic. The data is synthetic;
 * no source figure is reproduced.
 *
 * This file replaces the six 12-question DI sectionals, which were withdrawn
 * as not exam-standard. It is otherwise additive: it appends two shelves to
 * Practice -> LRDI and pushes papers into them.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build
  DATA.bank = DATA.bank || {};

  var BANK = {
 "di18-01-q01": {
  "id": "di18-01-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Households for D1 is",
  "options": [
   "286",
   "74",
   "640",
   "420"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Households is on row D1 and column Households, and the grid reads 420 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q02": {
  "id": "di18-01-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many per month did D1 exceed D2 in Complaints?",
  "options": [
   "184",
   "276",
   "223",
   "230"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D1 reads 640 and D2 reads 410 in Complaints, so the gap is 230.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q03": {
  "id": "di18-01-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which District had the highest Complaints?",
  "options": [
   "D3",
   "D4",
   "D5",
   "D1"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: D3 reads 890 and D4 reads 310, so the highest is D3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q04": {
  "id": "di18-01-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Households rise from D2 to D3?",
  "options": [
   "75.6%",
   "80.6%",
   "44.4%",
   "85.6%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: D2 reads 310 and D3 reads 560, a rise of 250, which is 80.6% of 310.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q05": {
  "id": "di18-01-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Connected recorded across all 5 districts did D1 account for? (Give one decimal place.)",
  "options": [
   "75.2%",
   "14.9%",
   "24.8%",
   "20.1%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. D1 contributed 286 out of 1151.\nStep-by-Step Solution: 286 divides by 1151, giving 24.8%.\nExam Trap: Dividing by the row total of D1 (1420) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D1 (1420) answers a different question.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q06": {
  "id": "di18-01-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Households to the total Connected across all rows is closest to",
  "options": [
   "1.50",
   "0.67",
   "2.50",
   "3.01"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Households totals 1730 and Connected totals 1151, so the ratio is 1.50.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Households",
      "Connected",
      "Speed",
      "Complaints"
     ],
     "rows": [
      [
       "D1",
       "420",
       "286",
       "74",
       "640"
      ],
      [
       "D2",
       "310",
       "172",
       "58",
       "410"
      ],
      [
       "D3",
       "560",
       "418",
       "86",
       "890"
      ],
      [
       "D4",
       "180",
       "94",
       "62",
       "310"
      ],
      [
       "D5",
       "260",
       "181",
       "71",
       "520"
      ]
     ],
     "alt": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month: 5 rows over the columns Households, Connected, Speed, Complaints.",
     "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
    },
    "caption": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Households",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Connected",
       "values": [
        286,
        172,
        418,
        94,
        181
       ]
      }
     ],
     "unit": "",
     "axis": "Households and Connected",
     "rows": [
      [
       "D1",
       420,
       286
      ],
      [
       "D2",
       310,
       172
      ],
      [
       "D3",
       560,
       418
      ],
      [
       "D4",
       180,
       94
      ],
      [
       "D5",
       260,
       181
      ]
     ],
     "alt": "Households against Connected, district by districts, as bars.",
     "caption": "Households and Connected for each district."
    }
   }
  ]
 },
 "di18-01-q07": {
  "id": "di18-01-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Carbon to the total Manganese across all rows is closest to",
  "options": [
   "2.07",
   "0.48",
   "3.07",
   "4.13"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Carbon totals 62 and Manganese totals 30, so the ratio is 2.07.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q08": {
  "id": "di18-01-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Carbon recorded across all 5 alloys did A2 account for? (Give one decimal place.)",
  "options": [
   "12.9%",
   "22.2%",
   "87.1%",
   "32.3%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. A2 contributed 8 out of 62.\nStep-by-Step Solution: 8 divides by 62, giving 12.9%.\nExam Trap: Dividing by the row total of A2 (36) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of A2 (36) answers a different question.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q09": {
  "id": "di18-01-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many pts did A4 exceed A1 in Manganese?",
  "options": [
   "8",
   "4",
   "2",
   "6"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: A4 reads 8 and A1 reads 4 in Manganese, so the gap is 4.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q10": {
  "id": "di18-01-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Chromium for A1 is",
  "options": [
   "12",
   "4",
   "2",
   "18"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Chromium is on row A1 and column Chromium, and the grid reads 18 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q11": {
  "id": "di18-01-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Alloy had the largest total across the other 3 elements combined, with Nickel left out?",
  "options": [
   "A1",
   "A2",
   "A3",
   "A4"
  ],
  "answer": 2,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Nickel.\nStep-by-Step Solution: A3 totals 46 once Nickel is excluded; the next best is A4 at 38.\nExam Trap: A5 has the largest printed Nickel and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "A5 has the largest printed Nickel and still is not the answer, because that column is the one being left out.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:rank_on_derived"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q12": {
  "id": "di18-01-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only A1 is used, what is the smallest number of units of A1 that still meets every requirement shown?",
  "options": [
   "15",
   "25",
   "18",
   "20"
  ],
  "answer": 3,
  "explanation": "Key Concept: The binding requirement is the largest single-item demand, because one serving count has to clear all of them at once.\nStep-by-Step Solution: One units of A1 gives Carbon 12, Manganese 4, Nickel 2, Chromium 18. The units needed are Carbon needs 8, Manganese needs 8, Nickel needs 20, Chromium needs 6, so the plan needs 20.\nExam Trap: Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "shortcut": "Take the ceiling of requirement divided by per-serving amount, per nutrient, and keep the biggest.",
  "trap": "Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "BOUND",
   "device:one_item_servings"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Alloy",
      "Carbon",
      "Manganese",
      "Nickel",
      "Chromium"
     ],
     "rows": [
      [
       "A1",
       "12",
       "4",
       "2",
       "18"
      ],
      [
       "A2",
       "8",
       "6",
       "10",
       "12"
      ],
      [
       "A3",
       "20",
       "2",
       "4",
       "24"
      ],
      [
       "A4",
       "16",
       "8",
       "6",
       "14"
      ],
      [
       "A5",
       "6",
       "10",
       "14",
       "8"
      ],
      [
       "Required",
       "90",
       "30",
       "40",
       "100"
      ]
     ],
     "alt": "A foundry holds five alloys: 6 rows over the columns Carbon, Manganese, Nickel, Chromium.",
     "caption": "A foundry holds five alloys."
    },
    "caption": "A foundry holds five alloys."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Carbon",
       "values": [
        12,
        8,
        20,
        16,
        6
       ]
      },
      {
       "name": "Manganese",
       "values": [
        4,
        6,
        2,
        8,
        10
       ]
      }
     ],
     "unit": "",
     "axis": "Carbon and Manganese",
     "rows": [
      [
       "A1",
       12,
       4
      ],
      [
       "A2",
       8,
       6
      ],
      [
       "A3",
       20,
       2
      ],
      [
       "A4",
       16,
       8
      ],
      [
       "A5",
       6,
       10
      ]
     ],
     "alt": "Carbon against Manganese, alloy by alloys, as bars.",
     "caption": "Carbon and Manganese for each alloy."
    }
   }
  ]
 },
 "di18-01-q13": {
  "id": "di18-01-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total airlines for A1 was",
  "options": [
   "7790",
   "5619",
   "10037",
   "3413"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: A1 reads 4200 + 3520 + 28 + 42 across its 4 columns, which sums to 7790.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-01-q14": {
  "id": "di18-01-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Airline had the lowest Seats?",
  "options": [
   "A5",
   "A2",
   "A4",
   "A1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: A4 reads 1800 and A3 reads 5600, so the lowest is A4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-01-q15": {
  "id": "di18-01-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Filled for A1 is",
  "options": [
   "3520",
   "4200",
   "28",
   "42"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Filled is on row A1 and column Filled, and the grid reads 3520 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-01-q16": {
  "id": "di18-01-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many flights did A1 exceed A5 in Cancelled?",
  "options": [
   "6",
   "12",
   "7",
   "9"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: A1 reads 42 and A5 reads 33 in Cancelled, so the gap is 9.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-01-q17": {
  "id": "di18-01-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Seats rise from A2 to A3?",
  "options": [
   "44.4%",
   "85.6%",
   "75.6%",
   "80.6%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: A2 reads 3100 and A3 reads 5600, a rise of 2500, which is 80.6% of 3100.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-01-q18": {
  "id": "di18-01-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the airlines by Seats from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "A5 and A4",
   "A3 and A1",
   "A1 and A2",
   "A2 and A5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is A3 (5600), A1 (4200), A2 (3100), A5 (2600), A4 (1800); the largest step down is A3 to A1 at 1400.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Airline",
      "Seats",
      "Filled",
      "Aircraft",
      "Cancelled"
     ],
     "rows": [
      [
       "A1",
       "4200",
       "3520",
       "28",
       "42"
      ],
      [
       "A2",
       "3100",
       "2480",
       "21",
       "18"
      ],
      [
       "A3",
       "5600",
       "4340",
       "36",
       "61"
      ],
      [
       "A4",
       "1800",
       "1590",
       "14",
       "9"
      ],
      [
       "A5",
       "2600",
       "2010",
       "19",
       "33"
      ]
     ],
     "alt": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled: 5 rows over the columns Seats, Filled, Aircraft, Cancelled.",
     "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
    },
    "caption": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "A1",
      "A2",
      "A3",
      "A4",
      "A5"
     ],
     "series": [
      {
       "name": "Cancelled",
       "values": [
        42,
        18,
        61,
        9,
        33
       ]
      }
     ],
     "unit": "",
     "axis": "Cancelled",
     "rows": [
      [
       "A1",
       42
      ],
      [
       "A2",
       18
      ],
      [
       "A3",
       61
      ],
      [
       "A4",
       9
      ],
      [
       "A5",
       33
      ]
     ],
     "alt": "Cancelled, airline by airlines, as bars.",
     "caption": "Cancelled for each airline."
    }
   }
  ]
 },
 "di18-02-q01": {
  "id": "di18-02-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Generated rise from W2 to W3?",
  "options": [
   "61.1%",
   "75.8%",
   "65.8%",
   "70.8%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: W2 reads 240 and W3 reads 410, a rise of 170, which is 70.8% of 240.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q02": {
  "id": "di18-02-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Segregated for W5 is",
  "options": [
   "170",
   "68",
   "203",
   "290"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Segregated is on row W5 and column Segregated, and the grid reads 203 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q03": {
  "id": "di18-02-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total wards for W5 was",
  "options": [
   "945",
   "731",
   "766",
   "617"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: W5 reads 290 + 203 + 170 + 68 across its 4 columns, which sums to 731.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q04": {
  "id": "di18-02-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Segregated recorded across all 5 wards did W3 account for? (Give one decimal place.)",
  "options": [
   "23.1%",
   "21.7%",
   "76.9%",
   "13.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. W3 contributed 205 out of 887.\nStep-by-Step Solution: 205 divides by 887, giving 23.1%.\nExam Trap: Dividing by the row total of W3 (945) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of W3 (945) answers a different question.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q05": {
  "id": "di18-02-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Landfill over the 5 wards, to the nearest whole number, is",
  "options": [
   "97",
   "100",
   "87",
   "172"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 484 over 5 rows, so the mean is 97.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q06": {
  "id": "di18-02-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many t did W1 exceed W4 in Processed?",
  "options": [
   "43",
   "49",
   "45",
   "46"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: W1 reads 142 and W4 reads 96 in Processed, so the gap is 46.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Ward",
      "Generated",
      "Segregated",
      "Processed",
      "Landfill"
     ],
     "rows": [
      [
       "W1",
       "320",
       "186",
       "142",
       "118"
      ],
      [
       "W2",
       "240",
       "172",
       "131",
       "74"
      ],
      [
       "W3",
       "410",
       "205",
       "158",
       "172"
      ],
      [
       "W4",
       "180",
       "121",
       "96",
       "52"
      ],
      [
       "W5",
       "290",
       "203",
       "170",
       "68"
      ]
     ],
     "alt": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill: 5 rows over the columns Generated, Segregated, Processed, Landfill.",
     "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
    },
    "caption": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "W1",
      "W2",
      "W3",
      "W4",
      "W5"
     ],
     "series": [
      {
       "name": "Generated",
       "values": [
        320,
        240,
        410,
        180,
        290
       ]
      },
      {
       "name": "Segregated",
       "values": [
        186,
        172,
        205,
        121,
        203
       ]
      }
     ],
     "unit": "",
     "axis": "Generated and Segregated",
     "rows": [
      [
       "W1",
       320,
       186
      ],
      [
       "W2",
       240,
       172
      ],
      [
       "W3",
       410,
       205
      ],
      [
       "W4",
       180,
       121
      ],
      [
       "W5",
       290,
       203
      ]
     ],
     "alt": "Generated against Segregated, ward by wards, as bars.",
     "caption": "Generated and Segregated for each ward."
    }
   }
  ]
 },
 "di18-02-q07": {
  "id": "di18-02-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Cost to the total Revenue across all rows is closest to",
  "options": [
   "1.50",
   "1.67",
   "1.34",
   "0.67"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Cost totals 247 and Revenue totals 370, so the ratio is 0.67.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q08": {
  "id": "di18-02-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Counter had the highest Plates?",
  "options": [
   "C1",
   "C2",
   "C3",
   "C4"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: C3 reads 1120 and C4 reads 420, so the highest is C3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q09": {
  "id": "di18-02-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Plates for C5 is",
  "options": [
   "740",
   "47",
   "71",
   "27"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Plates is on row C5 and column Plates, and the grid reads 740 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q10": {
  "id": "di18-02-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Plates rise from C4 to C5?",
  "options": [
   "81.2%",
   "71.2%",
   "76.2%",
   "75.0%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: C4 reads 420 and C5 reads 740, a rise of 320, which is 76.2% of 420.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q11": {
  "id": "di18-02-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the counters by Cost from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "C1 and C3",
   "C2 and C5",
   "C4 and C2",
   "C5 and C1"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is C4 (64), C2 (56), C5 (47), C1 (42), C3 (38); the largest step down is C2 to C5 at 9.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q12": {
  "id": "di18-02-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many counters is Plates at least 30% of the row total, and Waste at least 30% of the same row total?",
  "options": [
   "1",
   "2",
   "3",
   "0"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: C1 has 85.7% and 3.4%; C2 has 80.5% and 2.6%; C3 has 88.4% and 3.8%; C4 has 71.4% and 2.0%; C5 has 83.6% and 3.1%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "COUNT",
   "device:twin_condition"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Counter",
      "Plates",
      "Cost",
      "Revenue",
      "Waste"
     ],
     "rows": [
      [
       "C1",
       "860",
       "42",
       "68",
       "34"
      ],
      [
       "C2",
       "640",
       "56",
       "78",
       "21"
      ],
      [
       "C3",
       "1120",
       "38",
       "61",
       "48"
      ],
      [
       "C4",
       "420",
       "64",
       "92",
       "12"
      ],
      [
       "C5",
       "740",
       "47",
       "71",
       "27"
      ]
     ],
     "alt": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted: 5 rows over the columns Plates, Cost, Revenue, Waste.",
     "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
    },
    "caption": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        42,
        56,
        38,
        64,
        47
       ]
      },
      {
       "name": "Revenue",
       "values": [
        68,
        78,
        61,
        92,
        71
       ]
      }
     ],
     "unit": "",
     "axis": "Cost and Revenue",
     "rows": [
      [
       "C1",
       42,
       68
      ],
      [
       "C2",
       56,
       78
      ],
      [
       "C3",
       38,
       61
      ],
      [
       "C4",
       64,
       92
      ],
      [
       "C5",
       47,
       71
      ]
     ],
     "alt": "Cost against Revenue, counter by counters, as bars.",
     "caption": "Cost and Revenue for each counter."
    }
   }
  ]
 },
 "di18-02-q13": {
  "id": "di18-02-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k did N2 exceed N4 in Policies?",
  "options": [
   "130",
   "104",
   "156",
   "121"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: N2 reads 310 and N4 reads 180 in Policies, so the gap is 130.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-02-q14": {
  "id": "di18-02-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Insurer had the highest Policies?",
  "options": [
   "N2",
   "N3",
   "N1",
   "N5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: N3 reads 560 and N4 reads 180, so the highest is N3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-02-q15": {
  "id": "di18-02-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Claims rise from N2 to N3?",
  "options": [
   "73.4%",
   "78.4%",
   "41.5%",
   "83.4%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: N2 reads 74 and N3 reads 132, a rise of 58, which is 78.4% of 74.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-02-q16": {
  "id": "di18-02-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Settled recorded across all 5 insurers did N2 account for? (Give one decimal place.)",
  "options": [
   "18.3%",
   "3.5%",
   "81.7%",
   "33.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. N2 contributed 66 out of 360.\nStep-by-Step Solution: 66 divides by 360, giving 18.3%.\nExam Trap: Dividing by the row total of N2 (1890) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of N2 (1890) answers a different question.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-02-q17": {
  "id": "di18-02-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Policies to the total Claims across all rows is closest to",
  "options": [
   "5.31",
   "8.63",
   "4.31",
   "0.23"
  ],
  "answer": 2,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Policies totals 1730 and Claims totals 401, so the ratio is 4.31.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-02-q18": {
  "id": "di18-02-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the insurers by Claims from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "N1 and N2",
   "N2 and N5",
   "N5 and N4",
   "N3 and N1"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is N3 (132), N1 (96), N2 (74), N5 (58), N4 (41); the largest step down is N3 to N1 at 36.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Insurer",
      "Policies",
      "Premium",
      "Claims",
      "Settled"
     ],
     "rows": [
      [
       "N1",
       "420",
       "1860",
       "96",
       "88"
      ],
      [
       "N2",
       "310",
       "1440",
       "74",
       "66"
      ],
      [
       "N3",
       "560",
       "2380",
       "132",
       "121"
      ],
      [
       "N4",
       "180",
       "760",
       "41",
       "36"
      ],
      [
       "N5",
       "260",
       "1120",
       "58",
       "49"
      ]
     ],
     "alt": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled: 5 rows over the columns Policies, Premium, Claims, Settled.",
     "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
    },
    "caption": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "N1",
      "N2",
      "N3",
      "N4",
      "N5"
     ],
     "series": [
      {
       "name": "Policies",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      },
      {
       "name": "Claims",
       "values": [
        96,
        74,
        132,
        41,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Policies and Claims",
     "rows": [
      [
       "N1",
       420,
       96
      ],
      [
       "N2",
       310,
       74
      ],
      [
       "N3",
       560,
       132
      ],
      [
       "N4",
       180,
       41
      ],
      [
       "N5",
       260,
       58
      ]
     ],
     "alt": "Policies against Claims, insurer by insurers, as bars.",
     "caption": "Policies and Claims for each insurer."
    }
   }
  ]
 },
 "di18-03-q01": {
  "id": "di18-03-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Plant had the lowest Auxiliary?",
  "options": [
   "P4",
   "P1",
   "P2",
   "P5"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: P4 reads 6 and P3 reads 11, so the lowest is P4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q02": {
  "id": "di18-03-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Capacity for P5 is",
  "options": [
   "8",
   "35",
   "950",
   "74"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Capacity is on row P5 and column Capacity, and the grid reads 950 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q03": {
  "id": "di18-03-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Auxiliary rise from P2 to P3?",
  "options": [
   "57.1%",
   "33.3%",
   "62.1%",
   "52.1%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: P2 reads 7 and P3 reads 11, a rise of 4, which is 57.1% of 7.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q04": {
  "id": "di18-03-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many pct did P1 exceed P5 in Load?",
  "options": [
   "7",
   "3",
   "4",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: P1 reads 78 and P5 reads 74 in Load, so the gap is 4.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q05": {
  "id": "di18-03-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Load over the 5 plants, to the nearest whole number, is",
  "options": [
   "88",
   "79",
   "80",
   "71"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 395 over 5 rows, so the mean is 79.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q06": {
  "id": "di18-03-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Load to the total Auxiliary across all rows is closest to",
  "options": [
   "0.10",
   "10.63",
   "19.27",
   "9.63"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Load totals 395 and Auxiliary totals 41, so the ratio is 9.63.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Capacity",
      "Load",
      "Auxiliary",
      "Outage"
     ],
     "rows": [
      [
       "P1",
       "1200",
       "78",
       "9",
       "40"
      ],
      [
       "P2",
       "800",
       "84",
       "7",
       "26"
      ],
      [
       "P3",
       "1500",
       "71",
       "11",
       "62"
      ],
      [
       "P4",
       "600",
       "88",
       "6",
       "18"
      ],
      [
       "P5",
       "950",
       "74",
       "8",
       "35"
      ]
     ],
     "alt": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage: 5 rows over the columns Capacity, Load, Auxiliary, Outage.",
     "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
    },
    "caption": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "P1",
      "P2",
      "P3",
      "P4",
      "P5"
     ],
     "series": [
      {
       "name": "Outage",
       "values": [
        40,
        26,
        62,
        18,
        35
       ]
      }
     ],
     "unit": "",
     "axis": "Outage",
     "rows": [
      [
       "P1",
       40
      ],
      [
       "P2",
       26
      ],
      [
       "P3",
       62
      ],
      [
       "P4",
       18
      ],
      [
       "P5",
       35
      ]
     ],
     "alt": "Outage, plant by plants, as bars.",
     "caption": "Outage for each plant."
    }
   }
  ]
 },
 "di18-03-q07": {
  "id": "di18-03-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Nitrogen rise from Wheat to Sugarcane?",
  "options": [
   "108.3%",
   "20.0%",
   "113.3%",
   "103.3%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Wheat reads 120 and Sugarcane reads 250, a rise of 130, which is 108.3% of 120.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q08": {
  "id": "di18-03-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total crops for Pulses was",
  "options": [
   "2245",
   "415",
   "1400",
   "715"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Pulses reads 300 + 25 + 30 + 60 across its 4 columns, which sums to 415.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q09": {
  "id": "di18-03-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Crop had the highest Seed?",
  "options": [
   "Wheat",
   "Paddy",
   "Cotton",
   "Sugarcane"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Wheat reads 100 and Cotton reads 20, so the highest is Wheat.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q10": {
  "id": "di18-03-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Labour for Wheat is",
  "options": [
   "120",
   "100",
   "45",
   "450"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Labour is on row Wheat and column Labour, and the grid reads 45 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q11": {
  "id": "di18-03-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the crops by Nitrogen from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Wheat and Cotton",
   "Cotton and Paddy",
   "Paddy and Pulses",
   "Sugarcane and Wheat"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Sugarcane (250), Wheat (120), Cotton (120), Paddy (100), Pulses (25); the largest step down is Sugarcane to Wheat at 130.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q12": {
  "id": "di18-03-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking one of each of the crops in turn, which of the inputs is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Water",
   "Nitrogen",
   "Seed",
   "Labour"
  ],
  "answer": 3,
  "explanation": "Key Concept: Every column is measured against its own requirement, so the column with the biggest total need not be the one closest to its target.\nStep-by-Step Solution: One of each totals Water 4450, Nitrogen 615, Labour 345, Seed 295, and against the requirements that is Water 178.0%, Nitrogen 205.0%, Labour 115.0%, Seed 118.0%, so Labour is the least satisfied.\nExam Trap: Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "shortcut": "Divide each column total by its requirement before comparing.",
  "trap": "Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:least_satisfied"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Water",
      "Nitrogen",
      "Labour",
      "Seed"
     ],
     "rows": [
      [
       "Paddy",
       "1200",
       "100",
       "60",
       "40"
      ],
      [
       "Wheat",
       "450",
       "120",
       "45",
       "100"
      ],
      [
       "Sugarcane",
       "1800",
       "250",
       "120",
       "75"
      ],
      [
       "Cotton",
       "700",
       "120",
       "90",
       "20"
      ],
      [
       "Pulses",
       "300",
       "25",
       "30",
       "60"
      ],
      [
       "Required",
       "2500",
       "300",
       "300",
       "250"
      ]
     ],
     "alt": "A district plan lists what one hectare of each crop consumes: 6 rows over the columns Water, Nitrogen, Labour, Seed.",
     "caption": "A district plan lists what one hectare of each crop consumes."
    },
    "caption": "A district plan lists what one hectare of each crop consumes."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Paddy",
      "Wheat",
      "Sugarcane",
      "Cotton",
      "Pulses"
     ],
     "series": [
      {
       "name": "Nitrogen",
       "values": [
        100,
        120,
        250,
        120,
        25
       ]
      },
      {
       "name": "Seed",
       "values": [
        40,
        100,
        75,
        20,
        60
       ]
      }
     ],
     "unit": "",
     "axis": "Nitrogen and Seed",
     "rows": [
      [
       "Paddy",
       100,
       40
      ],
      [
       "Wheat",
       120,
       100
      ],
      [
       "Sugarcane",
       250,
       75
      ],
      [
       "Cotton",
       120,
       20
      ],
      [
       "Pulses",
       25,
       60
      ]
     ],
     "alt": "Nitrogen against Seed, crop by crops, as bars.",
     "caption": "Nitrogen and Seed for each crop."
    }
   }
  ]
 },
 "di18-03-q13": {
  "id": "di18-03-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Records to the total Digitised across all rows is closest to",
  "options": [
   "3.01",
   "1.50",
   "0.67",
   "2.50"
  ],
  "answer": 1,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Records totals 173000 and Digitised totals 115100, so the ratio is 1.50.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-03-q14": {
  "id": "di18-03-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total collections for L4 was",
  "options": [
   "27828",
   "71858",
   "49072",
   "99684"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: L4 reads 18000 + 9400 + 420 + 8 across its 4 columns, which sums to 27828.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-03-q15": {
  "id": "di18-03-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many staff did L2 exceed L4 in Staff?",
  "options": [
   "2",
   "6",
   "4",
   "8"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: L2 reads 12 and L4 reads 8 in Staff, so the gap is 4.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-03-q16": {
  "id": "di18-03-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Queries over the 5 collections, to the nearest whole number, is",
  "options": [
   "911",
   "1860",
   "1012",
   "1010"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 5060 over 5 rows, so the mean is 1012.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-03-q17": {
  "id": "di18-03-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Records rise from L2 to L3?",
  "options": [
   "80.6%",
   "44.4%",
   "85.6%",
   "75.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: L2 reads 31000 and L3 reads 56000, a rise of 25000, which is 80.6% of 31000.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-03-q18": {
  "id": "di18-03-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the collections by Records from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "L1 and L2",
   "L2 and L5",
   "L5 and L4",
   "L3 and L1"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is L3 (56000), L1 (42000), L2 (31000), L5 (26000), L4 (18000); the largest step down is L3 to L1 at 14000.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Collection",
      "Records",
      "Digitised",
      "Queries",
      "Staff"
     ],
     "rows": [
      [
       "L1",
       "42000",
       "28600",
       "1240",
       "18"
      ],
      [
       "L2",
       "31000",
       "17200",
       "860",
       "12"
      ],
      [
       "L3",
       "56000",
       "41800",
       "1860",
       "24"
      ],
      [
       "L4",
       "18000",
       "9400",
       "420",
       "8"
      ],
      [
       "L5",
       "26000",
       "18100",
       "680",
       "14"
      ]
     ],
     "alt": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned: 5 rows over the columns Records, Digitised, Queries, Staff.",
     "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
    },
    "caption": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Records",
       "values": [
        42000,
        31000,
        56000,
        18000,
        26000
       ]
      },
      {
       "name": "Digitised",
       "values": [
        28600,
        17200,
        41800,
        9400,
        18100
       ]
      }
     ],
     "unit": "",
     "axis": "Records and Digitised",
     "rows": [
      [
       "L1",
       42000,
       28600
      ],
      [
       "L2",
       31000,
       17200
      ],
      [
       "L3",
       56000,
       41800
      ],
      [
       "L4",
       18000,
       9400
      ],
      [
       "L5",
       26000,
       18100
      ]
     ],
     "alt": "Records against Digitised, collection by collections, as bars.",
     "caption": "Records and Digitised for each collection."
    }
   }
  ]
 },
 "di18-04-q01": {
  "id": "di18-04-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Yield for Wheat is",
  "options": [
   "110",
   "2100",
   "380",
   "32"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Yield is on row Wheat and column Yield, and the grid reads 32 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q02": {
  "id": "di18-04-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Crop had the lowest Area?",
  "options": [
   "Maize",
   "Wheat",
   "Oilseeds",
   "Rice"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Oilseeds reads 60 and Rice reads 140, so the lowest is Oilseeds.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q03": {
  "id": "di18-04-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k ha did Rice exceed Pulses in Area?",
  "options": [
   "50",
   "36",
   "45",
   "40"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Rice reads 140 and Pulses reads 95 in Area, so the gap is 45.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q04": {
  "id": "di18-04-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Area rise from Maize to Pulses?",
  "options": [
   "31.7%",
   "21.7%",
   "36.7%",
   "26.7%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Maize reads 75 and Pulses reads 95, a rise of 20, which is 26.7% of 75.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q05": {
  "id": "di18-04-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total crops for Wheat was",
  "options": [
   "6044",
   "2622",
   "2686",
   "2303"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Wheat reads 110 + 32 + 2100 + 380 across its 4 columns, which sums to 2622.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q06": {
  "id": "di18-04-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Area recorded across all 5 crops did Pulses account for? (Give one decimal place.)",
  "options": [
   "19.8%",
   "1.6%",
   "80.2%",
   "12.5%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Pulses contributed 95 out of 480.\nStep-by-Step Solution: 95 divides by 480, giving 19.8%.\nExam Trap: Dividing by the row total of Pulses (6044) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Pulses (6044) answers a different question.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Crop",
      "Area",
      "Yield",
      "Price",
      "Rain"
     ],
     "rows": [
      [
       "Rice",
       "140",
       "26",
       "1900",
       "620"
      ],
      [
       "Wheat",
       "110",
       "32",
       "2100",
       "380"
      ],
      [
       "Maize",
       "75",
       "28",
       "1750",
       "450"
      ],
      [
       "Pulses",
       "95",
       "9",
       "5600",
       "340"
      ],
      [
       "Oilseeds",
       "60",
       "12",
       "4700",
       "410"
      ]
     ],
     "alt": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received: 5 rows over the columns Area, Yield, Price, Rain.",
     "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
    },
    "caption": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Rice",
      "Wheat",
      "Maize",
      "Pulses",
      "Oilseeds"
     ],
     "series": [
      {
       "name": "Price",
       "values": [
        1900,
        2100,
        1750,
        5600,
        4700
       ]
      }
     ],
     "unit": "",
     "axis": "Price",
     "rows": [
      [
       "Rice",
       1900
      ],
      [
       "Wheat",
       2100
      ],
      [
       "Maize",
       1750
      ],
      [
       "Pulses",
       5600
      ],
      [
       "Oilseeds",
       4700
      ]
     ],
     "alt": "Price, crop by crops, as bars.",
     "caption": "Price for each crop."
    }
   }
  ]
 },
 "di18-04-q07": {
  "id": "di18-04-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total sites for G5 was",
  "options": [
   "307",
   "500",
   "357",
   "411"
  ],
  "answer": 2,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: G5 reads 100 + 228 + 26 + 3 across its 4 columns, which sums to 357.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q08": {
  "id": "di18-04-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Generation for G3 is",
  "options": [
   "316",
   "160",
   "22",
   "2"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Generation is on row G3 and column Generation, and the grid reads 316 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q09": {
  "id": "di18-04-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total CUF recorded across all 5 sites did G4 account for? (Give one decimal place.)",
  "options": [
   "19.8%",
   "22.9%",
   "14.0%",
   "77.1%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. G4 contributed 30 out of 131.\nStep-by-Step Solution: 30 divides by 131, giving 22.9%.\nExam Trap: Dividing by the row total of G4 (215) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of G4 (215) answers a different question.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q10": {
  "id": "di18-04-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Tariff over the 5 sites, to the nearest whole number, is",
  "options": [
   "2",
   "4",
   "3",
   "0"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 14 over 5 rows, so the mean is 3.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q11": {
  "id": "di18-04-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many Rs. did G4 exceed G2 in Tariff?",
  "options": [
   "6",
   "4",
   "3",
   "1"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: G4 reads 4 and G2 reads 3 in Tariff, so the gap is 1.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q12": {
  "id": "di18-04-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Generation rise from G4 to G5?",
  "options": [
   "69.0%",
   "74.0%",
   "61.2%",
   "79.0%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: G4 reads 131 and G5 reads 228, a rise of 97, which is 74.0% of 131.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Site",
      "Capacity",
      "Generation",
      "CUF",
      "Tariff"
     ],
     "rows": [
      [
       "G1",
       "120",
       "264",
       "25",
       "2"
      ],
      [
       "G2",
       "80",
       "196",
       "28",
       "3"
      ],
      [
       "G3",
       "160",
       "316",
       "22",
       "2"
      ],
      [
       "G4",
       "50",
       "131",
       "30",
       "4"
      ],
      [
       "G5",
       "100",
       "228",
       "26",
       "3"
      ]
     ],
     "alt": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell: 5 rows over the columns Capacity, Generation, CUF, Tariff.",
     "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
    },
    "caption": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "G1",
      "G2",
      "G3",
      "G4",
      "G5"
     ],
     "series": [
      {
       "name": "Capacity",
       "values": [
        120,
        80,
        160,
        50,
        100
       ]
      }
     ],
     "unit": "",
     "axis": "Capacity",
     "rows": [
      [
       "G1",
       120
      ],
      [
       "G2",
       80
      ],
      [
       "G3",
       160
      ],
      [
       "G4",
       50
      ],
      [
       "G5",
       100
      ]
     ],
     "alt": "Capacity, site by sites, as bars.",
     "caption": "Capacity for each site."
    }
   }
  ]
 },
 "di18-04-q13": {
  "id": "di18-04-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Subscribers recorded across all 5 circles did South account for? (Give one decimal place.)",
  "options": [
   "33.7%",
   "72.6%",
   "14.8%",
   "27.4%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. South contributed 96 out of 351.\nStep-by-Step Solution: 96 divides by 351, giving 27.4%.\nExam Trap: Dividing by the row total of South (285) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of South (285) answers a different question.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-04-q14": {
  "id": "di18-04-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of ARPU for Central is",
  "options": [
   "126",
   "41",
   "21",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: ARPU is on row Central and column ARPU, and the grid reads 126 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-04-q15": {
  "id": "di18-04-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Circle had the lowest Towers?",
  "options": [
   "Central",
   "West",
   "North",
   "East"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Central reads 21 and South reads 51, so the lowest is Central.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-04-q16": {
  "id": "di18-04-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Churn over the 5 circles, to the nearest whole number, is",
  "options": [
   "2",
   "5",
   "3",
   "0"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 16 over 5 rows, so the mean is 3.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-04-q17": {
  "id": "di18-04-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total circles for Central was",
  "options": [
   "285",
   "193",
   "280",
   "287"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Central reads 41 + 126 + 21 + 5 across its 4 columns, which sums to 193.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-04-q18": {
  "id": "di18-04-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the circles by Subscribers from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "South and North",
   "North and West",
   "East and Central",
   "West and East"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is South (96), North (88), West (74), East (52), Central (41); the largest step down is West to East at 22.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Circle",
      "Subscribers",
      "ARPU",
      "Towers",
      "Churn"
     ],
     "rows": [
      [
       "North",
       "88",
       "148",
       "42",
       "2"
      ],
      [
       "West",
       "74",
       "172",
       "38",
       "3"
      ],
      [
       "South",
       "96",
       "136",
       "51",
       "2"
      ],
      [
       "East",
       "52",
       "118",
       "28",
       "4"
      ],
      [
       "Central",
       "41",
       "126",
       "21",
       "5"
      ]
     ],
     "alt": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate: 5 rows over the columns Subscribers, ARPU, Towers, Churn.",
     "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
    },
    "caption": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "North",
      "West",
      "South",
      "East",
      "Central"
     ],
     "series": [
      {
       "name": "Towers",
       "values": [
        42,
        38,
        51,
        28,
        21
       ]
      }
     ],
     "unit": "",
     "axis": "Towers",
     "rows": [
      [
       "North",
       42
      ],
      [
       "West",
       38
      ],
      [
       "South",
       51
      ],
      [
       "East",
       28
      ],
      [
       "Central",
       21
      ]
     ],
     "alt": "Towers, circle by circles, as bars.",
     "caption": "Towers for each circle."
    }
   }
  ]
 },
 "di18-05-q01": {
  "id": "di18-05-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Actual over the 5 states, to the nearest whole number, is",
  "options": [
   "670",
   "601",
   "1180",
   "668"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 3340 over 5 rows, so the mean is 668.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q02": {
  "id": "di18-05-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Reservoir recorded across all 5 states did M1 account for? (Give one decimal place.)",
  "options": [
   "70.3%",
   "18.2%",
   "29.7%",
   "3.3%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. M1 contributed 62 out of 209.\nStep-by-Step Solution: 62 divides by 209, giving 29.7%.\nExam Trap: Dividing by the row total of M1 (1856) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of M1 (1856) answers a different question.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q03": {
  "id": "di18-05-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Reservoir rise from M3 to M4?",
  "options": [
   "262.4%",
   "252.4%",
   "257.4%",
   "247.4%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: M3 reads 21 and M4 reads 74, a rise of 53, which is 252.4% of 21.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q04": {
  "id": "di18-05-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many pct did M1 exceed M3 in Sowing?",
  "options": [
   "19",
   "16",
   "22",
   "15"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: M1 reads 74 and M3 reads 55 in Sowing, so the gap is 19.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q05": {
  "id": "di18-05-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Reservoir to the total Sowing across all rows is closest to",
  "options": [
   "1.65",
   "1.61",
   "1.21",
   "0.61"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Reservoir totals 209 and Sowing totals 345, so the ratio is 0.61.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q06": {
  "id": "di18-05-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total states for M2 was",
  "options": [
   "966",
   "2362",
   "1279",
   "1856"
  ],
  "answer": 2,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: M2 reads 640 + 520 + 38 + 81 across its 4 columns, which sums to 1279.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "State",
      "Actual",
      "Normal",
      "Reservoir",
      "Sowing"
     ],
     "rows": [
      [
       "M1",
       "820",
       "900",
       "62",
       "74"
      ],
      [
       "M2",
       "640",
       "520",
       "38",
       "81"
      ],
      [
       "M3",
       "410",
       "480",
       "21",
       "55"
      ],
      [
       "M4",
       "1180",
       "1020",
       "74",
       "88"
      ],
      [
       "M5",
       "290",
       "360",
       "14",
       "47"
      ]
     ],
     "alt": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown: 5 rows over the columns Actual, Normal, Reservoir, Sowing.",
     "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
    },
    "caption": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "M1",
      "M2",
      "M3",
      "M4",
      "M5"
     ],
     "series": [
      {
       "name": "Actual",
       "values": [
        820,
        640,
        410,
        1180,
        290
       ]
      },
      {
       "name": "Normal",
       "values": [
        900,
        520,
        480,
        1020,
        360
       ]
      }
     ],
     "unit": "",
     "axis": "Actual and Normal",
     "rows": [
      [
       "M1",
       820,
       900
      ],
      [
       "M2",
       640,
       520
      ],
      [
       "M3",
       410,
       480
      ],
      [
       "M4",
       1180,
       1020
      ],
      [
       "M5",
       290,
       360
      ]
     ],
     "alt": "Actual against Normal, state by states, as bars.",
     "caption": "Actual and Normal for each state."
    }
   }
  ]
 },
 "di18-05-q07": {
  "id": "di18-05-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Teachers for S5 is",
  "options": [
   "42",
   "1080",
   "947",
   "29"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Teachers is on row S5 and column Teachers, and the grid reads 42 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q08": {
  "id": "di18-05-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total schools for S5 was",
  "options": [
   "2925",
   "2098",
   "2424",
   "1699"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: S5 reads 1080 + 42 + 947 + 29 across its 4 columns, which sums to 2098.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q09": {
  "id": "di18-05-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many units did S5 exceed S2 in Computers?",
  "options": [
   "3",
   "7",
   "4",
   "10"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: S5 reads 29 and S2 reads 22 in Computers, so the gap is 7.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q10": {
  "id": "di18-05-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Students rise from S2 to S3?",
  "options": [
   "68.8%",
   "81.7%",
   "71.7%",
   "76.7%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: S2 reads 860 and S3 reads 1520, a rise of 660, which is 76.7% of 860.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q11": {
  "id": "di18-05-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the schools by Teachers from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "S5 and S2",
   "S2 and S4",
   "S3 and S1",
   "S1 and S5"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is S3 (58), S1 (48), S5 (42), S2 (36), S4 (28); the largest step down is S3 to S1 at 10.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q12": {
  "id": "di18-05-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Students figure for S2 rose by 25% and every other row was unchanged, by how many pupils would the Students total rise?",
  "options": [
   "200",
   "215",
   "189",
   "241"
  ],
  "answer": 1,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 25% of 860 is 215, and that is the whole change in the total.\nExam Trap: Taking 25% of the column total (5340) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 25% of the column total (5340) overstates the change.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:perturbation"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "School",
      "Students",
      "Teachers",
      "Passed",
      "Computers"
     ],
     "rows": [
      [
       "S1",
       "1240",
       "48",
       "1102",
       "34"
      ],
      [
       "S2",
       "860",
       "36",
       "781",
       "22"
      ],
      [
       "S3",
       "1520",
       "58",
       "1301",
       "46"
      ],
      [
       "S4",
       "640",
       "28",
       "592",
       "16"
      ],
      [
       "S5",
       "1080",
       "42",
       "947",
       "29"
      ]
     ],
     "alt": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them: 5 rows over the columns Students, Teachers, Passed, Computers.",
     "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
    },
    "caption": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Students",
       "values": [
        1240,
        860,
        1520,
        640,
        1080
       ]
      },
      {
       "name": "Passed",
       "values": [
        1102,
        781,
        1301,
        592,
        947
       ]
      }
     ],
     "unit": "",
     "axis": "Students and Passed",
     "rows": [
      [
       "S1",
       1240,
       1102
      ],
      [
       "S2",
       860,
       781
      ],
      [
       "S3",
       1520,
       1301
      ],
      [
       "S4",
       640,
       592
      ],
      [
       "S5",
       1080,
       947
      ]
     ],
     "alt": "Students against Passed, school by schools, as bars.",
     "caption": "Students and Passed for each school."
    }
   }
  ]
 },
 "di18-05-q13": {
  "id": "di18-05-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Freight recorded across all 5 commodities did Textiles account for? (Give one decimal place.)",
  "options": [
   "5.0%",
   "81.4%",
   "14.7%",
   "18.6%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. Textiles contributed 240 out of 1290.\nStep-by-Step Solution: 240 divides by 1290, giving 18.6%.\nExam Trap: Dividing by the row total of Textiles (4790) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Textiles (4790) answers a different question.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-05-q14": {
  "id": "di18-05-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many countries did Gems exceed Steel in Buyers?",
  "options": [
   "3",
   "5",
   "1",
   "9"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Gems reads 46 and Steel reads 41 in Buyers, so the gap is 5.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-05-q15": {
  "id": "di18-05-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Commodity had the highest Value?",
  "options": [
   "Gems",
   "Steel",
   "Textiles",
   "Spices"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Gems reads 8200 and Spices reads 2100, so the highest is Gems.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-05-q16": {
  "id": "di18-05-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Value rise from Textiles to Pharma?",
  "options": [
   "19.7%",
   "43.6%",
   "33.6%",
   "38.6%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Textiles reads 4400 and Pharma reads 6100, a rise of 1700, which is 38.6% of 4400.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-05-q17": {
  "id": "di18-05-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total commodities for Textiles was",
  "options": [
   "6392",
   "7815",
   "4790",
   "8580"
  ],
  "answer": 2,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Textiles reads 4400 + 62 + 88 + 240 across its 4 columns, which sums to 4790.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-05-q18": {
  "id": "di18-05-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the commodities by Freight from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Textiles and Pharma",
   "Pharma and Spices",
   "Steel and Gems",
   "Gems and Textiles"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Steel (420), Gems (310), Textiles (240), Pharma (190), Spices (130); the largest step down is Steel to Gems at 110.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Commodity",
      "Value",
      "Volume",
      "Buyers",
      "Freight"
     ],
     "rows": [
      [
       "Gems",
       "8200",
       "24",
       "46",
       "310"
      ],
      [
       "Textiles",
       "4400",
       "62",
       "88",
       "240"
      ],
      [
       "Pharma",
       "6100",
       "38",
       "64",
       "190"
      ],
      [
       "Steel",
       "7300",
       "54",
       "41",
       "420"
      ],
      [
       "Spices",
       "2100",
       "18",
       "72",
       "130"
      ]
     ],
     "alt": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid: 5 rows over the columns Value, Volume, Buyers, Freight.",
     "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
    },
    "caption": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gems",
      "Textiles",
      "Pharma",
      "Steel",
      "Spices"
     ],
     "series": [
      {
       "name": "Freight",
       "values": [
        310,
        240,
        190,
        420,
        130
       ]
      }
     ],
     "unit": "",
     "axis": "Freight",
     "rows": [
      [
       "Gems",
       310
      ],
      [
       "Textiles",
       240
      ],
      [
       "Pharma",
       190
      ],
      [
       "Steel",
       420
      ],
      [
       "Spices",
       130
      ]
     ],
     "alt": "Freight, commodity by commodities, as bars.",
     "caption": "Freight for each commodity."
    }
   }
  ]
 },
 "di18-06-q01": {
  "id": "di18-06-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Cancelled over the 5 zones, to the nearest whole number, is",
  "options": [
   "40",
   "34",
   "64",
   "38"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 191 over 5 rows, so the mean is 38.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q02": {
  "id": "di18-06-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total zones for Z1 was",
  "options": [
   "1762",
   "1472",
   "2318",
   "2039"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Z1 reads 900 + 702 + 42 + 118 across its 4 columns, which sums to 1762.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q03": {
  "id": "di18-06-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many trains did Z3 exceed Z1 in Cancelled?",
  "options": [
   "19",
   "22",
   "18",
   "26"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Z3 reads 64 and Z1 reads 42 in Cancelled, so the gap is 22.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q04": {
  "id": "di18-06-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Run recorded across all 5 zones did Z1 account for? (Give one decimal place.)",
  "options": [
   "51.1%",
   "80.0%",
   "16.7%",
   "20.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. Z1 contributed 900 out of 4500.\nStep-by-Step Solution: 900 divides by 4500, giving 20.0%.\nExam Trap: Dividing by the row total of Z1 (1762) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Z1 (1762) answers a different question.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q05": {
  "id": "di18-06-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Freight rise from Z2 to Z3?",
  "options": [
   "55.4%",
   "70.4%",
   "60.4%",
   "65.4%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Z2 reads 96 and Z3 reads 154, a rise of 58, which is 60.4% of 96.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q06": {
  "id": "di18-06-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Run to the total On time across all rows is closest to",
  "options": [
   "0.77",
   "2.29",
   "2.59",
   "1.29"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Run totals 4500 and On time totals 3477, so the ratio is 1.29.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Zone",
      "Run",
      "On time",
      "Cancelled",
      "Freight"
     ],
     "rows": [
      [
       "Z1",
       "900",
       "702",
       "42",
       "118"
      ],
      [
       "Z2",
       "750",
       "600",
       "26",
       "96"
      ],
      [
       "Z3",
       "1200",
       "900",
       "64",
       "154"
      ],
      [
       "Z4",
       "1050",
       "819",
       "38",
       "132"
      ],
      [
       "Z5",
       "600",
       "456",
       "21",
       "78"
      ]
     ],
     "alt": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried: 5 rows over the columns Run, On time, Cancelled, Freight.",
     "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
    },
    "caption": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Z1",
      "Z2",
      "Z3",
      "Z4",
      "Z5"
     ],
     "series": [
      {
       "name": "Run",
       "values": [
        900,
        750,
        1200,
        1050,
        600
       ]
      },
      {
       "name": "On time",
       "values": [
        702,
        600,
        900,
        819,
        456
       ]
      }
     ],
     "unit": "",
     "axis": "Run and On time",
     "rows": [
      [
       "Z1",
       900,
       702
      ],
      [
       "Z2",
       750,
       600
      ],
      [
       "Z3",
       1200,
       900
      ],
      [
       "Z4",
       1050,
       819
      ],
      [
       "Z5",
       600,
       456
      ]
     ],
     "alt": "Run against On time, zone by zones, as bars.",
     "caption": "Run and On time for each zone."
    }
   }
  ]
 },
 "di18-06-q07": {
  "id": "di18-06-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total hotels for H1 was",
  "options": [
   "5596",
   "6664",
   "5981",
   "7438"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: H1 reads 180 + 74 + 6200 + 210 across its 4 columns, which sums to 6664.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q08": {
  "id": "di18-06-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Rooms rise from H3 to H4?",
  "options": [
   "145.0%",
   "150.0%",
   "33.3%",
   "155.0%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: H3 reads 120 and H4 reads 300, a rise of 180, which is 150.0% of 120.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q09": {
  "id": "di18-06-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many rooms did H1 exceed H5 in Rooms?",
  "options": [
   "90",
   "87",
   "93",
   "79"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: H1 reads 180 and H5 reads 90 in Rooms, so the gap is 90.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q10": {
  "id": "di18-06-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Occupancy recorded across all 5 hotels did H2 account for? (Give one decimal place.)",
  "options": [
   "21.1%",
   "1.4%",
   "78.9%",
   "17.7%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. H2 contributed 81 out of 384.\nStep-by-Step Solution: 81 divides by 384, giving 21.1%.\nExam Trap: Dividing by the row total of H2 (5981) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of H2 (5981) answers a different question.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q11": {
  "id": "di18-06-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Staff figure for H1 rose by 10% and every other row was unchanged, by how many staff would the Staff total rise?",
  "options": [
   "18",
   "24",
   "20",
   "21"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 210 is 21, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (1060) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (1060) overstates the change.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:perturbation"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q12": {
  "id": "di18-06-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Staff for H3 is",
  "options": [
   "68",
   "7100",
   "150",
   "120"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Staff is on row H3 and column Staff, and the grid reads 150 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Hotel",
      "Rooms",
      "Occupancy",
      "Rate",
      "Staff"
     ],
     "rows": [
      [
       "H1",
       "180",
       "74",
       "6200",
       "210"
      ],
      [
       "H2",
       "240",
       "81",
       "5400",
       "260"
      ],
      [
       "H3",
       "120",
       "68",
       "7100",
       "150"
      ],
      [
       "H4",
       "300",
       "76",
       "4900",
       "320"
      ],
      [
       "H5",
       "90",
       "85",
       "8400",
       "120"
      ]
     ],
     "alt": "Five hotels report their room count, occupancy, the average room rate and the staff they employ: 5 rows over the columns Rooms, Occupancy, Rate, Staff.",
     "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
    },
    "caption": "Five hotels report their room count, occupancy, the average room rate and the staff they employ."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "H1",
      "H2",
      "H3",
      "H4",
      "H5"
     ],
     "series": [
      {
       "name": "Rooms",
       "values": [
        180,
        240,
        120,
        300,
        90
       ]
      }
     ],
     "unit": "",
     "axis": "Rooms",
     "rows": [
      [
       "H1",
       180
      ],
      [
       "H2",
       240
      ],
      [
       "H3",
       120
      ],
      [
       "H4",
       300
      ],
      [
       "H5",
       90
      ]
     ],
     "alt": "Rooms, hotel by hotels, as bars.",
     "caption": "Rooms for each hotel."
    }
   }
  ]
 },
 "di18-06-q13": {
  "id": "di18-06-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Formal rise from S2 to S3?",
  "options": [
   "212.2%",
   "163.6%",
   "217.2%",
   "207.2%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: S2 reads 41 and S3 reads 128, a rise of 87, which is 212.2% of 41.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-06-q14": {
  "id": "di18-06-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Wages for S3 is",
  "options": [
   "560",
   "128",
   "6",
   "24800"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Wages is on row S3 and column Wages, and the grid reads 24800 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-06-q15": {
  "id": "di18-06-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Sector had the highest Formal?",
  "options": [
   "S5",
   "S4",
   "S3",
   "S2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: S3 reads 128 and S4 reads 22, so the highest is S3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-06-q16": {
  "id": "di18-06-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Workers to the total Formal across all rows is closest to",
  "options": [
   "0.20",
   "6.01",
   "10.03",
   "5.01"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Workers totals 1730 and Formal totals 345, so the ratio is 5.01.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-06-q17": {
  "id": "di18-06-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total sectors for S3 was",
  "options": [
   "15803",
   "25494",
   "21920",
   "19253"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: S3 reads 560 + 128 + 24800 + 6 across its 4 columns, which sums to 25494.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-06-q18": {
  "id": "di18-06-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the sectors by Workers from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "S3 and S1",
   "S1 and S2",
   "S2 and S5",
   "S5 and S4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is S3 (560), S1 (420), S2 (310), S5 (260), S4 (180); the largest step down is S3 to S1 at 140.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Sector",
      "Workers",
      "Formal",
      "Wages",
      "Growth"
     ],
     "rows": [
      [
       "S1",
       "420",
       "96",
       "21400",
       "4"
      ],
      [
       "S2",
       "310",
       "41",
       "18900",
       "2"
      ],
      [
       "S3",
       "560",
       "128",
       "24800",
       "6"
      ],
      [
       "S4",
       "180",
       "22",
       "15600",
       "1"
      ],
      [
       "S5",
       "260",
       "58",
       "19200",
       "3"
      ]
     ],
     "alt": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year: 5 rows over the columns Workers, Formal, Wages, Growth.",
     "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
    },
    "caption": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "S1",
      "S2",
      "S3",
      "S4",
      "S5"
     ],
     "series": [
      {
       "name": "Formal",
       "values": [
        96,
        41,
        128,
        22,
        58
       ]
      }
     ],
     "unit": "",
     "axis": "Formal",
     "rows": [
      [
       "S1",
       96
      ],
      [
       "S2",
       41
      ],
      [
       "S3",
       128
      ],
      [
       "S4",
       22
      ],
      [
       "S5",
       58
      ]
     ],
     "alt": "Formal, sector by sectors, as bars.",
     "caption": "Formal for each sector."
    }
   }
  ]
 },
 "di18-07-q01": {
  "id": "di18-07-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Institute had the highest Appeared?",
  "options": [
   "I5",
   "I1",
   "I3",
   "I4"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: I3 reads 480 and I4 reads 240, so the highest is I3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q02": {
  "id": "di18-07-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Appeared recorded across all 5 institutes did I1 account for? (Give one decimal place.)",
  "options": [
   "20.0%",
   "23.3%",
   "31.4%",
   "76.7%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. I1 contributed 420 out of 1800.\nStep-by-Step Solution: 420 divides by 1800, giving 23.3%.\nExam Trap: Dividing by the row total of I1 (1336) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of I1 (1336) answers a different question.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q03": {
  "id": "di18-07-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Appeared to the total Placed across all rows is closest to",
  "options": [
   "1.12",
   "0.89",
   "2.12",
   "2.24"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Appeared totals 1800 and Placed totals 1606, so the ratio is 1.12.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q04": {
  "id": "di18-07-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total institutes for I4 was",
  "options": [
   "1336",
   "1065",
   "1543",
   "689"
  ],
  "answer": 3,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: I4 reads 240 + 196 + 241 + 12 across its 4 columns, which sums to 689.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q05": {
  "id": "di18-07-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Offers over the 5 institutes, to the nearest whole number, is",
  "options": [
   "590",
   "415",
   "420",
   "373"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 2075 over 5 rows, so the mean is 415.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q06": {
  "id": "di18-07-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many offers did I1 exceed I2 in Offers?",
  "options": [
   "124",
   "120",
   "128",
   "115"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: I1 reads 512 and I2 reads 388 in Offers, so the gap is 124.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Institute",
      "Appeared",
      "Placed",
      "Offers",
      "Median"
     ],
     "rows": [
      [
       "I1",
       "420",
       "386",
       "512",
       "18"
      ],
      [
       "I2",
       "360",
       "302",
       "388",
       "15"
      ],
      [
       "I3",
       "480",
       "451",
       "590",
       "22"
      ],
      [
       "I4",
       "240",
       "196",
       "241",
       "12"
      ],
      [
       "I5",
       "300",
       "271",
       "344",
       "20"
      ]
     ],
     "alt": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum: 5 rows over the columns Appeared, Placed, Offers, Median.",
     "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
    },
    "caption": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "I1",
      "I2",
      "I3",
      "I4",
      "I5"
     ],
     "series": [
      {
       "name": "Appeared",
       "values": [
        420,
        360,
        480,
        240,
        300
       ]
      },
      {
       "name": "Placed",
       "values": [
        386,
        302,
        451,
        196,
        271
       ]
      }
     ],
     "unit": "",
     "axis": "Appeared and Placed",
     "rows": [
      [
       "I1",
       420,
       386
      ],
      [
       "I2",
       360,
       302
      ],
      [
       "I3",
       480,
       451
      ],
      [
       "I4",
       240,
       196
      ],
      [
       "I5",
       300,
       271
      ]
     ],
     "alt": "Appeared against Placed, institute by institutes, as bars.",
     "caption": "Appeared and Placed for each institute."
    }
   }
  ]
 },
 "di18-07-q07": {
  "id": "di18-07-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Protein recorded across all 5 supplements did Gel account for? (Give one decimal place.)",
  "options": [
   "1.6%",
   "97.4%",
   "26.3%",
   "2.6%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. Gel contributed 1 out of 38.\nStep-by-Step Solution: 1 divides by 38, giving 2.6%.\nExam Trap: Dividing by the row total of Gel (63) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Gel (63) answers a different question.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q08": {
  "id": "di18-07-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total supplements for Gel was",
  "options": [
   "233",
   "63",
   "176",
   "236"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Gel reads 22 + 1 + 0 + 40 across its 4 columns, which sums to 63.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q09": {
  "id": "di18-07-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Carbs to the total Protein across all rows is closest to",
  "options": [
   "6.32",
   "3.16",
   "0.32",
   "4.16"
  ],
  "answer": 1,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Carbs totals 120 and Protein totals 38, so the ratio is 3.16.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q10": {
  "id": "di18-07-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many g did Shake exceed Drink in Protein?",
  "options": [
   "26",
   "17",
   "22",
   "18"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Shake reads 24 and Drink reads 2 in Protein, so the gap is 22.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q11": {
  "id": "di18-07-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the supplements by Carbs from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Bar and Shake",
   "Shake and Gel",
   "Gel and Fruit",
   "Fruit and Drink"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Bar (40), Shake (26), Gel (22), Fruit (18), Drink (14); the largest step down is Bar to Shake at 14.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q12": {
  "id": "di18-07-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "A plan already includes 2 units of Bar. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Protein, by 70",
   "Fat, by 8",
   "Sodium, by 1260",
   "Carbs, by 220"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 2 units of Bar supply Carbs 80, Protein 20, Fat 12, Sodium 240, so the shortfalls are Carbs 220, Protein 70, Fat 8, Sodium 1260; the largest is Sodium at 1260.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "shortcut": "Multiply once, subtract from every requirement, keep the largest gap.",
  "trap": "Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
  "tags": [
   "Data Interpretation",
   "BOUND",
   "device:shortfall_after_fixed_mcq"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Supplement",
      "Carbs",
      "Protein",
      "Fat",
      "Sodium"
     ],
     "rows": [
      [
       "Gel",
       "22",
       "1",
       "0",
       "40"
      ],
      [
       "Bar",
       "40",
       "10",
       "6",
       "120"
      ],
      [
       "Drink",
       "14",
       "2",
       "0",
       "220"
      ],
      [
       "Shake",
       "26",
       "24",
       "3",
       "180"
      ],
      [
       "Fruit",
       "18",
       "1",
       "0",
       "2"
      ],
      [
       "Required",
       "300",
       "90",
       "20",
       "1500"
      ]
     ],
     "alt": "An endurance athlete carries five supplements: 6 rows over the columns Carbs, Protein, Fat, Sodium.",
     "caption": "An endurance athlete carries five supplements."
    },
    "caption": "An endurance athlete carries five supplements."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Gel",
      "Bar",
      "Drink",
      "Shake",
      "Fruit"
     ],
     "series": [
      {
       "name": "Fat",
       "values": [
        0,
        6,
        0,
        3,
        0
       ]
      }
     ],
     "unit": "",
     "axis": "Fat",
     "rows": [
      [
       "Gel",
       0
      ],
      [
       "Bar",
       6
      ],
      [
       "Drink",
       0
      ],
      [
       "Shake",
       3
      ],
      [
       "Fruit",
       0
      ]
     ],
     "alt": "Fat, supplement by supplements, as bars.",
     "caption": "Fat for each supplement."
    }
   }
  ]
 },
 "di18-07-q13": {
  "id": "di18-07-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Revenue for R3 is",
  "options": [
   "18",
   "6100",
   "1240",
   "142"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Revenue is on row R3 and column Revenue, and the grid reads 142 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-07-q14": {
  "id": "di18-07-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many per day did R3 exceed R2 in Passengers?",
  "options": [
   "3069",
   "3531",
   "2640",
   "3300"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: R3 reads 6100 and R2 reads 2800 in Passengers, so the gap is 3300.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-07-q15": {
  "id": "di18-07-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total routes for R3 was",
  "options": [
   "7500",
   "5170",
   "3412",
   "2359"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: R3 reads 18 + 6100 + 1240 + 142 across its 4 columns, which sums to 7500.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-07-q16": {
  "id": "di18-07-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Route had the lowest Trips?",
  "options": [
   "R1",
   "R4",
   "R3",
   "R5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: R4 reads 8 and R3 reads 18, so the lowest is R4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-07-q17": {
  "id": "di18-07-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Trips to the total Passengers across all rows is closest to",
  "options": [
   "296.77",
   "1.00",
   "0.01",
   "0.00"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Trips totals 62 and Passengers totals 18400, so the ratio is 0.00.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-07-q18": {
  "id": "di18-07-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the routes by Trips from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "R5 and R2",
   "R2 and R4",
   "R3 and R1",
   "R1 and R5"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is R3 (18), R1 (14), R5 (12), R2 (10), R4 (8); the largest step down is R3 to R1 at 4.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Route",
      "Trips",
      "Passengers",
      "Vehicles",
      "Revenue"
     ],
     "rows": [
      [
       "R1",
       "14",
       "4200",
       "860",
       "96"
      ],
      [
       "R2",
       "10",
       "2800",
       "540",
       "62"
      ],
      [
       "R3",
       "18",
       "6100",
       "1240",
       "142"
      ],
      [
       "R4",
       "8",
       "1900",
       "410",
       "41"
      ],
      [
       "R5",
       "12",
       "3400",
       "720",
       "78"
      ]
     ],
     "alt": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month: 5 rows over the columns Trips, Passengers, Vehicles, Revenue.",
     "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
    },
    "caption": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "R1",
      "R2",
      "R3",
      "R4",
      "R5"
     ],
     "series": [
      {
       "name": "Passengers",
       "values": [
        4200,
        2800,
        6100,
        1900,
        3400
       ]
      },
      {
       "name": "Vehicles",
       "values": [
        860,
        540,
        1240,
        410,
        720
       ]
      }
     ],
     "unit": "",
     "axis": "Passengers and Vehicles",
     "rows": [
      [
       "R1",
       4200,
       860
      ],
      [
       "R2",
       2800,
       540
      ],
      [
       "R3",
       6100,
       1240
      ],
      [
       "R4",
       1900,
       410
      ],
      [
       "R5",
       3400,
       720
      ]
     ],
     "alt": "Passengers against Vehicles, route by routes, as bars.",
     "caption": "Passengers and Vehicles for each route."
    }
   }
  ]
 },
 "di18-08-q01": {
  "id": "di18-08-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many pct did B2 exceed B1 in NPA?",
  "options": [
   "2",
   "6",
   "1",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: B2 reads 5 and B1 reads 3 in NPA, so the gap is 2.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q02": {
  "id": "di18-08-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Bank had the highest Deposits?",
  "options": [
   "B5",
   "B4",
   "B3",
   "B2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: B3 reads 11200 and B4 reads 2600, so the highest is B3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q03": {
  "id": "di18-08-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Deposits rise from B2 to B3?",
  "options": [
   "57.7%",
   "112.4%",
   "102.4%",
   "107.4%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: B2 reads 5400 and B3 reads 11200, a rise of 5800, which is 107.4% of 5400.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q04": {
  "id": "di18-08-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Deposits to the total Advances across all rows is closest to",
  "options": [
   "0.77",
   "2.31",
   "2.61",
   "1.31"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Deposits totals 31500 and Advances totals 24100, so the ratio is 1.31.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q05": {
  "id": "di18-08-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Branches for B2 is",
  "options": [
   "5",
   "1800",
   "5400",
   "4200"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Branches is on row B2 and column Branches, and the grid reads 1800 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q06": {
  "id": "di18-08-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total banks for B4 was",
  "options": [
   "11405",
   "22902",
   "5407",
   "16703"
  ],
  "answer": 2,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: B4 reads 900 + 2600 + 1900 + 7 across its 4 columns, which sums to 5407.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Bank",
      "Branches",
      "Deposits",
      "Advances",
      "NPA"
     ],
     "rows": [
      [
       "B1",
       "2400",
       "8200",
       "6100",
       "3"
      ],
      [
       "B2",
       "1800",
       "5400",
       "4200",
       "5"
      ],
      [
       "B3",
       "3100",
       "11200",
       "8600",
       "2"
      ],
      [
       "B4",
       "900",
       "2600",
       "1900",
       "7"
      ],
      [
       "B5",
       "1400",
       "4100",
       "3300",
       "4"
      ]
     ],
     "alt": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances: 5 rows over the columns Branches, Deposits, Advances, NPA.",
     "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
    },
    "caption": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "B1",
      "B2",
      "B3",
      "B4",
      "B5"
     ],
     "series": [
      {
       "name": "Deposits",
       "values": [
        8200,
        5400,
        11200,
        2600,
        4100
       ]
      },
      {
       "name": "Advances",
       "values": [
        6100,
        4200,
        8600,
        1900,
        3300
       ]
      }
     ],
     "unit": "",
     "axis": "Deposits and Advances",
     "rows": [
      [
       "B1",
       8200,
       6100
      ],
      [
       "B2",
       5400,
       4200
      ],
      [
       "B3",
       11200,
       8600
      ],
      [
       "B4",
       2600,
       1900
      ],
      [
       "B5",
       4100,
       3300
      ]
     ],
     "alt": "Deposits against Advances, bank by banks, as bars.",
     "caption": "Deposits and Advances for each bank."
    }
   }
  ]
 },
 "di18-08-q07": {
  "id": "di18-08-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Nitrogen to the total Phosphorus across all rows is closest to",
  "options": [
   "1.02",
   "0.98",
   "2.02",
   "2.05"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Nitrogen totals 84 and Phosphorus totals 82, so the ratio is 1.02.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q08": {
  "id": "di18-08-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many kg did SSP exceed NPK in Sulphur?",
  "options": [
   "11",
   "5",
   "6",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: SSP reads 11 and NPK reads 5 in Sulphur, so the gap is 6.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q09": {
  "id": "di18-08-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Nitrogen recorded across all 5 fertilisers did Urea account for? (Give one decimal place.)",
  "options": [
   "97.9%",
   "45.2%",
   "21.4%",
   "54.8%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. Urea contributed 46 out of 84.\nStep-by-Step Solution: 46 divides by 84, giving 54.8%.\nExam Trap: Dividing by the row total of Urea (47) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Urea (47) answers a different question.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q10": {
  "id": "di18-08-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total fertilisers for NPK was",
  "options": [
   "65",
   "47",
   "66",
   "61"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: NPK reads 20 + 20 + 20 + 5 across its 4 columns, which sums to 65.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q11": {
  "id": "di18-08-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Fertiliser had the largest total across the other 3 nutrients combined, with Sulphur left out?",
  "options": [
   "DAP",
   "MOP",
   "NPK",
   "Urea"
  ],
  "answer": 0,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Sulphur.\nStep-by-Step Solution: DAP totals 64 once Sulphur is excluded; the next best is MOP at 60.\nExam Trap: SSP has the largest printed Sulphur and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "SSP has the largest printed Sulphur and still is not the answer, because that column is the one being left out.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:rank_on_derived"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q12": {
  "id": "di18-08-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only NPK is used, what is the smallest number of bag of NPK that still meets every requirement in the table?",
  "options": [
   "11",
   "12",
   "13",
   "31"
  ],
  "answer": 1,
  "explanation": "Key Concept: One serving count has to clear every requirement at once, so the largest single demand is binding.\nStep-by-Step Solution: One bag of NPK gives Nitrogen 20, Phosphorus 20, Potassium 20, Sulphur 5. The bag needed are Nitrogen needs 12, Phosphorus needs 6, Potassium needs 5, Sulphur needs 8, so the plan needs 12.\nExam Trap: Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "shortcut": "Ceiling of requirement over per-serving amount, per nutrient, then the largest.",
  "trap": "Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "BOUND",
   "device:one_item_servings_mcq"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Fertiliser",
      "Nitrogen",
      "Phosphorus",
      "Potassium",
      "Sulphur"
     ],
     "rows": [
      [
       "Urea",
       "46",
       "0",
       "0",
       "1"
      ],
      [
       "DAP",
       "18",
       "46",
       "0",
       "2"
      ],
      [
       "MOP",
       "0",
       "0",
       "60",
       "1"
      ],
      [
       "SSP",
       "0",
       "16",
       "0",
       "11"
      ],
      [
       "NPK",
       "20",
       "20",
       "20",
       "5"
      ],
      [
       "Required",
       "240",
       "120",
       "90",
       "40"
      ]
     ],
     "alt": "A farm officer has five fertilisers: 6 rows over the columns Nitrogen, Phosphorus, Potassium, Sulphur.",
     "caption": "A farm officer has five fertilisers."
    },
    "caption": "A farm officer has five fertilisers."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Urea",
      "DAP",
      "MOP",
      "SSP",
      "NPK"
     ],
     "series": [
      {
       "name": "Potassium",
       "values": [
        0,
        0,
        60,
        0,
        20
       ]
      }
     ],
     "unit": "",
     "axis": "Potassium",
     "rows": [
      [
       "Urea",
       0
      ],
      [
       "DAP",
       0
      ],
      [
       "MOP",
       60
      ],
      [
       "SSP",
       0
      ],
      [
       "NPK",
       20
      ]
     ],
     "alt": "Potassium, fertiliser by fertilisers, as bars.",
     "caption": "Potassium for each fertiliser."
    }
   }
  ]
 },
 "di18-08-q13": {
  "id": "di18-08-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Fat to the total Spoilage across all rows is closest to",
  "options": [
   "2.75",
   "3.50",
   "1.75",
   "0.57"
  ],
  "answer": 2,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Fat totals 28 and Spoilage totals 16, so the ratio is 1.75.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-08-q14": {
  "id": "di18-08-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Fat recorded across all 5 plants did D3 account for? (Give one decimal place.)",
  "options": [
   "14.3%",
   "25.0%",
   "0.4%",
   "75.0%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. D3 contributed 7 out of 28.\nStep-by-Step Solution: 7 divides by 28, giving 25.0%.\nExam Trap: Dividing by the row total of D3 (1688) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D3 (1688) answers a different question.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-08-q15": {
  "id": "di18-08-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total plants for D4 was",
  "options": [
   "1688",
   "610",
   "1288",
   "959"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: D4 reads 180 + 4 + 6 + 420 across its 4 columns, which sums to 610.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-08-q16": {
  "id": "di18-08-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Spoilage over the 5 plants, to the nearest whole number, is",
  "options": [
   "3",
   "0",
   "2",
   "6"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 16 over 5 rows, so the mean is 3.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-08-q17": {
  "id": "di18-08-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k l/day did D3 exceed D5 in Milk?",
  "options": [
   "264",
   "336",
   "291",
   "300"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D3 reads 560 and D5 reads 260 in Milk, so the gap is 300.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-08-q18": {
  "id": "di18-08-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many plants is Suppliers at least 30% of the row total, and Milk at least 30% of the same row total?",
  "options": [
   "4",
   "2",
   "5",
   "3"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: D1 has 66.8% and 32.6%; D2 has 66.7% and 32.3%; D3 has 66.4% and 33.2%; D4 has 68.9% and 29.5%; D5 has 73.3% and 25.8%. A row counts only when both shares reach 30%, which gives 3.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "COUNT",
   "device:twin_condition"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Plant",
      "Milk",
      "Fat",
      "Spoilage",
      "Suppliers"
     ],
     "rows": [
      [
       "D1",
       "420",
       "6",
       "2",
       "860"
      ],
      [
       "D2",
       "310",
       "5",
       "4",
       "640"
      ],
      [
       "D3",
       "560",
       "7",
       "1",
       "1120"
      ],
      [
       "D4",
       "180",
       "4",
       "6",
       "420"
      ],
      [
       "D5",
       "260",
       "6",
       "3",
       "740"
      ]
     ],
     "alt": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them: 5 rows over the columns Milk, Fat, Spoilage, Suppliers.",
     "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
    },
    "caption": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Milk",
       "values": [
        420,
        310,
        560,
        180,
        260
       ]
      }
     ],
     "unit": "",
     "axis": "Milk",
     "rows": [
      [
       "D1",
       420
      ],
      [
       "D2",
       310
      ],
      [
       "D3",
       560
      ],
      [
       "D4",
       180
      ],
      [
       "D5",
       260
      ]
     ],
     "alt": "Milk, plant by plants, as bars.",
     "caption": "Milk for each plant."
    }
   }
  ]
 },
 "di18-09-q01": {
  "id": "di18-09-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only C2 is used, what is the smallest number of units of C2 that still meets every requirement shown?",
  "options": [
   "8",
   "2",
   "6",
   "4"
  ],
  "answer": 3,
  "explanation": "Key Concept: The binding requirement is the largest single-item demand, because one serving count has to clear all of them at once.\nStep-by-Step Solution: One units of C2 gives Capacity 3000, Charge 120, Weight 62, Cost 480. The units needed are Capacity needs 3, Charge needs 4, Weight needs 4, Cost needs 4, so the plan needs 4.\nExam Trap: Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "shortcut": "Take the ceiling of requirement divided by per-serving amount, per nutrient, and keep the biggest.",
  "trap": "Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "BOUND",
   "device:one_item_servings"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q02": {
  "id": "di18-09-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Cost over the 5 cells, to the nearest whole number, is",
  "options": [
   "560",
   "392",
   "390",
   "353"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 1960 over 5 rows, so the mean is 392.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q03": {
  "id": "di18-09-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Charge for C1 is",
  "options": [
   "90",
   "2200",
   "45",
   "320"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Charge is on row C1 and column Charge, and the grid reads 90 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q04": {
  "id": "di18-09-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total cells for C5 was",
  "options": [
   "2108",
   "4180",
   "2655",
   "3662"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: C5 reads 3400 + 150 + 70 + 560 across its 4 columns, which sums to 4180.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q05": {
  "id": "di18-09-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many g did C5 exceed C2 in Weight?",
  "options": [
   "5",
   "11",
   "7",
   "8"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: C5 reads 70 and C2 reads 62 in Weight, so the gap is 8.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q06": {
  "id": "di18-09-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Cell had the highest Charge?",
  "options": [
   "C3",
   "C4",
   "C5",
   "C2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: C5 reads 150 and C3 reads 60, so the highest is C5.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Cell",
      "Capacity",
      "Charge",
      "Weight",
      "Cost"
     ],
     "rows": [
      [
       "C1",
       "2200",
       "90",
       "45",
       "320"
      ],
      [
       "C2",
       "3000",
       "120",
       "62",
       "480"
      ],
      [
       "C3",
       "1800",
       "60",
       "38",
       "210"
      ],
      [
       "C4",
       "2600",
       "100",
       "55",
       "390"
      ],
      [
       "C5",
       "3400",
       "150",
       "70",
       "560"
      ],
      [
       "Required",
       "9000",
       "400",
       "220",
       "1500"
      ]
     ],
     "alt": "A pack designer has five cell types: 6 rows over the columns Capacity, Charge, Weight, Cost.",
     "caption": "A pack designer has five cell types."
    },
    "caption": "A pack designer has five cell types."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "C1",
      "C2",
      "C3",
      "C4",
      "C5"
     ],
     "series": [
      {
       "name": "Cost",
       "values": [
        320,
        480,
        210,
        390,
        560
       ]
      }
     ],
     "unit": "",
     "axis": "Cost",
     "rows": [
      [
       "C1",
       320
      ],
      [
       "C2",
       480
      ],
      [
       "C3",
       210
      ],
      [
       "C4",
       390
      ],
      [
       "C5",
       560
      ]
     ],
     "alt": "Cost, cell by cells, as bars.",
     "caption": "Cost for each cell."
    }
   }
  ]
 },
 "di18-09-q07": {
  "id": "di18-09-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Stations recorded across all 5 lines did L5 account for? (Give one decimal place.)",
  "options": [
   "5.0%",
   "84.3%",
   "23.9%",
   "15.7%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. L5 contributed 21 out of 134.\nStep-by-Step Solution: 21 divides by 134, giving 15.7%.\nExam Trap: Dividing by the row total of L5 (424) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of L5 (424) answers a different question.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q08": {
  "id": "di18-09-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many trains did L3 exceed L1 in Trains?",
  "options": [
   "14",
   "9",
   "19",
   "13"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: L3 reads 52 and L1 reads 38 in Trains, so the gap is 14.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q09": {
  "id": "di18-09-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Line had the highest Revenue?",
  "options": [
   "L2",
   "L3",
   "L4",
   "L1"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: L3 reads 268 and L4 reads 84, so the highest is L3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q10": {
  "id": "di18-09-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Stations over the 5 lines, to the nearest whole number, is",
  "options": [
   "30",
   "24",
   "41",
   "27"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 134 over 5 rows, so the mean is 27.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q11": {
  "id": "di18-09-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the lines by Stations from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "L2 and L5",
   "L5 and L4",
   "L3 and L1",
   "L1 and L2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is L3 (41), L1 (32), L2 (24), L5 (21), L4 (16); the largest step down is L3 to L1 at 9.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q12": {
  "id": "di18-09-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many lines had Revenue below 30% of the base for that row?",
  "options": [
   "7",
   "5",
   "6",
   "4"
  ],
  "answer": 1,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: L1 28.6%; L2 28.0%; L3 29.1%; L4 28.2%; L5 28.1%; 5 of 5 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "COUNT",
   "device:count_below"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Line",
      "Ridership",
      "Stations",
      "Trains",
      "Revenue"
     ],
     "rows": [
      [
       "L1",
       "420",
       "32",
       "38",
       "196"
      ],
      [
       "L2",
       "310",
       "24",
       "29",
       "141"
      ],
      [
       "L3",
       "560",
       "41",
       "52",
       "268"
      ],
      [
       "L4",
       "180",
       "16",
       "18",
       "84"
      ],
      [
       "L5",
       "260",
       "21",
       "24",
       "119"
      ]
     ],
     "alt": "Five metro lines report daily ridership, station count, trains in service and annual revenue: 5 rows over the columns Ridership, Stations, Trains, Revenue.",
     "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
    },
    "caption": "Five metro lines report daily ridership, station count, trains in service and annual revenue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Revenue",
       "values": [
        196,
        141,
        268,
        84,
        119
       ]
      }
     ],
     "unit": "",
     "axis": "Revenue",
     "rows": [
      [
       "L1",
       196
      ],
      [
       "L2",
       141
      ],
      [
       "L3",
       268
      ],
      [
       "L4",
       84
      ],
      [
       "L5",
       119
      ]
     ],
     "alt": "Revenue, line by lines, as bars.",
     "caption": "Revenue for each line."
    }
   }
  ]
 },
 "di18-09-q13": {
  "id": "di18-09-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Attrition for FedUp is",
  "options": [
   "180",
   "20",
   "900",
   "210"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Attrition is on row FedUp and column Attrition, and the grid reads 20 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-09-q14": {
  "id": "di18-09-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many staff did FedUp exceed Kingfudger in Joiners?",
  "options": [
   "34",
   "27",
   "30",
   "26"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: FedUp reads 210 and Kingfudger reads 180 in Joiners, so the gap is 30.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-09-q15": {
  "id": "di18-09-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total companies for FedUp was",
  "options": [
   "4064",
   "3322",
   "2471",
   "1310"
  ],
  "answer": 3,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: FedUp reads 900 + 210 + 180 + 20 across its 4 columns, which sums to 1310.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-09-q16": {
  "id": "di18-09-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Opening to the total Joiners across all rows is closest to",
  "options": [
   "8.32",
   "4.16",
   "0.24",
   "5.16"
  ],
  "answer": 1,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Opening totals 9900 and Joiners totals 2380, so the ratio is 4.16.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-09-q17": {
  "id": "di18-09-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Opening recorded across all 6 companies did Peptin account for? (Give one decimal place.)",
  "options": [
   "24.2%",
   "72.2%",
   "75.8%",
   "18.2%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Peptin contributed 2400 out of 9900.\nStep-by-Step Solution: 2400 divides by 9900, giving 24.2%.\nExam Trap: Dividing by the row total of Peptin (3322) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Peptin (3322) answers a different question.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-09-q18": {
  "id": "di18-09-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Company had the largest total across the other 3 measures combined, with Opening left out?",
  "options": [
   "Alan Sorry",
   "Peptin",
   "Flip The Cart",
   "Daikun"
  ],
  "answer": 0,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Opening.\nStep-by-Step Solution: Alan Sorry totals 1064 once Opening is excluded; the next best is Peptin at 922.\nExam Trap: Alan Sorry has the largest printed Opening and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "Alan Sorry has the largest printed Opening and still is not the answer, because that column is the one being left out.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:rank_on_derived"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Company",
      "Opening",
      "Joiners",
      "Resignations",
      "Attrition"
     ],
     "rows": [
      [
       "Alan Sorry",
       "3000",
       "640",
       "410",
       "14"
      ],
      [
       "Peptin",
       "2400",
       "380",
       "520",
       "22"
      ],
      [
       "Daikun",
       "1800",
       "410",
       "250",
       "11"
      ],
      [
       "Flip The Cart",
       "1200",
       "560",
       "300",
       "26"
      ],
      [
       "FedUp",
       "900",
       "210",
       "180",
       "20"
      ],
      [
       "Kingfudger",
       "600",
       "180",
       "240",
       "31"
      ]
     ],
     "alt": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year: 6 rows over the columns Opening, Joiners, Resignations, Attrition.",
     "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
    },
    "caption": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Alan Sorry",
      "Peptin",
      "Daikun",
      "Flip The Cart",
      "FedUp",
      "Kingfudger"
     ],
     "series": [
      {
       "name": "Opening",
       "values": [
        3000,
        2400,
        1800,
        1200,
        900,
        600
       ]
      },
      {
       "name": "Joiners",
       "values": [
        640,
        380,
        410,
        560,
        210,
        180
       ]
      }
     ],
     "unit": "",
     "axis": "Opening and Joiners",
     "rows": [
      [
       "Alan Sorry",
       3000,
       640
      ],
      [
       "Peptin",
       2400,
       380
      ],
      [
       "Daikun",
       1800,
       410
      ],
      [
       "Flip The Cart",
       1200,
       560
      ],
      [
       "FedUp",
       900,
       210
      ],
      [
       "Kingfudger",
       600,
       180
      ]
     ],
     "alt": "Opening against Joiners, company by companies, as bars.",
     "caption": "Opening and Joiners for each company."
    }
   }
  ]
 },
 "di18-10-q01": {
  "id": "di18-10-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Area for D5 is",
  "options": [
   "49",
   "95",
   "304",
   "560"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Area is on row D5 and column Area, and the grid reads 95 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q02": {
  "id": "di18-10-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Area over the 5 districts, to the nearest whole number, is",
  "options": [
   "80",
   "71",
   "110",
   "79"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 397 over 5 rows, so the mean is 79.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q03": {
  "id": "di18-10-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Rainfall rise from D2 to D3?",
  "options": [
   "55.0%",
   "45.0%",
   "50.0%",
   "43.6%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: D2 reads 480 and D3 reads 720, a rise of 240, which is 50.0% of 480.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q04": {
  "id": "di18-10-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total districts for D2 was",
  "options": [
   "826",
   "1009",
   "1160",
   "640"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: D2 reads 64 + 224 + 480 + 58 across its 4 columns, which sums to 826.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q05": {
  "id": "di18-10-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which District had the highest Produce?",
  "options": [
   "D5",
   "D4",
   "D3",
   "D2"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: D5 reads 304 and D4 reads 138, so the highest is D5.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q06": {
  "id": "di18-10-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Produce recorded across all 5 districts did D4 account for? (Give one decimal place.)",
  "options": [
   "11.4%",
   "21.6%",
   "88.6%",
   "25.1%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. D4 contributed 138 out of 1209.\nStep-by-Step Solution: 138 divides by 1209, giving 11.4%.\nExam Trap: Dividing by the row total of D4 (640) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D4 (640) answers a different question.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "District",
      "Area",
      "Produce",
      "Rainfall",
      "Irrigated"
     ],
     "rows": [
      [
       "D1",
       "82",
       "246",
       "640",
       "41"
      ],
      [
       "D2",
       "64",
       "224",
       "480",
       "58"
      ],
      [
       "D3",
       "110",
       "297",
       "720",
       "33"
      ],
      [
       "D4",
       "46",
       "138",
       "390",
       "66"
      ],
      [
       "D5",
       "95",
       "304",
       "560",
       "49"
      ]
     ],
     "alt": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated: 5 rows over the columns Area, Produce, Rainfall, Irrigated.",
     "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
    },
    "caption": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5"
     ],
     "series": [
      {
       "name": "Area",
       "values": [
        82,
        64,
        110,
        46,
        95
       ]
      }
     ],
     "unit": "",
     "axis": "Area",
     "rows": [
      [
       "D1",
       82
      ],
      [
       "D2",
       64
      ],
      [
       "D3",
       110
      ],
      [
       "D4",
       46
      ],
      [
       "D5",
       95
      ]
     ],
     "alt": "Area, district by districts, as bars.",
     "caption": "Area for each district."
    }
   }
  ]
 },
 "di18-10-q07": {
  "id": "di18-10-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many days did T5 exceed T4 in Days?",
  "options": [
   "54",
   "45",
   "48",
   "42"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: T5 reads 124 and T4 reads 76 in Days, so the gap is 48.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q08": {
  "id": "di18-10-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Tests to the total Odis across all rows is closest to",
  "options": [
   "2.12",
   "1.47",
   "0.94",
   "0.47"
  ],
  "answer": 3,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Tests totals 51 and Odis totals 108, so the ratio is 0.47.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q09": {
  "id": "di18-10-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Tests for T5 is",
  "options": [
   "26",
   "10",
   "124",
   "22"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Tests is on row T5 and column Tests, and the grid reads 10 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q10": {
  "id": "di18-10-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Wins recorded across all 5 teams did T3 account for? (Give one decimal place.)",
  "options": [
   "30.6%",
   "15.0%",
   "69.4%",
   "10.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. T3 contributed 41 out of 134.\nStep-by-Step Solution: 41 divides by 134, giving 30.6%.\nExam Trap: Dividing by the row total of T3 (273) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of T3 (273) answers a different question.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q11": {
  "id": "di18-10-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the teams by Days from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "T1 and T5",
   "T5 and T2",
   "T2 and T4",
   "T3 and T1"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is T3 (186), T1 (148), T5 (124), T2 (112), T4 (76); the largest step down is T3 to T1 at 38.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "RANK",
   "device:biggest_drop"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q12": {
  "id": "di18-10-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking Odis minus Tests in each row, the smallest such figure among the teams is at most",
  "options": [
   "6",
   "7",
   "8",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: The quantity is built per row first, then the minimum is taken; it is not the gap between the two column totals.\nStep-by-Step Solution: T4 gives the smallest Odis - Tests at 6, which is at most 6.\nExam Trap: Subtracting the column totals gives a much larger number and answers a question nobody asked.",
  "shortcut": "Build the column once per row, then read off the smallest.",
  "trap": "Subtracting the column totals gives a much larger number and answers a question nobody asked.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "BOUND",
   "device:min_is_at_most"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Team",
      "Days",
      "Tests",
      "Odis",
      "Wins"
     ],
     "rows": [
      [
       "T1",
       "148",
       "12",
       "24",
       "31"
      ],
      [
       "T2",
       "112",
       "8",
       "19",
       "22"
      ],
      [
       "T3",
       "186",
       "15",
       "31",
       "41"
      ],
      [
       "T4",
       "76",
       "6",
       "12",
       "14"
      ],
      [
       "T5",
       "124",
       "10",
       "22",
       "26"
      ]
     ],
     "alt": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won: 5 rows over the columns Days, Tests, Odis, Wins.",
     "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
    },
    "caption": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "T1",
      "T2",
      "T3",
      "T4",
      "T5"
     ],
     "series": [
      {
       "name": "Tests",
       "values": [
        12,
        8,
        15,
        6,
        10
       ]
      },
      {
       "name": "Odis",
       "values": [
        24,
        19,
        31,
        12,
        22
       ]
      }
     ],
     "unit": "",
     "axis": "Tests and Odis",
     "rows": [
      [
       "T1",
       12,
       24
      ],
      [
       "T2",
       8,
       19
      ],
      [
       "T3",
       15,
       31
      ],
      [
       "T4",
       6,
       12
      ],
      [
       "T5",
       10,
       22
      ]
     ],
     "alt": "Tests against Odis, team by teams, as bars.",
     "caption": "Tests and Odis for each team."
    }
   }
  ]
 },
 "di18-10-q13": {
  "id": "di18-10-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Port had the highest Rate?",
  "options": [
   "Kandla",
   "Kochi",
   "Mumbai",
   "Chennai"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Kochi reads 24 and Mundra reads 9, so the highest is Kochi.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di18-10-q14": {
  "id": "di18-10-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total ports for Mumbai was",
  "options": [
   "253",
   "484",
   "616",
   "357"
  ],
  "answer": 0,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Mumbai reads 180 + 21 + 44 + 8 across its 4 columns, which sums to 253.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di18-10-q15": {
  "id": "di18-10-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many Rs.1000 did Kochi exceed Mumbai in Rate?",
  "options": [
   "6",
   "2",
   "3",
   "8"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Kochi reads 24 and Mumbai reads 21 in Rate, so the gap is 3.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di18-10-q16": {
  "id": "di18-10-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Berths recorded across all 6 ports did Kandla account for? (Give one decimal place.)",
  "options": [
   "20.3%",
   "2.9%",
   "79.7%",
   "30.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Kandla contributed 14 out of 69.\nStep-by-Step Solution: 14 divides by 69, giving 20.3%.\nExam Trap: Dividing by the row total of Kandla (484) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Kandla (484) answers a different question.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di18-10-q17": {
  "id": "di18-10-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Berths rise from Kandla to Mundra?",
  "options": [
   "37.5%",
   "55.0%",
   "45.0%",
   "50.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Kandla reads 14 and Mundra reads 21, a rise of 7, which is 50.0% of 14.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di18-10-q18": {
  "id": "di18-10-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many ports were above the average Berths of all 6 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 69 over 6 rows, so the average is 11.5, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "COUNT",
   "device:count_above_mean"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Port",
      "Tonnage",
      "Rate",
      "Dwell",
      "Berths"
     ],
     "rows": [
      [
       "Kandla",
       "420",
       "12",
       "38",
       "14"
      ],
      [
       "Mundra",
       "560",
       "9",
       "26",
       "21"
      ],
      [
       "Mumbai",
       "180",
       "21",
       "44",
       "8"
      ],
      [
       "Chennai",
       "300",
       "15",
       "31",
       "11"
      ],
      [
       "Vizag",
       "240",
       "18",
       "36",
       "9"
      ],
      [
       "Kochi",
       "140",
       "24",
       "29",
       "6"
      ]
     ],
     "alt": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service: 6 rows over the columns Tonnage, Rate, Dwell, Berths.",
     "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
    },
    "caption": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Kandla",
      "Mundra",
      "Mumbai",
      "Chennai",
      "Vizag",
      "Kochi"
     ],
     "series": [
      {
       "name": "Tonnage",
       "values": [
        420,
        560,
        180,
        300,
        240,
        140
       ]
      }
     ],
     "unit": "",
     "axis": "Tonnage",
     "rows": [
      [
       "Kandla",
       420
      ],
      [
       "Mundra",
       560
      ],
      [
       "Mumbai",
       180
      ],
      [
       "Chennai",
       300
      ],
      [
       "Vizag",
       240
      ],
      [
       "Kochi",
       140
      ]
     ],
     "alt": "Tonnage, port by ports, as bars.",
     "caption": "Tonnage for each port."
    }
   }
  ]
 },
 "di6-01-q01": {
  "id": "di6-01-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Format had the lowest Floor?",
  "options": [
   "Online",
   "Hypermarket",
   "Supermarket",
   "Cash and carry"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Online reads 12 and Hypermarket reads 180, so the lowest is Online.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-01-q02": {
  "id": "di6-01-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Staff recorded across all 5 formats did Online account for? (Give one decimal place.)",
  "options": [
   "10.9%",
   "13.3%",
   "19.6%",
   "86.7%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. Online contributed 760 out of 5710.\nStep-by-Step Solution: 760 divides by 5710, giving 13.3%.\nExam Trap: Dividing by the row total of Online (3872) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Online (3872) answers a different question.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-01-q03": {
  "id": "di6-01-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Staff for Supermarket is",
  "options": [
   "68",
   "95",
   "1450",
   "2600"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Staff is on row Supermarket and column Staff, and the grid reads 1450 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-01-q04": {
  "id": "di6-01-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total formats for Online was",
  "options": [
   "2628",
   "3872",
   "6304",
   "4213"
  ],
  "answer": 1,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: Online reads 3100 + 0 + 12 + 760 across its 4 columns, which sums to 3872.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-01-q05": {
  "id": "di6-01-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k sqft did Hypermarket exceed Online in Floor?",
  "options": [
   "156",
   "168",
   "148",
   "188"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Hypermarket reads 180 and Online reads 12 in Floor, so the gap is 168.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "DIFF",
   "device:row_gap"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-01-q06": {
  "id": "di6-01-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Stores over the 5 formats, to the nearest whole number, is",
  "options": [
   "60",
   "57",
   "210",
   "63"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 316 over 5 rows, so the mean is 63.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Format",
      "Revenue",
      "Stores",
      "Floor",
      "Staff"
     ],
     "rows": [
      [
       "Hypermarket",
       "4200",
       "24",
       "180",
       "1900"
      ],
      [
       "Supermarket",
       "2600",
       "68",
       "95",
       "1450"
      ],
      [
       "Convenience",
       "1400",
       "210",
       "38",
       "980"
      ],
      [
       "Online",
       "3100",
       "0",
       "12",
       "760"
      ],
      [
       "Cash and carry",
       "1800",
       "14",
       "140",
       "620"
      ]
     ],
     "alt": "Five retail formats report revenue, store count, floor area and staff: 5 rows over the columns Revenue, Stores, Floor, Staff.",
     "caption": "Five retail formats report revenue, store count, floor area and staff."
    },
    "caption": "Five retail formats report revenue, store count, floor area and staff."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "Hypermarket",
      "Supermarket",
      "Convenience",
      "Online",
      "Cash and carry"
     ],
     "series": [
      {
       "name": "Stores",
       "values": [
        24,
        68,
        210,
        0,
        14
       ]
      }
     ],
     "unit": "",
     "axis": "Stores",
     "rows": [
      [
       "Hypermarket",
       24
      ],
      [
       "Supermarket",
       68
      ],
      [
       "Convenience",
       210
      ],
      [
       "Online",
       0
      ],
      [
       "Cash and carry",
       14
      ]
     ],
     "alt": "Stores, format by formats, as bars.",
     "caption": "Stores for each format."
    }
   }
  ]
 },
 "di6-02-q01": {
  "id": "di6-02-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Electors to the total Polled across all rows is closest to",
  "options": [
   "3.02",
   "1.51",
   "0.66",
   "2.51"
  ],
  "answer": 1,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Electors totals 6080 and Polled totals 4027, so the ratio is 1.51.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-02-q02": {
  "id": "di6-02-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Valid over the 5 constituencies, to the nearest whole number, is",
  "options": [
   "783",
   "780",
   "705",
   "1251"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 3914 over 5 rows, so the mean is 783.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:column_average"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-02-q03": {
  "id": "di6-02-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Constituency had the highest Electors?",
  "options": [
   "E4",
   "E5",
   "E3",
   "E1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: E3 reads 1860 and E4 reads 640, so the highest is E3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-02-q04": {
  "id": "di6-02-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Valid rise from E2 to E3?",
  "options": [
   "63.3%",
   "79.0%",
   "69.0%",
   "74.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: E2 reads 719 and E3 reads 1251, a rise of 532, which is 74.0% of 719.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-02-q05": {
  "id": "di6-02-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Candidates recorded across all 5 constituencies did E1 account for? (Give one decimal place.)",
  "options": [
   "77.8%",
   "17.5%",
   "22.2%",
   "0.4%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. E1 contributed 14 out of 63.\nStep-by-Step Solution: 14 divides by 63, giving 22.2%.\nExam Trap: Dividing by the row total of E1 (3343) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of E1 (3343) answers a different question.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-02-q06": {
  "id": "di6-02-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Electors for E4 is",
  "options": [
   "381",
   "8",
   "640",
   "392"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Electors is on row E4 and column Electors, and the grid reads 640 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Constituency",
      "Electors",
      "Polled",
      "Valid",
      "Candidates"
     ],
     "rows": [
      [
       "E1",
       "1420",
       "968",
       "941",
       "14"
      ],
      [
       "E2",
       "1180",
       "742",
       "719",
       "11"
      ],
      [
       "E3",
       "1860",
       "1284",
       "1251",
       "18"
      ],
      [
       "E4",
       "640",
       "392",
       "381",
       "8"
      ],
      [
       "E5",
       "980",
       "641",
       "622",
       "12"
      ]
     ],
     "alt": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray: 5 rows over the columns Electors, Polled, Valid, Candidates.",
     "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
    },
    "caption": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "E1",
      "E2",
      "E3",
      "E4",
      "E5"
     ],
     "series": [
      {
       "name": "Electors",
       "values": [
        1420,
        1180,
        1860,
        640,
        980
       ]
      },
      {
       "name": "Polled",
       "values": [
        968,
        742,
        1284,
        392,
        641
       ]
      }
     ],
     "unit": "",
     "axis": "Electors and Polled",
     "rows": [
      [
       "E1",
       1420,
       968
      ],
      [
       "E2",
       1180,
       742
      ],
      [
       "E3",
       1860,
       1284
      ],
      [
       "E4",
       640,
       392
      ],
      [
       "E5",
       980,
       641
      ]
     ],
     "alt": "Electors against Polled, constituency by constituencies, as bars.",
     "caption": "Electors and Polled for each constituency."
    }
   }
  ]
 },
 "di6-03-q01": {
  "id": "di6-03-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Overdue rise from L2 to L3?",
  "options": [
   "118.3%",
   "108.3%",
   "113.3%",
   "75.0%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: L2 reads 240 and L3 reads 512, a rise of 272, which is 113.3% of 240.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "CHANGE",
   "device:period_change"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 },
 "di6-03-q02": {
  "id": "di6-03-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Section had the highest Members?",
  "options": [
   "L4",
   "L3",
   "L1",
   "L2"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: L3 reads 1860 and L4 reads 420, so the highest is L3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "EXTREME",
   "device:extreme_row"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 },
 "di6-03-q03": {
  "id": "di6-03-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The number of Members for L5 is",
  "options": [
   "2600",
   "7300",
   "168",
   "680"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Members is on row L5 and column Members, and the grid reads 680 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "READ",
   "device:read_cell"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 },
 "di6-03-q04": {
  "id": "di6-03-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Issues to the total Overdue across all rows is closest to",
  "options": [
   "45.85",
   "0.02",
   "46.85",
   "91.69"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Issues totals 64000 and Overdue totals 1396, so the ratio is 45.85.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "RATIO",
   "device:ratio_of_totals"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 },
 "di6-03-q05": {
  "id": "di6-03-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Overdue recorded across all 5 sections did L5 account for? (Give one decimal place.)",
  "options": [
   "1.6%",
   "88.0%",
   "27.2%",
   "12.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. L5 contributed 168 out of 1396.\nStep-by-Step Solution: 168 divides by 1396, giving 12.0%.\nExam Trap: Dividing by the row total of L5 (10748) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of L5 (10748) answers a different question.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "PERCENT",
   "device:share_of_column"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 },
 "di6-03-q06": {
  "id": "di6-03-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Total sections for L1 was",
  "options": [
   "32772",
   "6416",
   "24420",
   "13400"
  ],
  "answer": 2,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: L1 reads 4200 + 18600 + 1240 + 380 across its 4 columns, which sums to 24420.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
  "shortcut": "Add across the one row.",
  "trap": "Reading down a column instead of across the row is the usual slip.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "ROWSUM",
   "device:row_total"
  ],
  "figures": [
   {
    "kind": "data-table",
    "spec": {
     "columns": [
      "Section",
      "Titles",
      "Issues",
      "Members",
      "Overdue"
     ],
     "rows": [
      [
       "L1",
       "4200",
       "18600",
       "1240",
       "380"
      ],
      [
       "L2",
       "3100",
       "9200",
       "860",
       "240"
      ],
      [
       "L3",
       "5600",
       "24800",
       "1860",
       "512"
      ],
      [
       "L4",
       "1800",
       "4100",
       "420",
       "96"
      ],
      [
       "L5",
       "2600",
       "7300",
       "680",
       "168"
      ]
     ],
     "alt": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue: 5 rows over the columns Titles, Issues, Members, Overdue.",
     "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
    },
    "caption": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue."
   },
   {
    "kind": "bar-chart",
    "spec": {
     "categories": [
      "L1",
      "L2",
      "L3",
      "L4",
      "L5"
     ],
     "series": [
      {
       "name": "Issues",
       "values": [
        18600,
        9200,
        24800,
        4100,
        7300
       ]
      }
     ],
     "unit": "",
     "axis": "Issues",
     "rows": [
      [
       "L1",
       18600
      ],
      [
       "L2",
       9200
      ],
      [
       "L3",
       24800
      ],
      [
       "L4",
       4100
      ],
      [
       "L5",
       7300
      ]
     ],
     "alt": "Issues, section by sections, as bars.",
     "caption": "Issues for each section."
    }
   }
  ]
 }
};

  var PAPERS = [
 {
  "id": "di18-01",
  "title": "DI Paper 01",
  "subtitle": "Broadband \u00b7 Alloy \u00b7 Airlines",
  "durationMin": 30,
  "ids": [
   "di18-01-q01",
   "di18-01-q02",
   "di18-01-q03",
   "di18-01-q04",
   "di18-01-q05",
   "di18-01-q06",
   "di18-01-q07",
   "di18-01-q08",
   "di18-01-q09",
   "di18-01-q10",
   "di18-01-q11",
   "di18-01-q12",
   "di18-01-q13",
   "di18-01-q14",
   "di18-01-q15",
   "di18-01-q16",
   "di18-01-q17",
   "di18-01-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Broadband",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-01-q01",
     "di18-01-q02",
     "di18-01-q03",
     "di18-01-q04",
     "di18-01-q05",
     "di18-01-q06"
    ],
    "caselet": "broadband"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Alloy",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-01-q07",
     "di18-01-q08",
     "di18-01-q09",
     "di18-01-q10",
     "di18-01-q11",
     "di18-01-q12"
    ],
    "caselet": "alloy"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Airlines",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-01-q13",
     "di18-01-q14",
     "di18-01-q15",
     "di18-01-q16",
     "di18-01-q17",
     "di18-01-q18"
    ],
    "caselet": "airlines"
   }
  ],
  "caselets": [
   "broadband",
   "alloy",
   "airlines"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-02",
  "title": "DI Paper 02",
  "subtitle": "Waste \u00b7 Canteen \u00b7 Insurance",
  "durationMin": 30,
  "ids": [
   "di18-02-q01",
   "di18-02-q02",
   "di18-02-q03",
   "di18-02-q04",
   "di18-02-q05",
   "di18-02-q06",
   "di18-02-q07",
   "di18-02-q08",
   "di18-02-q09",
   "di18-02-q10",
   "di18-02-q11",
   "di18-02-q12",
   "di18-02-q13",
   "di18-02-q14",
   "di18-02-q15",
   "di18-02-q16",
   "di18-02-q17",
   "di18-02-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Waste",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-02-q01",
     "di18-02-q02",
     "di18-02-q03",
     "di18-02-q04",
     "di18-02-q05",
     "di18-02-q06"
    ],
    "caselet": "waste"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Canteen",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-02-q07",
     "di18-02-q08",
     "di18-02-q09",
     "di18-02-q10",
     "di18-02-q11",
     "di18-02-q12"
    ],
    "caselet": "canteen"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Insurance",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-02-q13",
     "di18-02-q14",
     "di18-02-q15",
     "di18-02-q16",
     "di18-02-q17",
     "di18-02-q18"
    ],
    "caselet": "insurance"
   }
  ],
  "caselets": [
   "waste",
   "canteen",
   "insurance"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-03",
  "title": "DI Paper 03",
  "subtitle": "Power \u00b7 Irrigation \u00b7 Archive",
  "durationMin": 30,
  "ids": [
   "di18-03-q01",
   "di18-03-q02",
   "di18-03-q03",
   "di18-03-q04",
   "di18-03-q05",
   "di18-03-q06",
   "di18-03-q07",
   "di18-03-q08",
   "di18-03-q09",
   "di18-03-q10",
   "di18-03-q11",
   "di18-03-q12",
   "di18-03-q13",
   "di18-03-q14",
   "di18-03-q15",
   "di18-03-q16",
   "di18-03-q17",
   "di18-03-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Power",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-03-q01",
     "di18-03-q02",
     "di18-03-q03",
     "di18-03-q04",
     "di18-03-q05",
     "di18-03-q06"
    ],
    "caselet": "power"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Irrigation",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-03-q07",
     "di18-03-q08",
     "di18-03-q09",
     "di18-03-q10",
     "di18-03-q11",
     "di18-03-q12"
    ],
    "caselet": "irrigation"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Archive",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-03-q13",
     "di18-03-q14",
     "di18-03-q15",
     "di18-03-q16",
     "di18-03-q17",
     "di18-03-q18"
    ],
    "caselet": "archive"
   }
  ],
  "caselets": [
   "power",
   "irrigation",
   "archive"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-04",
  "title": "DI Paper 04",
  "subtitle": "Crops \u00b7 Solar \u00b7 Telecom",
  "durationMin": 30,
  "ids": [
   "di18-04-q01",
   "di18-04-q02",
   "di18-04-q03",
   "di18-04-q04",
   "di18-04-q05",
   "di18-04-q06",
   "di18-04-q07",
   "di18-04-q08",
   "di18-04-q09",
   "di18-04-q10",
   "di18-04-q11",
   "di18-04-q12",
   "di18-04-q13",
   "di18-04-q14",
   "di18-04-q15",
   "di18-04-q16",
   "di18-04-q17",
   "di18-04-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Crops",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-04-q01",
     "di18-04-q02",
     "di18-04-q03",
     "di18-04-q04",
     "di18-04-q05",
     "di18-04-q06"
    ],
    "caselet": "crops"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Solar",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-04-q07",
     "di18-04-q08",
     "di18-04-q09",
     "di18-04-q10",
     "di18-04-q11",
     "di18-04-q12"
    ],
    "caselet": "solar"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Telecom",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-04-q13",
     "di18-04-q14",
     "di18-04-q15",
     "di18-04-q16",
     "di18-04-q17",
     "di18-04-q18"
    ],
    "caselet": "telecom"
   }
  ],
  "caselets": [
   "crops",
   "solar",
   "telecom"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-05",
  "title": "DI Paper 05",
  "subtitle": "Rainfall \u00b7 Schools \u00b7 Exports",
  "durationMin": 30,
  "ids": [
   "di18-05-q01",
   "di18-05-q02",
   "di18-05-q03",
   "di18-05-q04",
   "di18-05-q05",
   "di18-05-q06",
   "di18-05-q07",
   "di18-05-q08",
   "di18-05-q09",
   "di18-05-q10",
   "di18-05-q11",
   "di18-05-q12",
   "di18-05-q13",
   "di18-05-q14",
   "di18-05-q15",
   "di18-05-q16",
   "di18-05-q17",
   "di18-05-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Rainfall",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-05-q01",
     "di18-05-q02",
     "di18-05-q03",
     "di18-05-q04",
     "di18-05-q05",
     "di18-05-q06"
    ],
    "caselet": "rainfall"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Schools",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-05-q07",
     "di18-05-q08",
     "di18-05-q09",
     "di18-05-q10",
     "di18-05-q11",
     "di18-05-q12"
    ],
    "caselet": "schools"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Exports",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-05-q13",
     "di18-05-q14",
     "di18-05-q15",
     "di18-05-q16",
     "di18-05-q17",
     "di18-05-q18"
    ],
    "caselet": "exports"
   }
  ],
  "caselets": [
   "rainfall",
   "schools",
   "exports"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-06",
  "title": "DI Paper 06",
  "subtitle": "Trains \u00b7 Hotels \u00b7 Employment",
  "durationMin": 30,
  "ids": [
   "di18-06-q01",
   "di18-06-q02",
   "di18-06-q03",
   "di18-06-q04",
   "di18-06-q05",
   "di18-06-q06",
   "di18-06-q07",
   "di18-06-q08",
   "di18-06-q09",
   "di18-06-q10",
   "di18-06-q11",
   "di18-06-q12",
   "di18-06-q13",
   "di18-06-q14",
   "di18-06-q15",
   "di18-06-q16",
   "di18-06-q17",
   "di18-06-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Trains",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-06-q01",
     "di18-06-q02",
     "di18-06-q03",
     "di18-06-q04",
     "di18-06-q05",
     "di18-06-q06"
    ],
    "caselet": "trains"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Hotels",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-06-q07",
     "di18-06-q08",
     "di18-06-q09",
     "di18-06-q10",
     "di18-06-q11",
     "di18-06-q12"
    ],
    "caselet": "hotels"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Employment",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-06-q13",
     "di18-06-q14",
     "di18-06-q15",
     "di18-06-q16",
     "di18-06-q17",
     "di18-06-q18"
    ],
    "caselet": "employment"
   }
  ],
  "caselets": [
   "trains",
   "hotels",
   "employment"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-07",
  "title": "DI Paper 07",
  "subtitle": "Placements \u00b7 Sports Nutrition \u00b7 Ferry",
  "durationMin": 30,
  "ids": [
   "di18-07-q01",
   "di18-07-q02",
   "di18-07-q03",
   "di18-07-q04",
   "di18-07-q05",
   "di18-07-q06",
   "di18-07-q07",
   "di18-07-q08",
   "di18-07-q09",
   "di18-07-q10",
   "di18-07-q11",
   "di18-07-q12",
   "di18-07-q13",
   "di18-07-q14",
   "di18-07-q15",
   "di18-07-q16",
   "di18-07-q17",
   "di18-07-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Placements",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-07-q01",
     "di18-07-q02",
     "di18-07-q03",
     "di18-07-q04",
     "di18-07-q05",
     "di18-07-q06"
    ],
    "caselet": "placements"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Sports Nutrition",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-07-q07",
     "di18-07-q08",
     "di18-07-q09",
     "di18-07-q10",
     "di18-07-q11",
     "di18-07-q12"
    ],
    "caselet": "sports-nutrition"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Ferry",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-07-q13",
     "di18-07-q14",
     "di18-07-q15",
     "di18-07-q16",
     "di18-07-q17",
     "di18-07-q18"
    ],
    "caselet": "ferry"
   }
  ],
  "caselets": [
   "placements",
   "sports-nutrition",
   "ferry"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-08",
  "title": "DI Paper 08",
  "subtitle": "Banks \u00b7 Fertiliser \u00b7 Dairy",
  "durationMin": 30,
  "ids": [
   "di18-08-q01",
   "di18-08-q02",
   "di18-08-q03",
   "di18-08-q04",
   "di18-08-q05",
   "di18-08-q06",
   "di18-08-q07",
   "di18-08-q08",
   "di18-08-q09",
   "di18-08-q10",
   "di18-08-q11",
   "di18-08-q12",
   "di18-08-q13",
   "di18-08-q14",
   "di18-08-q15",
   "di18-08-q16",
   "di18-08-q17",
   "di18-08-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Banks",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-08-q01",
     "di18-08-q02",
     "di18-08-q03",
     "di18-08-q04",
     "di18-08-q05",
     "di18-08-q06"
    ],
    "caselet": "banks"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Fertiliser",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-08-q07",
     "di18-08-q08",
     "di18-08-q09",
     "di18-08-q10",
     "di18-08-q11",
     "di18-08-q12"
    ],
    "caselet": "fertiliser"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Dairy",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-08-q13",
     "di18-08-q14",
     "di18-08-q15",
     "di18-08-q16",
     "di18-08-q17",
     "di18-08-q18"
    ],
    "caselet": "dairy"
   }
  ],
  "caselets": [
   "banks",
   "fertiliser",
   "dairy"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-09",
  "title": "DI Paper 09",
  "subtitle": "Battery \u00b7 Metro \u00b7 Companies",
  "durationMin": 30,
  "ids": [
   "di18-09-q01",
   "di18-09-q02",
   "di18-09-q03",
   "di18-09-q04",
   "di18-09-q05",
   "di18-09-q06",
   "di18-09-q07",
   "di18-09-q08",
   "di18-09-q09",
   "di18-09-q10",
   "di18-09-q11",
   "di18-09-q12",
   "di18-09-q13",
   "di18-09-q14",
   "di18-09-q15",
   "di18-09-q16",
   "di18-09-q17",
   "di18-09-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Battery",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-09-q01",
     "di18-09-q02",
     "di18-09-q03",
     "di18-09-q04",
     "di18-09-q05",
     "di18-09-q06"
    ],
    "caselet": "battery"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Metro",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-09-q07",
     "di18-09-q08",
     "di18-09-q09",
     "di18-09-q10",
     "di18-09-q11",
     "di18-09-q12"
    ],
    "caselet": "metro"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Companies",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-09-q13",
     "di18-09-q14",
     "di18-09-q15",
     "di18-09-q16",
     "di18-09-q17",
     "di18-09-q18"
    ],
    "caselet": "companies"
   }
  ],
  "caselets": [
   "battery",
   "metro",
   "companies"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di18-10",
  "title": "DI Paper 10",
  "subtitle": "Agriculture \u00b7 Sports \u00b7 Ports",
  "durationMin": 30,
  "ids": [
   "di18-10-q01",
   "di18-10-q02",
   "di18-10-q03",
   "di18-10-q04",
   "di18-10-q05",
   "di18-10-q06",
   "di18-10-q07",
   "di18-10-q08",
   "di18-10-q09",
   "di18-10-q10",
   "di18-10-q11",
   "di18-10-q12",
   "di18-10-q13",
   "di18-10-q14",
   "di18-10-q15",
   "di18-10-q16",
   "di18-10-q17",
   "di18-10-q18"
  ],
  "sections": [
   {
    "key": "b1",
    "short": "DI-1",
    "label": "Agriculture",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-10-q01",
     "di18-10-q02",
     "di18-10-q03",
     "di18-10-q04",
     "di18-10-q05",
     "di18-10-q06"
    ],
    "caselet": "agriculture"
   },
   {
    "key": "b2",
    "short": "DI-2",
    "label": "Sports",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-10-q07",
     "di18-10-q08",
     "di18-10-q09",
     "di18-10-q10",
     "di18-10-q11",
     "di18-10-q12"
    ],
    "caselet": "sports"
   },
   {
    "key": "b3",
    "short": "DI-3",
    "label": "Ports",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di18-10-q13",
     "di18-10-q14",
     "di18-10-q15",
     "di18-10-q16",
     "di18-10-q17",
     "di18-10-q18"
    ],
    "caselet": "ports"
   }
  ],
  "caselets": [
   "agriculture",
   "sports",
   "ports"
  ],
  "note": "Three caselets, six questions each. Each block mixes a direct read, a comparison, a share, a change and an ordering, at the spread the real Indore DI block uses."
 },
 {
  "id": "di6-01",
  "title": "DI Drill 01",
  "subtitle": "Retail",
  "durationMin": 10,
  "ids": [
   "di6-01-q01",
   "di6-01-q02",
   "di6-01-q03",
   "di6-01-q04",
   "di6-01-q05",
   "di6-01-q06"
  ],
  "note": "One caselet, six questions, 10 minutes. A single block on one data set: use it when one device keeps costing you marks, not as a full paper.",
  "sections": [
   {
    "key": "b1",
    "short": "DI",
    "label": "Retail",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di6-01-q01",
     "di6-01-q02",
     "di6-01-q03",
     "di6-01-q04",
     "di6-01-q05",
     "di6-01-q06"
    ],
    "caselet": "retail"
   }
  ],
  "caselets": [
   "retail"
  ]
 },
 {
  "id": "di6-02",
  "title": "DI Drill 02",
  "subtitle": "Elections",
  "durationMin": 10,
  "ids": [
   "di6-02-q01",
   "di6-02-q02",
   "di6-02-q03",
   "di6-02-q04",
   "di6-02-q05",
   "di6-02-q06"
  ],
  "note": "One caselet, six questions, 10 minutes. A single block on one data set: use it when one device keeps costing you marks, not as a full paper.",
  "sections": [
   {
    "key": "b1",
    "short": "DI",
    "label": "Elections",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di6-02-q01",
     "di6-02-q02",
     "di6-02-q03",
     "di6-02-q04",
     "di6-02-q05",
     "di6-02-q06"
    ],
    "caselet": "elections"
   }
  ],
  "caselets": [
   "elections"
  ]
 },
 {
  "id": "di6-03",
  "title": "DI Drill 03",
  "subtitle": "Library",
  "durationMin": 10,
  "ids": [
   "di6-03-q01",
   "di6-03-q02",
   "di6-03-q03",
   "di6-03-q04",
   "di6-03-q05",
   "di6-03-q06"
  ],
  "note": "One caselet, six questions, 10 minutes. A single block on one data set: use it when one device keeps costing you marks, not as a full paper.",
  "sections": [
   {
    "key": "b1",
    "short": "DI",
    "label": "Library",
    "qtype": "mcq",
    "count": 6,
    "durationMin": 10,
    "questionIds": [
     "di6-03-q01",
     "di6-03-q02",
     "di6-03-q03",
     "di6-03-q04",
     "di6-03-q05",
     "di6-03-q06"
    ],
    "caselet": "library"
   }
  ],
  "caselets": [
   "library"
  ]
 }
];

  /* --------------------------------------------------------------------
   * Merge. Additive only: an id that already exists is left untouched.
   * ------------------------------------------------------------------ */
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

  function shelfFor(name, blurb) {
    for (var g = 0; g < stream.groups.length; g++) {
      if (stream.groups[g].group === name) return stream.groups[g];
    }
    var made = { group: name, blurb: blurb, items: [] };
    stream.groups.push(made);
    return made;
  }

  function push(shelf, paper) {
    var exists = shelf.items.some(function (it) { return it.id === paper.id; });
    if (exists) return;
    shelf.items.push({
      id: paper.id,
      kind: 'practice',
      // Sectionals in every sense except length, so the Sectional tab
      // lists them without the length floor being lowered for everything.
      shortSectional: true,
      blocks: ['di'],
      stream: 'LRDI',
      title: paper.title,
      subtitle: paper.subtitle,
      questionCount: paper.ids.length,
      durationMin: paper.durationMin,
      subject: 'LRDI',
      category: 'LRDI',
      subcategory: 'Data interpretation',
      subtopicGroup: 'Sectional Set',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: paper.note,
      difficulty: 'IPMAT Indore level \u00b7 DI \u00b7 exam mix',
      sections: paper.sections.map(function (sec) {
        return {
          key: sec.key,
          short: sec.short,
          label: sec.label,
          qtype: 'mcq',
          count: sec.count,
          durationMin: sec.durationMin,
          questionIds: sec.questionIds
        };
      })
    });
  }

  var shelf18 = shelfFor("Data Interpretation \u2014 18-Question Sets", "Ten DI papers: three caselets per paper, six questions on each, 18 questions in 30 minutes. +4 / \u22121. Built to the mix the papers actually set -- a named cell, a difference between two rows, a share, a change on the previous period, an ordering -- with the requirement-row items the 2026 paper asks. Measured by tools/di_sets/audit_mock.py against all 38 DI questions in the 2019-2026 papers.");
  var shelf6 = shelfFor("Data Interpretation \u2014 6-Question Drills", "Single-caselet drills: six questions on one data set in 10 minutes. Use them when one device keeps costing you marks, not as a full paper.");
  PAPERS.forEach(function (paper) {
    push(paper.ids.length === 18 ? shelf18 : shelf6, paper);
  });

  // Exposed for the content probe: what this file actually contributed, so a
  // silent failure to merge is visible rather than an empty shelf.
  window.ORBIT_DI_SETS = {
    papers: PAPERS.length,
    questions: added,
    long: PAPERS.filter(function (p) { return p.ids.length === 18; }).length,
    short: PAPERS.filter(function (p) { return p.ids.length === 6; }).length
  };
})();
