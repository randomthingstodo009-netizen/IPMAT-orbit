"""Clock and calendar arithmetic, computed rather than remembered.

Every key in the two Clocks & Calendar sets comes out of this module. The rules it
encodes are the ones the papers actually charge a mark for:

  * the minute hand gains 5.5 degrees a minute on the hour hand, which is the
    single fact behind "when do the hands coincide / lie opposite";
  * a clock that loses or gains uniformly drifts at a constant rate, so the
    moment it shows the right time is a linear interpolation, not a guess;
  * the calendar repeats every 400 years (146097 days, divisible by 7), and
    inside that cycle the repeat gap of a year is a function of its leap pattern.

Nothing here is typed as a key by hand.
"""

from fractions import Fraction
import datetime


# --------------------------------------------------------------------------
# angles and hands
# --------------------------------------------------------------------------
def angle_between(hour, minute):
    """Smaller angle between the hands, in degrees."""
    h = (hour % 12) * 30 + minute * Fraction(1, 2)
    m = minute * 6
    diff = abs(m - h) % 360
    return diff if diff <= 180 else 360 - diff


def when_hands_coincide(after_hour):
    """Minutes after `after_hour`:00 when the hands next coincide.

    The minute hand starts 30*after_hour degrees behind the hour hand and gains
    5.5 degrees a minute, so the first overlap is 30*h / 5.5 minutes in.
    """
    return Fraction(30 * (after_hour % 12), Fraction(11, 2))


def when_hands_opposite(after_hour):
    """First time inside the hour when the hands are 180 degrees apart.

    The gap 5.5t - 30h must be +/-180, and only one of the two branches falls in
    (0, 60) for a given hour, so the answer is the first positive t below 60.
    Writing (30h + 180)/5.5 without the wrap produced times in the *next* hour
    ("between 8 and 9" answered 9:16), which is wrong and reads as wrong.
    """
    h = (after_hour % 12) * 30
    for gap in (180, -180):
        t = Fraction(h + gap, Fraction(11, 2))
        # a solution repeats every 720/11 minutes; bring it into (0, 60)
        t = t % Fraction(720, 11)
        if 0 < t < 60:
            return t
    raise AssertionError('no opposite-hands time inside hour %r' % (after_hour,))


def when_hands_right_angles(after_hour):
    """First time inside the hour when the hands are 90 degrees apart."""
    h = (after_hour % 12) * 30
    cands = []
    for gap in (90, -90):
        t = Fraction(h + gap, Fraction(11, 2)) % Fraction(720, 11)
        if 0 < t < 60:
            cands.append(t)
    if not cands:
        raise AssertionError('no right-angle time inside hour %r' % (after_hour,))
    return min(cands)


def safe_hours(kind):
    """Hours for which `kind` ('opposite' or 'right') has an unambiguous answer.

    At 3:00 and 9:00 the hands are already at right angles, and at 6:00 already
    opposite, so "the first time between 3 and 4" has two defensible answers.
    At 5 o'clock the only opposite instant is exactly 6:00, outside the hour.
    Excluding those hours is cheaper than explaining the ambiguity in a paper.
    """
    fn = when_hands_opposite if kind == 'opposite' else when_hands_right_angles
    out = []
    for h in range(1, 12):
        try:
            t = fn(h)
        except AssertionError:
            continue
        if 0 < t < 60:
            # reject the hour where the hands are already in position at :00
            start_gap = 30 * (h % 12) % 180
            want = 180 if kind == 'opposite' else 90
            if abs(min(start_gap, 180 - start_gap) - want) < 0.5:
                continue
            out.append(h)
    return out


def hand_moves(hour_deg):
    """Clock time when the hour hand has swept `hour_deg` from 12 o'clock.

    The hour hand covers 30 degrees an hour, so 90 degrees is 3 hours. This is
    the JIPMAT 2023 device ("the hour hand moves 135 degrees, what is the time").
    """
    total_minutes = Fraction(hour_deg) * 2          # 0.5 deg per minute
    return total_minutes


def fmt_clock(total_minutes):
    """Fractional minutes after midnight -> 'H:MM' (rounded to the minute)."""
    total = int(round(float(total_minutes)))
    h, m = divmod(total, 60)
    h %= 24
    suffix = 'a.m.' if h < 12 else 'p.m.'
    h12 = h % 12 or 12
    return '%d:%02d %s' % (h12, m, suffix)


# --------------------------------------------------------------------------
# drifting watches -- the device both JIPMAT and Rohtak use
# --------------------------------------------------------------------------
def correct_time_crossing(minutes_slow, at_slow, minutes_fast, at_fast):
    """When a uniformly drifting watch next shows the right time.

    `at_slow` is the true time when the watch was `minutes_slow` behind, and
    `at_fast` the true time when it was `minutes_fast` ahead, both in minutes
    after some common midnight. The error is linear in true time, so the watch
    is right when the error passes through zero -- a straight interpolation.
    """
    a = Fraction(minutes_slow)
    b = Fraction(minutes_fast)
    return at_slow + (at_fast - at_slow) * a / (a + b)


# --------------------------------------------------------------------------
# calendars
# --------------------------------------------------------------------------
WEEK = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def is_leap(y):
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def days_in(y, m):
    return [31, 29 if is_leap(y) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]


def weekday(y, m, d):
    """0 = Monday ... 6 = Sunday, for a real Gregorian date."""
    return datetime.date(y, m, d).weekday()


def next_same_calendar(y):
    """First year after `y` whose Jan-Dec layout is identical to `y`'s.

    Two years share a calendar when the gap between them is a whole number of
    weeks. Walking the cycle is exact and beats remembering the 6-11-11 rule.
    """
    def signature(year):
        return tuple(weekday(year, m, d) for m in (1, 3, 5, 7, 9, 11) for d in (1, 15))
    target = signature(y)
    year = y + 1
    while signature(year) != target:
        year += 1
    return year


def repeats_on_400(y):
    """The calendar repeats every 400 years, so this is always y + 400."""
    return y + 400


def date_from_weekday(y, m, target_wd, ordinal):
    """The `ordinal`-th `target_wd` in month m of year y, as a day number."""
    first = weekday(y, m, 1)
    offset = (target_wd - first) % 7
    day = 1 + offset + 7 * (ordinal - 1)
    assert day <= days_in(y, m), (y, m, ordinal)
    return day


def spanning_birthday(low_a, high_a, low_b, high_b, target_wd, ref_day, ref_wd):
    """The one date inside both remembered windows that falls on `target_wd`.

    This is the JIPMAT device: two people each remember a window, the birthday
    is a known weekday, and one date satisfies everything. Returned as a day
    number, or None when the windows admit no such date.
    """
    hits = []
    for day in range(max(low_a, low_b), min(high_a, high_b) + 1):
        if (ref_wd + (day - ref_day)) % 7 == target_wd:
            hits.append(day)
    return hits[0] if len(hits) == 1 else None


def century_odd_days(y):
    """Odd days contributed by whole centuries before year `y` (Gregorian)."""
    return (y // 100) * 5 - (y // 400) * 3 if y % 100 == 0 else None
