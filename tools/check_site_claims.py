"""Guard the numbers the site states about itself.

The shared link promised "14 full mocks" while the library held 35, and the
sectional page promised 20 while the Sectional tab listed 77. Both were true
when written. Nothing failed when they stopped being true, because nothing was
checking, and the cost is a stranger deciding the site is smaller than it is.

So: every count the site states is derived by `tools/shelf_counts.py`, and this
gate asserts that the places which publish a number agree with it.

What is checked:

  1. index.html        the og:/twitter: description and the card's own text
  2. og-image.txt      the sidecar recording what was drawn onto the card
  3. pages/*           every content page's description and lede
  4. every HTML file   no stale count survives anywhere ("14 full", "20 free")
  5. in-app copy       accounts.js does not type a paper count

Checks 1, 2 and 5 are exact. Check 3 is exact for the mock and sectional pages,
whose numbers come from the same data. Check 4 is a denylist of the specific
claims that have already gone stale, so a regression cannot quietly return.

Run it with no arguments:

    python3 tools/check_site_claims.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

import shelf_counts  # noqa: E402

failures: list[str] = []


def ok(name: str, cond: bool, detail: str = '') -> None:
    if cond:
        print(f'  ok   {name}')
    else:
        print(f'  FAIL {name}' + (f' :: {detail}' if detail else ''))
        failures.append(name)


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding='utf-8')


def strip_js_comments(text: str) -> str:
    """Remove /* */ and // comments from JavaScript.

    A comment explaining why the copy no longer says "all 14 mocks" must not
    itself trip the check for "all 14 mocks". Only what a visitor can read
    counts, so comments come out first. Line comments are matched only when
    they are not inside a URL, which is the one place a // means something
    else in this codebase.
    """
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    return re.sub(r'(?<!:)//[^\n]*', '', text)


# The specific sentences that were wrong, and what makes them wrong. A count
# that appears without its noun is not caught here; these are the claims that
# have actually drifted, kept so they cannot drift back.
STALE = [
    (r'14\s+(?:full[- ]length\s+)?mocks', 'used to say 14 mocks'),
    (r'all\s+14\s+mocks', 'used to unlock "all 14 mocks"'),
    (r'all\s+14\s+papers', 'used to unlock "all 14 papers"'),
    (r'\b20\s+(?:free\s+)?(?:IPMAT\s+)?sectional', 'used to say 20 sectionals'),
    (r'3,000\+\s+question', 'used to say 3,000+ questions'),
]


def main() -> int:
    print('site claims')
    c = shelf_counts.counts()

    # ---- 1. the share card's text, in the built page --------------------
    html = read('index.html')
    for tag in ('og:description', 'twitter:description'):
        m = re.search(rf'<meta property="{tag}" content="([^"]*)"', html) \
            or re.search(rf'<meta name="{tag}" content="([^"]*)"', html)
        body = m.group(1) if m else ''
        ok(f'{tag} states the real number of pattern mocks',
           f"{c['pattern']} original full-length" in body, body)
        ok(f'{tag} states the real number of previous-year papers',
           f"{c['previous_year']} real previous-year papers" in body, body)
        ok(f'{tag} states the real number of sectionals',
           str(c['sectionals']) in body, body)
        ok(f'{tag} states the real question count',
           f"{c['questions']:,}" in body, body)

    # ---- 2. the card image's own text -----------------------------------
    sidecar = ROOT / 'og-image.txt'
    ok('the share card has a record of what it drew', sidecar.exists(),
       'og-image.txt is missing; run tools/build_og_image.py')
    if sidecar.exists():
        drawn = sidecar.read_text(encoding='utf-8')
        ok('the card states the real number of pattern mocks',
           f"{c['pattern']} pattern mocks" in drawn, drawn)
        ok('the card states the real number of previous-year papers',
           f"{c['previous_year']} PYQ papers" in drawn, drawn)
        ok('the card states the real number of sectionals',
           f"{c['sectionals']} sectionals" in drawn, drawn)
        ok('the card states the real question count',
           f"{c['questions']:,} questions" in drawn, drawn)
        # And the image the sidecar describes is the one on disk.
        png = (ROOT / 'og-image.png').read_bytes()
        ok('the card image is present and is a PNG',
           png[:8] == b'\x89PNG\r\n\x1a\n' and len(png) > 5000,
           f'{len(png)} bytes')

    # ---- 3. the content pages -------------------------------------------
    mock_page = read('pages/ipmat-mock-tests/index.html')
    ok('the mock page states the real number of full papers',
       f"{c['full_length']} full-length papers" in mock_page
       or f"{c['full_length']} free full-length" in mock_page,
       re.search(r'\d+ free full-length', mock_page))
    sectional_page = read('pages/ipmat-sectional-mocks/index.html')
    ok('the sectional page states the real number of sectionals',
       f"Orbit has {c['sectionals']} sectional papers" in sectional_page,
       re.search(r'Orbit has \d+ sectional papers', sectional_page))
    for stream, label in (('QA', 'QA MCQ sectionals'), ('VARC', 'VARC sectionals'),
                          ('LRDI', 'LRDI sectionals')):
        want = f"<b>{c['stream_sectionals'][stream]}</b><span>{label}</span>"
        ok(f'the sectional page states the real {label} count',
           want in sectional_page, want)

    # ---- 4. no stale count anywhere published ---------------------------
    published = [Path('index.html'), Path('robots.txt'), Path('sitemap.xml'), Path('llms.txt')]
    published += sorted(Path('.').glob('pages/*/index.html'))
    published += sorted(Path('.').glob('papers/*.html'))
    for path in published:
        text = (ROOT / path).read_text(encoding='utf-8')
        # index.html carries the whole app inline, comments included.
        if path.suffix == '.html':
            text = strip_js_comments(text)
        for pattern, why in STALE:
            hit = re.search(pattern, text, re.IGNORECASE)
            ok(f'{path} carries no stale count ({pattern})', hit is None,
               f'{why}: {hit.group(0) if hit else ""}')

    # ---- 5. in-app copy does not type a paper count ---------------------
    # Two files make this promise to a student who has just been blocked, which
    # is the worst moment to be told a number that is wrong.
    for path, helper in (('src/accounts.js', 'mockCopy'),
                         ('src/auth.js', 'allPapers')):
        code = strip_js_comments(read(path))
        typed = re.search(r'(?:all|unlocks)\s+\d+\s+(?:mocks|papers)', code)
        ok(f'{path} reads the paper count instead of typing it', typed is None,
           typed.group(0) if typed else '')
        ok(f'{path} has a way to say the count', f'{helper}()' in code)

    print()
    if failures:
        print(f'FAILURES: {len(failures)} — ' + ', '.join(failures))
        return 1
    print(f'{c["full_length"]} full papers · {c["sectionals"]} sectionals · '
          f'{c["questions"]:,} questions — every published claim agrees')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
