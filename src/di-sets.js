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
  "prompt": "How much higher is D1 than D5 in Connected?",
  "options": [
   "98",
   "112",
   "102",
   "105"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D1 reads 286 and D5 reads 181 in Connected, so the gap is 105.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-01-q02": {
  "id": "di18-01-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Speed recorded for D1?",
  "options": [
   "286",
   "640",
   "74",
   "420"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Speed is on row D1 and column Speed, and the grid reads 74 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-01-q03": {
  "id": "di18-01-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Complaints rise from D2 to D3?",
  "options": [
   "117.1%",
   "67.7%",
   "122.1%",
   "112.1%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: D2 reads 410 and D3 reads 890, a rise of 480, which is 117.1% of 410.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-01-q04": {
  "id": "di18-01-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Households over the 5 districts, to the nearest whole number, is",
  "options": [
   "346",
   "350",
   "311",
   "560"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 1730 over 5 rows, so the mean is 346.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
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
  "prompt": "Which District had the highest Complaints?",
  "options": [
   "D1",
   "D3",
   "D4",
   "D5"
  ],
  "answer": 1,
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
 "di18-01-q06": {
  "id": "di18-01-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Households to the total Connected across all rows is closest to",
  "options": [
   "3.01",
   "1.50",
   "0.67",
   "2.50"
  ],
  "answer": 1,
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
  "prompt": "If only A4 is used, what is the smallest number of units of A4 that still meets every requirement shown?",
  "options": [
   "6",
   "10",
   "5",
   "8"
  ],
  "answer": 3,
  "explanation": "Key Concept: The binding requirement is the largest single-item demand, because one serving count has to clear all of them at once.\nStep-by-Step Solution: One units of A4 gives Carbon 16, Manganese 8, Nickel 6, Chromium 14. The units needed are Carbon needs 6, Manganese needs 4, Nickel needs 7, Chromium needs 8, so the plan needs 8.\nExam Trap: Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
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
 "di18-01-q08": {
  "id": "di18-01-q08",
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
 "di18-01-q09": {
  "id": "di18-01-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many pts did A3 exceed A4 in Carbon?",
  "options": [
   "9",
   "4",
   "2",
   "6"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: A3 reads 20 and A4 reads 16 in Carbon, so the gap is 4.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "By what percentage did Carbon rise from A2 to A3?",
  "options": [
   "150.0%",
   "155.0%",
   "145.0%",
   "160.0%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: A2 reads 8 and A3 reads 20, a rise of 12, which is 150.0% of 8.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
  "prompt": "The average Chromium over the 5 alloys, to the nearest whole number, is",
  "options": [
   "13",
   "24",
   "15",
   "20"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 76 over 5 rows, so the mean is 15.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
  "prompt": "Which Alloy had the largest total across the other 3 elements combined, with Nickel left out?",
  "options": [
   "A3",
   "A4",
   "A1",
   "A2"
  ],
  "answer": 0,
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
 "di18-01-q13": {
  "id": "di18-01-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many aircraft did A3 exceed A5 in Aircraft?",
  "options": [
   "19",
   "14",
   "17",
   "15"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: A3 reads 36 and A5 reads 19 in Aircraft, so the gap is 17.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-01-q14": {
  "id": "di18-01-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Filled recorded for A1?",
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
 "di18-01-q15": {
  "id": "di18-01-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Airline had the highest Seats?",
  "options": [
   "A3",
   "A5",
   "A1",
   "A2"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: A3 reads 5600 and A4 reads 1800, so the highest is A3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-01-q16": {
  "id": "di18-01-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Cancelled recorded across all 5 airlines did A1 account for? (Give one decimal place.)",
  "options": [
   "11.0%",
   "25.8%",
   "0.5%",
   "74.2%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. A1 contributed 42 out of 163.\nStep-by-Step Solution: 42 divides by 163, giving 25.8%.\nExam Trap: Dividing by the row total of A1 (7790) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of A1 (7790) answers a different question.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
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
  "prompt": "The average Filled over the 5 airlines, to the nearest whole number, is",
  "options": [
   "2790",
   "2509",
   "4340",
   "2788"
  ],
  "answer": 3,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 13940 over 5 rows, so the mean is 2788.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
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
  "prompt": "By what percentage did Aircraft rise from A2 to A3?",
  "options": [
   "71.4%",
   "35.7%",
   "76.4%",
   "66.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: A2 reads 21 and A3 reads 36, a rise of 15, which is 71.4% of 21.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-02-q01": {
  "id": "di18-02-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Generated to the total Segregated across all rows is closest to",
  "options": [
   "1.62",
   "0.62",
   "2.62",
   "3.25"
  ],
  "answer": 0,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Generated totals 1440 and Segregated totals 887, so the ratio is 1.62.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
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
  "prompt": "What is the Segregated recorded for W5?",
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
  "prompt": "The total of all four measures for W5 is",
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
  "prompt": "Which Ward had the lowest Landfill?",
  "options": [
   "W4",
   "W5",
   "W1",
   "W3"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: W4 reads 52 and W3 reads 172, so the lowest is W4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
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
  "prompt": "By what percentage did Processed rise from W4 to W5?",
  "options": [
   "20.6%",
   "82.1%",
   "72.1%",
   "77.1%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: W4 reads 96 and W5 reads 170, a rise of 74, which is 77.1% of 96.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-02-q07": {
  "id": "di18-02-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Revenue rise from C3 to C4?",
  "options": [
   "55.8%",
   "45.8%",
   "50.8%",
   "14.7%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: C3 reads 61 and C4 reads 92, a rise of 31, which is 50.8% of 61.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-02-q08": {
  "id": "di18-02-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Plates over the 5 counters, to the nearest whole number, is",
  "options": [
   "756",
   "760",
   "680",
   "1120"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 3780 over 5 rows, so the mean is 756.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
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
  "prompt": "What is the Cost recorded for C1?",
  "options": [
   "860",
   "68",
   "34",
   "42"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Cost is on row C1 and column Cost, and the grid reads 42 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "The ratio of the total Plates to the total Waste across all rows is closest to",
  "options": [
   "53.24",
   "26.62",
   "0.04",
   "27.62"
  ],
  "answer": 1,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Plates totals 3780 and Waste totals 142, so the ratio is 26.62.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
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
 "di18-02-q11": {
  "id": "di18-02-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Plates recorded across all 5 counters did C5 account for? (Give one decimal place.)",
  "options": [
   "22.8%",
   "19.6%",
   "83.6%",
   "80.4%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. C5 contributed 740 out of 3780.\nStep-by-Step Solution: 740 divides by 3780, giving 19.6%.\nExam Trap: Dividing by the row total of C5 (885) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of C5 (885) answers a different question.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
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
  "prompt": "Ranking the counters by Plates from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "C3 and C1",
   "C1 and C5",
   "C5 and C2",
   "C2 and C4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is C3 (1120), C1 (860), C5 (740), C2 (640), C4 (420); the largest step down is C3 to C1 at 260.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-02-q13": {
  "id": "di18-02-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is N1 than N4 in Settled?",
  "options": [
   "52",
   "48",
   "56",
   "50"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: N1 reads 88 and N4 reads 36 in Settled, so the gap is 52.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "What percentage of the total Policies recorded across all 5 insurers did N3 account for? (Give one decimal place.)",
  "options": [
   "17.5%",
   "67.6%",
   "10.4%",
   "32.4%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. N3 contributed 560 out of 1730.\nStep-by-Step Solution: 560 divides by 1730, giving 32.4%.\nExam Trap: Dividing by the row total of N3 (3193) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of N3 (3193) answers a different question.",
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
 "di18-02-q15": {
  "id": "di18-02-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Settled recorded for N5?",
  "options": [
   "1120",
   "58",
   "49",
   "260"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Settled is on row N5 and column Settled, and the grid reads 49 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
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
  "prompt": "The ratio of the total Policies to the total Claims across all rows is closest to",
  "options": [
   "8.63",
   "4.31",
   "0.23",
   "5.31"
  ],
  "answer": 1,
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
 "di18-02-q17": {
  "id": "di18-02-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Settled over the 5 insurers, to the nearest whole number, is",
  "options": [
   "65",
   "121",
   "72",
   "70"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 360 over 5 rows, so the mean is 72.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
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
  "prompt": "By what percentage did Premium rise from N2 to N3?",
  "options": [
   "65.3%",
   "47.4%",
   "70.3%",
   "60.3%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: N2 reads 1440 and N3 reads 2380, a rise of 940, which is 65.3% of 1440.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-03-q01": {
  "id": "di18-03-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Auxiliary over the 5 plants, to the nearest whole number, is",
  "options": [
   "11",
   "8",
   "10",
   "7"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 41 over 5 rows, so the mean is 8.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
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
 "di18-03-q02": {
  "id": "di18-03-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Capacity recorded for P3?",
  "options": [
   "62",
   "1500",
   "71",
   "11"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Capacity is on row P3 and column Capacity, and the grid reads 1500 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "How much higher is P1 than P5 in Load?",
  "options": [
   "4",
   "8",
   "3",
   "5"
  ],
  "answer": 0,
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
 "di18-03-q04": {
  "id": "di18-03-q04",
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
 "di18-03-q05": {
  "id": "di18-03-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Outage recorded across all 5 plants did P3 account for? (Give one decimal place.)",
  "options": [
   "3.8%",
   "65.7%",
   "9.9%",
   "34.3%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. P3 contributed 62 out of 181.\nStep-by-Step Solution: 62 divides by 181, giving 34.3%.\nExam Trap: Dividing by the row total of P3 (1644) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of P3 (1644) answers a different question.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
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
  "prompt": "Which Plant had the highest Capacity?",
  "options": [
   "P5",
   "P1",
   "P3",
   "P2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: P3 reads 1500 and P4 reads 600, so the highest is P3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-03-q07": {
  "id": "di18-03-q07",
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
 "di18-03-q08": {
  "id": "di18-03-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is Cotton than Wheat in Water?",
  "options": [
   "232",
   "268",
   "242",
   "250"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Cotton reads 700 and Wheat reads 450 in Water, so the gap is 250.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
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
  "prompt": "What is the Seed recorded for Cotton?",
  "options": [
   "20",
   "700",
   "120",
   "90"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Seed is on row Cotton and column Seed, and the grid reads 20 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-03-q10": {
  "id": "di18-03-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Crop had the lowest Seed?",
  "options": [
   "Paddy",
   "Cotton",
   "Wheat",
   "Sugarcane"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Cotton reads 20 and Wheat reads 100, so the lowest is Cotton.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-03-q11": {
  "id": "di18-03-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Nitrogen rise from Wheat to Sugarcane?",
  "options": [
   "113.3%",
   "103.3%",
   "108.3%",
   "20.0%"
  ],
  "answer": 2,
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
 "di18-03-q12": {
  "id": "di18-03-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the crops by Water from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Sugarcane and Paddy",
   "Paddy and Cotton",
   "Cotton and Wheat",
   "Wheat and Pulses"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Sugarcane (1800), Paddy (1200), Cotton (700), Wheat (450), Pulses (300); the largest step down is Sugarcane to Paddy at 600.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-03-q13": {
  "id": "di18-03-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Records to the total Digitised across all rows is closest to",
  "options": [
   "2.50",
   "3.01",
   "1.50",
   "0.67"
  ],
  "answer": 2,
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
  "prompt": "By what percentage did Records rise from L2 to L3?",
  "options": [
   "85.6%",
   "75.6%",
   "80.6%",
   "44.4%"
  ],
  "answer": 2,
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
 "di18-03-q15": {
  "id": "di18-03-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Collection had the highest Records?",
  "options": [
   "L1",
   "L3",
   "L2",
   "L5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: L3 reads 56000 and L4 reads 18000, so the highest is L3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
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
  "prompt": "What percentage of the total Digitised recorded across all 5 collections did L2 account for? (Give one decimal place.)",
  "options": [
   "35.1%",
   "85.1%",
   "36.3%",
   "14.9%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. L2 contributed 17200 out of 115100.\nStep-by-Step Solution: 17200 divides by 115100, giving 14.9%.\nExam Trap: Dividing by the row total of L2 (49072) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of L2 (49072) answers a different question.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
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
  "prompt": "By how many staff did L1 exceed L5 in Staff?",
  "options": [
   "4",
   "8",
   "9",
   "2"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: L1 reads 18 and L5 reads 14 in Staff, so the gap is 4.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-03-q18": {
  "id": "di18-03-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Queries over the 5 collections, to the nearest whole number, is",
  "options": [
   "1012",
   "1010",
   "911",
   "1860"
  ],
  "answer": 0,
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
 "di18-04-q01": {
  "id": "di18-04-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Yield recorded for Wheat?",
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
  "prompt": "The average Area over the 5 crops, to the nearest whole number, is",
  "options": [
   "86",
   "140",
   "96",
   "100"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 480 over 5 rows, so the mean is 96.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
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
  "prompt": "How much higher is Pulses than Maize in Price?",
  "options": [
   "4312",
   "3580",
   "3850",
   "3388"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Pulses reads 5600 and Maize reads 1750 in Price, so the gap is 3850.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "What percentage of the total Area recorded across all 5 crops did Pulses account for? (Give one decimal place.)",
  "options": [
   "1.6%",
   "80.2%",
   "12.5%",
   "19.8%"
  ],
  "answer": 3,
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
 "di18-04-q05": {
  "id": "di18-04-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Area rise from Maize to Pulses?",
  "options": [
   "36.7%",
   "26.7%",
   "31.7%",
   "21.7%"
  ],
  "answer": 1,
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
 "di18-04-q06": {
  "id": "di18-04-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Crop had the highest Price?",
  "options": [
   "Pulses",
   "Rice",
   "Maize",
   "Oilseeds"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Pulses reads 5600 and Maize reads 1750, so the highest is Pulses.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-04-q07": {
  "id": "di18-04-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did CUF rise from G3 to G4?",
  "options": [
   "41.4%",
   "31.4%",
   "36.4%",
   "12.0%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: G3 reads 22 and G4 reads 30, a rise of 8, which is 36.4% of 22.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-04-q08": {
  "id": "di18-04-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Generation recorded across all 5 sites did G3 account for? (Give one decimal place.)",
  "options": [
   "27.8%",
   "63.2%",
   "72.2%",
   "11.5%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. G3 contributed 316 out of 1135.\nStep-by-Step Solution: 316 divides by 1135, giving 27.8%.\nExam Trap: Dividing by the row total of G3 (500) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of G3 (500) answers a different question.",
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
 "di18-04-q09": {
  "id": "di18-04-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Tariff recorded for G4?",
  "options": [
   "30",
   "4",
   "50",
   "131"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Tariff is on row G4 and column Tariff, and the grid reads 4 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "How much higher is G5 than G4 in Generation?",
  "options": [
   "78",
   "116",
   "85",
   "97"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: G5 reads 228 and G4 reads 131 in Generation, so the gap is 97.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "Ranking the sites by Generation from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "G5 and G2",
   "G2 and G4",
   "G3 and G1",
   "G1 and G5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is G3 (316), G1 (264), G5 (228), G2 (196), G4 (131); the largest step down is G2 to G4 at 65.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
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
  "prompt": "Which Circle had the lowest Subscribers?",
  "options": [
   "Central",
   "West",
   "South",
   "East"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Central reads 41 and South reads 96, so the lowest is Central.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-04-q14": {
  "id": "di18-04-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Towers recorded for West?",
  "options": [
   "172",
   "3",
   "38",
   "74"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Towers is on row West and column Towers, and the grid reads 38 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "By what percentage did Churn rise from South to East?",
  "options": [
   "50.0%",
   "105.0%",
   "100.0%",
   "25.0%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: South reads 2 and East reads 4, a rise of 2, which is 100.0% of 2.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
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
  "prompt": "What percentage of the total Churn recorded across all 5 circles did West account for? (Give one decimal place.)",
  "options": [
   "12.5%",
   "18.8%",
   "1.0%",
   "81.3%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. West contributed 3 out of 16.\nStep-by-Step Solution: 3 divides by 16, giving 18.8%.\nExam Trap: Dividing by the row total of West (287) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of West (287) answers a different question.",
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
 "di18-04-q17": {
  "id": "di18-04-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is North than East in Towers?",
  "options": [
   "12",
   "16",
   "11",
   "14"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: North reads 42 and East reads 28 in Towers, so the gap is 14.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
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
  "prompt": "How many circles were above the average Subscribers of all 5 rows?",
  "options": [
   "4",
   "5",
   "3",
   "2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 351 over 5 rows, so the average is 70.2, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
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
  "prompt": "How much higher is M1 than M3 in Actual?",
  "options": [
   "410",
   "328",
   "492",
   "398"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: M1 reads 820 and M3 reads 410 in Actual, so the gap is 410.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-05-q02": {
  "id": "di18-05-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which State had the highest Reservoir?",
  "options": [
   "M1",
   "M5",
   "M4",
   "M2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: M4 reads 74 and M5 reads 14, so the highest is M4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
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
  "prompt": "By what percentage did Sowing rise from M3 to M4?",
  "options": [
   "55.0%",
   "60.0%",
   "9.5%",
   "65.0%"
  ],
  "answer": 1,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: M3 reads 55 and M4 reads 88, a rise of 33, which is 60.0% of 55.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
  "prompt": "The ratio of the total Actual to the total Normal across all rows is closest to",
  "options": [
   "2.02",
   "2.04",
   "1.02",
   "0.98"
  ],
  "answer": 2,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Actual totals 3340 and Normal totals 3280, so the ratio is 1.02.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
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
 "di18-05-q05": {
  "id": "di18-05-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Sowing recorded across all 5 states did M3 account for? (Give one decimal place.)",
  "options": [
   "5.7%",
   "84.1%",
   "25.5%",
   "15.9%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. M3 contributed 55 out of 345.\nStep-by-Step Solution: 55 divides by 345, giving 15.9%.\nExam Trap: Dividing by the row total of M3 (966) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of M3 (966) answers a different question.",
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
 "di18-05-q06": {
  "id": "di18-05-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Actual over the 5 states, to the nearest whole number, is",
  "options": [
   "601",
   "1180",
   "668",
   "670"
  ],
  "answer": 2,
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
 "di18-05-q07": {
  "id": "di18-05-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Students rise from S2 to S3?",
  "options": [
   "76.7%",
   "68.8%",
   "81.7%",
   "71.7%"
  ],
  "answer": 0,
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
 "di18-05-q08": {
  "id": "di18-05-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Students recorded for S5?",
  "options": [
   "947",
   "29",
   "1080",
   "42"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Students is on row S5 and column Students, and the grid reads 1080 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-05-q09": {
  "id": "di18-05-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Computers recorded across all 5 schools did S1 account for? (Give one decimal place.)",
  "options": [
   "1.4%",
   "76.9%",
   "15.0%",
   "23.1%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. S1 contributed 34 out of 147.\nStep-by-Step Solution: 34 divides by 147, giving 23.1%.\nExam Trap: Dividing by the row total of S1 (2424) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of S1 (2424) answers a different question.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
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
  "prompt": "By how many pupils did S5 exceed S2 in Students?",
  "options": [
   "194",
   "220",
   "205",
   "235"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: S5 reads 1080 and S2 reads 860 in Students, so the gap is 220.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-05-q11": {
  "id": "di18-05-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Students to the total Passed across all rows is closest to",
  "options": [
   "2.13",
   "2.26",
   "1.13",
   "0.88"
  ],
  "answer": 2,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Students totals 5340 and Passed totals 4723, so the ratio is 1.13.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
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
  "prompt": "Ranking the schools by Computers from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "S2 and S4",
   "S3 and S1",
   "S1 and S5",
   "S5 and S2"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is S3 (46), S1 (34), S5 (29), S2 (22), S4 (16); the largest step down is S3 to S1 at 12.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-05-q13": {
  "id": "di18-05-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is Textiles than Spices in Freight?",
  "options": [
   "110",
   "97",
   "123",
   "102"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Textiles reads 240 and Spices reads 130 in Freight, so the gap is 110.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-05-q14": {
  "id": "di18-05-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Commodity had the lowest Value?",
  "options": [
   "Steel",
   "Spices",
   "Pharma",
   "Gems"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Spices reads 2100 and Gems reads 8200, so the lowest is Spices.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-05-q15": {
  "id": "di18-05-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Buyers recorded across all 5 commodities did Gems account for? (Give one decimal place.)",
  "options": [
   "14.8%",
   "0.5%",
   "85.2%",
   "28.3%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Gems contributed 46 out of 311.\nStep-by-Step Solution: 46 divides by 311, giving 14.8%.\nExam Trap: Dividing by the row total of Gems (8580) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Gems (8580) answers a different question.",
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
 "di18-05-q16": {
  "id": "di18-05-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Volume recorded for Gems?",
  "options": [
   "310",
   "24",
   "8200",
   "46"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Volume is on row Gems and column Volume, and the grid reads 24 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "The ratio of the total Value to the total Freight across all rows is closest to",
  "options": [
   "22.78",
   "43.57",
   "21.78",
   "0.05"
  ],
  "answer": 2,
  "explanation": "Key Concept: Both sides of a ratio are totals of their own column, not one cell each.\nStep-by-Step Solution: Value totals 28100 and Freight totals 1290, so the ratio is 21.78.\nExam Trap: Inverting the ratio is offered, so the direction has to be read from the wording.",
  "shortcut": "Total each column, then divide once.",
  "trap": "Inverting the ratio is offered, so the direction has to be read from the wording.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "By what percentage did Freight rise from Pharma to Steel?",
  "options": [
   "126.1%",
   "116.1%",
   "131.1%",
   "121.1%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Pharma reads 190 and Steel reads 420, a rise of 230, which is 121.1% of 190.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-06-q01": {
  "id": "di18-06-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Run recorded for Z3?",
  "options": [
   "1200",
   "900",
   "64",
   "154"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Run is on row Z3 and column Run, and the grid reads 1200 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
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
  "prompt": "What percentage of the total Cancelled recorded across all 5 zones did Z1 account for? (Give one decimal place.)",
  "options": [
   "22.0%",
   "2.4%",
   "78.0%",
   "13.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Z1 contributed 42 out of 191.\nStep-by-Step Solution: 42 divides by 191, giving 22.0%.\nExam Trap: Dividing by the row total of Z1 (1762) answers a different question.",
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
 "di18-06-q03": {
  "id": "di18-06-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many trains did Z1 exceed Z5 in Cancelled?",
  "options": [
   "23",
   "17",
   "21",
   "19"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Z1 reads 42 and Z5 reads 21 in Cancelled, so the gap is 21.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "Which Zone had the lowest Freight?",
  "options": [
   "Z4",
   "Z5",
   "Z3",
   "Z1"
  ],
  "answer": 1,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Z5 reads 78 and Z3 reads 154, so the lowest is Z5.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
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
 "di18-06-q06": {
  "id": "di18-06-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Cancelled rise from Z2 to Z3?",
  "options": [
   "151.2%",
   "141.2%",
   "156.2%",
   "146.2%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Z2 reads 26 and Z3 reads 64, a rise of 38, which is 146.2% of 26.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-06-q07": {
  "id": "di18-06-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Rooms over the 5 hotels, to the nearest whole number, is",
  "options": [
   "167",
   "300",
   "186",
   "190"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 930 over 5 rows, so the mean is 186.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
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
  "prompt": "What percentage of the total Rooms recorded across all 5 hotels did H5 account for? (Give one decimal place.)",
  "options": [
   "19.4%",
   "9.7%",
   "1.0%",
   "90.3%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. H5 contributed 90 out of 930.\nStep-by-Step Solution: 90 divides by 930, giving 9.7%.\nExam Trap: Dividing by the row total of H5 (8695) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of H5 (8695) answers a different question.",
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
 "di18-06-q09": {
  "id": "di18-06-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many staff did H3 exceed H5 in Staff?",
  "options": [
   "30",
   "27",
   "33",
   "26"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: H3 reads 150 and H5 reads 120 in Staff, so the gap is 30.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-06-q11": {
  "id": "di18-06-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Staff recorded for H1?",
  "options": [
   "74",
   "6200",
   "210",
   "180"
  ],
  "answer": 2,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Staff is on row H1 and column Staff, and the grid reads 210 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-06-q12": {
  "id": "di18-06-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Hotel had the lowest Staff?",
  "options": [
   "H3",
   "H4",
   "H2",
   "H5"
  ],
  "answer": 3,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: H5 reads 120 and H4 reads 320, so the lowest is H5.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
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
  "prompt": "By what percentage did Wages rise from S2 to S3?",
  "options": [
   "36.2%",
   "26.2%",
   "31.2%",
   "23.1%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: S2 reads 18900 and S3 reads 24800, a rise of 5900, which is 31.2% of 18900.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
  "prompt": "The average Formal over the 5 sectors, to the nearest whole number, is",
  "options": [
   "128",
   "69",
   "70",
   "62"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 345 over 5 rows, so the mean is 69.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
  "prompt": "What is the Workers recorded for S1?",
  "options": [
   "96",
   "21400",
   "4",
   "420"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Workers is on row S1 and column Workers, and the grid reads 420 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-06-q16": {
  "id": "di18-06-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Formal recorded across all 5 sectors did S4 account for? (Give one decimal place.)",
  "options": [
   "93.6%",
   "16.8%",
   "6.4%",
   "0.1%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. S4 contributed 22 out of 345.\nStep-by-Step Solution: 22 divides by 345, giving 6.4%.\nExam Trap: Dividing by the row total of S4 (15803) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of S4 (15803) answers a different question.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
  "prompt": "Which Sector had the highest Workers?",
  "options": [
   "S5",
   "S2",
   "S4",
   "S3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: S3 reads 560 and S4 reads 180, so the highest is S3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-06-q18": {
  "id": "di18-06-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is S3 than S2 in Formal?",
  "options": [
   "87",
   "81",
   "93",
   "70"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: S3 reads 128 and S2 reads 41 in Formal, so the gap is 87.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
   "I4",
   "I5",
   "I1",
   "I3"
  ],
  "answer": 3,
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
  "prompt": "The ratio of the total Appeared to the total Placed across all rows is closest to",
  "options": [
   "2.12",
   "2.24",
   "1.12",
   "0.89"
  ],
  "answer": 2,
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
 "di18-07-q03": {
  "id": "di18-07-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Appeared recorded across all 5 institutes did I3 account for? (Give one decimal place.)",
  "options": [
   "13.3%",
   "26.7%",
   "31.1%",
   "73.3%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. I3 contributed 480 out of 1800.\nStep-by-Step Solution: 480 divides by 1800, giving 26.7%.\nExam Trap: Dividing by the row total of I3 (1543) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of I3 (1543) answers a different question.",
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
 "di18-07-q04": {
  "id": "di18-07-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is I3 than I5 in Median?",
  "options": [
   "2",
   "6",
   "5",
   "7"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: I3 reads 22 and I5 reads 20 in Median, so the gap is 2.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-07-q05": {
  "id": "di18-07-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Appeared rise from I2 to I3?",
  "options": [
   "25.0%",
   "38.3%",
   "28.3%",
   "33.3%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: I2 reads 360 and I3 reads 480, a rise of 120, which is 33.3% of 360.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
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
  "prompt": "What is the Appeared recorded for I2?",
  "options": [
   "360",
   "302",
   "388",
   "15"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Appeared is on row I2 and column Appeared, and the grid reads 360 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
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
  "prompt": "Taking one of each of the supplements in turn, which of the measures is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Protein",
   "Fat",
   "Sodium",
   "Carbs"
  ],
  "answer": 2,
  "explanation": "Key Concept: Every column is measured against its own requirement, so the column with the biggest total need not be the one closest to its target.\nStep-by-Step Solution: One of each totals Carbs 120, Protein 38, Fat 9, Sodium 562, and against the requirements that is Carbs 40.0%, Protein 42.2%, Fat 45.0%, Sodium 37.5%, so Sodium is the least satisfied.\nExam Trap: Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "shortcut": "Divide each column total by its requirement before comparing.",
  "trap": "Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "How much higher is Bar than Gel in Fat?",
  "options": [
   "6",
   "5",
   "7",
   "2"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Bar reads 6 and Gel reads 0 in Fat, so the gap is 6.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-07-q09": {
  "id": "di18-07-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Sodium recorded for Fruit?",
  "options": [
   "18",
   "1",
   "0",
   "2"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Sodium is on row Fruit and column Sodium, and the grid reads 2 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "The average Protein over the 5 supplements, to the nearest whole number, is",
  "options": [
   "7",
   "24",
   "8",
   "10"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 38 over 5 rows, so the mean is 8.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "The ratio of the total Carbs to the total Protein across all rows is closest to",
  "options": [
   "3.16",
   "0.32",
   "4.16",
   "6.32"
  ],
  "answer": 0,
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
 "di18-07-q12": {
  "id": "di18-07-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Supplement had the largest total across the other 3 measures combined, with Carbs left out?",
  "options": [
   "Gel",
   "Drink",
   "Shake",
   "Bar"
  ],
  "answer": 1,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Carbs.\nStep-by-Step Solution: Drink totals 222 once Carbs is excluded; the next best is Shake at 207.\nExam Trap: Bar has the largest printed Carbs and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "Bar has the largest printed Carbs and still is not the answer, because that column is the one being left out.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "How much higher is R3 than R4 in Vehicles?",
  "options": [
   "805",
   "855",
   "772",
   "830"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: R3 reads 1240 and R4 reads 410 in Vehicles, so the gap is 830.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-07-q14": {
  "id": "di18-07-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Passengers recorded across all 5 routes did R3 account for? (Give one decimal place.)",
  "options": [
   "66.8%",
   "10.3%",
   "33.2%",
   "81.3%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. R3 contributed 6100 out of 18400.\nStep-by-Step Solution: 6100 divides by 18400, giving 33.2%.\nExam Trap: Dividing by the row total of R3 (7500) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of R3 (7500) answers a different question.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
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
  "prompt": "The ratio of the total Trips to the total Passengers across all rows is closest to",
  "options": [
   "0.00",
   "296.77",
   "1.00",
   "0.01"
  ],
  "answer": 0,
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
 "di18-07-q16": {
  "id": "di18-07-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Vehicles recorded for R2?",
  "options": [
   "62",
   "540",
   "10",
   "2800"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Vehicles is on row R2 and column Vehicles, and the grid reads 540 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-07-q17": {
  "id": "di18-07-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Trips rise from R2 to R3?",
  "options": [
   "50.0%",
   "85.0%",
   "75.0%",
   "80.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: R2 reads 10 and R3 reads 18, a rise of 8, which is 80.0% of 10.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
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
  "prompt": "Which Route had the highest Revenue?",
  "options": [
   "R5",
   "R1",
   "R3",
   "R4"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: R3 reads 142 and R4 reads 41, so the highest is R3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-08-q01": {
  "id": "di18-08-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is B2 than B1 in NPA?",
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
  "prompt": "The ratio of the total Deposits to the total Advances across all rows is closest to",
  "options": [
   "2.31",
   "2.61",
   "1.31",
   "0.77"
  ],
  "answer": 2,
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
 "di18-08-q03": {
  "id": "di18-08-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Advances rise from B2 to B3?",
  "options": [
   "73.7%",
   "109.8%",
   "99.8%",
   "104.8%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: B2 reads 4200 and B3 reads 8600, a rise of 4400, which is 104.8% of 4200.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
  "prompt": "What is the Branches recorded for B1?",
  "options": [
   "8200",
   "6100",
   "3",
   "2400"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Branches is on row B1 and column Branches, and the grid reads 2400 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-08-q05": {
  "id": "di18-08-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Deposits recorded across all 5 banks did B2 account for? (Give one decimal place.)",
  "options": [
   "35.6%",
   "17.1%",
   "47.3%",
   "82.9%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. B2 contributed 5400 out of 31500.\nStep-by-Step Solution: 5400 divides by 31500, giving 17.1%.\nExam Trap: Dividing by the row total of B2 (11405) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of B2 (11405) answers a different question.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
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
  "prompt": "Which Bank had the highest Advances?",
  "options": [
   "B4",
   "B1",
   "B3",
   "B5"
  ],
  "answer": 2,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: B3 reads 8600 and B4 reads 1900, so the highest is B3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-08-q07": {
  "id": "di18-08-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only NPK is used, what is the smallest number of bag of NPK that still meets every requirement in the table?",
  "options": [
   "12",
   "13",
   "31",
   "11"
  ],
  "answer": 0,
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
 "di18-08-q08": {
  "id": "di18-08-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The total of all four measures for SSP is",
  "options": [
   "47",
   "66",
   "61",
   "27"
  ],
  "answer": 3,
  "explanation": "Key Concept: A row total is every column of that one row added; it is not a column total and it is not the row's largest cell.\nStep-by-Step Solution: SSP reads 0 + 16 + 0 + 11 across its 4 columns, which sums to 27.\nExam Trap: Reading down a column instead of across the row is the usual slip.",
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
 "di18-08-q09": {
  "id": "di18-08-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is SSP than NPK in Sulphur?",
  "options": [
   "2",
   "6",
   "1",
   "11"
  ],
  "answer": 1,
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
 "di18-08-q10": {
  "id": "di18-08-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Nitrogen over the 5 fertilisers, to the nearest whole number, is",
  "options": [
   "46",
   "17",
   "20",
   "15"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 84 over 5 rows, so the mean is 17.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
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
  "prompt": "The ratio of the total Nitrogen to the total Phosphorus across all rows is closest to",
  "options": [
   "2.02",
   "2.05",
   "1.02",
   "0.98"
  ],
  "answer": 2,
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
 "di18-08-q12": {
  "id": "di18-08-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Fertiliser had the largest total across the other 3 nutrients combined, with Nitrogen left out?",
  "options": [
   "DAP",
   "NPK",
   "SSP",
   "MOP"
  ],
  "answer": 3,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Nitrogen.\nStep-by-Step Solution: MOP totals 61 once Nitrogen is excluded; the next best is DAP at 48.\nExam Trap: Urea has the largest printed Nitrogen and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "Urea has the largest printed Nitrogen and still is not the answer, because that column is the one being left out.",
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
 "di18-08-q13": {
  "id": "di18-08-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Fat recorded across all 5 plants did D2 account for? (Give one decimal place.)",
  "options": [
   "82.1%",
   "25.0%",
   "17.9%",
   "0.5%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. D2 contributed 5 out of 28.\nStep-by-Step Solution: 5 divides by 28, giving 17.9%.\nExam Trap: Dividing by the row total of D2 (959) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D2 (959) answers a different question.",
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
 "di18-08-q14": {
  "id": "di18-08-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Spoilage over the 5 plants, to the nearest whole number, is",
  "options": [
   "6",
   "3",
   "0",
   "2"
  ],
  "answer": 1,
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
 "di18-08-q15": {
  "id": "di18-08-q15",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many farmers did D3 exceed D5 in Suppliers?",
  "options": [
   "380",
   "304",
   "456",
   "353"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D3 reads 1120 and D5 reads 740 in Suppliers, so the gap is 380.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-08-q16": {
  "id": "di18-08-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Plant had the lowest Spoilage?",
  "options": [
   "D3",
   "D5",
   "D4",
   "D1"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: D3 reads 1 and D4 reads 6, so the lowest is D3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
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
  "prompt": "The ratio of the total Fat to the total Spoilage across all rows is closest to",
  "options": [
   "0.57",
   "2.75",
   "3.50",
   "1.75"
  ],
  "answer": 3,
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
 "di18-08-q18": {
  "id": "di18-08-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Suppliers rise from D4 to D5?",
  "options": [
   "75.0%",
   "81.2%",
   "71.2%",
   "76.2%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: D4 reads 420 and D5 reads 740, a rise of 320, which is 76.2% of 420.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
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
   "4",
   "8",
   "2",
   "6"
  ],
  "answer": 0,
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
  "prompt": "How much higher is C2 than C1 in Cost?",
  "options": [
   "149",
   "171",
   "155",
   "160"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: C2 reads 480 and C1 reads 320 in Cost, so the gap is 160.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-09-q03": {
  "id": "di18-09-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Cost recorded for C2?",
  "options": [
   "3000",
   "120",
   "62",
   "480"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Cost is on row C2 and column Cost, and the grid reads 480 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "What percentage of the total Charge recorded across all 5 cells did C4 account for? (Give one decimal place.)",
  "options": [
   "28.8%",
   "19.2%",
   "3.2%",
   "80.8%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. C4 contributed 100 out of 520.\nStep-by-Step Solution: 100 divides by 520, giving 19.2%.\nExam Trap: Dividing by the row total of C4 (3145) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of C4 (3145) answers a different question.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "By what percentage did Capacity rise from C3 to C4?",
  "options": [
   "36.4%",
   "49.4%",
   "44.4%",
   "30.8%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: C3 reads 1800 and C4 reads 2600, a rise of 800, which is 44.4% of 1800.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "The average Cost over the 5 cells, to the nearest whole number, is",
  "options": [
   "353",
   "560",
   "392",
   "390"
  ],
  "answer": 2,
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
 "di18-09-q07": {
  "id": "di18-09-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is L3 than L2 in Revenue?",
  "options": [
   "127",
   "123",
   "131",
   "102"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: L3 reads 268 and L2 reads 141 in Revenue, so the gap is 127.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-09-q08": {
  "id": "di18-09-q08",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Ridership recorded across all 5 lines did L5 account for? (Give one decimal place.)",
  "options": [
   "85.0%",
   "24.3%",
   "15.0%",
   "61.3%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. L5 contributed 260 out of 1730.\nStep-by-Step Solution: 260 divides by 1730, giving 15.0%.\nExam Trap: Dividing by the row total of L5 (424) answers a different question.",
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
 "di18-09-q09": {
  "id": "di18-09-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Trains recorded for L5?",
  "options": [
   "119",
   "24",
   "260",
   "21"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Trains is on row L5 and column Trains, and the grid reads 24 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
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
  "prompt": "Which Line had the highest Trains?",
  "options": [
   "L4",
   "L5",
   "L2",
   "L3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: L3 reads 52 and L4 reads 18, so the highest is L3.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di18-09-q11": {
  "id": "di18-09-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Trains over the 5 lines, to the nearest whole number, is",
  "options": [
   "52",
   "32",
   "30",
   "29"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 161 over 5 rows, so the mean is 32.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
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
 "di18-09-q12": {
  "id": "di18-09-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the lines by Revenue from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "L5 and L4",
   "L3 and L1",
   "L1 and L2",
   "L2 and L5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is L3 (268), L1 (196), L2 (141), L5 (119), L4 (84); the largest step down is L3 to L1 at 72.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-09-q13": {
  "id": "di18-09-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Attrition recorded across all 6 companies did Flip The Cart account for? (Give one decimal place.)",
  "options": [
   "16.1%",
   "21.0%",
   "1.2%",
   "79.0%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. Flip The Cart contributed 26 out of 124.\nStep-by-Step Solution: 26 divides by 124, giving 21.0%.\nExam Trap: Dividing by the row total of Flip The Cart (2086) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Flip The Cart (2086) answers a different question.",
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
 "di18-09-q14": {
  "id": "di18-09-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Resignations rise from FedUp to Kingfudger?",
  "options": [
   "26.8%",
   "38.3%",
   "33.3%",
   "20.0%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: FedUp reads 180 and Kingfudger reads 240, a rise of 60, which is 33.3% of 180.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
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
  "prompt": "By how many staff did Kingfudger exceed FedUp in Resignations?",
  "options": [
   "48",
   "72",
   "56",
   "60"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Kingfudger reads 240 and FedUp reads 180 in Resignations, so the gap is 60.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-09-q16": {
  "id": "di18-09-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Opening to the total Joiners across all rows is closest to",
  "options": [
   "4.16",
   "0.24",
   "5.16",
   "8.32"
  ],
  "answer": 0,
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
  "prompt": "What is the Attrition recorded for Daikun?",
  "options": [
   "250",
   "11",
   "1800",
   "410"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Attrition is on row Daikun and column Attrition, and the grid reads 11 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-09-q18": {
  "id": "di18-09-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Company had the lowest Attrition?",
  "options": [
   "Daikun",
   "FedUp",
   "Kingfudger",
   "Peptin"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Daikun reads 11 and Kingfudger reads 31, so the lowest is Daikun.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "shortcut": "Scan the one column and take its end.",
  "trap": "Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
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
  "prompt": "What is the Area recorded for D5?",
  "options": [
   "560",
   "49",
   "95",
   "304"
  ],
  "answer": 2,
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
  "prompt": "By what percentage did Area rise from D4 to D5?",
  "options": [
   "71.9%",
   "111.5%",
   "101.5%",
   "106.5%"
  ],
  "answer": 3,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: D4 reads 46 and D5 reads 95, a rise of 49, which is 106.5% of 46.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di18-10-q03": {
  "id": "di18-10-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Rainfall recorded across all 5 districts did D2 account for? (Give one decimal place.)",
  "options": [
   "82.8%",
   "25.8%",
   "17.2%",
   "58.1%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. D2 contributed 480 out of 2790.\nStep-by-Step Solution: 480 divides by 2790, giving 17.2%.\nExam Trap: Dividing by the row total of D2 (826) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D2 (826) answers a different question.",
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
 "di18-10-q04": {
  "id": "di18-10-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Produce over the 5 districts, to the nearest whole number, is",
  "options": [
   "304",
   "242",
   "240",
   "218"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 1209 over 5 rows, so the mean is 242.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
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
 "di18-10-q05": {
  "id": "di18-10-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which District had the lowest Produce?",
  "options": [
   "D4",
   "D1",
   "D3",
   "D2"
  ],
  "answer": 0,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: D4 reads 138 and D5 reads 304, so the lowest is D4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
  "prompt": "How much higher is D5 than D1 in Area?",
  "options": [
   "9",
   "13",
   "11",
   "15"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D5 reads 95 and D1 reads 82 in Area, so the gap is 13.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "shortcut": "Subtract the two printed cells; nothing has to be converted first.",
  "trap": "Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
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
  "prompt": "By how many matches did T3 exceed T1 in Wins?",
  "options": [
   "6",
   "10",
   "7",
   "13"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: T3 reads 41 and T1 reads 31 in Wins, so the gap is 10.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "By what percentage did Odis rise from T4 to T5?",
  "options": [
   "88.3%",
   "78.3%",
   "83.3%",
   "63.2%"
  ],
  "answer": 2,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: T4 reads 12 and T5 reads 22, a rise of 10, which is 83.3% of 12.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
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
 "di18-10-q10": {
  "id": "di18-10-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What is the Days recorded for T1?",
  "options": [
   "148",
   "12",
   "24",
   "31"
  ],
  "answer": 0,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Days is on row T1 and column Days, and the grid reads 148 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di18-10-q11": {
  "id": "di18-10-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Wins recorded across all 5 teams did T4 account for? (Give one decimal place.)",
  "options": [
   "10.4%",
   "13.0%",
   "89.6%",
   "19.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. T4 contributed 14 out of 134.\nStep-by-Step Solution: 14 divides by 134, giving 10.4%.\nExam Trap: Dividing by the row total of T4 (108) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of T4 (108) answers a different question.",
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
 "di18-10-q12": {
  "id": "di18-10-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Team had the largest total across the other 3 measures combined, with Odis left out?",
  "options": [
   "T5",
   "T2",
   "T3",
   "T1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The ranking is on a computed total, not on the printed column Odis.\nStep-by-Step Solution: T3 totals 242 once Odis is excluded; the next best is T1 at 191.\nExam Trap: T3 has the largest printed Odis and still is not the answer, because that column is the one being left out.",
  "shortcut": "Add each row once, then drop the excluded cell; do not compare one column.",
  "trap": "T3 has the largest printed Odis and still is not the answer, because that column is the one being left out.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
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
  "prompt": "The average Berths over the 6 ports, to the nearest whole number, is",
  "options": [
   "11",
   "21",
   "12",
   "10"
  ],
  "answer": 2,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 69 over 6 rows, so the mean is 12.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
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
  "prompt": "What is the Berths recorded for Kandla?",
  "options": [
   "38",
   "14",
   "420",
   "12"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Berths is on row Kandla and column Berths, and the grid reads 14 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "shortcut": "Find the row label, then the column heading, then the cell.",
  "trap": "The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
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
  "prompt": "How much higher is Chennai than Mundra in Rate?",
  "options": [
   "6",
   "1",
   "11",
   "2"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Chennai reads 15 and Mundra reads 9 in Rate, so the gap is 6.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "What percentage of the total Rate recorded across all 6 ports did Vizag account for? (Give one decimal place.)",
  "options": [
   "81.8%",
   "24.2%",
   "18.2%",
   "5.9%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. Vizag contributed 18 out of 99.\nStep-by-Step Solution: 18 divides by 99, giving 18.2%.\nExam Trap: Dividing by the row total of Vizag (303) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Vizag (303) answers a different question.",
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
  "prompt": "Which Port had the highest Rate?",
  "options": [
   "Kandla",
   "Chennai",
   "Mumbai",
   "Kochi"
  ],
  "answer": 3,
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
 "di18-10-q18": {
  "id": "di18-10-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Berths rise from Kandla to Mundra?",
  "options": [
   "55.0%",
   "45.0%",
   "50.0%",
   "37.5%"
  ],
  "answer": 2,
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
 "di6-01-q01": {
  "id": "di6-01-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Revenue rise from Convenience to Online?",
  "options": [
   "121.4%",
   "126.4%",
   "116.4%",
   "131.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: Convenience reads 1400 and Online reads 3100, a rise of 1700, which is 121.4% of 1400.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "shortcut": "Difference over the earlier figure, once.",
  "trap": "Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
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
  "prompt": "The average Floor over the 5 formats, to the nearest whole number, is",
  "options": [
   "180",
   "93",
   "90",
   "84"
  ],
  "answer": 1,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 465 over 5 rows, so the mean is 93.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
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
 "di6-01-q03": {
  "id": "di6-01-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Which Format had the highest Stores?",
  "options": [
   "Supermarket",
   "Online",
   "Hypermarket",
   "Convenience"
  ],
  "answer": 3,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: Convenience reads 210 and Online reads 0, so the highest is Convenience.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di6-01-q04": {
  "id": "di6-01-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Staff recorded across all 5 formats did Online account for? (Give one decimal place.)",
  "options": [
   "86.7%",
   "10.9%",
   "13.3%",
   "19.6%"
  ],
  "answer": 2,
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
 "di6-01-q05": {
  "id": "di6-01-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How much higher is Hypermarket than Online in Floor?",
  "options": [
   "148",
   "188",
   "156",
   "168"
  ],
  "answer": 3,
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
  "prompt": "In how many formats is Stores at least 20% of the row total, and Revenue at least 20% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Hypermarket has 0.4% and 66.6%; Supermarket has 1.6% and 61.7%; Convenience has 8.0% and 53.3%; Online has 0.0% and 80.1%; Cash and carry has 0.5% and 69.9%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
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
  "prompt": "The average Valid over the 5 constituencies, to the nearest whole number, is",
  "options": [
   "1251",
   "783",
   "780",
   "705"
  ],
  "answer": 1,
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
 "di6-02-q02": {
  "id": "di6-02-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Electors to the total Polled across all rows is closest to",
  "options": [
   "1.51",
   "0.66",
   "2.51",
   "3.02"
  ],
  "answer": 0,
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
  "prompt": "What is the Candidates recorded for E3?",
  "options": [
   "1860",
   "1284",
   "1251",
   "18"
  ],
  "answer": 3,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Candidates is on row E3 and column Candidates, and the grid reads 18 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
 "di6-02-q05": {
  "id": "di6-02-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By what percentage did Electors rise from E2 to E3?",
  "options": [
   "57.6%",
   "53.1%",
   "62.6%",
   "52.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: E2 reads 1180 and E3 reads 1860, a rise of 680, which is 57.6% of 1180.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
 "di6-02-q06": {
  "id": "di6-02-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Candidates recorded across all 5 constituencies did E5 account for? (Give one decimal place.)",
  "options": [
   "81.0%",
   "22.2%",
   "19.0%",
   "0.5%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. E5 contributed 12 out of 63.\nStep-by-Step Solution: 12 divides by 63, giving 19.0%.\nExam Trap: Dividing by the row total of E5 (2255) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of E5 (2255) answers a different question.",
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
 "di6-03-q01": {
  "id": "di6-03-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Issues to the total Overdue across all rows is closest to",
  "options": [
   "0.02",
   "46.85",
   "91.69",
   "45.85"
  ],
  "answer": 3,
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
 "di6-03-q02": {
  "id": "di6-03-q02",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The average Members over the 5 sections, to the nearest whole number, is",
  "options": [
   "1012",
   "1010",
   "911",
   "1860"
  ],
  "answer": 0,
  "explanation": "Key Concept: An average over the rows is the column total divided by the count of rows -- not the total, and not the middle row.\nStep-by-Step Solution: The column totals 5060 over 5 rows, so the mean is 1012.\nExam Trap: Reporting the column total, or the middle row read off the table, answers a different question.",
  "shortcut": "Sum the column once, divide by the row count.",
  "trap": "Reporting the column total, or the middle row read off the table, answers a different question.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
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
  "prompt": "What is the Titles recorded for L1?",
  "options": [
   "380",
   "4200",
   "18600",
   "1240"
  ],
  "answer": 1,
  "explanation": "Key Concept: One named cell, read on the intersection of its row and its column.\nStep-by-Step Solution: Titles is on row L1 and column Titles, and the grid reads 4200 there.\nExam Trap: The nearby values are the same row in another column or another row in the same column, which is the wrong intersection.",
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
  "prompt": "Which Section had the lowest Members?",
  "options": [
   "L3",
   "L5",
   "L1",
   "L4"
  ],
  "answer": 3,
  "explanation": "Key Concept: The whole column has to be compared; the answer is the row at one end of the order, not the row with the largest total.\nStep-by-Step Solution: L4 reads 420 and L3 reads 1860, so the lowest is L4.\nExam Trap: Picking the row that is biggest on another column is the usual slip: these columns are not ranked together.",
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
 "di6-03-q05": {
  "id": "di6-03-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Titles recorded across all 5 sections did L5 account for? (Give one decimal place.)",
  "options": [
   "85.0%",
   "24.3%",
   "15.0%",
   "24.2%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. L5 contributed 2600 out of 17300.\nStep-by-Step Solution: 2600 divides by 17300, giving 15.0%.\nExam Trap: Dividing by the row total of L5 (10748) answers a different question.",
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
  "prompt": "By what percentage did Members rise from L2 to L3?",
  "options": [
   "116.3%",
   "61.9%",
   "121.3%",
   "111.3%"
  ],
  "answer": 0,
  "explanation": "Key Concept: A percentage change divides the difference by the *earlier* value, not by the later one and not by the row total.\nStep-by-Step Solution: L2 reads 860 and L3 reads 1860, a rise of 1000, which is 116.3% of 860.\nExam Trap: Dividing by the later value gives a smaller percentage and is the commonest wrong option on this item type.",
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
