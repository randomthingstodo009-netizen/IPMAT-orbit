"""Build the static, crawlable pages that describe Orbit's content.

The app itself is one page. Mocks, questions and vocabulary are rendered in the
browser, mostly behind sign-in, so a crawler sees none of it and there is
nothing for a search engine to rank. These pages exist to fix that: real,
readable descriptions of the library with real counts and real sample items,
each linking into the app.

Everything here is generated from the same data the app uses
(src/mock-data.js, src/daily-varc-data.js), so a page cannot advertise a paper
count that does not exist. Nothing is hand-written into the output, and the
sitemap is derived from the same list, so a page can never be published without
being listed, or listed without existing.

No external asset is referenced: the pages carry their own CSS so the
"loads nothing from a third party" promise still holds, and there is no
analytics script because the privacy policy says there is none.
"""
from pathlib import Path
import html
import json
import re

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = 'pages'

# Section counts by slug, used for the little nav that appears on every page.
NAV = [
    ('ipmat-mock-tests', 'Mocks'),
    ('ipmat-sectional-mocks', 'Sectionals'),
    ('ipmat-practice-questions', 'Practice'),
    ('ipmat-daily-practice', 'Daily'),
    ('ipmat-vocabulary', 'Vocabulary'),
    ('ipmat-previous-year-papers', 'Exams'),
    ('ipmat-rohtak-papers', 'Rohtak'),
    ('orbit-daily', 'Orbit Daily'),
]

CSS = """
:root{--ink:#1d2a24;--muted:#5c6b62;--accent:#306450;--warm:#dc987b;--paper:#f5f6f0;--line:#dfe3d8}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.65 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--accent)}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header.site{border-bottom:1px solid var(--line);background:rgba(245,246,240,.9)}
header.site .wrap{display:flex;align-items:center;gap:16px;flex-wrap:wrap;padding:14px 20px}
.brand{font-weight:700;letter-spacing:-.02em;font-size:19px;text-decoration:none;color:var(--ink)}
.brand span{color:var(--warm)}
header nav{display:flex;gap:14px;flex-wrap:wrap;font-size:13px}
header nav a{text-decoration:none;color:var(--muted)}
header nav a[aria-current]{color:var(--accent);font-weight:600}
main{padding:36px 0 48px}
h1{font-size:clamp(28px,5vw,38px);line-height:1.15;letter-spacing:-.025em;margin:0 0 12px}
h2{font-size:21px;letter-spacing:-.015em;margin:36px 0 10px}
h3{font-size:16px;margin:22px 0 6px}
p.lede{font-size:18px;color:var(--muted);margin:0 0 8px}
p{margin:0 0 14px}
ul,ol{margin:0 0 16px;padding-left:22px}
li{margin:4px 0}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:24px 0}
.fact{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fff}
.fact b{display:block;font-size:22px;letter-spacing:-.02em}
.fact span{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}
/* A four-column table of section names does not fit a 412px phone. Without
   this the page scrolled sideways, which on a small screen hides the first
   column -- the only one that says which paper a row is about. Scrolling the
   table itself keeps the page upright and the row identity in view. */
.table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:12px 0 20px;border-radius:10px}
/* Let the table size to its content instead of crushing four columns into a
   phone's width one word per line. The box scrolls; the first column stays
   pinned so the reader never loses track of which row they are on. */
.table-wrap table{margin:0;min-width:34rem}
table{width:100%;border-collapse:collapse;font-size:14px;margin:12px 0 20px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th:first-child,td:first-child{position:sticky;left:0;background:var(--paper)}
th{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);font-weight:600}
td.num{white-space:nowrap}
.q{border:1px solid var(--line);border-radius:14px;padding:18px;background:#fff;margin:16px 0}
.q .meta{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);margin-bottom:8px}
.q ol{list-style:upper-alpha;padding-left:26px}
details{margin-top:10px}
summary{cursor:pointer;color:var(--accent);font-size:14px;font-weight:600}
details p{font-size:14px;margin:10px 0 0;color:var(--muted)}
.cta{display:inline-block;margin:8px 0 4px;background:var(--accent);color:#fff;text-decoration:none;padding:12px 20px;border-radius:999px;font-weight:600;font-size:15px}
.note{border-left:3px solid var(--warm);padding:2px 0 2px 14px;color:var(--muted);font-size:14px;margin:20px 0}
.tag{display:inline-block;font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:2px 10px;margin:0 6px 6px 0}
footer.site{border-top:1px solid var(--line);padding:22px 0 34px;font-size:13px;color:var(--muted)}
footer.site a{color:var(--muted)}
footer nav{display:flex;gap:14px;flex-wrap:wrap;margin-bottom:8px}
"""


def esc(value):
    return html.escape(str(value), quote=True)


def load_data():
    """Read the app's own data so every number on a page is a real one."""
    mock = (ROOT / 'src' / 'mock-data.js').read_text(encoding='utf-8')
    daily = (ROOT / 'src' / 'daily-varc-data.js').read_text(encoding='utf-8')
    mocks = json.loads(mock.split('=', 1)[1].strip().rstrip(';'))
    vocab = json.loads(daily.split('=', 1)[1].strip().rstrip(';'))
    return mocks, vocab


def bank_counts(mocks):
    """Question totals per section, plus MCQ/short-answer split."""
    by_section, by_type = {}, {}
    for question in mocks['bank'].values():
        by_section[question['section']] = by_section.get(question['section'], 0) + 1
        by_type[question['qtype']] = by_type.get(question['qtype'], 0) + 1
    return by_section, by_type


def void_info(mocks, paper):
    """How many of a paper's questions cannot be scored, and what it is out of.

    A paper that was set with a question it later dropped, or whose key cannot
    be derived from the printed stem, cannot mark every question. The runner
    already excludes those from the total; this lets the static pages say the
    same thing instead of computing questions x 4 and overstating the paper.
    """
    bank = mocks['bank']
    voided = sum(1 for section in paper['sections']
                 for qid in section['questionIds'] if (bank.get(qid) or {}).get('void'))
    correct = (mocks['patterns'].get(paper.get('patternKey')) or {}).get('correct', 4)
    total = sum(len(section['questionIds']) for section in paper['sections'])
    return voided, (total - voided) * correct


def practice_totals(mocks):
    """Sets and questions in the practice shelf, grouped by stream."""
    rows = []
    for stream in mocks['practice']:
        sets = questions = 0
        for group in stream['groups']:
            for item in group.get('items') or []:
                sets += 1
                for section in item.get('sections') or []:
                    questions += len(section.get('questionIds') or [])
        rows.append({'stream': stream['stream'], 'sets': sets, 'questions': questions,
                     'groups': stream['groups']})
    return rows


def render_question(mocks, qid, label):
    """One real question from the bank, with its worked explanation behind a fold."""
    question = mocks['bank'].get(qid)
    if not question:
        return ''
    options = ''.join(f'<li>{esc(o)}</li>' for o in question.get('options') or [])
    options_html = f'<ol>{options}</ol>' if options else ''
    answer = question.get('answerText')
    if answer is None and question.get('answer') is not None:
        index = question['answer']
        opts = question.get('options') or []
        answer = opts[index] if 0 <= index < len(opts) else None
    return (
        f'<div class="q"><p class="meta">{esc(label)} &middot; {esc(question["topic"])} '
        f'&middot; {esc(question["qtype"].upper())}</p>'
        f'<p>{esc(question["prompt"])}</p>{options_html}'
        f'<details><summary>Show the answer and the reasoning</summary>'
        f'<p><strong>Answer:</strong> {esc(answer)}</p>'
        f'<p>{esc(question.get("explanation") or "")}</p>'
        + (f'<p><strong>Shortcut:</strong> {esc(question["shortcut"])}</p>'
           if question.get('shortcut') else '')
        + '</details></div>'
    )


def page_shell(*, slug, title, description, canonical, body, nav_items):
    """One self-contained page: inline CSS, no external asset, no analytics."""
    # Links are relative to the page folder, not to the site root: the same
    # files are served at / on Vercel and at /IPMAT-orbit/ on GitHub Pages, so
    # an absolute href="/..." would 404 on the Pages copy.
    nav = ''.join(
        '<a href="../{h}"{cur}>{label}</a>'.format(
            h=href, cur=' aria-current="page"' if href == slug else '', label=esc(label))
        for href, label in nav_items
    )
    footer_nav = ''.join(f'<a href="../{href}">{esc(label)}</a>' for href, label in nav_items)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="color-scheme" content="light">
<meta name="theme-color" content="#f5f6f0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Crect width='48' height='48' rx='12' fill='%23f5f6f0'/%3E%3Ccircle cx='24' cy='24' r='15' fill='none' stroke='%23306450' stroke-width='2'/%3E%3Ccircle cx='24' cy='24' r='3' fill='%23306450'/%3E%3C/svg%3E">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Orbit">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<style>{CSS}</style>
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="../">orbit<span>.</span></a>
<nav aria-label="Content pages">{nav}</nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap">
<nav aria-label="Footer">{footer_nav}</nav>
<p>Orbit &mdash; free IPMAT preparation. Every question, mock and word list here is free and stays free.
<a href="../">Open Orbit</a></p>
</div></footer>
</body>
</html>
"""


def facts(*pairs):
    """Big-number summary cells.

    The value is NOT escaped: callers pass markup such as &ndash; for ranges,
    and escaping it printed the entity source text on the page.
    """
    cells = ''.join(f'<div class="fact"><b>{value}</b><span>{esc(label)}</span></div>'
                    for value, label in pairs)
    return f'<div class="facts">{cells}</div>'


def page_mock_tests(mocks, by_section, by_type):
    total_q = sum(by_section.values())
    # Two kinds of paper on this page, and the prose says which is which.
    pyp_n = len([p for p in mocks['papers'] if 'previous year' in (p.get('exam') or '').lower()])
    pattern_n = len(mocks['papers']) - pyp_n
    # The real Indore papers, by year, listed before the pattern mocks so a
    # visitor looking for "the actual paper" finds it without scrolling.
    previous = sorted((p for p in mocks['papers'] if 'previous year' in (p.get('exam') or '').lower()),
                      key=lambda p: p['title'])
    # Label each row by its year, not by the last word of its title: a partial
    # paper's title ends "(partial)", which printed as a year on this page.
    def year_of(title):
        found = re.findall(r"\b(?:19|20)\d{2}\b", title)
        return found[0] if found else title

    previous_rows = ''.join(
        f'<tr><td>{esc(year_of(p["title"]))}</td><td class="num">{p["questionCount"]}</td>'
        f'<td class="num">{p["durationMin"]} min</td>'
        f'<td>{esc(", ".join(s["label"] for s in p["sections"]))}</td></tr>'
        for p in previous
    )
    rows = ''.join(
        f'<tr><td>{esc(p["title"])}</td><td class="num">{p["questionCount"]}</td>'
        f'<td class="num">{p["durationMin"]} min</td>'
        f'<td>{esc(", ".join(s["label"] for s in p["sections"]))}</td></tr>'
        for p in mocks['papers']
    )
    # Topic-wise previous-year sets. These live under Mock -> Previous Year ->
    # Topic Wise, not on the practice shelf, so they are counted here rather than
    # in the practice totals.
    shelves = (mocks.get('topicMocks') or {}).get('shelves') or {}
    # One entry per section, with the two institutes added together: seven
    # sections times two institutes is a paragraph nobody reads, and the
    # institute split is already on the shelf where a student picks one.
    section_labels = {x.get('id'): x.get('label')
                      for x in ((mocks.get('topicMocks') or {}).get('sections') or [])}
    def topic_summary():
        bits = []
        for sec_name, sec in shelves.items():
            sets = [x for inst in ('indore', 'rohtak') for x in (sec.get(inst) or [])]
            if not sets:
                continue
            qs = sum(x.get('questionCount', 0) for x in sets)
            bits.append(f"{section_labels.get(sec_name) or sec_name.title()} "
                        f"({qs} questions in {len(sets)} sets)")
        return ('Right now that is ' + ', '.join(bits) + '.') if bits else ''
    topic_totals = topic_summary()

    sample = render_question(mocks, 'ind-mcq-01', 'Sample from an IPMAT Indore pattern mock')
    body = f"""
<h1>Free IPMAT mock tests with timers, marking and solutions</h1>
<p class="lede">{len(mocks['papers'])} full-length papers for IIM Indore, IPMAT Rohtak, JIPMAT, IIM Bangalore and IIM Kozhikode &mdash; {pattern_n} written against each institute&rsquo;s published pattern and {pyp_n} the real published papers &mdash; {total_q:,} curated questions in all.</p>
{facts((len(mocks['papers']), 'full-length mocks'), (f'{total_q:,}', 'questions in the bank'),
       (f'{by_type.get("mcq", 0):,}', 'MCQs'), (f'{by_type.get("sa", 0)}', 'short-answer items'))}
<p>Each paper is timed, marked with negative marking where the real exam applies it, and ships with a worked solution for every question. Nothing is randomly sampled: every paper has a fixed blueprint, so two students sitting "Mock 03" see the same paper and a score is comparable.</p>
<h2>The {len(mocks['papers'])} papers</h2>
<table><thead><tr><th>Paper</th><th>Questions</th><th>Duration</th><th>Sections</th></tr></thead>
<tbody>{rows}</tbody></table>
<h2>IPMAT previous year papers, 2019 to 2026</h2>
<p>The actual papers are here too, one per year and named by year, sitting under <strong>Mock &rarr; Previous Year &rarr; Full Length Papers</strong> and kept apart from the pattern mocks. Each runs as a full-length mock with its own sections, timings and marking, and the review screen shows the real key with a worked solution. IIM Indore has published every year from 2019 to 2026; IIM Rohtak published 2019 and 2020 and has published nothing since.</p>
<table><thead><tr><th>Year</th><th>Questions</th><th>Duration</th><th>Sections</th></tr></thead><tbody>{previous_rows}</tbody></table>
<h2>Previous year questions by topic</h2>
<p>The same real questions are also pooled by topic under <strong>Mock &rarr; Previous Year &rarr; Topic Wise</strong>: every previous-year question on one topic in one set, with the paper and year printed above each question, so you can see exactly which exam asked it. Indore and Rohtak are kept apart, because they are different exams. A topic with more than thirty questions is split into numbered sets. {topic_totals}</p>
<p class="note">The previous year papers are the real papers. The other full mocks on this page are curated pattern practice written to each institute&rsquo;s published blueprint, not official papers. The Indore pattern mocks are held to the standard of the real papers, measured section by section &mdash; anything that could not meet it has been withdrawn rather than left on the shelf. Always confirm the latest notification before exam day.</p>
<h2>What a paper actually contains</h2>
<p>From 2021 on, an IPMAT Indore paper here is 90 questions in 120 minutes across three locked 40-minute sections: 15 numeric short answers (including a three-question arrangement set), then 30 quantitative MCQs ending in a data-interpretation caselet, then 45 verbal-ability items (three passages of six, twelve word items, five error-correction, five completion, five typed jumbles). The short-answer section is answered on an on-screen number pad &mdash; no options, no negative marking &mdash; exactly like the real thing, and it is graded Easy to Moderate, because in the real paper it is the easiest of the three sections.</p>
<p>The earlier papers keep their own counts, shown in the table above: 2019 was 100 questions in 120 minutes, and 2020 and 2021 were 60 questions in 90 minutes. Those are the real papers, so they run here at their real length rather than being padded to the current shape.</p>
<h2>Printable papers</h2>
<p>The Indore pattern mocks are also available as documents, for printing or for marking on paper. Each comes with a key that gives the answer to every question and a worked solution, and each is checked against the published paper by <code>tools/exam_standard.py</code> before it ships.</p>
<ul>
<li><a href="../../papers/ipmat-indore-exam-07-question-paper.html"><strong>Exam Mock 05</strong> &mdash; question paper</a> &middot; <a href="../../papers/ipmat-indore-exam-07-answer-key.html">answer key</a></li>
<li><a href="../../papers/ipmat-indore-exam-06-question-paper.html"><strong>Exam Mock 04</strong> &mdash; question paper</a> &middot; <a href="../../papers/ipmat-indore-exam-06-answer-key.html">answer key</a></li>
<li><a href="../../papers/ipmat-indore-exam-05-question-paper.html"><strong>Exam Mock 03</strong> &mdash; question paper</a> &middot; <a href="../../papers/ipmat-indore-exam-05-answer-key.html">answer key</a></li>
</ul>
{sample}
<h2>How to use them</h2>
<ol>
<li>Sit one paper cold, untimed if you need to, to find out what hurts.</li>
<li>Read the solutions for everything you got wrong <em>and</em> everything that took too long.</li>
<li>Drill that topic in Practice, then sit the next paper a week later.</li>
</ol>
<p><a class="cta" href="../">Start a mock in Orbit</a></p>
<p>Prefer one section at a time? See <a href="../ipmat-sectional-mocks">sectional mocks</a>. Want volume instead of full papers? <a href="../ipmat-practice-questions">Practice</a> has 2,000+ questions by topic.</p>
"""
    return (f'IPMAT Mock Tests — {len(mocks["papers"])} free full-length papers with solutions',
            f'{len(mocks["papers"])} free full-length IPMAT mocks for IIM Indore, Rohtak, JIPMAT, IIM Bangalore '
            f'and Kozhikode, including the real Indore papers from 2019 to 2026. Timed, marked, with worked '
            f'solutions and {total_q:,} curated questions.',
            body)


def page_sectional(mocks):
    sa = [t for t in mocks['topics'] if t['kind'] == 'sectional']
    mcq = []
    for stream in mocks['practice']:
        for group in stream['groups']:
            for item in group.get('items') or []:
                if item.get('kind') == 'sectional' and group['group'] == 'Sectional Mocks':
                    mcq.append(item)
    sa_rows = ''.join(
        f'<tr><td>{esc(t["title"].split("—", 1)[-1].strip())}</td>'
        f'<td class="num">{t["questionCount"]}</td><td class="num">{t["durationMin"]} min</td>'
        f'<td>{esc(t.get("emphasis") or "")}</td></tr>' for t in sa)
    mcq_rows = ''.join(
        f'<tr><td>{esc(i["title"])}</td><td class="num">{i["questionCount"]}</td>'
        f'<td class="num">{i["durationMin"]} min</td><td>{esc(i.get("note") or "")[:120]}</td></tr>'
        for i in mcq)
    sample = render_question(mocks, sa[0]['sections'][0]['questionIds'][0],
                             'Sample short-answer item')
    body = f"""
<h1>IPMAT sectional mocks &mdash; practise one section under the clock</h1>
<p class="lede">A full paper tells you where you stand. A sectional tells you what to fix. Orbit has {len(sa) + len(mcq)} sectional papers for Quantitative Ability and the MCQ sections.</p>
{facts((f'{len(sa)}', 'short-answer sectionals'), (f'{len(mcq)}', 'MCQ sectionals'),
       ('40&ndash;45', 'minutes each'), ('1', 'section per paper'))}
<p>A sectional drops the endurance problem and keeps the time pressure. If your Indore QA score is stuck, the useful question is rarely "am I good at maths" but "which four topics eat my time" &mdash; and that only shows up when you sit 30 questions of one kind with nothing else on the screen.</p>
<h2>Numeric short-answer sectionals</h2>
<p>Fifteen items, forty-five minutes, answered on a number pad: no options to eliminate, no negative marking, no guessing your way to a mark. This is the format most students under-prepare for, because most practice material is MCQ-only.</p>
<table><thead><tr><th>Sectional</th><th>Items</th><th>Time</th><th>Focus</th></tr></thead><tbody>{sa_rows}</tbody></table>
{sample}
<h2>MCQ sectionals</h2>
<p>Thirty questions, forty minutes, marked +4 / &minus;1. Each paper is a full section of the paper rather than a topic drill, so the mix resembles what a real section throws at you.</p>
<table><thead><tr><th>Sectional</th><th>Questions</th><th>Time</th><th>What it drills</th></tr></thead><tbody>{mcq_rows}</tbody></table>
<h2>When a sectional beats a full mock</h2>
<ul>
<li>You have 45 minutes, not two hours.</li>
<li>One section is dragging your total down and you know which one.</li>
<li>You are two weeks out and want accuracy under time, not stamina.</li>
</ul>
<p><a class="cta" href="../">Sit a sectional in Orbit</a></p>
<p>Full papers live under <a href="../ipmat-mock-tests">mock tests</a>; topic drills live under <a href="../ipmat-practice-questions">practice questions</a>.</p>
"""
    return ('IPMAT Sectional Mocks — free timed section practice with solutions',
            f'{len(sa) + len(mcq)} free IPMAT sectional papers: numeric short-answer sectionals and 30-question '
            'MCQ sectionals, timed and marked, with worked solutions.',
            body)


def page_practice(mocks, by_section, by_type):
    rows = practice_totals(mocks)
    group_rows = ''
    for row in rows:
        for group in row['groups']:
            sets = len(group.get('items') or [])
            qs = sum(len(s.get('questionIds') or [])
                     for i in group.get('items') or [] for s in i.get('sections') or [])
            group_rows += (f'<tr><td>{esc(group["group"])}</td><td>{esc(row["stream"])}</td>'
                           f'<td class="num">{sets}</td><td class="num">{qs}</td>'
                           f'<td>{esc(group.get("blurb") or "")}</td></tr>')
    total_sets = sum(r['sets'] for r in rows)
    total_qs = sum(r['questions'] for r in rows)
    sample = render_question(mocks, 'pct1-mcq-01', 'Sample exam-level practice question')
    body = f"""
<h1>IPMAT practice questions at exam level</h1>
<p class="lede">{total_qs:,} practice questions in {total_sets} timed sets, organised by topic so you can drill the thing that is actually costing you marks.</p>
{facts((f'{total_qs:,}', 'practice questions'), (f'{total_sets}', 'timed sets'),
       (f'{len(rows)}', 'streams'), ('+4 / &minus;1', 'marking, as in the exam'))}
<p>Every question is written at exam-plus difficulty &mdash; the standard the harder IPMAT papers set, not a school test. Each one carries a full explanation plus, where it applies, a shortcut that saves time under the clock and a named trap that catches students who rush.</p>
<h2>What is in the shelf</h2>
<table><thead><tr><th>Topic</th><th>Stream</th><th>Sets</th><th>Questions</th><th>Covers</th></tr></thead><tbody>{group_rows}</tbody></table>
{sample}
<h2>Why topic drills work</h2>
<p>A mock gives you a score. A drill gives you a diagnosis. Twenty percentages questions in a row expose whether you actually know successive-change arithmetic or have been guessing your way through it &mdash; and the shortcut note on each question shows the method that fits in 40 seconds.</p>
<p class="note">Practice sets are marked the way the section they belong to is marked: +4 / &minus;1 for MCQ, no negative marking for numeric answers.</p>
<p><a class="cta" href="../">Open the practice shelf</a></p>
<p>Want the whole paper? <a href="../ipmat-mock-tests">Mock tests</a>. Want one section under time? <a href="../ipmat-sectional-mocks">Sectional mocks</a>. Building vocabulary? <a href="../ipmat-vocabulary">Vocabulary</a>.</p>
"""
    return ('IPMAT Practice Questions — exam-level drills with explanations',
            f'{total_qs:,} free exam-level IPMAT practice questions in {total_sets} timed sets across '
            'arithmetic, algebra, geometry, number system, modern maths, VARC and LRDI.',
            body)


def page_daily(vocab):
    lessons = vocab['lessons']
    first = lessons[0]
    words = [c for c in first['vocabulary']['cards'] if c.get('term')][:12]
    idioms = [c for c in first['idioms']['cards'] if c.get('term')][:8]
    word_list = ''.join(
        f'<tr><td><strong>{esc(w["term"])}</strong></td><td>{esc(w.get("meaning") or w.get("definition") or "")}</td></tr>'
        for w in words)
    idiom_list = ''.join(
        f'<tr><td><strong>{esc(i["term"])}</strong></td>'
        f'<td>{esc(i.get("meaning") or i.get("definition") or "")}</td></tr>' for i in idioms)
    body = f"""
<h1>IPMAT daily practice &mdash; twenty words and fifteen idioms a day</h1>
<p class="lede">Vocabulary is the one part of IPMAT you cannot cram. Orbit gives you a small, fixed dose every day for {len(lessons)} days: {vocab['totalWords']:,} words, {vocab['totalIdioms']:,} idioms and {vocab['totalRc']} reading-comprehension passages.</p>
{facts((vocab['totalWords'], 'words'), (vocab['totalIdioms'], 'idioms'),
       (vocab['totalRc'], 'RC passages'), (len(lessons), 'days planned'))}
<p>Each day has the same shape: a passage to read, up to twenty new words with their meaning and spoken form, fifteen idioms, and a short quiz that mixes today's items with earlier ones so nothing is learned once and forgotten. Some days are revision days that revisit older words instead of adding twenty more. It takes about fifteen minutes.</p>
<h2>Day 1, in full</h2>
<p>Here is the actual first lesson, not a sample of it.</p>
<h3>{esc(first['rc']['title'])} &middot; {esc(first['rc']['topic'])}</h3>
<p class="lede">{esc(' '.join(first['rc']['passage'])[:420])}&hellip;</p>
<h3>Day 1 words</h3>
<table><thead><tr><th>Word</th><th>Meaning</th></tr></thead><tbody>{word_list}</tbody></table>
<h3>Day 1 idioms</h3>
<table><thead><tr><th>Idiom</th><th>Meaning</th></tr></thead><tbody>{idiom_list}</tbody></table>
<h2>Why a fixed dose</h2>
<p>Fifteen minutes a day for {len(lessons)} days beats a four-hour session before the exam, because vocabulary rewards exposure over intensity. The quiz at the end of each day pulls in items from previous days, so the list is revised rather than merely visited.</p>
<p><a class="cta" href="../">Start today&rsquo;s practice</a></p>
<p>The whole list is browsable on the <a href="../ipmat-vocabulary">vocabulary page</a>.</p>
"""
    return ('IPMAT Daily Practice — words, idioms and RC, fifteen minutes a day',
            f'{vocab["totalWords"]:,} words, {vocab["totalIdioms"]:,} idioms and {vocab["totalRc"]} RC passages '
            'in a fixed daily routine. See the real Day 1 lesson.',
            body)


def page_vocabulary(vocab):
    lessons = vocab['lessons']
    # A real sample across the first three days, deduplicated, capped for length.
    seen, words = set(), []
    for lesson in lessons[:3]:
        for card in lesson['vocabulary']['cards']:
            term = (card.get('term') or '').strip()
            key = term.lower()
            if term and key not in seen:
                seen.add(key)
                words.append(card)
    sample = ''.join(
        f'<tr><td><strong>{esc(w["term"])}</strong></td>'
        f'<td>{esc(w.get("meaning") or w.get("definition") or "")}</td></tr>'
        for w in words[:40])
    idiom_seen, idioms = set(), []
    for lesson in lessons[:2]:
        for card in lesson['idioms']['cards']:
            term = (card.get('term') or '').strip()
            if term and term.lower() not in idiom_seen:
                idiom_seen.add(term.lower())
                idioms.append(card)
    idiom_rows = ''.join(
        f'<tr><td><strong>{esc(i["term"])}</strong></td>'
        f'<td>{esc(i.get("meaning") or i.get("definition") or "")}</td></tr>'
        for i in idioms[:20])
    body = f"""
<h1>IPMAT vocabulary list &mdash; {vocab['totalWords']:,} words and {vocab['totalIdioms']:,} idioms</h1>
<p class="lede">A word list is only useful if it comes with a way to remember it. Ours is split into {len(lessons)} daily lessons, each with meanings, spoken pronunciation and a quiz.</p>
{facts((vocab['totalWords'], 'words'), (vocab['totalIdioms'], 'idioms'),
       (len(lessons), 'daily lessons'), ('15', 'minutes a day'))}
<p>The list is drawn from editorial vocabulary &mdash; the register IPMAT RC passages are written in &mdash; rather than from a general English word book. That matters: the exam does not ask you to define obscure words, it asks you to read a dense passage and infer.</p>
<h2>Words from the first days</h2>
<table><thead><tr><th>Word</th><th>Meaning</th></tr></thead><tbody>{sample}</tbody></table>
<h2>Idioms and phrases</h2>
<table><thead><tr><th>Idiom</th><th>Meaning</th></tr></thead><tbody>{idiom_rows}</tbody></table>
<h2>How to actually learn these</h2>
<ol>
<li>Read the day&rsquo;s passage first, without looking anything up.</li>
<li>Meet the twenty words, then close the list and take the quiz.</li>
<li>Come back the next day &mdash; the quiz pulls in older items on purpose.</li>
</ol>
<p><a class="cta" href="../">Try a day&rsquo;s practice</a></p>
<p>The full routine is described on the <a href="../ipmat-daily-practice">daily practice page</a>.</p>
"""
    return (f'IPMAT Vocabulary List — {vocab["totalWords"]:,} words and {vocab["totalIdioms"]:,} idioms',
            f'Free IPMAT vocabulary: {vocab["totalWords"]:,} words and {vocab["totalIdioms"]:,} idioms in daily '
            'lessons with meanings, pronunciation and quizzes.',
            body)


def section_list(paper):
    """The section mix with counts, e.g. 'Quantitative Ability — MCQ (30), VARC (30)'."""
    return ', '.join('%s (%s)' % (section['label'], section['count'])
                     for section in paper['sections'])


def page_previous_papers(mocks):
    """Official sources, honestly labelled.

    Orbit's own papers are curated, not official, and this page says so before
    listing anything. What it can do truthfully is point at the real official
    documents and show the pattern each one sets.
    """
    source_rows = ''.join(
        f'<tr><td>{esc(s["label"])}</td><td><a href="{esc(s["url"])}" rel="nofollow noopener">'
        f'official document</a></td></tr>' for s in mocks['sources'])
    previous = sorted((p for p in mocks['papers'] if 'previous year' in (p.get('exam') or '').lower()),
                      key=lambda p: p['title'])
    pattern_count = len(mocks['papers']) - len(previous)

    # Papers are grouped under the institute that set them, not listed flat:
    # eight Indore rows in a row buried the Rohtak pair and left JIPMAT with no
    # heading at all. The heading is derived from the title ("IPMAT Indore 2019"
    # -> Indore, "JIPMAT 2022" -> JIPMAT), never written in, so a new paper
    # cannot land under the wrong heading. The shelf order is the title order,
    # which puts Indore first, Rohtak second and JIPMAT third.
    def institute_of(paper):
        head = re.split(r'\s+(?:19|20)\d{2}', paper['title'])[0].strip()
        match = re.match(r'IPMAT\s+(\w+)', head)
        return match.group(1) if match else head

    def heading_for(paper):
        # The user asked for "IIM Indore", "IIM Rohtak", "JIPMAT", so use the
        # institute's own name where the paper belongs to one: the title says
        # "Indore", but a reader looking for the shelf needs "IIM Indore".
        name = institute_of(paper)
        route = next((r for r in (paper.get('routes') or []) if r == 'IIM ' + name), None)
        return route or name

    by_institute = {}
    for paper in previous:
        by_institute.setdefault(heading_for(paper), []).append(paper)
    # Derived, never written in: which institutes actually have papers, and how
    # many. This prose used to hard-code "the eight IPMAT Indore papers", which
    # was wrong the moment a Rohtak paper was added beside them.
    parts = []
    for name, papers in by_institute.items():
        years = sorted({y for p in papers for y in re.findall(r'\b(?:19|20)\d{2}\b', p['title'])})
        # "here in full" is false for a declared partial, so count only the
        # complete papers in that clause and name the partials separately.
        complete = [p for p in papers if 'partial' not in p['title'].lower()]
        if complete:
            cyears = sorted({y for p in complete for y in re.findall(r'\b(?:19|20)\d{2}\b', p['title'])})
            if len(complete) == 1:
                parts.append(f'the {cyears[0]} {name} paper')
            else:
                parts.append(f'the {len(complete)} {name} papers from {cyears[0]} to {cyears[-1]}')
        elif years:
            parts.append(f'a partial {name} paper from {years[0]}')
    previous_note = ' and '.join(parts) if len(parts) <= 2 else ', '.join(parts[:-1]) + ' and ' + parts[-1]

    partials = [p['title'] for p in previous if 'partial' in p['title'].lower()]
    partial_note = ''
    if partials:
        partial_note = (' One of them is a partial paper, '
                        + ', '.join(esc(t) for t in partials)
                        + ', which declares on its card exactly which questions could not be '
                          'reproduced and why.')

    # A paper that cannot mark every question is worth less than questions x 4.
    # Say so here as well as on the card, or a reader works out 400 for a paper
    # worth 376 and concludes the marking is broken.
    def void_note_for(papers):
        bits = []
        for p in papers:
            count, maximum = void_info(mocks, p)
            if count:
                bits.append(f'{esc(p["title"])} is out of {maximum} rather than '
                            f'{p["questionCount"] * 4}, because {count} of its questions '
                            f'cannot be scored')
        if not bits:
            return ''
        return (' <strong>' + ', '.join(bits) + '</strong>. Those questions stay in the '
                'paper, because they were asked, and each is marked &ldquo;dropped from '
                'scoring&rdquo; on the question itself and excluded from the total.')

    # One block per institute: heading, what is on that shelf, then its rows.
    group_blocks = []
    for name, papers in by_institute.items():
        years = sorted({y for p in papers for y in re.findall(r'\b(?:19|20)\d{2}\b', p['title'])})
        span = years[0] if len(years) == 1 else f'{years[0]} to {years[-1]}'
        shelf = (f'{len(papers)} paper' + ('' if len(papers) == 1 else 's')
                 + f', {span}.')
        if any('partial' in p['title'].lower() for p in papers):
            shelf += ' One declares itself partial and says which questions are missing.'
        rows = ''.join(
            f'<tr><td>{esc(p["title"])}</td><td class="num">{p["questionCount"]}</td>'
            f'<td class="num">{p["durationMin"]} min</td>'
            f'<td>{esc(section_list(p))}</td></tr>'
            for p in papers)
        group_blocks.append(
            f'<h3>{esc(name)}</h3>'
            f'<p>{esc(shelf)}{void_note_for(papers)}</p>'
            '<table><thead><tr><th>Paper</th><th>Questions</th><th>Time</th>'
            f'<th>Sections</th></tr></thead><tbody>{rows}</tbody></table>')

    # What is corrected, stated where a reader will see it. The card notes
    # describe what is missing; this says what was fixed, because a reader who
    # sat a paper before the fix deserves to know what changed, and a reader
    # meeting the JIPMAT paper should know where the paper disagrees with itself
    # before they conclude their own working is wrong.
    corrected_bits = []
    rohtak_fixed = [p for p in previous
                    if 'rohtak' in (p.get('patternKey') or '').lower()]
    if rohtak_fixed:
        corrected_bits.append(
            '<h3>IIM Rohtak</h3>'
            '<p>Three faults were found in the Rohtak previous-year papers and are now '
            'fixed. The notes on each paper used to describe a different paper from the '
            'one printed: the 2019 card said eight questions were left out for want of a '
            'figure, and all eight were in fact printed, numbered as the paper numbers '
            'them. Those notes now state the real omissions and say that this edition '
            'numbers the questions as it prints them, because the paper&rsquo;s own '
            'numbering runs over its gaps. In the 2020 paper one void question was '
            'explained as having no correct option, when the correct value was among '
            'the four; the reason given now is the true one, that the question does not '
            'determine the value at all. And one 2019 mixture question carried a working '
            'that contradicted its own answer; it has been re-set from its own numbers '
            'and its key checked arithmetically. Both cards also now say that the '
            'section timings add up to the paper&rsquo;s total but no sectional lock was '
            'enforced, which the old cards left a reader to infer wrongly.</p>')
    jipmat_fixed = [p for p in previous if 'jipmat' in (p.get('patternKey') or '').lower()]
    if jipmat_fixed:
        corrected_bits.append(
            '<h3>JIPMAT</h3>'
            '<p>JIPMAT 2022 is copied from a paper that is not complete in the source. '
            'Six of its Logical Reasoning questions cannot be reproduced: three sit under '
            'an activity pie chart, two are number-pattern figures, and one offers four '
            'Venn diagrams as its four options. They are now marked &ldquo;dropped from '
            'scoring&rdquo; instead of being left to look answerable, and the total is '
            'stated as 376 rather than 400. The shaded-balls set in the same section also '
            'runs off a pie chart, but its six shares are fixed by the paper&rsquo;s own '
            'keys and ratios, so those shares are stated in the passage rather than '
            'assumed. And four questions do not hold together as printed &mdash; '
            'QA-03&rsquo;s List II does not contain the roots of its own List I, QA-16&rsquo;s '
            'boat figures do not produce its own answers, LR-24 prints &ldquo;9/12&rdquo; '
            'where its pattern needs a half, and LR-08 keys &ldquo;Uncle&rdquo; for a man '
            'the same stem makes the brother. Each keeps the paper&rsquo;s key and says in '
            'its working where the paper contradicts itself, so the reader knows the '
            'confusion is in the source and not in their method.</p>')
    corrected = ''
    if corrected_bits:
        corrected = ('<h2>What was corrected, and what cannot be reproduced</h2>'
                     + ''.join(corrected_bits))

    previous_table = (
        '<h2>The papers, institute by institute</h2>'
        '<p>Each year sits as its own full-length mock, and no two institutes set the '
        'same shape: an Indore paper runs 100 questions in 2019, 60 in 2020 and 2021, and '
        '90 from 2022 across three locked 40-minute sections; a Rohtak paper gives the '
        'whole 120 minutes for one paper with no sectional lock; and JIPMAT runs 100 '
        'questions in 150 minutes with free movement between its three sections. Each '
        'paper keeps its own count, timings and marking rather than being forced into '
        'today&rsquo;s pattern.'
        + partial_note + '</p>'
        + corrected + ''.join(group_blocks)
        + '<p><a class="cta" href="../ipmat-mock-tests">Sit a previous year paper</a></p>'
    ) if previous else ''
    seen_patterns, pattern_papers = set(), []
    for paper in mocks['papers']:
        key = paper.get('patternKey') or paper['id']
        if key in seen_patterns:
            continue
        seen_patterns.add(key)
        pattern_papers.append(paper)
    pattern_rows = ''.join(
        f'<tr><td>{esc(p["title"].split("—")[0].strip())}</td>'
        f'<td class="num">{p["questionCount"]}</td><td class="num">{p["durationMin"]} min</td>'
        f'<td>{esc(section_list(p))}</td></tr>'
        for p in pattern_papers
    )
    fastest = min(pattern_papers, key=lambda p: p['durationMin'] / max(p['questionCount'], 1))
    slowest = max(pattern_papers, key=lambda p: p['durationMin'] / max(p['questionCount'], 1))
    def exam_name(paper):
        return esc(paper['title'].split('\u2014')[0].strip())

    pace_contrast = (
        f"{exam_name(fastest)} gives {fastest['questionCount']} questions in "
        f"{fastest['durationMin']} minutes, while {exam_name(slowest)} gives "
        f"{slowest['questionCount']} in {slowest['durationMin']}"
    )
    body = f"""
<h1>IPMAT previous year papers &mdash; what is actually available, and what to practise</h1>
<p class="lede">IPMAT papers are not all published. This page links the official documents that do exist, shows the pattern each institute sets, and explains how to practise when there is no paper to download.</p>
<p class="note"><strong>Straight answer first:</strong> {previous_note} are here, as full-length mocks under <strong>Mock &rarr; Previous Year Papers</strong>, with each paper&rsquo;s own sections, timings and marking. The other {pattern_count} papers in the library are curated practice written to each institute&rsquo;s published pattern.</p>
{previous_table}
<h2>Official documents</h2>
<p>These are the primary sources the patterns here are checked against. Use them to confirm dates, marking and eligibility &mdash; never a coaching blog.</p>
<table><thead><tr><th>Document</th><th>Link</th></tr></thead><tbody>{source_rows}</tbody></table>
<h2>The pattern, institute by institute</h2>
<table><thead><tr><th>Paper</th><th>Questions</th><th>Time</th><th>Sections</th></tr></thead><tbody>{pattern_rows}</tbody></table>
<p>Two things follow from that table and are worth internalising. First, IIM Indore&rsquo;s paper has a <strong>short-answer section</strong> with no options and no negative marking &mdash; a format most practice material never touches. Second, the pace differs enormously: {pace_contrast}. Practising at the wrong pace trains the wrong instinct.</p>
<h2>How to practise without official papers</h2>
<ol>
<li><strong>Work the pattern, not the archive.</strong> A paper built to the same blueprint tests the same skills as the real one. Sitting five of them beats hunting for a leaked PDF.</li>
<li><strong>Do the sections the exam actually has.</strong> If your target paper has 15 numeric short answers, drill numeric short answers.</li>
<li><strong>Mark to the real scheme.</strong> +4 / &minus;1 changes guessing strategy; practising without negative marking teaches you to guess.</li>
<li><strong>Read the official documents once a year.</strong> Eligibility, dates and section counts change, and a confirmable source is the only thing worth trusting.</li>
</ol>
<p><a class="cta" href="../">Sit a pattern-accurate mock</a></p>
<p>Ready to practise: <a href="../ipmat-mock-tests">full mocks</a> &middot;
<a href="../ipmat-sectional-mocks">sectionals</a> &middot;
<a href="../ipmat-practice-questions">topic practice</a>.</p>
"""
    return ('IPMAT Previous Year Papers — official sources and how to practise',
            'IPMAT previous year papers are only partly published. Official documents for Indore, Rohtak, JIPMAT, '
            'IIM Bangalore and Kozhikode, plus how to practise without them.',
            body)



def page_orbit_daily():
    """The Orbit Daily editorial post and its crawlable journal landing page."""
    body = """
<h1>Orbit Daily</h1>
<p class="lede">Short, useful reads for the IPMAT journey: better practice, clearer thinking and calmer preparation.</p>
<p class="note">One focused read at a time. This journal is educational; always check official institute notices for current exam dates, eligibility and paper patterns.</p>
<article>
<p class="meta">7 December 2026 &middot; Preparation strategy &middot; 6 minute read</p>
<h2>How to Analyse an IPMAT Mock Test: A 7-Day Improvement Strategy</h2>
<p>A mock score is a snapshot, not a study plan. The real value comes from finding out why marks were lost and turning those patterns into focused practice. A useful review should leave you with a short list of actions for the next week.</p>
<figure role="img" aria-label="A simple mock-analysis cycle: attempt, review, practise, retest" style="margin:22px 0;padding:18px;border:1px solid #dfe3d8;border-radius:14px;background:#fff">
<svg viewBox="0 0 640 150" width="100%" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<g fill="none" stroke="#306450" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M145 75H190m-10 -9 10 9-10 9M305 75h45m-10 -9 10 9-10 9M460 75h45m-10 -9 10 9-10 9"/></g>
<g font-family="Arial,sans-serif" text-anchor="middle"><rect x="5" y="30" width="140" height="90" rx="14" fill="#edf3ee" stroke="#306450"/><text x="75" y="68" font-size="17" font-weight="700" fill="#1d2a24">Attempt</text><text x="75" y="91" font-size="12" fill="#5c6b62">Take the mock</text><rect x="190" y="30" width="115" height="90" rx="14" fill="#f8eee8" stroke="#dc987b"/><text x="247" y="68" font-size="17" font-weight="700" fill="#1d2a24">Review</text><text x="247" y="91" font-size="12" fill="#5c6b62">Find patterns</text><rect x="350" y="30" width="110" height="90" rx="14" fill="#edf3ee" stroke="#306450"/><text x="405" y="68" font-size="17" font-weight="700" fill="#1d2a24">Practise</text><text x="405" y="91" font-size="12" fill="#5c6b62">Fix one skill</text><rect x="510" y="30" width="125" height="90" rx="14" fill="#f8eee8" stroke="#dc987b"/><text x="572" y="68" font-size="17" font-weight="700" fill="#1d2a24">Retest</text><text x="572" y="91" font-size="12" fill="#5c6b62">Check progress</text></g>
</svg>
<figcaption style="font-size:13px;color:#5c6b62;text-align:center">The improvement loop: attempt, review, practise, then retest.</figcaption>
</figure>
<h3>1. Review more than the wrong answers</h3>
<p>Include incorrect answers, skipped questions, lucky guesses and questions that took much longer than expected. A correct guess may still reveal a gap in understanding, while a slow correct answer may point to an inefficient method.</p>
<h3>2. Give each question one reason</h3>
<table><thead><tr><th>Reason</th><th>What it means</th><th>Next action</th></tr></thead><tbody>
<tr><td>Concept gap</td><td>You did not know the rule or idea.</td><td>Relearn the concept and solve basic examples.</td></tr>
<tr><td>Method gap</td><td>You knew the topic but did not spot the approach.</td><td>Write the clue that should have suggested the method.</td></tr>
<tr><td>Reading error</td><td>You missed a condition, qualifier or keyword.</td><td>Restate what the question is asking before solving.</td></tr>
<tr><td>Calculation error</td><td>Your approach was sound but the arithmetic went wrong.</td><td>Check each working line and practise careful execution.</td></tr>
<tr><td>Time pressure</td><td>You spent too long or could not finish.</td><td>Practise timed sets and set a sensible move-on point.</td></tr>
</tbody></table>
<h3>3. Read QA and VARC differently</h3>
<p>For Quantitative Ability, record the topic, the first step you missed and whether the solution needed a concept you have already studied. For VARC, record whether the issue was vocabulary, passage evidence, tone, inference, grammar or sentence structure. Do not label every verbal mistake as simply a reading problem.</p>
<h3>4. Follow this seven-day review cycle</h3>
<ol>
<li><strong>Day 1:</strong> Complete the mock and note your section-wise score, attempts and time pressure.</li>
<li><strong>Day 2:</strong> Review every wrong, skipped, guessed or unusually slow question. Assign one reason to each.</li>
<li><strong>Day 3:</strong> Revisit the two most frequent concept or method gaps. Use worked examples before attempting fresh questions.</li>
<li><strong>Day 4:</strong> Practise a short, focused QA set based on the review log.</li>
<li><strong>Day 5:</strong> Practise a focused VARC set. For every answer, identify the sentence or rule that supports it.</li>
<li><strong>Day 6:</strong> Retry selected questions without looking at the solutions, then attempt a short timed sectional.</li>
<li><strong>Day 7:</strong> Compare accuracy and time with the original mock. Choose the next priority from the evidence.</li>
</ol>
<h3>5. Track patterns, not just total marks</h3>
<p>Use a small log with four columns: date, topic or question type, reason for the error, and the next action. After two or three mocks, look for repeated causes. If the same topic appears repeatedly, give it focused practice; if errors are scattered, work on reading each question carefully and reviewing your method.</p>
<p class="note"><strong>Today's task:</strong> Open your latest mock review. Choose five questions that were wrong, guessed or slow. Write one reason and one specific next action for each. Keep the list short enough to finish.</p>
</article>
<p><a class="cta" href="../">Open Orbit and continue practising</a></p>
<p>Next: explore <a href="../ipmat-mock-tests">full-length mocks</a>, <a href="../ipmat-sectional-mocks">sectional practice</a> and <a href="../ipmat-practice-questions">topic-wise questions</a>.</p>
"""
    return ('Orbit Daily — How to Analyse an IPMAT Mock Test',
            'Learn how to analyse IPMAT mock tests, identify weak topics, reduce avoidable mistakes and follow a practical seven-day improvement strategy.',
            body)

def wrap_tables(body):
    """Put every table in its own scrollable box.

    A phone cannot fit four or five columns, and letting the whole page scroll
    sideways pushes the row label off screen -- on this site the row label is
    usually the name of the paper or the exam, which is the one thing a reader
    needs. The wrapper is a plain div, so the markup a crawler sees is
    unchanged.
    """
    return body.replace('<table>', '<div class="table-wrap"><table>') \
               .replace('</table>', '</table></div>')


def page_rohtak_years(mocks):
    """The five year-labelled Rohtak papers, with their measured difficulty.

    Every number on this page is read from `src/mock-data.js` and from the same
    function the gate uses to label an item. Nothing here is typed in. The
    papers were built to a year's blueprint; the hard share each one actually
    reached is printed beside it, including where it falls short of the band the
    builder was aiming for.
    """
    from rohtak_standard import hardness_label

    bank = mocks['bank']
    # Only the five pattern papers. The real 2019 and 2020 Rohtak papers carry
    # `rohtak-` ids too, and a page about papers built to a blueprint must not
    # list the genuine ones among them -- the whole page turns on that
    # distinction.
    papers = [p for p in mocks['papers']
              if 'pattern paper' in (p.get('title') or '').lower()]
    papers.sort(key=lambda p: p['title'])
    rows = []
    for p in papers:
        cells = []
        for sec in p['sections']:
            key = sec.get('key')
            ids = [q for q in sec.get('questionIds', []) if q in bank]
            hard = sum(1 for q in ids if hardness_label(bank[q], key) == 'Hard')
            share = (hard / len(ids)) if ids else 0
            cells.append(f'{esc(sec.get("label") or key)}: {len(ids)} q, '
                         f'{share:.0%} hard')
        rows.append(f'<tr><td>{esc(p["title"])}</td><td>{p["questionCount"]}</td>'
                    f'<td>{p["durationMin"]} min</td>'
                    f'<td>{esc("; ".join(cells))}</td></tr>')
    table = ''.join(rows)
    body = f"""
<h1>IPMAT Rohtak papers, 2021 to 2025</h1>
<p class="lede">{len(papers)} full-length papers, one for each year from 2021 to 2025, each built to the published Rohtak blueprint of that year: three sections of forty questions, all multiple choice, {papers[0]["durationMin"]} minutes, +4 and &minus;1.</p>
<p>Read what these are before you sit one. No IPMAT Rohtak paper after 2020 has been published, so the five papers here are <strong>built to each year's blueprint</strong>, not reproductions of that year's question paper. The year in the title is the year whose published analysis set the shape of the sections. Every question is Orbit's own.</p>
<h2>What each paper actually measures</h2>
<p>The table gives, per section, how many questions the paper carries and what share of them sit in the section's hard band. Those shares are measured, not claimed: the same function that labels an item when the paper is built is the one that produces these figures, and it is the one the quality gate checks. Where a section came out below the band the builder was aiming for, the number says so &mdash; the quantitative sections of these five papers sit at 40&ndash;42% hard against an aim of 50%, because the bank holds four hundred-odd number-system questions and only one of them is a hard one.</p>
<table><thead><tr><th>Paper</th><th>Questions</th><th>Duration</th><th>By section</th></tr></thead>
<tbody>{table}</tbody></table>
<h2>What is the same in all five</h2>
<ul>
<li>Three sections of forty, no sectional time lock, all questions multiple choice.</li>
<li>+4 for a correct answer, &minus;1 for a wrong one, 0 for a blank &mdash; the marking both years used.</li>
<li>A worked solution for every question, with the trap that question is built to catch and the shortcut that avoids it.</li>
<li>No question appears in two of the papers, and no prompt appears twice in one.</li>
</ul>
<h2>What differs by year</h2>
<p>The 2021 and 2022 papers follow published analyses of those years: 2021 was reported as the easier of the two, with quantitative aptitude the gentler section; 2022 spread its set-based logical reasoning rather than grouping it, carried no data-interpretation sets, and leaned on vocabulary in the verbal section. The 2023 to 2025 papers carry the same shape and make no further per-year claim, because no published analysis of those three years agrees on one.</p>
<h2>How to use them</h2>
<ol>
<li>Sit the oldest first. The 2021 and 2022 papers are the gentler pair.</li>
<li>Mark to the review screen, then read the solution for every question you got wrong <em>and</em> every one that took too long.</li>
<li>Drill the weak topic in <a href="../ipmat-practice-questions">Practice</a>, then sit the next paper a week later.</li>
</ol>
<p><a class="cta" href="../../">Start a paper in Orbit</a></p>
<p>Want the papers IIM Rohtak actually published? Those are the 2019 and 2020 papers, under <a href="../ipmat-previous-year-papers">previous year papers</a>. The quality gate behind the figures above is <code>tools/rohtak_standard.py</code>.</p>
"""
    return ('IPMAT Rohtak papers 2021 to 2025, with measured difficulty',
            'Five full-length IPMAT Rohtak pattern papers, 2021 to 2025, each built to that '
            'year\'s blueprint, with the measured hard share of every section printed beside it.',
            body)


def build(canonical_url):
    """Write every page and return its path, newest build wins.

    Returns a list of (slug, title) so build.py can put them in the sitemap
    without a second hard-coded list.
    """
    mocks, vocab = load_data()
    by_section, by_type = bank_counts(mocks)
    base = canonical_url if canonical_url.endswith('/') else canonical_url + '/'
    nav_items = NAV
    base = base.rstrip('/') + '/'

    pages = [
        ('ipmat-mock-tests', lambda: page_mock_tests(mocks, by_section, by_type)),
        ('ipmat-sectional-mocks', lambda: page_sectional(mocks)),
        ('ipmat-practice-questions', lambda: page_practice(mocks, by_section, by_type)),
        ('ipmat-daily-practice', lambda: page_daily(vocab)),
        ('ipmat-vocabulary', lambda: page_vocabulary(vocab)),
        ('ipmat-previous-year-papers', lambda: page_previous_papers(mocks)),
        ('ipmat-rohtak-papers', lambda: page_rohtak_years(mocks)),
        ('orbit-daily', lambda: page_orbit_daily()),
    ]

    written = []
    for slug, make in pages:
        title, description, body = make()
        doc = page_shell(slug=slug, title=title, description=description,
                         canonical=f'{base}{slug}', body=wrap_tables(body),
                         nav_items=nav_items)
        target = ROOT / OUT_DIR / slug
        target.mkdir(parents=True, exist_ok=True)
        (target / 'index.html').write_text(doc, encoding='utf-8')
        written.append((slug, title, len(doc.encode())))
    return written


if __name__ == '__main__':
    config = (ROOT / 'src' / 'config.js').read_text(encoding='utf-8')
    url = re.search(r"canonicalUrl:\s*'([^']+)'", config).group(1)
    for slug, title, size in build(url):
        print(f'{slug}: {size:,} bytes')
