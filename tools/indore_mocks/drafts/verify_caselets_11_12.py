"""Independent arithmetic checks for the unpublished sectional 11–12 caselets.

Run: python3 tools/indore_mocks/drafts/verify_caselets_11_12.py
This checks calculations, not question originality, level or UI integration.
"""
from fractions import Fraction

# Transcribed independently from the tables in the draft, rather than imported
# from a question-builder or from the answer explanations.
admissions = [(400, 20, 5000), (300, 40, 6000), (500, 30, 4000),
              (200, 50, 8000), (600, 25, 4000)]
receipts = [n * fee * (Fraction(1) - Fraction(pct, 200))
            for n, pct, fee in admissions]
assert receipts == [1800000, 1440000, 1700000, 1200000, 2100000]
assert receipts[1] == 1440000
assert sum(receipts) / sum(row[0] for row in admissions) == 4120
assert receipts[4] / receipts[2] == Fraction(21, 17)
assert receipts[0] / (200 * (1 - Fraction(50, 200))) == 12000
assert 30 + Fraction(100000, 4000 // 2 * 500) * 100 == 40

pumps = [(100, 10, 20), (80, 12, 25), (150, 8, 10),
         (120, 9, 25), (90, 10, 10)]
gross = [flow * 60 * hours for flow, hours, _ in pumps]
delivered = [g * Fraction(100 - row[2], 100) for g, row in zip(gross, pumps)]
assert gross == [60000, 57600, 72000, 64800, 54000]
assert delivered == [48000, 43200, 64800, 48600, 48600]
assert sum(delivered) == 253200
assert delivered[2] / sum(delivered) == Fraction(54, 211)
assert gross[1] * Fraction(5, 100) == 2880
assert delivered[2] / (9 * 60 * Fraction(75, 100)) == 160
assert delivered[3] == delivered[4] and gross[3] - gross[4] == 10800
print('10 caselet answers independently recomputed from the source tables')

# Check the actual draft text as well: a key or table edited without updating
# this independent calculation must fail rather than silently drift.
import re
from pathlib import Path
text = Path(__file__).with_name('sectionals_11_12_caselets.md').read_text(encoding='utf-8')
rows = re.findall(r'^\| ([A-E]) \| ([\d,]+) \| (\d+) \| ([\d,]+) \|$', text, re.M)
assert [(int(a.replace(',', '')), int(b), int(c.replace(',', '')))
        for _, a, b, c in rows] == admissions
rows = re.findall(r'^\| ([P-T]) \| (\d+) \| (\d+) \| (\d+) \|$', text, re.M)
assert [(int(a), int(b), int(c)) for _, a, b, c in rows] == pumps
expected = ['Rs 14,40,000', 'Rs 4,120', '21/17', 'Rs 12,000', '40%',
            '2,53,200 litres', '54/211', '2,880 litres',
            '160 litres/minute', '10,800 litres']
questions = re.split(r'^### (?:11|12)-DI-\d+\s*$', text, flags=re.M)[1:]
assert len(questions) == len(expected)
for number, (body, value) in enumerate(zip(questions, expected), 1):
    opts = dict(re.findall(r'^([A-D])\. (.+?)\s*$', body, re.M))
    key = re.search(r'\*\*Answer: ([A-D])\.\*\*', body)
    assert len(opts) == 4 and len(set(opts.values())) == 4 and key, number
    assert opts[key.group(1)] == value, (number, opts, value)
print('Source table transcriptions, option uniqueness and keys match calculations')
