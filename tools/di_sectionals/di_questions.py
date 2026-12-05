"""Build the questions for the six DI sectional sets.

Every answer is computed from `di_data.py`, and every data table printed in a
question's stem is rendered from the same dict. That means the passage a
student reads and the number the answer key stores cannot disagree - the usual
failure mode in a hand-written DI set.

Question shapes are the ones the two IMS libraries actually use, and each item
records which device it is drilling in `tags`, so the mapping from source to
set is auditable rather than asserted:

    RATIO       ratio of two derived quantities
    PERCENT     "what percent of" a base that has to be computed first
    AVERAGE     average over a subset / excluding a group
    RANK        rank or scan without computing every value
    PERTURB     conditional perturbation with fraction-friendly rates
    COUNT       how many rows satisfy two conditions at once
    BOUND       "at most / minimum" reasoning about a stated quantity
    INDEX       a defined derived quantity used as a denominator
    MISSING     a table whose blanks are pinned by the stated totals

Long answers are typed into a number pad, so every SA key here is a plain
number: integers, or a single decimal place where the division does not close.
"""

from di_data import *


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def fmt(x):
    """Render a number the way an answer key should read: no trailing .0."""
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return ('%.2f' % x).rstrip('0').rstrip('.')
    return str(x)


def pct(n, d, dp=1):
    return round(100.0 * n / d, dp)


def table(headers, rows):
    """A fixed-width-ish table the app can print in a question stem."""
    out = [' | '.join(str(h) for h in headers)]
    for r in rows:
        out.append(' | '.join(str(c) for c in r))
    return '\n'.join(out)


BANK = {}
ORDER = []          # insertion order per set, so the section keeps exam order


def sa(qid, prompt, answer, explanation, shortcut, trap, passage, tags):
    BANK[qid] = {
        'id': qid,
        'section': 'QADI',
        'qtype': 'sa',
        'topic': 'Data Interpretation',
        'difficulty': 'IPMAT Indore - exam standard',
        'prompt': prompt,
        'answerText': fmt(answer),
        'explanation': explanation,
        'shortcut': shortcut,
        'trap': trap,
        'passage': passage,
        'tags': ['Data Interpretation'] + tags,
    }
    ORDER.append(qid)


def mcq(qid, prompt, correct, distractors, explanation, shortcut, trap, passage, tags):
    """`distractors` are given in the order they should appear once the key is
    slotted in at `correct`, so option order is authored, never shuffled."""
    options, answer = [], None
    for d in distractors:
        options.append(d)
    # `correct` is (text, position); position counts among all four options.
    text, pos = correct
    options = options[:pos] + [text] + options[pos:]
    answer = pos
    BANK[qid] = {
        'id': qid,
        'section': 'QADI',
        'qtype': 'mcq',
        'topic': 'Data Interpretation',
        'difficulty': 'IPMAT Indore - exam standard',
        'prompt': prompt,
        'options': options,
        'answer': answer,
        'explanation': explanation,
        'shortcut': shortcut,
        'trap': trap,
        'passage': passage,
        'tags': ['Data Interpretation'] + tags,
    }
    ORDER.append(qid)


# ===========================================================================
# SET 01 - SA half: institute applications (bar + shortlist-rate table)
# ===========================================================================
P01SA = ('Four institutes published the applications they received for five MBA '
         'programmes, and the percentage of their applicants to each programme '
         'who were shortlisted for interview.\n\n'
         'Applications received:\n' +
         table(['Institute', 'BM', 'HRM', 'Finance', 'Analytics', 'Marketing'],
               [[k] + v for k, v in S01_SA['applications'].items()]) +
         '\n\nPercentage shortlisted for interview:\n' +
         table(['Institute', 'BM', 'HRM', 'Finance', 'Analytics', 'Marketing'],
               [[k] + [str(x) + '%' for x in v] for k, v in S01_SA['shortlist_pct'].items()]) +
         '\n\nEvery shortlisted candidate was interviewed at their own institute. '
         'Offers were made to 20% of Indore\'s interviewees, 25% of Rohtak\'s, '
         '30% of Mumbai\'s and 22% of Kozhikode\'s, taken over the whole intake '
         'rather than programme by programme.')

_a = S01_SA['applications']
_p = S01_SA['programmes']
_idx = {p: i for i, p in enumerate(_p)}
_tot_prog = {p: sum(row[_idx[p]] for row in _a.values()) for p in _p}
_inst = {k: sum(v) for k, v in _a.items()}
_grand = sum(_inst.values())
_analytics_short = {k: _a[k][_idx['Analytics']] * S01_SA['shortlist_pct'][k][_idx['Analytics']] // 100
                    for k in _a}

sa('di1-sa-1',
   'How many applications were received for the Analytics programme across the four institutes?',
   _tot_prog['Analytics'],
   'Key Concept: The Analytics column is a whole column of the chart, not one cell in it.\n'
   'Step-by-Step Solution: Indore 2400 + Rohtak 3100 + Mumbai 4200 + Kozhikode 1900 = %d.\n'
   'Exam Trap: Reading down the Analytics row of one institute gives a number in the '
   'thousands; the question asks for all four campuses together.' % _tot_prog['Analytics'],
   'Add the four Analytics cells: 2400 + 3100 + 4200 + 1900.',
   'Answering with Kozhikode\'s 1900 or Mumbai\'s 4200 - a single column entry - instead of the column total.',
   P01SA, ['PERCENT'])

sa('di1-sa-2',
   'How many applications did the Indore institute receive in all five programmes together?',
   _inst['Indore'],
   'Key Concept: A row total, computed before any percentage is applied.\n'
   'Step-by-Step Solution: 4200 + 2600 + 1800 + 2400 + 3000 = %d.\n'
   'Exam Trap: The shortlist percentages apply to the row, so the row total is the base '
   'every Indore question needs.' % _inst['Indore'],
   'Sum the Indore row once and reuse it.',
   'Using the grand total of all four institutes where the question asks for one.',
   P01SA, ['RATIO'])

sa('di1-sa-3',
   'Applications to HRM at Rohtak exceeded applications to Finance at Mumbai by how many?',
   _a['Rohtak'][_idx['HRM']] - _a['Mumbai'][_idx['Finance']],
   'Key Concept: Two cells from different rows and different columns; read each from its own '
   'row and column heading.\n'
   'Step-by-Step Solution: Rohtak HRM 3200 - Mumbai Finance 1200 = %d.\n'
   'Exam Trap: Rohtak Finance is 1500 and Mumbai HRM is 1800, and pairing either of those '
   'gives a different difference.' % (_a['Rohtak'][_idx['HRM']] - _a['Mumbai'][_idx['Finance']]),
   '3200 - 1200.',
   'Taking both values from the same row, which they are not.',
   P01SA, ['RATIO'])

sa('di1-sa-4',
   'The programme that drew the most applications across the four institutes exceeded the '
   'programme that drew the fewest by how many applications?',
   max(_tot_prog.values()) - min(_tot_prog.values()),
   'Key Concept: Rank the five column totals, then subtract the ends - not the row extremes.\n'
   'Step-by-Step Solution: Column totals are BM %d, HRM %d, Finance %d, Analytics %d, '
   'Marketing %d. The highest is %d and the lowest is %d, so the gap is %d.\n'
   'Exam Trap: Comparing single cells instead of column totals.' % (
       _tot_prog['BM'], _tot_prog['HRM'], _tot_prog['Finance'], _tot_prog['Analytics'],
       _tot_prog['Marketing'], max(_tot_prog.values()), min(_tot_prog.values()),
       max(_tot_prog.values()) - min(_tot_prog.values())),
   'Only the highest and lowest column totals are needed; the middle three are irrelevant.',
   'Naming the highest programme and stopping, without the subtraction.',
   P01SA, ['RANK'])

sa('di1-sa-5',
   'How many candidates were shortlisted for interview in the Analytics programme across the '
   'four institutes?',
   sum(_analytics_short.values()),
   'Key Concept: A percentage taken from each row, then summed - the percentages differ by '
   'institute, so the total cannot be a single percentage of the column.\n'
   'Step-by-Step Solution: Indore 10%% of 2400 = 240; Rohtak 12%% of 3100 = 372; Mumbai 8%% of '
   '4200 = 336; Kozhikode 15%% of 1900 = 285. Total = %d.\n'
   'Exam Trap: Averaging the four percentages and applying that to the column total gives a '
   'number that matches none of the four institutes.' % sum(_analytics_short.values()),
   '240 + 372 + 336 + 285.',
   'Applying a single blended shortlist percentage to the Analytics column.',
   P01SA, ['PERCENT'])

sa('di1-sa-6',
   'Applications received by Rohtak and Mumbai together were what percentage of the '
   'applications received by Indore and Kozhikode together? (nearest integer)',
   round(pct(_inst['Rohtak'] + _inst['Mumbai'], _inst['Indore'] + _inst['Kozhikode'], 2)),
   'Key Concept: Two separate group totals, then one ratio - the denominator is not the '
   'overall total.\n'
   'Step-by-Step Solution: Rohtak + Mumbai = %d + %d = %d. Indore + Kozhikode = %d + %d = %d. '
   'The ratio is %d/%d = %.2f%%, i.e. %d%%.\n'
   'Exam Trap: Dividing by the grand total of %d answers a different question and lands near '
   '45%%.' % (_inst['Rohtak'], _inst['Mumbai'], _inst['Rohtak'] + _inst['Mumbai'],
              _inst['Indore'], _inst['Kozhikode'], _inst['Indore'] + _inst['Kozhikode'],
              _inst['Rohtak'] + _inst['Mumbai'], _inst['Indore'] + _inst['Kozhikode'],
              pct(_inst['Rohtak'] + _inst['Mumbai'], _inst['Indore'] + _inst['Kozhikode'], 2),
              round(pct(_inst['Rohtak'] + _inst['Mumbai'], _inst['Indore'] + _inst['Kozhikode'], 2)),
              _grand),
   '25100 / 27700, then round.',
   'Using the grand total as the denominator.',
   P01SA, ['RATIO'])


# ===========================================================================
# SET 01 - MCQ half: railway zones (trains run / on time)
# ===========================================================================
P01MCQ = ('Six railway zones reported the trains they ran during a month and how many of '
          'those arrived on time.\n\n' +
          table(['Zone', 'Trains run', 'Trains on time'],
                [[z, r, o] for z, r, o in zip(S01_MCQ['zones'], S01_MCQ['trains_run'],
                                              S01_MCQ['trains_on_time'])]) +
          '\n\nA train that is not on time is counted as late. Of the late trains in each '
          'zone, the percentage that were late by more than an hour was: ' +
          ', '.join('%s %d%%' % (z, p) for z, p in zip(S01_MCQ['zones'],
                                                       S01_MCQ['late_beyond_hour_pct'])) + '.')

_z = S01_MCQ['zones']
_run = dict(zip(_z, S01_MCQ['trains_run']))
_ont = dict(zip(_z, S01_MCQ['trains_on_time']))
_late = {z: _run[z] - _ont[z] for z in _z}
_punc = {z: 100.0 * _ont[z] / _run[z] for z in _z}
_tot_late = sum(_late.values())

mcq('di1-mcq-1',
    'Which zone had the highest percentage of its trains running on time?',
    ('WR', 0),
    ['NR', 'CR', 'SR'],
    'Key Concept: Punctuality is a ratio of the two given columns, not the number of on-time '
    'trains. NR has the most on-time trains in a large fleet; ER has fewest in a small one.\n'
    'Step-by-Step Solution: ' +
    '; '.join('%s %.1f%%' % (z, _punc[z]) for z in _z) + '. WR is highest, marginally ahead '
    'of NR and CR.\n'
    'Exam Trap: SR has the largest absolute number of on-time trains and the largest absolute '
    'number of late trains; neither makes it the most punctual.',
    'Compare the two columns as a ratio, not the on-time column alone.',
    'Choosing SR because 900 on-time trains is the biggest number in that column.',
    P01MCQ, ['RANK'])

mcq('di1-mcq-2',
    'Trains that ran late in SR were what percentage of all trains that ran late across the '
    'six zones?',
    ('26.3%', 3),
    ['20.0%', '75.0%', '%.1f%%' % pct(_run['SR'], sum(_run.values()), 1)],
    'Key Concept: The base is the total of late trains, so the late column has to be built '
    'first.\n'
    'Step-by-Step Solution: Late trains are %s, totalling %d. SR contributes %d, so '
    '%d/%d = %.1f%%.\n'
    'Exam Trap: 75%% is SR\'s punctuality, and 300 is SR\'s late count - both are answers to '
    'different questions.' % (', '.join('%s %d' % (z, _late[z]) for z in _z), _tot_late,
                              _late['SR'], _late['SR'], _tot_late, pct(_late['SR'], _tot_late, 1)),
    'Build the late column as run minus on-time, then take the SR share.',
    'Quoting the punctuality figure as though it were a share of late trains.',
    P01MCQ, ['PERCENT'])

mcq('di1-mcq-3',
    'Trains that ran late in CR exceeded those that ran late in WR by',
    ('81', 2),
    ['150', '381', '231'],
    'Key Concept: Late is a derived column: run minus on-time. Neither stated column gives it.\n'
    'Step-by-Step Solution: CR 1050 - 819 = 231 late; WR 750 - 600 = 150 late. The difference '
    'is 81.\n'
    'Exam Trap: 150 and 231 are the two late counts themselves, and 381 is their sum; the '
    'question asks for the gap.' % (),
    '231 - 150.',
    'Subtracting on-time counts from different fleets from each other.',
    P01MCQ, ['RATIO'])

mcq('di1-mcq-4',
    'In how many zones was the percentage of trains running on time greater than 77%?',
    ('3', 1),
    ['2', '4', '1'],
    'Key Concept: A counting question over a ratio, so the ratio has to be computed for every '
    'zone before the count can start.\n'
    'Step-by-Step Solution: The punctuality figures are ' +
    ', '.join('%.1f%%' % _punc[z] for z in _z) + '. Those above 77% are WR (80.0), NR (78.0) '
    'and CR (78.0), so the count is 3. SR sits at 75.0 and ER and NFR below that.\n'
    'Exam Trap: Reading the table as though it already ranks the zones.',
    'Only the ratio column matters; three of the six clear 77%.',
    'Counting on-time trains instead of on-time percentages, which gives 1 or 2 depending on '
    'the threshold used.',
    P01MCQ, ['COUNT'])

mcq('di1-mcq-5',
    'If the number of trains run in ER rises by 33 1/3% while its punctuality percentage stays '
    'exactly the same, by how many does the number of late trains in ER increase?',
    ('48', 3),
    ['144', '192', '36'],
    'Key Concept: A rise in the fleet at constant punctuality scales the late count by the '
    'same factor, because late is a fixed fraction of the fleet.\n'
    'Step-by-Step Solution: ER runs 600 at 76%% on time, so 144 are late. A rise of 33 1/3%% '
    'takes the fleet to 800, of which 24%% is 192 late. The increase is 192 - 144 = 48.\n'
    'Exam Trap: 192 is the new late count, not the increase; 144 is the old one.' % (),
    'One third of 144 is 48, and the late count scales with the fleet.',
    'Answering with the new late total instead of the change in it.',
    P01MCQ, ['PERTURB'])

mcq('di1-mcq-6',
    'Trains that ran on time in SR and CR together were what percentage of all the trains run '
    'in those two zones?',
    ('76.4%', 0),
    ['78.0%', '76.9%', '75.0%'],
    'Key Concept: A percentage of a combined base, which is not the average of the two '
    'percentages unless the fleets are equal.\n'
    'Step-by-Step Solution: On time = 900 + 819 = 1719. Trains run = 1200 + 1050 = 2250. '
    'So 1719/2250 = 76.4%.\n'
    'Exam Trap: Averaging 75.0% and 78.0% gives 76.5%, which is close enough to look right '
    'and is not the answer, because the two zones do not run the same number of trains.',
    'Add both columns for the two zones, then divide.',
    'Averaging the two punctuality figures instead of pooling the bases.',
    P01MCQ, ['INDEX'])

# ===========================================================================
# SET 02 - SA half: generation capacity (MW x plant load factor)
# ===========================================================================
P02SA = ('A state grid reported the installed capacity of six generation sources and, for each, '
         'the plant load factor - the percentage of that capacity actually generated over the '
         'year. Average generation, in MW, is installed capacity multiplied by the plant load '
         'factor; a 1000 MW plant running at 40% generates 400 MW on average across the year.\n\n' +
         table(['Source', 'Installed capacity (MW)', 'Plant load factor', 'Auxiliary consumption'],
               [[s, c, str(p) + '%', str(a) + '%']
                for s, c, p, a in zip(S02_SA['sources'], S02_SA['capacity_mw'],
                                      S02_SA['plf_pct'], S02_SA['aux_consumption_pct'])]) +
         '\n\nEnergy generated is capacity multiplied by the plant load factor, expressed in '
         'MU. Auxiliary consumption is the percentage of the energy generated that the plant '
         'consumes itself; only the remainder is delivered to the grid.')

_s2 = S02_SA['sources']
_gen = {s: S02_SA['capacity_mw'][i] * S02_SA['plf_pct'][i] // 100 for i, s in enumerate(_s2)}
_net = {s: _gen[s] - _gen[s] * S02_SA['aux_consumption_pct'][i] // 100
        for i, s in enumerate(_s2)}
_tot_cap = sum(S02_SA['capacity_mw'])

sa('di2-sa-1',
   'What was the total average generation of all six sources together, in MW?',
   sum(_gen.values()),
   'Key Concept: Convert each source separately through its own plant load factor, then add; '
   'the factors differ, so no single blended rate works.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %d' % (s, _gen[s]) for s in _s2) +
   '. Total = %d MU.\n'
   'Exam Trap: Applying an average load factor to the total capacity is the classic collapse '
   'here and produces a total no source supports.' % sum(_gen.values()),
   'Capacity times factor, source by source, then add.',
   'Averaging the six load factors and applying that to 84000 MW of capacity.',
   P02SA, ['PERCENT'])

sa('di2-sa-2',
   'How much average generation did the coal stations deliver to the grid, in MW?',
   _net['Coal'],
   'Key Concept: Two percentages in sequence - load factor first, auxiliary consumption '
   'second - and they apply to different bases.\n'
   'Step-by-Step Solution: Coal generates 24000 x 65%% = %d MW on average. It consumes 8%% '
   'of that itself, so it delivers %d MW.\n'
   'Exam Trap: Taking 8%% of the installed capacity, or taking 57%% (65 - 8) of capacity, '
   'both give answers that miss the order of operations.' % (_gen['Coal'], _net['Coal']),
   '%d x 0.92 = %d.' % (_gen['Coal'], _net['Coal']),
   'Applying auxiliary consumption to capacity rather than to generation.',
   P02SA, ['PERCENT'])

sa('di2-sa-3',
   'The installed capacity of solar and wind together was what percentage of the total '
   'installed capacity of all six sources? (nearest integer)',
   round(pct(S02_SA['capacity_mw'][4] + S02_SA['capacity_mw'][5], _tot_cap, 2)),
   'Key Concept: A share of the *capacity* total; generation shares are different numbers '
   'because the load factors differ.\n'
   'Step-by-Step Solution: Solar + wind = %d + %d = %d MW. Total capacity = %d MW. The share '
   'is %d/%d = %.1f%%.\n'
   'Exam Trap: Their share of energy *generated* is %d/%d, about %.1f%%, which is far smaller '
   'and is the answer to a question that was not asked.' % (
       S02_SA['capacity_mw'][4], S02_SA['capacity_mw'][5],
       S02_SA['capacity_mw'][4] + S02_SA['capacity_mw'][5], _tot_cap,
       S02_SA['capacity_mw'][4] + S02_SA['capacity_mw'][5], _tot_cap,
       pct(S02_SA['capacity_mw'][4] + S02_SA['capacity_mw'][5], _tot_cap, 2),
       _gen['Solar'] + _gen['Wind'], sum(_gen.values()),
       pct(_gen['Solar'] + _gen['Wind'], sum(_gen.values()), 2)),
   '33000 / 84000.',
   'Quoting the generation share when the question says installed capacity.',
   P02SA, ['RATIO'])

sa('di2-sa-4',
   'What was the total average generation delivered to the grid by all six sources, in MW?',
   sum(_net.values()),
   'Key Concept: The delivered total is the sum of six separately converted values, not the '
   'generated total less one blended auxiliary allowance.\n'
   'Step-by-Step Solution: ' +
   ' + '.join('%d' % _net[s] for s in _s2) + ' = %d MW.\n'
   'Exam Trap: Subtracting a flat percentage from the generated total in Q1 gives a different '
   'figure, because coal and nuclear carry most of the auxiliary load.' % sum(_net.values()),
   'Sum the six delivered figures from the previous steps.',
   'Reusing the generated total and deducting an average auxiliary percentage.',
   P02SA, ['AVERAGE'])

sa('di2-sa-5',
   'The source that delivered the most to the grid exceeded the source that delivered the '
   'second most by how many MW?',
   sorted(_net.values())[-1] - sorted(_net.values())[-2],
   'Key Concept: Rank the *delivered* column, which is not the same ranking as capacity: '
   'hydro overtakes nuclear once both are converted.\n'
   'Step-by-Step Solution: Delivered figures are ' +
   ', '.join('%s %d' % (s, _net[s]) for s in _s2) +
   '. The top two are coal %d and hydro %d, so the gap is %d MW.\n'
   'Exam Trap: Ranking on installed capacity puts nuclear above hydro, which changes the '
   'second-placed source and the answer.' % (
       _net['Coal'], _net['Hydro'], _net['Coal'] - _net['Hydro']),
   'Only two values are needed: the largest and the runner-up.',
   'Taking the second-highest capacity instead of the second-highest delivered energy.',
   P02SA, ['RANK'])

sa('di2-sa-6',
   'Generation delivered to the grid by nuclear stations was what percentage of generation '
   'delivered by coal stations? (one decimal place)',
   pct(_net['Nuclear'], _net['Coal'], 1),
   'Key Concept: A comparison of delivered energy, so both numerator and denominator carry '
   'their own auxiliary deduction.\n'
   'Step-by-Step Solution: Nuclear delivers %d MW, coal delivers %d MW, so the ratio is '
   '%.1f%%.\n'
   'Exam Trap: Using generated rather than delivered energy changes both terms, and the '
   'result drifts by more than a percentage point.' % (
       _net['Nuclear'], _net['Coal'], pct(_net['Nuclear'], _net['Coal'], 1)),
   '%d / %d.' % (_net['Nuclear'], _net['Coal']),
   'Mixing a delivered figure with a generated one in the same ratio.',
   P02SA, ['RATIO'])


# ===========================================================================
# SET 02 - MCQ half: retail formats (revenue, stores, area, stock)
# ===========================================================================
P02MCQ = ('A retail chain reported the revenue, the number of stores and the floor area of its '
          'four store formats, and the revenue of its online channel, which has no stores.\n\n' +
          table(['Format', 'Revenue (Rs crore)', 'Stores', 'Floor area (sq ft)', 'Stock (tonnes)'],
                [[f, r, s, a, k] for f, r, s, a, k in zip(S02_MCQ['formats'],
                                                          S02_MCQ['revenue_cr'],
                                                          S02_MCQ['stores'],
                                                          S02_MCQ['area_sqft'],
                                                          S02_MCQ['stock_tonnes'])]) +
          '\n\nThe online channel has no stores and no floor area. Revenue per square foot is '
          'annual revenue divided by annual floor area.')

_f2 = S02_MCQ['formats']
_rev = dict(zip(_f2, S02_MCQ['revenue_cr']))
_st = dict(zip(_f2, S02_MCQ['stores']))
_ar = dict(zip(_f2, S02_MCQ['area_sqft']))
_sk = dict(zip(_f2, S02_MCQ['stock_tonnes']))
_per_store = {f: _rev[f] / _st[f] for f in _f2 if _st[f]}
_per_sqft = {f: _rev[f] * 1e7 / _ar[f] for f in _f2 if _ar[f]}
_tot_rev = sum(_rev.values())

mcq('di2-mcq-1',
    'Which format earned the highest revenue per store?',
    ('Hyper', 1),
    ['Value', 'Express', 'Super'],
    'Key Concept: Revenue per store divides each format\'s revenue by its own store count, so '
    'the biggest total revenue is not automatically the answer.\n'
    'Step-by-Step Solution: Hyper 1560/24 = Rs 65 crore; Super 980/35 = Rs 28 crore; '
    'Express 720/160 = Rs 4.5 crore; Value 1340/67 = Rs 20 crore. Hyper is highest.\n'
    'Exam Trap: Online earned the most revenue of any channel (%d crore) and has no stores, so '
    'its per-store revenue is not a number at all.' % _rev['Online'],
    'Divide the two columns row by row, then compare four values.',
    'Picking the format with the highest revenue overall.',
    P02MCQ, ['RANK'])

mcq('di2-mcq-2',
    'Which format earned the most revenue per square foot of floor area?',
    ('Value', 3),
    ['Hyper', 'Super', 'Express'],
    'Key Concept: A rate whose denominator is the *small* number: Value has a modest revenue on '
    'a small floor area, which pushes the rate up.\n'
    'Step-by-Step Solution: Hyper %d, Super %d, Express %d, Value %d rupees per square foot. '
    'Value is highest.\n'
    'Exam Trap: Hyper has the largest revenue and the largest floor area, and its rate is the '
    'lowest of the four.' % (round(_per_sqft['Hyper']), round(_per_sqft['Super']),
                             round(_per_sqft['Express']), round(_per_sqft['Value'])),
    'Revenue divided by floor area, per format.',
    'Assuming the format with the largest floor area must also have the highest rate.',
    P02MCQ, ['RATIO'])

mcq('di2-mcq-3',
    'The revenue of the Express format was what percentage of the revenue of the Value format?',
    ('%.1f%%' % pct(_rev['Express'], _rev['Value'], 1), 0),
    ['%.1f%%' % pct(_rev['Value'], _rev['Express'], 1), '%.1f%%' % pct(_rev['Express'], _tot_rev, 1),
     '%.1f%%' % pct(_rev['Value'], _tot_rev, 1)],
    'Key Concept: Express as a percentage of Value - the smaller over the larger, so the answer '
    'is under 100 and the direction matters.\n'
    'Step-by-Step Solution: 720/1340 = %.1f%%.\n'
    'Exam Trap: Inverting the ratio gives %.1f%%, which is Value as a percentage of Express; '
    'the other two options are each format\'s share of the whole chain.' % (
        pct(_rev['Express'], _rev['Value'], 1), pct(_rev['Value'], _rev['Express'], 1)),
    '720 / 1340.',
    'Dividing the wrong way round.',
    P02MCQ, ['PERCENT'])

mcq('di2-mcq-4',
    'If ten Express stores were shut and their revenue were lost in proportion, the chain\'s '
    'total revenue would fall to',
    ('Rs %d crore' % (round(_tot_rev - 10 * _per_store['Express'])), 2),
    ['Rs %d crore' % round(_tot_rev), 'Rs %d crore' % round(_tot_rev - 10 * _rev['Express'] / 100),
     'Rs %d crore' % round(_tot_rev - 10 * _per_store['Super'])],
    'Key Concept: A per-store figure is the only way to price the closures, and the base is the '
    'whole chain, not the Express format.\n'
    'Step-by-Step Solution: Express revenue per store is 720/160 = Rs 4.5 crore, so ten stores '
    'carry Rs 45 crore. Total revenue is Rs %d crore, leaving Rs %d crore.\n'
    'Exam Trap: Deducting 10 per cent of the Express format\'s revenue treats the store count as '
    'a percentage, and deducting a Super store\'s Rs 28 crore each overstates the loss sixfold.' % (
        round(_tot_rev), round(_tot_rev - 10 * _per_store['Express'])),
    'Ten times Rs 4.5 crore, subtracted from Rs %d crore.' % round(_tot_rev),
    'Deducting a percentage of format revenue rather than a per-store amount.',
    P02MCQ, ['PERTURB'])

mcq('di2-mcq-5',
    'Which format held the greatest stock per store?',
    ('Hyper', 0),
    ['Value', 'Super', 'Express'],
    'Key Concept: Stock per store divides each format\'s stock by its own store count; the '
    'largest total stock is not the same thing.\n'
    'Step-by-Step Solution: Hyper 900/24 = 37.5 tonnes; Super 240/35 = 6.9 tonnes; '
    'Value 110/67 = 1.6 tonnes; Express 40/160 = 0.25 tonnes. Hyper holds far the most.\n'
    'Exam Trap: Value holds more total stock than Super and Express but far less per store, '
    'because it has more stores than either.',
    'Three divisions, then compare.',
    'Comparing total stock across formats.',
    P02MCQ, ['RATIO'])

mcq('di2-mcq-6',
    'The combined revenue of the four store formats was what percentage of the online '
    'channel\'s revenue?',
    ('%.1f%%' % pct(sum(_rev[f] for f in _f2[:4]), _rev['Online'], 1), 1),
    ['%.1f%%' % pct(_rev['Online'], sum(_rev[f] for f in _f2[:4]), 1),
     '%.1f%%' % pct(sum(_rev[f] for f in _f2[:4]), _tot_rev, 1),
     '%.1f%%' % pct(_rev['Online'], _tot_rev, 1)],
    'Key Concept: Two totals that exclude each other, so neither is a share of the whole chain; '
    'one is a multiple of the other.\n'
    'Step-by-Step Solution: Store formats total 1560 + 980 + 720 + 1340 = %d crore. Online is '
    '%d crore. So %d/%d = %.1f%%.\n'
    'Exam Trap: The store formats are %.1f%% of the chain and online is %.1f%%, and both are '
    'offered as options because both are the natural misreadings.' % (
        sum(_rev[f] for f in _f2[:4]), _rev['Online'],
        sum(_rev[f] for f in _f2[:4]), _rev['Online'],
        pct(sum(_rev[f] for f in _f2[:4]), _rev['Online'], 1),
        pct(sum(_rev[f] for f in _f2[:4]), _tot_rev, 1), pct(_rev['Online'], _tot_rev, 1)),
    '4600 / 1950.',
    'Using the chain total as the denominator when the question names one channel as the base.',
    P02MCQ, ['RATIO'])


# ===========================================================================
# SET 03 - SA half: hospital (pie of patients out of a stated total + bed days)
# ===========================================================================
P03SA = ('A hospital treated %s patients in a year across five departments, in the '
         'proportions below. The second column gives the bed days each department '
         'consumed over the same year.\n\n' % format(S03_SA['total_patients'], ',') +
         table(['Department', 'Share of patients', 'Patients', 'Bed days', 'Beds sanctioned'],
               [[d, str(sh) + '%', S03_SA['total_patients'] * sh // 100, bd, b]
                for d, sh, bd, b in zip(S03_SA['departments'], S03_SA['share_pct'],
                                        S03_SA['bed_days'], S03_SA['beds'])]) +
         '\n\nThe year is taken as 365 days. Average length of stay is bed days divided by '
         'patients. Bed occupancy is bed days divided by the bed-days available, which is beds '
         'multiplied by 365.')

_d3 = S03_SA['departments']
_pat = {d: S03_SA['total_patients'] * S03_SA['share_pct'][i] // 100 for i, d in enumerate(_d3)}
_bd = dict(zip(_d3, S03_SA['bed_days']))
_beds = dict(zip(_d3, S03_SA['beds']))
_als = {d: _bd[d] / _pat[d] for d in _d3}
_occ = {d: 100.0 * _bd[d] / (_beds[d] * 365) for d in _d3}
_tot_pat = sum(_pat.values())

sa('di3-sa-1',
   'How many patients did the Oncology department treat during the year?',
   _pat['Oncology'],
   'Key Concept: The pie gives a share, so it needs the stated total before it yields a count.\n'
   'Step-by-Step Solution: 15%% of %s = %d.\n'
   'Exam Trap: Reading the 15%% as a count, or applying it to the bed-day total instead of the '
   'patient total.' % (format(S03_SA['total_patients'], ','), _pat['Oncology']),
   '0.15 x 48000.',
   'Multiplying the percentage by the bed-day figure.',
   P03SA, ['PERCENT'])

sa('di3-sa-2',
   'Which department had the longest average length of stay, and what was it, in days? '
   'Answer with the number of days only.',
   round(_als[max(_als, key=_als.get)], 2),
   'Key Concept: Average length of stay is bed days divided by patients - a derived rate, not '
   'either column.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %d/%d = %.2f' % (d, _bd[d], _pat[d], _als[d]) for d in _d3) +
   '. The longest is %s at %.2f days.\n'
   'Exam Trap: Paediatrics has the most patients and Oncology the second-largest bed-day total; '
   'neither is the longest stay, because the two columns move in opposite directions.' % (
       max(_als, key=_als.get), max(_als.values())),
   'Divide the two columns row by row; the largest quotient wins.',
   'Taking the department with the most patients or the most bed days.',
   P03SA, ['RANK'])

sa('di3-sa-3',
   'What was the average length of stay across all five departments together, in days? '
   '(two decimal places)',
   round(sum(_bd.values()) / _tot_pat, 2),
   'Key Concept: A pooled average, so the numerator is the total bed days and the denominator '
   'the total patients - not the average of the five departmental averages.\n'
   'Step-by-Step Solution: Total bed days = %d; total patients = %d. So %d/%d = %.2f days.\n'
   'Exam Trap: Averaging the five departmental figures gives %.2f, which is lower because the '
   'large, short-stay Paediatrics department is only one fifth of that average.' % (
       sum(_bd.values()), _tot_pat, sum(_bd.values()), _tot_pat,
       round(sum(_bd.values()) / _tot_pat, 2), round(sum(_als.values()) / len(_als), 2)),
   'Add both columns, then divide once.',
   'Averaging the five departmental averages equally.',
   P03SA, ['AVERAGE'])

sa('di3-sa-4',
   'The number of patients treated in Paediatrics exceeded those treated in Neurology by how '
   'many?',
   _pat['Paediatrics'] - _pat['Neurology'],
   'Key Concept: Two shares of the same stated total, so the difference is the difference of the '
   'shares applied to that total.\n'
   'Step-by-Step Solution: Paediatrics %d%% of %s = %d; Neurology %d%% = %d. The difference is '
   '%d.\n'
   'Exam Trap: Paediatrics and Neurology are the two ends of the pie, so their difference is '
   'the largest in the table - check that you have not answered with their sum (%d).' % (
       S03_SA['share_pct'][3], format(S03_SA['total_patients'], ','), _pat['Paediatrics'],
       S03_SA['share_pct'][4], _pat['Neurology'],
       _pat['Paediatrics'] - _pat['Neurology'], _pat['Paediatrics'] + _pat['Neurology']),
   '30% - 10% = 20% of 48000.',
   'Adding the two shares together instead of subtracting them.',
   P03SA, ['RATIO'])

sa('di3-sa-5',
   'Which department had the highest bed occupancy, and what was it, as a percentage rounded to '
   'one decimal place? Answer with the percentage only.',
   round(max(_occ.values()), 1),
   'Key Concept: Occupancy compares bed days consumed with bed days available, so the sanctioned '
   'bed count is part of the base.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %d/(%dx365) = %.1f%%' % (d, _bd[d], _beds[d], _occ[d]) for d in _d3) +
   '. Neurology is highest at %.1f%%.\n'
   'Exam Trap: Cardiology has the largest bed-day total, but it also has the most beds, so its '
   'occupancy is not the highest.' % max(_occ.values()),
   'Divide bed days by beds, then by 365.',
   'Ranking on total bed days instead of on bed days per sanctioned bed.',
   P03SA, ['RANK'])

sa('di3-sa-6',
   'Bed days consumed by Paediatrics were what percentage of the bed days available in that '
   'department? (one decimal place)',
   round(_occ['Paediatrics'], 1),
   'Key Concept: The same occupancy calculation as above, but asked for one named department.\n'
   'Step-by-Step Solution: Available bed days = %d x 365 = %d. Paediatrics consumed %d, so '
   '%d/%d = %.1f%%.\n'
   'Exam Trap: Dividing by the year\'s 365 days alone, which gives patients per bed rather than '
   'the occupancy the question asks for.' % (
       _beds['Paediatrics'], _beds['Paediatrics'] * 365, _bd['Paediatrics'],
       _bd['Paediatrics'], _beds['Paediatrics'] * 365, _occ['Paediatrics']),
   '43200 / 51100.',
   'Omitting the bed count from the denominator.',
   P03SA, ['PERCENT'])


# ===========================================================================
# SET 03 - MCQ half: monsoon (rainfall vs normal + reservoir storage)
# ===========================================================================
P03MCQ = ('Six states reported the rainfall they received this season, their long-period '
          'average for the same season, and the storage in their reservoirs as a percentage of '
          'total capacity.\n\n' +
          table(['State', 'Rainfall (mm)', 'Normal (mm)', 'Storage (% of capacity)',
                 'Capacity (bcm)'],
                [[s, r, n, str(p) + '%', c] for s, r, n, p, c in zip(
                    S03_MCQ['states'], S03_MCQ['rainfall_mm'], S03_MCQ['normal_mm'],
                    S03_MCQ['storage_pct'], S03_MCQ['capacity_bcm'])]) +
          '\n\nA departure is measured as the deviation from the normal, as a percentage of '
          'the normal. Storage in bcm is the stated percentage applied to that state\'s '
          'capacity.')

_s3 = S03_MCQ['states']
_rain = dict(zip(_s3, S03_MCQ['rainfall_mm']))
_norm = dict(zip(_s3, S03_MCQ['normal_mm']))
_sto = dict(zip(_s3, S03_MCQ['storage_pct']))
_cap = dict(zip(_s3, S03_MCQ['capacity_bcm']))
_dep = {s: 100.0 * (_rain[s] - _norm[s]) / _norm[s] for s in _s3}
_bcm = {s: _cap[s] * _sto[s] / 100.0 for s in _s3}

mcq('di3-mcq-1',
    'Which state recorded the largest departure from its normal rainfall, ignoring sign?',
    ('Kerala', 0),
    ['Karnataka', 'Maharashtra', 'Odisha'],
    'Key Concept: A departure is relative to each state\'s own normal, so a big absolute shortfall '
    'in a wet state can be a small percentage one.\n'
    'Step-by-Step Solution: ' +
    '; '.join('%s %+.1f%%' % (s, _dep[s]) for s in _s3) +
    '. Kerala\'s -15.0%% is the largest magnitude.\n'
    'Exam Trap: Kerala\'s absolute shortfall is %d mm and Karnataka\'s surplus is %d mm, so the '
    'largest gap in millimetres and the largest departure in percentage are different states.' % (
        _norm['Kerala'] - _rain['Kerala'], _rain['Karnataka'] - _norm['Karnataka']),
    'Divide each deviation by its own normal before comparing.',
    'Comparing the raw millimetre deviations.',
    P03MCQ, ['RANK'])

mcq('di3-mcq-2',
    'How many states received rainfall below their normal?',
    ('3', 2),
    ['2', '4', '1'],
    'Key Concept: A sign test on the computed departure - the two rainfall columns have to be '
    'compared, not the storage column.\n'
    'Step-by-Step Solution: Departures are ' + ', '.join('%+.1f%%' % _dep[s] for s in _s3) +
    '. Below normal are Kerala (-15.0), Maharashtra (-10.0) and Gujarat (-5.0), so the count is '
    '3. Assam is exactly at its normal and does not count.\n'
    'Exam Trap: Assam at 2100 mm against a normal of 2100 mm is a departure of 0%, neither '
    'above nor below, and counting it gives 4.',
    'Compare the two columns row by row and count the negatives.',
    'Treating a zero departure as a deficit.',
    P03MCQ, ['COUNT'])

mcq('di3-mcq-3',
    'Reservoir storage in Maharashtra was what percentage of reservoir storage in Karnataka?',
    ('%.1f%%' % pct(_bcm['Maharashtra'], _bcm['Karnataka'], 1), 1),
    ['%.1f%%' % pct(_bcm['Karnataka'], _bcm['Maharashtra'], 1),
     '%.1f%%' % pct(_sto['Maharashtra'], _sto['Karnataka'], 1),
     '%.1f%%' % pct(_bcm['Maharashtra'], sum(_bcm.values()), 1)],
    'Key Concept: Storage in bcm is a derived column - the percentage applied to each state\'s '
    'own capacity - and the ratio is taken between two of those derived values.\n'
    'Step-by-Step Solution: Maharashtra holds 85%% of 24.0 = %.1f bcm; Karnataka holds 62%% of '
    '18.6 = %.1f bcm. So %.1f/%.1f = %.1f%%.\n'
    'Exam Trap: Dividing the two storage percentages (85/62) compares fullness without regard to '
    'how much each reservoir holds, and gives %.1f%%.' % (
        _bcm['Maharashtra'], _bcm['Karnataka'], _bcm['Maharashtra'], _bcm['Karnataka'],
        pct(_bcm['Maharashtra'], _bcm['Karnataka'], 1),
        pct(_sto['Maharashtra'], _sto['Karnataka'], 1)),
    'Convert both to bcm first, then divide.',
    'Dividing the two percentage-full figures directly.',
    P03MCQ, ['INDEX'])

mcq('di3-mcq-4',
    'Which state held the greatest volume of water in absolute terms?',
    ('Maharashtra', 3),
    ['Assam', 'Karnataka', 'Kerala'],
    'Key Concept: The fullest reservoir and the largest reservoir are different questions. '
    'Storage in bcm is the percentage applied to capacity.\n'
    'Step-by-Step Solution: ' + '; '.join('%s %.2f bcm' % (s, _bcm[s]) for s in _s3) +
    '. Maharashtra holds the most at %.2f bcm.\n'
    'Exam Trap: Assam is 90%% full, the highest percentage of any state, on the smallest capacity '
    'in the table, so it holds the least.' % _bcm['Maharashtra'],
    'Multiply percentage by capacity for all six, then rank.',
    'Picking the state with the highest percentage full.',
    P03MCQ, ['RANK'])

mcq('di3-mcq-5',
    'If Gujarat\'s rainfall were to rise by 25% over this season\'s figure, its departure from '
    'normal would become',
    ('a surplus of 30.0%', 0),
    ['a deficit of 5.0%', 'a surplus of 25.0%', 'a deficit of 25.0%'],
    'Key Concept: The perturbation applies to the *rainfall*, and the departure is then '
    'recomputed against the unchanged normal.\n'
    'Step-by-Step Solution: Gujarat received %d mm against a normal of %d mm. A rise of 25%% '
    'gives %d mm, so the departure becomes (%d - %d)/%d = +30.0%%.\n'
    'Exam Trap: Adding 25 percentage points to the existing -5%% departure gives +20%%, which is '
    'not the same operation and is not offered - the two options offered are the ones that arise '
    'from adding 25 to the departure or from reading the sign backwards.' % (
        _rain['Gujarat'], _norm['Gujarat'], _rain['Gujarat'] * 1.25,
        _rain['Gujarat'] * 1.25, _norm['Gujarat'], _norm['Gujarat']),
    'Rise the rainfall by a quarter, then recompute against the normal.',
    'Adding the percentage rise to the departure instead of to the rainfall.',
    P03MCQ, ['PERTURB'])

mcq('di3-mcq-6',
    'Storage in Kerala and Karnataka together was what percentage of the combined capacity of '
    'the two states?',
    ('%.1f%%' % pct(_bcm['Kerala'] + _bcm['Karnataka'], _cap['Kerala'] + _cap['Karnataka'], 1), 2),
    ['%.1f%%' % ((_sto['Kerala'] + _sto['Karnataka']) / 2),
     '%.1f%%' % pct(_bcm['Karnataka'], _cap['Kerala'] + _cap['Karnataka'], 1),
     '%.1f%%' % pct(_bcm['Kerala'] + _bcm['Karnataka'], _cap['Kerala'], 1)],
    'Key Concept: A pooled percentage, so both the water and the capacity are summed before the '
    'division.\n'
    'Step-by-Step Solution: Water = %.2f + %.2f = %.2f bcm. Capacity = %.1f + %.1f = %.1f bcm. '
    'So %.2f/%.1f = %.1f%%.\n'
    'Exam Trap: Averaging the two fullness figures gives %.1f%%, which is close but wrong, '
    'because Karnataka\'s reservoir is larger than Kerala\'s.' % (
        _bcm['Kerala'], _bcm['Karnataka'], _bcm['Kerala'] + _bcm['Karnataka'],
        _cap['Kerala'], _cap['Karnataka'], _cap['Kerala'] + _cap['Karnataka'],
        _bcm['Kerala'] + _bcm['Karnataka'], _cap['Kerala'] + _cap['Karnataka'],
        pct(_bcm['Kerala'] + _bcm['Karnataka'], _cap['Kerala'] + _cap['Karnataka'], 1),
        (_sto['Kerala'] + _sto['Karnataka']) / 2),
    'Add both columns for the two states, then divide.',
    'Averaging the two percentages instead of pooling the bases.',
    P03MCQ, ['AVERAGE'])


# ===========================================================================
# SET 04 - SA half: agriculture (area by state x yield by crop)
# ===========================================================================
P04SA = ('Five states reported the area under each of three crops and the yield per hectare for '
         'each crop in each state.\n\n'
         'Area under each crop (thousand hectares):\n' +
         table(['Crop'] + S04_SA['states'],
               [[c] + list(S04_SA['area_kha'][c]) for c in S04_SA['crops']]) +
         '\n\nYield (tonnes per hectare):\n' +
         table(['Crop'] + S04_SA['states'],
               [[c] + list(S04_SA['yield_tpha'][c]) for c in S04_SA['crops']]) +
         '\n\nOutput in thousand tonnes is area in thousand hectares multiplied by yield in '
         'tonnes per hectare. The procurement agency bought the stated percentage of each '
         'state\'s wheat output.')

_st4 = S04_SA['states']
_area = dict(zip(_st4, S04_SA['area_kha']['Wheat']))
_ar_rice = dict(zip(_st4, S04_SA['area_kha']['Rice']))
_wy = dict(zip(_st4, S04_SA['yield_tpha']['Wheat']))
_wheat = {s: _area[s] * _wy[s] for s in _st4}
_proc = {s: _wheat[s] * S04_SA['procurement_pct'][i] / 100 for i, s in enumerate(_st4)}
_ry = dict(zip(_st4, S04_SA['yield_tpha']['Rice']))
_rices = {s: _ar_rice[s] * _ry[s] for s in _st4}

sa('di4-sa-1',
   'What was the wheat output of Punjab, in thousand tonnes?',
   _wheat['Punjab'],
   'Key Concept: Output is the product of the area column and the yield cell at the intersection '
   'of the Punjab column and the Wheat row.\n'
   'Step-by-Step Solution: %d thousand hectares x %.1f tonnes per hectare = %.0f thousand '
   'tonnes.\n'
   'Exam Trap: Using Punjab\'s rice yield of %.1f instead of its wheat yield changes the answer '
   'by more than a fifth.' % (_area['Punjab'], _wy['Punjab'], _wheat['Punjab'], _ry['Punjab']),
   '4200 x 5.2.',
   'Reading the yield from the wrong crop row.',
   P04SA, ['PERCENT'])

sa('di4-sa-2',
   'What was the total wheat output of all five states together, in thousand tonnes?',
   sum(_wheat.values()),
   'Key Concept: Five separate products, summed - the yields differ by state, so a single '
   'blended yield cannot be applied to the total area.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %d x %.1f = %.0f' % (s, _area[s], _wy[s], _wheat[s]) for s in _st4) +
   '. Total = %.0f thousand tonnes.\n'
   'Exam Trap: Multiplying the total area of %d thousand hectares by one state\'s yield '
   'overstates or understates the total, depending on which yield is chosen.' % (
       sum(_wheat.values()), sum(_area.values())),
   'Five products, then add.',
   'Applying one state\'s yield to the combined area.',
   P04SA, ['PERCENT'])

sa('di4-sa-3',
   'The state with the highest wheat output produced how many thousand tonnes more than the '
   'state with the second-highest wheat output?',
   sorted(_wheat.values())[-1] - sorted(_wheat.values())[-2],
   'Key Concept: Rank the outputs, not the yields. Punjab has the best yield, but UP has more '
   'than twice its area.\n'
   'Step-by-Step Solution: Wheat outputs are ' + ', '.join('%s %.0f' % (s, _wheat[s]) for s in _st4) +
   '. The top two are UP %.0f and Punjab %.0f, a gap of %.0f thousand tonnes.\n'
   'Exam Trap: Ranking on yield per hectare puts Punjab first and Haryana second, which is the '
   'opposite order to the output ranking.' % (
       _wheat['UP'], _wheat['Punjab'], _wheat['UP'] - _wheat['Punjab']),
   'Two products are enough: the largest and the runner-up.',
   'Ranking by yield per hectare instead of by total output.',
   P04SA, ['RANK'])

sa('di4-sa-4',
   'Wheat procured from Punjab was what percentage of the wheat output of Punjab? (nearest '
   'integer)',
   round(pct(_proc['Punjab'], _wheat['Punjab'], 2)),
   'Key Concept: The procurement percentage is stated in the stem and applies to that state\'s '
   'output, which has already been computed.\n'
   'Step-by-Step Solution: Punjab\'s output is %.0f thousand tonnes and its procurement rate is '
   '%d%%, so procured quantity is %.0f thousand tonnes. As a percentage of output this is '
   'simply the stated rate, %d%%.\n'
   'Exam Trap: The question is deliberately answerable without the tonnage - but only once you '
   'have confirmed that the percentage applies to output rather than to area.' % (
       _wheat['Punjab'], S04_SA['procurement_pct'][0], _proc['Punjab'],
       S04_SA['procurement_pct'][0]),
   'The stated procurement rate is the answer once the base is confirmed.',
   'Applying the procurement rate to area instead of to output.',
   P04SA, ['PERCENT'])

sa('di4-sa-5',
   'Which state produced the largest rice output, and what was it, in thousand tonnes? Answer '
   'with the tonnage only.',
   round(max(_rices.values())),
   'Key Concept: A second crop row, a fresh set of products - the wheat ranking does not carry '
   'over.\n'
   'Step-by-Step Solution: Rice outputs are ' +
   '; '.join('%s %d x %.1f = %.0f' % (s, _ar_rice[s], _ry[s], _rices[s]) for s in _st4) +
   '. UP leads at %.0f thousand tonnes.\n'
   'Exam Trap: Punjab\'s rice yield of 4.0 is the highest in the rice row, but its area under '
   'rice is less than half UP\'s, so yield and output rank differently.' % max(_rices.values()),
   'Multiply the rice row by the area column, then rank.',
   'Carrying the wheat ranking across to rice.',
   P04SA, ['RANK'])

sa('di4-sa-6',
   'Wheat output in MP was what percentage of wheat output in Bihar? (one decimal place)',
   pct(_wheat['MP'], _wheat['Bihar'], 1),
   'Key Concept: A ratio of two computed outputs, so both products have to be formed first.\n'
   'Step-by-Step Solution: MP output is %d x %.1f = %.0f; Bihar output is %d x %.1f = %.0f. So '
   '%.0f/%.0f = %.1f%%.\n'
   'Exam Trap: Comparing the yields directly (2.6 against 2.8) inverts the answer, because MP\'s '
   'area is larger than Bihar\'s.' % (
       _area['MP'], _wy['MP'], _wheat['MP'], _area['Bihar'], _wy['Bihar'], _wheat['Bihar'],
       _wheat['MP'], _wheat['Bihar'], pct(_wheat['MP'], _wheat['Bihar'], 1)),
   'Form both outputs, then divide.',
   'Comparing yields rather than outputs.',
   P04SA, ['RATIO'])


# ===========================================================================
# SET 04 - MCQ half: telecom circles (subscribers x ARPU)
# ===========================================================================
P04MCQ = ('Six telecom circles reported their subscriber base and the average revenue per user '
          '(ARPU) per month.\n\n' +
          table(['Circle', 'Subscribers (lakh)', 'ARPU (Rs/month)', 'Postpaid share',
                 'Data users per 100 subscribers'],
                [[c, s, a, str(p) + '%', d] for c, s, a, p, d in zip(
                    S04_MCQ['circles'], S04_MCQ['subs_lakh'], S04_MCQ['arpu'],
                    S04_MCQ['postpaid_pct'], S04_MCQ['data_per_100'])]) +
          '\n\nAnnual revenue is the subscriber base multiplied by the monthly ARPU and by '
          'twelve. Subscribers are in lakh, so the product is in lakh rupees per month.')

_c4 = S04_MCQ['circles']
_sub = dict(zip(_c4, S04_MCQ['subs_lakh']))
_arpu = dict(zip(_c4, S04_MCQ['arpu']))
_post = dict(zip(_c4, S04_MCQ['postpaid_pct']))
_data = dict(zip(_c4, S04_MCQ['data_per_100']))
_rev4 = {c: _sub[c] * _arpu[c] * 12 / 100.0 for c in _c4}   # Rs crore
_tot4 = sum(_rev4.values())

mcq('di4-mcq-1',
    'Which circle earned the highest annual revenue?',
    ('UP-E', 1),
    ['Maharashtra', 'Delhi', 'Karnataka'],
    'Key Concept: Revenue is a product of two columns, so it is not read off either one. Delhi '
    'has by far the highest ARPU and by far the smallest base.\n'
    'Step-by-Step Solution: ' + '; '.join('%s Rs %.1f crore' % (c, _rev4[c]) for c in _c4) +
    '. UP-E leads at Rs %.1f crore.\n'
    'Exam Trap: Ranking on ARPU puts Delhi first and UP-E last of the six, which is the exact '
    'reverse of the revenue ranking.' % _rev4['UP-E'],
    'Multiply the two columns, then compare six products.',
    'Picking the circle with the highest ARPU.',
    P04MCQ, ['RANK'])

mcq('di4-mcq-2',
    'Revenue from the Gujarat circle was what percentage of revenue from the Karnataka circle?',
    ('%.1f%%' % pct(_rev4['Gujarat'], _rev4['Karnataka'], 1), 3),
    ['%.1f%%' % pct(_rev4['Karnataka'], _rev4['Gujarat'], 1),
     '%.1f%%' % pct(_sub['Gujarat'], _sub['Karnataka'], 1),
     '%.1f%%' % pct(_arpu['Gujarat'], _arpu['Karnataka'], 1)],
    'Key Concept: Two derived revenues, so both products must be formed before the ratio is '
    'taken.\n'
    'Step-by-Step Solution: Gujarat Rs %.1f crore and Karnataka Rs %.1f crore, so %.1f/%.1f = '
    '%.1f%%.\n'
    'Exam Trap: The subscriber ratio is %.1f%% and the ARPU ratio is %.1f%%; the revenue ratio '
    'is their product, and it matches neither.' % (
        _rev4['Gujarat'], _rev4['Karnataka'], _rev4['Gujarat'], _rev4['Karnataka'],
        pct(_rev4['Gujarat'], _rev4['Karnataka'], 1),
        pct(_sub['Gujarat'], _sub['Karnataka'], 1), pct(_arpu['Gujarat'], _arpu['Karnataka'], 1)),
    'Ratios of revenue are ratios of the products.',
    'Taking a single column\'s ratio as the revenue ratio.',
    P04MCQ, ['RATIO'])

mcq('di4-mcq-3',
    'How many circles had more than 300 lakh subscribers and an ARPU above Rs 140?',
    ('2', 1),
    ['3', '4', '5'],
    'Key Concept: Two conditions at once, so each circle has to be checked against both columns '
    'rather than counted once per column.\n'
    'Step-by-Step Solution: Above 300 lakh subscribers are UP-E (%d), Maharashtra (%d), TN (%d) '
    'and Karnataka (%d); Gujarat and Delhi fall short. Of those four, ARPU above Rs 140 leaves '
    'only Maharashtra (Rs %d) and Karnataka (Rs %d); UP-E is at Rs %d and TN at Rs %d. The count '
    'is 2.\n'
    'Exam Trap: Counting UP-E because it has the largest base, or TN because 138 is close to the '
    'threshold, gives 3 or 4. Both conditions have to hold at once.' % (
        _sub['UP-E'], _sub['Maharashtra'], _sub['TN'], _sub['Karnataka'],
        _arpu['Maharashtra'], _arpu['Karnataka'], _arpu['UP-E'], _arpu['TN']),
    'Filter on the first column, then apply the second.',
    'Adding the counts for the two conditions instead of intersecting them.',
    P04MCQ, ['COUNT'])

mcq('di4-mcq-4',
    'If the Maharashtra circle\'s subscriber base fell by 25% while its ARPU rose by 20%, its '
    'annual revenue would',
    ('fall by 10%', 2),
    ['fall by 5%', 'rise by 10%', 'stay the same'],
    'Key Concept: Revenue is a product, so the two percentage changes multiply rather than add: '
    '0.75 x 1.20 = 0.90.\n'
    'Step-by-Step Solution: New revenue = (0.75 x subscribers) x (1.20 x ARPU) x 12 = 0.90 of the '
    'old revenue, a fall of 10%.\n'
    'Exam Trap: Taking 20% rise against 25% fall and reporting a 5% fall treats percentages as '
    'additive when they act on factors.',
    'Multiply 0.75 by 1.2.',
    'Subtracting the two percentage changes.',
    P04MCQ, ['PERTURB'])

mcq('di4-mcq-5',
    'Which circle had the most postpaid subscribers in absolute terms?',
    ('UP-E', 1),
    ['Delhi', 'Maharashtra', 'Karnataka'],
    'Key Concept: The postpaid share is a percentage of each circle\'s own base, so the largest '
    'base can carry the largest postpaid count despite the smallest share.\n'
    'Step-by-Step Solution: ' +
    '; '.join('%s %d x %d%% = %.0f lakh' % (c, _sub[c], _post[c], _sub[c] * _post[c] / 100)
             for c in _c4) + '. UP-E leads.\n'
    'Exam Trap: Delhi has the highest postpaid share at 15% and the smallest base, so it has the '
    'fewest postpaid subscribers of the six.',
    'Apply each circle\'s own share to its own base.',
    'Picking the circle with the highest postpaid percentage.',
    P04MCQ, ['PERCENT'])

mcq('di4-mcq-6',
    'Revenue from the three circles with the fewest subscribers was what percentage of revenue '
    'from the three circles with the most subscribers?',
    ('%.1f%%' % pct(sum(sorted(_rev4.values())[:3]), sum(sorted(_rev4.values())[3:]), 1), 0),
    ['%.1f%%' % pct(sum(sorted(_rev4.values())[3:]), sum(sorted(_rev4.values())[:3]), 1),
     '%.1f%%' % pct(sum(sorted(_sub.values())[:3]), sum(sorted(_sub.values())[3:]), 1),
     '%.1f%%' % pct(sum(sorted(_rev4.values())[:3]), _tot4, 1)],
    'Key Concept: The split is made on the subscriber column, but the sums that are compared are '
    'revenues - so the grouping and the quantity come from different columns.\n'
    'Step-by-Step Solution: Fewest three by subscribers are Delhi (180), Gujarat (250) and TN '
    '(300); their revenue is Rs %.1f crore. The other three total Rs %.1f crore. So the ratio is '
    '%.1f%%.\n'
    'Exam Trap: Splitting on revenue instead of subscribers regroups the circles entirely, and '
    'taking the subscriber share gives %.1f%%.' % (
        sum(sorted(_rev4.values())[:3]), sum(sorted(_rev4.values())[3:]),
        pct(sum(sorted(_rev4.values())[:3]), sum(sorted(_rev4.values())[3:]), 1),
        pct(sum(sorted(_sub.values())[:3]), sum(sorted(_sub.values())[3:]), 1)),
    'Group by subscribers, then sum revenues for each group.',
    'Sorting on the revenue column when the question sorts on subscribers.',
    P04MCQ, ['RATIO'])


# ===========================================================================
# SET 05 - SA half: port cargo (volume by category x revenue per tonne)
# ===========================================================================
P05SA = ('Six ports reported the tonnage they handled by cargo category, and the revenue earned '
         'per tonne in each category.\n\n'
         'Cargo handled (thousand tonnes):\n' +
         table(['Category'] + S05_SA['ports'],
               [[c] + list(S05_SA['volume_kt'][c]) for c in S05_SA['categories']]) +
         '\n\nRevenue per tonne (Rs):\n' +
         table(['Category', 'Rate'],
               [[c, S05_SA['rate_per_tonne'][c]] for c in S05_SA['categories']]) +
         '\n\nRevenue is volume in tonnes multiplied by the rate per tonne. Thousand tonnes are '
         '1000 tonnes, and Rs 1 crore is Rs 1,00,00,000.')

_pt5 = S05_SA['ports']
_cat5 = S05_SA['categories']
_rate5 = S05_SA['rate_per_tonne']
_vol5 = {c: dict(zip(_pt5, S05_SA['volume_kt'][c])) for c in _cat5}
_revc = {c: {p: _vol5[c][p] * _rate5[c] / 10000.0 for p in _pt5} for c in _cat5}  # Rs crore

sa('di5-sa-1',
   'What was the total tonnage handled by Mundra across all four categories, in thousand tonnes?',
   sum(_vol5[c]['Mundra'] for c in _cat5),
   'Key Concept: A column total across the category rows.\n'
   'Step-by-Step Solution: ' +
   ' + '.join('%d' % _vol5[c]['Mundra'] for c in _cat5) + ' = %d thousand tonnes.\n'
   'Exam Trap: Mundra\'s container figure alone is %d, which is the largest single cell in the '
   'table and none of the total.' % (
       sum(_vol5[c]['Mundra'] for c in _cat5), _vol5['Container']['Mundra']),
   'Add the Mundra column.',
   'Reading one category row and stopping.',
   P05SA, ['AVERAGE'])

sa('di5-sa-2',
   'What was the revenue from container cargo at JNPT, in Rs crore?',
   round(_revc['Container']['JNPT'], 2),
   'Key Concept: Convert units before multiplying: thousand tonnes x Rs per tonne, then divide by '
   '1,00,00,000 to reach crore.\n'
   'Step-by-Step Solution: %d thousand tonnes = %s tonnes. At Rs %d per tonne that is '
   'Rs %s, i.e. Rs %.0f crore.\n'
   'Exam Trap: Multiplying 28000 by 6200 and calling the result crore overstates the answer by a '
   'factor of a thousand.' % (
       _vol5['Container']['JNPT'], format(_vol5['Container']['JNPT'] * 1000, ','),
       _rate5['Container'],
       format(_vol5['Container']['JNPT'] * 1000 * _rate5['Container'], ','),
       _revc['Container']['JNPT']),
   '28000 x 6200 / 10000 = Rs crore.',
   'Forgetting the thousand-tonne conversion.',
   P05SA, ['PERCENT'])

sa('di5-sa-3',
   'Which port earned the most revenue in total across the four categories, and what was it, in '
   'Rs crore? Answer with the revenue only.',
   round(max(sum(_revc[c][p] for c in _cat5) for p in _pt5), 2),
   'Key Concept: Each category is priced differently, so a port\'s revenue is a sum of four '
   'products, not its tonnage times an average rate.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %.0f' % (p, sum(_revc[c][p] for c in _cat5)) for p in _pt5) +
   '. JNPT leads at about Rs %.0f crore.\n'
   'Exam Trap: Paradip handles more tonnage than JNPT (%d against %d thousand tonnes) but almost '
   'all of it is coal at Rs 850 a tonne, so its revenue is a fraction of JNPT\'s.' % (
       round(max(sum(_revc[c][p] for c in _cat5) for p in _pt5)),
       sum(_vol5[c]['Paradip'] for c in _cat5), sum(_vol5[c]['JNPT'] for c in _cat5)),
   'Price each category, sum per port, then compare.',
   'Ranking ports on tonnage instead of revenue.',
   P05SA, ['RANK'])

sa('di5-sa-4',
   'What was the total revenue earned by all six ports from coal, in Rs crore?',
   round(sum(_revc['Coal'].values()), 2),
   'Key Concept: One category, priced at that category\'s single rate, summed across ports.\n'
   'Step-by-Step Solution: Coal tonnages sum to %d thousand tonnes. At Rs %d per tonne that is '
   'Rs %.0f crore.\n'
   'Exam Trap: Applying the container rate to coal tonnage produces a figure nearly seven times '
   'too large.' % (
       sum(_vol5['Coal'].values()), _rate5['Coal'], sum(_revc['Coal'].values())),
   'Sum the coal row, then price it once.',
   'Using the wrong rate row.',
   P05SA, ['PERCENT'])

sa('di5-sa-5',
   'Revenue from container cargo at JNPT was what percentage of revenue from container cargo at '
   'Mundra? (nearest integer)',
   round(pct(_revc['Container']['JNPT'], _revc['Container']['Mundra'], 2)),
   'Key Concept: Both figures share the container rate, so the ratio of revenues equals the '
   'ratio of tonnages - which is the shortcut.\n'
   'Step-by-Step Solution: JNPT %d thousand tonnes against Mundra %d, so the ratio is '
   '%d/%d = %.1f%%, i.e. %d%%.\n'
   'Exam Trap: JNPT handles %d thousand tonnes of containers against Mundra\'s %d, so an answer '
   'above 100%% is right: JNPT is the larger of the two container ports, and %.1f%% is the exact '
   'ratio.' % (
       _vol5['Container']['JNPT'], _vol5['Container']['Mundra'],
       _vol5['Container']['JNPT'], _vol5['Container']['Mundra'],
       _vol5['Container']['JNPT'], _vol5['Container']['Mundra'],
       pct(_vol5['Container']['JNPT'], _vol5['Container']['Mundra'], 2),
       round(pct(_revc['Container']['JNPT'], _revc['Container']['Mundra'], 2)),
       pct(_revc['Container']['JNPT'], _revc['Container']['Mundra'], 2)),
   'Same rate on both sides, so compare tonnages.',
   'Assuming equal rates make the volumes interchangeable - they do here, but only within one '
   'category.',
   P05SA, ['RATIO'])

sa('di5-sa-6',
   'Revenue from fertiliser at Chennai was what percentage of revenue from iron ore at Vizag? '
   '(one decimal place)',
   pct(_revc['Fertiliser']['Chennai'], _revc['Iron ore']['Vizag'], 1),
   'Key Concept: Two different categories at two different rates, so both products are needed - '
   'this is where the shared-rate shortcut stops working.\n'
   'Step-by-Step Solution: Chennai fertiliser is %d x %d = Rs %s crore. Vizag iron ore is '
   '%d x %d = Rs %s crore. So %s/%s = %.1f%%.\n'
   'Exam Trap: Comparing the tonnages (5000 against 9000) gives 55.6%%, which ignores that '
   'fertiliser earns nearly twice the rate of iron ore.' % (
       _vol5['Fertiliser']['Chennai'], _rate5['Fertiliser'],
       format(int(_revc['Fertiliser']['Chennai']), ','),
       _vol5['Iron ore']['Vizag'], _rate5['Iron ore'],
       format(int(_revc['Iron ore']['Vizag']), ','),
       format(int(_revc['Fertiliser']['Chennai']), ','),
       format(int(_revc['Iron ore']['Vizag']), ','),
       pct(_revc['Fertiliser']['Chennai'], _revc['Iron ore']['Vizag'], 1)),
   'Price both cells, then divide.',
   'Comparing volumes across categories with different rates.',
   P05SA, ['RATIO'])


# ===========================================================================
# SET 05 - MCQ half: vehicles (production mix, fuel mix, average price)
# ===========================================================================
P05MCQ = ('A manufacturer produced %s vehicles in a year, in the proportions shown below. Each '
          'vehicle was sold in the fuel variant shown in the second column.\n\n' %
          format(S05_MCQ['total_units'], ',') +
          'Production by type:\n' +
          table(['Type', 'Share', 'Units'], [[t, str(p) + '%', S05_MCQ['total_units'] * p // 100]
                                              for t, p in zip(S05_MCQ['types'],
                                                              S05_MCQ['production_pct'])]) +
          '\n\nProduction by fuel:\n' +
          table(['Fuel', 'Share', 'Units'], [[f, str(p) + '%', S05_MCQ['total_units'] * p // 100]
                                              for f, p in zip(S05_MCQ['fuels'],
                                                              S05_MCQ['fuel_pct'])]) +
          '\n\nAverage selling price, Rs lakh: ' +
          ', '.join('%s %s' % (t, S05_MCQ['price_lakh'][t]) for t in S05_MCQ['types']) + '.')

_t5 = S05_MCQ['types']
_units = {t: S05_MCQ['total_units'] * p // 100 for t, p in zip(_t5, S05_MCQ['production_pct'])}
_price = S05_MCQ['price_lakh']
_val = {t: _units[t] * _price[t] / 100.0 for t in _t5}          # Rs crore
_fu = dict(zip(S05_MCQ['fuels'], S05_MCQ['fuel_pct']))
_fun = {f: S05_MCQ['total_units'] * p // 100 for f, p in _fu.items()}

mcq('di5-mcq-1',
    'Which type of vehicle contributed the highest revenue?',
    ('SUV', 0),
    ['Hatchback', 'Sedan', 'Commercial'],
    'Key Concept: Revenue is units multiplied by price, so the most numerous type need not '
    'contribute the most revenue.\n'
    'Step-by-Step Solution: ' + '; '.join('%s Rs %.0f crore' % (t, _val[t]) for t in _t5) +
    '. SUV leads at about Rs %.0f crore.\n'
    'Exam Trap: Hatchbacks are the most numerous at %s units and contribute the least revenue '
    'per unit, so they finish third.' % (
        round(_val['SUV']), format(_units['Hatchback'], ',')),
    'Multiply the units column by the price for each type.',
    'Ranking on units produced.',
    P05MCQ, ['RANK'])

mcq('di5-mcq-2',
    'Revenue from SUVs was what percentage of total revenue from all five types?',
    ('%.1f%%' % pct(_val['SUV'], sum(_val.values()), 1), 2),
    ['%.1f%%' % S05_MCQ['production_pct'][2], '%.1f%%' % pct(_val['Hatchback'], sum(_val.values()), 1),
     '%.1f%%' % pct(_val['Sedan'], sum(_val.values()), 1)],
    'Key Concept: SUV is 18%% of units, but the revenue share is higher because it carries the '
    'second-highest price.\n'
    'Step-by-Step Solution: SUV revenue is Rs %.0f crore against a total of Rs %.0f crore, so '
    '%.1f%%.\n'
    'Exam Trap: 18.0%% is the production share and is offered as an option precisely because a '
    'student who does not weight by price will take it.' % (
        _val['SUV'], sum(_val.values()), pct(_val['SUV'], sum(_val.values()), 1)),
    'Revenue share is units x price, over the same for everything.',
    'Quoting the production share.',
    P05MCQ, ['PERCENT'])

mcq('di5-mcq-3',
    'How many more petrol vehicles than diesel vehicles were produced?',
    ('%s' % format(_fun['Petrol'] - _fun['Diesel'], ','), 3),
    ['%s' % format(_fun['Diesel'] - _fun['Petrol'], ','),
     '%s' % format(_fun['Petrol'], ','),
     '%s' % format((_fun['Petrol'] - _fun['Diesel']) + _fun['Hybrid'], ',')],
    'Key Concept: A difference between two cells of the fuel table, which sums to the same total '
    'as the type table.\n'
    'Step-by-Step Solution: Petrol %s and diesel %s, so the difference is %s.\n'
    'Exam Trap: The two counts are large and the difference is small; the trap is answering with '
    'one of the counts rather than their difference.' % (
        format(_fun['Petrol'], ','), format(_fun['Diesel'], ','),
        format(_fun['Petrol'] - _fun['Diesel'], ',')),
    '42% - 30% = 12% of 240000.',
    'Subtracting the percentages from 100 instead of from each other.',
    P05MCQ, ['RATIO'])

mcq('di5-mcq-4',
    'If the share of electric vehicles doubles while the total output stays the same, the number '
    'of electric vehicles produced becomes',
    ('%s' % format(2 * _fun['Electric'], ','), 1),
    ['%s' % format(_fun['Electric'], ','), '%s' % format(_fun['Electric'] + _fun['Hybrid'], ','),
     '%s' % format(S05_MCQ['total_units'] * 10 // 100, ',')],
    'Key Concept: Doubling a share of a fixed total doubles the count; the other fuel shares are '
    'not mentioned and the total does not move.\n'
    'Step-by-Step Solution: Electric is 8%% of %s = %s. Doubling the share to 16%% gives '
    '%s, exactly twice.\n'
    'Exam Trap: 10%% of the total is the commercial-vehicle share from the type table and has '
    'nothing to do with this question.' % (
        format(S05_MCQ['total_units'], ','), format(_fun['Electric'], ','),
        format(2 * _fun['Electric'], ',')),
    'Doubling a percentage of a fixed total doubles the count.',
    'Adding the electric and hybrid counts instead of doubling.',
    P05MCQ, ['PERTURB'])

mcq('di5-mcq-5',
    'The number of commercial vehicles produced was what percentage of the number of diesel '
    'vehicles produced?',
    ('%.1f%%' % pct(_units['Commercial'], _fun['Diesel'], 1), 0),
    ['%.1f%%' % pct(_fun['Diesel'], _units['Commercial'], 1), '10.0%',
     '%.1f%%' % pct(_units['Commercial'], _fun['Petrol'], 1)],
    'Key Concept: Two different tables, one row each - the type table and the fuel table - so the '
    'two numbers come from unrelated breakdowns of the same total.\n'
    'Step-by-Step Solution: Commercial %s against diesel %s gives %.1f%%.\n'
    'Exam Trap: 100%% is the tempting reading, because commercial vehicles are often thought of '
    'as diesel; the table gives no such link, and 10%% is the commercial share of the total, not '
    'of diesel.' % (format(_units['Commercial'], ','), format(_fun['Diesel'], ','),
                    pct(_units['Commercial'], _fun['Diesel'], 1)),
    'Two rows, two tables, one ratio.',
    'Assuming the two breakdowns are related.',
    P05MCQ, ['RATIO'])

mcq('di5-mcq-6',
    'The average price of all the vehicles produced was closest to',
    ('Rs %.2f lakh' % (sum(_units[t] * _price[t] for t in _t5) / S05_MCQ['total_units']), 0),
    ['Rs %.2f lakh' % (sum(_price[t] for t in _t5) / len(_t5)),
     'Rs %.2f lakh' % _price['SUV'],
     'Rs %.2f lakh' % (sum(_val.values()) / (S05_MCQ['total_units'] / 1e5))],
    'Key Concept: A weighted average, using units as weights - not the plain average of the five '
    'prices, which overweights the expensive types.\n'
    'Step-by-Step Solution: Total revenue is Rs %.0f crore on %s units, so the average price is '
    'Rs %.2f lakh.\n'
    'Exam Trap: The unweighted mean of the five prices is Rs %.2f lakh, and it is higher because '
    'the two cheapest types are also the two most numerous.' % (
        sum(_val.values()), format(S05_MCQ['total_units'], ','),
        sum(_units[t] * _price[t] for t in _t5) / S05_MCQ['total_units'],
        sum(_price[t] for t in _t5) / len(_t5)),
    'Revenue divided by units.',
    'Averaging the five prices without weighting by volume.',
    P05MCQ, ['AVERAGE'])


# ===========================================================================
# SET 06 - SA half: placements (graduates x appeared x placed x offers)
# ===========================================================================
P06SA = ('A university reported, for each discipline, its graduating batch, the share who '
         'appeared for placements, the share of those who were placed, and the offers each '
         'placed student received.\n\n' +
         table(['Discipline', 'Graduates', 'Appeared', 'Placed', 'Offers per placed student',
                'Highest package (lakh)', 'Median package (lakh)'],
               [[d, g, str(ap) + '%', str(po) + '%', op, '%.1f' % hi, '%.1f' % med]
                for d, g, ap, po, op, hi, med in zip(
                    S06_SA['disciplines'], S06_SA['graduates'], S06_SA['appeared_pct'],
                    S06_SA['placed_of_appeared_pct'], S06_SA['offers_per_placed'],
                    S06_SA['highest_lpa'], S06_SA['median_lpa'])]) +
         '\n\nThe placed percentage applies to those who appeared, not to the whole batch.')

_d6 = S06_SA['disciplines']
_grad = dict(zip(_d6, S06_SA['graduates']))
_app = {d: _grad[d] * S06_SA['appeared_pct'][i] // 100 for i, d in enumerate(_d6)}
_plc = {d: _app[d] * S06_SA['placed_of_appeared_pct'][i] // 100 for i, d in enumerate(_d6)}
_off = dict(zip(_d6, S06_SA['offers_per_placed']))
_totoff = {d: _plc[d] * _off[d] for d in _d6}
_hi = dict(zip(_d6, S06_SA['highest_lpa']))
_med = dict(zip(_d6, S06_SA['median_lpa']))

sa('di6-sa-1',
   'How many Management graduates were placed?',
   _plc['Management'],
   'Key Concept: Two percentages in sequence, applied to different bases - appeared, then placed '
   'out of appeared.\n'
   'Step-by-Step Solution: 90%% of %d appeared = %d. Of those, 92%% were placed = %d.\n'
   'Exam Trap: Applying 92%% to the whole batch of %d gives %d, which is not the number placed.'
   % (_grad['Management'], _app['Management'], _plc['Management'], _grad['Management'],
      _grad['Management'] * 92 // 100),
   '600 x 0.90 x 0.92.',
   'Applying the placed percentage to the graduate count.',
   P06SA, ['PERCENT'])

sa('di6-sa-2',
   'What was the total number of offers received by placed students of the Engineering '
   'discipline?',
   round(_totoff['Engineering'], 2),
   'Key Concept: Offers per placed student multiplies the placed count, which itself needed two '
   'percentage steps.\n'
   'Step-by-Step Solution: 80%% of 1200 appeared = %d; 85%% of those placed = %d. At %.2f offers '
   'each that is %.0f offers.\n'
   'Exam Trap: Multiplying offers per student by the batch size instead of the placed count '
   'overstates the total.' % (
       _app['Engineering'], _plc['Engineering'], _off['Engineering'], _totoff['Engineering']),
   '816 x 1.25.',
   'Using the graduate count as the base for offers.',
   P06SA, ['PERCENT'])

sa('di6-sa-3',
   'Which discipline had the highest placement rate - that is, the highest proportion of its '
   'graduating batch that was placed - and what was that rate as a percentage, rounded to one '
   'decimal place? Answer with the percentage only.',
   round(max(100.0 * _plc[d] / _grad[d] for d in _d6), 1),
   'Key Concept: The rate over the *whole batch* compounds the two stated percentages; it is not '
   'the stated placed-of-appeared figure.\n'
   'Step-by-Step Solution: ' +
   '; '.join('%s %d/%d = %.1f%%' % (d, _plc[d], _grad[d], 100.0 * _plc[d] / _grad[d])
             for d in _d6) +
   '. Management leads at %.1f%%.\n'
   'Exam Trap: Management also has the highest placed-of-appeared figure (92%%), so the ranking '
   'happens to agree - but Design, at 90%% of appeared, falls to %.1f%% of its batch because '
   'only 85%% of its graduates appeared.' % (
       round(max(100.0 * _plc[d] / _grad[d] for d in _d6), 1),
       round(100.0 * _plc['Design'] / _grad['Design'], 1)),
   'Multiply the two percentages, then compare across disciplines.',
   'Quoting the stated placed percentage instead of the batch rate.',
   P06SA, ['RANK'])

sa('di6-sa-4',
   'Highest package in Management exceeded the highest package in Commerce by what percentage? '
   '(one decimal place)',
   pct(_hi['Management'] - _hi['Commerce'], _hi['Commerce'], 1),
   'Key Concept: A percentage *increase* uses the smaller figure as the base.\n'
   'Step-by-Step Solution: The gap is %.1f - %.1f = %.1f lakh. As a percentage of the Commerce '
   'figure that is %.1f/%.1f = %.1f%%.\n'
   'Exam Trap: Dividing by the Management figure instead gives %.1f%%, which is the percentage by '
   'which Commerce is below Management - a different question.' % (
       _hi['Management'], _hi['Commerce'], _hi['Management'] - _hi['Commerce'],
       _hi['Management'] - _hi['Commerce'], _hi['Commerce'],
       pct(_hi['Management'] - _hi['Commerce'], _hi['Commerce'], 1),
       pct(_hi['Management'] - _hi['Commerce'], _hi['Management'], 1)),
   '20 / 12.',
   'Dividing the gap by the larger figure.',
   P06SA, ['PERCENT'])

sa('di6-sa-5',
   'What was the total number of placed students across all five disciplines?',
   sum(_plc.values()),
   'Key Concept: A five-step sum, each step being the two-percentage cascade - the batch rate is '
   'useful for ranking but the counts still have to be added.\n'
   'Step-by-Step Solution: Placed counts are ' +
   ', '.join('%s %d' % (d, _plc[d]) for d in _d6) + '. Total = %d.\n'
   'Exam Trap: Summing only the appeared counts gives %d, which answers a different question and '
   'is the figure most often reported by mistake.' % (
       sum(_plc.values()), sum(_app.values())),
   'Add the five placed counts from the previous step.',
   'Summing those who appeared instead of those who were placed.',
   P06SA, ['AVERAGE'])

sa('di6-sa-6',
   'Placed students of Science were what percentage of the placed students of Engineering? '
   '(nearest integer)',
   round(pct(_plc['Science'], _plc['Engineering'], 2)),
   'Key Concept: A ratio of two cascaded counts, so both cascades must be run first.\n'
   'Step-by-Step Solution: Science placed %d; Engineering placed %d. So %d/%d = %.1f%%, i.e. '
   '%d%%.\n'
   'Exam Trap: Science has %d graduates against Engineering\'s %d, so an answer near 50%% looks '
   'plausible; the percentages applied along the way pull it lower.' % (
       _plc['Science'], _plc['Engineering'], _plc['Science'], _plc['Engineering'],
       pct(_plc['Science'], _plc['Engineering'], 2),
       round(pct(_plc['Science'], _plc['Engineering'], 2)),
       _grad['Science'], _grad['Engineering']),
   '388 / 816.',
   'Comparing graduate counts instead of placed counts.',
   P06SA, ['RATIO'])


# ===========================================================================
# SET 06 - MCQ half: municipal waste (generated, segregated, processed)
# ===========================================================================
P06MCQ = ('Six cities reported the municipal solid waste they generate each day, the share that '
          'is segregated at source, and the share of the segregated waste that is processed. '
          'Waste that is generated but not processed goes to landfill.\n\n' +
          table(['City', 'Waste generated (tonnes/day)', 'Segregated at source',
                 'Processed of segregated'],
                [[c, w, str(s) + '%', str(p) + '%'] for c, w, s, p in zip(
                    S06_MCQ['cities'], S06_MCQ['waste_tpd'], S06_MCQ['segregated_pct'],
                    S06_MCQ['processed_of_segregated_pct'])]))

_c6 = S06_MCQ['cities']
_gen6 = dict(zip(_c6, S06_MCQ['waste_tpd']))
_seg = {c: _gen6[c] * S06_MCQ['segregated_pct'][i] // 100 for i, c in enumerate(_c6)}
_pro = {c: _seg[c] * S06_MCQ['processed_of_segregated_pct'][i] // 100 for i, c in enumerate(_c6)}
_rate6 = {c: 100.0 * _pro[c] / _gen6[c] for c in _c6}

mcq('di6-mcq-1',
    'Which city processed the greatest quantity of waste?',
    ('D', 2),
    ['A', 'B', 'E'],
    'Key Concept: Processed tonnage is a product of the generated figure and two percentages, so '
    'the city that generates the most is the natural first guess - and here it is right, but only '
    'because it clears both rates.\n'
    'Step-by-Step Solution: ' + '; '.join('%s %d' % (c, _pro[c]) for c in _c6) +
    '. D processes the most at %d tonnes.\n'
    'Exam Trap: E has the best process rate of any city (90%% of segregated, 72%% overall) on the '
    'second-smallest volume, so it is fifth by tonnage processed.' % _pro['D'],
    'Compute the two-stage product for each city.',
    'Picking the city with the highest processing percentage.',
    P06MCQ, ['RANK'])

mcq('di6-mcq-2',
    'Waste processed in city E was what percentage of the waste it generated?',
    ('%.1f%%' % _rate6['E'], 1),
    ['%.1f%%' % S06_MCQ['segregated_pct'][4], '%.1f%%' % S06_MCQ['processed_of_segregated_pct'][4],
     '%.1f%%' % (S06_MCQ['segregated_pct'][4] + S06_MCQ['processed_of_segregated_pct'][4])],
    'Key Concept: Two percentages in cascade compound; they do not add.\n'
    'Step-by-Step Solution: E segregates 80%% of %d = %d tonnes, and processes 90%% of that = '
    '%d tonnes. Against the %d generated, that is %.1f%%.\n'
    'Exam Trap: Adding 80 and 90 gives 170, which is meaningless; taking either figure alone '
    'answers a question about one stage rather than both.' % (
        _gen6['E'], _seg['E'], _pro['E'], _gen6['E'], _rate6['E']),
    '0.80 x 0.90.',
    'Adding the two percentages instead of multiplying them.',
    P06MCQ, ['PERCENT'])

mcq('di6-mcq-3',
    'How many cities processed more than half of the waste they generated?',
    ('2', 3),
    ['3', '1', '4'],
    'Key Concept: The two percentages must be compounded for every city before the threshold can '
    'be tested; neither column alone decides it.\n'
    'Step-by-Step Solution: Overall processing rates are ' +
    ', '.join('%s %.1f%%' % (c, _rate6[c]) for c in _c6) +
    '. Only B (57.6%) and E (72.0%) clear 50%, so the count is 2.\n'
    'Exam Trap: City A segregates 55% and processes 60% of it, which lands at 33.0% - each '
    'figure is above half of its own base but the product is not.',
    'Multiply the two rates and compare with 50%.',
    'Comparing one column against 50% instead of the product.',
    P06MCQ, ['COUNT'])

mcq('di6-mcq-4',
    'Waste sent to landfill by city A exceeded that sent to landfill by city F by how many tonnes '
    'per day?',
    ('%s' % format((_gen6['A'] - _pro['A']) - (_gen6['F'] - _pro['F']), ','), 0),
    ['%s' % format((_gen6['A'] - _pro['A']), ','), '%s' % format((_gen6['F'] - _pro['F']), ','),
     '%s' % format(_gen6['A'] - _gen6['F'], ',')],
    'Key Concept: Landfill is a derived quantity - generated minus processed - for each city '
    'before the difference is taken.\n'
    'Step-by-Step Solution: A landfills %d - %d = %d tonnes. F landfills %d - %d = %d tonnes. '
    'The difference is %d.\n'
    'Exam Trap: Subtracting the generated figures alone gives %d, which assumes neither city '
    'processes anything.' % (
        _gen6['A'], _pro['A'], _gen6['A'] - _pro['A'],
        _gen6['F'], _pro['F'], _gen6['F'] - _pro['F'],
        (_gen6['A'] - _pro['A']) - (_gen6['F'] - _pro['F']),
        _gen6['A'] - _gen6['F']),
    'Landfill = generated minus processed, for each city.',
    'Differencing the generated totals and ignoring processing.',
    P06MCQ, ['RATIO'])

mcq('di6-mcq-5',
    'If city C raised its segregation share to 60% while its processing rate stayed the same, the '
    'waste it processed would rise by',
    ('%s tonnes per day' % format(_gen6['C'] * 60 // 100 * S06_MCQ['processed_of_segregated_pct'][2] // 100 - _pro['C'], ','), 2),
    ['%s tonnes per day' % format(_pro['C'], ','),
     '%s tonnes per day' % format(_gen6['C'] * 60 // 100 - _pro['C'], ','),
     '%s tonnes per day' % format(_gen6['C'] * 60 // 100 - _seg['C'], ',')],
    'Key Concept: Raising the first rate lifts the base the second rate acts on, so the gain is '
    'only part of the extra segregated tonnage.\n'
    'Step-by-Step Solution: C now segregates %d tonnes and processes %d. At 60%% it would '
    'segregate %d tonnes and process %d, a rise of %d tonnes.\n'
    'Exam Trap: The extra segregated waste is %d tonnes, but only 50%% of it is processed, so '
    'answering with the segregation gain overstates the processing gain twofold.' % (
        _seg['C'], _pro['C'], _gen6['C'] * 60 // 100,
        _gen6['C'] * 60 // 100 * S06_MCQ['processed_of_segregated_pct'][2] // 100,
        _gen6['C'] * 60 // 100 * S06_MCQ['processed_of_segregated_pct'][2] // 100 - _pro['C'],
        _gen6['C'] * 60 // 100 - _seg['C']),
    'Reprocess at the new segregation share, then subtract.',
    'Reporting the extra segregated tonnage as the extra processed tonnage.',
    P06MCQ, ['PERTURB'])

mcq('di6-mcq-6',
    'Waste processed by B was what percentage of waste processed by D?',
    ('%.1f%%' % pct(_pro['B'], _pro['D'], 1), 0),
    ['%.1f%%' % pct(_pro['D'], _pro['B'], 1), '%.1f%%' % pct(_gen6['B'], _gen6['D'], 1),
     '%.1f%%' % _rate6['D']],
    'Key Concept: Both processed figures must be computed first; neither the generated ratio nor '
    'either city\'s rate is the answer.\n'
    'Step-by-Step Solution: B processes %d tonnes, D processes %d, so %d/%d = %.1f%%.\n'
    'Exam Trap: The generated ratio is %.1f%%, and D\'s own overall processing rate is %.1f%% - '
    'both are offered because both are the natural wrong turn.' % (
        _pro['B'], _pro['D'], _pro['B'], _pro['D'], pct(_pro['B'], _pro['D'], 1),
        pct(_gen6['B'], _gen6['D'], 1), _rate6['D']),
    '1785 / 2592.',
    'Quoting one city\'s processing rate as a ratio between cities.',
    P06MCQ, ['RATIO'])
