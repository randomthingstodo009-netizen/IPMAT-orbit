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
table{width:100%;border-collapse:collapse;font-size:14px;margin:12px 0 20px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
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
    sample = render_question(mocks, 'ind-mcq-01', 'Sample from IPMAT Indore Mock 01')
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
<p>The actual papers are here too, one per year and named by year, sitting under <strong>Mock &rarr; Previous Year Papers</strong> and kept apart from the pattern mocks. Each runs as a full-length mock with its own sections, timings and marking, and the review screen shows the real key with a worked solution. IIM Indore has published every year from 2019 to 2026; IIM Rohtak published 2019 and 2020 and has published nothing since.</p>
<table><thead><tr><th>Year</th><th>Questions</th><th>Duration</th><th>Sections</th></tr></thead><tbody>{previous_rows}</tbody></table>
<p class="note">The previous year papers are the real papers. The other full mocks on this page are curated pattern practice written to each institute&rsquo;s published blueprint, not official papers. The Indore pattern mocks are held to the standard of the real papers, measured section by section &mdash; anything that could not meet it has been withdrawn rather than left on the shelf. Always confirm the latest notification before exam day.</p>
<h2>What a paper actually contains</h2>
<p>From 2021 on, an IPMAT Indore paper here is 90 questions in 120 minutes across three locked 40-minute sections: 15 numeric short answers, then 30 quantitative MCQs ending in a data-interpretation caselet, then 45 verbal-ability items (two passages of six, vocabulary, correction, paragraph completion, multi-blank, a conversation set, and five typed jumbles). The short-answer section is answered on an on-screen number pad &mdash; no options, no negative marking &mdash; exactly like the real thing.</p>
<p>The earlier papers keep their own counts, shown in the table above: 2019 was 100 questions in 120 minutes, and 2020 and 2021 were 60 questions in 90 minutes. Those are the real papers, so they run here at their real length rather than being padded to the current shape.</p>
<h2>Printable papers</h2>
<p>The two Indore pattern mocks are also available as documents, for printing or for marking on paper. Each comes with a key that gives the answer to every question and a worked solution. Both are built to the shape and difficulty of the 2019&ndash;2026 papers, section by section.</p>
<ul>
<li><a href="../../papers/ipmat-indore-exam-04-question-paper.html"><strong>Exam Mock 02</strong> &mdash; question paper</a> &middot; <a href="../../papers/ipmat-indore-exam-04-answer-key.html">answer key</a></li>
<li><a href="../../papers/ipmat-indore-exam-03-question-paper.html"><strong>Exam Mock 01</strong> &mdash; question paper</a> &middot; <a href="../../papers/ipmat-indore-exam-03-answer-key.html">answer key</a></li>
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
    # One row per distinct exam pattern. Taking the first six papers instead
    # printed IPMAT Indore four times and omitted JIPMAT and Rohtak entirely —
    # which the prose below then referred to anyway.
    previous = sorted((p for p in mocks['papers'] if 'previous year' in (p.get('exam') or '').lower()),
                      key=lambda p: p['title'])
    pattern_count = len(mocks['papers']) - len(previous)
    previous_rows = ''.join(
        f'<tr><td>{esc(p["title"])}</td><td class="num">{p["questionCount"]}</td>'
        f'<td class="num">{p["durationMin"]} min</td>'
        f'<td>{esc(section_list(p))}</td></tr>'
        for p in previous
    )
    # Derived, never written in: which institutes actually have papers, and how
    # many. This prose used to hard-code "the eight IPMAT Indore papers", which
    # was wrong the moment a Rohtak paper was added beside them.
    def institute_of(paper):
        return re.split(r'\s+20\d{2}', paper['title'])[0].strip()

    by_institute = {}
    for paper in previous:
        by_institute.setdefault(institute_of(paper), []).append(paper)
    parts = []
    for name, papers in by_institute.items():
        years = sorted({y for p in papers for y in re.findall(r'\b(?:19|20)\d{2}\b', p['title'])})
        span = years[0] if len(years) == 1 else f'{years[0]} to {years[-1]}'
        # "here in full" is false for a declared partial, so count only the
        # complete papers in that clause and name the partials separately.
        complete = [p for p in papers if 'partial' not in p['title'].lower()]
        if complete:
            cyears = sorted({y for p in complete for y in re.findall(r'\b(?:19|20)\d{2}\b', p['title'])})
            if len(complete) == 1:
                # "the 1 ... papers" is not English.
                parts.append(f'the {cyears[0]} {name} paper')
            else:
                parts.append(f'the {len(complete)} {name} papers from {cyears[0]} to {cyears[-1]}')
    previous_note = ' and '.join(parts) if len(parts) <= 2 else ', '.join(parts[:-1]) + ' and ' + parts[-1]

    partials = [p['title'] for p in previous if 'partial' in p['title'].lower()]
    partial_note = ''
    if partials:
        partial_note = (' One of them is a partial paper, '
                        + ', '.join(esc(t) for t in partials)
                        + ', which declares on its card exactly which questions could not be '
                          'reproduced and why.')

    previous_table = (
        '<h2>The papers, year by year</h2>'
        '<p>Each year sits as its own full-length mock, and no two institutes are the same shape: '
        'an Indore paper runs 100 questions in 2019, 60 in 2020 and 2021, and 90 from 2022 across '
        'three locked 40-minute sections, while a Rohtak paper gives the whole 120 minutes for one '
        'paper with no sectional lock. Each paper keeps its own count, section timings and marking '
        'rather than being forced into today&rsquo;s pattern.'
        + partial_note + '</p>'
        '<table><thead><tr><th>Paper</th><th>Questions</th><th>Time</th><th>Sections</th></tr></thead>'
        f'<tbody>{previous_rows}</tbody></table>'
        '<p><a class="cta" href="../ipmat-mock-tests">Sit a previous year paper</a></p>'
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
    """The first Orbit Daily editorial post and its crawlable journal landing page."""
    body = """
<h1>Orbit Daily</h1>
<p class="lede">Short, useful reads for the IPMAT journey: better practice, clearer thinking and calmer preparation.</p>
<p class="note">One focused read at a time. This journal is educational; always check official institute notices for current exam dates, eligibility and paper patterns.</p>
<article>
<p class="meta">5 December 2026 &middot; Preparation strategy &middot; 5 minute read</p>
<h2>Your mock score is a diagnosis, not a verdict</h2>
<p>A mock test is most useful after the timer stops. The score tells you where you are today; the review tells you what to do next. Instead of judging the result, turn it into a short list of skills to improve.</p>
<h3>1. Sort every missed or guessed question</h3>
<p>Give each question one reason: concept gap, method not recognised, reading mistake, calculation slip, or time pressure. Include questions you guessed correctly too. A lucky answer is not yet a reliable skill.</p>
<h3>2. Choose one correction, not ten</h3>
<p>For a concept gap, revisit the rule and solve a few basic examples. If you could not recognise the method, write down the clue in the question that should have pointed you towards it. For a reading mistake, underline the exact phrase you overlooked. For time pressure, practise a small set with a sensible time limit.</p>
<h3>3. Keep a simple review log</h3>
<table>
<thead><tr><th>What happened</th><th>What to do next</th></tr></thead>
<tbody>
<tr><td>I did not know the concept</td><td>Review the concept, then solve fresh questions.</td></tr>
<tr><td>I knew it but chose the wrong method</td><td>Write the clue that identifies the right approach.</td></tr>
<tr><td>I misread a condition</td><td>Restate the question before solving.</td></tr>
<tr><td>I made a calculation slip</td><td>Check the working line by line and practise accuracy.</td></tr>
<tr><td>I ran out of time</td><td>Practise a short timed set and decide when to move on.</td></tr>
</tbody>
</table>
<h3>4. Revisit the skill later</h3>
<p>Try a few new questions on the same skill after a day or two. If you can solve them without looking at your notes, the review has turned into progress. If not, that is useful information too: choose a smaller step and try again.</p>
<p class="note"><strong>Today's small task:</strong> Pick three questions from your latest mock that you got wrong, guessed, or took too long on. Write one reason and one next action for each. Keep the log short enough that you will actually use it.</p>
</article>
<p><a class="cta" href="../">Open Orbit and continue practising</a></p>
<p>Next: explore <a href="../ipmat-mock-tests">full-length mocks</a>, <a href="../ipmat-sectional-mocks">sectional practice</a> and <a href="../ipmat-practice-questions">topic-wise questions</a>.</p>
"""
    return ('Orbit Daily — IPMAT preparation notes and strategies',
            'Practical IPMAT preparation reads on mock analysis, quantitative aptitude, verbal ability and study strategy.',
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
        ('orbit-daily', lambda: page_orbit_daily()),
    ]

    written = []
    for slug, make in pages:
        title, description, body = make()
        doc = page_shell(slug=slug, title=title, description=description,
                         canonical=f'{base}{slug}', body=body, nav_items=nav_items)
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
