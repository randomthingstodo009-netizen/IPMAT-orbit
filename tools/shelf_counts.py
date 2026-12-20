"""How many papers Orbit actually has, derived rather than typed.

The share card used to promise "14 full-length mocks" while the library held 26
full-length papers and the Mock shelf offered 77 sectionals. Nothing was
broken; the number was simply a sentence somebody wrote once, and paper counts
change. So the counts live here, computed from `src/mock-data.js`, and every
place that states a number imports them.

What is counted, and why it is counted this way:

  full_length   Every paper in `papers`, which is every full sitting: the real
                published papers and the pattern papers. This is the number the
                Mock shelf reads as "All Mocks" minus the previous-year shelf.

  sectionals    A sectional is one section sat under the clock. Three sources:
                the ten Indore short-answer papers (topics with an `sa`
                section), the QA MCQ sectionals on the practice shelf, and the
                VARC and LRDI sectionals filed there the same way. Which
                practice-shelf sets count is decided by the same rules the app
                uses in `src/mocks.js::sectionalMcqSets`, because a page that
                counted differently from the tab would be its own bug.

  questions     Every question in the bank. Full papers and sectionals are
                drawn from it, so the papers can never claim more questions
                than the bank holds.

Run directly to print them:

    python3 tools/shelf_counts.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOCK_DATA = ROOT / 'src' / 'mock-data.js'
DUMP_SCRIPT = ROOT / 'tools' / 'shelf_counts_dump.js'

# One entry per practice-stream sectional the app files on the Sectional tab.
# Kept as a constant so a future stream is a one-line change, not a new rule.
STREAMS = ('QA', 'VARC', 'LRDI')


def load_from_file(path: Path | None = None) -> dict:
    """Just the JSON in src/mock-data.js. Exact, but incomplete.

    The VARC and LRDI sectionals are injected by their own scripts at load, so
    this undercounts the Sectional tab. Use `load_runtime()` for anything a
    visitor will read; this is kept for callers that only need the bank.
    """
    source = (path or MOCK_DATA).read_text(encoding='utf-8')
    return json.loads(source.split('=', 1)[1].strip().rstrip(';'))


def load_runtime() -> dict:
    """The library as the page actually builds it, sectionals included.

    Delegates to tools/shelf_counts_dump.js, which loads the same scripts in
    the same order the built page does. Falls back to the JSON file only if
    node is unavailable, and says so on stderr, because a count that silently
    changes meaning is the bug this module exists to prevent.
    """
    try:
        out = subprocess.run(['node', str(DUMP_SCRIPT)], capture_output=True,
                             text=True, check=True, cwd=str(ROOT))
    except (OSError, subprocess.CalledProcessError) as err:
        detail = getattr(err, 'stderr', '') or str(err)
        raise SystemExit('shelf_counts: could not read the runtime library — '
                         f'{detail.strip()[:400]}')
    return json.loads(out.stdout)


def sentences(text: str) -> int:
    """Lower bound on sentence count, for explaining what an explanation holds.

    Only counts a full stop or question mark followed by a space and a capital,
    because the explanations are full of decimals, "e.g." and abbreviations that
    a naive split would miscount.
    """
    return len(re.findall(r'[.?]\s+[A-Z]', text or '')) + 1


def qa_mark(topic: dict) -> str:
    """How a short-answer paper is marked: QA is +4/0, VARC follows the MCQ scheme."""
    for section in topic.get('sections') or []:
        if section.get('qtype') == 'sa':
            return section.get('marking') or 'the short-answer scheme'
    return 'the short-answer scheme'


def sal_count(topics: list[dict]) -> int:
    return len([t for t in topics if any(s.get('qtype') == 'sa' for s in t.get('sections') or [])])


def sectional_mcq(practice: list[dict], stream: str) -> list[dict]:
    """Mirror of `sectionalMcqSets` in src/mocks.js.

    The rules, in the app's own order: a set counts only if it declares itself
    a sectional (or a short one, or one with a block of its own); it must reach
    the 25-question section length unless it declared itself short or blocked;
    and it must resolve to at least one section type.
    """
    entry = next((p for p in practice if p.get('stream') == stream), None)
    if not entry:
        return []
    out = []
    for group in entry.get('groups') or []:
        for item in group.get('items') or []:
            declared_block = bool(item.get('blocks'))
            if item.get('kind') != 'sectional' and not item.get('shortSectional') and not declared_block:
                continue
            if (item.get('questionCount') or 0) < 25 and not item.get('shortSectional') and not declared_block:
                continue
            sections = item.get('sections') or []
            types = []
            if item.get('shortSectional') or declared_block:
                types = item.get('blocks') or ['di']
            else:
                for section in sections:
                    if section.get('qtype') == 'mixed':
                        types.extend(['mcq', 'sa'])
                    elif section.get('qtype') in ('mcq', 'sa'):
                        types.append(section['qtype'])
            if not types:
                continue
            out.append({
                'title': item.get('title', ''),
                'group': group.get('group', ''),
                # A block-named paper is filed under its block; the rest under
                # their section type. The label is for prose, not for counting.
                'kind': '+'.join(sorted(set(types))),
                'questions': item.get('questionCount') or 0,
                'minutes': item.get('durationMin') or 0,
                'stream': stream,
            })
    return out


def counts(data: dict | None = None) -> dict:
    """Every number the site states about its own shelves."""
    data = data if data is not None else load_runtime()
    papers = data.get('papers') or []
    practice = data.get('practice') or []
    topics = data.get('topics') or []

    by_stream = {stream: sectional_mcq(practice, stream) for stream in STREAMS}
    sectionals = sal_count(topics) + sum(len(v) for v in by_stream.values())
    return {
        'full_length': len(papers),
        'sectionals': sectionals,
        'questions': len(data.get('bank') or {}),
        # The breakdown, so a page can say what a sectional count is made of
        # instead of leaving a reader to wonder what is included.
        'sa_sectionals': sal_count(topics),
        'stream_sectionals': {stream: len(v) for stream, v in by_stream.items()},
        # Real published papers versus ones written to a published pattern.
        'previous_year': len([p for p in papers if 'previous year' in (p.get('exam') or '').lower()]),
        'pattern': len(papers) - len([p for p in papers if 'previous year' in (p.get('exam') or '').lower()]),
    }


def share_line(mark=' · ') -> str:
    """The one-line claim on the social card, from the same numbers."""
    c = counts()
    return (f"Plan{mark}practise{mark}{c['pattern']} pattern mocks"
            f"{mark}{c['previous_year']} previous-year papers"
            f"{mark}{c['sectionals']} sectionals{mark}{c['questions']:,}+ questions")


if __name__ == '__main__':
    c = counts()
    print(json.dumps(c, indent=2))
