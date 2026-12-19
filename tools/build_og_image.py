"""Draw the social preview card from the site's own numbers.

The card is the first thing a stranger sees when the link is shared, so it is
the worst possible place to type a number by hand. It said "14 full mocks" for
a long time while the library held 35, because the sentence was written once
and the library kept growing. Nothing failed; the number simply stopped being
true.

So the text drawn here comes from `tools/shelf_counts.py`, and the line that was
drawn is written beside the image as `og-image.txt`. `tools/check_site_claims.py`
compares that sidecar with the current numbers, which means an added paper fails
the build instead of shipping a card that undersells the site.

Usage:

    python3 tools/build_og_image.py            # redraw og-image.png
    python3 tools/build_og_image.py --print    # just show the line it would draw

Needs ImageMagick (`convert`) on PATH. The three static faces it uses live in
assets/fonts/og/ and were cut once from the variable fonts the site inlines, so
the card is drawn in the same typefaces the page uses.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

import shelf_counts  # noqa: E402

OUT = ROOT / 'og-image.png'
SIDECAR = ROOT / 'og-image.txt'
FONTS = ROOT / 'assets' / 'fonts' / 'og'

# The card's palette, the same tokens the page uses.
BG = '#f5f6f0'
INK = '#16241d'
GREEN = '#32664f'
MUTED = '#6b7a6b'
CORAL = '#df9c80'

WIDTH, HEIGHT = 1200, 630


def text_lines() -> list[str]:
    """The two lines under the wordmark, from the derived counts."""
    c = shelf_counts.counts()
    return [
        f"{c['pattern']} pattern mocks · {c['previous_year']} PYQ papers · {c['sectionals']} sectionals",
        f"{c['questions']:,} questions · Free, and stays free.",
    ]


def drawn_text() -> str:
    """Everything printed on the card, in the order it is drawn."""
    return '\n'.join(['Orbit', 'Your IPMAT, in orbit.'] + text_lines())


def build(out: Path) -> None:
    jakarta = str(FONTS / 'plus-jakarta-sans-800.ttf')
    dm_sans = str(FONTS / 'dm-sans-400.ttf')
    line1, line2 = text_lines()

    args = [
        'convert',
        '-size', f'{WIDTH}x{HEIGHT}', f'xc:{BG}',
        # The mark: a ring, the body at its centre, and one orbit in coral.
        # Drawn rather than imported so the card has no external dependency and
        # scales cleanly if the size ever changes.
        '-fill', 'none', '-stroke', GREEN, '-strokewidth', '4',
        '-draw', 'circle 196,297 196,202',
        '-fill', GREEN, '-stroke', 'none',
        '-draw', 'circle 196,297 196,286',
        '-fill', 'none', '-stroke', CORAL, '-strokewidth', '4',
        '-draw', 'ellipse 92,297 20,30 0,360',
        # ImageMagick keeps -stroke until it is told otherwise, and a stroked
        # letterform is both bolder and off-colour. Text is fill only.
        '-stroke', 'none',
        # The wordmark and the promise.
        '-font', jakarta, '-pointsize', '96', '-fill', INK,
        '-annotate', '+360+268', 'Orbit',
        '-font', dm_sans, '-pointsize', '54', '-fill', GREEN,
        '-annotate', '+362+345', 'Your IPMAT, in orbit.',
        # The counts. These are the whole point of the card.
        '-font', dm_sans, '-pointsize', '38', '-fill', MUTED,
        '-annotate', '+362+415', line1,
        '-annotate', '+362+472', line2,
        # 8-bit with no alpha: the previews a share card is pasted into are
        # often JPEGs, and a 16-bit PNG with an alpha channel inflates badly.
        '-depth', '8', '-alpha', 'remove', '-alpha', 'off',
        str(out),
    ]
    subprocess.run(args, check=True)


def main(argv: list[str]) -> int:
    if '--print' in argv:
        print(drawn_text())
        return 0
    build(OUT)
    SIDECAR.write_text(drawn_text() + '\n', encoding='utf-8')
    print(f'Wrote {OUT.relative_to(ROOT)} and {SIDECAR.relative_to(ROOT)}')
    for line in text_lines():
        print(f'  {line}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
