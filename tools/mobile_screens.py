"""Screenshot and measure the phone screens in a real browser.

    python3 tools/mobile_screens.py [--url URL] [--out DIR]

`tools/mobile_layout_audit.py` resolves the CSS cascade by reading it, which
catches specificity bugs but cannot see what a font does to a glyph or what a
flex parent does to a child's height. This script drives the built page in
headless Chromium and reports what the layout actually came out as, plus a
screenshot of each screen.

A browser is not part of the repo. Point the script at one with CHROMIUM_PATH
(and LD_LIBRARY_PATH if it needs bundled libraries), and it will use it; with
none available it says so and exits 0, so CI can skip it without failing.

    CHROMIUM_PATH=/path/to/chrome python3 tools/mobile_screens.py

Each check is a statement about the screen, not about the CSS: the stem has to
be wide enough to read, the drawer has to land inside the viewport, the page
must not be wider than the display. They are written down here because every
one of them was false at some point during the phone work.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DRIVER = r"""
const cfg = JSON.parse(process.env.ORBIT_CFG);
const { chromium } = require(cfg.playwrightPath);

(async () => {
  const browser = await chromium.launch({
    executablePath: cfg.executablePath,
    args: ['--no-sandbox', '--disable-gpu', '--use-gl=swiftshader',
           '--disable-dev-shm-usage'],
  });
  const results = [];
  const shoot = async (width, height, label) => {
    const page = await browser.newPage({
      viewport: { width, height }, deviceScaleFactor: 2,
      isMobile: width < 500, hasTouch: width < 500,
    });
    const errors = [];
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(cfg.url, { waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(900);

    // The screen under test is only reachable through a finished sitting, so
    // seed one the way the app writes it, then reload so the app reads it on
    // boot -- `getAttempts` is consulted while the catalogue is rendered, and
    // that happens once per catalogue render.
    // A string passed to evaluate() is evaluated as an *expression*, so an
    // arrow-function literal is merely defined and never called. Call it.
    const seedResult = await page.evaluate('(' + cfg.seed + ')()');
    if (seedResult && seedResult.error) {
      results.push({ label, width, fatal: 'seed failed: ' + seedResult.error });
      await page.close();
      return;
    }
    const seeded = await page.evaluate(() =>
      (JSON.parse(localStorage.getItem('orbit.mock.attempts') || '[]')).length);
    await page.reload({ waitUntil: 'domcontentloaded' });
    await page.waitForTimeout(1000);
    const afterReload = await page.evaluate(() =>
      (JSON.parse(localStorage.getItem('orbit.mock.attempts') || '[]')).length);
    const opened = await page.evaluate(() => {
      window.__orbitMocks.openCatalogue('all');
      const all = [...document.querySelectorAll('button')]
        .filter(b => /Review last result/.test(b.textContent));
      const indore = all.find(b => b.closest('.mx-card') &&
        /Indore/.test(b.closest('.mx-card').textContent));
      const target = indore || all[0];
      if (!target) return { ok: false, cards: document.querySelectorAll('.mx-card').length };
      target.click();
      return { ok: true, reviewButtons: all.length };
    });
    if (!opened.ok) {
      results.push({ label, width, fatal: 'no review button on the catalogue',
                     cards: opened.cards, seeded, afterReload, errors });
      await page.close();
      return;
    }
    await page.waitForTimeout(350);
    await page.evaluate(() => {
      const v = [...document.querySelectorAll('button')]
        .find(b => /View Questions/.test(b.textContent));
      if (v) v.click();
    });
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${cfg.out}/${label}-review.png` });

    const closed = await page.evaluate(() => {
      const stem = document.querySelector('.mx-rev-prompt');
      const body = document.querySelector('.mx-rev-body');
      const side = document.querySelector('.mx-rev-side');
      const main = document.querySelector('.mx-rev-main');
      const nav = document.querySelector('.mx-rev-nav');
      const range = document.createRange();
      range.selectNodeContents(stem);
      const box = el => { const b = el.getBoundingClientRect();
        return { l: Math.round(b.left), r: Math.round(b.right), w: Math.round(b.width), h: Math.round(b.height) }; };
      return {
        innerWidth, clientWidth: document.documentElement.clientWidth,
        scrollWidth: document.documentElement.scrollWidth,
        stem: box(stem), main: box(main), body: box(body),
        navBottom: Math.round(nav.getBoundingClientRect().bottom),
        viewportHeight: innerHeight,
        stemLines: range.getClientRects().length,
        stemFontSize: parseFloat(getComputedStyle(stem).fontSize),
        bodyDisplay: getComputedStyle(body).display,
        bodyCols: getComputedStyle(body).gridTemplateColumns,
        toolbarGlyphs: document.querySelectorAll('.mx-rev-top-btn svg.icon').length,
        palette: (() => { const g = document.querySelector('.mx-rev-palette');
          return { sw: g.scrollWidth, cw: g.clientWidth }; })(),
        headings: document.querySelectorAll('.mx-rev-pal-title').length,
      };
    });

    await page.evaluate(() => document.querySelector('.mx-rev-pal-trigger') &&
      document.querySelector('.mx-rev-pal-trigger').click());
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${cfg.out}/${label}-drawer.png` });
    const open = await page.evaluate(() => {
      const side = document.querySelector('.mx-rev-side');
      const g = document.querySelector('.mx-rev-palette');
      const b = side.getBoundingClientRect();
      return {
        side: { l: Math.round(b.left), r: Math.round(b.right), w: Math.round(b.width) },
        innerWidth,
        grid: { sw: g.scrollWidth, cw: g.clientWidth },
        transform: getComputedStyle(side).transform,
      };
    });

    results.push({ label, width, closed, open, errors });
    await page.close();
  };

  await shoot(360, 780, 'phone-360');
  await shoot(412, 890, 'phone-412');
  await browser.close();
  console.log(JSON.stringify(results));
})().catch(e => { console.error(String(e && e.message)); process.exit(2); });
"""

SEED = """() => {
 try {
  const D = window.ORBIT_MOCK_DATA;
  const p = (D.papers || []).find(x => x.id === 'indore-exam-05');
  const pat = D.patterns[p.patternKey];
  const answers = {}, typed = {};
  p.sections.flatMap(s => s.questionIds).forEach((qid, i) => {
    const it = D.bank[qid];
    if (!it) return;
    if (i % 3 === 0) answers[qid] = it.answer;
    else if (i % 3 === 1) {
      if (it.qtype === 'sa' || it.qtype === 'pj') typed[qid] = '999';
      else answers[qid] = it.answer === 'A' ? 'B' : 'A';
    }
  });
  localStorage.setItem('orbit.mock.attempts', JSON.stringify([{
    paperId: p.id, title: p.title, score: 210,
    maxScore: p.sections.reduce((n, s) => n + s.questionIds.length, 0) * pat.correct,
    correct: 40, wrong: 20, unattempted: 30, accuracy: 66,
    sectionStats: p.sections.map(s => ({
      key: s.key, label: s.label, short: s.short, count: s.questionIds.length,
      correct: 5, wrong: 5, unattempted: 5, score: 15,
      max: s.questionIds.length * pat.correct })),
    answers, typed, marked: {}, finishedAt: Date.now(),
    startedAt: Date.now(), autoSubmitted: false,
  }]));
  return { ok: true, papers: (D.papers || []).length };
 } catch (e) { return { error: String(e && e.message || e) }; }
}"""


def find_browser():
    """A Chromium playwright-core can drive, or None."""
    for candidate in (os.environ.get("CHROMIUM_PATH"),
                      shutil.which("chromium"), shutil.which("chromium-browser"),
                      shutil.which("google-chrome"), shutil.which("chrome")):
        if candidate and Path(candidate).exists():
            return candidate
    # playwright-core in node_modules, if the repo carries one
    probe = subprocess.run(
        ["node", "-e",
         "try{const {chromium}=require('playwright-core');console.log(chromium.executablePath())}catch(e){process.exit(1)}"],
        cwd=ROOT, capture_output=True, text=True)
    if probe.returncode == 0:
        path = probe.stdout.strip()
        if path and Path(path).exists():
            return path
    return None


def playwright_dir():
    """The directory holding playwright-core, or None.

    `playwright-core` may sit in the repo, in a global install, or (as
    playwright itself does) under some other node_modules. NODE_PATH is how a
    script run from a temp directory finds it.
    """
    here = Path(__file__).resolve().parents[1]
    r = subprocess.run(
        ["node", "-e",
         "try{const p=require.resolve('playwright-core');"
         "console.log(require('path').dirname(require('path').dirname(p)))}"
         "catch(e){process.exit(1)}"],
        cwd=here, capture_output=True, text=True)
    if r.returncode == 0:
        return r.stdout.strip()
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:3000/")
    ap.add_argument("--out", default=str(ROOT / "tmp" / "screens"))
    args = ap.parse_args()

    pw = playwright_dir()
    if not pw:
        print("SKIP: playwright-core is not installed; cannot drive a browser")
        return 0
    exe = find_browser()
    if not exe:
        print("SKIP: no Chromium found; set CHROMIUM_PATH to one to run this")
        return 0

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    driver = Path(tempfile.mkdtemp()) / "drive.js"
    driver.write_text(DRIVER)

    # Resolve playwright-core once, here, and hand the driver an absolute path:
    # a script run from a temp directory cannot resolve a bare name.
    resolved = subprocess.run(
        ["node", "-e", "console.log(require.resolve('playwright-core'))"],
        cwd=ROOT, capture_output=True, text=True)
    if resolved.returncode != 0:
        print("SKIP: playwright-core cannot be resolved")
        return 0

    cfg = {"executablePath": exe, "url": args.url, "out": str(out),
           "seed": SEED, "playwrightPath": resolved.stdout.strip()}
    run = subprocess.run(["node", str(driver)], cwd=ROOT, capture_output=True,
                         text=True, timeout=180,
                         env={**os.environ, "ORBIT_CFG": json.dumps(cfg)})
    if run.returncode != 0:
        print("FAILED to drive the browser:")
        print((run.stderr or run.stdout).strip()[:800])
        return 1

    results = json.loads(run.stdout)
    problems = []
    for r in results:
        if r.get("fatal"):
            print(f"\n{r['label']} ({r['width']}px): {r['fatal']} "
                  f"({r.get('cards')} cards, attempts seeded={r.get('seeded')} "
                  f"after reload={r.get('afterReload')})")
            problems.append(f"[{r['width']}px] {r['fatal']}")
            continue
        w, c, o = r["width"], r["closed"], r["open"]
        print(f"\n{r['label']} ({w}px)")

        def check(name, ok, detail=""):
            if ok:
                print(f"  ok   {name}")
            else:
                print(f"  FAIL {name}  {detail}")
                problems.append(f"[{w}px] {name} {detail}")

        # The page must not be wider than the display. An overflowing header
        # widens the document, and then every fixed element anchors to the
        # wrong box -- how the palette drawer ended up 28px off-screen.
        check("the page is not wider than the screen",
              c["scrollWidth"] <= c["clientWidth"] + 1,
              f"scrollWidth={c['scrollWidth']} clientWidth={c['clientWidth']}")

        # The complaint this work started from: a stem crushed into a column.
        check("the stem has a readable measure",
              c["stem"]["w"] >= 240, f"{c['stem']['w']}px wide")
        check("the stem renders at a legible size",
              c["stemFontSize"] >= 15, f"{c['stemFontSize']}px")
        check("the stem is not one word to a line",
              c["stemLines"] <= 14, f"{c['stemLines']} line boxes")
        check("the question column owns the width",
              c["main"]["w"] >= c["clientWidth"] - 2,
              f"main={c['main']['w']} clientWidth={c['clientWidth']}")
        check("the pager sits at the bottom of the screen",
              abs(c["navBottom"] - c["viewportHeight"]) <= 2,
              f"nav bottom={c['navBottom']} viewport={c['viewportHeight']}")
        check("the toolbar draws icons rather than typing characters",
              c["toolbarGlyphs"] >= 3, f"{c['toolbarGlyphs']} svg icons")
        check("nothing is clipped inside the palette",
              c["palette"]["sw"] <= c["palette"]["cw"] + 1,
              f"{c['palette']['sw']} > {c['palette']['cw']}")
        check("the palette carries one heading",
              c["headings"] == 1, f"{c['headings']} headings")

        check("the drawer is open and inside the viewport",
              o["transform"] == "matrix(1, 0, 0, 1, 0, 0)" and o["side"]["r"] <= o["innerWidth"] + 1,
              f"transform={o['transform']} side right={o['side']['r']} inner={o['innerWidth']}")
        check("the drawer's grid fits",
              o["grid"]["sw"] <= o["grid"]["cw"] + 1,
              f"{o['grid']['sw']} > {o['grid']['cw']}")
        check("no script errors", not r["errors"], "; ".join(r["errors"][:2]))

    print(f"\nScreenshots in {out}")
    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: the review screen is readable and fits the screen at both phone widths")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
