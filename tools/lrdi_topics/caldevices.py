"""The 25 items of each Clocks & Calendar paper, keys computed by clockcal_model.

Archetypes and their frequency follow the source papers, not a wish list:

    rohtak2019   2 Clocks & Calendar     jipmat2023  4     jipmat2024  2
    rohtak2020   1                       jipmat2025  1     jipmat2026  0

so this shelf is the one place where JIPMAT, not Indore, sets the shape. Every
device below is one the papers actually used at least once: the weekday of a
date under a sufficiency frame, the year whose calendar repeats, hour-hand
degrees back to a clock time, hands coinciding / opposite / at right angles, a
watch that loses or gains uniformly, and a birth date narrowed by two remembered
windows.

A distractor is always the output of a specific wrong move, and the wrong moves
are the papers' own traps: forgetting the extra odd day of a leap year, counting
coincidences from 12 o'clock instead of from the hour named, and treating
"delayed by 1 minute an hour" as "1 minute a day".
"""

from fractions import Fraction
import calendar as _cal
import clockcal_model as C

WEEK = C.WEEK


# --------------------------------------------------------------------------
# item construction
# --------------------------------------------------------------------------
def _uniq(seq):
    out = []
    for x in seq:
        if x not in out:
            out.append(x)
    return out


def mcq(prompt, correct, wrongs, explanation, shortcut, trap, tags):
    """Four options with `correct` among them; the key is its index, located by text.

    Options are compared as text, never by position, so a wrong move that
    happens to produce the right string cannot masquerade as a distractor and
    neither can the reverse.

    The key position is rotated by a hash of the prompt. Without that, every item
    built from the same device (two weekday questions, two century questions)
    came out with the identical option list in the identical order, which makes
    two different questions look like one question asked twice -- and puts the
    answer in the same place twice in a row.
    """
    opts = _uniq([correct] + list(wrongs))
    assert len(opts) == 4, 'need 4 distinct options, got %r' % (opts,)
    assert opts.count(correct) == 1
    k = sum(ord(ch) * (i + 1) for i, ch in enumerate(prompt)) % 4
    if k:
        opts = opts[k:] + opts[:k]
    return {
        'qtype': 'mcq',
        'prompt': prompt,
        'options': opts,
        'answer': opts.index(correct),
        'explanation': explanation,
        'shortcut': shortcut,
        'trap': trap,
        'tags': tags,
    }


def sa(prompt, correct_text, explanation, shortcut, trap, tags):
    """A typed item: the key is a bare number the candidate can enter."""
    assert str(correct_text).strip().lstrip('-').replace('.', '', 1).isdigit(), \
        'typed key must be numeric: %r' % (correct_text,)
    return {
        'qtype': 'sa',
        'prompt': prompt,
        'answerText': str(correct_text),
        'explanation': explanation,
        'shortcut': shortcut,
        'trap': trap,
        'tags': tags,
    }


def _clock_string(total_minutes):
    """Fractional minutes after midnight -> 'H:MM a.m./p.m.'.

    Used only where the item genuinely spans a day boundary (a watch set on one
    day and read on another).
    """
    return C.fmt_clock(total_minutes)


def _dial(total_minutes):
    """A dial reading on a 12-hour face: '3:16', with minutes rounded to nearest.

    The clock-hand items all live inside one hour ("between 3 and 4 o'clock"), so
    printing a.m. would be wrong and printing a 24-hour value would be worse.
    """
    total = int(round(float(total_minutes))) % (12 * 60)
    h, m = divmod(total, 60)
    return '%d:%02d' % (h % 12 or 12, m)


def _wrong_stamps(correct_minutes, offsets):
    """Near-miss times carrying the a.m./p.m. stamp, for items that span days.

    No upper clamp here: a watch set on Monday and read on Tuesday legitimately
    runs past 1440 minutes after midnight, and clamping was silently emptying
    the option list.
    """
    out = []
    for d in offsets:
        v = correct_minutes + d
        if v >= 0:
            out.append(_clock_string(v))
    return out


def _wrong_times(correct_minutes, offsets):
    """Near-miss dial readings around a correct time, skipping duplicates.

    Dial arithmetic only: a distractor must be the same *kind* of answer as the
    key, so no stray a.m./p.m. can make a wrong option stand out on shape alone.
    """
    out = []
    for d in offsets:
        v = correct_minutes + d
        if 0 <= v < 24 * 60:
            out.append(_dial(v))
    return out


# ==========================================================================
# WEEKDAYS AND ODD DAYS
# ==========================================================================
def weekday_of_date(y, m, d):
    """'15 August 2024 was a Thursday' style, plus the year-on-year shift."""
    wd = C.weekday(y, m, d)
    ans = WEEK[wd]
    # wrong moves: shifting by +1 (forgot it is a leap year's second half),
    # +2 (counted the leap day twice), -1 (started the count at the wrong end)
    wrongs = [WEEK[(wd + k) % 7] for k in (2, 3, 5)]
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
              'August', 'September', 'October', 'November', 'December']
    return mcq(
        'What day of the week is %d %s %d?' % (d, months[m - 1], y),
        ans, wrongs,
        'Take the odd days from a known anchor. %d is %s in the Gregorian cycle: '
        'counting from 1 January 2001 (a Monday), %d days elapse before %d %s %d; '
        '%d mod 7 = %d, so it is %d day%s after a Monday, which is %s.'
        % (y, 'a leap year' if C.is_leap(y) else 'not a leap year',
           (C.datetime.date(y, m, d) - C.datetime.date(2001, 1, 1)).days,
           d, months[m - 1], y,
           (C.datetime.date(y, m, d) - C.datetime.date(2001, 1, 1)).days,
           (C.datetime.date(y, m, d) - C.datetime.date(2001, 1, 1)).days % 7,
           (C.datetime.date(y, m, d) - C.datetime.date(2001, 1, 1)).days % 7,
           '' if (C.datetime.date(y, m, d) - C.datetime.date(2001, 1, 1)).days % 7 == 1
           else 's', ans),
        'Odd days from a fixed anchor, then mod 7. Never recount the year from January.',
        'Counting the leap day when the date is before 29 February of that year.',
        ['DEDUCE'])


def weekday_after_years(y0, y1):
    """Same date, years apart -- the odd-day count between the two dates.

    The leap days that count are the 29 Februaries that fall *between* the two
    dates, not the leap years in the range. For 15 August 2024 to 15 August 2029
    that is one (29 February 2028), not two: 2024's extra day is behind us and
    2028's is ahead. Counting leap *years* gave the right answer here by luck and
    the wrong reasoning, which is worse than a wrong answer in a solution.
    """
    m, d = 8, 15
    a = WEEK[C.weekday(y0, m, d)]
    b = WEEK[C.weekday(y1, m, d)]
    start = C.datetime.date(y0, m, d)
    end = C.datetime.date(y1, m, d)
    leaps = 0
    for y in range(y0, y1 + 1):
        if C.is_leap(y):
            feb29 = C.datetime.date(y, 2, 29)
            if start < feb29 < end:
                leaps += 1
    days = (end - start).days
    odd = days % 7
    assert WEEK[(C.weekday(y0, m, d) + odd) % 7] == b, 'odd-day count disagrees'
    return mcq(
        'If 15 August %d is a %s, what day is 15 August %d?' % (y0, a, y1),
        b, [WEEK[(C.weekday(y1, m, d) + k) % 7] for k in (1, 3, 6)],
        'From 15 August %d to 15 August %d is %d years, which is %d days. Exactly '
        '%d leap day%s fall%s strictly between the two dates -- the leap day of %d '
        'is already behind the first date, so it does not count. %d + %d = %d odd '
        'days, and %d mod 7 = %d, which takes %s to %s.'
        % (y0, y1, y1 - y0, days, leaps, '' if leaps == 1 else 's',
           's' if leaps == 1 else '', y0, y1 - y0, leaps,
           (y1 - y0) + leaps, days, odd, a, b),
        'Odd days = days between the dates mod 7; count the 29 Februaries that '
        'actually lie between them.',
        'Counting leap *years* between the two. The leap day has to fall after the '
        'first date and before the second to matter.',
        ['DEDUCE'])


def odd_days_between(desc, y0, m0, d0, y1, m1, d1):
    """Odd days between two dates, as a typed count."""
    days = (C.datetime.date(y1, m1, d1) - C.datetime.date(y0, m0, d0)).days
    return sa(
        'How many odd days lie between %s and %s inclusive of the earlier date '
        'and exclusive of the later?' % (desc[0], desc[1]),
        days % 7,
        'The two dates are %d days apart. %d mod 7 = %d, so the later date moves '
        '%d weekday%s on from the earlier one.'
        % (days, days, days % 7, days % 7, '' if days % 7 == 1 else 's'),
        'Odd days are days mod 7 -- count the days, divide at the end.',
        'Dividing the year count by 7 instead of the day count.',
        ['COUNT'])


def first_day_next_year(y):
    """If 1 January y is X, what is 1 January y+1 -- leap years give two odd days."""
    a = WEEK[C.weekday(y, 1, 1)]
    wd = C.weekday(y + 1, 1, 1)
    b = WEEK[wd]
    return mcq(
        'If 1 January %d is a %s, what day is 1 January %d?' % (y, a, y + 1),
        b, [WEEK[(wd + k) % 7] for k in (1, 2, 4)],
        '%d is %s, so it has %d odd day%s and the next 1 January moves on by %d '
        'weekday%s. %s plus %d day%s is %s.'
        % (y, 'a leap year' if C.is_leap(y) else 'a common year',
           2 if C.is_leap(y) else 1, 's' if C.is_leap(y) else '',
           2 if C.is_leap(y) else 1, 's' if C.is_leap(y) else '', a,
           2 if C.is_leap(y) else 1,
           's' if C.is_leap(y) else '', b),
        'A leap year has 2 odd days, a common year 1; that is the whole of it.',
        'Assuming every year moves the weekday on by exactly one.',
        ['DEDUCE'])


# ==========================================================================
# THE CALENDAR REPEATS
# ==========================================================================
def same_calendar(y):
    """The year whose calendar is identical -- the JIPMAT 2023 device."""
    nxt = C.next_same_calendar(y)
    wd = C.weekday(y, 1, 1)
    wrongs = []
    for delta in (nxt - y + 1, nxt - y - 1, nxt - y + 6):
        if 1 <= delta <= 40:
            wrongs.append(str(y + delta))
    wrongs += [str(y + 400), str(y + 28)]
    w = [x for x in _uniq(wrongs) if x != str(nxt)][:3]
    return mcq(
        'The calendar for the year %d is the same as the calendar for the year' % y,
        str(nxt), w,
        'Two years share a calendar when the whole number of days between them is '
        'a multiple of 7. %d begins on a %s and is %s. Walking the cycle forward, '
        'the total odd days first return to 0 in %d, so %d repeats the calendar of '
        '%d.' % (y, WEEK[wd], 'a leap year' if C.is_leap(y) else 'a common year',
                 nxt, nxt, y),
        'Add the odd days year by year; the first return of the running total to 0 '
        'is the answer.',
        'Adding 28 blindly -- that works inside a century with the leap pattern '
        'aligned, not across every year.',
        ['DEDUCE'])


def same_calendar_choice(y, candidates):
    """Which of four candidate years has the same calendar as `y`?

    The papers ask the repeat as a free-standing question; a multiple-choice form
    with four candidate years is the same idea with a key that enumeration can
    settle outright. The 400-year period is NOT the right answer to "the first
    year whose calendar repeats" -- 2419's calendar repeats in 11 years -- so the
    period is never used as a key anywhere in these papers.
    """
    def sig(year):
        return tuple(C.weekday(year, m, 1) for m in range(1, 13))
    target = sig(y)
    good = [c for c in candidates if sig(c) == target]
    assert len(good) == 1, ('need exactly one year sharing the calendar of %d, '
                            'got %r' % (y, good))
    return mcq(
        'Which of the following years has a calendar identical to that of %d?'
        % y,
        str(good[0]), [str(c) for c in candidates if c != good[0]],
        'Two years share a calendar exactly when they start on the same weekday and '
        'have the same leap pattern between them. Comparing 1 January and the leap '
        'years in each candidate span, %d is the only one whose every month begins '
        'on the same weekday as %d.' % (good[0], y),
        'Check 1 January and 1 March -- if those two agree, the leap day is in the '
        'right place and the whole year agrees.',
        'Picking the year exactly 28 years away. Inside one century that usually '
        'works, but across a skipped century it does not.',
        ['DEDUCE'])


def century_leap(y):
    """Is a century year a leap year? The answer differs for 2000 and 2100.

    The earlier version of this function ignored its argument for every year from
    2000 on and printed 2100 twice inside one paper. It now tests the year it is
    given, so 2000 is reported leap and 1900/2100/2300 are not.
    """
    assert y % 100 == 0, 'this device is only for century years, got %r' % (y,)
    leap = C.is_leap(y)
    if leap:
        correct = ('Yes -- it is divisible by 400, so the century rule keeps it leap')
        wrongs = ['No -- every century year is a common year',
                  'No -- it is divisible by 100, which cancels the leap year',
                  'Yes -- it is divisible by 100, which makes it leap']
        why = ('%d is divisible by 4, by 100 and by 400. The rule reads: divisible by '
               '4, then a century year is leap only when also divisible by 400. %d '
               'passes all three, so it is a leap year.' % (y, y))
    else:
        correct = ('No -- a century year is a leap year only when divisible by 400')
        wrongs = ['Yes -- every year divisible by 4 is a leap year',
                  'Yes -- it is divisible by 100, which makes it leap',
                  'No -- it is not divisible by 4']
        why = ('%d is divisible by 100 but not by 400, so it is a common year. The '
               'rule has three tests in order: divisible by 4, then not a century '
               'unless also divisible by 400.' % y)
    return mcq('Which of the following is true of %d?' % y, correct, wrongs, why,
               '4 -> yes; 100 -> no; 400 -> yes again.',
               'Stopping at "divisible by 4". 1900 is the year that trap is built on.',
               ['DEDUCE'])


# ==========================================================================
# THE HANDS
# ==========================================================================
def angle_at(h, m):
    """The angle between the hands at a given time."""
    v = C.angle_between(h, m)
    correct = '%d°' % v if v.denominator == 1 else '%s°' % float(v)
    cands = []
    for d in (5, 10, -5, 15, -10, 30):
        w = C.angle_between(h, m) + d
        if 0 <= w <= 180:
            cands.append('%d°' % w if w.denominator == 1 else '%s°' % float(w))
    return mcq(
        'What is the angle between the hour hand and the minute hand of a clock '
        'at %d:%02d?' % (h, m),
        correct, _uniq(cands)[:3],
        'At %d:%02d the hour hand is at 30 x %d + 0.5 x %d = %s degrees and the '
        'minute hand is at 6 x %d = %d degrees. The difference is %s degrees, '
        'which is %s the smaller angle.'
        % (h, m, h % 12, m, 30 * (h % 12) + Fraction(m, 2), m, 6 * m,
           abs(6 * m - (30 * (h % 12) + Fraction(m, 2))), correct),
        'Minute hand 6 degrees a minute, hour hand 0.5; subtract and take the '
        'smaller angle.',
        'Using the minute count on the hour hand. At 3:30 the hour hand has moved '
        'to 105 degrees, not stayed at 90.',
        ['DEDUCE'])


def _require_safe(h, kind):
    """Refuse an hour whose "first time" is ambiguous or falls outside the hour.

    At 3 and 9 o'clock the hands are already at right angles, at 6 already
    opposite, and at 5 the only opposite moment is exactly 6:00. Asking "for the
    first time between 3 and 4" there admits two defensible answers, so the
    generator must not be allowed to ask it. This is an assertion, not a
    convention: it fails loudly instead of printing a bad item.
    """
    assert h in C.safe_hours(kind), (
        'hour %r is not a safe hour for a %r question; use one of %r'
        % (h, kind, C.safe_hours(kind)))


def coincide_after(h):
    """When the hands next coincide after h o'clock -- 30h/5.5 minutes."""
    t = C.when_hands_coincide(h)
    assert 0 < t < 60, 'coincidence for hour %r lands outside the hour' % (h,)
    correct = _dial(Fraction(h * 60) + t)
    cands = _wrong_times(Fraction(h * 60) + t, (5, -6, 11, 16))
    return mcq(
        'At what time between %d o\'clock and %d o\'clock do the hands of a clock '
        'coincide?' % (h, h + 1),
        correct, _uniq(cands)[:3],
        'At %d o\'clock the minute hand is 30 x %d = %d degrees behind the hour '
        'hand. It gains 5.5 degrees a minute, so they meet after %d / 5.5 = %s '
        'minutes, which is %s.'
        % (h, h % 12, 30 * (h % 12), 30 * (h % 12),
           str(t) if t.denominator != 1 else int(t), correct),
        'Coincidence after h: 30h / 5.5 minutes past h.',
        'Writing "just after %d:%02d" -- the gap closes at 5.5 degrees a minute, '
        'not at 6.' % (h, int(round(float(t)))),
        ['DEDUCE'])


def opposite_after(h):
    """When the hands are 180 degrees apart after h o'clock."""
    _require_safe(h, 'opposite')
    t = C.when_hands_opposite(h)
    correct = _dial(Fraction(h * 60) + t)
    cands = _wrong_times(Fraction(h * 60) + t, (6, -6, 12, -12))
    return mcq(
        'At what time between %d o\'clock and %d o\'clock are the hands of a clock '
        'in a straight line but pointing in opposite directions?' % (h, h + 1),
        correct, _uniq(cands)[:3],
        'The hands are opposite when the minute hand is 180 degrees past the hour '
        'hand. That needs (30 x %d + 180) / 5.5 = %s minutes past %d, giving %s.'
        % (h % 12, str(t) if t.denominator != 1 else int(t), h, correct),
        'Opposite after h: (30h + 180) / 5.5 minutes past h.',
        'Using the coincidence formula and forgetting the extra 180 degrees.',
        ['DEDUCE'])


def right_angles_after(h):
    """When the hands are at right angles after h o'clock (first occurrence)."""
    _require_safe(h, 'right')
    t = C.when_hands_right_angles(h)
    correct = _dial(Fraction(h * 60) + t)
    cands = _wrong_times(Fraction(h * 60) + t, (6, -5, 11, -11))
    return mcq(
        'At what time between %d o\'clock and %d o\'clock are the hands of a clock '
        'at right angles for the first time?' % (h, h + 1),
        correct, _uniq(cands)[:3],
        'Right angles need a 90-degree gap: (30 x %d + 90) / 5.5 = %s minutes '
        'past %d, which is %s.' % (h % 12, str(t) if t.denominator != 1 else int(t),
                                   h, correct),
        'Right angles after h: (30h + 90) / 5.5 minutes past h.',
        'Taking the second right angle. Between any two hours the hands are at '
        'right angles twice; the question says first.',
        ['DEDUCE'])


def hour_hand_degrees(h, deg):
    """The hour hand sweeps `deg` from a stated time -- what time is it then?"""
    add = C.hand_moves(deg)
    start = Fraction(h * 60)
    total = start + add
    correct = _dial(total)
    cands = _wrong_times(total, (30, -30, 60, 90))
    return mcq(
        'Starting from %s, the hour hand of a clock sweeps through %d degrees. '
        'What time does the clock then show?'
        % (_dial(start) if h else '12:00 noon', deg),
        correct, _uniq(cands)[:3],
        'The hour hand covers 30 degrees in an hour, so %d degrees takes %d / 30 = '
        '%s hours = %d minutes. Adding %d minutes to %s gives %s.'
        % (deg, deg, str(Fraction(deg, 30)) if Fraction(deg, 30).denominator != 1
           else deg // 30, int(add),
           int(add), _dial(start) if h else '12:00 noon', correct),
        'Divide the degrees by 30 to get hours, then by 60 for minutes.',
        'Using 6 degrees an hour -- that is the minute hand.',
        ['DEDUCE'])


def minute_hand_degrees(h, m, deg):
    """How long the minute hand takes to sweep `deg`."""
    mins = Fraction(deg, 6)
    total = Fraction(h * 60 + m) + mins
    correct = _dial(total)
    return mcq(
        'Starting from %d:%02d, the minute hand of a clock sweeps through %d '
        'degrees. What time is it then?' % (h, m, deg),
        correct,
        _uniq(_wrong_times(total, (10, -10, 20, 25)))[:3],
        'The minute hand covers 6 degrees a minute, so %d degrees takes %d / 6 = %s '
        'minutes. %d:%02d plus %s minutes is %s.'
        % (deg, deg, str(mins) if mins.denominator != 1 else int(mins),
           h, m, str(mins) if mins.denominator != 1 else int(mins), correct),
        'Degrees / 6 = minutes, for the minute hand.',
        'Rounding a fractional minute and reporting the rounded time as exact.',
        ['DEDUCE'])


def coincidence_count():
    """How often the hands coincide in a day -- 22, not 24."""
    return mcq(
        'How many times in a day do the hands of a clock coincide?',
        '22',
        ['24', '23', '11'],
        'The hands coincide 11 times in every 12 hours, because the minute hand '
        'gains one full turn on the hour hand in 12/11 hours. Two such halves give '
        '22 in a day. The 12 o\'clock position is shared by the end of one half and '
        'the start of the next, so 24 double-counts it and 11 stops at one half.',
        '11 per 12 hours, so 22 per day. It is never 24.',
        'Counting one coincidence per hour. Between 11 and 1 the hands meet once, '
        'not twice.',
        ['COUNT'])


# ==========================================================================
# WATCHES THAT DRIFT
# ==========================================================================
def watch_crosses_correct(lose_min, at_lose, gain_min, at_gain, when_text):
    """The two-informant drift item: JIPMAT 2024 and 2025 both ask it.

    `when_text` is (first reading, second reading, day of the answer). The day is
    passed in and printed in the key: a bare "6:36 a.m." does not answer "when",
    since the crossing could be on either of two mornings.
    """
    t = C.correct_time_crossing(lose_min, at_lose, gain_min, at_gain)
    correct = '%s on %s' % (_clock_string(t), when_text[2])
    return mcq(
        'A watch is %s slow at %s and %s fast at %s. The watch gains uniformly. '
        'When does it next show the correct time?'
        % (_min_word(lose_min), when_text[0], _min_word(gain_min), when_text[1]),
        correct,
        _uniq(['%s on %s' % (x, when_text[2])
               for x in _wrong_stamps(t, (60, -90, 150, 330))])[:3],
        'The error runs linearly from -%s minutes at %s to +%s minutes at %s, a gap '
        'of %d minutes of true time. The error passes through zero at the point '
        'that splits that gap in the ratio %s : %s, which is %s.'
        % (_fmt_n(lose_min), when_text[0], _fmt_n(gain_min), when_text[1],
           at_gain - at_lose, _fmt_n(lose_min), _fmt_n(gain_min), correct),
        'Zero crossing = start + (elapsed) x slow / (slow + fast).',
        'Averaging the two clock times. The crossing point is weighted by the two '
        'error sizes, not midway between them.',
        ['DEDUCE'])


def _min_word(n):
    """'1 minute' / '2.5 minutes' / '3 minutes' -- no 'minute(s)' in a printed item."""
    f = Fraction(n)
    return '%s %s' % (_fmt_n(n), 'minute' if f == 1 else 'minutes')


def _fmt_n(x):
    f = Fraction(x)
    return str(int(f)) if f.denominator == 1 else str(float(f))


def watch_drift_show(loss_per_day, set_hour, set_desc, true_hours_later, show_desc):
    """What a watch that loses N minutes a day reads after a stated true time.

    The explanation states the true reading first, then the lost amount, then the
    reading -- the earlier version read "it shows 7:51 minus that, which is 7:51",
    which is circular and also wrong about where the number came from. The loss
    has to divide exactly, otherwise the printed working carries a repeating
    decimal and the reader cannot check it.
    """
    loss = Fraction(loss_per_day) * Fraction(true_hours_later) / 24
    assert loss.denominator == 1, (
        'the drift must come out whole minutes for the explanation to be readable: '
        '%s minutes a day over %s hours gives %s'
        % (loss_per_day, true_hours_later, float(loss)))
    true_minutes = Fraction(set_hour * 60) + Fraction(true_hours_later * 60)
    shown = true_minutes - loss
    correct = _clock_string(shown % 1440)
    true_reading = _clock_string(true_minutes % 1440)
    return mcq(
        'A clock loses %s a day and is set right at %s on %s. What time does it '
        'show at %s?'
        % (_min_word(loss_per_day) if Fraction(loss_per_day) != 1
           else '1 minute', _clock_string(Fraction(set_hour * 60)), set_desc,
           show_desc),
        correct,
        _uniq(_wrong_stamps(shown, (-30, 30, 45, -45)))[:3],
        'The true time at that moment is %s In %s hours of true time the clock '
        'loses %s x %s/24 = %d minutes, so it reads %s minus %d minutes = %s'
        % (true_reading, _fmt_n(true_hours_later), _fmt_n(loss_per_day),
           _fmt_n(true_hours_later), int(loss), true_reading, int(loss), correct),
        'Loss per day x (hours / 24) = loss in that stretch.',
        'Losing N minutes a day is not losing N minutes in N hours. Scale by 24.',
        ['DEDUCE'])


def watch_when_correct_again(gain_sec_per_day):
    """A clock gaining uniformly shows the right time again after 43200/g days."""
    days = Fraction(43200, gain_sec_per_day)
    correct = _fmt_n(days)
    # wrong moves: a 24-hour lap instead of 12, a doubling of the gain, and
    # forgetting to convert minutes to seconds at all
    cands = [_fmt_n(Fraction(86400, gain_sec_per_day)),
             _fmt_n(Fraction(43200, gain_sec_per_day * 2)),
             _fmt_n(Fraction(720, gain_sec_per_day)),
             _fmt_n(Fraction(43200 * 60, gain_sec_per_day))]
    wrongs = _num_candidates(days, cands, mult=(2, 3, 0.5))
    return mcq(
        'A clock gains %d seconds a day. It is set right at noon on Monday. After '
        'how many days will it again show the correct time?' % gain_sec_per_day,
        correct, wrongs,
        'To read correctly again the dial must be a full 12 hours out, and 12 hours '
        'is 720 minutes = 43200 seconds. At %d seconds a day that takes '
        '43200 / %d = %s days.'
        % (gain_sec_per_day, gain_sec_per_day, correct),
        'A full lap of the dial is 12 hours, so 43200 / (gain per day in seconds).',
        'Using 24 hours as the lap. The dial repeats every 12 hours, so the clock '
        'reads correctly twice as often as a 24-hour calculation suggests.',
        ['DEDUCE'])


def _num_candidates(correct_value, cands, mult=(2, 3, 4)):
    """Three distinct numeric strings, none equal to the key.

    Values that the item's own arithmetic can produce are offered first (a 24-hour
    lap, a doubled gain); simple multiples fill any shortfall so the option set is
    always four. Comparison is by printed text, which is what a reader sees.
    """
    out = []
    keep = _fmt_n(correct_value)
    for c in cands:
        if c != keep and c not in out:
            out.append(c)
        if len(out) == 3:
            return out
    for m in mult:
        v = _fmt_n(Fraction(correct_value) * Fraction(m))
        if v != keep and v not in out:
            out.append(v)
        if len(out) == 3:
            return out
    raise AssertionError('cannot build three distinct numeric distractors for %r'
                         % (correct_value,))


def mirror_of(h, m):
    """The mirror image of a clock reading -- the papers ask this for clocks too."""
    total = h * 60 + m
    mir = (12 * 60 - total) % (12 * 60)
    hh, mm = divmod(int(mir), 60)
    hh = hh or 12
    correct = '%d:%02d' % (hh, mm)
    wrongs = []
    for d in (10, -10, 30, 45):
        v = (mir + d) % (12 * 60)
        a, b = divmod(int(v), 60)
        wrongs.append('%d:%02d' % (a or 12, b))
    return mcq(
        'What time does a clock show in a mirror when the real time is %d:%02d?'
        % (h, m),
        correct, _uniq(wrongs)[:3],
        'A mirror reverses left and right, so the mirror reading is 11:60 minus the '
        'true time. 11:60 - %d:%02d = %s.'
        % (h, m, correct),
        'Mirror time = 11:60 - true time (on a 12-hour dial).',
        'Subtracting from 12:00 instead of 11:60, which turns up 1 minute short '
        'whenever the minutes are not zero.',
        ['DEDUCE'])


# ==========================================================================
# A DATE NARROWED BY TWO WINDOWS
# ==========================================================================
ORDINAL = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th',
           8: '8th', 9: '9th', 10: '10th', 11: '11th', 12: '12th', 13: '13th',
           14: '14th', 15: '15th', 16: '16th', 17: '17th', 18: '18th', 19: '19th',
           20: '20th', 21: '21st', 22: '22nd', 23: '23rd', 24: '24th', 25: '25th',
           26: '26th', 27: '27th', 28: '28th', 29: '29th', 30: '30th', 31: '31st'}


def narrowed_date(low_a, high_a, low_b, high_b, target_wd_idx, month, year, desc):
    """The JIPMAT device: two remembered windows plus a known weekday."""
    first = C.weekday(year, month, 1)
    # weekday of day 1 -> day number of the target weekday
    hits = []
    for day in range(max(low_a, low_b), min(high_a, high_b) + 1):
        if (first + (day - 1)) % 7 == target_wd_idx:
            hits.append(day)
    assert len(hits) == 1, 'the windows must narrow to exactly one date, got %r' % (hits,)
    day = hits[0]
    correct = '%d %s' % (day, desc)
    wrongs = []
    for delta in (1, -1, 2, -2, 3):
        d2 = day + delta
        if max(low_a, low_b) <= d2 <= min(high_a, high_b):
            wrongs.append('%d %s' % (d2, desc))
    wrongs += ['%d %s' % (min(high_a, high_b), desc), '%d %s' % (max(low_a, low_b), desc)]
    return mcq(
        'A friend was born in %s %d. You remember only that the date was after the '
        '%s and before the %s. Your sister remembers only that it was after the '
        '%s and before the %s. Both of you also remember the birthday fell on a '
        '%s. What is the date?'
        % (desc, year, ORDINAL[low_a], ORDINAL[high_a], ORDINAL[low_b],
           ORDINAL[high_b], WEEK[target_wd_idx]),
        correct, _uniq([w for w in wrongs if w != correct])[:3],
        'The two windows intersect on the %s to the %s. So the date is a %s '
        'falling in that run, and only one day in it is a %s: the %s.'
        % (ORDINAL[max(low_a, low_b)], ORDINAL[min(high_a, high_b)],
           WEEK[target_wd_idx], WEEK[target_wd_idx], ORDINAL[day]),
        'Intersect the two windows first, then look at weekdays inside the '
        'intersection only.',
        'Scanning the whole month for the weekday. Only the days both people agree '
        'on are candidates.',
        ['DEDUCE'])


def _jan1_worlds(year, month, day, jan1):
    """Weekday of a date in `year` if 1 January fell on `jan1` (0 = Monday)."""
    doy = (C.datetime.date(year, month, day) - C.datetime.date(year, 1, 1)).days
    return (jan1 + doy) % 7


def says_date_weekday(year, month, day, wd):
    """'<date> fell on a <weekday>' as a predicate over the 1-January unknown."""
    return lambda j: _jan1_worlds(year, month, day, j) == wd


def says_month_has_five(year, month, wd):
    """'<month> had five <weekday>s' as a predicate over the 1-January unknown.

    A month of L days gives five of the weekday that falls on day 1, and also on
    day 2 when L is 29 or 30. Encoding that is what makes the statement a real
    constraint rather than a restatement.
    """
    L = C.days_in(year, month)
    days = (1, 2) if L in (29, 30) else (1,) if L == 31 else ()
    def pred(j):
        first = _jan1_worlds(year, month, 1, j)
        return any((first + (d - 1)) % 7 == wd for d in days)
    return pred


def says_year_has_n_weekdays(year, wd, count):
    """'During <year> there were <count> <weekday>s'."""
    def pred(j):
        n = sum(1 for k in range(366 if C.is_leap(year) else 365)
                if (j + k) % 7 == wd)
        return n == count
    return pred


def sufficiency(prompt, target, statements, note=''):
    """Build a data-sufficiency item and compute both the key and the reasoning.

    `target` is (year, month, day) -- the date the prompt asks about.
    `statements` is [(predicate over the weekday of 1 January, text)].

    Sufficiency is decided by enumerating the seven possible weekdays for
    1 January and counting what each statement leaves alive. The explanation is
    then *generated from the same enumeration*, naming the calendars each
    statement still permits. That is deliberate: twice I hand-wrote an
    explanation calling a statement insufficient when it fixed the calendar
    outright, and in both cases every shape check passed. Prose that is derived
    cannot contradict the key.
    """
    worlds = list(range(7))
    (p1, t1), (p2, t2) = statements
    s1 = [j for j in worlds if p1(j)]
    s2 = [j for j in worlds if p2(j)]
    both = [j for j in worlds if p1(j) and p2(j)]

    def answer(j):
        return WEEK[_jan1_worlds(target[0], target[1], target[2], j)]

    one = len(s1) == 1 and len({answer(j) for j in s1}) == 1
    two = len(s2) == 1 and len({answer(j) for j in s2}) == 1
    pair = len(both) == 1 and not one and not two

    if one and not two:
        key = 0
    elif two and not one:
        key = 1
    elif pair:
        key = 2
    elif not one and not two and len({answer(j) for j in both}) > 1:
        key = 3
    else:
        raise AssertionError('statements %r / %r do not give a single correct '
                             'option (I alone %r, II alone %r, together %r)'
                             % (t1, t2, one, two, pair))

    opts = ['Statement I alone is sufficient, but II alone is not',
            'Statement II alone is sufficient, but I alone is not',
            'Both together are sufficient, neither alone is',
            'Even both together are not sufficient']

    def alive(s):
        """Plain-English state of one statement, generated from its survivors."""
        if len(s) == 1:
            return 'fixes 1 January on a %s' % WEEK[s[0]]
        if len(s) == 0:
            return 'admits no calendar at all'
        return ('leaves 1 January free to be %s (%d calendars)'
                % (' or '.join(WEEK[j] for j in s), len(s)))

    if key == 0:
        verdict = ('Statement I %s, so it settles the question on its own; '
                   'Statement II %s.' % (alive(s1), alive(s2)))
    elif key == 1:
        verdict = ('Statement II %s, so it settles the question on its own; '
                   'Statement I %s.' % (alive(s2), alive(s1)))
    elif key == 2:
        verdict = ('Statement I %s and Statement II %s; neither is enough alone, '
                   'but together they leave one calendar.' % (alive(s1), alive(s2)))
    else:
        verdict = ('Statement I %s and Statement II %s; even together they leave '
                   '%d calendars, so the weekday cannot be fixed.'
                   % (alive(s1), alive(s2), len(both)))

    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
              'August', 'September', 'October', 'November', 'December']
    doy = (C.datetime.date(*target) - C.datetime.date(target[0], 1, 1)).days
    body = ('%s  From 1 January %d to %d %s %d is %d days, and %d mod 7 = %d.'
            % (verdict, target[0], target[2], months[target[1] - 1], target[0],
               doy, doy, doy % 7))
    if note:
        body = note + ' ' + body
    return mcq(prompt + '\n  Statement I: ' + t1 + '\n  Statement II: ' + t2,
               opts[key], opts, body,
               'Count the calendars each statement leaves alive, not the number of '
               'facts it contains.',
               'Marking "both together" because the stem looks under-specified. '
               'One statement here already closes the calendar on its own.',
               ['DEDUCE'])


def sufficiency_weekday(prompt, statements, key_idx, explanation):
    """Kept for the older call sites; prefer `sufficiency`, which computes the key."""
    opts = ['Statement I alone is sufficient, but II alone is not',
            'Statement II alone is sufficient, but I alone is not',
            'Both together are sufficient, neither alone is',
            'Even both together are not sufficient']
    return mcq(prompt + '\n  Statement I: ' + statements[0] + '\n  Statement II: '
               + statements[1], opts[key_idx], opts, explanation,
               'Test each statement on its own first; only if both fail do you '
               'combine them.',
               'Marking "both together" without checking whether one alone already '
               'fixes the day.',
               ['DEDUCE'])


# ==========================================================================
# typed (short-answer) devices -- keys are bare numbers a candidate can type
# ==========================================================================
def typed_days_between(desc_a, desc_b, a, b):
    """Days between two dates, typed. `a`/`b` are (y, m, d)."""
    days = (C.datetime.date(*b) - C.datetime.date(*a)).days
    return sa(
        'How many days are there from %s to %s, counting the later date but not '
        'the earlier?' % (desc_a, desc_b),
        days,
        '%s to %s spans %d days: %d whole weeks of 7 is %d days, leaving %d. The '
        'count is exact because the leap day of %d is %s the interval.'
        % (desc_a, desc_b, days, days // 7, (days // 7) * 7, days % 7,
           b[0], 'inside' if C.is_leap(b[0]) and b[0] > a[0] else 'outside'),
        'Subtract the dates; a spreadsheet-style day count is the same number.',
        'Counting both end points, which adds one day, or forgetting 29 February '
        'when it falls inside the span.',
        ['COUNT'])


def typed_angle(h, m):
    """The angle at a time that gives a whole number of degrees, typed."""
    v = C.angle_between(h, m)
    assert v.denominator == 1, 'typed angle must be a whole number of degrees'
    return sa(
        'What is the angle, in degrees, between the hands of a clock at %d:%02d?'
        % (h, m),
        int(v),
        'The hour hand sits at 30 x %d + 0.5 x %d = %s degrees and the minute hand '
        'at 6 x %d = %d degrees. The difference is %d degrees.'
        % (h % 12, m, 30 * (h % 12) + Fraction(m, 2), m, 6 * m, int(v)),
        'Minute hand 6 degrees a minute, hour hand 0.5; subtract.',
        'Leaving the hour hand at its o\'clock mark. At %d:%02d it has moved %s '
        'degrees on.' % (h, m, Fraction(m, 2)),
        ['COUNT'])


def typed_coincidences(hours):
    """How many coincidences in `hours` -- 11 per 12 hours, typed."""
    assert hours in (12, 24), 'only the 12- and 24-hour counts are asked'
    n = 11 * (hours // 12)
    return sa(
        'How many times do the hands of a clock coincide in %d hours?' % hours,
        n,
        'The minute hand gains one full turn on the hour hand every 12/11 hours, so '
        'the hands meet 11 times in 12 hours and %d times in %d hours. The 12 '
        'o\'clock meeting is shared between consecutive halves, which is why it is '
        '11 and not 12.' % (n, hours),
        '11 per 12 hours; double it for a day.',
        'Answering one per hour. Between 11 and 1 the hands meet a single time.',
        ['COUNT'])


def typed_sundays(y):
    """How many Sundays in a year, typed -- 52 or 53."""
    n = sum(1 for k in range(366 if C.is_leap(y) else 365)
            if (C.weekday(y, 1, 1) + k) % 7 == 6)
    return sa(
        'How many Sundays are there in the year %d?' % y,
        n,
        '%d has %d days, which is %d whole weeks and %d odd day%s. Every weekday '
        'therefore occurs %d times, and the weekday that falls on 1 January occurs '
        'once more. 1 January %d is a %s, so there are %d Sundays.'
        % (y, 366 if C.is_leap(y) else 365, (366 if C.is_leap(y) else 365) // 7,
           (366 if C.is_leap(y) else 365) % 7,
           's' if (366 if C.is_leap(y) else 365) % 7 != 1 else '',
           (366 if C.is_leap(y) else 365) // 7, y, WEEK[C.weekday(y, 1, 1)], n),
        '52 plus one if 1 January is that weekday (plus a second odd day in a leap '
        'year).',
        'Stopping at 52. A year is not a whole number of weeks.',
        ['COUNT'])
