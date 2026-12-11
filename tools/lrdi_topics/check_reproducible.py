"""Fail if the emitted shelf changes between two runs of the same code.

`src/lrdi-topics.js` is generated, and a generated file is only verifiable if
running the generator twice produces the same bytes. It did not: the nearest
common ancestor for every grandchild in the Blood Relations papers is both Ram
and Sita, and `min()` over a set breaks that tie by Python's per-process string
hash. So `emit.py` wrote a different explanation depending on which process ran
it, and the diffs looked like content edits.

This check runs the emitter twice in separate processes with different hash
seeds -- which is exactly the condition that exposed the bug -- and compares the
output byte for byte. Nothing here inspects the content: a difference of any kind
is the failure, because the file is supposed to be a pure function of the code.

    python3 tools/lrdi_topics/check_reproducible.py
"""

import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EMIT = ROOT / 'tools' / 'lrdi_topics' / 'emit.py'
SEEDS = ['0', '1', '12345']


def run(seed, out):
    """Run the emitter with one hash seed, writing to a scratch file.

    The scratch path comes from the environment so this check never touches the
    committed `src/lrdi-topics.js` -- a check that rewrites a tracked file as a
    side effect is a check nobody can run locally without a dirty tree.
    """
    env = dict(os.environ, PYTHONHASHSEED=seed, ORBIT_LRDI_OUT=str(out))
    subprocess.run([sys.executable, str(EMIT)], check=True, cwd=str(ROOT), env=env,
                   stdout=subprocess.DEVNULL)
    data = out.read_bytes()
    return hashlib.sha256(data).hexdigest(), data


def main():
    with tempfile.TemporaryDirectory() as tmp:
        results = {}
        for seed in SEEDS:
            out = Path(tmp) / ('out-%s.js' % seed)
            digest, data = run(seed, out)
            results[seed] = (digest, data)

        digests = {seed: d for seed, (d, _) in results.items()}
        if len(set(digests.values())) != 1:
            print('FAIL: emit.py is not reproducible')
            for seed, d in digests.items():
                print('   PYTHONHASHSEED=%-6s sha256 %s' % (seed, d[:16]))
            # show the first differing line, which is always enough to find it
            base = results[SEEDS[0]][1].decode('utf-8').splitlines()
            for seed in SEEDS[1:]:
                other = results[seed][1].decode('utf-8').splitlines()
                for i, (a, b) in enumerate(zip(base, other), start=1):
                    if a != b:
                        print('\n   first difference (seed %s vs %s), line %d:' %
                              (SEEDS[0], seed, i))
                        print('     %s' % a.strip()[:150])
                        print('     %s' % b.strip()[:150])
                        break
            return 1

        digest = next(iter(digests.values()))
        # The committed file must be the one this code produces. A stale
        # src/lrdi-topics.js is worse than a missing one: it looks checked in and
        # the page serves it, so the papers a candidate sits are not the papers
        # the verifiers passed.
        committed = ROOT / 'src' / 'lrdi-topics.js'
        if committed.exists():
            on_disk = hashlib.sha256(committed.read_bytes()).hexdigest()
            if on_disk != digest:
                print('FAIL: src/lrdi-topics.js is stale -- rerun '
                      'tools/lrdi_topics/emit.py and commit it')
                print('   committed sha256 %s' % on_disk[:16])
                print('   emitted   sha256 %s' % digest[:16])
                return 1
            print('src/lrdi-topics.js matches the emitter')

        print('emit.py is reproducible across %d hash seeds: sha256 %s'
              % (len(SEEDS), digest[:16]))
        return 0


if __name__ == '__main__':
    sys.exit(main())
