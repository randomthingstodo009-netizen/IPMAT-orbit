"""The caselets: one printed table each, and the prose that introduces it.

Every table below is synthetic. The *shape* of each one is taken from a source in
Drive, and the comment on each caselet names which:

    PYQ 2026      the nutrition caselet: a grid with a requirement row printed
                  underneath it, and questions that turn on meeting a threshold
                  rather than on reading a cell.
    ADV DI 1      country panels, bubble-chart companies, publication-by-genre
                  distributions, cricket days split by format and by venue.
    MAINS DI      port tonnage against rate per tonne, retail revenue against
                  store count, capacity through a load factor.

A caselet never carries a question of its own. The block builder asks it for six
distinct devices, and a device that this table cannot support (a tie, a zero
base) raises Unsupported and is passed over.
"""

from di_model import Table

# Each entry: a label, the table, and the prose that introduces it. `refs` is a
# requirement row, present only where the caselet is a threshold caselet.
CASELETS = []


def C(key, table, intro, source):
    CASELETS.append({
        'key': key,
        'table': table,
        'intro': intro,
        'source': source,
    })


def T(rowhead, cols, rows, refs=None, plural=None, cols_word=None, units=None,
      noun=None, costable=False, weight_col=None):
    return Table(rowhead, cols, rows, refs=refs, rowhead_plural=plural,
                 cols_word=cols_word, units=units, noun=noun, costable=costable,
                 weight_col=weight_col)


# ---------------------------------------------------------------------------
# THRESHOLD CASELETS -- a requirement row under the grid
# Source: PYQ 2026 Q41-45, the nutrition caselet. This is the shape the paper
# actually examines and the one the old shelf never built.
# ---------------------------------------------------------------------------

C('nutrition',
  T('Food item', ['Calcium', 'Iron', 'Protein', 'Fibre'],
    [('Milk', [300, 0, 8, 0]),
     ('Spinach', [90, 6, 3, 4]),
     ('Almonds', [210, 4, 6, 9]),
     ('Oats', [120, 3, 5, 10]),
     ('Rice', [50, 1, 4, 2])],
    refs=[('Required', [1100, 15, 40, 30])],
    plural='food items', cols_word='nutrients', noun='serving',
    units=['mg', 'mg', 'g', 'g'], weight_col='Calcium'),
  'A nutritionist is planning a day of meals from five food items. The daily '
  'requirement of each nutrient is printed in the last row, and each serving of a '
  'food item supplies the amounts in its row. Servings are always whole numbers.',
  'PYQ 2026'),

C('feed',
  T('Feed', ['Protein', 'Fat', 'Fibre', 'Moisture'],
    [('Maize', [9, 4, 2, 12]),
     ('Soyameal', [44, 2, 6, 10]),
     ('Groundnut', [28, 40, 11, 6]),
     ('Wheatbran', [16, 4, 11, 9]),
     ('Fishmeal', [60, 9, 1, 8])],
    refs=[('Required', [180, 120, 60, 400])],
    plural='feed ingredients', cols_word='nutrients', noun='kg',
    units=['g', 'g', 'g', 'g'], weight_col='Protein'),
  'A feed mill blends five ingredients. The mill publishes the nutrient content '
  'of one kilogram of each ingredient, and the mixing standard states the minimum '
  'each batch of the blend must deliver.',
  'PYQ 2026'),

C('alloy',
  T('Alloy', ['Carbon', 'Manganese', 'Nickel', 'Chromium'],
    [('A1', [12, 4, 2, 18]),
     ('A2', [8, 6, 10, 12]),
     ('A3', [20, 2, 4, 24]),
     ('A4', [16, 8, 6, 14]),
     ('A5', [6, 10, 14, 8])],
    refs=[('Required', [90, 30, 40, 100])],
    plural='alloys', cols_word='elements', units=['pts', 'pts', 'pts', 'pts'], weight_col='Carbon'),
  'A foundry holds five alloys. Each alloy contributes the number of points in '
  'its row to the composition of a melt, and the specification lays down how many '
  'points the finished melt must reach in each element.',
  'PYQ 2026'),

C('fertiliser',
  T('Fertiliser', ['Nitrogen', 'Phosphorus', 'Potassium', 'Sulphur'],
    [('Urea', [46, 0, 0, 1]),
     ('DAP', [18, 46, 0, 2]),
     ('MOP', [0, 0, 60, 1]),
     ('SSP', [0, 16, 0, 11]),
     ('NPK', [20, 20, 20, 5])],
    refs=[('Required', [240, 120, 90, 40])],
    plural='fertilisers', cols_word='nutrients', noun='bag',
    units=['kg', 'kg', 'kg', 'kg'], weight_col='Nitrogen'),
  'A farm officer has five fertilisers. Each bag states the kilograms of each '
  'nutrient it delivers, and the soil test report gives the kilograms the field '
  'must still receive in the season.',
  'PYQ 2026'),

C('diet',
  T('Meal', ['Calories', 'Protein', 'Sodium', 'Potassium'],
    [('Idli', [140, 4, 210, 90]),
     ('Dal', [180, 9, 320, 380]),
     ('Curd', [100, 6, 120, 260]),
     ('Upma', [250, 5, 400, 150]),
     ('Poha', [270, 4, 380, 120])],
    refs=[('Required', [1500, 60, 2000, 3000])],
    plural='meals', cols_word='measures', units=['kcal', 'g', 'mg', 'mg'], weight_col='Calories'),
  'A canteen prints the four measures of one plate of each of five dishes. The '
  'dietitian has fixed the daily targets a student on the mess plan must clear.',
  'PYQ 2026'),

C('irrigation',
  T('Crop', ['Water', 'Nitrogen', 'Labour', 'Seed'],
    [('Paddy', [1200, 100, 60, 40]),
     ('Wheat', [450, 120, 45, 100]),
     ('Sugarcane', [1800, 250, 120, 75]),
     ('Cotton', [700, 120, 90, 20]),
     ('Pulses', [300, 25, 30, 60])],
    refs=[('Required', [2500, 300, 300, 250])],
    plural='crops', cols_word='inputs', units=['mm', 'kg', 'days', 'kg'], weight_col='Water'),
  'A district plan lists what one hectare of each crop consumes. The district '
  'office has committed a fixed amount of each input to the season, printed below '
  'the grid, and every hectare has to be met from that commitment.',
  'PYQ 2026'),

C('drug',
  T('Drug', ['Potency', 'Solubility', 'Stability', 'Cost'],
    [('D1', [40, 12, 18, 9]),
     ('D2', [25, 30, 22, 14]),
     ('D3', [60, 8, 10, 24]),
     ('D4', [15, 44, 16, 6]),
     ('D5', [35, 20, 30, 18])],
    refs=[('Required', [200, 140, 150, 60])],
    plural='drugs', cols_word='properties', units=['units', 'units', 'months', 'Rs.'], weight_col='Potency'),
  'A pharmacy stocks five drugs. Each unit of a drug carries the potency, '
  'solubility and stability in its row, and the formulary sets the minimum a '
  'batch must reach on every one of the three.',
  'PYQ 2026'),

C('battery',
  T('Cell', ['Capacity', 'Charge', 'Weight', 'Cost'],
    [('C1', [2200, 90, 45, 320]),
     ('C2', [3000, 120, 62, 480]),
     ('C3', [1800, 60, 38, 210]),
     ('C4', [2600, 100, 55, 390]),
     ('C5', [3400, 150, 70, 560])],
    refs=[('Required', [9000, 400, 220, 1500])],
    plural='cells', cols_word='ratings', units=['mAh', 'min', 'g', 'Rs.'], weight_col='Capacity'),
  'A pack designer has five cell types. Each cell carries the figures in its row, '
  'and the pack specification states the total the finished pack has to deliver on '
  'each rating.',
  'PYQ 2026'),

C('sports-nutrition',
  T('Supplement', ['Carbs', 'Protein', 'Fat', 'Sodium'],
    [('Gel', [22, 1, 0, 40]),
     ('Bar', [40, 10, 6, 120]),
     ('Drink', [14, 2, 0, 220]),
     ('Shake', [26, 24, 3, 180]),
     ('Fruit', [18, 1, 0, 2])],
    refs=[('Required', [300, 90, 20, 1500])],
    plural='supplements', cols_word='measures', units=['g', 'g', 'g', 'mg'], weight_col='Carbs'),
  'An endurance athlete carries five supplements. Each serving supplies the '
  'measures in its row, and the race-day plan fixes what the athlete must take in '
  'over the whole event.',
  'PYQ 2026'),

# ---------------------------------------------------------------------------
# PANEL CASELETS -- a grid of entities against measures
# Source: ADV DI 1 (countries, companies), MAINS DI (ports, retail, telecom).
# ---------------------------------------------------------------------------

C('countries',
  T('Country', ['Population', 'Females', 'Literates', 'Workforce'],
    [('A', [48, 22, 31, 19]),
     ('B', [62, 31, 44, 27]),
     ('C', [35, 17, 21, 14]),
     ('D', [75, 38, 52, 33]),
     ('E', [54, 26, 38, 24]),
     ('F', [29, 15, 17, 12])],
    plural='countries', cols_word='measures', units=['mn', 'mn', 'mn', 'mn'], weight_col='Population'),
  'Six countries report four measures at the close of a census year. Every figure '
  'is in millions and is a count of people.',
  'ADV DI 1'),

C('companies',
  T('Company', ['Opening', 'Joiners', 'Resignations', 'Attrition'],
    [('Alan Sorry', [3000, 640, 410, 14]),
     ('Peptin', [2400, 380, 520, 22]),
     ('Daikun', [1800, 410, 250, 11]),
     ('Flip The Cart', [1200, 560, 300, 26]),
     ('FedUp', [900, 210, 180, 20]),
     ('Kingfudger', [600, 180, 240, 31])],
    plural='companies', cols_word='measures', units=['staff', 'staff', 'staff', 'pct'], weight_col='Opening'),
  'Six companies report their headcount at the start of a year, the number who '
  'joined during it, the number who resigned, and the attrition rate the '
  'recruitment team published for the year.',
  'ADV DI 1'),

C('publications',
  T('Publication', ['Engineering', 'Medicine', 'Management', 'Language'],
    [('A', [5200, 3200, 1900, 2400]),
     ('B', [3800, 2100, 4200, 3100]),
     ('C', [6100, 4400, 2600, 1800]),
     ('D', [2400, 5600, 3300, 2100])],
    plural='publications', cols_word='genres', noun='title',
    units=['copies', 'copies', 'copies', 'copies'], costable=True, weight_col='Engineering'),
  'Four publications report the copies they printed, broken down by genre. The '
  'distribution is the one they have used for every year, so the same shares hold '
  'whatever the print run.',
  'ADV DI 1'),

C('ports',
  T('Port', ['Tonnage', 'Rate', 'Dwell', 'Berths'],
    [('Kandla', [420, 12, 38, 14]),
     ('Mundra', [560, 9, 26, 21]),
     ('Mumbai', [180, 21, 44, 8]),
     ('Chennai', [300, 15, 31, 11]),
     ('Vizag', [240, 18, 36, 9]),
     ('Kochi', [140, 24, 29, 6])],
    plural='ports', cols_word='measures', units=['mt', 'Rs.1000', 'hrs', 'berths'], weight_col='Tonnage'),
  'Six ports report the tonnage they handled in a year, the average rate they '
  'earned per tonne, the average dwell time of a consignment and the berths in '
  'service.',
  'MAINS DI'),

C('retail',
  T('Format', ['Revenue', 'Stores', 'Floor', 'Staff'],
    [('Hypermarket', [4200, 24, 180, 1900]),
     ('Supermarket', [2600, 68, 95, 1450]),
     ('Convenience', [1400, 210, 38, 980]),
     ('Online', [3100, 0, 12, 760]),
     ('Cash and carry', [1800, 14, 140, 620])],
    plural='formats', cols_word='measures', units=['cr', 'stores', 'k sqft', 'staff'], weight_col='Stores'),
  'Five retail formats report revenue, store count, floor area and staff. The '
  'online format has no stores, which is the point of it.',
  'MAINS DI'),

C('telecom',
  T('Circle', ['Subscribers', 'ARPU', 'Towers', 'Churn'],
    [('North', [88, 148, 42, 2]),
     ('West', [74, 172, 38, 3]),
     ('South', [96, 136, 51, 2]),
     ('East', [52, 118, 28, 4]),
     ('Central', [41, 126, 21, 5])],
    plural='circles', cols_word='measures', units=['mn', 'Rs.', 'k', 'pct'], weight_col='Subscribers'),
  'Five telecom circles report subscribers, average revenue per user, the towers '
  'in service and the monthly churn rate.',
  'MAINS DI'),

C('power',
  T('Plant', ['Capacity', 'Load', 'Auxiliary', 'Outage'],
    [('P1', [1200, 78, 9, 40]),
     ('P2', [800, 84, 7, 26]),
     ('P3', [1500, 71, 11, 62]),
     ('P4', [600, 88, 6, 18]),
     ('P5', [950, 74, 8, 35])],
    plural='plants', cols_word='measures', units=['MW', 'pct', 'pct', 'days'], weight_col='Capacity'),
  'Five generating plants report installed capacity, the plant load factor they '
  'ran at, the auxiliary consumption as a share of gross generation, and the days '
  'lost to outage.',
  'MAINS DI'),

C('hospitals',
  T('Hospital', ['Patients', 'Beds', 'Doctors', 'Bed days'],
    [('H1', [8400, 220, 46, 7100]),
     ('H2', [6200, 160, 34, 5400]),
     ('H3', [9800, 300, 58, 8800]),
     ('H4', [4100, 110, 22, 3600]),
     ('H5', [7300, 190, 41, 6100])],
    plural='hospitals', cols_word='measures', units=['patients', 'beds', 'doctors', 'days'], weight_col='Patients'),
  'Five hospitals report the patients treated in a year, the beds and doctors they '
  'have, and the bed days those patients occupied.',
  'MAINS DI'),

C('rainfall',
  T('State', ['Actual', 'Normal', 'Reservoir', 'Sowing'],
    [('M1', [820, 900, 62, 74]),
     ('M2', [640, 520, 38, 81]),
     ('M3', [410, 480, 21, 55]),
     ('M4', [1180, 1020, 74, 88]),
     ('M5', [290, 360, 14, 47])],
    plural='states', cols_word='measures', units=['mm', 'mm', 'pct', 'pct'], weight_col='Reservoir'),
  'Five states report the rainfall they received against their own normal, the '
  'share of reservoir capacity they hold and the share of the normal sown area '
  'actually sown.',
  'MAINS DI'),

C('crops',
  T('Crop', ['Area', 'Yield', 'Price', 'Rain'],
    [('Rice', [140, 26, 1900, 620]),
     ('Wheat', [110, 32, 2100, 380]),
     ('Maize', [75, 28, 1750, 450]),
     ('Pulses', [95, 9, 5600, 340]),
     ('Oilseeds', [60, 12, 4700, 410])],
    plural='crops', cols_word='measures', units=['k ha', 'q/ha', 'Rs./q', 'mm'], weight_col='Area'),
  'Five crops report the area sown, the yield per hectare, the price the farmer '
  'realised per quintal and the rain the crop received.',
  'MAINS DI'),

C('airlines',
  T('Airline', ['Seats', 'Filled', 'Aircraft', 'Cancelled'],
    [('A1', [4200, 3520, 28, 42]),
     ('A2', [3100, 2480, 21, 18]),
     ('A3', [5600, 4340, 36, 61]),
     ('A4', [1800, 1590, 14, 9]),
     ('A5', [2600, 2010, 19, 33])],
    plural='airlines', cols_word='measures', units=['k seats', 'k', 'aircraft', 'flights'], weight_col='Seats'),
  'Five airlines report the seats they flew in a month, the seats actually '
  'occupied, the aircraft in their fleet and the flights cancelled.',
  'MAINS DI'),

C('hotels',
  T('Hotel', ['Rooms', 'Occupancy', 'Rate', 'Staff'],
    [('H1', [180, 74, 6200, 210]),
     ('H2', [240, 81, 5400, 260]),
     ('H3', [120, 68, 7100, 150]),
     ('H4', [300, 76, 4900, 320]),
     ('H5', [90, 85, 8400, 120])],
    plural='hotels', cols_word='measures', units=['rooms', 'pct', 'Rs.', 'staff'], weight_col='Rooms'),
  'Five hotels report their room count, occupancy, the average room rate and the '
  'staff they employ.',
  'MAINS DI'),

C('exports',
  T('Commodity', ['Value', 'Volume', 'Buyers', 'Freight'],
    [('Gems', [8200, 24, 46, 310]),
     ('Textiles', [4400, 62, 88, 240]),
     ('Pharma', [6100, 38, 64, 190]),
     ('Steel', [7300, 54, 41, 420]),
     ('Spices', [2100, 18, 72, 130])],
    plural='commodities', cols_word='measures', units=['cr', 'k tonnes', 'countries', 'cr'], weight_col='Volume'),
  'Five export commodities report the value exported, the volume shipped, the '
  'number of buyer countries and the freight paid.',
  'MAINS DI'),

C('waste',
  T('Ward', ['Generated', 'Segregated', 'Processed', 'Landfill'],
    [('W1', [320, 186, 142, 118]),
     ('W2', [240, 172, 131, 74]),
     ('W3', [410, 205, 158, 172]),
     ('W4', [180, 121, 96, 52]),
     ('W5', [290, 203, 170, 68])],
    plural='wards', cols_word='measures', units=['t', 't', 't', 't'], weight_col='Generated'),
  'Five municipal wards report the waste they generated in a month, the tonnage '
  'segregated at source, the tonnage processed and the tonnage sent to landfill.',
  'MAINS DI'),

C('placements',
  T('Institute', ['Appeared', 'Placed', 'Offers', 'Median'],
    [('I1', [420, 386, 512, 18]),
     ('I2', [360, 302, 388, 15]),
     ('I3', [480, 451, 590, 22]),
     ('I4', [240, 196, 241, 12]),
     ('I5', [300, 271, 344, 20])],
    plural='institutes', cols_word='measures', units=['students', 'students', 'offers', 'lpa'], weight_col='Appeared'),
  'Five institutes report the students who appeared for placements, the students '
  'placed, the offers made and the median salary in lakhs per annum.',
  'MAINS DI'),

C('schools',
  T('School', ['Students', 'Teachers', 'Passed', 'Computers'],
    [('S1', [1240, 48, 1102, 34]),
     ('S2', [860, 36, 781, 22]),
     ('S3', [1520, 58, 1301, 46]),
     ('S4', [640, 28, 592, 16]),
     ('S5', [1080, 42, 947, 29])],
    plural='schools', cols_word='measures', units=['pupils', 'teachers', 'pupils', 'units'], weight_col='Students'),
  'Five schools report their pupil strength, teaching staff, the pupils who '
  'passed the board examination and the computers available for them.',
  'MAINS DI'),

C('cinema',
  T('Film', ['Screens', 'Shows', 'Footfall', 'Revenue'],
    [('F1', [420, 9800, 1420, 284]),
     ('F2', [310, 7200, 890, 168]),
     ('F3', [560, 12400, 2140, 412]),
     ('F4', [180, 4100, 512, 94]),
     ('F5', [260, 6100, 764, 141])],
    plural='films', cols_word='measures', units=['screens', 'shows', 'k', 'cr'], weight_col='Shows'),
  'Five films report the screens they ran on, the shows screened, footfall in '
  'thousands and the revenue they earned.',
  'MAINS DI'),

C('water',
  T('City', ['Supply', 'Demand', 'Losses', 'Connections'],
    [('K1', [420, 460, 96, 210]),
     ('K2', [310, 290, 58, 168]),
     ('K3', [560, 520, 118, 284]),
     ('K4', [180, 210, 44, 92]),
     ('K5', [240, 235, 39, 131])],
    plural='cities', cols_word='measures', units=['mld', 'mld', 'mld', 'k'], weight_col='Connections'),
  'Five cities report the water they supply, the demand they face, the volume lost '
  'in distribution and the connections served.',
  'MAINS DI'),

C('insurance',
  T('Insurer', ['Policies', 'Premium', 'Claims', 'Settled'],
    [('N1', [420, 1860, 96, 88]),
     ('N2', [310, 1440, 74, 66]),
     ('N3', [560, 2380, 132, 121]),
     ('N4', [180, 760, 41, 36]),
     ('N5', [260, 1120, 58, 49])],
    plural='insurers', cols_word='measures', units=['k', 'cr', 'k', 'k'], weight_col='Policies'),
  'Five insurers report the policies they sold, the premium collected, the claims '
  'lodged and the claims settled.',
  'MAINS DI'),

C('ecommerce',
  T('Category', ['Orders', 'Returns', 'Value', 'Delivery'],
    [('Electronics', [142, 18, 2400, 3]),
     ('Apparel', [386, 96, 1120, 5]),
     ('Grocery', [512, 24, 860, 1]),
     ('Beauty', [218, 31, 540, 4]),
     ('Home', [164, 27, 1480, 6])],
    plural='categories', cols_word='measures', units=['k orders', 'k', 'cr', 'days'], weight_col='Orders'),
  'Five product categories report the orders placed in a quarter, the orders '
  'returned, the value sold and the average delivery time.',
  'MAINS DI'),

C('trains',
  T('Zone', ['Run', 'On time', 'Cancelled', 'Freight'],
    [('Z1', [900, 702, 42, 118]),
     ('Z2', [750, 600, 26, 96]),
     ('Z3', [1200, 900, 64, 154]),
     ('Z4', [1050, 819, 38, 132]),
     ('Z5', [600, 456, 21, 78])],
    plural='zones', cols_word='measures', units=['trains', 'trains', 'trains', 'mt'], weight_col='Run'),
  'Five railway zones report the trains they ran in a month, the trains that '
  'arrived on time, the trains cancelled and the freight they carried.',
  'MAINS DI'),

C('agriculture',
  T('District', ['Area', 'Produce', 'Rainfall', 'Irrigated'],
    [('D1', [82, 246, 640, 41]),
     ('D2', [64, 224, 480, 58]),
     ('D3', [110, 297, 720, 33]),
     ('D4', [46, 138, 390, 66]),
     ('D5', [95, 304, 560, 49])],
    plural='districts', cols_word='measures', units=['k ha', 'k t', 'mm', 'pct'], weight_col='Area'),
  'Five districts report the area under the principal crop, the produce it '
  'yielded, the rain received and the share of the area that is irrigated.',
  'MAINS DI'),

C('metro',
  T('Line', ['Ridership', 'Stations', 'Trains', 'Revenue'],
    [('L1', [420, 32, 38, 196]),
     ('L2', [310, 24, 29, 141]),
     ('L3', [560, 41, 52, 268]),
     ('L4', [180, 16, 18, 84]),
     ('L5', [260, 21, 24, 119])],
    plural='lines', cols_word='measures', units=['k/day', 'stations', 'trains', 'cr'], weight_col='Ridership'),
  'Five metro lines report daily ridership, station count, trains in service and '
  'annual revenue.',
  'MAINS DI'),

C('banks',
  T('Bank', ['Branches', 'Deposits', 'Advances', 'NPA'],
    [('B1', [2400, 8200, 6100, 3]),
     ('B2', [1800, 5400, 4200, 5]),
     ('B3', [3100, 11200, 8600, 2]),
     ('B4', [900, 2600, 1900, 7]),
     ('B5', [1400, 4100, 3300, 4])],
    plural='banks', cols_word='measures', units=['branches', 'cr', 'cr', 'pct'], weight_col='Branches'),
  'Five banks report their branch network, deposits, advances and gross NPA as a '
  'share of advances.',
  'MAINS DI'),

C('tourism',
  T('Destination', ['Arrivals', 'Nights', 'Spend', 'Beds'],
    [('T1', [4200, 3, 7400, 96]),
     ('T2', [3100, 2, 5800, 74]),
     ('T3', [5600, 4, 9200, 128]),
     ('T4', [1800, 2, 3100, 42]),
     ('T5', [2600, 3, 4600, 61])],
    plural='destinations', cols_word='measures', units=['k', 'avg', 'Rs.', 'k beds'], weight_col='Arrivals'),
  'Five destinations report tourist arrivals, the average nights stayed, the '
  'average spend per arrival and the beds available.',
  'MAINS DI'),

C('employment',
  T('Sector', ['Workers', 'Formal', 'Wages', 'Growth'],
    [('S1', [420, 96, 21400, 4]),
     ('S2', [310, 41, 18900, 2]),
     ('S3', [560, 128, 24800, 6]),
     ('S4', [180, 22, 15600, 1]),
     ('S5', [260, 58, 19200, 3])],
    plural='sectors', cols_word='measures', units=['mn', 'mn', 'Rs.', 'pct'], weight_col='Workers'),
  'Five sectors report the workers they employ, the share in formal employment, '
  'the average monthly wage and the growth in employment over the year.',
  'MAINS DI'),

C('spectrum',
  T('Operator', ['Spectrum', 'Subscribers', 'ARPU', 'Debt'],
    [('O1', [42, 88, 148, 740]),
     ('O2', [28, 62, 162, 1180]),
     ('O3', [56, 104, 131, 620]),
     ('O4', [18, 41, 174, 410]),
     ('O5', [34, 73, 156, 890])],
    plural='operators', cols_word='measures', units=['MHz', 'mn', 'Rs.', 'cr'], weight_col='Subscribers'),
  'Five telecom operators report the spectrum they hold, their subscribers, the '
  'average revenue per user and the debt on their books.',
  'MAINS DI'),

C('logistics',
  T('Hub', ['Parcels', 'Vehicles', 'Transit', 'Damaged'],
    [('P1', [420, 86, 26, 4]),
     ('P2', [310, 64, 34, 6]),
     ('P3', [560, 112, 21, 3]),
     ('P4', [180, 38, 44, 9]),
     ('P5', [260, 52, 30, 5])],
    plural='hubs', cols_word='measures', units=['k', 'vehicles', 'hrs', 'k'], weight_col='Parcels'),
  'Five logistics hubs report the parcels they handled in a month, the vehicles '
  'deployed, the average transit time and the parcels damaged in transit.',
  'MAINS DI'),

C('solar',
  T('Site', ['Capacity', 'Generation', 'CUF', 'Tariff'],
    [('G1', [120, 264, 25, 2]),
     ('G2', [80, 196, 28, 3]),
     ('G3', [160, 316, 22, 2]),
     ('G4', [50, 131, 30, 4]),
     ('G5', [100, 228, 26, 3])],
    plural='sites', cols_word='measures', units=['MW', 'GWh', 'pct', 'Rs.'], weight_col='Capacity'),
  'Five solar sites report installed capacity, the generation they delivered, the '
  'capacity utilisation factor and the tariff at which they sell.',
  'MAINS DI'),

C('ferry',
  T('Route', ['Trips', 'Passengers', 'Vehicles', 'Revenue'],
    [('R1', [14, 4200, 860, 96]),
     ('R2', [10, 2800, 540, 62]),
     ('R3', [18, 6100, 1240, 142]),
     ('R4', [8, 1900, 410, 41]),
     ('R5', [12, 3400, 720, 78])],
    plural='routes', cols_word='measures', units=['per day', 'per day', 'per day', 'lakh'], weight_col='Passengers'),
  'Five ferry routes report their daily trips, the passengers and vehicles they '
  'carry in a day and the revenue they earn in a month.',
  'MAINS DI'),

C('forest',
  T('Division', ['Area', 'Cover', 'Timber', 'Fires'],
    [('F1', [820, 62, 48, 21]),
     ('F2', [640, 54, 31, 14]),
     ('F3', [1180, 71, 66, 9]),
     ('F4', [410, 44, 18, 28]),
     ('F5', [960, 58, 39, 17])],
    plural='divisions', cols_word='measures', units=['k ha', 'pct', 'k cum', 'incidents'], weight_col='Area'),
  'Five forest divisions report their area, the share under good cover, the timber '
  'extracted and the fire incidents recorded.',
  'MAINS DI'),

C('cold-chain',
  T('Facility', ['Capacity', 'Utilised', 'Trips', 'Spoilage'],
    [('C1', [420, 316, 96, 3]),
     ('C2', [310, 248, 74, 5]),
     ('C3', [560, 402, 132, 2]),
     ('C4', [180, 131, 41, 8]),
     ('C5', [260, 216, 58, 4])],
    plural='facilities', cols_word='measures', units=['t', 't', 'trips', 'pct'], weight_col='Utilised'),
  'Five cold-chain facilities report their storage capacity, the capacity actually '
  'used, the trips made and the share of stock lost to spoilage.',
  'MAINS DI'),

C('sports',
  T('Team', ['Days', 'Tests', 'Odis', 'Wins'],
    [('T1', [148, 12, 24, 31]),
     ('T2', [112, 8, 19, 22]),
     ('T3', [186, 15, 31, 41]),
     ('T4', [76, 6, 12, 14]),
     ('T5', [124, 10, 22, 26])],
    plural='teams', cols_word='measures', units=['days', 'matches', 'matches', 'matches'], weight_col='Days'),
  'Five teams report the days they played in a season, the Tests and one-day '
  'matches in those days and the matches they won. A Test occupies five of the '
  'days and a one-day match one.',
  'ADV DI 1'),

C('elections',
  T('Constituency', ['Electors', 'Polled', 'Valid', 'Candidates'],
    [('E1', [1420, 968, 941, 14]),
     ('E2', [1180, 742, 719, 11]),
     ('E3', [1860, 1284, 1251, 18]),
     ('E4', [640, 392, 381, 8]),
     ('E5', [980, 641, 622, 12])],
    plural='constituencies', cols_word='measures', units=['k', 'k', 'k', 'people'], weight_col='Polled'),
  'Five constituencies report their electors, the votes polled, the votes found '
  'valid and the candidates in the fray. All counts are in thousands except the '
  'last.',
  'MAINS DI'),

C('canteen',
  T('Counter', ['Plates', 'Cost', 'Revenue', 'Waste'],
    [('C1', [860, 42, 68, 34]),
     ('C2', [640, 56, 78, 21]),
     ('C3', [1120, 38, 61, 48]),
     ('C4', [420, 64, 92, 12]),
     ('C5', [740, 47, 71, 27])],
    plural='counters', cols_word='measures', units=['plates', 'Rs.', 'Rs.', 'plates'], weight_col='Plates'),
  'Five canteen counters report the plates they served in a day, the cost of a '
  'plate, the price they charge and the plates wasted.',
  'MAINS DI'),

C('library',
  T('Section', ['Titles', 'Issues', 'Members', 'Overdue'],
    [('L1', [4200, 18600, 1240, 380]),
     ('L2', [3100, 9200, 860, 240]),
     ('L3', [5600, 24800, 1860, 512]),
     ('L4', [1800, 4100, 420, 96]),
     ('L5', [2600, 7300, 680, 168])],
    plural='sections', cols_word='measures', units=['titles', 'issues', 'members', 'issues'], weight_col='Issues'),
  'Five library sections report their title count, the issues recorded in a year, '
  'the members who borrowed and the issues that went overdue.',
  'MAINS DI'),

C('clinics',
  T('Clinic', ['Visits', 'Doctors', 'Referrals', 'Stockouts'],
    [('K1', [4200, 18, 640, 12]),
     ('K2', [3100, 14, 410, 21]),
     ('K3', [5600, 24, 890, 8]),
     ('K4', [1800, 9, 210, 28]),
     ('K5', [2600, 12, 380, 16])],
    plural='clinics', cols_word='measures', units=['visits', 'doctors', 'visits', 'days'], weight_col='Visits'),
  'Five clinics report the patient visits in a month, the doctors on the roster, '
  'the visits referred onward and the days on which a drug was out of stock.',
  'MAINS DI'),

C('mining',
  T('Mine', ['Output', 'Grade', 'Cost', 'Safety'],
    [('M1', [420, 62, 1840, 12]),
     ('M2', [310, 68, 1620, 8]),
     ('M3', [560, 54, 2140, 21]),
     ('M4', [180, 71, 1480, 4]),
     ('M5', [260, 58, 1920, 16])],
    plural='mines', cols_word='measures', units=['k t', 'pct', 'Rs./t', 'incidents'], weight_col='Output'),
  'Five mines report their output, the grade of ore, the cost per tonne and the '
  'safety incidents recorded.',
  'MAINS DI'),

C('dairy',
  T('Plant', ['Milk', 'Fat', 'Spoilage', 'Suppliers'],
    [('D1', [420, 6, 2, 860]),
     ('D2', [310, 5, 4, 640]),
     ('D3', [560, 7, 1, 1120]),
     ('D4', [180, 4, 6, 420]),
     ('D5', [260, 6, 3, 740])],
    plural='plants', cols_word='measures', units=['k l/day', 'pct', 'pct', 'farmers'], weight_col='Milk'),
  'Five dairy plants report the milk they procure in a day, the average fat '
  'content, the share lost to spoilage and the farmers who supply them.',
  'MAINS DI'),

C('broadband',
  T('District', ['Households', 'Connected', 'Speed', 'Complaints'],
    [('D1', [420, 286, 74, 640]),
     ('D2', [310, 172, 58, 410]),
     ('D3', [560, 418, 86, 890]),
     ('D4', [180, 94, 62, 310]),
     ('D5', [260, 181, 71, 520])],
    plural='districts', cols_word='measures', units=['k', 'k', 'Mbps', 'per month'], weight_col='Connected'),
  'Five districts report the households enumerated, the households with a '
  'broadband connection, the average speed delivered and the complaints lodged in '
  'a month.',
  'MAINS DI'),

C('archive',
  T('Collection', ['Records', 'Digitised', 'Queries', 'Staff'],
    [('L1', [42000, 28600, 1240, 18]),
     ('L2', [31000, 17200, 860, 12]),
     ('L3', [56000, 41800, 1860, 24]),
     ('L4', [18000, 9400, 420, 8]),
     ('L5', [26000, 18100, 680, 14])],
    plural='collections', cols_word='measures', units=['records', 'records', 'queries', 'staff'], weight_col='Records'),
  'Five archive collections report their record count, the records digitised, the '
  'queries answered in a year and the staff assigned.',
  'MAINS DI'),
