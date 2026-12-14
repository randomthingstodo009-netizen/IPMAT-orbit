"""Fail if the emitted LR shelf changes between two runs of the same code.

`src/lr-sets.js` is generated, so it is only verifiable if the generator is a
pure function of the code: run it twice, get the same bytes. This matters more
here than almost anywhere else on the site, because the whole LR shelf is a
build product. A shelf that shifts under a re-run means the papers a candidate
sits are not the papers `verify.py` passed, and the difference is invisible in
review -- the diff is 250 questions of prose.

The check runs the emitter three times in separate processes with different
hash seeds. A different seed is exactly the condition that exposes a set or
dict iteration order leaking into the output, which is how the LRDI shelf broke
once already: a tie between two equally good options was broken by Python's
per-process string hash, so the committed file was a coin flip.

Nothing here inspects the content. Any difference at all is the failure.

It also fails when the committed `src/lr-sets.js` is not what the emitter
produces, so a forgotten re-emit cannot pass by being merely self-consistent.
A stale generated file is worse than a missing one: it looks checked in, the
page serves it, and every gate that reads the emitter is testing something the
candidate never sees.

    python3 tools/lr_sets/check_reproducible.py
"""

import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EMIT = ROOT / 'tools' / 'lr_sets' / 'emit.py'
COMMITTED = ROOT / 'src' / 'lr-sets.js'
SEEDS = ['0', '1', '12345']


def run(seed, out):
    """Run the emitter with one hash seed, writing to a scratch file.

    The scratch path comes from the environment so this check never touches the
    committed shelf -- a check with a side effect on a tracked file cannot be
    run locally without dirtying the tree.
    """
    env = dict(os.environ, PYTHONHASHSEED=seed, ORBIT_LR_OUT=str(out))
    subprocess.run([sys.executable, str(EMIT)], check=True, cwd=str(ROOT),
                   env=env, stdout=subprocess.DEVNULL)
    data = out.read_bytes()
    return hashlib.sha256(data).hexdigest(), data


def main():
    with tempfile.TemporaryDirectory() as tmp:
        results = {}
        for seed in SEEDS:
            out = Path(tmp) / ('out-%s.js' % seed)
            results[seed] = run(seed, out)

        digests = {seed: d for seed, (d, _) in results.items()}
        if len(set(digests.values())) != 1:
            print('FAIL: tools/lr_sets/emit.py is not reproducible')
            for seed, d in digests.items():
                print('   PYTHONHASHSEED=%-6s sha256 %s' % (seed, d[:16]))
            # The first differing line is always enough to locate the fault.
            base = results[SEEDS[0]][1].decode('utf-8').splitlines()
            for seed in SEEDS[1:]:
                other = results[seed][1].decode('utf-8').splitlines()
                for i, (a, b) in enumerate(zip(base, other), start=1):
                    if a != b:
                        print('\n   first difference (seed %s vs %s), line %d:'
                              % (SEEDS[0], seed, i))
                        print('     %s' % a.strip()[:150])
                        print('     %s' % b.strip()[:150])
                        break
            return 1

        digest = next(iter(digests.values()))

        if COMMITTED.exists():
            on_disk = hashlib.sha256(COMMITTED.read_bytes()).hexdigest()
            if on_disk != digest:
                print('FAIL: src/lr-sets.js is stale -- rerun '
                      'tools/lr_sets/emit.py and commit it')
                print('   committed sha256 %s' % on_disk[:16])
                print('   emitted   sha256 %s' % digest[:16])
                return 1
            print('src/lr-sets.js matches the emitter')

        print('emit.py is reproducible across %d hash seeds: sha256 %s'
              % (len(SEEDS), digest[:16]))
        return 0


if __name__ == '__main__':
    sys.exit(main())
