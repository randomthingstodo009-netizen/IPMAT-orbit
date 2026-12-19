"""Fail if a provider API key has leaked into anything we publish.

Every AI provider key belongs in Supabase's secret store and is read with
Deno.env.get at runtime, so it can never reach a browser. That is a design
promise, and promises decay — a key pasted into the Edge Function "just to test
it", or into a config file, would be live for anyone who views the built page.

This scans the artefacts that actually ship (index.html and the content pages)
and the source tree, and fails the build on a key-shaped string. It is a
pattern check, not a secret scanner: it will not find a key that looks like
nothing, but it will find the exact mistake people make.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent

# Provider shapes. Deliberately specific: a bare 40-char hex string is also a
# commit hash, an S3 signature or a hash digest, and flagging those would make
# the check noise that gets deleted.
PATTERNS = [
    ('openrouter', re.compile(r'sk-or-v1-[A-Za-z0-9]{32,}')),
    ('openai', re.compile(r'sk-proj-[A-Za-z0-9_-]{32,}')),
    ('anthropic', re.compile(r'sk-ant-[A-Za-z0-9_-]{32,}')),
    ('google', re.compile(r'AIza[0-9A-Za-z_-]{35}')),
    ('supabase_secret', re.compile(r'sb_secret_[A-Za-z0-9_-]{20,}')),
    ('service_role_jwt', re.compile(r'service_role')),
]

# What publishes, plus the source that decides what publishes.
SCAN = ['index.html', 'robots.txt', 'sitemap.xml', 'llms.txt']
SCAN_DIRS = ['pages', 'src', 'supabase/functions']


def targets():
    for name in SCAN:
        path = ROOT / name
        if path.exists():
            yield path
    for folder in SCAN_DIRS:
        base = ROOT / folder
        if base.exists():
            for path in base.rglob('*'):
                if path.is_file() and path.suffix in {'.js', '.ts', '.html', '.json'}:
                    yield path


def main():
    problems = []
    scanned = 0
    for path in targets():
        scanned += 1
        text = path.read_text(encoding='utf-8', errors='ignore')
        for name, pattern in PATTERNS:
            for match in pattern.finditer(text):
                # Report the location, never the value: printing it would be the
                # same leak in a different place.
                line = text[:match.start()].count('\n') + 1
                problems.append(f'{path.relative_to(ROOT)}:{line}: a {name} key is present')

    if problems:
        print(f'{len(problems)} leaked credential(s):', file=sys.stderr)
        for problem in problems:
            print('  ' + problem, file=sys.stderr)
        print('\nMove the key to Supabase Edge Function secrets and delete the '
              'leaked one at the provider.', file=sys.stderr)
        return 1

    print(f'no provider keys in {scanned} shipped or published files')
    return 0


if __name__ == '__main__':
    sys.exit(main())
