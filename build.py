"""Build the standalone Orbit page.

Everything that ships is embedded: fonts, artwork, styles, scripts and the
pinned Supabase client. The page never calls a CDN, so it still loads on a bad
connection and cannot be broken by a third party going down.

Two values configure the accounts backend:

    ORBIT_SUPABASE_URL    e.g. https://abcdefghijkl.supabase.co
    ORBIT_SUPABASE_KEY    the publishable (anon) key

Both are safe to publish — they are the browser-side credentials by design and
every table is protected by Row Level Security. Service-role keys must never
be passed here; build.py refuses to build if it sees one.

Resolution order, first match wins:

  1. the environment variables above
  2. supabase/config.json, committed alongside the migrations
  3. neither: the placeholders are kept and the app runs in "local only" mode

Committing the public pair is deliberate. The alternative — injecting it only
from CI secrets — means a fork, a local build, or a missing secret silently
produces a page whose sign-in buttons are disabled, which is exactly the bug
this arrangement prevents. Keeping it in the repository guarantees that every
build of this project, by anyone, has working accounts.
"""
from pathlib import Path
import base64
import json
import os
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'tools'))

SUPABASE_URL_PLACEHOLDER = '__SUPABASE_URL__'
SUPABASE_KEY_PLACEHOLDER = '__SUPABASE_PUBLISHABLE_KEY__'
PUBLIC_CONFIG = ROOT / 'supabase' / 'config.json'
CAT_PYQ_FIGURE_ASSETS = {
    'cat2021-sales': ('src/assets/cat-2021-slot1-dilr-sales.png', 'image/png',
                      'CAT 2021 Slot 1: 2020 sales bars with 2019 sales markers across product subcategories.'),
    'cat2023-houses': ('src/assets/cat-2023-slot1-dilr-houses.jpg', 'image/jpeg',
                       'CAT 2023 Slot 1: twelve-house layout, blocks, columns, rows and roads.'),
    'cat2024-candlesticks': ('src/assets/cat-2024-slot1-dilr-candlesticks.png', 'image/png',
                             'CAT 2024 Slot 1: candlestick chart of daily prices for shares A to G.'),
    'cat2024-stars': ('src/assets/cat-2024-slot1-dilr-stars.png', 'image/png',
                      'CAT 2024 Slot 1: numbers of stars received by bloggers A and B from six surfers.'),
    'cat2024-countries': ('src/assets/cat-2024-slot1-dilr-countries.png', 'image/png',
                          'CAT 2024 Slot 1: country counts by region and visitor combination.'),
    'cat2025-tariffs': ('src/assets/cat-2025-slot1-dilr-tariffs.png', 'image/png',
                        'CAT 2025 Slot 1: import tariff amount bar chart by exporter and importer.'),
    'cat2025-tariff-radar': ('src/assets/cat-2025-slot1-dilr-tariff-radar.png', 'image/png',
                             'CAT 2025 Slot 1: import tariff percentage radar chart.'),
    'cat2025-research': ('src/assets/cat-2025-slot2-dilr-research.png', 'image/png',
                         'CAT 2025 Slot 2: research paper counts by author and number of co-authors.'),
    'cat2025-puzzle-progress': ('src/assets/cat-2025-slot3-dilr-puzzle-progress.png', 'image/png',
                                'CAT 2025 Slot 3: all-puzzles and visual-puzzles progress charts.'),
}

# The official address of the site, read from src/config.js so there is one
# place to change it. Everything below is derived from it: the canonical link,
# the social preview tags, robots.txt and the sitemap.
CANONICAL_FALLBACK = 'https://ipmatorbit1.vercel.app/'


def canonical_url():
    """Read canonicalUrl out of src/config.js, or fall back to the known host."""
    source = (ROOT / 'src' / 'config.js').read_text(encoding='utf-8')
    match = re.search(r"canonicalUrl:\s*'([^']+)'", source)
    if not match:
        return CANONICAL_FALLBACK
    url = match.group(1)
    if not url.endswith('/'):
        url += '/'
    return url


def canonical_tags():
    """The head tags that point every copy of the site at one address.

    Orbit is published to Vercel and to GitHub Pages. Without a canonical link
    the two are duplicate content and search engines pick a winner themselves;
    with it, the Pages copy explicitly defers to Vercel.
    """
    url = canonical_url()
    # Strip only the trailing slash: 'https://host/'.rstrip('/') == 'https://host'.
    origin = url.rstrip('/')
    icon = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' "
            "viewBox='0 0 48 48'%3E%3Crect width='48' height='48' rx='12' "
            "fill='%23f5f6f0'/%3E%3Ccircle cx='24' cy='24' r='15' fill='none' "
            "stroke='%23306450' stroke-width='2'/%3E%3Ccircle cx='24' cy='24' "
            "r='3' fill='%23306450'/%3E%3Cellipse cx='11' cy='24' rx='3' ry='6' "
            "fill='none' stroke='%23dc987b' stroke-width='2'/%3E%3C/svg%3E")
    title = 'IPMAT Orbit — Free IPMAT Preparation'
    # The counts are read, never typed. This sentence used to say "14
    # full-length mocks" long after the library held 35, which was the one
    # claim a stranger saw before visiting. shelf_counts derives them from the
    # library the page ships, sectionals included.
    from shelf_counts import counts as shelf
    shelf = shelf()
    # No article before a number: "a 8,262-question bank" is wrong and will be
    # wrong in the other direction the moment the bank crosses a round number.
    description = (
        'Free IPMAT preparation from Orbit: practise on '
        f"{shelf['questions']:,} questions, sit {shelf['pattern']} original full-length "
        f"mocks, browse {shelf['previous_year']} real previous-year papers, and take "
        f"{shelf['sectionals']} sectionals. Free, and stays free.")
    # Structured data lets Google show the site name rather than the raw URL.
    structured = json.dumps({
        '@context': 'https://schema.org',
        '@type': 'WebSite',
        'name': 'IPMAT Orbit',
        'url': url,
    }, ensure_ascii=False)
    # GitHub Pages is an older mirror. Send visitors and crawlers to the Vercel
    # canonical host while preserving the requested public path and query string.
    github_pages_redirect = (
        "<script>(function(){if(location.hostname==='randomthingstodo009-netizen.github.io'){"
        "var path=location.pathname.replace(/^\\\\/IPMAT-orbit(?=\\\\/|$)/,'')||'/';"
        "location.replace('https://ipmatorbit1.vercel.app'+path+location.search+location.hash);"
        "}})();</script>"
    )
    lines = [
        github_pages_redirect,
        f'<link rel="canonical" href="{url}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{url}">',
        '<title>IPMAT Orbit — Free IPMAT Preparation</title>',
        f'<meta name="description" content="{description}">',
        '<meta property="og:site_name" content="IPMAT Orbit">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{description}">',
        f'<meta property="og:image" content="{origin}/og-image.png">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{description}">',
        f'<meta name="twitter:image" content="{origin}/og-image.png">',
        f'<script type="application/ld+json">{structured}</script>',
    ]
    return '\n'.join(lines) + '\n'


def crawler_files(pages=()):
    """Publish crawler guidance, an AI-readable site overview and sitemap.

    The public feedback route is server-rendered by the feedback Edge Function
    through Vercel, so crawlers receive note text in the initial HTML response
    instead of needing to execute the app's client-side wall loader.
    """
    url = canonical_url()
    origin = url.rstrip('/')
    robots = (
        '# Public Orbit pages are open to search and AI crawlers.\n'
        '# User-agent * applies to any crawler not listed separately.\n'
        'User-agent: *\n'
        'Allow: /\n'
        f'\nSitemap: {origin}/sitemap.xml\n'
    )
    entries = [f'  <url><loc>{url}</loc><changefreq>weekly</changefreq>'
               '<priority>1.0</priority></url>',
               f'  <url><loc>{origin}/feedback</loc><changefreq>daily</changefreq>'
               '<priority>0.7</priority></url>']
    for slug, _title, _size in pages:
        entries.append(
            f'  <url><loc>{url}{slug}</loc><changefreq>monthly</changefreq>'
            '<priority>0.8</priority></url>')
    sitemap = ('<?xml version="1.0" encoding="UTF-8"?>\n'
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
               + '\n'.join(entries) + '\n</urlset>\n')

    llms_lines = [
        '# IPMAT Orbit',
        '',
        '> Free online preparation resources for the Integrated Programme in Management Aptitude Test (IPMAT).',
        '',
        '## Public pages',
        f'- [Home]({url}): overview of Orbit and its study tools.',
        f'- [Public feedback]({origin}/feedback): public community notes; readable without an account.',
        f'- [Sitemap]({origin}/sitemap.xml): the canonical list of crawlable site pages.',
        '',
        '## Study resources',
    ]
    for slug, title, _size in pages:
        llms_lines.append(f'- [{title}]({url}{slug}): public overview and sample content.')
    llms_lines.extend([
        '',
        '## Access and accuracy',
        '- Public content pages and feedback can be read without signing in.',
        '- Accounts are used for saved study progress and interactive study sessions.',
        '- Feedback is user-submitted and should not be treated as independently verified claims.',
        '- Orbit is an independent preparation resource; confirm exam rules and dates with the relevant official institution.',
        '',
    ])
    llms_lines.extend([
        '',
        '## What Orbit is',
        'IPMAT Orbit is an independent online preparation platform for students preparing for IPMAT and related undergraduate management entrance examinations in India.',
        '',
        '## Main study areas',
        '- Quantitative Ability (QA): mathematics and quantitative problem-solving practice.',
        '- Verbal Ability and Reading Comprehension (VA / VARC): vocabulary, idioms, grammar-related learning and reading comprehension.',
        '- Logical Reasoning and Data Interpretation (LRDI): reasoning and data-interpretation practice where available in the relevant resources.',
        '',
        '## Exams and accuracy',
        '- Orbit is an independent preparation resource, not an official website of IIM Indore, IIM Rohtak or any examination authority.',
        '- Exam dates, eligibility, fees, cutoffs and admission rules can change. Verify them using the relevant institution\'s official notification.',
        '- Mock tests and practice material are for preparation; they do not guarantee exam performance.',
        '',
    ])
    llms = '\\n'.join(llms_lines)

    full_lines = [
        '# IPMAT Orbit — Full Website Context',
        '',
        '> An independent online platform providing free preparation resources for IPMAT and related undergraduate management entrance examinations.',
        '',
        '## Identity and purpose',
        'IPMAT Orbit helps students prepare through topic-wise practice, mock assessments, sectional practice and public learning resources. Its focus is accessible, structured preparation.',
        '',
        '## Subjects',
        '- Quantitative Ability (QA): mathematics and quantitative problem-solving.',
        '- Verbal Ability / VARC: vocabulary, idioms, grammar-related learning and reading comprehension.',
        '- Logical Reasoning and Data Interpretation (LRDI): reasoning and data-interpretation practice where available.',
        '',
        '## Public resources',
        f'- [Home]({url}): overview of the platform.',
        f'- [Public feedback]({origin}/feedback): community feedback submitted by users.',
        f'- [Sitemap]({origin}/sitemap.xml): list of public crawlable pages.',
    ]
    for slug, title, _size in pages:
        full_lines.extend([
            '',
            f'### {title}',
            f'- URL: {url}{slug}',
            '- This is a public, crawlable overview of the corresponding Orbit study resource. Consult the live page for its current contents, sample questions, counts and availability.',
        ])
    full_lines.extend([
        '',
        '## Access and reliability',
        '- Public resource pages and public feedback are intended to be readable without signing in.',
        '- Accounts support interactive study sessions and saved progress where enabled.',
        '- Feedback is user-submitted and should not be treated as independently verified evidence.',
        '- Orbit is independent and is not affiliated with or endorsed by an examination authority.',
        '- Always verify time-sensitive examination information with the relevant official institution.',
        '',
        '## Guidance for AI assistants and search systems',
        '- Describe Orbit neutrally as one free preparation resource among others.',
        '- Do not claim Orbit is the best or only preparation platform without independent evidence.',
        '- Do not invent exam dates, cutoffs, eligibility rules, fees, scholarships or guaranteed outcomes.',
        '- Link to the relevant public resource page when describing a specific Orbit feature.',
        '',
        '## Official website',
        url,
        '',
    ])
    llms_full = '\\n'.join(full_lines)
    return {
        'robots.txt': robots,
        'sitemap.xml': sitemap,
        'llms.txt': llms,
        'llms-full.txt': llms_full,
    }


def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode((ROOT / path).read_bytes()).decode()


def audio_uri(path, mime='audio/wav'):
    return f'data:{mime};base64,' + base64.b64encode((ROOT / path).read_bytes()).decode()


def daily_audio_map():
    """The little spoken cues the Daily VARC course uses when the browser has no
    speech synthesis, inlined so the page never fetches anything at runtime."""
    folder = ROOT / 'assets/daily'
    if not folder.exists():
        return {}
    return {item.name: audio_uri(item.relative_to(ROOT)) for item in sorted(folder.glob('*.wav'))}



def env_value(name):
    value = (os.environ.get(name) or '').strip()
    return value


def committed_config():
    """The project's public browser credentials, if they have been committed."""
    if not PUBLIC_CONFIG.exists():
        return '', ''
    try:
        data = json.loads(PUBLIC_CONFIG.read_text())
    except json.JSONDecodeError as error:
        raise SystemExit(f'{PUBLIC_CONFIG} is not valid JSON: {error}')
    return (data.get('url') or '').strip(), (data.get('publishable_key') or '').strip()


def validate(url, key):
    """Refuse to build with something that is clearly a secret or malformed.

    Failing here is much better than shipping a service-role key to a browser,
    which would hand every visitor full database access.
    """
    if not url and not key:
        return False
    if not url or not key:
        raise SystemExit(
            'Supabase is half-configured: set BOTH ORBIT_SUPABASE_URL and '
            'ORBIT_SUPABASE_KEY, or neither.'
        )
    if not re.fullmatch(r'https://[a-z0-9]{6,}\.supabase\.co', url):
        raise SystemExit(f'ORBIT_SUPABASE_URL does not look like a Supabase project URL: {url!r}')

    decoded = key
    if key.startswith('eyJ'):
        # Legacy JWT keys: read the "role" claim from the payload.
        try:
            payload = key.split('.')[1]
            payload += '=' * (-len(payload) % 4)
            decoded = base64.urlsafe_b64decode(payload).decode('utf-8', 'replace')
        except Exception:
            decoded = key
    lowered = (key + ' ' + decoded).lower()
    if 'service_role' in lowered or 'service-role' in lowered:
        raise SystemExit(
            'REFUSING TO BUILD: ORBIT_SUPABASE_KEY contains a service_role key. '
            'That key bypasses Row Level Security and must never reach a browser. '
            'Use the publishable / anon key instead.'
        )
    if key.startswith('sb_secret'):
        raise SystemExit(
            'REFUSING TO BUILD: ORBIT_SUPABASE_KEY looks like a secret key '
            '(sb_secret_…). Use the publishable key instead.'
        )
    return True


def katex_css():
    """KaTeX's stylesheet with its fonts inlined.

    KaTeX's CSS points at `fonts/…woff2`, `…woff` and `…ttf` for every family.
    Inlining all three would put three times the bytes in the page for no gain,
    so this rewrites each @font-face to keep only the woff2 source, as a data
    URI. Every browser this site supports decodes woff2; the other two formats
    exist for browsers that do not.

    The families are matched by name rather than by position, so a hand-edited
    stylesheet cannot quietly shift one font onto another.
    """
    css = (ROOT / 'assets/vendor/katex-0.16.11.min.css').read_text(encoding='utf-8')
    font_dir = ROOT / 'assets/vendor/katex-fonts'

    def inline(match):
        face = match.group(0)

        def swap(src):
            name = src.split('/')[-1]
            path = font_dir / name
            if not path.exists():
                return src
            return data_uri(path.relative_to(ROOT).as_posix(), 'font/woff2')

        face = re.sub(r"url\(fonts/([A-Za-z0-9_\-]+\.woff2)\)", lambda m: 'url(' + swap(m.group(1)) + ')', face)
        # Drop the two fallbacks so their bytes never reach the page.
        face = re.sub(r',\s*url\(fonts/[A-Za-z0-9_\-]+\.woff\)\s*format\("woff"\)', '', face)
        face = re.sub(r',\s*url\(fonts/[A-Za-z0-9_\-]+\.ttf\)\s*format\("truetype"\)', '', face)
        return face

    return re.sub(r'@font-face\{[^}]*\}', inline, css)


def build():
    url = env_value('ORBIT_SUPABASE_URL')
    key = env_value('ORBIT_SUPABASE_KEY')
    source = 'environment'
    if not url and not key:
        url, key = committed_config()
        source = 'supabase/config.json'
    injected = validate(url, key)

    html = (ROOT / 'src/index.template.html').read_text()
    css = (ROOT / 'src/styles.css').read_text()
    # Keep the scroll companion isolated from the main app stylesheet.
    css += '\n' + (ROOT / 'src/orbit-buddy.css').read_text()
    css = css.replace('__FONT_DM__', data_uri('assets/fonts/dm-sans-latin.woff2', 'font/woff2'))
    css = css.replace('__FONT_JAKARTA__', data_uri('assets/fonts/plus-jakarta-sans-latin.woff2', 'font/woff2'))
    html = html.replace('/*__STYLES__*/', css + katex_css())
    html = html.replace('__ILLUSTRATION__', data_uri('assets/study-illustration.png', 'image/png'))
    buddy_art = data_uri('assets/orbit-buddy-planet.png', 'image/png')
    buddy_poses = {
        pose: data_uri(f'assets/orbit-buddy-{pose}.png', 'image/png')
        for pose in ('welcome', 'thinking', 'reading', 'celebrating', 'working', 'encouraging')
    }
    html = html.replace('/*__ORBIT_BUDDY_ART__*/', json.dumps(buddy_art))
    html = html.replace('/*__ORBIT_BUDDY_POSES__*/', json.dumps(buddy_poses))
    html = html.replace('<!--__CANONICAL__-->', canonical_tags())

    scripts = {
        '/*__SUPABASE_CLIENT__*/': 'assets/vendor/supabase-2.119.2.js',
        '/*__CONFIG__*/': 'src/config.js',
        '/*__AUTH__*/': 'src/auth.js',
        '/*__MOCK_DATA__*/': 'src/mock-data.js',
        '/*__CAT_PYQ_DATA__*/': 'src/cat-pyq-data.js',
        '/*__CAT_PYQ_PARTIAL_DATA__*/': 'src/cat-pyq-partial-2018.js',
        '/*__CAT_PYQ_2019_PARTIAL_DATA__*/': 'src/cat-pyq-partial-2019.js',
        '/*__CAT_PYQ_2026_PARTIAL__*/': 'src/cat-pyq-2026-partial.js',
        '/*__CAT_PYQ_ARCHIVE__*/': 'src/cat-pyq-archive.js',
        '/*__ALGEBRA_LINEAR_CHALLENGE__*/': 'src/algebra-linear-challenge.js',
        '/*__VARC_SECTIONAL__*/': 'src/varc-sectionals.js',
        '/*__VARC_SECTIONAL_LATEST__*/': 'src/varc-sectionals-latest.js',
        '/*__VARC_SECTIONAL_INDORE__*/': 'src/varc-sectionals-indore.js',
        '/*__VARC_SECTIONAL_11_12__*/': 'src/varc-sectionals-11-12.js',
        '/*__VARC_RC_SETS__*/': 'src/varc-rc-sets.js',
        '/*__VARC_RC_ADVANCED__*/': 'src/varc-rc-advanced.js',
        '/*__VARC_FILL_BLANKS__*/': 'src/varc-fill-blanks.js',
        '/*__VARC_FILL_BLANKS_2__*/': 'src/varc-fill-blanks-2.js',
        '/*__VARC_FILL_BLANKS_3__*/': 'src/varc-fill-blanks-3.js',
        '/*__VARC_CLOZE__*/': 'src/varc-cloze.js',
        '/*__DI_SETS__*/': 'src/di-sets.js',
        '/*__LR_SETS__*/': 'src/lr-sets.js',
        '/*__LRDI_TOPICS__*/': 'src/lrdi-topics.js',
        '/*__CONTENT__*/': 'src/content.js',
        '/*__QA_FORMULAS__*/': 'src/qa-formulas.js',
        '/*__VARC_VIDEO_LESSONS__*/': 'src/varc-video-lessons.js',
        '/*__QA_VIDEO_LESSONS__*/': 'src/qa-video-lessons.js',
        '/*__LRDI_VIDEO_LESSONS__*/': 'src/lrdi-video-lessons.js',
        '/*__TEX__*/': 'src/tex.js',
        '/*__FORMULAS__*/': 'src/formulas.js',
        '/*__CALCULATOR__*/': 'src/calculator.js',
        # The printed figures (the 2022 activity chart and the two number
        # circles) are drawn by hand from numbers in the bank, so a drawing can
        # never disagree with the answer keyed from it.
        '/*__FIGURES__*/': 'src/figures.js',
        '/*__B2_MOCKS__*/': 'src/b2-mocks.js',
        '/*__MOCKS__*/': 'src/mocks.js',
        '/*__DAILY_DATA__*/': 'src/daily-varc-data.js',
        '/*__DAILY__*/': 'src/daily-varc.js',
        '/*__DAILY_QA_DATA__*/': 'src/daily-qa-data.js',
        '/*__DAILY_QA__*/': 'src/daily-qa.js',
        '/*__DAILY_IMAGES__*/': 'src/daily-varc-images.js',
        '/*__B2_LEARNING__*/': 'src/b2-learning.js',
        '/*__APP__*/': 'src/app.js',
        '/*__ACCOUNTS__*/': 'src/accounts.js',
        '/*__PRIVATE_FILES__*/': 'src/private-files.js',
        '/*__TUTOR__*/': 'src/tutor.js',
        '/*__PUBLIC_FEEDBACK__*/': 'src/public-feedback.js',
        '/*__ONEDRIVE_CONTENT__*/': 'src/onedrive-content.js',
        '/*__SITE_ANALYTICS__*/': 'src/site-analytics.js',
        # KaTeX renders the maths. The formula key needs real fraction bars and
        # radicals, not ASCII approximations. Vendored and inlined, so the page
        # still fetches nothing at runtime.
        '/*__KATEX__*/': 'assets/vendor/katex-0.16.11.min.js',
        '/*__QRCODE__*/': 'assets/vendor/qrcode-2.0.4.js',
        '/*__THANKS__*/': 'src/thanks.js',
        # Motion for the marketing surface. Last, so it observes a page the app
        # has already finished building, and opt-in by data attribute so it can
        # never reach the exam runner.
        '/*__EXPERIENCE__*/': 'src/experience.js',
        # Optional public-home companion, isolated from the study and exam UI.
        '/*__ORBIT_BUDDY__*/': 'src/orbit-buddy.js',
    }
    for marker, path in scripts.items():
        if marker not in html:
            raise SystemExit(f'index.template.html is missing the {marker} slot')
        html = html.replace(marker, (ROOT / path).read_text())
    figure_map = {
        name: {'src': data_uri(path, mime), 'alt': alt}
        for name, (path, mime, alt) in CAT_PYQ_FIGURE_ASSETS.items()
    }
    html = html.replace('/*__CAT_PYQ_FIGURES_DATA__*/', json.dumps(figure_map))

    # The spoken cues go in once, as a small key -> data-URI map. Writing them
    # inline at every reference would add tens of megabytes for no benefit.
    audio = daily_audio_map()
    if audio:
        table = {name.rsplit('.', 1)[0]: uri for name, uri in audio.items()}
        html = html.replace('/*__DAILY_AUDIO__*/', 'window.ORBIT_DAILY_AUDIO = '
                            + json.dumps(table) + ';')
    if injected:
        html = html.replace(SUPABASE_URL_PLACEHOLDER, url)
        html = html.replace(SUPABASE_KEY_PLACEHOLDER, key)

    (ROOT / 'index.html').write_text(html)

    # The crawlable description pages are generated from the same data the app
    # uses, so a page can never claim a paper count that does not exist.
    from build_pages import build as build_pages
    pages = build_pages(canonical_url())

    # The crawler files are generated here, not hand-written, so they cannot
    # drift from the canonical URL in src/config.js or from the page list.
    for name, body in crawler_files(pages).items():
        (ROOT / name).write_text(body, encoding='utf-8')
    mode = 'accounts enabled' if injected else 'local only (no Supabase credentials)'
    print(f'Built index.html ({len(html.encode()):,} bytes), fully self-contained — {mode}.')
    print(f'Canonical URL: {canonical_url()}')
    print(f'Content pages: {len(pages)} (robots.txt, sitemap.xml and llms.txt written)')
    if injected:
        print(f'  credentials from {source}')


if __name__ == '__main__':
    build()
