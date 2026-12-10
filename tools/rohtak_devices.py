"""Prove every LR device can supply the items the rebuild asks of it.

    python3 tools/rohtak_devices.py

`rohtak_rebuild` sizes each authored device by a fixed count. Every generator
is parametric -- `series(k)` reads rule `k % 16`, `analogy(k)` reads pair
`k % 15` -- so asking for more items than the device has distinct content
does not fail. It quietly wraps, the same prompt enters the pool twice under
two ids, and two papers end up asking the same question. Nothing downstream
catches it: both copies are answered, both are explained, and the papers look
complete.

This checks the property directly: generate well past the demanded count and
count DISTINCT PROMPTS. A device that cannot reach its share stops the build
here, where the fix is to add a rule or a table row, rather than after five
papers have been dealt around a duplicate.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rohtak_lr  # noqa: E402
import rohtak_rebuild as RB  # noqa: E402

GENERATORS = {name: gen for name, gen, _ in RB.AUTHORED_LR}


def main() -> int:
    problems = []
    print(f"{'device':18}{'demanded':>9}{'distinct':>9}   verdict")
    for name, gen, asked in RB.AUTHORED_LR:
        seen = set()
        malformed = []
        # Ask for far more than the paper needs: wrapping shows up immediately.
        for k in range(asked * 4):
            try:
                prompt, opts, ans, _expl, _short = gen(k)
            except Exception as exc:                      # noqa: BLE001
                malformed.append(f"k={k}: {exc}")
                continue
            if len(opts) != 4 or len({str(o) for o in opts}) != 4:
                malformed.append(f"k={k}: options are not four distinct values")
                continue
            if not (isinstance(ans, int) and 0 <= ans < 4):
                malformed.append(f"k={k}: key {ans!r} outside the option list")
                continue
            seen.add(prompt)
        ok = len(seen) >= asked and not malformed
        print(f"{name:18}{asked:>9}{len(seen):>9}   {'ok' if ok else 'SHORT'}")
        if len(seen) < asked:
            problems.append(f"{name}: asks for {asked}, can only make "
                            f"{len(seen)} distinct items")
        if malformed:
            problems.append(f"{name}: {malformed[0]}"
                            + (f" (+{len(malformed)-1} more)" if len(malformed) > 1 else ""))

    if problems:
        print("\nREFUSING: an authored device cannot meet its share")
        for p in problems:
            print("  " + p)
        return 1
    total = sum(asked for _, _, asked in RB.AUTHORED_LR)
    print(f"\nall devices supply their share ({total} authored items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
