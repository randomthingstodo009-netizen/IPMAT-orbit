"""Emit printable question papers and answer keys from the shipped bank.

The app is where a paper is taken, but a paper also has to exist as a document:
something a student can print, mark with a pen, and check against a key without
a browser. These files are generated from src/mock-data.js, so they cannot drift
from what the app serves.

    python3 tools/fl_indore/print_paper.py            # every shipped mock
    python3 tools/fl_indore/print_paper.py indore-exam-05

Output lands in papers/ as one question paper and one answer key per mock.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "papers"

# Only papers that still ship. The two Starter mocks and the four Foundation
# mocks were withdrawn for falling below exam standard, so their printed papers
# are gone from papers/ as well: a printed copy of a retired paper would outlive
# the decision to retire it.
PAPERS = {
    "indore-exam-07": ("ipmat-indore-exam-07", "Exam Mock 05"),
    "indore-exam-06": ("ipmat-indore-exam-06", "Exam Mock 04"),
    "indore-exam-05": ("ipmat-indore-exam-05", "Exam Mock 03"),
}

# key, heading, count line, marking line
SECTION_ORDER = [
    ("qa-sa", "SECTION I — QUANTITATIVE ABILITY (SHORT ANSWER)",
     "15 questions · 60 marks · 40 minutes",
     "+4 for a correct answer · no negative marking · whole numbers only"),
    ("qa-mcq", "SECTION II — QUANTITATIVE ABILITY (MULTIPLE CHOICE)",
     "30 questions · 120 marks · 40 minutes",
     "+4 for a correct answer · −1 for a wrong answer"),
    ("varc", "SECTION III — VERBAL ABILITY & READING COMPREHENSION",
     "45 questions · 180 marks · 40 minutes",
     "+4 for a correct answer · −1 for a wrong answer"),
]

CSS = """
:root { --ink:#1c2718; --muted:#5b6a55; --line:#c9d3c1; --bg:#ffffff; }
* { box-sizing:border-box; }
body { margin:0; background:#eef1e8; color:var(--ink);
  font:11.5pt/1.55 Georgia, 'Times New Roman', serif; }
.sheet { background:var(--bg); max-width:52rem; margin:1.5rem auto; padding:2.4rem 2.8rem 3rem;
  box-shadow:0 1px 3px rgba(0,0,0,.14); }
header.paper-head { border-bottom:2px solid var(--ink); padding-bottom:.8rem; margin-bottom:1.4rem; }
h1 { font-size:1.5rem; margin:0 0 .35rem; letter-spacing:-.01em; }
.sub { color:var(--muted); font-size:.92rem; margin:0; }
.meta { display:flex; flex-wrap:wrap; gap:.4rem 1.4rem; margin:.9rem 0 0;
  font-size:.85rem; color:var(--muted); }
.meta b { color:var(--ink); }
h2.sec { font-size:1rem; letter-spacing:.06em; margin:2rem 0 .2rem; padding:.5rem .7rem;
  background:#f2f5ec; border-left:4px solid var(--ink); }
.sec-note { margin:.1rem 0 1.1rem .7rem; font-size:.83rem; color:var(--muted); font-style:italic; }
.passage { border:1px solid var(--line); background:#fbfcf8; padding:.9rem 1rem; margin:.8rem 0 1rem;
  font-size:.92rem; }
.passage .tag { display:block; font-family:system-ui,sans-serif; font-size:.66rem; letter-spacing:.09em;
  text-transform:uppercase; color:var(--muted); margin-bottom:.45rem; }
.passage p { margin:0 0 .7rem; }
.passage p:last-child { margin-bottom:0; }
table.data { border-collapse:collapse; width:100%; margin:.6rem 0 .2rem; font-size:.9rem;
  font-family:system-ui,sans-serif; }
table.data th, table.data td { border:1px solid var(--line); padding:.32rem .5rem; text-align:left; }
table.data th { background:#f2f5ec; }
.q { margin:0 0 1.15rem; break-inside:avoid; }
.q .stem { margin:0 0 .35rem; }
.q .num { font-weight:700; }
.opts { list-style:none; margin:.2rem 0 0; padding:0 0 0 1.6rem;
  display:grid; grid-template-columns:1fr 1fr; gap:.12rem 1.6rem; }
.opts li { font-size:.95rem; }
.opts .k { color:var(--muted); }
.blank { display:inline-block; min-width:5.5rem; border-bottom:1px solid var(--ink); }
.jumble { white-space:pre-line; font-size:.94rem; margin:.3rem 0 0 1.6rem; }
footer.paper-foot { margin-top:2.4rem; border-top:1px solid var(--line); padding-top:.7rem;
  font-size:.78rem; color:var(--muted); }
/* answer key */
.key-row { margin:0 0 .95rem; break-inside:avoid; }
.key-top { display:flex; gap:.6rem; align-items:baseline; }
.key-num { font-weight:700; min-width:2.6rem; }
.key-ans { font-weight:700; }
.key-why { margin:.2rem 0 0 3.2rem; font-size:.9rem; color:#2f3a2b; white-space:pre-line; }
.grid { display:grid; grid-template-columns:repeat(5,1fr); gap:.25rem .8rem; font-size:.9rem;
  font-family:system-ui,sans-serif; }
.grid span { border-bottom:1px dotted var(--line); padding:.12rem 0; }
.pill { display:inline-block; font-family:system-ui,sans-serif; font-size:.66rem; letter-spacing:.06em;
  text-transform:uppercase; background:#e8eee1; border-radius:.6rem; padding:.08rem .5rem;
  color:var(--muted); margin-left:.4rem; }
@media print {
  body { background:#fff; font-size:10.5pt; }
  .sheet { box-shadow:none; margin:0; max-width:none; padding:0 0 1rem; }
  h2.sec { break-after:avoid; }
  .q { break-inside:avoid; }
  @page { margin:16mm 15mm; }
}
"""


def esc(text):
    return html.escape(str(text))


def passage_html(text, kind):
    """Render a passage or a caselet. Markdown tables become real tables."""
    blocks = [b for b in re.split(r"\n\s*\n", str(text)) if b.strip()]
    tag = "Data caselet" if kind == "data" else "Passage"
    out = [f'<div class="passage"><span class="tag">{tag}</span>']
    for block in blocks:
        lines = [l for l in block.strip().splitlines() if l.strip()]
        if lines and all(l.strip().startswith("|") for l in lines):
            rows = []
            for line in lines:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if all(set(c) <= set("-: ") for c in cells):
                    continue                       # the markdown rule row
                rows.append(cells)
            if rows:
                out.append('<table class="data"><thead><tr>'
                           + "".join(f"<th>{esc(c)}</th>" for c in rows[0])
                           + "</tr></thead><tbody>")
                for row in rows[1:]:
                    out.append("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>")
                out.append("</tbody></table>")
        else:
            out.append("<p>" + esc(" ".join(l.strip() for l in lines)) + "</p>")
    out.append("</div>")
    return "\n".join(out)


def question_html(q, number, show_passage_under=None):
    """One question. A passage is printed once, above the first question that uses it."""
    parts = []
    if show_passage_under:
        kind = "data" if str(q.get("topic", "")).startswith("Data Interpretation") else "text"
        parts.append(passage_html(q["passage"], kind))
    parts.append('<div class="q">')
    stem = esc(q["prompt"]).replace("\n", "<br>")
    if q["qtype"] == "mcq":
        parts.append(f'<p class="stem"><span class="num">{number}.</span> {stem}</p>')
        opts = []
        for i, opt in enumerate(q["options"]):
            opts.append(f'<li><span class="k">({i + 1})</span> {esc(opt)}</li>')
        parts.append('<ol class="opts">' + "".join(opts) + "</ol>")
    else:
        parts.append(f'<p class="stem"><span class="num">{number}.</span> {stem}</p>')
        parts.append('<p class="jumble">Answer: <span class="blank"></span></p>')
    parts.append("</div>")
    return "\n".join(parts)


def caselet_range(paper, bank):
    """(first, last) overall question numbers of the shared data caselet."""
    numbers, n, hit = {}, 0, []
    for key, _h, _n, _m in SECTION_ORDER:
        for qid in [q for s in paper["sections"] if s["key"] == key for q in s["questionIds"]]:
            n += 1
            numbers[qid] = n
            if str(bank[qid].get("topic", "")).startswith("Data Interpretation"):
                hit.append(n)
    return (min(hit), max(hit)) if hit else None


def jumble_range(paper, bank):
    """(first, last) overall question numbers of the typed jumbles."""
    n, hit = 0, []
    for key, _h, _n, _m in SECTION_ORDER:
        for qid in [q for s in paper["sections"] if s["key"] == key for q in s["questionIds"]]:
            n += 1
            if bank[qid].get("topic") == "Para Jumble":
                hit.append(n)
    return (min(hit), max(hit)) if hit else None


def build_paper(paper, bank, label):
    last_passage = {}
    body = []
    n = 0
    di = caselet_range(paper, bank)
    jb = jumble_range(paper, bank)
    for key, heading, note, marking in SECTION_ORDER:
        ids = [qid for s in paper["sections"] if s["key"] == key for qid in s["questionIds"]]
        if not ids:
            continue
        body.append(f'<h2 class="sec">{esc(heading)}</h2>')
        extra = ""
        if key == "qa-mcq" and di:
            extra = f" · questions {di[0]} to {di[1]} share one caselet"
        elif key == "varc" and jb:
            extra = f" · questions {jb[0]} to {jb[1]} are typed jumbles"
        body.append(f'<p class="sec-note">{esc(note)} · {esc(marking)}{esc(extra)}</p>')
        for qid in ids:
            q = bank[qid]
            n += 1
            first = q.get("passage") and last_passage.get(key) != q["passage"]
            if first:
                last_passage[key] = q["passage"]
            body.append(question_html(q, n, show_passage_under=first))
    head = f"""
<header class="paper-head">
  <h1>{esc(paper['title'])}</h1>
  <p class="sub">{esc(paper.get('subtitle', ''))}</p>
  <div class="meta">
    <span><b>90</b> questions</span>
    <span><b>360</b> marks</span>
    <span><b>120</b> minutes</span>
    <span>Three sections, <b>40</b> minutes each, locked in order</span>
  </div>
</header>
<p class="sub" style="margin-bottom:1.2rem">Instructions. Sections run in the order printed and cannot be revisited.
Each section is 40 minutes. Multiple-choice questions carry +4 for a correct answer and −1 for a wrong one;
short-answer questions carry +4 and no negative marking. Short answers are whole numbers unless the question
says otherwise. For the typed jumbles, write the five digits of the correct order, for example 21435.</p>
"""
    foot = ('<footer class="paper-foot">Generated from the same bank the app serves, '
            f'so this paper and {label} in Orbit are the same paper. '
            'Practice material in the IPMAT Indore pattern; not an official IIM paper.</footer>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{esc(paper["title"])} — question paper</title><style>{CSS}</style></head>'
            f'<body><div class="sheet">{head}{"".join(body)}{foot}</div></body></html>')


def build_key(paper, bank, label):
    parts = []
    n = 0
    # a compact sheet first, for quick marking
    for key, heading, note, marking in SECTION_ORDER:
        ids = [qid for s in paper["sections"] if s["key"] == key for qid in s["questionIds"]]
        if not ids:
            continue
        parts.append(f'<h2 class="sec">{esc(heading)} — KEYS</h2>')
        cells = []
        for qid in ids:
            q = bank[qid]
            n += 1
            ans = q["options"][q["answer"]] if q["qtype"] == "mcq" else str(q["answerText"])
            cells.append(f"<span><b>{n}.</b> {esc(ans)}</span>")
        parts.append('<div class="grid">' + "".join(cells) + "</div>")

    # then the worked key
    parts.append('<h2 class="sec">WORKED SOLUTIONS</h2>')
    parts.append('<p class="sec-note">Every solution ends by naming the answer it defends, so a wrong '
                 'answer can be traced to the step where it went wrong.</p>')
    n = 0
    for key, heading, note, marking in SECTION_ORDER:
        ids = [qid for s in paper["sections"] if s["key"] == key for qid in s["questionIds"]]
        if not ids:
            continue
        for qid in ids:
            q = bank[qid]
            n += 1
            ans = q["options"][q["answer"]] if q["qtype"] == "mcq" else str(q["answerText"])
            badge = "MCQ" if q["qtype"] == "mcq" else "SA"
            parts.append(
                '<div class="key-row">'
                f'<div class="key-top"><span class="key-num">{n}.</span>'
                f'<span class="key-ans">{esc(ans)}</span>'
                f'<span class="pill">{esc(badge)} · {esc(q.get("difficulty", ""))}</span></div>'
                f'<div class="key-why">{esc(q["explanation"])}</div>'
                '</div>')
    head = f"""
<header class="paper-head">
  <h1>{esc(paper['title'])} — Answer Key</h1>
  <p class="sub">Quick keys by section, then a worked solution for every question.</p>
  <div class="meta"><span><b>90</b> answers</span><span><b>360</b> marks</span>
  <span>Keys recomputed by script, not hand-written</span></div>
</header>
"""
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{esc(paper["title"])} — answer key</title><style>{CSS}</style></head>'
            f'<body><div class="sheet">{head}{"".join(parts)}</div></body></html>')


def main(argv):
    raw = (ROOT / "src" / "mock-data.js").read_text(encoding="utf-8")
    data = json.loads(raw[raw.index("{"):raw.rindex("}") + 1])
    bank, papers = data["bank"], {p["id"]: p for p in data["papers"]}
    wanted = argv[1:] or list(PAPERS)
    OUT.mkdir(exist_ok=True)
    for pid in wanted:
        slug, label = PAPERS[pid]
        paper = papers.get(pid)
        if not paper:
            print(f"{pid}: not in the bank")
            continue
        qp = OUT / f"{slug}-question-paper.html"
        ak = OUT / f"{slug}-answer-key.html"
        qp.write_text(build_paper(paper, bank, label), encoding="utf-8")
        ak.write_text(build_key(paper, bank, label), encoding="utf-8")
        print(f"{qp.relative_to(ROOT)}: {qp.stat().st_size:,} bytes")
        print(f"{ak.relative_to(ROOT)}: {ak.stat().st_size:,} bytes")


if __name__ == "__main__":
    main(sys.argv)
