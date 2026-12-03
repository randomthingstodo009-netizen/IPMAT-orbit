"""Syntax-check every shell script embedded in a GitHub workflow.

CI runs the workflow YAML, but nothing in CI ever validated the shell inside
it, so two deploy-only failures (a `fi` left out of a block, and a missing
Python import inside a heredoc) passed every check and only failed after
merge, on main, where the deploy runs.

This walks every `run:` block and pipes it through `bash -n`, which parses
without executing. It does not prove a step does the right thing — the deploy
simulation does that — but it does prove the script is syntactically whole.
"""
from pathlib import Path
import re
import subprocess
import sys

WORKFLOWS = Path(__file__).resolve().parent.parent / '.github' / 'workflows'


def run_blocks(path):
    """Yield (line_number, script) for each `run:` block.

    Parsed by eye rather than with a YAML library, so the tool works anywhere
    Python does. A block is the `run:` line plus every following line indented
    deeper than it, with that indentation stripped.
    """
    lines = path.read_text(encoding='utf-8').splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped.startswith('- run:') and not stripped.startswith('run:'):
            index += 1
            continue
        indent = len(line) - len(line.lstrip())
        rest = stripped.split('run:', 1)[1].strip()
        index += 1
        if rest and rest not in ('|', '>', '|-', '>-'):
            yield index, rest
            continue
        block = []
        while index < len(lines):
            current = lines[index]
            if current.strip() and (len(current) - len(current.lstrip())) <= indent:
                break
            block.append(current[indent + 2:] if len(current) > indent + 2 else '')
            index += 1
        yield index - len(block), '\n'.join(block)


def main():
    checked = 0
    problems = []
    for workflow in sorted(WORKFLOWS.glob('*.yml')):
        for line, script in run_blocks(workflow):
            if not script.strip():
                continue
            checked += 1
            result = subprocess.run(['bash', '-n'], input=script,
                                    capture_output=True, text=True)
            if result.returncode != 0:
                problems.append(f'{workflow.name}:{line}: {result.stderr.strip()}')
    if problems:
        print(f'{len(problems)} shell block(s) will not parse:', file=sys.stderr)
        for problem in problems:
            print('  ' + problem, file=sys.stderr)
        return 1
    print(f'{checked} workflow shell blocks parse cleanly')
    return 0


if __name__ == '__main__':
    sys.exit(main())
