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
  "prompt": "Taking the districts together, the total Complaints divided by the total Connected gives an average Complaints of approximately",
  "options": [
   "890.0",
   "1301.2",
   "650.6",
   "554.0"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Complaints times Connected totals 748840, and the weights total 1151, so the weighted mean is 650.6. The simple mean is 554.0, which answers a different question.\nExam Trap: Reporting 554.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 554.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many districts is Connected at least 15% of the row total, and Speed at least 15% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: D1 has 20.1% and 5.2%; D2 has 18.1% and 6.1%; D3 has 21.4% and 4.4%; D4 has 14.6% and 9.6%; D5 has 17.5% and 6.9%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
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
  "prompt": "What percentage of the total Households recorded across all 5 districts did D4 account for? (Give one decimal place.)",
  "options": [
   "89.6%",
   "15.0%",
   "10.4%",
   "27.9%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. D4 contributed 180 out of 1730.\nStep-by-Step Solution: 180 divides by 1730, giving 10.4%.\nExam Trap: Dividing by the row total of D4 (646) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of D4 (646) answers a different question.",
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
 "di18-01-q04": {
  "id": "di18-01-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many districts were above the average Connected of all 5 rows?",
  "options": [
   "2",
   "1",
   "3",
   "4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 1151 over 5 rows, so the average is 230.2, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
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
  "prompt": "How many districts had Connected below 20% of the base for that row?",
  "options": [
   "3",
   "4",
   "2",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: D1 20.1%; D2 18.1%; D3 21.4%; D4 14.6%; D5 17.5%; 3 of 5 rows fall below 20%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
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
  "prompt": "If the Households figure for D4 rose by 15% and every other row was unchanged, by how many k would the Households total rise?",
  "options": [
   "28",
   "26",
   "29",
   "27"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 15% of 180 is 27, and that is the whole change in the total.\nExam Trap: Taking 15% of the column total (1730) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 15% of the column total (1730) overstates the change.",
  "passage": "Five districts report the households enumerated, the households with a broadband connection, the average speed delivered and the complaints lodged in a month.\n\nDistrict | Households | Connected | Speed | Complaints\nD1 | 420 | 286 | 74 | 640\nD2 | 310 | 172 | 58 | 410\nD3 | 560 | 418 | 86 | 890\nD4 | 180 | 94 | 62 | 310\nD5 | 260 | 181 | 71 | 520",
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
  "prompt": "Taking one of each of the alloys in turn, which of the elements is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Manganese",
   "Nickel",
   "Chromium",
   "Carbon"
  ],
  "answer": 3,
  "explanation": "Key Concept: Every column is measured against its own requirement, so the column with the biggest total need not be the one closest to its target.\nStep-by-Step Solution: One of each totals Carbon 62, Manganese 30, Nickel 36, Chromium 76, and against the requirements that is Carbon 68.9%, Manganese 100.0%, Nickel 90.0%, Chromium 76.0%, so Carbon is the least satisfied.\nExam Trap: Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "shortcut": "Divide each column total by its requirement before comparing.",
  "trap": "Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
  "prompt": "A plan already includes 2 units of A2. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Nickel, by 20",
   "Manganese, by 18",
   "Chromium, by 76",
   "Carbon, by 74"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 2 units of A2 supply Carbon 16, Manganese 12, Nickel 20, Chromium 24, so the shortfalls are Carbon 74, Manganese 18, Nickel 20, Chromium 76; the largest is Chromium at 76.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "shortcut": "Multiply once, subtract from every requirement, keep the largest gap.",
  "trap": "Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
  "prompt": "If only A5 is used, what is the smallest number of units of A5 that still meets every requirement in the table?",
  "options": [
   "16",
   "34",
   "14",
   "15"
  ],
  "answer": 3,
  "explanation": "Key Concept: One serving count has to clear every requirement at once, so the largest single demand is binding.\nStep-by-Step Solution: One units of A5 gives Carbon 6, Manganese 10, Nickel 14, Chromium 8. The units needed are Carbon needs 15, Manganese needs 3, Nickel needs 3, Chromium needs 13, so the plan needs 15.\nExam Trap: Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "shortcut": "Ceiling of requirement over per-serving amount, per nutrient, then the largest.",
  "trap": "Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
  "prompt": "Taking the alloys together, the total Nickel divided by the total Carbon gives an average Nickel of approximately",
  "options": [
   "14.0",
   "11.7",
   "5.9",
   "7.2"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Nickel times Carbon totals 364, and the weights total 62, so the weighted mean is 5.9. The simple mean is 7.2, which answers a different question.\nExam Trap: Reporting 7.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 7.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many alloys is Manganese at least 15% of the requirement, and Nickel at least 15% of the same requirement?",
  "options": [
   "3",
   "4",
   "2",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: A1 has 13.3% and 5.0%; A2 has 20.0% and 25.0%; A3 has 6.7% and 10.0%; A4 has 26.7% and 15.0%; A5 has 33.3% and 35.0%. A row counts only when both shares reach 15%, which gives 3.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "A foundry holds five alloys. Each alloy contributes the number of points in its row to the composition of a melt, and the specification lays down how many points the finished melt must reach in each element.\n\nAlloy | Carbon | Manganese | Nickel | Chromium\nA1 | 12 | 4 | 2 | 18\nA2 | 8 | 6 | 10 | 12\nA3 | 20 | 2 | 4 | 24\nA4 | 16 | 8 | 6 | 14\nA5 | 6 | 10 | 14 | 8\nRequired | 90 | 30 | 40 | 100",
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
   "22",
   "20",
   "21",
   "19"
  ],
  "answer": 1,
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
  "prompt": "Taking the airlines together, the total Filled divided by the total Seats gives an average Filled of approximately",
  "options": [
   "3171.3",
   "2788.0",
   "4340.0",
   "6342.7"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Filled times Seats totals 54864000, and the weights total 17300, so the weighted mean is 3171.3. The simple mean is 2788.0, which answers a different question.\nExam Trap: Reporting 2788.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 2788.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many airlines is Seats at least 30% of the row total, and Aircraft at least 30% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: A1 has 53.9% and 0.4%; A2 has 55.2% and 0.4%; A3 has 55.8% and 0.4%; A4 has 52.7% and 0.4%; A5 has 55.8% and 0.4%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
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
  "prompt": "How many airlines had Aircraft below 30% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: A1 0.4%; A2 0.4%; A3 0.4%; A4 0.4%; A5 0.4%; 5 of 5 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five airlines report the seats they flew in a month, the seats actually occupied, the aircraft in their fleet and the flights cancelled.\n\nAirline | Seats | Filled | Aircraft | Cancelled\nA1 | 4200 | 3520 | 28 | 42\nA2 | 3100 | 2480 | 21 | 18\nA3 | 5600 | 4340 | 36 | 61\nA4 | 1800 | 1590 | 14 | 9\nA5 | 2600 | 2010 | 19 | 33",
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
  "prompt": "Ranking the airlines by Seats from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "A2 and A5",
   "A5 and A4",
   "A3 and A1",
   "A1 and A2"
  ],
  "answer": 2,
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
 "di18-01-q17": {
  "id": "di18-01-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Seats recorded across all 5 airlines did A2 account for? (Give one decimal place.)",
  "options": [
   "82.1%",
   "32.4%",
   "17.9%",
   "55.2%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. A2 contributed 3100 out of 17300.\nStep-by-Step Solution: 3100 divides by 17300, giving 17.9%.\nExam Trap: Dividing by the row total of A2 (5619) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of A2 (5619) answers a different question.",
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
 "di18-01-q18": {
  "id": "di18-01-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k seats did A2 exceed A4 in Seats?",
  "options": [
   "1300",
   "1301",
   "1299",
   "1302"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: A2 reads 3100 and A4 reads 1800 in Seats, so the gap is 1300.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-02-q01": {
  "id": "di18-02-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many wards is Generated at least 20% of the row total, and Landfill at least 20% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: W1 has 41.8% and 15.4%; W2 has 38.9% and 12.0%; W3 has 43.4% and 18.2%; W4 has 40.1% and 11.6%; W5 has 39.7% and 9.3%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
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
  "prompt": "Taking the wards together, the total Segregated divided by the total Generated gives an average Segregated of approximately",
  "options": [
   "368.8",
   "184.4",
   "177.4",
   "205.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Segregated times Generated totals 265500, and the weights total 1440, so the weighted mean is 184.4. The simple mean is 177.4, which answers a different question.\nExam Trap: Reporting 177.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 177.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "The ratio of the total Generated to the total Segregated across all rows is closest to",
  "options": [
   "2.62",
   "3.25",
   "1.62",
   "0.62"
  ],
  "answer": 2,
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
 "di18-02-q04": {
  "id": "di18-02-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many wards were above the average Generated of all 5 rows?",
  "options": [
   "2",
   "4",
   "5",
   "3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 1440 over 5 rows, so the average is 288, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five municipal wards report the waste they generated in a month, the tonnage segregated at source, the tonnage processed and the tonnage sent to landfill.\n\nWard | Generated | Segregated | Processed | Landfill\nW1 | 320 | 186 | 142 | 118\nW2 | 240 | 172 | 131 | 74\nW3 | 410 | 205 | 158 | 172\nW4 | 180 | 121 | 96 | 52\nW5 | 290 | 203 | 170 | 68",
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
  "prompt": "By how many t did W5 exceed W2 in Segregated?",
  "options": [
   "31",
   "32",
   "30",
   "33"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: W5 reads 203 and W2 reads 172 in Segregated, so the gap is 31.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-02-q06": {
  "id": "di18-02-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Processed recorded across all 5 wards did W4 account for? (Give one decimal place.)",
  "options": [
   "86.2%",
   "24.4%",
   "13.8%",
   "21.4%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. W4 contributed 96 out of 697.\nStep-by-Step Solution: 96 divides by 697, giving 13.8%.\nExam Trap: Dividing by the row total of W4 (449) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of W4 (449) answers a different question.",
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
 "di18-02-q07": {
  "id": "di18-02-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking the counters together, the total Cost divided by the total Plates gives an average Cost of approximately",
  "options": [
   "49.4",
   "64.0",
   "93.2",
   "46.6"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Cost times Plates totals 176180, and the weights total 3780, so the weighted mean is 46.6. The simple mean is 49.4, which answers a different question.\nExam Trap: Reporting 49.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 49.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many counters is Waste at least 20% of the row total, and Plates at least 20% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: C1 has 3.4% and 85.7%; C2 has 2.6% and 80.5%; C3 has 3.8% and 88.4%; C4 has 2.0% and 71.4%; C5 has 3.1% and 83.6%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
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
 "di18-02-q09": {
  "id": "di18-02-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Plates recorded across all 5 counters did C1 account for? (Give one decimal place.)",
  "options": [
   "85.7%",
   "77.2%",
   "16.9%",
   "22.8%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. C1 contributed 860 out of 3780.\nStep-by-Step Solution: 860 divides by 3780, giving 22.8%.\nExam Trap: Dividing by the row total of C1 (1004) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of C1 (1004) answers a different question.",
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
 "di18-02-q10": {
  "id": "di18-02-q10",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Plates figure for C4 rose by 10% and every other row was unchanged, by how many plates would the Plates total rise?",
  "options": [
   "44",
   "42",
   "43",
   "41"
  ],
  "answer": 1,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 420 is 42, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (3780) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (3780) overstates the change.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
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
  "prompt": "How many counters were above the average Waste of all 5 rows?",
  "options": [
   "3",
   "4",
   "2",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 142 over 5 rows, so the average is 28.4, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five canteen counters report the plates they served in a day, the cost of a plate, the price they charge and the plates wasted.\n\nCounter | Plates | Cost | Revenue | Waste\nC1 | 860 | 42 | 68 | 34\nC2 | 640 | 56 | 78 | 21\nC3 | 1120 | 38 | 61 | 48\nC4 | 420 | 64 | 92 | 12\nC5 | 740 | 47 | 71 | 27",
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
  "prompt": "Taking the insurers together, the total Claims divided by the total Policies gives an average Claims of approximately",
  "options": [
   "132.0",
   "184.6",
   "92.3",
   "80.2"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Claims times Policies totals 159640, and the weights total 1730, so the weighted mean is 92.3. The simple mean is 80.2, which answers a different question.\nExam Trap: Reporting 80.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 80.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many insurers is Premium at least 20% of the row total, and Settled at least 20% of the same row total?",
  "options": [
   "1",
   "2",
   "3",
   "0"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: N1 has 75.5% and 3.6%; N2 has 76.2% and 3.5%; N3 has 74.5% and 3.8%; N4 has 74.7% and 3.5%; N5 has 75.3% and 3.3%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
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
  "prompt": "How many insurers were above the average Settled of all 5 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 360 over 5 rows, so the average is 72, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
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
  "prompt": "How many insurers had Policies below 35% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: N1 17.0%; N2 16.4%; N3 17.5%; N4 17.7%; N5 17.5%; 5 of 5 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five insurers report the policies they sold, the premium collected, the claims lodged and the claims settled.\n\nInsurer | Policies | Premium | Claims | Settled\nN1 | 420 | 1860 | 96 | 88\nN2 | 310 | 1440 | 74 | 66\nN3 | 560 | 2380 | 132 | 121\nN4 | 180 | 760 | 41 | 36\nN5 | 260 | 1120 | 58 | 49",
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
  "prompt": "Ranking the insurers by Premium from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "N2 and N5",
   "N5 and N4",
   "N3 and N1",
   "N1 and N2"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is N3 (2380), N1 (1860), N2 (1440), N5 (1120), N4 (760); the largest step down is N3 to N1 at 520.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-02-q18": {
  "id": "di18-02-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many k did N3 exceed N1 in Policies?",
  "options": [
   "140",
   "141",
   "139",
   "142"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: N3 reads 560 and N1 reads 420 in Policies, so the gap is 140.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-03-q01": {
  "id": "di18-03-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many plants is Capacity at least 30% of the row total, and Load at least 30% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: P1 has 90.4% and 5.9%; P2 has 87.2% and 9.2%; P3 has 91.2% and 4.3%; P4 has 84.3% and 12.4%; P5 has 89.0% and 6.9%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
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
  "prompt": "Taking the plants together, the total Outage divided by the total Capacity gives an average Outage of approximately",
  "options": [
   "36.2",
   "62.0",
   "81.5",
   "40.8"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Outage times Capacity totals 205850, and the weights total 5050, so the weighted mean is 40.8. The simple mean is 36.2, which answers a different question.\nExam Trap: Reporting 36.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 36.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many plants had Auxiliary below 30% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: P1 0.7%; P2 0.8%; P3 0.7%; P4 0.8%; P5 0.7%; 5 of 5 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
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
  "prompt": "What percentage of the total Capacity recorded across all 5 plants did P2 account for? (Give one decimal place.)",
  "options": [
   "29.7%",
   "15.8%",
   "87.2%",
   "84.2%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. P2 contributed 800 out of 5050.\nStep-by-Step Solution: 800 divides by 5050, giving 15.8%.\nExam Trap: Dividing by the row total of P2 (917) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of P2 (917) answers a different question.",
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
 "di18-03-q05": {
  "id": "di18-03-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Capacity figure for P3 rose by 15% and every other row was unchanged, by how many MW would the Capacity total rise?",
  "options": [
   "225",
   "226",
   "224",
   "227"
  ],
  "answer": 0,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 15% of 1500 is 225, and that is the whole change in the total.\nExam Trap: Taking 15% of the column total (5050) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 15% of the column total (5050) overstates the change.",
  "passage": "Five generating plants report installed capacity, the plant load factor they ran at, the auxiliary consumption as a share of gross generation, and the days lost to outage.\n\nPlant | Capacity | Load | Auxiliary | Outage\nP1 | 1200 | 78 | 9 | 40\nP2 | 800 | 84 | 7 | 26\nP3 | 1500 | 71 | 11 | 62\nP4 | 600 | 88 | 6 | 18\nP5 | 950 | 74 | 8 | 35",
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
   "10.63",
   "19.27",
   "9.63",
   "0.10"
  ],
  "answer": 2,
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
  "prompt": "Taking one of each of the crops in turn, which of the inputs is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Nitrogen",
   "Seed",
   "Labour",
   "Water"
  ],
  "answer": 2,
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
  "prompt": "A plan already includes 3 units of Wheat. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Water, by 1150",
   "Labour, by 165",
   "Seed, by 0",
   "Nitrogen, by 0"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 3 units of Wheat supply Water 1350, Nitrogen 360, Labour 135, Seed 300, so the shortfalls are Water 1150, Nitrogen -60, Labour 165, Seed -50; the largest is Water at 1150.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "shortcut": "Multiply once, subtract from every requirement, keep the largest gap.",
  "trap": "Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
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
  "prompt": "If only Wheat is used, what is the smallest number of units of Wheat that still meets every requirement in the table?",
  "options": [
   "6",
   "7",
   "8",
   "19"
  ],
  "answer": 1,
  "explanation": "Key Concept: One serving count has to clear every requirement at once, so the largest single demand is binding.\nStep-by-Step Solution: One units of Wheat gives Water 450, Nitrogen 120, Labour 45, Seed 100. The units needed are Water needs 6, Nitrogen needs 3, Labour needs 7, Seed needs 3, so the plan needs 7.\nExam Trap: Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "shortcut": "Ceiling of requirement over per-serving amount, per nutrient, then the largest.",
  "trap": "Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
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
  "prompt": "Taking the crops together, the total Nitrogen divided by the total Water gives an average Nitrogen of approximately",
  "options": [
   "123.0",
   "250.0",
   "321.6",
   "160.8"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Nitrogen times Water totals 715500, and the weights total 4450, so the weighted mean is 160.8. The simple mean is 123.0, which answers a different question.\nExam Trap: Reporting 123.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 123.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many crops is Seed at least 25% of the requirement, and Water at least 25% of the same requirement?",
  "options": [
   "3",
   "1",
   "2",
   "0"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Paddy has 16.0% and 48.0%; Wheat has 40.0% and 18.0%; Sugarcane has 30.0% and 72.0%; Cotton has 8.0% and 28.0%; Pulses has 24.0% and 12.0%. A row counts only when both shares reach 25%, which gives 1.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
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
  "prompt": "If only Cotton is used, what is the smallest number of units of Cotton that still meets every requirement shown?",
  "options": [
   "12",
   "15",
   "13",
   "14"
  ],
  "answer": 2,
  "explanation": "Key Concept: The binding requirement is the largest single-item demand, because one serving count has to clear all of them at once.\nStep-by-Step Solution: One units of Cotton gives Water 700, Nitrogen 120, Labour 90, Seed 20. The units needed are Water needs 4, Nitrogen needs 3, Labour needs 4, Seed needs 13, so the plan needs 13.\nExam Trap: Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "shortcut": "Take the ceiling of requirement divided by per-serving amount, per nutrient, and keep the biggest.",
  "trap": "Adding the partial counts instead of taking the largest is the standard error; only the largest is binding.",
  "passage": "A district plan lists what one hectare of each crop consumes. The district office has committed a fixed amount of each input to the season, printed below the grid, and every hectare has to be met from that commitment.\n\nCrop | Water | Nitrogen | Labour | Seed\nPaddy | 1200 | 100 | 60 | 40\nWheat | 450 | 120 | 45 | 100\nSugarcane | 1800 | 250 | 120 | 75\nCotton | 700 | 120 | 90 | 20\nPulses | 300 | 25 | 30 | 60\nRequired | 2500 | 300 | 300 | 250",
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
  "prompt": "Taking the collections together, the total Staff divided by the total Records gives an average Staff of approximately",
  "options": [
   "24.0",
   "34.5",
   "17.2",
   "15.2"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Staff times Records totals 2980000, and the weights total 173000, so the weighted mean is 17.2. The simple mean is 15.2, which answers a different question.\nExam Trap: Reporting 15.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 15.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many collections is Queries at least 30% of the row total, and Staff at least 30% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: L1 has 1.7% and 0.0%; L2 has 1.8% and 0.0%; L3 has 1.9% and 0.0%; L4 has 1.5% and 0.0%; L5 has 1.5% and 0.0%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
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
  "prompt": "If the Digitised figure for L5 rose by 10% and every other row was unchanged, by how many records would the Digitised total rise?",
  "options": [
   "1811",
   "1809",
   "1812",
   "1810"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 18100 is 1810, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (115100) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (115100) overstates the change.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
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
  "prompt": "By how many staff did L1 exceed L5 in Staff?",
  "options": [
   "4",
   "5",
   "3",
   "6"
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
 "di18-03-q17": {
  "id": "di18-03-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many collections were above the average Queries of all 5 rows?",
  "options": [
   "1",
   "3",
   "4",
   "2"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 5060 over 5 rows, so the average is 1012, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five archive collections report their record count, the records digitised, the queries answered in a year and the staff assigned.\n\nCollection | Records | Digitised | Queries | Staff\nL1 | 42000 | 28600 | 1240 | 18\nL2 | 31000 | 17200 | 860 | 12\nL3 | 56000 | 41800 | 1860 | 24\nL4 | 18000 | 9400 | 420 | 8\nL5 | 26000 | 18100 | 680 | 14",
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
  "prompt": "Ranking the collections by Digitised from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "L1 and L5",
   "L5 and L2",
   "L2 and L4",
   "L3 and L1"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is L3 (41800), L1 (28600), L5 (18100), L2 (17200), L4 (9400); the largest step down is L3 to L1 at 13200.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
  "prompt": "In how many crops is Price at least 20% of the row total, and Area at least 20% of the same row total?",
  "options": [
   "1",
   "2",
   "3",
   "0"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Rice has 70.7% and 5.2%; Wheat has 80.1% and 4.2%; Maize has 76.0% and 3.3%; Pulses has 92.7% and 1.6%; Oilseeds has 90.7% and 1.2%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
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
  "prompt": "Taking the crops together, the total Rain divided by the total Area gives an average Rain of approximately",
  "options": [
   "440.0",
   "620.0",
   "913.5",
   "456.8"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Rain times Area totals 219250, and the weights total 480, so the weighted mean is 456.8. The simple mean is 440.0, which answers a different question.\nExam Trap: Reporting 440.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 440.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many crops were above the average Area of all 5 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 480 over 5 rows, so the average is 96, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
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
  "prompt": "Ranking the crops by Yield from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Maize and Rice",
   "Oilseeds and Pulses",
   "Rice and Oilseeds",
   "Wheat and Maize"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Wheat (32), Maize (28), Rice (26), Oilseeds (12), Pulses (9); the largest step down is Rice to Oilseeds at 14.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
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
  "prompt": "What percentage of the total Area recorded across all 5 crops did Wheat account for? (Give one decimal place.)",
  "options": [
   "22.9%",
   "4.2%",
   "77.1%",
   "15.6%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. Wheat contributed 110 out of 480.\nStep-by-Step Solution: 110 divides by 480, giving 22.9%.\nExam Trap: Dividing by the row total of Wheat (2622) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Wheat (2622) answers a different question.",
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
 "di18-04-q06": {
  "id": "di18-04-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many crops had Yield below 20% of the base for that row?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Rice 1.0%; Wheat 1.2%; Maize 1.2%; Pulses 0.1%; Oilseeds 0.2%; 5 of 5 rows fall below 20%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five crops report the area sown, the yield per hectare, the price the farmer realised per quintal and the rain the crop received.\n\nCrop | Area | Yield | Price | Rain\nRice | 140 | 26 | 1900 | 620\nWheat | 110 | 32 | 2100 | 380\nMaize | 75 | 28 | 1750 | 450\nPulses | 95 | 9 | 5600 | 340\nOilseeds | 60 | 12 | 4700 | 410",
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
  "prompt": "In how many sites is Generation at least 30% of the row total, and CUF at least 30% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: G1 has 64.2% and 6.1%; G2 has 63.8% and 9.1%; G3 has 63.2% and 4.4%; G4 has 60.9% and 14.0%; G5 has 63.9% and 7.3%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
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
  "prompt": "If the Tariff figure for G4 rose by 25% and every other row was unchanged, by how many Rs. would the Tariff total rise?",
  "options": [
   "1",
   "2",
   "0",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 25% of 4 is 1, and that is the whole change in the total.\nExam Trap: Taking 25% of the column total (14) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 25% of the column total (14) overstates the change.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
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
  "prompt": "How many sites were above the average Generation of all 5 rows?",
  "options": [
   "3",
   "2",
   "4",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 1135 over 5 rows, so the average is 227, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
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
  "prompt": "How many sites had Generation below 35% of the base for that row?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: G1 64.2%; G2 63.8%; G3 63.2%; G4 60.9%; G5 63.9%; 0 of 5 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five solar sites report installed capacity, the generation they delivered, the capacity utilisation factor and the tariff at which they sell.\n\nSite | Capacity | Generation | CUF | Tariff\nG1 | 120 | 264 | 25 | 2\nG2 | 80 | 196 | 28 | 3\nG3 | 160 | 316 | 22 | 2\nG4 | 50 | 131 | 30 | 4\nG5 | 100 | 228 | 26 | 3",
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
 "di18-04-q12": {
  "id": "di18-04-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many GWh did G2 exceed G4 in Generation?",
  "options": [
   "66",
   "64",
   "67",
   "65"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: G2 reads 196 and G4 reads 131 in Generation, so the gap is 65.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-04-q13": {
  "id": "di18-04-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many circles is Churn at least 15% of the row total, and Towers at least 15% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: North has 0.7% and 15.0%; West has 1.0% and 13.2%; South has 0.7% and 17.9%; East has 2.0% and 13.9%; Central has 2.6% and 10.9%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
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
  "prompt": "Taking the circles together, the total Towers divided by the total Subscribers gives an average Towers of approximately",
  "options": [
   "39.1",
   "36.0",
   "51.0",
   "78.2"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Towers times Subscribers totals 13721, and the weights total 351, so the weighted mean is 39.1. The simple mean is 36.0, which answers a different question.\nExam Trap: Reporting 36.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 36.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "What percentage of the total Churn recorded across all 5 circles did East account for? (Give one decimal place.)",
  "options": [
   "2.0%",
   "75.0%",
   "31.3%",
   "25.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. East contributed 4 out of 16.\nStep-by-Step Solution: 4 divides by 16, giving 25.0%.\nExam Trap: Dividing by the row total of East (202) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of East (202) answers a different question.",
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
 "di18-04-q16": {
  "id": "di18-04-q16",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the ARPU figure for South rose by 15% and every other row was unchanged, by how many Rs. would the ARPU total rise?",
  "options": [
   "20",
   "21",
   "19",
   "22"
  ],
  "answer": 0,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 15% of 136 is 20, and that is the whole change in the total.\nExam Trap: Taking 15% of the column total (700) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 15% of the column total (700) overstates the change.",
  "passage": "Five telecom circles report subscribers, average revenue per user, the towers in service and the monthly churn rate.\n\nCircle | Subscribers | ARPU | Towers | Churn\nNorth | 88 | 148 | 42 | 2\nWest | 74 | 172 | 38 | 3\nSouth | 96 | 136 | 51 | 2\nEast | 52 | 118 | 28 | 4\nCentral | 41 | 126 | 21 | 5",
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
  "prompt": "By how many Rs. did South exceed East in ARPU?",
  "options": [
   "17",
   "20",
   "18",
   "19"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: South reads 136 and East reads 118 in ARPU, so the gap is 18.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "How many circles were above the average Churn of all 5 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 16 over 5 rows, so the average is 3.2, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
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
  "prompt": "In how many states is Reservoir at least 15% of the row total, and Actual at least 15% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: M1 has 3.3% and 44.2%; M2 has 3.0% and 50.0%; M3 has 2.2% and 42.4%; M4 has 3.1% and 50.0%; M5 has 2.0% and 40.8%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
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
  "prompt": "Taking the states together, the total Actual divided by the total Reservoir gives an average Actual of approximately",
  "options": [
   "838.0",
   "668.0",
   "1180.0",
   "1676.1"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Actual times Reservoir totals 175150, and the weights total 209, so the weighted mean is 838.0. The simple mean is 668.0, which answers a different question.\nExam Trap: Reporting 668.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 668.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "If the Reservoir figure for M1 rose by 20% and every other row was unchanged, by how many pct would the Reservoir total rise?",
  "options": [
   "11",
   "14",
   "12",
   "13"
  ],
  "answer": 2,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 20% of 62 is 12, and that is the whole change in the total.\nExam Trap: Taking 20% of the column total (209) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 20% of the column total (209) overstates the change.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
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
  "prompt": "How many states were above the average Sowing of all 5 rows?",
  "options": [
   "3",
   "2",
   "4",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 345 over 5 rows, so the average is 69, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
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
  "prompt": "What percentage of the total Actual recorded across all 5 states did M3 account for? (Give one decimal place.)",
  "options": [
   "35.3%",
   "12.3%",
   "42.4%",
   "87.7%"
  ],
  "answer": 1,
  "explanation": "Key Concept: The base is the column total, not the row total. M3 contributed 410 out of 3340.\nStep-by-Step Solution: 410 divides by 3340, giving 12.3%.\nExam Trap: Dividing by the row total of M3 (966) answers a different question.",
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
  "prompt": "Ranking the states by Actual from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "M1 and M2",
   "M2 and M3",
   "M3 and M5",
   "M4 and M1"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is M4 (1180), M1 (820), M2 (640), M3 (410), M5 (290); the largest step down is M4 to M1 at 360.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five states report the rainfall they received against their own normal, the share of reservoir capacity they hold and the share of the normal sown area actually sown.\n\nState | Actual | Normal | Reservoir | Sowing\nM1 | 820 | 900 | 62 | 74\nM2 | 640 | 520 | 38 | 81\nM3 | 410 | 480 | 21 | 55\nM4 | 1180 | 1020 | 74 | 88\nM5 | 290 | 360 | 14 | 47",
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
  "prompt": "In how many schools is Students at least 25% of the row total, and Computers at least 25% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: S1 has 51.2% and 1.4%; S2 has 50.6% and 1.3%; S3 has 52.0% and 1.6%; S4 has 50.2% and 1.3%; S5 has 51.5% and 1.4%. A row counts only when both shares reach 25%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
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
  "prompt": "Taking the schools together, the total Computers divided by the total Students gives an average Computers of approximately",
  "options": [
   "46.0",
   "64.6",
   "32.3",
   "29.4"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Computers times Students totals 172560, and the weights total 5340, so the weighted mean is 32.3. The simple mean is 29.4, which answers a different question.\nExam Trap: Reporting 29.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 29.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "What percentage of the total Computers recorded across all 5 schools did S3 account for? (Give one decimal place.)",
  "options": [
   "31.3%",
   "1.6%",
   "68.7%",
   "10.9%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. S3 contributed 46 out of 147.\nStep-by-Step Solution: 46 divides by 147, giving 31.3%.\nExam Trap: Dividing by the row total of S3 (2925) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of S3 (2925) answers a different question.",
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
  "prompt": "How many schools had Passed below 25% of the base for that row?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: S1 45.5%; S2 46.0%; S3 44.5%; S4 46.4%; S5 45.1%; 0 of 5 rows fall below 25%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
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
  "prompt": "Ranking the schools by Computers from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "S3 and S1",
   "S1 and S5",
   "S5 and S2",
   "S2 and S4"
  ],
  "answer": 0,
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
 "di18-05-q12": {
  "id": "di18-05-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many schools were above the average Teachers of all 5 rows?",
  "options": [
   "1",
   "3",
   "4",
   "2"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 212 over 5 rows, so the average is 42.4, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five schools report their pupil strength, teaching staff, the pupils who passed the board examination and the computers available for them.\n\nSchool | Students | Teachers | Passed | Computers\nS1 | 1240 | 48 | 1102 | 34\nS2 | 860 | 36 | 781 | 22\nS3 | 1520 | 58 | 1301 | 46\nS4 | 640 | 28 | 592 | 16\nS5 | 1080 | 42 | 947 | 29",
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
  "prompt": "In how many commodities is Buyers at least 30% of the row total, and Freight at least 30% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Gems has 0.5% and 3.6%; Textiles has 1.8% and 5.0%; Pharma has 1.0% and 3.0%; Steel has 0.5% and 5.4%; Spices has 3.1% and 5.6%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "Taking the commodities together, the total Freight divided by the total Volume gives an average Freight of approximately",
  "options": [
   "278.4",
   "258.0",
   "420.0",
   "556.7"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Freight times Volume totals 54560, and the weights total 196, so the weighted mean is 278.4. The simple mean is 258.0, which answers a different question.\nExam Trap: Reporting 258.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 258.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "If the Freight figure for Pharma rose by 25% and every other row was unchanged, by how many cr would the Freight total rise?",
  "options": [
   "48",
   "46",
   "49",
   "47"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 25% of 190 is 47, and that is the whole change in the total.\nExam Trap: Taking 25% of the column total (1290) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 25% of the column total (1290) overstates the change.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "What percentage of the total Value recorded across all 5 commodities did Steel account for? (Give one decimal place.)",
  "options": [
   "93.4%",
   "74.0%",
   "7.5%",
   "26.0%"
  ],
  "answer": 3,
  "explanation": "Key Concept: The base is the column total, not the row total. Steel contributed 7300 out of 28100.\nStep-by-Step Solution: 7300 divides by 28100, giving 26.0%.\nExam Trap: Dividing by the row total of Steel (7815) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of Steel (7815) answers a different question.",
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
 "di18-05-q17": {
  "id": "di18-05-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many commodities were above the average Freight of all 5 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 1290 over 5 rows, so the average is 258, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "How many commodities had Volume below 20% of the base for that row?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Gems 0.3%; Textiles 1.3%; Pharma 0.6%; Steel 0.7%; Spices 0.8%; 5 of 5 rows fall below 20%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five export commodities report the value exported, the volume shipped, the number of buyer countries and the freight paid.\n\nCommodity | Value | Volume | Buyers | Freight\nGems | 8200 | 24 | 46 | 310\nTextiles | 4400 | 62 | 88 | 240\nPharma | 6100 | 38 | 64 | 190\nSteel | 7300 | 54 | 41 | 420\nSpices | 2100 | 18 | 72 | 130",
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
  "prompt": "In how many zones is On time at least 15% of the row total, and Cancelled at least 15% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Z1 has 39.8% and 2.4%; Z2 has 40.8% and 1.8%; Z3 has 38.8% and 2.8%; Z4 has 40.2% and 1.9%; Z5 has 39.5% and 1.8%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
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
  "prompt": "Taking the zones together, the total Cancelled divided by the total Run gives an average Cancelled of approximately",
  "options": [
   "82.9",
   "41.5",
   "38.2",
   "64.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Cancelled times Run totals 186600, and the weights total 4500, so the weighted mean is 41.5. The simple mean is 38.2, which answers a different question.\nExam Trap: Reporting 38.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 38.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many zones were above the average Run of all 5 rows?",
  "options": [
   "3",
   "4",
   "2",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 4500 over 5 rows, so the average is 900, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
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
 "di18-06-q05": {
  "id": "di18-06-q05",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Run figure for Z3 rose by 10% and every other row was unchanged, by how many trains would the Run total rise?",
  "options": [
   "119",
   "122",
   "120",
   "121"
  ],
  "answer": 2,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 1200 is 120, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (4500) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (4500) overstates the change.",
  "passage": "Five railway zones report the trains they ran in a month, the trains that arrived on time, the trains cancelled and the freight they carried.\n\nZone | Run | On time | Cancelled | Freight\nZ1 | 900 | 702 | 42 | 118\nZ2 | 750 | 600 | 26 | 96\nZ3 | 1200 | 900 | 64 | 154\nZ4 | 1050 | 819 | 38 | 132\nZ5 | 600 | 456 | 21 | 78",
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
  "prompt": "By how many trains did Z1 exceed Z5 in Cancelled?",
  "options": [
   "21",
   "22",
   "20",
   "23"
  ],
  "answer": 0,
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
 "di18-06-q07": {
  "id": "di18-06-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many hotels is Rate at least 30% of the row total, and Staff at least 30% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: H1 has 93.0% and 3.2%; H2 has 90.3% and 4.3%; H3 has 95.5% and 2.0%; H4 has 87.6% and 5.7%; H5 has 96.6% and 1.4%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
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
  "prompt": "Taking the hotels together, the total Rate divided by the total Rooms gives an average Rate of approximately",
  "options": [
   "11806.5",
   "5903.2",
   "6400.0",
   "8400.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Rate times Rooms totals 5490000, and the weights total 930, so the weighted mean is 5903.2. The simple mean is 6400.0, which answers a different question.\nExam Trap: Reporting 6400.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 6400.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "By how many pct did H5 exceed H1 in Occupancy?",
  "options": [
   "11",
   "12",
   "10",
   "13"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: H5 reads 85 and H1 reads 74 in Occupancy, so the gap is 11.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "How many hotels had Staff below 25% of the base for that row?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: H1 3.2%; H2 4.3%; H3 2.0%; H4 5.7%; H5 1.4%; 5 of 5 rows fall below 25%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five hotels report their room count, occupancy, the average room rate and the staff they employ.\n\nHotel | Rooms | Occupancy | Rate | Staff\nH1 | 180 | 74 | 6200 | 210\nH2 | 240 | 81 | 5400 | 260\nH3 | 120 | 68 | 7100 | 150\nH4 | 300 | 76 | 4900 | 320\nH5 | 90 | 85 | 8400 | 120",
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
  "prompt": "What percentage of the total Occupancy recorded across all 5 hotels did H2 account for? (Give one decimal place.)",
  "options": [
   "1.4%",
   "78.9%",
   "17.7%",
   "21.1%"
  ],
  "answer": 3,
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
 "di18-06-q12": {
  "id": "di18-06-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Rate figure for H1 rose by 10% and every other row was unchanged, by how many Rs. would the Rate total rise?",
  "options": [
   "620",
   "621",
   "619",
   "622"
  ],
  "answer": 0,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 6200 is 620, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (32000) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (32000) overstates the change.",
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
 "di18-06-q13": {
  "id": "di18-06-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking the sectors together, the total Wages divided by the total Workers gives an average Wages of approximately",
  "options": [
   "42237.0",
   "21118.5",
   "19980.0",
   "24800.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Wages times Workers totals 36535000, and the weights total 1730, so the weighted mean is 21118.5. The simple mean is 19980.0, which answers a different question.\nExam Trap: Reporting 19980.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 19980.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many sectors is Workers at least 25% of the row total, and Growth at least 25% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: S1 has 1.9% and 0.0%; S2 has 1.6% and 0.0%; S3 has 2.2% and 0.0%; S4 has 1.1% and 0.0%; S5 has 1.3% and 0.0%. A row counts only when both shares reach 25%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
  "prompt": "How many sectors had Growth below 35% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: S1 0.0%; S2 0.0%; S3 0.0%; S4 0.0%; S5 0.0%; 5 of 5 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
  "prompt": "Ranking the sectors by Formal from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "S3 and S1",
   "S5 and S2",
   "S2 and S4",
   "S1 and S5"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is S3 (128), S1 (96), S5 (58), S2 (41), S4 (22); the largest step down is S1 to S5 at 38.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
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
 "di18-06-q17": {
  "id": "di18-06-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "By how many mn did S5 exceed S4 in Workers?",
  "options": [
   "79",
   "82",
   "80",
   "81"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: S5 reads 260 and S4 reads 180 in Workers, so the gap is 80.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-06-q18": {
  "id": "di18-06-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many sectors were above the average Formal of all 5 rows?",
  "options": [
   "2",
   "1",
   "3",
   "4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 345 over 5 rows, so the average is 69, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five sectors report the workers they employ, the share in formal employment, the average monthly wage and the growth in employment over the year.\n\nSector | Workers | Formal | Wages | Growth\nS1 | 420 | 96 | 21400 | 4\nS2 | 310 | 41 | 18900 | 2\nS3 | 560 | 128 | 24800 | 6\nS4 | 180 | 22 | 15600 | 1\nS5 | 260 | 58 | 19200 | 3",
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
  "prompt": "Taking the institutes together, the total Offers divided by the total Appeared gives an average Offers of approximately",
  "options": [
   "443.9",
   "415.0",
   "590.0",
   "887.7"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Offers times Appeared totals 798960, and the weights total 1800, so the weighted mean is 443.9. The simple mean is 415.0, which answers a different question.\nExam Trap: Reporting 415.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 415.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many institutes is Offers at least 15% of the row total, and Median at least 15% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: I1 has 38.3% and 1.3%; I2 has 36.4% and 1.4%; I3 has 38.2% and 1.4%; I4 has 35.0% and 1.7%; I5 has 36.8% and 2.1%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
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
  "prompt": "How many institutes were above the average Median of all 5 rows?",
  "options": [
   "5",
   "3",
   "2",
   "4"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 87 over 5 rows, so the average is 17.4, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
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
  "prompt": "Ranking the institutes by Placed from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "I2 and I5",
   "I5 and I4",
   "I1 and I2",
   "I3 and I1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is I3 (451), I1 (386), I2 (302), I5 (271), I4 (196); the largest step down is I1 to I2 at 84.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five institutes report the students who appeared for placements, the students placed, the offers made and the median salary in lakhs per annum.\n\nInstitute | Appeared | Placed | Offers | Median\nI1 | 420 | 386 | 512 | 18\nI2 | 360 | 302 | 388 | 15\nI3 | 480 | 451 | 590 | 22\nI4 | 240 | 196 | 241 | 12\nI5 | 300 | 271 | 344 | 20",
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
  "prompt": "The ratio of the total Appeared to the total Placed across all rows is closest to",
  "options": [
   "0.89",
   "2.12",
   "2.24",
   "1.12"
  ],
  "answer": 3,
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
 "di18-07-q06": {
  "id": "di18-07-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Appeared recorded across all 5 institutes did I1 account for? (Give one decimal place.)",
  "options": [
   "76.7%",
   "20.0%",
   "23.3%",
   "31.4%"
  ],
  "answer": 2,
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
 "di18-07-q07": {
  "id": "di18-07-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "A plan already includes 3 units of Shake. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Carbs, by 222",
   "Protein, by 18",
   "Fat, by 11",
   "Sodium, by 960"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 3 units of Shake supply Carbs 78, Protein 72, Fat 9, Sodium 540, so the shortfalls are Carbs 222, Protein 18, Fat 11, Sodium 960; the largest is Sodium at 960.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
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
 "di18-07-q08": {
  "id": "di18-07-q08",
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
 "di18-07-q09": {
  "id": "di18-07-q09",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only Bar is used, what is the smallest number of units of Bar that still meets every requirement in the table?",
  "options": [
   "12",
   "13",
   "14",
   "34"
  ],
  "answer": 1,
  "explanation": "Key Concept: One serving count has to clear every requirement at once, so the largest single demand is binding.\nStep-by-Step Solution: One units of Bar gives Carbs 40, Protein 10, Fat 6, Sodium 120. The units needed are Carbs needs 8, Protein needs 9, Fat needs 4, Sodium needs 13, so the plan needs 13.\nExam Trap: Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "shortcut": "Ceiling of requirement over per-serving amount, per nutrient, then the largest.",
  "trap": "Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "In how many supplements is Fat at least 20% of the requirement, and Protein at least 20% of the same requirement?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Gel has 0.0% and 1.1%; Bar has 30.0% and 11.1%; Drink has 0.0% and 2.2%; Shake has 15.0% and 26.7%; Fruit has 0.0% and 1.1%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
 "di18-07-q12": {
  "id": "di18-07-q12",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many supplements had Carbs below 35% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Gel 7.3%; Bar 13.3%; Drink 4.7%; Shake 8.7%; Fruit 6.0%; 5 of 5 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "An endurance athlete carries five supplements. Each serving supplies the measures in its row, and the race-day plan fixes what the athlete must take in over the whole event.\n\nSupplement | Carbs | Protein | Fat | Sodium\nGel | 22 | 1 | 0 | 40\nBar | 40 | 10 | 6 | 120\nDrink | 14 | 2 | 0 | 220\nShake | 26 | 24 | 3 | 180\nFruit | 18 | 1 | 0 | 2\nRequired | 300 | 90 | 20 | 1500",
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
  "prompt": "In how many routes is Trips at least 25% of the row total, and Vehicles at least 25% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: R1 has 0.3% and 16.6%; R2 has 0.3% and 15.8%; R3 has 0.2% and 16.5%; R4 has 0.3% and 17.4%; R5 has 0.3% and 17.1%. A row counts only when both shares reach 25%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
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
  "prompt": "Taking the routes together, the total Trips divided by the total Passengers gives an average Trips of approximately",
  "options": [
   "12.4",
   "18.0",
   "27.5",
   "13.7"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Trips times Passengers totals 252600, and the weights total 18400, so the weighted mean is 13.7. The simple mean is 12.4, which answers a different question.\nExam Trap: Reporting 12.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 12.4 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "If the Passengers figure for R3 rose by 50% and every other row was unchanged, by how many per day would the Passengers total rise?",
  "options": [
   "3051",
   "3049",
   "3052",
   "3050"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 50% of 6100 is 3050, and that is the whole change in the total.\nExam Trap: Taking 50% of the column total (18400) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 50% of the column total (18400) overstates the change.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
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
  "prompt": "By how many per day did R3 exceed R1 in Passengers?",
  "options": [
   "1899",
   "1902",
   "1900",
   "1901"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: R3 reads 6100 and R1 reads 4200 in Passengers, so the gap is 1900.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-07-q18": {
  "id": "di18-07-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking Passengers minus Trips in each row, the smallest such figure among the routes is at most",
  "options": [
   "1893",
   "1894",
   "1891",
   "1892"
  ],
  "answer": 3,
  "explanation": "Key Concept: The quantity is built per row first, then the minimum is taken; it is not the gap between the two column totals.\nStep-by-Step Solution: R4 gives the smallest Passengers - Trips at 1892, which is at most 1892.\nExam Trap: Subtracting the column totals gives a much larger number and answers a question nobody asked.",
  "shortcut": "Build the column once per row, then read off the smallest.",
  "trap": "Subtracting the column totals gives a much larger number and answers a question nobody asked.",
  "passage": "Five ferry routes report their daily trips, the passengers and vehicles they carry in a day and the revenue they earn in a month.\n\nRoute | Trips | Passengers | Vehicles | Revenue\nR1 | 14 | 4200 | 860 | 96\nR2 | 10 | 2800 | 540 | 62\nR3 | 18 | 6100 | 1240 | 142\nR4 | 8 | 1900 | 410 | 41\nR5 | 12 | 3400 | 720 | 78",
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
  "prompt": "In how many banks is Branches at least 25% of the row total, and Advances at least 25% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: B1 has 14.4% and 36.5%; B2 has 15.8% and 36.8%; B3 has 13.5% and 37.6%; B4 has 16.6% and 35.1%; B5 has 15.9% and 37.5%. A row counts only when both shares reach 25%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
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
  "prompt": "Taking the banks together, the total Advances divided by the total Branches gives an average Advances of approximately",
  "options": [
   "4820.0",
   "8600.0",
   "11497.9",
   "5749.0"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Advances times Branches totals 55190000, and the weights total 9600, so the weighted mean is 5749.0. The simple mean is 4820.0, which answers a different question.\nExam Trap: Reporting 4820.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 4820.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many banks had NPA below 25% of the base for that row?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: B1 0.0%; B2 0.0%; B3 0.0%; B4 0.1%; B5 0.0%; 5 of 5 rows fall below 25%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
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
  "prompt": "Ranking the banks by Branches from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "B5 and B4",
   "B3 and B1",
   "B1 and B2",
   "B2 and B5"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is B3 (3100), B1 (2400), B2 (1800), B5 (1400), B4 (900); the largest step down is B3 to B1 at 700.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five banks report their branch network, deposits, advances and gross NPA as a share of advances.\n\nBank | Branches | Deposits | Advances | NPA\nB1 | 2400 | 8200 | 6100 | 3\nB2 | 1800 | 5400 | 4200 | 5\nB3 | 3100 | 11200 | 8600 | 2\nB4 | 900 | 2600 | 1900 | 7\nB5 | 1400 | 4100 | 3300 | 4",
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
  "prompt": "By how many cr did B1 exceed B2 in Deposits?",
  "options": [
   "2799",
   "2802",
   "2800",
   "2801"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: B1 reads 8200 and B2 reads 5400 in Deposits, so the gap is 2800.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-08-q06": {
  "id": "di18-08-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "The ratio of the total Deposits to the total Advances across all rows is closest to",
  "options": [
   "1.31",
   "0.77",
   "2.31",
   "2.61"
  ],
  "answer": 0,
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
 "di18-08-q07": {
  "id": "di18-08-q07",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only NPK is used, what is the smallest number of bag of NPK that still meets every requirement in the table?",
  "options": [
   "31",
   "11",
   "12",
   "13"
  ],
  "answer": 2,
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
  "prompt": "Taking one of each of the fertilisers in turn, which of the nutrients is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Potassium",
   "Sulphur",
   "Nitrogen",
   "Phosphorus"
  ],
  "answer": 2,
  "explanation": "Key Concept: Every column is measured against its own requirement, so the column with the biggest total need not be the one closest to its target.\nStep-by-Step Solution: One of each totals Nitrogen 84, Phosphorus 82, Potassium 80, Sulphur 20, and against the requirements that is Nitrogen 35.0%, Phosphorus 68.3%, Potassium 88.9%, Sulphur 50.0%, so Nitrogen is the least satisfied.\nExam Trap: Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "shortcut": "Divide each column total by its requirement before comparing.",
  "trap": "Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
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
  "prompt": "A plan already includes 3 bag of NPK. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Sulphur, by 25",
   "Nitrogen, by 180",
   "Phosphorus, by 60",
   "Potassium, by 30"
  ],
  "answer": 1,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 3 bag of NPK supply Nitrogen 60, Phosphorus 60, Potassium 60, Sulphur 15, so the shortfalls are Nitrogen 180, Phosphorus 60, Potassium 30, Sulphur 25; the largest is Nitrogen at 180.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "shortcut": "Multiply once, subtract from every requirement, keep the largest gap.",
  "trap": "Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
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
  "prompt": "In how many fertilisers is Sulphur at least 15% of the requirement, and Phosphorus at least 15% of the same requirement?",
  "options": [
   "1",
   "2",
   "3",
   "0"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Urea has 2.5% and 0.0%; DAP has 5.0% and 38.3%; MOP has 2.5% and 0.0%; SSP has 27.5% and 13.3%; NPK has 12.5% and 16.7%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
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
  "prompt": "Taking the fertilisers together, the total Sulphur divided by the total Nitrogen gives an average Sulphur of approximately",
  "options": [
   "4.3",
   "2.2",
   "4.0",
   "11.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Sulphur times Nitrogen totals 182, and the weights total 84, so the weighted mean is 2.2. The simple mean is 4.0, which answers a different question.\nExam Trap: Reporting 4.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 4.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "A farm officer has five fertilisers. Each bag states the kilograms of each nutrient it delivers, and the soil test report gives the kilograms the field must still receive in the season.\n\nFertiliser | Nitrogen | Phosphorus | Potassium | Sulphur\nUrea | 46 | 0 | 0 | 1\nDAP | 18 | 46 | 0 | 2\nMOP | 0 | 0 | 60 | 1\nSSP | 0 | 16 | 0 | 11\nNPK | 20 | 20 | 20 | 5\nRequired | 240 | 120 | 90 | 40",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "What percentage of the total Phosphorus recorded across all 5 fertilisers did SSP account for? (Give one decimal place.)",
  "options": [
   "19.5%",
   "59.3%",
   "80.5%",
   "24.4%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. SSP contributed 16 out of 82.\nStep-by-Step Solution: 16 divides by 82, giving 19.5%.\nExam Trap: Dividing by the row total of SSP (27) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of SSP (27) answers a different question.",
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
 "di18-08-q13": {
  "id": "di18-08-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many plants is Spoilage at least 15% of the row total, and Milk at least 15% of the same row total?",
  "options": [
   "2",
   "3",
   "0",
   "1"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: D1 has 0.2% and 32.6%; D2 has 0.4% and 32.3%; D3 has 0.1% and 33.2%; D4 has 1.0% and 29.5%; D5 has 0.3% and 25.8%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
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
 "di18-08-q14": {
  "id": "di18-08-q14",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Taking the plants together, the total Suppliers divided by the total Milk gives an average Suppliers of approximately",
  "options": [
   "1120.0",
   "1681.8",
   "840.9",
   "756.0"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Suppliers times Milk totals 1454800, and the weights total 1730, so the weighted mean is 840.9. The simple mean is 756.0, which answers a different question.\nExam Trap: Reporting 756.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 756.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many plants had Milk below 25% of the base for that row?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: D1 32.6%; D2 32.3%; D3 33.2%; D4 29.5%; D5 25.8%; 0 of 5 rows fall below 25%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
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
  "prompt": "The ratio of the total Fat to the total Spoilage across all rows is closest to",
  "options": [
   "1.75",
   "0.57",
   "2.75",
   "3.50"
  ],
  "answer": 0,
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
 "di18-08-q17": {
  "id": "di18-08-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many plants were above the average Spoilage of all 5 rows?",
  "options": [
   "1",
   "3",
   "4",
   "2"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 16 over 5 rows, so the average is 3.2, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five dairy plants report the milk they procure in a day, the average fat content, the share lost to spoilage and the farmers who supply them.\n\nPlant | Milk | Fat | Spoilage | Suppliers\nD1 | 420 | 6 | 2 | 860\nD2 | 310 | 5 | 4 | 640\nD3 | 560 | 7 | 1 | 1120\nD4 | 180 | 4 | 6 | 420\nD5 | 260 | 6 | 3 | 740",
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
  "prompt": "By how many pct did D2 exceed D1 in Spoilage?",
  "options": [
   "4",
   "2",
   "3",
   "1"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: D2 reads 4 and D1 reads 2 in Spoilage, so the gap is 2.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-09-q01": {
  "id": "di18-09-q01",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If only C5 is used, what is the smallest number of units of C5 that still meets every requirement in the table?",
  "options": [
   "4",
   "5",
   "13",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: One serving count has to clear every requirement at once, so the largest single demand is binding.\nStep-by-Step Solution: One units of C5 gives Capacity 3400, Charge 150, Weight 70, Cost 560. The units needed are Capacity needs 3, Charge needs 3, Weight needs 4, Cost needs 3, so the plan needs 4.\nExam Trap: Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "shortcut": "Ceiling of requirement over per-serving amount, per nutrient, then the largest.",
  "trap": "Summing the partial counts gives a number that clears nothing extra; it is offered as an option.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "Taking one of each of the cells in turn, which of the ratings is satisfied by the smallest percentage of its own requirement?",
  "options": [
   "Weight",
   "Capacity",
   "Charge",
   "Cost"
  ],
  "answer": 0,
  "explanation": "Key Concept: Every column is measured against its own requirement, so the column with the biggest total need not be the one closest to its target.\nStep-by-Step Solution: One of each totals Capacity 13000, Charge 520, Weight 270, Cost 1960, and against the requirements that is Capacity 144.4%, Charge 130.0%, Weight 122.7%, Cost 130.7%, so Weight is the least satisfied.\nExam Trap: Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "shortcut": "Divide each column total by its requirement before comparing.",
  "trap": "Comparing the raw totals picks the smallest column, which is not the same as the column furthest short of its own requirement.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "A plan already includes 3 units of C1. Which requirement is furthest from being met, and by how much?",
  "options": [
   "Cost, by 540",
   "Charge, by 130",
   "Weight, by 85",
   "Capacity, by 2400"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fixed quantity comes off every requirement before the largest gap is read off, and the gap is measured after the subtraction.\nStep-by-Step Solution: 3 units of C1 supply Capacity 6600, Charge 270, Weight 135, Cost 960, so the shortfalls are Capacity 2400, Charge 130, Weight 85, Cost 540; the largest is Capacity at 2400.\nExam Trap: Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "shortcut": "Multiply once, subtract from every requirement, keep the largest gap.",
  "trap": "Reporting the amount supplied instead of the amount still short reverses the subtraction and is offered with the same column name.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "In how many cells is Charge at least 15% of the requirement, and Weight at least 15% of the same requirement?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: C1 has 22.5% and 20.5%; C2 has 30.0% and 28.2%; C3 has 15.0% and 17.3%; C4 has 25.0% and 25.0%; C5 has 37.5% and 31.8%. A row counts only when both shares reach 15%, which gives 5.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "Taking the cells together, the total Cost divided by the total Capacity gives an average Cost of approximately",
  "options": [
   "836.9",
   "418.5",
   "392.0",
   "560.0"
  ],
  "answer": 1,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Cost times Capacity totals 5440000, and the weights total 13000, so the weighted mean is 418.5. The simple mean is 392.0, which answers a different question.\nExam Trap: Reporting 392.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 392.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many cells were above the average Weight of all 5 rows?",
  "options": [
   "2",
   "4",
   "5",
   "3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 270 over 5 rows, so the average is 54, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "A pack designer has five cell types. Each cell carries the figures in its row, and the pack specification states the total the finished pack has to deliver on each rating.\n\nCell | Capacity | Charge | Weight | Cost\nC1 | 2200 | 90 | 45 | 320\nC2 | 3000 | 120 | 62 | 480\nC3 | 1800 | 60 | 38 | 210\nC4 | 2600 | 100 | 55 | 390\nC5 | 3400 | 150 | 70 | 560\nRequired | 9000 | 400 | 220 | 1500",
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
  "prompt": "Taking the lines together, the total Trains divided by the total Ridership gives an average Trains of approximately",
  "options": [
   "52.0",
   "73.5",
   "36.7",
   "32.2"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Trains times Ridership totals 63550, and the weights total 1730, so the weighted mean is 36.7. The simple mean is 32.2, which answers a different question.\nExam Trap: Reporting 32.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 32.2 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many lines is Stations at least 25% of the row total, and Revenue at least 25% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: L1 has 4.7% and 28.6%; L2 has 4.8% and 28.0%; L3 has 4.5% and 29.1%; L4 has 5.4% and 28.2%; L5 has 5.0% and 28.1%. A row counts only when both shares reach 25%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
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
  "prompt": "If the Trains figure for L3 rose by 10% and every other row was unchanged, by how many trains would the Trains total rise?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 10% of 52 is 5, and that is the whole change in the total.\nExam Trap: Taking 10% of the column total (161) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 10% of the column total (161) overstates the change.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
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
  "prompt": "How many lines had Revenue below 30% of the base for that row?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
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
 "di18-09-q11": {
  "id": "di18-09-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many lines were above the average Trains of all 5 rows?",
  "options": [
   "2",
   "1",
   "3",
   "4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 161 over 5 rows, so the average is 32.2, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five metro lines report daily ridership, station count, trains in service and annual revenue.\n\nLine | Ridership | Stations | Trains | Revenue\nL1 | 420 | 32 | 38 | 196\nL2 | 310 | 24 | 29 | 141\nL3 | 560 | 41 | 52 | 268\nL4 | 180 | 16 | 18 | 84\nL5 | 260 | 21 | 24 | 119",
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
  "prompt": "By how many stations did L2 exceed L5 in Stations?",
  "options": [
   "2",
   "5",
   "3",
   "4"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: L2 reads 24 and L5 reads 21 in Stations, so the gap is 3.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-09-q13": {
  "id": "di18-09-q13",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "In how many companies is Attrition at least 15% of the row total, and Resignations at least 15% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Alan Sorry has 0.3% and 10.1%; Peptin has 0.7% and 15.7%; Daikun has 0.4% and 10.1%; Flip The Cart has 1.2% and 14.4%; FedUp has 1.5% and 13.7%; Kingfudger has 2.9% and 22.8%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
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
  "prompt": "Taking the companies together, the total Resignations divided by the total Opening gives an average Resignations of approximately",
  "options": [
   "316.7",
   "520.0",
   "726.1",
   "363.0"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Resignations times Opening totals 3594000, and the weights total 9900, so the weighted mean is 363.0. The simple mean is 316.7, which answers a different question.\nExam Trap: Reporting 316.7 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 316.7 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "By how many staff did Flip The Cart exceed Daikun in Resignations?",
  "options": [
   "49",
   "52",
   "50",
   "51"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Flip The Cart reads 300 and Daikun reads 250 in Resignations, so the gap is 50.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
   "5.16",
   "8.32",
   "4.16",
   "0.24"
  ],
  "answer": 2,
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
  "prompt": "Which Company had the largest total across the other 3 measures combined, with Opening left out?",
  "options": [
   "Peptin",
   "Flip The Cart",
   "Daikun",
   "Alan Sorry"
  ],
  "answer": 3,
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
 "di18-09-q18": {
  "id": "di18-09-q18",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many companies had Joiners below 35% of the base for that row?",
  "options": [
   "8",
   "6",
   "7",
   "5"
  ],
  "answer": 1,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Alan Sorry 15.7%; Peptin 11.4%; Daikun 16.6%; Flip The Cart 26.8%; FedUp 16.0%; Kingfudger 17.1%; 6 of 6 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Six companies report their headcount at the start of a year, the number who joined during it, the number who resigned, and the attrition rate the recruitment team published for the year.\n\nCompany | Opening | Joiners | Resignations | Attrition\nAlan Sorry | 3000 | 640 | 410 | 14\nPeptin | 2400 | 380 | 520 | 22\nDaikun | 1800 | 410 | 250 | 11\nFlip The Cart | 1200 | 560 | 300 | 26\nFedUp | 900 | 210 | 180 | 20\nKingfudger | 600 | 180 | 240 | 31",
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
  "prompt": "Taking the districts together, the total Produce divided by the total Area gives an average Produce of approximately",
  "options": [
   "257.9",
   "241.8",
   "304.0",
   "515.9"
  ],
  "answer": 0,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Produce times Area totals 102406, and the weights total 397, so the weighted mean is 257.9. The simple mean is 241.8, which answers a different question.\nExam Trap: Reporting 241.8 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 241.8 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many districts is Rainfall at least 20% of the row total, and Produce at least 20% of the same row total?",
  "options": [
   "7",
   "5",
   "6",
   "4"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: D1 has 63.4% and 24.4%; D2 has 58.1% and 27.1%; D3 has 62.1% and 25.6%; D4 has 60.9% and 21.6%; D5 has 55.6% and 30.2%. A row counts only when both shares reach 20%, which gives 5.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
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
  "prompt": "What percentage of the total Irrigated recorded across all 5 districts did D4 account for? (Give one decimal place.)",
  "options": [
   "73.3%",
   "19.8%",
   "26.7%",
   "10.3%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. D4 contributed 66 out of 247.\nStep-by-Step Solution: 66 divides by 247, giving 26.7%.\nExam Trap: Dividing by the row total of D4 (640) answers a different question.",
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
 "di18-10-q04": {
  "id": "di18-10-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many districts had Rainfall below 20% of the base for that row?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: D1 63.4%; D2 58.1%; D3 62.1%; D4 60.9%; D5 55.6%; 0 of 5 rows fall below 20%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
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
  "prompt": "How many districts were above the average Rainfall of all 5 rows?",
  "options": [
   "2",
   "4",
   "5",
   "3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 2790 over 5 rows, so the average is 558, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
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
  "prompt": "If the Produce figure for D2 rose by 50% and every other row was unchanged, by how many k t would the Produce total rise?",
  "options": [
   "114",
   "112",
   "113",
   "111"
  ],
  "answer": 1,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 50% of 224 is 112, and that is the whole change in the total.\nExam Trap: Taking 50% of the column total (1209) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 50% of the column total (1209) overstates the change.",
  "passage": "Five districts report the area under the principal crop, the produce it yielded, the rain received and the share of the area that is irrigated.\n\nDistrict | Area | Produce | Rainfall | Irrigated\nD1 | 82 | 246 | 640 | 41\nD2 | 64 | 224 | 480 | 58\nD3 | 110 | 297 | 720 | 33\nD4 | 46 | 138 | 390 | 66\nD5 | 95 | 304 | 560 | 49",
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
  "prompt": "Taking the teams together, the total Wins divided by the total Days gives an average Wins of approximately",
  "options": [
   "26.8",
   "41.0",
   "58.7",
   "29.4"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Wins times Days totals 18966, and the weights total 646, so the weighted mean is 29.4. The simple mean is 26.8, which answers a different question.\nExam Trap: Reporting 26.8 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 26.8 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many teams is Odis at least 20% of the row total, and Days at least 20% of the same row total?",
  "options": [
   "1",
   "2",
   "3",
   "0"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: T1 has 11.2% and 68.8%; T2 has 11.8% and 69.6%; T3 has 11.4% and 68.1%; T4 has 11.1% and 70.4%; T5 has 12.1% and 68.1%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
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
   "0.47",
   "2.12",
   "1.47",
   "0.94"
  ],
  "answer": 0,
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
 "di18-10-q11": {
  "id": "di18-10-q11",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many teams were above the average Days of all 5 rows?",
  "options": [
   "4",
   "2",
   "1",
   "3"
  ],
  "answer": 1,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 646 over 5 rows, so the average is 129.2, and 2 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
  "shortcut": "Total the column, divide by the row count, then count the rows above it.",
  "trap": "Half the rows being above average is only true when the values are symmetric; here they are not.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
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
  "prompt": "How many teams had Wins below 35% of the base for that row?",
  "options": [
   "4",
   "7",
   "5",
   "6"
  ],
  "answer": 2,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: T1 14.4%; T2 13.7%; T3 15.0%; T4 13.0%; T5 14.3%; 5 of 5 rows fall below 35%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five teams report the days they played in a season, the Tests and one-day matches in those days and the matches they won. A Test occupies five of the days and a one-day match one.\n\nTeam | Days | Tests | Odis | Wins\nT1 | 148 | 12 | 24 | 31\nT2 | 112 | 8 | 19 | 22\nT3 | 186 | 15 | 31 | 41\nT4 | 76 | 6 | 12 | 14\nT5 | 124 | 10 | 22 | 26",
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
  "prompt": "In how many ports is Rate at least 15% of the row total, and Tonnage at least 15% of the same row total?",
  "options": [
   "0",
   "1",
   "2",
   "3"
  ],
  "answer": 0,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Kandla has 2.5% and 86.8%; Mundra has 1.5% and 90.9%; Mumbai has 8.3% and 71.1%; Chennai has 4.2% and 84.0%; Vizag has 5.9% and 79.2%; Kochi has 12.1% and 70.4%. A row counts only when both shares reach 15%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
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
  "prompt": "Taking the ports together, the total Dwell divided by the total Tonnage gives an average Dwell of approximately",
  "options": [
   "44.0",
   "65.7",
   "32.8",
   "34.0"
  ],
  "answer": 2,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Dwell times Tonnage totals 60440, and the weights total 1840, so the weighted mean is 32.8. The simple mean is 34.0, which answers a different question.\nExam Trap: Reporting 34.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 34.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "How many ports had Berths below 30% of the base for that row?",
  "options": [
   "6",
   "7",
   "5",
   "8"
  ],
  "answer": 0,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Kandla 2.9%; Mundra 3.4%; Mumbai 3.2%; Chennai 3.1%; Vizag 3.0%; Kochi 3.0%; 6 of 6 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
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
  "prompt": "By how many mt did Kandla exceed Mumbai in Tonnage?",
  "options": [
   "242",
   "240",
   "241",
   "239"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Kandla reads 420 and Mumbai reads 180 in Tonnage, so the gap is 240.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
 "di18-10-q17": {
  "id": "di18-10-q17",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "Ranking the ports by Tonnage from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Kandla and Chennai",
   "Chennai and Vizag",
   "Vizag and Mumbai",
   "Mundra and Kandla"
  ],
  "answer": 3,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Mundra (560), Kandla (420), Chennai (300), Vizag (240), Mumbai (180), Kochi (140); the largest step down is Mundra to Kandla at 140.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Six ports report the tonnage they handled in a year, the average rate they earned per tonne, the average dwell time of a consignment and the berths in service.\n\nPort | Tonnage | Rate | Dwell | Berths\nKandla | 420 | 12 | 38 | 14\nMundra | 560 | 9 | 26 | 21\nMumbai | 180 | 21 | 44 | 8\nChennai | 300 | 15 | 31 | 11\nVizag | 240 | 18 | 36 | 9\nKochi | 140 | 24 | 29 | 6",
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
  "prompt": "How many ports were above the average Rate of all 6 rows?",
  "options": [
   "3",
   "2",
   "4",
   "5"
  ],
  "answer": 0,
  "explanation": "Key Concept: The average is over every row, including the ones below it.\nStep-by-Step Solution: The column totals 99 over 6 rows, so the average is 16.5, and 3 rows sit above it.\nExam Trap: Half the rows being above average is only true when the values are symmetric; here they are not.",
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
  "prompt": "Taking the formats together, the total Revenue divided by the total Stores gives an average Revenue of approximately",
  "options": [
   "2620.0",
   "4200.0",
   "3777.2",
   "1888.6"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Revenue times Stores totals 596800, and the weights total 316, so the weighted mean is 1888.6. The simple mean is 2620.0, which answers a different question.\nExam Trap: Reporting 2620.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 2620.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many formats is Revenue at least 30% of the row total, and Floor at least 30% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: Hypermarket has 66.6% and 2.9%; Supermarket has 61.7% and 2.3%; Convenience has 53.3% and 1.4%; Online has 80.1% and 0.3%; Cash and carry has 69.9% and 5.4%. A row counts only when both shares reach 30%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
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
 "di6-01-q03": {
  "id": "di6-01-q03",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "How many formats had Revenue below 30% of the base for that row?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: Hypermarket 66.6%; Supermarket 61.7%; Convenience 53.3%; Online 80.1%; Cash and carry 69.9%; 0 of 5 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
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
  "prompt": "Ranking the formats by Stores from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "Convenience and Supermarket",
   "Supermarket and Hypermarket",
   "Hypermarket and Cash and carry",
   "Cash and carry and Online"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is Convenience (210), Supermarket (68), Hypermarket (24), Cash and carry (14), Online (0); the largest step down is Convenience to Supermarket at 142.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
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
  "prompt": "By how many staff did Convenience exceed Online in Staff?",
  "options": [
   "219",
   "222",
   "220",
   "221"
  ],
  "answer": 2,
  "explanation": "Key Concept: Two cells from the same column; the row heading chooses each one.\nStep-by-Step Solution: Convenience reads 980 and Online reads 760 in Staff, so the gap is 220.\nExam Trap: Reading the pair from the same row instead of the same column is the mistake the item is built to catch.",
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
  "prompt": "If the Floor figure for Online rose by 25% and every other row was unchanged, by how many k sqft would the Floor total rise?",
  "options": [
   "4",
   "2",
   "5",
   "3"
  ],
  "answer": 3,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 25% of 12 is 3, and that is the whole change in the total.\nExam Trap: Taking 25% of the column total (465) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 25% of the column total (465) overstates the change.",
  "passage": "Five retail formats report revenue, store count, floor area and staff. The online format has no stores, which is the point of it.\n\nFormat | Revenue | Stores | Floor | Staff\nHypermarket | 4200 | 24 | 180 | 1900\nSupermarket | 2600 | 68 | 95 | 1450\nConvenience | 1400 | 210 | 38 | 980\nOnline | 3100 | 0 | 12 | 760\nCash and carry | 1800 | 14 | 140 | 620",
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
  "prompt": "Taking the constituencies together, the total Electors divided by the total Polled gives an average Electors of approximately",
  "options": [
   "1216.0",
   "1860.0",
   "2740.2",
   "1370.1"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Electors times Polled totals 5517420, and the weights total 4027, so the weighted mean is 1370.1. The simple mean is 1216.0, which answers a different question.\nExam Trap: Reporting 1216.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 1216.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many constituencies is Electors at least 25% of the row total, and Polled at least 25% of the same row total?",
  "options": [
   "6",
   "4",
   "7",
   "5"
  ],
  "answer": 3,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: E1 has 42.5% and 29.0%; E2 has 44.5% and 28.0%; E3 has 42.1% and 29.1%; E4 has 45.0% and 27.6%; E5 has 43.5% and 28.4%. A row counts only when both shares reach 25%, which gives 5.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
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
 "di6-02-q04": {
  "id": "di6-02-q04",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "If the Candidates figure for E1 rose by 15% and every other row was unchanged, by how many people would the Candidates total rise?",
  "options": [
   "1",
   "4",
   "2",
   "3"
  ],
  "answer": 2,
  "explanation": "Key Concept: The percentage applies to one cell, so the change is p% of that cell, not p% of the column.\nStep-by-Step Solution: 15% of 14 is 2, and that is the whole change in the total.\nExam Trap: Taking 15% of the column total (63) overstates the change.",
  "shortcut": "Scale the one cell; the rest of the column does not move.",
  "trap": "Taking 15% of the column total (63) overstates the change.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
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
  "prompt": "What percentage of the total Candidates recorded across all 5 constituencies did E3 account for? (Give one decimal place.)",
  "options": [
   "28.6%",
   "0.4%",
   "71.4%",
   "12.7%"
  ],
  "answer": 0,
  "explanation": "Key Concept: The base is the column total, not the row total. E3 contributed 18 out of 63.\nStep-by-Step Solution: 18 divides by 63, giving 28.6%.\nExam Trap: Dividing by the row total of E3 (4413) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of E3 (4413) answers a different question.",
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
  "prompt": "Ranking the constituencies by Candidates from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "E3 and E1",
   "E1 and E5",
   "E5 and E2",
   "E2 and E4"
  ],
  "answer": 0,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is E3 (18), E1 (14), E5 (12), E2 (11), E4 (8); the largest step down is E3 to E1 at 4.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five constituencies report their electors, the votes polled, the votes found valid and the candidates in the fray. All counts are in thousands except the last.\n\nConstituency | Electors | Polled | Valid | Candidates\nE1 | 1420 | 968 | 941 | 14\nE2 | 1180 | 742 | 719 | 11\nE3 | 1860 | 1284 | 1251 | 18\nE4 | 640 | 392 | 381 | 8\nE5 | 980 | 641 | 622 | 12",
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
  "prompt": "Taking the sections together, the total Titles divided by the total Issues gives an average Titles of approximately",
  "options": [
   "3460.0",
   "5600.0",
   "8496.2",
   "4248.1"
  ],
  "answer": 3,
  "explanation": "Key Concept: This is a weighted mean: the total of one column over the total of another. Averaging the column on its own throws the weights away.\nStep-by-Step Solution: Titles times Issues totals 271880000, and the weights total 64000, so the weighted mean is 4248.1. The simple mean is 3460.0, which answers a different question.\nExam Trap: Reporting 3460.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "shortcut": "Multiply each row once, add, then divide by the weights; do not average the column on its own.",
  "trap": "Reporting 3460.0 is the simple mean of the column and ignores how large each row is, which is exactly the trap the item is built around.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
  "tags": [
   "Data Interpretation",
   "AVERAGE",
   "device:weighted_mean"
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
  "prompt": "In how many sections is Members at least 20% of the row total, and Issues at least 20% of the same row total?",
  "options": [
   "3",
   "0",
   "1",
   "2"
  ],
  "answer": 1,
  "explanation": "Key Concept: Two conditions, so a row has to clear both. Clearing one is worth nothing.\nStep-by-Step Solution: L1 has 5.1% and 76.2%; L2 has 6.4% and 68.7%; L3 has 5.7% and 75.7%; L4 has 6.5% and 63.9%; L5 has 6.3% and 67.9%. A row counts only when both shares reach 20%, which gives 0.\nExam Trap: Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "shortcut": "Convert each row once to a share of its base, then cross the two tests.",
  "trap": "Counting the rows that clear either condition inflates the answer; the rows that clear only one are the distractors.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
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
  "prompt": "Ranking the sections by Overdue from highest to lowest, between which two adjacent rows is the fall the largest?",
  "options": [
   "L2 and L5",
   "L5 and L4",
   "L1 and L2",
   "L3 and L1"
  ],
  "answer": 2,
  "explanation": "Key Concept: The fall is between neighbours in the ranking, not between the top row and the bottom row.\nStep-by-Step Solution: The ranking is L3 (512), L1 (380), L2 (240), L5 (168), L4 (96); the largest step down is L1 to L2 at 140.\nExam Trap: Measuring top row minus bottom row spans the whole table and is not a single step.",
  "shortcut": "Sort once, then compare each row with the one below it.",
  "trap": "Measuring top row minus bottom row spans the whole table and is not a single step.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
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
  "prompt": "How many sections had Overdue below 30% of the base for that row?",
  "options": [
   "5",
   "6",
   "4",
   "7"
  ],
  "answer": 0,
  "explanation": "Key Concept: Below a share, not below a raw count: the base differs from row to row.\nStep-by-Step Solution: L1 1.6%; L2 1.8%; L3 1.6%; L4 1.5%; L5 1.6%; 5 of 5 rows fall below 30%.\nExam Trap: Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "shortcut": "Turn each row into a share of its base, then count the ones under the bar.",
  "trap": "Counting the rows that clear the threshold instead of the rows that miss it is the wrong half of the table.",
  "passage": "Five library sections report their title count, the issues recorded in a year, the members who borrowed and the issues that went overdue.\n\nSection | Titles | Issues | Members | Overdue\nL1 | 4200 | 18600 | 1240 | 380\nL2 | 3100 | 9200 | 860 | 240\nL3 | 5600 | 24800 | 1860 | 512\nL4 | 1800 | 4100 | 420 | 96\nL5 | 2600 | 7300 | 680 | 168",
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
 "di6-03-q06": {
  "id": "di6-03-q06",
  "section": "QADI",
  "qtype": "mcq",
  "topic": "Data Interpretation",
  "difficulty": "IPMAT Indore - exam standard",
  "prompt": "What percentage of the total Titles recorded across all 5 sections did L3 account for? (Give one decimal place.)",
  "options": [
   "67.6%",
   "10.4%",
   "32.4%",
   "17.1%"
  ],
  "answer": 2,
  "explanation": "Key Concept: The base is the column total, not the row total. L3 contributed 5600 out of 17300.\nStep-by-Step Solution: 5600 divides by 17300, giving 32.4%.\nExam Trap: Dividing by the row total of L3 (32772) answers a different question.",
  "shortcut": "Divide the single cell by the column total, once.",
  "trap": "Dividing by the row total of L3 (32772) answers a different question.",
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
  ]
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
      note: 'Three caselets, six questions each. Every item needs the table ' +
            'read as a whole: a threshold, a bound or a derived column, never a ' +
            'single cell.',
      difficulty: 'IPMAT Indore level \u00b7 DI \u00b7 advanced',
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

  var shelf18 = shelfFor("Data Interpretation \u2014 18-Question Sets", "Ten DI papers: three caselets per paper, six questions on each, 18 questions in 30 minutes. +4 / \u22121. Threshold, bound and derived-column items, which is how IPMAT Indore actually asks DI.");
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
