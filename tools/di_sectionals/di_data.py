"""Data for the six DI sectional sets.

Every figure below is the *source* of truth for its set: the questions in
`di_questions.py` read these dicts and compute their answers from them. Nothing
is keyed by hand, so a key cannot drift from the data it claims to interpret.

The shapes follow the two libraries the sets are built from:

  IMS `03__MATHS__MAINS_MIXED_DI__OFFLINE_CLASS-6`
      chart pairs (bar+pie, pie+line, bar+line, radar+pie), a total fixed in the
      stem, and the perturbation item ("if X rose by 58 1/3% ...").
  IMS `Advanced DI 1` / `DI 5`
      two-chart sets where one chart gives a percentage distribution and the
      other a total, count-of-X items across a panel, "at most / minimum"
      bound items, and a "Cannot be determined" that is a real answer.

Per the student's spec each SET is two data sets: the first carries all six
short-answer items, the second all six multiple-choice items. The data sets
themselves are numbered 1-12 across the six papers.

Two authors write the two halves of a set, so the second half may not reuse the
first half's numbers: a candidate who could carry an SA result into the MCQ half
would be answering a question nobody asked.
"""

# ---------------------------------------------------------------------------
# SET 01 - SA: Institute applications.  Chart pair: bar (applications) + table
# (selection rate).  Pattern: stack the two charts, excluding-a-group average,
# a derived ratio between two computed totals.
# ---------------------------------------------------------------------------
S01_SA = {
    "programmes": ["BM", "HRM", "Finance", "Analytics", "Marketing"],
    # Applications received, by campus row.
    "applications": {
        "Indore":  [4200, 2600, 1800, 2400, 3000],
        "Rohtak":  [3900, 3200, 1500, 3100, 1800],
        "Mumbai":  [3000, 1800, 1200, 4200, 1400],
        "Kozhikode": [3600, 2000, 2600, 1900, 3600],
    },
    # Percentage of an institute's applicants to that programme who were
    # shortlisted for interview. Same shape as the chart above.
    "shortlist_pct": {
        "Indore":  [15, 12, 20, 10, 18],
        "Rohtak":  [10, 15, 25, 12, 20],
        "Mumbai":  [12, 18, 25, 8, 22],
        "Kozhikode": [14, 10, 18, 15, 16],
    },
    # Interview-to-offer conversion, a single rate per campus for its whole
    # intake; deliberately one number, so a student must find the right base.
    "offer_from_interview_pct": {"Indore": 20, "Rohtak": 25, "Mumbai": 30, "Kozhikode": 22},
}

# ---------------------------------------------------------------------------
# SET 01 - MCQ: railway zone punctuality.  Chart pair: multi-line (trains run,
# on time) + table of composition.  Pattern: a defined ratio used as a
# denominator, restricted-base percentages, how many zones cross a threshold,
# and a conditional perturbation with fraction-friendly rates.
# ---------------------------------------------------------------------------
S01_MCQ = {
    "zones": ["NR", "WR", "SR", "CR", "ER", "NFR"],
    "trains_run":     [900, 750, 1200, 1050, 600, 450],
    "trains_on_time": [702, 600, 900, 819, 456, 333],
    # Of the trains that ran late, the percentage that ran late by more than
    # an hour.  Used for the "how many zones" item.
    "late_beyond_hour_pct": [18, 25, 15, 30, 22, 20],
    # Passengers carried per zone, in lakh, for the perturbation item.
    "passengers_lakh": [62.5, 40.0, 90.0, 75.0, 28.0, 16.0],
}

# ---------------------------------------------------------------------------
# SET 02 - SA: generation capacity.  Chart pair: bar (capacity) + table
# (plant load factor).  Pattern: convert capacity through a rate, then compare
# installed against actual in the same units, and a "more than" comparison
# across two sources.
# ---------------------------------------------------------------------------
S02_SA = {
    "sources": ["Coal", "Gas", "Nuclear", "Hydro", "Solar", "Wind"],
    # Installed capacity, in MW.
    "capacity_mw": [24000, 9000, 6000, 12000, 18000, 15000],
    # Plant load factor: percentage of the installed capacity actually
    # generated over the year.
    "plf_pct": [65, 40, 75, 45, 20, 25],
    # Units consumed internally, as a percentage of the energy generated,
    # before anything reaches the grid.
    "aux_consumption_pct": [8, 5, 10, 1, 1, 1],
}

# ---------------------------------------------------------------------------
# SET 02 - MCQ: retail chain.  Chart pair: bar (revenue by format) + table
# (count of stores and area).  Pattern: per-store and per-square-foot derived
# rates, ranking by a ratio rather than a total, and a conditional closing of
# stores that changes the base.
# ---------------------------------------------------------------------------
S02_MCQ = {
    "formats": ["Hyper", "Super", "Express", "Value", "Online"],
    "revenue_cr": [1560, 980, 720, 1340, 1950],
    "stores": [24, 35, 160, 67, 0],
    "area_sqft": [24 * 45000, 35 * 12000, 160 * 2500, 67 * 8000, 0],
    # Storage capacity per store, tonnes, same order.
    "stock_tonnes": [900, 240, 40, 110, 0],
}

# ---------------------------------------------------------------------------
# SET 03 - SA: hospital.  Chart pair: pie (patients by department out of a
# stated total) + table (bed days).  Pattern: percentage round-tripping,
# derived per-patient length of stay, and occupancy from a stated bed count.
# ---------------------------------------------------------------------------
S03_SA = {
    "total_patients": 48000,
    "departments": ["Cardiology", "Orthopaedics", "Oncology", "Paediatrics", "Neurology"],
    # Percentage share of the 48000 patients.
    "share_pct": [25, 20, 15, 30, 10],
    # Bed days consumed by each department over the year.
    "bed_days": [65700, 38400, 50400, 43200, 36000],
    # Beds sanctioned per department. A year is taken as 365 days.
    "beds": [200, 120, 150, 140, 100],
}

# ---------------------------------------------------------------------------
# SET 03 - MCQ: monsoon.  Chart pair: dual-line (rainfall, reservoir) +
# table (reservoir capacity).  Pattern: departures from a long-run normal,
# a defined fullness index, and a count of districts in a band.
# ---------------------------------------------------------------------------
S03_MCQ = {
    "states": ["Kerala", "Karnataka", "Maharashtra", "Gujarat", "Odisha", "Assam"],
    # Rainfall in mm this season, and the long-period average for the same
    # state, so the departure can be computed rather than guessed.
    "rainfall_mm": [2380, 1140, 1620, 760, 1458, 2100],
    "normal_mm": [2800, 1000, 1800, 800, 1350, 2100],
    # Reservoir storage as a percentage of that state's total capacity.
    "storage_pct": [78, 62, 85, 40, 55, 90],
    "capacity_bcm": [12.4, 18.6, 24.0, 10.5, 8.0, 6.5],
}

# ---------------------------------------------------------------------------
# SET 04 - SA: agriculture.  Chart pair: bar (land under crop, by state) +
# table (yield per hectare).  Pattern: land x yield to get tonnes, then
# per-hectare and per-capita-style derived rates and a share of a total.
# ---------------------------------------------------------------------------
S04_SA = {
    "states": ["Punjab", "Haryana", "UP", "MP", "Bihar"],
    # Thousand hectares under each crop, by state (crop row, state column).
    "area_kha": {
        #          Punjab Haryana UP    MP    Bihar
        "Wheat":  [4200, 2600, 9600, 7400, 5300],
        "Rice":   [2600, 1600, 5800, 4200, 4800],
        "Pulses": [1800, 900, 3200, 5400, 2100],
    },
    # Yield in tonnes per hectare, per crop, per state. Crop rows.
    "crops": ["Wheat", "Rice", "Pulses"],
    "yield_tpha": {
        #            Punjab Haryana UP    MP    Bihar
        "Wheat":  [5.2, 4.8, 3.4, 2.6, 2.8],
        "Rice":   [4.0, 3.2, 2.6, 2.2, 2.4],
        "Pulses": [1.1, 0.9, 1.0, 0.8, 1.2],
    },
    # Procurement: percentage of each state's wheat output bought by the
    # agency that sets the support price.
    "procurement_pct": [85, 75, 40, 30, 20],
}

# ---------------------------------------------------------------------------
# SET 04 - MCQ: telecom circles.  Chart pair: bar (subscribers) + table
# (ARPU = average revenue per user per month).  Pattern: revenue as a product
# of two given columns, a ratio between two revenues, and a drop in the base.
# ---------------------------------------------------------------------------
S04_MCQ = {
    "circles": ["UP-E", "Maharashtra", "Gujarat", "TN", "Karnataka", "Delhi"],
    # Subscribers, in lakh.
    "subs_lakh": [500, 400, 250, 300, 350, 200],
    # Average revenue per user, in rupees per month.
    "arpu": [128, 145, 152, 138, 150, 175],
    # Percentage of subscribers on the postpaid plan, for the mix item.
    "postpaid_pct": [6, 9, 10, 8, 12, 15],
    # Data users per 100 subscribers, for the second derived rate.
    "data_per_100": [54, 61, 58, 63, 66, 72],
}

# ---------------------------------------------------------------------------
# SET 05 - SA: port cargo.  Chart pair: bar (cargo volume) + table (revenue
# per tonne by category).  Pattern: value = volume x rate, then the derived
# per-tonne average and a share across categories.
# ---------------------------------------------------------------------------
S05_SA = {
    "ports": ["Kandla", "Mundra", "JNPT", "Chennai", "Vizag", "Paradip"],
    # Cargo, thousand tonnes, by category row.
    "categories": ["Coal", "Container", "Fertiliser", "Iron ore"],
    "volume_kt": {
        #          Kandla Mundra  JNPT  Chennai Vizag Paradip
        "Coal":     [22000, 18000, 6000, 8000, 14000, 26000],
        "Container":[9000, 21000, 28000, 12000, 4000, 3000],
        "Fertiliser":[6000, 3000, 2000, 5000, 3000, 4000],
        "Iron ore": [4000, 2000, 1000, 3000, 9000, 5000],
    },
    # Revenue, rupees per tonne, by category.
    "rate_per_tonne": {"Coal": 850, "Container": 6200, "Fertiliser": 2400, "Iron ore": 1300},
}

# ---------------------------------------------------------------------------
# SET 05 - MCQ: vehicles.  Chart pair: dual-pie (production mix + fuel mix)
# with a stated total, plus a table of average price.  Pattern: percentage of
# a stated total, cross-pie derived quantity, and a conditional mix shift.
# ---------------------------------------------------------------------------
S05_MCQ = {
    "total_units": 240000,
    "types": ["Hatchback", "Sedan", "SUV", "MUV", "Commercial"],
    "production_pct": [34, 26, 18, 12, 10],
    "fuels": ["Petrol", "Diesel", "CNG", "Electric", "Hybrid"],
    "fuel_pct": [42, 30, 14, 8, 6],
    # Average price, lakh rupees, by vehicle type.
    "price_lakh": {"Hatchback": 6.5, "Sedan": 11.0, "SUV": 17.5, "MUV": 12.0, "Commercial": 9.0},
}

# ---------------------------------------------------------------------------
# SET 06 - SA: university placements.  Chart pair: bar (placing by discipline)
# + table (offers per student).  Pattern: double counting avoided via a
# distinct base, a derived ratio of two computed totals, and a minimum bound.
# ---------------------------------------------------------------------------
S06_SA = {
    "disciplines": ["Engineering", "Management", "Science", "Commerce", "Design"],
    "graduates": [1200, 600, 900, 1100, 200],
    # Percentage of graduates who appeared for placements.
    "appeared_pct": [80, 90, 60, 50, 85],
    # Percentage of those who appeared who got placed.
    "placed_of_appeared_pct": [85, 92, 72, 65, 90],
    # Offers per placed student, one decimal.
    "offers_per_placed": [1.25, 1.75, 1.5, 2.0, 2.0],
    # Highest package, lakh per annum, by discipline, for the derived spread.
    "highest_lpa": [46.0, 32.0, 18.0, 12.0, 24.0],
    "median_lpa": [12.0, 16.5, 6.5, 4.5, 8.0],
}

# ---------------------------------------------------------------------------
# SET 06 - MCQ: municipal waste.  Chart pair: bar (waste generated) + table
# (segregation and processing rates).  Pattern: multi-stage percentage
# cascade, a ratio of two processed totals, and how many cities clear a bar.
# ---------------------------------------------------------------------------
S06_MCQ = {
    "cities": ["A", "B", "C", "D", "E", "F"],
    # Tonnes per day generated.
    "waste_tpd": [4200, 3100, 2600, 5400, 1800, 900],
    # Percentage of the generated waste that is segregated at source.
    "segregated_pct": [55, 72, 48, 64, 80, 35],
    # Percentage of the *segregated* waste that is processed; the rest goes to
    # landfill.
    "processed_of_segregated_pct": [60, 80, 50, 75, 90, 40],
}
