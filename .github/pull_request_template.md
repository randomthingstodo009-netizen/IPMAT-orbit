## What this changes

<!-- One or two sentences. What is different after this PR? -->

## Why

<!-- The problem this solves. Link an issue if there is one. -->

## How it was checked

<!--
Tick what you ran. CI runs all of it, but saying what you did locally is
useful when something fails.
-->

- [ ] `python3 build.py` run, and `index.html` committed
- [ ] `python3 tools/audit_bank.py` — 360/360 solved, 0 key mismatches
- [ ] `node tools/smoke_test.js` — passes
- [ ] `python3 tools/secret_scan.py` — clean
- [ ] If generated data changed, the generator was re-run and matches

## Anything a reviewer should know

<!--
Optional, but useful for:
  - a deliberate trade-off
  - a follow-up you did NOT do in this PR
  - a place where you were unsure
-->

---

<sub>
See [CONTRIBUTING.md](../CONTRIBUTING.md) for the rules CI enforces.
`index.html` is generated — run `python3 build.py` and commit the rebuild.
</sub>
