"""The exhibits a caselet is set with, kept by hand and written by a tool.

    python3 tools/di_tables/exhibits.py [--check]

`extract.py` draws the grids a passage already carries as text. That covers most
of the bank, but not a caselet whose data is folded into prose -- "Wheat: 2022
yield 180, area 60; 2023 yield 216, area 60" is two columns and two years in one
sentence, and no reader of the passage can compare a row with its neighbour.
Those exhibits are stated here, once, by hand, and written into the bank by this
script so that a rebuild does not wipe them.

Each caselet therefore records three things:

*   `source` -- the caselet's data exactly as the bank carries it as prose. The
    "nothing invented" check is made against this, so it must be the text the
    paper's figures actually come from, and it is what a later reader can check
    an exhibit against.
*   `passage` -- the prose the student should still read once the data is drawn.
    The data lines are not repeated there: a caselet that draws a table and also
    prints its rows is one exhibit too many, and the student reads whichever the
    eye lands on first.
*   `figures` -- two exhibits, taking two different cuts of the same data, which
    is how a paper sets a caselet. A pie and a table of the same column is one
    exhibit repeated, and `check()` refuses it.

The specs are plain JSON -- the same shape `src/figures.js` renders -- so this
file can be read by the site, by the Python verifiers and by a student looking at
the source, without a translation layer between them.
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "src" / "mock-data.js"
PREFIX = "window.ORBIT_MOCK_DATA = "
ORIGIN = "set with the caselet"


# --------------------------------------------------------------------------- #
# JIPMAT pattern mock 01: four students, three subjects, one mark each.
# --------------------------------------------------------------------------- #

MARKS = {
    # This caselet's data is not in the bank's prose -- it came in as the paper's
    # own printed table, so that is what the source is: the marks as the paper
    # lists them.
    "source": ("Marks obtained by four students (out of 100 in each subject):\n"
               "A: Math 72, Science 80, English 68\n"
               "B: Math 85, Science 70, English 75\n"
               "C: Math 60, Science 90, English 80\n"
               "D: Math 90, Science 65, English 85"),
    "dropped": ["A: Math 72, Science 80, English 68", "B: Math 85, Science 70, English 75",
                "C: Math 60, Science 90, English 80", "D: Math 90, Science 65, English 85"],
    "passage": "Marks obtained by four students (out of 100 in each subject):",
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Student", "Math", "Science", "English", "Total"],
                "rows": [
                    ["A", 72, 80, 68, 220],
                    ["B", 85, 70, 75, 230],
                    ["C", 60, 90, 80, 230],
                    ["D", 90, 65, 85, 240],
                ],
                "alt": ("Marks out of 100 in each of Math, Science and English for four "
                        "students: A 72, 80, 68; B 85, 70, 75; C 60, 90, 80; D 90, 65, 85."),
                "caption": ("Marks obtained, out of 100 in each subject. The Total column is "
                            "the three subjects added up."),
            },
        },
        {
            "kind": "pie-chart",
            "spec": {
                "unit": "value",
                "total": 920,
                "sectors": [
                    {"label": "A", "value": 220},
                    {"label": "B", "value": 230},
                    {"label": "C", "value": 230},
                    {"label": "D", "value": 240},
                ],
                "alt": ("The same 920 marks as shares of the total: A 220, B 230, "
                        "C 230, D 240."),
                "caption": ("Each student's 300-mark total as a share of the 920 marks the "
                            "four of them scored."),
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's routes: a fare, a passenger count, and a cost line in the stem.
# --------------------------------------------------------------------------- #

FARES = {
    "source": ("Bus fares and passengers:\n"
               "Route P: fare ₹40, 1,200 passengers\n"
               "Route Q: fare ₹55, 900 passengers\n"
               "Route R: fare ₹30, 1,500 passengers\n"
               "Route S: fare ₹70, 600 passengers\n"
               "Operating cost per passenger is ₹25 on every route."),
    "dropped": ["Route P: fare ₹40, 1,200 passengers", "Route Q: fare ₹55, 900 passengers",
                "Route R: fare ₹30, 1,500 passengers", "Route S: fare ₹70, 600 passengers"],
    "passage": ("Bus fares and passengers:\n"
                "Operating cost per passenger is ₹25 on every route. "
                "Revenue on a route is its fare times its passengers."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Route", "Fare", "Passengers", "Revenue"],
                "rows": [
                    ["P", "₹40", 1200, "₹48,000"],
                    ["Q", "₹55", 900, "₹49,500"],
                    ["R", "₹30", 1500, "₹45,000"],
                    ["S", "₹70", 600, "₹42,000"],
                ],
                "alt": ("Bus fare and daily passengers on four routes: P ₹40 and 1,200; "
                        "Q ₹55 and 900; R ₹30 and 1,500; S ₹70 and 600, with revenue as "
                        "fare times passengers."),
                "caption": ("Fare and passengers on each route. Revenue is fare times "
                            "passengers; operating cost is ₹25 a passenger on every route."),
            },
        },
        {
            "kind": "pie-chart",
            "spec": {
                "unit": "value",
                "total": 4200,
                "sectors": [
                    {"label": "P", "value": 1200},
                    {"label": "Q", "value": 900},
                    {"label": "R", "value": 1500},
                    {"label": "S", "value": 600},
                ],
                "alt": ("The same 4,200 passengers as shares of the total: P 1,200, "
                        "Q 900, R 1,500, S 600."),
                "caption": ("Passengers on each route as a share of the 4,200 carried in a "
                            "day."),
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's crops: two years of yield against the area it was grown on.
# --------------------------------------------------------------------------- #

CROPS = {
    "source": ("Crop yield (tonnes) and cultivated area (hectares):\n"
               "Wheat: 2022 yield 180, area 60; 2023 yield 216, area 60\n"
               "Rice: 2022 yield 240, area 80; 2023 yield 252, area 90\n"
               "Maize: 2022 yield 90, area 30; 2023 yield 120, area 40"),
    "dropped": ["Wheat: 2022 yield 180, area 60; 2023 yield 216, area 60",
                "Rice: 2022 yield 240, area 80; 2023 yield 252, area 90",
                "Maize: 2022 yield 90, area 30; 2023 yield 120, area 40"],
    "passage": ("Crop yield (tonnes) and cultivated area (hectares):\n"
                "Yield per hectare is a crop's yield divided by the area it was grown on."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Crop", "2022 yield (t)", "2022 area (ha)",
                            "2023 yield (t)", "2023 area (ha)"],
                "rows": [
                    ["Wheat", 180, 60, 216, 60],
                    ["Rice", 240, 80, 252, 90],
                    ["Maize", 90, 30, 120, 40],
                ],
                "alt": ("Yield in tonnes and cultivated area in hectares, by crop and year: "
                        "Wheat 180 tonnes on 60 hectares in 2022, 216 on 60 in 2023; Rice 240 "
                        "on 80, 252 on 90; Maize 90 on 30, 120 on 40."),
                "caption": ("Yield and the area it was grown on, for each crop and each year. "
                            "Yield per hectare is yield divided by area."),
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Wheat", "Rice", "Maize"],
                "series": [
                    {"name": "2022", "values": [180, 240, 90]},
                    {"name": "2023", "values": [216, 252, 120]},
                ],
                "unit": "tonnes",
                "axis": "Yield in tonnes",
                "rows": [["Wheat", 180, 216], ["Rice", 240, 252], ["Maize", 90, 120]],
                "alt": ("Total yield by crop for the two years as bars: Wheat 180 then 216, "
                        "Rice 240 then 252, Maize 90 then 120."),
                "caption": "Total yield of each crop in 2022 and 2023.",
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The same mock's library: four categories over two years.
# --------------------------------------------------------------------------- #

LOANS = {
    "source": ("Library loans by category:\n"
               "Fiction: 1,200 in 2022, 1,500 in 2023\n"
               "Non-fiction: 800 in 2022, 1,000 in 2023\n"
               "Reference: 400 in 2022, 300 in 2023\n"
               "Digital: 600 in 2022, 1,200 in 2023"),
    "dropped": ["Fiction: 1,200 in 2022, 1,500 in 2023",
                "Non-fiction: 800 in 2022, 1,000 in 2023",
                "Reference: 400 in 2022, 300 in 2023",
                "Digital: 600 in 2022, 1,200 in 2023"],
    "passage": "Library loans by category, 2022 and 2023:",
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Category", "2022", "2023", "Change"],
                "rows": [
                    ["Fiction", "1,200", "1,500", "+300"],
                    ["Non-fiction", "800", "1,000", "+200"],
                    ["Reference", "400", "300", "−100"],
                    ["Digital", "600", "1,200", "+600"],
                ],
                "alt": ("Library loans by category in 2022 and 2023: Fiction 1,200 to 1,500; "
                        "Non-fiction 800 to 1,000; Reference 400 to 300; Digital 600 to 1,200."),
                "caption": "Loans in each category over the two years, with the change.",
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Fiction", "Non-fiction", "Reference", "Digital"],
                "series": [
                    {"name": "2022", "values": [1200, 800, 400, 600]},
                    {"name": "2023", "values": [1500, 1000, 300, 1200]},
                ],
                "unit": "loans",
                "axis": "Loans",
                "rows": [["Fiction", 1200, 1500], ["Non-fiction", 800, 1000],
                         ["Reference", 400, 300], ["Digital", 600, 1200]],
                "alt": ("The same two years as bars: Fiction 1,200 then 1,500; Non-fiction 800 "
                        "then 1,000; Reference 400 then 300; Digital 600 then 1,200."),
                "caption": "Loans in each category, 2022 against 2023.",
            },
        },
    ],
}

# --------------------------------------------------------------------------- #
# The Kozhikode mock's production line: three machines and a rework rule.
# --------------------------------------------------------------------------- #

MACHINES = {
    "source": ("Production line data:\n"
               "Machine A: 400 units/day, defect rate 2%\n"
               "Machine B: 600 units/day, defect rate 3%\n"
               "Machine C: 500 units/day, defect rate 4%\n"
               "Rework recovers 50% of defective units; the rest are scrapped. "
               "Rework cost is ₹20 per recovered unit."),
    "dropped": ["Machine A: 400 units/day, defect rate 2%",
                "Machine B: 600 units/day, defect rate 3%",
                "Machine C: 500 units/day, defect rate 4%"],
    "passage": ("Production line data:\n"
                "Rework recovers 50% of defective units; the rest are scrapped. "
                "Rework cost is ₹20 per recovered unit."),
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Machine", "Units a day", "Defect rate", "Defective a day"],
                "rows": [
                    ["A", 400, "2%", 8],
                    ["B", 600, "3%", 18],
                    ["C", 500, "4%", 20],
                    ["Total", 1500, "—", 46],
                ],
                "alt": ("Three machines and their daily output: A 400 units a day at a 2% "
                        "defect rate, B 600 at 3%, C 500 at 4%, giving 46 defective units a "
                        "day in all."),
                "caption": ("Output and defect rate for each machine, with the defective units "
                            "that follow. Defective units are the output times the rate; rework "
                            "recovers half of them at ₹20 each and the rest are scrapped."),
            },
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["A", "B", "C"],
                "series": [{"name": "Units a day", "values": [400, 600, 500]}],
                "unit": "units",
                "axis": "Units a day",
                "rows": [["A", 400], ["B", 600], ["C", 500]],
                "alt": "Units produced a day by machine: A 400, B 600, C 500.",
                "caption": "Daily output of the three machines.",
            },
        },
    ],
}


# --------------------------------------------------------------------------- #
# JIPMAT pattern mock 02: four caselets. Their tables were authored with the
# mock, not read off a pipe grid, and each has a second cut of its own counts --
# the chart half of what a paper sets. The tables are declared here rather than
# left to the pipeline because the pipeline cannot see them: their passage is
# prose, so `extract.py` calls the caselet "prose, not a grid" and skips it.
# Declared, they are checked like every other exhibit here -- nothing drawn that
# the caselet does not state, and nothing drawn twice.
# --------------------------------------------------------------------------- #

# Solar net metering in four colonies: generation against use.
SOLAR = {
    "source": "Colony | Installed Capacity (kW) | Solar Generation (kWh) | Household Use (kWh) | Feed-in Tariff (₹/kWh)\nAlpha | 50 | 6,000 | 4,500 | ₹4.50\nBeta | 80 | 9,600 | 7,200 | ₹4.00\nGamma | 100 | 11,500 | 12,500 | ₹4.20\nDelta | 60 | 7,800 | 5,400 | ₹4.80",
    "dropped": [],
    # The passage is the paper's own and states the rules, not the data, so it
    # is left exactly as it is.
    "passage": None,
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Colony", "Installed Capacity (kW)", "Solar Generation (kWh)", "Household Use (kWh)", "Feed-in Tariff (₹/kWh)"],
                "rows": [
                    ["Alpha", "50", "6,000", "4,500", "₹4.50"],
                    ["Beta", "80", "9,600", "7,200", "₹4.00"],
                    ["Gamma", "100", "11,500", "12,500", "₹4.20"],
                    ["Delta", "60", "7,800", "5,400", "₹4.80"]
                ],
                "alt": "A table of 4 rows over the columns: Colony, Installed Capacity (kW), Solar Generation (kWh), Household Use (kWh), Feed-in Tariff (₹/kWh). Every number in it is the one the question paper prints.",
                "caption": "Study the table regarding monthly solar power generation, consumption, and net metering in four residential colonies and answer the questions."
            }
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Alpha", "Beta", "Gamma", "Delta"],
                "series": [
                    {
                        "name": "Generated",
                        "values": [6000, 9600, 11500, 7800]
                    },
                    {
                        "name": "Used",
                        "values": [4500, 7200, 12500, 5400]
                    }
                ],
                "unit": "kWh",
                "axis": "kWh a month",
                "rows": [
                    ["Alpha", 6000, 4500],
                    ["Beta", 9600, 7200],
                    ["Gamma", 11500, 12500],
                    ["Delta", 7800, 5400]
                ],
                "alt": "Generation against household use, by colony, as bars: Alpha 6,000 and 4,500; Beta 9,600 and 7,200; Gamma 11,500 and 12,500; Delta 7,800 and 5,400.",
                "caption": "Monthly solar generation against household use, colony by colony."
            }
        }
    ]
}
# Four metro lines, a day's ridership.
METRO = {
    "source": "Metro Line | Daily Ridership (Thousands) | Average Fare (₹) | Daily Operating Cost (₹ Lakhs) | Peak Hour Ridership Share (%)\nBlue | 400 | ₹30 | ₹90 | 65%\nRed | 300 | ₹25 | ₹60 | 60%\nYellow | 500 | ₹35 | ₹120 | 70%\nGreen | 200 | ₹20 | ₹35 | 50%",
    "dropped": [],
    # The passage is the paper's own and states the rules, not the data, so it
    # is left exactly as it is.
    "passage": None,
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Metro Line", "Daily Ridership (Thousands)", "Average Fare (₹)", "Daily Operating Cost (₹ Lakhs)", "Peak Hour Ridership Share (%)"],
                "rows": [
                    ["Blue", "400", "₹30", "₹90", "65%"],
                    ["Red", "300", "₹25", "₹60", "60%"],
                    ["Yellow", "500", "₹35", "₹120", "70%"],
                    ["Green", "200", "₹20", "₹35", "50%"]
                ],
                "alt": "A table of 4 rows over the columns: Metro Line, Daily Ridership (Thousands), Average Fare (₹), Daily Operating Cost (₹ Lakhs), Peak Hour Ridership Share (%). Every number in it is the one the question paper prints.",
                "caption": "The table below displays daily operations data for four rapid transit metro lines. Answer the questions that follow."
            }
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["Blue", "Red", "Yellow", "Green"],
                "series": [
                    {
                        "name": "Daily ridership",
                        "values": [400, 300, 500, 200]
                    }
                ],
                "unit": "thousands",
                "axis": "Ridership, thousands a day",
                "rows": [
                    ["Blue", 400],
                    ["Red", 300],
                    ["Yellow", 500],
                    ["Green", 200]
                ],
                "alt": "Daily ridership by line: Blue 400 thousand, Red 300, Yellow 500, Green 200.",
                "caption": "Daily ridership on each line, in thousands."
            }
        }
    ]
}
# Four hospitals, a month of admissions.
HOSPITALS = {
    "source": "Hospital | Total Operational Beds | Monthly Inpatients Admitted | Average Length of Stay (Days) | Monthly Operational Cost (₹ Lakhs)\nCityCare | 300 | 1,200 | 6.0 | ₹180\nMetroMed | 400 | 1,500 | 7.2 | ₹240\nApexLife | 250 | 1,100 | 5.0 | ₹150\nPulseGen | 350 | 1,400 | 6.5 | ₹210",
    "dropped": [],
    # The passage is the paper's own and states the rules, not the data, so it
    # is left exactly as it is.
    "passage": None,
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Hospital", "Total Operational Beds", "Monthly Inpatients Admitted", "Average Length of Stay (Days)", "Monthly Operational Cost (₹ Lakhs)"],
                "rows": [
                    ["CityCare", "300", "1,200", "6.0", "₹180"],
                    ["MetroMed", "400", "1,500", "7.2", "₹240"],
                    ["ApexLife", "250", "1,100", "5.0", "₹150"],
                    ["PulseGen", "350", "1,400", "6.5", "₹210"]
                ],
                "alt": "A table of 4 rows over the columns: Hospital, Total Operational Beds, Monthly Inpatients Admitted, Average Length of Stay (Days), Monthly Operational Cost (₹ Lakhs). Every number in it is the one the question paper prints.",
                "caption": "The table presents monthly inpatient clinical metrics for four multispecialty hospitals in a metro region. Answer the questions that follow."
            }
        },
        {
            "kind": "bar-chart",
            "spec": {
                "categories": ["CityCare", "MetroMed", "ApexLife", "PulseGen"],
                "series": [
                    {
                        "name": "Inpatients a month",
                        "values": [1200, 1500, 1100, 1400]
                    }
                ],
                "unit": "inpatients",
                "axis": "Inpatients a month",
                "rows": [
                    ["CityCare", 1200],
                    ["MetroMed", 1500],
                    ["ApexLife", 1100],
                    ["PulseGen", 1400]
                ],
                "alt": "Inpatients admitted in the month, by hospital: CityCare 1,200, MetroMed 1,500, ApexLife 1,100, PulseGen 1,400.",
                "caption": "Inpatients admitted in the month, hospital by hospital."
            }
        }
    ]
}
# Four telecom circles, subscribers as a share of the whole.
TELECOM = {
    "source": "Circle | Active Subscribers (Millions) | Prepaid Share (%) | Monthly Postpaid ARPU (₹) | Monthly Prepaid ARPU (₹)\nNorth | 40 | 80% | ₹450 | ₹180\nWest | 50 | 70% | ₹500 | ₹200\nSouth | 60 | 75% | ₹480 | ₹190\nEast | 30 | 85% | ₹420 | ₹160",
    "dropped": [],
    # The passage is the paper's own and states the rules, not the data, so it
    # is left exactly as it is.
    "passage": None,
    "figures": [
        {
            "kind": "data-table",
            "spec": {
                "columns": ["Circle", "Active Subscribers (Millions)", "Prepaid Share (%)", "Monthly Postpaid ARPU (₹)", "Monthly Prepaid ARPU (₹)"],
                "rows": [
                    ["North", "40", "80%", "₹450", "₹180"],
                    ["West", "50", "70%", "₹500", "₹200"],
                    ["South", "60", "75%", "₹480", "₹190"],
                    ["East", "30", "85%", "₹420", "₹160"]
                ],
                "alt": "A table of 4 rows over the columns: Circle, Active Subscribers (Millions), Prepaid Share (%), Monthly Postpaid ARPU (₹), Monthly Prepaid ARPU (₹). Every number in it is the one the question paper prints.",
                "caption": "Study the regional telecom subscriber and revenue performance data and answer the questions."
            }
        },
        {
            "kind": "pie-chart",
            "spec": {
                "unit": "value",
                "total": 180,
                "sectors": [
                    {
                        "label": "North",
                        "value": 40
                    },
                    {
                        "label": "West",
                        "value": 50
                    },
                    {
                        "label": "South",
                        "value": 60
                    },
                    {
                        "label": "East",
                        "value": 30
                    }
                ],
                "alt": "The same 180 million subscribers as shares of the total: North 40 million, West 50 million, South 60 million, East 30 million.",
                "caption": "Active subscribers by circle, in millions."
            }
        }
    ]
}

# --------------------------------------------------------------------------- #
# Two caselets whose data is a run of parameters, not a grid: the supply chain
# and the marketing funnel. They were left as prose because a one-column table
# of them would be a list of labels pretending to be a grid -- which is what
# `NOT_A_TABLE` said, and it was right. What those caselets actually are is a
# FLOW, and a flow is what a paper draws: impressions down through clicks and
# orders to net revenue; a lead time and a demand down to a reorder point.
#
# A rate step's quantity is computed by the renderer from the step above it, in
# the same order a candidate works it out, so the drawing cannot disagree with
# the arithmetic of the key.
# --------------------------------------------------------------------------- #

SUPPLY_CHAIN = {
    "source": ("Supply chain for a product:\n"
               "Supplier lead time: 10 days\nDaily demand: 200 units\n"
               "Safety stock: 500 units\nOrder quantity: 3,000 units\n"
               "Holding cost: \u20b92 per unit per day\n"
               "Stockout cost: \u20b950 per unit short"),
    "dropped": [],
    "passage": None,   # the paper states the parameters; they are not the exhibit
    "figures": [
        {
            "kind": "flow-steps",
            "spec": {
                "steps": [
                    {"label": "Daily demand", "value": 200, "unit": "units"},
                    {"label": "Lead time", "value": 10, "unit": "days"},
                    {"label": "Demand over the lead time", "rate": 10, "unit": "units"},
                    {"label": "Safety stock", "value": 500, "unit": "units"},
                ],
                "alt": ("The supply chain's figures in the order they are used: demand 200 units "
                        "a day over a 10-day lead time, and a safety stock of 500 units, which "
                        "together set the reorder point."),
                "caption": ("What the paper states, laid out in the order it is used. The reorder "
                            "point is the demand over the lead time plus the safety stock; the "
                            "order quantity of 3,000 units is held half at a time on average."),
            },
        },
    ],
}

FUNNEL = {
    "source": ("Marketing funnel for a campaign:\nImpressions: 1,000,000\n"
               "Click-through rate: 2%\nConversion rate from clicks: 5%\n"
               "Average order value: \u20b91,200\nReturn rate: 10%\n"
               "Cost per click: \u20b910"),
    "dropped": [],
    "passage": None,
    "figures": [
        {
            "kind": "flow-steps",
            "spec": {
                "steps": [
                    {"label": "Impressions", "value": 1000000},
                    {"label": "Clicks", "rate": 0.02},
                    {"label": "Orders", "rate": 0.05},
                    {"label": "Net revenue", "rate": 0.9, "unit": "\u20b9"},
                ],
                "alt": ("The campaign funnel: 1,000,000 impressions at a 2% click rate give the "
                        "clicks; 5% of those click through to an order; at \u20b91,200 an order "
                        "with a 10% return rate, the net revenue follows."),
                "caption": ("The funnel the caselet describes, each stage worked out from the one "
                            "above it: impressions \u2192 clicks at 2% \u2192 orders at 5% of "
                            "clicks \u2192 net revenue at \u20b91,200 an order less the 10% "
                            "returned. Ad cost is the clicks at \u20b910 each."),
            },
        },
    ],
}


# --------------------------------------------------------------------------- #
# The caselets, by the id their questions share.
# --------------------------------------------------------------------------- #

CASELETS = {
    "di-jip-1": MARKS,
    "di-jip-2": CROPS,
    "di-jip-3": FARES,
    "di-jipd-1": LOANS,
    "di-koz-3": MACHINES,
    "jip2-di-1": SOLAR,
    "jip2-di-2": METRO,
    "jip2-dilr-di-1": HOSPITALS,
    "jip2-dilr-di-2": TELECOM,
    "di-dbe-3": SUPPLY_CHAIN,
    "di-koz-4": FUNNEL,
}


# --------------------------------------------------------------------------- #
# Checking them before they are written
# --------------------------------------------------------------------------- #

def _drawn_numbers(spec):
    """The figures a spec DRAWS: its cells and its series.

    Not the whole spec: `total` and `rows` are bookkeeping the renderer needs (a
    pie states its headcount so a share can be read as a count, a bar chart keeps
    its rows for a screen reader), and a total of 920 is not a figure on the page
    unless it is also a cell. Reading the whole object would let a number slip
    in as chrome that the artist never meant to draw.
    """
    out = []

    def take(text):
        for m in re.findall(r"\d[\d,]*(?:\.\d+)?", str(text)):
            try:
                out.append(float(m.replace(",", "")))
            except ValueError:
                pass

    for row in (spec.get("rows") or []):
        # The row label is a name, not a figure; the cells after it are data.
        for cell in row[1:]:
            take(cell)
    for s in (spec.get("sectors") or []):
        take(s.get("value"))
    for s in (spec.get("series") or []):
        for v in (s.get("values") or []):
            take(v)
    return out


def _derivable(want, stated):
    """Is `want` a figure the caselet states, or one arithmetic makes of them?"""
    if want in stated:
        return True
    for a, b in itertools.combinations_with_replacement(stated, 2):
        if a + b == want or abs(a - b) == want or a * b == want:
            return True
        if b and a / b == want:
            return True
    # A row total over three figures, and the like.
    for a, b, c in itertools.combinations_with_replacement(stated, 3):
        if a + b + c == want:
            return True
    return False


def check():
    """Problems with the exhibits as written, in words. Empty is good."""
    bad = []
    for head, case in sorted(CASELETS.items()):
        # What the caselet states: its source, plus anything the surviving
        # passage still says ("the cost is ₹25 a passenger").
        text = case["source"] + "\n" + (case.get("passage") or "")
        stated = {float(n.replace(",", ""))
                  for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
        figs = case["figures"]
        # A caselet is owed the two cuts a paper sets -- UNLESS its data is a
        # flow. A flow has one reading: impressions down to revenue. There is no
        # second cut to take, and a second exhibit would draw the same thing
        # twice.
        is_flow = all(f["kind"] == "flow-steps" for f in figs)
        if is_flow and len(figs) != 1:
            bad.append(f"{head}: a flow has one reading, but {len(figs)} exhibits "
                       f"are set for it")
        elif not is_flow and len(figs) < 2:
            bad.append(f"{head}: one exhibit is a table, not the two cuts a paper sets")
        # The data leaves the passage ONLY for the lines recorded as dropped: a
        # caselet that draws its table and also prints its rows is one exhibit
        # too many, and all but one of them is never read.
        for line in case.get("dropped") or []:
            if line in case["passage"]:
                bad.append(f"{head}: the passage still prints a line of data the "
                           f"exhibit draws: {line}")
        # When this module rewrites a passage it must account for every data line
        # it took out. When it leaves the passage alone (`passage` is None) there
        # is nothing to account for: the paper's prose never carried the grid.
        if case.get("passage") is not None and not case.get("dropped"):
            bad.append(f"{head}: no line is recorded as dropped, so the caselet "
                       f"would print its data twice")
        cuts = []
        for f in figs:
            kind, spec = f["kind"], f["spec"]
            if kind not in ("data-table", "pie-chart", "bar-chart", "flow-steps"):
                bad.append(f"{head}: {kind} is not a data exhibit")
            if not spec.get("alt"):
                bad.append(f"{head}: the {kind} has no description for a screen reader")
            if not spec.get("caption"):
                bad.append(f"{head}: the {kind} has no caption")
            if kind == "pie-chart":
                total = sum(s["value"] for s in spec["sectors"])
                if total != spec.get("total"):
                    bad.append(f"{head}: the pie sums to {total}, not its stated "
                               f"{spec.get('total')}")
                cuts.append(tuple(sorted(s["label"] for s in spec["sectors"])))
            elif kind == "bar-chart":
                cats = spec.get("categories") or []
                for s in spec.get("series") or []:
                    if len(s.get("values") or []) != len(cats):
                        bad.append(f"{head}: the series {s.get('name')} has "
                                   f"{len(s.get('values') or [])} values for "
                                   f"{len(cats)} categories")
                if not spec.get("rows"):
                    bad.append(f"{head}: the bars keep no rows for a screen reader")
                cuts.append(tuple(cats))
            elif kind == "flow-steps":
                steps = spec.get("steps") or []
                if len(steps) < 2:
                    bad.append(f"{head}: a flow of one step is not a flow")
                # A step must carry a figure: a value it states or a rate to
                # apply. A step with neither draws an em dash and says nothing.
                for k, st in enumerate(steps):
                    if st.get("value") is None and st.get("rate") is None:
                        bad.append(f"{head}: flow step {k + 1} carries no figure")
                # A rate step applies to the step above it, so the first step
                # cannot be one.
                if steps and steps[0].get("value") is None:
                    bad.append(f"{head}: the flow starts on a rate, which has "
                               f"nothing to apply to")
                cuts.append(tuple(st.get("label") for st in steps))
            else:
                cuts.append(tuple(spec.get("columns") or []))
                if any(len(r) != len(spec["columns"]) for r in spec["rows"]):
                    bad.append(f"{head}: the table is not rectangular")
            for n in _drawn_numbers(spec):
                if not _derivable(n, stated):
                    bad.append(f"{head}: the {kind} draws {n:g}, which the caselet does "
                               f"not state and cannot derive")
        if len(set(cuts)) != len(cuts):
            bad.append(f"{head}: two exhibits take the same cut of the same data")
    return bad


def _bank():
    raw = DATA.read_text(encoding="utf-8")
    return json.loads(raw[len(PREFIX): raw.rindex("}") + 1])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    bad = check()
    if bad:
        print("Refusing to write: the exhibits as written do not hold up.", file=sys.stderr)
        for b in bad:
            print(f"  {b}", file=sys.stderr)
        return 1

    data = _bank()
    bank = data["bank"]
    changed = 0
    for head, case in CASELETS.items():
        qids = sorted(q for q in bank if q.startswith(head + "-"))
        if not qids:
            print(f"Refusing to write: {head} carries no questions.", file=sys.stderr)
            return 1
        figs = [dict(f, origin=ORIGIN) for f in case["figures"]]
        payload = figs if len(figs) > 1 else figs[0]
        for qid in qids:
            item = bank[qid]
            if item.get("figures") != payload:
                item["figures"] = payload
                changed += 1
            if item.get("passage") != case["passage"]:
                item["passage"] = case["passage"]
                changed += 1

    if args.check:
        if changed:
            print(f"{changed} question(s) are not set with their exhibit "
                  f"-> run python3 tools/di_tables/exhibits.py", file=sys.stderr)
            return 1
        n = sum(1 for q in bank.values()
                if any(isinstance(f, dict) and f.get("origin") == ORIGIN
                       for f in (q.get("figures") if isinstance(q.get("figures"), list)
                                 else [q.get("figures")] if q.get("figures") else [])))
        print(f"caselet exhibits up to date: {n} question(s) set with "
              f"{sum(len(c['figures']) for c in CASELETS.values())} drawn exhibit(s) "
              f"across {len(CASELETS)} caselet(s)")
        return 0

    if not changed:
        print("caselet exhibits already in place; nothing written")
        return 0
    DATA.write_text(PREFIX + json.dumps(data, ensure_ascii=False, indent=2) + ";\n",
                    encoding="utf-8")
    print(f"wrote {changed} change(s) into {DATA.name}: {len(CASELETS)} caselet(s) "
          f"across {sum(len(c['figures']) for c in CASELETS.values())} exhibit(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
