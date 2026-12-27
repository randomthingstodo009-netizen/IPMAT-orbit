#!/usr/bin/env python3
"""Build a compact, deterministic manifest for the Daily VARC image importer."""
import argparse
import gzip
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'src/daily-varc-data.js'
MARKER = 'window.ORBIT_DAILY = '


def key(term):
    import unicodedata
    text = unicodedata.normalize('NFKD', term).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', text)).strip('-')[:120]


def build():
    raw = SOURCE.read_text(encoding='utf-8')
    if MARKER not in raw:
        raise SystemExit('Daily VARC source marker is missing.')
    data = json.loads(raw.split(MARKER, 1)[1].rsplit(';', 1)[0])
    words = {}
    for lesson in data.get('lessons', []):
        for card in lesson.get('vocabulary', {}).get('cards', []):
            if card.get('kind') != 'word':
                continue
            term = card.get('term', '').strip()
            if not term or not card.get('meaning'):
                raise SystemExit('A vocabulary card has no term or definition.')
            normalized = term.casefold()
            row = {
                'term': term,
                'meaning': card['meaning'].strip(),
                'usage': (card.get('usage') or '').strip(),
                'pos': (card.get('pos') or '').strip(),
                'synonyms': [str(x).strip() for x in card.get('synonyms', []) if str(x).strip()][:12],
            }
            prior = words.get(normalized)
            if prior and prior != row:
                raise SystemExit(f'Inconsistent revisions for {term!r}; review the source data first.')
            words[normalized] = row
    by_key = {}
    for row in words.values():
        slug = key(row['term'])
        if not slug or slug in by_key:
            raise SystemExit(f'Image-key collision for {row["term"]!r} and {by_key.get(slug)!r}.')
        by_key[slug] = row['term']
    if len(words) != int(data.get('totalWords', -1)):
        raise SystemExit(f'Expected {data.get("totalWords")} distinct words, found {len(words)}.')
    return sorted(words.values(), key=lambda x: key(x['term']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='b2-staging/daily-varc-image-manifest.json.gz')
    args = parser.parse_args()
    rows = build()
    payload = json.dumps({'items': rows}, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    packed = gzip.compress(payload, compresslevel=9, mtime=0)
    dest = ROOT / args.output
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(packed)
    print(json.dumps({'words': len(rows), 'json_bytes': len(payload), 'gzip_bytes': len(packed),
                      'sha256': hashlib.sha256(payload).hexdigest(), 'output': str(dest.relative_to(ROOT))}))


if __name__ == '__main__':
    main()
