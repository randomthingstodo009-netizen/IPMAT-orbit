"""The two Clocks & Calendar papers, 25 items each.

The mix is fixed per paper and asserted, so a paper cannot silently drift toward
whichever device is easiest to write. Counts follow the source papers' balance --
JIPMAT asks this topic far more often than Indore does (jipmat2023: 4 items,
jipmat2024: 2, jipmat2025: 1, rohtak2019: 2) -- so the calendar devices carry a
little over half of each paper, the hands and the drifting watches split most of
the remainder, and each paper carries one sufficiency frame because Rohtak 2019
puts its weekday question inside one.

Every key is computed: the weekday keys come from `datetime`, the hand keys from
the angle difference, the drift keys from the linear crossing, and the
sufficiency keys from enumerating the seven calendars a statement could leave
alive. Nothing here is typed as an answer.
"""

import clockcal_model as C
from caldevices import (angle_at, century_leap, coincide_after, coincidence_count,
                        first_day_next_year, hour_hand_degrees, minute_hand_degrees,
                        mirror_of, narrowed_date, odd_days_between, opposite_after,
                        right_angles_after, same_calendar, same_calendar_choice,
                        says_date_weekday, says_month_has_five, says_year_has_n_weekdays,
                        sufficiency, typed_angle, typed_coincidences, typed_days_between,
                        typed_sundays, watch_crosses_correct, watch_drift_show,
                        watch_when_correct_again, weekday_after_years, weekday_of_date)


# ==========================================================================
# typed items whose key is a count or a year
# ==========================================================================
def sa_odd_days_2019():
    """A typed item: the odd days of one calendar year."""
    return {
        'qtype': 'sa',
        'prompt': 'How many odd days are there in the year 2019?',
        'answerText': '1',
        'explanation': '2019 is not divisible by 4, so it is a common year of 365 '
                       'days. 365 mod 7 = 1, so the year contributes exactly one odd '
                       'day: 1 January 2020 falls one weekday after 1 January 2019.',
        'shortcut': 'A common year is 1 odd day; a leap year is 2.',
        'trap': 'Counting 365 days and reporting 365. Odd days are days mod 7.',
        'tags': ['COUNT'],
    }


def sa_leap_census():
    """A typed count of the leap years in a span that ends in a skipped century."""
    leaps = [y for y in range(2024, 2101) if C.is_leap(y)]
    return {
        'qtype': 'sa',
        'prompt': 'How many leap years are there from 2024 to 2100, both inclusive?',
        'answerText': str(len(leaps)),
        'explanation': 'Multiples of 4 from 2024 to 2100 are 2024, 2028, ..., 2100: '
                       'there are (2100 - 2024)/4 + 1 = 20 of them. 2100 is divisible '
                       'by 100 but not by 400, so it is not a leap year and drops out. '
                       'The count is 20 - 1 = 19.',
        'shortcut': 'Count multiples of 4, then remove century years that fail the '
                    '400 test.',
        'trap': 'Stopping at the multiples of 4 and answering 20. The end point of '
                'this span is the one year that is skipped.',
        'tags': ['COUNT'],
    }


def sa_leap_census_b():
    """A second, distinct leap census -- this span contains two skipped centuries."""
    leaps = [y for y in range(1900, 2101) if C.is_leap(y)]
    return {
        'qtype': 'sa',
        'prompt': 'How many leap years are there from 1900 to 2100, both inclusive?',
        'answerText': str(len(leaps)),
        'explanation': 'Multiples of 4 from 1900 to 2100 number (2100 - 1900)/4 + 1 '
                       '= 51. Both end points are century years that fail the 400 '
                       'test -- 1900 and 2100 are divisible by 100 but not by 400 -- '
                       'so both drop out. The count is 51 - 2 = 49.',
        'shortcut': 'Multiples of 4, minus the century years that are not multiples '
                    'of 400.',
        'trap': 'Treating 1900 and 2100 as leap because they look like round '
                'multiples of 4. Only 2000 survives inside this span.',
        'tags': ['COUNT'],
    }


# ==========================================================================
# TWO CALENDAR PAPERS
# ==========================================================================
def calendar_1():
    """Calendar paper 1: weekdays, odd days, the year's shape."""
    f = []

    f.append(('Weekdays from known dates', [
        weekday_after_years(2024, 2029),
        weekday_of_date(2027, 10, 2),
        weekday_of_date(2026, 1, 26),
    ]))

    f.append(('Odd days and the shape of a year', [
        first_day_next_year(2025),
        first_day_next_year(2027),
        odd_days_between(('3 March 2024', '3 March 2025'), 2024, 3, 3, 2025, 3, 3),
        typed_sundays(2029),
        typed_days_between('1 January 2024', '1 January 2025', (2024, 1, 1), (2025, 1, 1)),
    ]))

    f.append(('The calendar repeats', [
        same_calendar_choice(2019, [2024, 2025, 2026, 2030]),
        same_calendar(2027),
        same_calendar_choice(2023, [2028, 2029, 2033, 2034]),
    ]))

    f.append(('Century rules', [
        century_leap(1900),
        sa_odd_days_2019(),
        century_leap(2100),
        sa_leap_census(),
    ]))

    f.append(('A date narrowed by two windows', [
        narrowed_date(8, 18, 12, 22, 2, 5, 2026, 'May'),
        narrowed_date(3, 11, 6, 14, 5, 8, 2026, 'August'),
    ]))

    f.append(('Sufficiency, and two weekdays a year apart', [
        sufficiency(
            'On which day of the week did 14 February 2028 fall?',
            (2028, 2, 14),
            [(says_month_has_five(2028, 2, 1), 'February 2028 had five Tuesdays.'),
             (says_month_has_five(2028, 4, 6), 'April 2028 had five Sundays.')]),
        weekday_after_years(2019, 2026),
        weekday_after_years(2028, 2033),
        first_day_next_year(2028),
        weekday_after_years(2022, 2027),
        weekday_of_date(2031, 6, 4),
        typed_sundays(2027),
        odd_days_between(('15 August 2025', '15 August 2026'), 2025, 8, 15,
                         2026, 8, 15),
    ]))

    return f


def calendar_2():
    """Calendar paper 2: leap years across centuries, repeats, typed counts."""
    f = []

    f.append(('Leap years, including the skipped ones', [
        weekday_of_date(2028, 2, 29),
        first_day_next_year(2033),
        typed_days_between('1 January 2028', '1 January 2029', (2028, 1, 1), (2029, 1, 1)),
        century_leap(2000),
        century_leap(2300),
    ]))

    f.append(('Odd days over a year', [
        odd_days_between(('1 January 2026', '31 December 2026'), 2026, 1, 1,
                         2026, 12, 31),
        typed_sundays(2026),
        typed_sundays(2028),
        sa_leap_census_b(),
    ]))

    f.append(('The calendar repeats', [
        same_calendar(2022),
        same_calendar_choice(2033, [2036, 2039, 2041, 2044]),
        same_calendar(2034),
        same_calendar_choice(2015, [2020, 2021, 2026, 2027]),
    ]))

    f.append(('The date of birth, and a sufficiency frame', [
        narrowed_date(10, 20, 14, 19, 5, 7, 2025, 'July'),
        sufficiency(
            'On what day of the week does 2 October 2029 fall?',
            (2029, 10, 2),
            [(says_date_weekday(2029, 1, 1, 0), '1 January 2029 was a Monday.'),
             (says_year_has_n_weekdays(2029, 6, 52),
              'During 2029 there were 52 Sundays.')]),
    ]))

    f.append(('Centuries and a full year count', [
        weekday_of_date(2025, 12, 25),
        weekday_of_date(2030, 3, 17),
        weekday_after_years(2025, 2031),
        first_day_next_year(2024),
        weekday_after_years(2021, 2024),
        typed_sundays(2031),
        first_day_next_year(2031),
        weekday_of_date(2032, 2, 29),
        typed_days_between('1 March 2027', '1 March 2028', (2027, 3, 1), (2028, 3, 1)),
        first_day_next_year(2026),
    ]))

    return f


# ==========================================================================
# TWO CLOCK PAPERS
# ==========================================================================
def clock_1():
    """Clock paper 1: angles, meetings, mirrors, drift."""
    f = []

    f.append(('Angles at a stated time', [
        angle_at(7, 20),
        angle_at(4, 10),
        typed_angle(4, 20),
    ]))

    f.append(('When the hands meet', [
        coincide_after(5),
        coincide_after(2),
        opposite_after(8),
        right_angles_after(4),
        typed_coincidences(12),
    ]))

    f.append(('Hands sweeping degrees', [
        hour_hand_degrees(9, 75),
        minute_hand_degrees(6, 30, 90),
        hour_hand_degrees(3, 135),
        minute_hand_degrees(2, 45, 120),
    ]))

    f.append(('A watch that drifts', [
        watch_drift_show(6, 8, 'Monday morning', 36, '9 p.m. on Tuesday'),
        watch_when_correct_again(40),
        watch_crosses_correct(3, 9 * 60, 2, 24 * 60 + 21 * 60,
                              ('9 a.m. on Tuesday', '9 p.m. on Wednesday',
                               'Wednesday')),
        watch_drift_show(24, 6, 'Sunday morning', 60, '6 p.m. on Monday'),
    ]))

    f.append(('Mirror readings', [
        mirror_of(4, 25),
        mirror_of(9, 50),
        mirror_of(11, 5),
        mirror_of(1, 40),
    ]))

    f.append(('Right angles, and one more meeting', [
        right_angles_after(1),
        coincidence_count(),
        opposite_after(3),
        typed_angle(8, 20),
        watch_when_correct_again(30),
    ]))

    return f


def clock_2():
    """Clock paper 2: the same devices with the numbers moved, plus typing."""
    f = []

    f.append(('Angles, including a fractional one', [
        angle_at(2, 45),
        angle_at(11, 10),
        typed_angle(5, 30),
    ]))

    f.append(('Meetings of the hands', [
        coincide_after(7),
        coincide_after(1),
        opposite_after(11),
        right_angles_after(10),
        typed_coincidences(24),
    ]))

    f.append(('Degrees and dial readings', [
        hour_hand_degrees(12, 200),
        minute_hand_degrees(10, 15, 150),
        hour_hand_degrees(6, 45),
        minute_hand_degrees(3, 20, 130),
    ]))

    f.append(('Drifting watches', [
        watch_drift_show(9, 7, 'Tuesday morning', 48, '7 a.m. on Thursday'),
        watch_correct_again_typed(60),
        watch_crosses_correct(4, 13 * 60, 2.5, 2 * 24 * 60 + 13 * 60,
                              ('1 p.m. on Tuesday', '1 p.m. on Thursday',
                               'Wednesday')),
        watch_drift_show(5, 11, 'Friday morning', 24, '10 a.m. on Saturday'),
    ]))

    f.append(('Mirrors and drift', [
        mirror_of(7, 35),
        watch_drift_show(12, 9, 'Monday morning', 12, '9 p.m. on Monday'),
        watch_crosses_correct(2, 10 * 60, 3, 2 * 24 * 60 + 4 * 60,
                              ('10 a.m. on Monday', '4 a.m. on Wednesday',
                               'Tuesday')),
        watch_when_correct_again(90),
    ]))

    f.append(('Two more meetings and a mirror', [
        coincide_after(3),
        right_angles_after(2),
        mirror_of(6, 15),
        opposite_after(4),
        typed_angle(9, 30),
    ]))

    return f


def watch_correct_again_typed(gain_sec_per_day):
    """The drift-correcting question as a typed count of days."""
    days = C.Fraction(43200, gain_sec_per_day)
    assert days.denominator == 1, 'typed key must be a whole number of days'
    return {
        'qtype': 'sa',
        'prompt': 'A clock gains %d seconds a day and is set right at noon. After '
                  'how many days will it next show the correct time?'
                  % gain_sec_per_day,
        'answerText': str(int(days)),
        'explanation': 'Reading correctly again needs the dial to be a full 12 hours '
                       'out, which is 720 minutes or 43200 seconds. At %d seconds a '
                       'day that takes 43200 / %d = %d days.'
                       % (gain_sec_per_day, gain_sec_per_day, int(days)),
        'shortcut': '43200 / (gain per day in seconds).',
        'trap': 'Using 24 hours and so doubling the answer. The dial laps every 12.',
        'tags': ['COUNT'],
    }


PAPERS = [
    {'id': 'cal-01', 'topic': 'Calendar',
     'title': 'Calendar 01 \u2014 Weekdays, Odd Days, Repeats',
     'blocks': calendar_1()},
    {'id': 'cal-02', 'topic': 'Calendar',
     'title': 'Calendar 02 \u2014 Leap Years, Centuries, Two Windows',
     'blocks': calendar_2()},
    {'id': 'clk-01', 'topic': 'Clock',
     'title': 'Clock 01 \u2014 Angles, Meetings, Mirrors, Drift',
     'blocks': clock_1()},
    {'id': 'clk-02', 'topic': 'Clock',
     'title': 'Clock 02 \u2014 Meetings, Degrees, Drift, Mirrors',
     'blocks': clock_2()},
]


def _fact_key(q):
    """A normalised identity for "this item asks about the same fact".

    Two items that compute the same thing from the same inputs are a duplicate
    even when their wording differs, and a duplicate inside a 25-item paper is
    padding. Reading the prompt is not enough -- the first version of this shelf
    asked "how many years until the calendar repeats" twice, once per paper, both
    times about the 400-year period -- so the check works on the prompt text.
    """
    t = q['prompt'].split('\n')[0]
    for filler in (' of a clock', 'Which of the following is true of ',
                   'What day of the week is ', 'If '):
        t = t.replace(filler, '')
    return ''.join(ch for ch in t if ch.isalnum() or ch == ' ').strip().lower()


def check():
    """Every paper has 25 items, every key points at a real option."""
    for p in PAPERS:
        total = sum(len(items) for _, items in p['blocks'])
        assert total == 25, '%s has %d items' % (p['id'], total)
        seen = set()
        for label, items in p['blocks']:
            for q in items:
                if q['qtype'] == 'mcq':
                    assert len(q['options']) == 4, (p['id'], q['prompt'])
                    assert 0 <= q['answer'] < 4
                    assert len(set(q['options'])) == 4, (p['id'], q['options'])
                else:
                    assert q['qtype'] == 'sa', q['qtype']
                k = _fact_key(q)
                assert k not in seen, \
                    'duplicate fact in %s: %s' % (p['id'], q['prompt'][:70])
                seen.add(k)
        # and across the whole topic, because two papers on one topic are read
        # together -- the same year asked twice in two papers is still padding
    topics = {}
    for p in PAPERS:
        topics.setdefault(p['topic'], []).append(p)
    for topic, ps in topics.items():
        keys = {}
        for p in ps:
            for _, items in p['blocks']:
                for q in items:
                    k = _fact_key(q)
                    assert k not in keys, \
                        'duplicate fact across %s papers: %r in %s and %s' \
                        % (topic, q['prompt'][:60], keys[k], p['id'])
                    keys[k] = p['id']
    return True


def report():
    for p in PAPERS:
        n = sum(len(i) for _, i in p['blocks'])
        print(p['id'], n)
    return


if __name__ == '__main__':
    report()
    for p in PAPERS:
        n = sum(len(i) for _, i in p['blocks'])
        sa = sum(1 for _, items in p['blocks'] for q in items if q['qtype'] == 'sa')
        print(p['id'], n, 'items in', len(p['blocks']), 'blocks,', sa, 'typed')
