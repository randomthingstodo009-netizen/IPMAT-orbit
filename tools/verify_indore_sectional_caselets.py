"""Re-derive the six Indore sectional caselets without scanning unrelated banks."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
questions = [
    f"sec-qa-m{paper}-q{question:02d}"
    for paper in range(7, 11)
    for question in range(1, 6)
] + [
    f"sec-qa-m{paper}-q{question:02d}"
    for paper in (11, 12)
    for question in range(26, 31)
]
command = [sys.executable, str(ROOT / "tools" / "di_tables" / "verify_tables.py")]
for question in questions:
    command.extend(("--question", question))
raise SystemExit(subprocess.run(command, cwd=ROOT).returncode)
