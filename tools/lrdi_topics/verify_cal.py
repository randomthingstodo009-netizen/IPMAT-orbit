"""Independent re-derivation of every Clocks & Calendar key.

This file deliberately does not import the devices that produced the keys. It
reads the emitted items and recomputes each answer from first principles --
brute-force minute scans for the hands, `datetime` for every date, and a direct
walk of the calendar cycle for repeats. Two implementations agreeing is evidence;
the same implementation checking itself is not.
"""

import datetime
import sys
from fractions import Fraction

WEEK = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def angle(h, t):
    hm = (h % 12) * 30 + t / 2.0
    mm = (t * 6.0) % 360
    d = abs(mm - hm) % 360
    return d if d <= 180 else 360 - d


def first_time(h, want, tol=0.05):
    for i in range(0, 600001):
        t = i / 10000.0
        if abs(angle(h, t) - want) < tol:
            return t
    return None


def parse_dial(s):
    h, m = s.split(':')
    return int(h) % 12, int(m)


def parse_stamp(s):
    """'7:51 p.m.' or '8:00 a.m., Monday morning' -> minutes after midnight."""
    s = s.replace(',', ' ')
    parts = [x for x in s.split() if x]
    body, mer = parts[0], parts[1]
    h, m = body.split(':')
    h = int(h) % 12
    if mer == 'p.m.':
        h += 12
    return h * 60 + int(m)


def problems(items):
    out = []
    for q in items:
        prompt = q['prompt']
        key = q['options'][q['answer']] if q['qtype'] == 'mcq' else q['answerText']

        # ---- the hands
        if 'coincide?' in prompt and 'between' in prompt:
            h = int(prompt.split("between ")[1].split(" o'clock")[0])
            want = float(WEEK and 0)
            t = first_time(h, 0.0)
            got = parse_dial(key)
            if abs(got[0] * 60 + got[1] - (h * 60 + t)) > 1.0:
                out.append((prompt, key, 'expected about %d:%05.2f' % (h, t)))
        elif 'opposite directions' in prompt:
            h = int(prompt.split("between ")[1].split(" o'clock")[0])
            t = first_time(h, 180.0)
            got = parse_dial(key)
            if abs(got[0] * 60 + got[1] - (h * 60 + t)) > 1.0:
                out.append((prompt, key, 'expected about %d:%05.2f' % (h, t)))
        elif 'right angles' in prompt and 'between' in prompt:
            h = int(prompt.split("between ")[1].split(" o'clock")[0])
            t = first_time(h, 90.0)
            got = parse_dial(key)
            # at 3 and 9 the hands are already square at :00, so "first time"
            # is the minute zero, not the answer the item wants
            if t is not None and t < 1.0:
                out.append((prompt, key, 'ambiguous hour: hands are square at :00'))
            elif t is not None and abs(got[0] * 60 + got[1] - (h * 60 + t)) > 1.0:
                out.append((prompt, key, 'expected about %d:%05.2f' % (h, t)))
        elif 'What is the angle' in prompt:
            hm = prompt.split(' at ')[1].rstrip('?').split(':')
            h, m = int(hm[0]), int(hm[1])
            want = angle(h, m)
            claim = float(key.replace('\u00b0', ''))
            if abs(claim - want) > 0.01:
                out.append((prompt, key, 'expected %s' % want))

        # ---- dates
        elif 'What day of the week is' in prompt:
            body = prompt.split('is ', 1)[1].rstrip('?')
            d, mon, y = body.replace(',', '').split(' ')
            mons = ['January', 'February', 'March', 'April', 'May', 'June', 'July',
                    'August', 'September', 'October', 'November', 'December']
            want = WEEK[datetime.date(int(y), mons.index(mon) + 1, int(d)).weekday()]
            if key != want:
                out.append((prompt, key, want))

        elif 'what day is 15 August' in prompt:
            y0 = int(prompt.split('15 August ')[1].split(' is')[0])
            y1 = int(prompt.split('15 August ')[2].split('?')[0])
            want = WEEK[datetime.date(y1, 8, 15).weekday()]
            if key != want:
                out.append((prompt, key, want))

        elif 'what day is 1 January' in prompt:
            y1 = int(prompt.split('1 January ')[2].split('?')[0])
            want = WEEK[datetime.date(y1, 1, 1).weekday()]
            if key != want:
                out.append((prompt, key, want))

        # ---- repeats
        elif 'The calendar for the year' in prompt:
            y = int(prompt.split('year ')[1].split(' is')[0])
            def sig(yy):
                return tuple(datetime.date(yy, m, 1).weekday() for m in range(1, 13))
            yy = y + 1
            while sig(yy) != sig(y):
                yy += 1
            if key != str(yy):
                out.append((prompt, key, str(yy)))

        elif 'calendar identical to that of' in prompt:
            y = int(prompt.split('that of ')[1].rstrip('?'))
            def sig(yy):
                return tuple(datetime.date(yy, m, 1).weekday() for m in range(1, 13))
            matches = [int(o) for o in q['options'] if sig(int(o)) == sig(y)]
            if matches != [int(key)]:
                out.append((prompt, key, 'the options sharing the calendar are %r'
                            % (matches,)))

        # ---- odd days / counts
        elif 'odd days lie between' in prompt:
            body = prompt.split('between ')[1].split(' inclusive')[0]
            a, b = body.split(' and ')
            mons = {m: i + 1 for i, m in enumerate(
                ['January', 'February', 'March', 'April', 'May', 'June', 'July',
                 'August', 'September', 'October', 'November', 'December'])}
            def as_date(s):
                d, mon, y = s.replace(',', '').split(' ')
                return datetime.date(int(y), mons[mon], int(d))
            want = (as_date(b) - as_date(a)).days % 7
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'odd days are there in the year' in prompt:
            y = int(prompt.split('year ')[1].split('?')[0].strip())
            want = 366 % 7 if (y % 4 == 0 and (y % 100 or y % 400 == 0)) else 365 % 7
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'How many leap years' in prompt:
            span = prompt.split('from ')[1].split(',')[0]
            y0, y1 = [int(x) for x in span.split(' to ')]
            want = sum(1 for y in range(y0, y1 + 1)
                       if y % 4 == 0 and (y % 100 or y % 400 == 0))
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'How many days are there from' in prompt:
            body = prompt.split('from ')[1].split(',')[0]
            a, b = body.split(' to ')
            mons = {m: i + 1 for i, m in enumerate(
                ['January', 'February', 'March', 'April', 'May', 'June', 'July',
                 'August', 'September', 'October', 'November', 'December'])}
            def as_date(s):
                d, mon, y = s.replace(',', '').split(' ')
                return datetime.date(int(y), mons[mon], int(d))
            want = (as_date(b) - as_date(a)).days
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'How many Sundays are there' in prompt:
            y = int(prompt.split('year ')[1].rstrip('?'))
            want = sum(1 for k in range(366 if (y % 4 == 0 and (y % 100 or y % 400 == 0))
                                         else 365)
                       if (datetime.date(y, 1, 1).weekday() + k) % 7 == 6)
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'How many times do the hands' in prompt:
            hours = int(prompt.split(' in ')[1].split(' hours')[0])
            want = 11 * (hours // 12)
            if key != str(want):
                out.append((prompt, key, str(want)))

        elif 'What is the angle, in degrees' in prompt:
            hm = prompt.split(' at ')[1].rstrip('?').split(':')
            want = angle(int(hm[0]), int(hm[1]))
            if abs(float(key) - want) > 0.01:
                out.append((prompt, key, '%s' % want))

        elif 'After how many days will it next show' in prompt:
            g = int(prompt.split('gains ')[1].split(' seconds')[0])
            want = 43200 / g
            if float(key) != want:
                out.append((prompt, key, str(want)))

        elif 'How many times in a day' in prompt:
            if key != '22':
                out.append((prompt, key, '22'))

        # ---- drifting watches
        elif 'gains' in prompt and 'seconds a day' in prompt:
            g = int(prompt.split('gains ')[1].split(' seconds')[0])
            want = Fraction(43200, g)
            claim = Fraction(key)
            if claim != want:
                out.append((prompt, key, str(want)))

        elif 'loses' in prompt and 'What time does it show' in prompt:
            loss = Fraction(prompt.split('loses ')[1].split(' minutes')[0])
            setstr = prompt.split('set right at ')[1].split(', ')[0]
            start = parse_stamp(setstr) if ('a.m.' in setstr or 'p.m.' in setstr) \
                else parse_dial(setstr)[0] * 60 + parse_dial(setstr)[1]
            hours = int(prompt.split('show at ')[1].split(' ')[0].split(':')[0])
            # hours of true elapsed time are stated in the item's own explanation
            # shape: recompute from the explanation's own numbers when possible
            elapsed = Fraction(q['explanation'].split('In ')[1].split(' hours')[0])
            shown = start + elapsed * 60 - loss * elapsed / 24
            got = parse_stamp(key.replace(' on ', ' ').strip()) \
                if ('a.m.' in key or 'p.m.' in key) \
                else parse_dial(key)[0] * 60 + parse_dial(key)[1]
            if abs(got - float(shown) % 1440) > 1.5:
                out.append((prompt, key, 'expected %s' % (float(shown) % 1440)))

        # ---- mirrors
        elif 'in a mirror' in prompt:
            t = prompt.split('real time is ')[1].rstrip('?')
            h, m = [int(x) for x in t.split(':')]
            mir = (12 * 60 - (h * 60 + m)) % (12 * 60)
            want = '%d:%02d' % (mir // 60 or 12, mir % 60)
            if key.split(' ')[0] != want:
                out.append((prompt, key, want))
    return out


if __name__ == '__main__':
    sys.path.insert(0, str(__file__.rsplit('/', 1)[0]))
    import cal_sets
    all_items = [q for p in cal_sets.PAPERS for _, items in p['blocks'] for q in items]
    bad = problems(all_items)
    print('checked %d items, %d disagreements' % (len(all_items), len(bad)))
    for p, k, want in bad:
        print(' !!', p[:90].replace('\n', ' '))
        print('    key:', k, '| independent:', want)
    sys.exit(1 if bad else 0)
