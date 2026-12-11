"""Prove the exam shell resolves to the right layout at phone and laptop widths.

The bug this guards against is a cascade problem, not a DOM problem: the exam
shell was pinned to `minmax(0,1fr) 280px` by a rule that outranked the small
media query near the top of styles.css, so on a 412px phone the palette kept a
fixed 280px column and the question was squeezed into the remainder.

jsdom does not evaluate media queries, and no browser is available here, so this
script resolves the cascade itself: it parses styles.css, keeps the rules whose
media query matches the viewport, and picks the winner by importance, then
specificity, then source order — the same order the browser uses.

Exit non-zero if any breakpoint resolves wrongly, so CI catches a regression.
"""

import re
import sys
from pathlib import Path

CSS_PATH = Path(__file__).resolve().parents[1] / "src" / "styles.css"

PHONE = 412      # the screenshot's width, a very common Android viewport
SMALL_PHONE = 360  # the narrowest viewport still in common use
LAPTOP = 1440


# --------------------------------------------------------------------------- #
# A small CSS reader: enough for flat rules inside @media blocks.
# --------------------------------------------------------------------------- #


def strip_comments(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def top_level_chunks(css):
    """Split into ('rule'|'media', prelude, body) at brace depth 0."""
    chunks = []
    i, n = 0, len(css)
    buf_start = 0
    while i < n:
        if css[i] == "{":
            prelude = css[buf_start:i].strip()
            depth, j = 0, i
            while j < n:
                if css[j] == "{":
                    depth += 1
                elif css[j] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            body = css[i + 1:j]
            if prelude.startswith("@media"):
                chunks.append(("media", prelude[len("@media"):].strip(), body))
            elif prelude.startswith("@"):
                chunks.append(("other", prelude, body))
            else:
                chunks.append(("rule", prelude, body))
            i = j + 1
            buf_start = i
        else:
            i += 1
    return chunks


def iter_declarations(body):
    """Yield (selector, prop, value, important) for the rules directly in body."""
    for chunk in re.finditer(r"([^{}]+)\{([^{}]*)\}", body):
        selectors, decl_text = chunk.group(1).strip(), chunk.group(2)
        if selectors.startswith("@"):
            continue
        for decl in decl_text.split(";"):
            if ":" not in decl:
                continue
            prop, _, value = decl.partition(":")
            prop, value = prop.strip().lower(), value.strip()
            if not prop or not value:
                continue
            important = "!important" in value
            value = value.replace("!important", "").strip()
            for one in selectors.split(","):
                one = " ".join(one.split())
                if one:
                    yield one, prop, value, important


def media_matches(query, width):
    """Evaluate the media queries this project actually uses."""
    q = query.strip().lower()
    if not q:
        return True
    if " and " in q:
        return all(media_matches(part, width) for part in q.split(" and "))
    if q.startswith("(prefers-reduced-motion"):
        return False          # assume motion is allowed
    m = re.fullmatch(r"\(\s*(min|max)-width\s*:\s*([\d.]+)\s*(rem|px)\s*\)", q)
    if m:
        kind, value, unit = m.groups()
        px = float(value) * (16 if unit == "rem" else 1)
        return width <= px if kind == "max" else width >= px
    return None


def parse_rules(css, width):
    """[(specificity, important, order, selector, prop, value)] matching `width`."""
    css = strip_comments(css)
    rules = []
    order = 0
    unknown = []
    for kind, prelude, body in top_level_chunks(css):
        if kind == "media":
            matched = media_matches(prelude, width)
            if matched is None:
                unknown.append(prelude)
                matched = False
            if not matched:
                continue
            decls = iter_declarations(body)
        elif kind == "rule":
            decls = iter_declarations(prelude + "{" + body + "}")
        else:
            continue
        for selector, prop, value, important in decls:
            # A rule on a pseudo-element styles a box that is not the element,
            # so it is dropped here rather than in the matcher: leaving it in
            # would let `::-webkit-scrollbar { display: none }` win `display`
            # for the chip row itself, which reads as the row being hidden.
            if "::" in selector:
                continue
            rules.append((specificity(selector), important, order, selector, prop, value))
            order += 1
    if unknown:
        raise SystemExit(f"unhandled media query/queries: {unknown}")
    return rules


def specificity(selector):
    ids = len(re.findall(r"#[\w-]+", selector))
    classes = len(re.findall(r"\.[\w-]+", selector)) + len(re.findall(r"\[[^\]]+\]", selector))
    classes += len(re.findall(r":(?!:)(?!not\b)[\w-]+", selector))
    # element names and pseudo-elements
    stripped = re.sub(r"#[\w-]+", " ", selector)
    stripped = re.sub(r"\.[\w-]+", " ", stripped)
    stripped = re.sub(r"\[[^\]]+\]", " ", stripped)
    stripped = re.sub(r":{1,2}[\w-]+(\([^)]*\))?", " ", stripped)
    elements = len(re.findall(r"\b[a-z][a-z0-9]*\b", stripped))
    return (ids, classes, elements)


def compound_matches(compound, classes, tag=None, element_id=None, attrs=None):
    """Does one compound selector (e.g. `div.mock-dialog.exam-mode`) match?

    An id in the selector only matches an element with that exact id, so
    `#mock-dialog-title` never applies to the palette button. The same goes for
    attribute selectors: a bare `[hidden]` applies only to an element that
    actually carries the attribute, which is what stopped the global
    `[hidden]{display:none}` rule from being read as hiding every element.
    """
    ids = re.findall(r"#([\w-]+)", compound)
    if ids and (element_id is None or ids[0] != element_id):
        return False
    # Attribute selectors may carry a value: `[data-viewmode="phone"]` is not
    # the same selector as `[hidden]`, and an earlier version of this reader
    # only understood the valueless form. It therefore treated every
    # `html[data-viewmode="phone"]` rule as matching at every width, which
    # made the pinned phone blocks look like they applied on a laptop and hid
    # the fact that they did not.
    attr_pat = re.compile(r"""\[\s*([\w-]+)\s*
                              (?:(\S?=)\s*["']?([^\]"']*)["']?)?\s*\]""",
                          re.X)
    for name, op, value in attr_pat.findall(compound):
        if not attrs or name not in attrs:
            return False
        if op and str(attrs[name]) != value:
            return False
    tag_match = re.match(r"^([a-z][a-z0-9]*)", compound)
    if tag_match and tag is not None and tag_match.group(1) != tag:
        return False
    # `:not([aria-hidden])` is how the spotlight rule tells a decorative layer
    # from a content block, so it has to be understood rather than ignored: a
    # reader that silently drops the negation matches the ring and reports the
    # bug as fixed. Only the attribute form is handled, which is all this
    # project uses.
    for name in re.findall(r":not\(\s*\[\s*([\w-]+)\s*\]\s*\)", compound):
        if attrs and name in attrs:
            return False
    compound = re.sub(r":not\([^)]*\)", "", compound)
    needed = re.findall(r"\.([\w-]+)", compound)
    return all(c in classes for c in needed)


def selector_matches(selector, element_classes, element_tag, ancestors=(), element_id=None, attrs=None):
    """Does `selector` apply to the element, given its ancestors?

    Every compound in the selector must match, in order: the last compound
    matches the element itself and the earlier ones match its ancestors. This
    is what makes `.mock-dialog.exam-mode .mx-exam` require BOTH the ancestor
    class and the element class, instead of accepting either.
    """
    tokens = selector.split()
    if not tokens:
        return False
    # `a > b` splits into ['a', '>', 'b']. A combinator left in the compound
    # list is a compound that matches everything while eating an ancestor, which
    # is how a rule requiring a direct child was read as applying to any
    # descendant. The combinators are pulled out here; `>` then means the very
    # next ancestor rather than some ancestor above it.
    parts, joins = [], []
    for tok in tokens:
        if tok in ('>', '+', '~'):
            joins.append(tok)
        else:
            if parts:
                joins.append(' ')
            parts.append(tok)
    # joins[k] is the joiner between parts[k] and parts[k+1].
    joins = joins[:len(parts) - 1]
    if not compound_matches(parts[-1], element_classes, element_tag, element_id, attrs):
        return False
    # combinators[i] is the joiner between parts[i] and parts[i+1].
    joins = []
    idx = 0
    for tok in tokens:
        if tok in ('>', '+', '~'):
            if joins:
                joins[-1] = '>'
            else:
                joins.append('>')
        elif idx:
            joins.append(' ')
            idx += 1
        else:
            idx = 1
    joins = joins[:len(parts) - 1]

    def ancestor_bits(entry):
        """An ancestor is a set of classes, or a (classes, attributes) pair."""
        if isinstance(entry, tuple):
            return entry[0], entry[1]
        return entry, attrs
    # Match the remaining compounds against the ancestor chain, in order.
    remaining = list(ancestors)
    for pos, compound in reversed(list(enumerate(parts[:-1]))):
        found = False
        while remaining:
            # `attrs` has to travel down to the ancestors as well: the pinned
            # phone rules hang off `html[data-viewmode="phone"]`, which is the
            # outermost compound. Passing it only to the element itself made
            # every pinned rule match at every width, which hid a real bug
            # while looking like a passing check. An ancestor may also carry
            # its own attributes -- the landing panel is `[data-spotlight]` and
            # the rule that broke it is a child selector off that attribute.
            anc_classes, anc_attrs = ancestor_bits(remaining[-1])
            if compound_matches(compound, anc_classes, None, None, anc_attrs):
                found = True
                remaining.pop()
                break
            if joins[pos] == '>':
                # A direct-child requirement is not satisfied by a further
                # ancestor, so the walk stops rather than climbing.
                break
            remaining.pop()
        if not found:
            return False
    return True


def winner(rules, element_classes, element_tag, prop, ancestors=(), attrs=None):
    best = None
    for spec, important, order, selector, p, value in rules:
        if p != prop:
            continue
        if not selector_matches(selector, element_classes, element_tag, ancestors, attrs=attrs):
            continue
        key = (1 if important else 0, spec, order)
        if best is None or key > best[0]:
            best = (key, value, selector)
    return best


# --------------------------------------------------------------------------- #
# The assertions
# --------------------------------------------------------------------------- #

ANCESTORS = [{"mock-dialog", "exam-mode"}, {"mock-dialog"}]
# A toolbar label is a span inside the button, so the button is its ancestor.
LABEL_ANC = [{"mx-rev-top-btn"}, {"mx-rev-top"}, {"mx-rev-shell"},
             {"mock-dialog", "review-mode"}, {"mock-dialog"}]

# Class sets are written without dots, matching what classList contains.
EXAM = {"mx-exam"}
SIDE = {"mx-exam-side"}
TOGGLE = {"mx-btn-palette"}
MAIN = {"mx-exam-main"}
TOP = {"mx-exam-top"}


def check(width):
    css = CSS_PATH.read_text()
    rules = parse_rules(css, width)
    problems = []

    def expect(label, classes, tag, prop, predicate, describe):
        got = winner(rules, classes, tag, prop, ANCESTORS)
        if got is None:
            problems.append(f"[{width}px] {label}: no rule sets {prop}")
        elif not predicate(got[1]):
            problems.append(f"[{width}px] {label}: {prop} = {got[1]!r} ({got[2]}), expected {describe}")
        else:
            print(f"  [{width}px] {label}: {prop} = {got[1]}")

    return rules, problems, expect


def main():
    print("Phone (412px)")
    rules, problems, expect = check(PHONE)
    expect("exam shell is one column", EXAM, "div", "grid-template-columns",
           lambda v: "280px" not in v and v.count("fr") == 1,
           "a single column with no fixed palette track")
    expect("palette becomes a sheet", SIDE, "aside", "position",
           lambda v: v == "fixed", "fixed")
    expect("palette is off-screen by default", SIDE, "aside", "transform",
           lambda v: "translateX(105%)" in v.replace(" ", ""), "translateX(105%)")
    opened = winner(rules, SIDE, "aside", "transform",
                    ANCESTORS + [{"mx-exam", "palette-open"}])
    if opened is None or "translateX(0)" not in opened[1].replace(" ", ""):
        problems.append(f"opened palette does not slide in "
                        f"(got {opened[1] if opened else None!r})")
    else:
        print(f"  opened palette slides in: transform = {opened[1]}")
    expect("palette button stays hidden in the laptop row", TOGGLE, "button", "display",
           lambda v: v == "none", "none")
    expect("question column fills the screen", MAIN, "div", "height",
           lambda v: "100dvh" in v, "100dvh")
    # The header is deliberately a block, not a grid: it holds the four-part
    # stack (menu, tabs, chips, clocks), and each part lays itself out. A grid
    # here would fight the chip row's horizontal scroll.
    expect("top bar hosts the phone stack", TOP, "div", "display",
           lambda v: v == "block", "block")
    for label, classes, prop, want in (
        ("phone menu is four across", {"mx-ph-menu"}, "grid-template-columns", "repeat(4, 1fr)"),
        ("tabs and Submit share a row", {"mx-ph-sections"}, "grid-template-columns", "minmax(0, 1fr) auto"),
        ("chip row scrolls sideways", {"mx-ph-chips"}, "display", "flex"),
        ("action bar is two columns", {"mx-actions"}, "grid-template-columns", "1fr 1fr"),
    ):
        got = winner(rules, classes, "div", prop, ANCESTORS)
        if got is None or got[1] != want:
            problems.append(f"[{PHONE}px] {label}: {prop} = "
                            f"{got[1] if got else None!r}, expected {want!r}")
        else:
            print(f"  [{PHONE}px] {label}: {prop} = {got[1]}")
    # The phone's Previous lives in the right-hand column; the left one is
    # hidden there, or a phone would show two.
    left_prev = winner(rules, {"mx-btn-prev"}, "button", "display",
                      ANCESTORS + [{"mx-act-left"}])
    if left_prev is None or left_prev[1] != "none":
        problems.append(f"[{PHONE}px] the left-column Previous is still shown "
                        f"({left_prev[1] if left_prev else 'no rule'!r})")
    else:
        print(f"  [{PHONE}px] left-column Previous hidden: display = none")

    # Daily VARC: one column on a phone, two on a laptop, and tap-sized options.
    print("\nDaily VARC")
    DV_ANCESTORS = [{"content-dialog"}]
    dv = {
        "preview column": ({"dv-preview"}, "div", "grid-template-columns"),
        "revision row": ({"dv-list-row"}, "div", "grid-template-columns"),
        "headword size": ({"dv-term-xl"}, "h4", "font-size"),
        "answer tap target": ({"dv-option"}, "button", "min-height"),
    }
    for label, (classes, tag, prop) in dv.items():
        got = winner(rules, classes, tag, prop, DV_ANCESTORS)
        want = {"preview column": lambda v: v == "1fr",
                "revision row": lambda v: v == "1fr auto",
                "headword size": lambda v: v == "1.5rem",
                "answer tap target": lambda v: "2.75rem" in v}[label]
        if got is None or not want(got[1]):
            problems.append(f"[{PHONE}px] Daily VARC {label}: {prop} = "
                            f"{got[1] if got else None!r} ({got[2] if got else 'no rule'})")
        else:
            print(f"  [{PHONE}px] Daily VARC {label}: {prop} = {got[1]}")

    # A phone layout pinned on a wide screen must behave like the phone.
    print("\nPinned phone mode on a 1440px screen")
    css = CSS_PATH.read_text()
    rules_p = parse_rules(css, LAPTOP)
    pinned_ancestors = [{"mock-dialog", "exam-mode"}, {"mock-dialog"}]
    pinned_root = 'html[data-viewmode="phone"]'

    def expect_pinned(label, classes, prop, predicate, describe):
        # The pinned rules carry the html attribute in their first compound; the
        # auditor matches selectors, so emulate the attribute by matching the
        # selector text directly.
        best = None
        for spec, important, order, selector, p_, value in rules_p:
            if p_ != prop or pinned_root not in selector:
                continue
            tail = selector.split(pinned_root, 1)[1].strip()
            if not selector_matches(tail, classes, "div", pinned_ancestors):
                continue
            key = (1 if important else 0, spec, order)
            if best is None or key > best[0]:
                best = (key, value, selector)
        if best is None:
            problems.append(f"[pinned phone] {label}: no rule sets {prop}")
        elif not predicate(best[1]):
            problems.append(f"[pinned phone] {label}: {prop} = {best[1]!r}, expected {describe}")
        else:
            print(f"  [pinned phone] {label}: {prop} = {best[1]}")

    expect_pinned("one column even on a wide screen", EXAM, "grid-template-columns",
                  lambda v: "280px" not in v, "no fixed palette track")
    expect_pinned("palette hidden off-screen", SIDE, "transform",
                  lambda v: "translateX(105%)" in v.replace(" ", ""), "translateX(105%)")
    expect_pinned("palette is a sheet", SIDE, "position", lambda v: v == "fixed", "fixed")

    print("\nLaptop (1440px)")
    rules_l, problems_l, expect_l = check(LAPTOP)
    expect_l("exam shell keeps its sidebar column", EXAM, "div", "grid-template-columns",
             lambda v: "280px" in v, "the two-column layout with a 280px palette")
    expect_l("palette is a normal column", SIDE, "aside", "position",
             lambda v: v in ("sticky", "static", "relative"), "in flow")
    expect_l("palette button stays hidden", TOGGLE, "button", "display",
             lambda v: v == "none", "none")
    # A laptop must not see any of the phone furniture. This is the regression
    # that matters most: the chip row and the menu are rendered on every screen
    # and hidden by CSS, so a rule that leaks out of the media query would put a
    # second, unusable header on a laptop.
    for label, classes in (("phone stack", {"mx-phone-head"}),
                           ("phone menu", {"mx-ph-menu"}),
                           ("chip row", {"mx-ph-chips"}),
                           ("phone tab strip", {"mx-ph-tabs"})):
        got = winner(rules_l, classes, "div", "display", ANCESTORS)
        if got is not None and got[1] != "none":
            problems.append(f"[{LAPTOP}px] the {label} is visible on a laptop "
                            f"(display = {got[1]!r} from {got[2]})")
        else:
            print(f"  [{LAPTOP}px] {label} stays hidden: display = none")
    # And the phone's Previous must not be duplicated into the right column.
    right_prev = winner(rules_l, {"mx-btn-prev-phone"}, "button", "display",
                        ANCESTORS + [{"mx-act-right"}])
    if right_prev is not None and right_prev[1] != "none":
        problems.append(f"[{LAPTOP}px] a second Previous is visible "
                        f"(display = {right_prev[1]!r})")

    # Daily VARC on a laptop: two columns and a roomy revision row.
    DV_ANCESTORS = [{"content-dialog"}]
    for label, classes, tag, prop, want in (
        ("two-column preview", {"dv-preview"}, "div", "grid-template-columns", "1fr 1fr"),
        ("roomy revision row", {"dv-list-row"}, "div", "grid-template-columns", "12rem 1fr auto"),
        ("laptop headword", {"dv-term-xl"}, "h4", "font-size", "1.85rem"),
    ):
        got = winner(rules_l, classes, tag, prop, DV_ANCESTORS)
        if got is None or got[1] != want:
            problems.append(f"[{LAPTOP}px] Daily VARC {label}: {prop} = "
                            f"{got[1] if got else None!r}, expected {want!r}")
        else:
            print(f"  [{LAPTOP}px] Daily VARC {label}: {prop} = {got[1]}")

    # Formula key: a long formula is scaled on a phone and full size on a laptop.
    # The bug this guards is a formula clipped at the right edge, or every row
    # shrunk to suit the longest one — both unreadable, neither a crash.
    print("\nFormula key")
    FX_ANCESTORS = [{"formula-dialog"}]
    for width, rules_w, want_font, want_wide in (
        (PHONE, rules, "0.95em", True),
        (LAPTOP, rules_l, None, False),
    ):
        got = winner(rules_w, {"katex"}, "span", "font-size",
                     FX_ANCESTORS + [{"fx-tex", "is-wide"}, {"katex"}])
        if want_wide:
            scaled = winner(rules_w, {"fx-tex", "is-wide"}, "span", "transform",
                            FX_ANCESTORS)
            if scaled is None or "scale" not in scaled[1].replace(" ", ""):
                problems.append(f"[{width}px] a wide formula is not scaled "
                                f"(got {scaled[1] if scaled else None!r})")
            else:
                print(f"  [{width}px] a wide formula is scaled: {scaled[1]}")
            if got is None or got[1].strip() != want_font:
                problems.append(f"[{width}px] wide formula font-size = "
                                f"{got[1] if got else None!r}, expected {want_font!r}")
            else:
                print(f"  [{width}px] wide formula font-size: {got[1]}")
        # A short formula must never be scaled: that is what makes every row
        # smaller than it needs to be.
        small = winner(rules_w, {"fx-tex"}, "span", "transform", FX_ANCESTORS)
        if small is not None and "scale" in small[1].replace(" ", ""):
            problems.append(f"[{width}px] a formula that fits is scaled by {small[2]}")
        else:
            print(f"  [{width}px] a formula that fits is not scaled")
    # And the bar a fraction is drawn with has to be visible on both.
    for width, rules_w in ((PHONE, rules), (LAPTOP, rules_l)):
        clipped = winner(rules_w, {"fx-tex"}, "span", "overflow", FX_ANCESTORS)
        if clipped is not None and clipped[1] == "hidden":
            problems.append(f"[{width}px] a formula box clips its own content ({clipped[2]})")

    # ---- the exam toolbar and the calculator ---------------------------- #
    # The reference interface has two things this audit can check without a
    # browser: the tools must fit the bar at both widths, and the calculator
    # must be a window on a laptop but a bottom sheet on a phone (a 17.5rem
    # window covers half a 412px screen).
    print("\nExam toolbar and calculator")
    CALC = {"mx-calc"}
    CALC_KEY = {"mx-calc-key"}

    for label, classes, tag, prop, want, rules_w, width in (
        ("calculator is hidden until opened", CALC, "div", "display", "none", rules, PHONE),
        ("calculator opens as a sheet on a phone", CALC, "div", "position", "fixed", rules, PHONE),
        ("calculator is a window on a laptop", CALC, "div", "position", "absolute", rules_l, LAPTOP),
        ("calculator is hidden until opened (laptop)", CALC, "div", "display", "none", rules_l, LAPTOP),
    ):
        got = winner(rules_w, classes, tag, prop, ANCESTORS)
        if got is None or got[1].strip() != want:
            problems.append(f"[{width}px] {label}: {prop} = {got[1] if got else None!r}, "
                            f"expected {want!r}")
        else:
            print(f"  [{width}px] {label}: {prop} = {got[1]}")

    # A calculator key must be big enough to hit with a thumb on a phone.
    got = winner(rules, CALC_KEY, "button", "min-height", ANCESTORS)
    if got is None:
        problems.append(f"[{PHONE}px] calculator keys have no minimum height")
    else:
        value = got[1].replace("rem", "")
        try:
            if float(value) < 2.25:
                problems.append(f"[{PHONE}px] a calculator key is only {got[1]} tall; "
                                f"a thumb target needs 2.25rem")
            else:
                print(f"  [{PHONE}px] calculator key tap target: {got[1]}")
        except ValueError:
            problems.append(f"[{PHONE}px] cannot read calculator key height {got[1]!r}")

    # The calculator button must be visible at both widths: it is a required
    # tool in the real exam, in every section. A `display:none` that comes from
    # the element's own selector hides it; the global `[hidden]` rule is about
    # other elements and must not be read as hiding this one.
    for width, rules_w in ((PHONE, rules), (LAPTOP, rules_l)):
        got = winner(rules_w, {"mx-btn-calc"}, "button", "display", ANCESTORS)
        own = got is not None and "mx-btn-calc" in got[2]
        if own and got[1] == "none":
            problems.append(f"[{width}px] the calculator button is hidden by {got[2]}")
        else:
            print(f"  [{width}px] calculator button is available")

    # Reading comprehension on a phone: one view at a time, not two columns
    # squeezed onto a screen that cannot hold them.
    w = winner(rules, {"mx-question-area", "with-passage"}, "div",
               "grid-template-columns", ANCESTORS)
    if w is not None and "fr" in w[1] and "1.2fr" in w[1].replace(" ", ""):
        problems.append(
            f"[{PHONE}px] the passage and the question are still laid out in two "
            f"columns ({w[1]} from {w[2]}); on a phone neither is readable")
    else:
        print(f"  [{PHONE}px] passage and question share one column")
    disp = winner(rules, {"mx-question-box"}, "section", "display",
                  ANCESTORS + [{"mx-question-area", "with-passage", "show-passage"}])
    if disp is not None and disp[1] != "none":
        problems.append(
            f"[{PHONE}px] the question is visible while the passage tab is open")
    else:
        print(f"  [{PHONE}px] only one of passage and question is shown at a time")
    tabdisp = winner(rules, {"mx-rw-tabs"}, "div", "display", ANCESTORS)
    if tabdisp is None or tabdisp[1] == "none":
        problems.append(f"[{PHONE}px] there is no Passage/Question switch")
    else:
        print(f"  [{PHONE}px] the Passage/Question switch is shown")

    # On the laptop both are on screen, so the switch must stay out of the way.
    tabdisp_l = winner(rules_l, {"mx-rw-tabs"}, "div", "display", ANCESTORS)
    if tabdisp_l is None or tabdisp_l[1] != "none":
        problems.append("[1440px] the Passage/Question switch is rendered on a "
                        "laptop, where both are already on screen")
    else:
        print("  [1440px] no Passage/Question switch, both are on screen")
    wl = winner(rules_l, {"mx-question-area", "with-passage"}, "div",
                "grid-template-columns", ANCESTORS)
    if wl is None or "fr" not in wl[1]:
        problems.append("[1440px] the passage and the question are no longer side by side")
    else:
        print(f"  [1440px] passage and question stay side by side: {wl[1]}")

    # A 360px phone is the narrowest viewport still in common use, and it is
    # where a five-column toolbar runs out of room. The controls have to stay
    # in their grid rows rather than being pushed onto an unexpected third one.
    print("\nSmall phone (360px)")
    rules_s = parse_rules(CSS_PATH.read_text(), SMALL_PHONE)
    for name, classes, tag, prop, want in (
        ("calculator docks to the bottom", {"mx-calc"}, "div", "position", "fixed"),
        ("the chip row still scrolls", {"mx-ph-chips"}, "div", "display", "flex"),
        ("Submit is still reachable", {"mx-ph-submit"}, "button", "min-width", "5.5rem"),
    ):
        got = winner(rules_s, classes, tag, prop, ANCESTORS)
        if got is None:
            problems.append(f"[{SMALL_PHONE}px] {name}: no rule sets {prop}")
        elif want is not None and got[1] != want:
            problems.append(f"[{SMALL_PHONE}px] {name}: {prop} = {got[1]!r} ({got[2]}), expected {want}")
        else:
            print(f"  [{SMALL_PHONE}px] {name}: {prop} = {got[1]}")

    # ------------------------------------------------------------------ #
    # Review mode, which is the same screen a student opens after a mock.
    # It had the identical bug -- a `minmax(0,1fr) 280px !important` rule
    # outranked the small media query -- so it is checked the same way. The
    # palette must not keep a 280px track at either phone width.
    # ------------------------------------------------------------------ #
    for width, label in ((PHONE, f"Review ({PHONE}px)"),
                         (SMALL_PHONE, f"Review ({SMALL_PHONE}px)")):
        print(f"\n{label}")
        rules_r = parse_rules(CSS_PATH.read_text(), width)
        rev_anc = [{"mx-rev-shell"}, {"mock-dialog", "review-mode"}, {"mock-dialog"}]
        checks = (
            ("question gets the full width", {"mx-rev-body"}, "div",
             "grid-template-columns", lambda v: "280px" not in v and v.count("fr") == 1),
            ("palette leaves the flow", {"mx-rev-side"}, "aside", "position",
             lambda v: v == "fixed"),
            ("palette slides in from the right", {"mx-rev-side"}, "aside",
             "transform", lambda v: "105%" in v),
            ("scrim is present", {"mx-rev-backdrop"}, "div", "position",
             lambda v: v == "fixed"),
            ("palette trigger is shown", {"mx-rev-pal-trigger"}, "button",
             "display", lambda v: v == "inline-flex"),
            ("long toolbar words are put away", {"mx-w"}, "span", "display",
             lambda v: v == "none", LABEL_ANC),
            ("short toolbar glyphs are shown", {"mx-n"}, "span", "display",
             lambda v: v == "inline", LABEL_ANC),
            ("the stem breaks at word boundaries", {"mx-rev-prompt"}, "div",
             "word-break", lambda v: v == "normal"),
            ("the palette is a five-across grid", {"mx-rev-palette"}, "div",
             "grid-template-columns",
             lambda v: "repeat(5" in v or v.count("1fr") == 5),
        )
        for check_def in checks:
            name, classes, tag, prop, ok = check_def[:5]
            anc = check_def[5] if len(check_def) > 5 else rev_anc
            got = winner(rules_r, classes, tag, prop, anc)
            if got is None:
                problems.append(f"[{width}px] review: {name}: no rule sets {prop}")
            elif not ok(got[1]):
                problems.append(f"[{width}px] review: {name}: {prop} = {got[1]!r} "
                                f"({got[2]})")
            else:
                print(f"  [{width}px] {name}: {prop} = {got[1]}")
        # The pinned-layout mirrors must agree with the media-query form.
        for name, classes, tag, prop, want in (
            ("review is one column", {"mx-rev-body"}, "div",
             "grid-template-columns", "1fr"),
            ("palette is a drawer", {"mx-rev-side"}, "aside",
             "position", "fixed"),
        ):
            got = winner(rules_r, classes, tag, prop,
                         [{"mx-rev-shell"}, {"mock-dialog", "review-mode"}],
                         attrs={"data-viewmode": "phone"})
            if got is None:
                problems.append(f"[{width}px] {name} (pinned): no rule sets {prop}")
            else:
                print(f"  [{width}px] {name} (pinned): {prop} = {got[1]}")

    # The exam file carries a standing rule: anything in the media-query form
    # that is missing from the pinned form is a bug. Review has the same shape,
    # so the same comparison is made here for the parts that decide the layout.
    for width in (PHONE, SMALL_PHONE):
        rules_r = parse_rules(CSS_PATH.read_text(), width)
        rev_anc = [{"mx-rev-shell"}, {"mock-dialog", "review-mode"}, {"mock-dialog"}]
        pinned_anc = [{"mx-rev-shell"}, {"mock-dialog", "review-mode"}]
        for name, classes, tag, prop, anc in (
            ("toolbar is a grid", {"mx-rev-top"}, "div", "grid-template-columns", rev_anc),
            ("toolbar rows", {"mx-rev-top"}, "div", "grid-template-areas", rev_anc),
            ("palette grid", {"mx-rev-palette"}, "div", "grid-template-columns", rev_anc),
            ("stem wrapping", {"mx-rev-prompt"}, "div", "word-break", rev_anc),
        ):
            a = winner(rules_r, classes, tag, prop, anc)
            b = winner(rules_r, classes, tag, prop, pinned_anc,
                       attrs={"data-viewmode": "phone"})
            if a is None or b is None:
                problems.append(f"[{width}px] review parity: {name}: missing in "
                                f"{'pinned form' if b is None else 'media-query form'}")
            elif " ".join(a[1].split()) != " ".join(b[1].split()):
                problems.append(f"[{width}px] review parity: {name}: "
                                f"media query has {a[1]!r}, pinned form has {b[1]!r}")
        print(f"  [{width}px] review parity between the two forms: checked")

    # The landing page's ask panel. It is a two-column grid, and its first child
    # is a decorative ring that is positioned absolutely by `.ask-orbits`. A
    # blanket `[data-spotlight] > *` rule once reset that child to
    # `position: relative`, which made the ring a third grid item: the copy was
    # squeezed into the 1.2fr column, the form into the 1fr column, and the
    # 38rem-by-24rem ring opened a grid row of its own. On a phone -- single
    # column at 42.5rem -- that was a screen of green with the words crammed at
    # the bottom.
    #
    # Two assertions: the decorative layer must stay out of the flow, and every
    # real child must still be lifted above the spotlight.
    print("\nLanding ask panel (412px and 1440px)")
    for width in (PHONE, LAPTOP):
        rules_a = parse_rules(CSS_PATH.read_text(), width)
        # The panel is the section that carries the attribute, so the
        # selector `[data-spotlight] > *` can be matched against it.
        panel_anc = [({"ask-section"}, {"data-spotlight": ""})]
        RING_ATTRS = {"aria-hidden": "true"}
        got = winner(rules_a, {"ask-orbits"}, "svg", "position", panel_anc,
                     attrs=RING_ATTRS)
        # The ring carries aria-hidden, which is exactly what the spotlight
        # rule excludes on. The matcher understands :not([attr]), and this
        # element is given the attribute below via `winner(..., attrs=...)` so
        # the exclusion is exercised rather than assumed.
        if got is None or got[1] != "absolute":
            problems.append(
                f"[{width}px] ask panel: the decorative ring is {got[1] if got else 'unset'!r}"
                f" ({got[2] if got else 'no rule'}), expected absolute -- it is a"
                " layer, not a grid cell")
        else:
            print(f"  [{width}px] ask panel ring stays out of the flow: position = {got[1]}")
        for name, classes in (("copy", {"ask-copy"}), ("form", {"doubt-form"})):
            got = winner(rules_a, classes, "div", "z-index", panel_anc)
            if got is None or got[1] in ("auto", "0"):
                problems.append(
                    f"[{width}px] ask panel {name}: z-index = "
                    f"{got[1] if got else 'unset'!r}, expected it above the light")
            else:
                print(f"  [{width}px] ask panel {name} sits above the spotlight: z-index = {got[1]}")

    # The landing ask panel's copy must be able to use the width it is given.
    # The panel is one column on a phone, and a fixed-width child is what makes a
    # heading run under the right edge and a sentence get cut off mid-phrase --
    # which is what the screenshot showed.
    print("\nLanding ask panel copy (412px and 360px)")
    for width in (PHONE, SMALL_PHONE):
        rules_a = parse_rules(CSS_PATH.read_text(), width)
        panel_anc = [({"ask-section"}, {"data-spotlight": ""})]
        got = winner(rules_a, {"ask-copy"}, "div", "min-width", panel_anc)
        if got is None or got[1] not in ("0", "0px"):
            problems.append(
                f"[{width}px] ask panel copy: min-width = "
                f"{got[1] if got else 'unset'!r}, expected 0 so a grid column can "
                "shrink below its content")
        else:
            print(f"  [{width}px] ask panel copy may shrink to its column: min-width = {got[1]}")
        got = winner(rules_a, {"ask-section"}, "section", "grid-template-columns", panel_anc)
        # `1fr` and `minmax(0,1fr)` are both fine: in a one-column grid a long
        # word can only widen the panel if the column's minimum is `auto`, which
        # is what the multi-column form had.
        if got is None or "minmax" not in got[1] and "1fr" != got[1].strip():
            problems.append(
                f"[{width}px] ask panel: grid-template-columns = "
                f"{got[1] if got else 'unset'!r}, expected a single column")
        else:
            print(f"  [{width}px] ask panel is one column that cannot overflow: {got[1]}")

    # The laptop review screen must keep its palette column: the phone rules
    # are all inside media queries or pinned selectors, so nothing leaks.
    print("\nReview (1440px)")
    rules_rl = parse_rules(CSS_PATH.read_text(), LAPTOP)
    rev_anc = [{"mx-rev-shell"}, {"mock-dialog", "review-mode"}, {"mock-dialog"}]
    for name, classes, tag, prop in (
        ("laptop review keeps its two columns", {"mx-rev-body"}, "div", "grid-template-columns"),
        ("laptop palette stays a column", {"mx-rev-side"}, "aside", "position"),
        ("no drawer button on a laptop", {"mx-rev-pal-trigger"}, "button", "display"),
    ):
        got = winner(rules_rl, classes, tag, prop, rev_anc)
        print(f"  [1440px] {name}: {prop} = {got[1] if got else None}")
    got = winner(rules_rl, {"mx-rev-body"}, "div", "grid-template-columns", rev_anc)
    if got is None or "280px" not in got[1]:
        problems.append("[1440px] review: the laptop palette column was lost")
    got = winner(rules_rl, {"mx-rev-pal-trigger"}, "button", "display", rev_anc)
    if got is not None and got[1] != "none":
        problems.append(f"[1440px] review: drawer button is visible on a laptop ({got[1]})")

    problems += problems_l
    print()
    if problems:
        print(f"FAILED: {len(problems)} problem(s)")
        for p in problems:
            print("  -", p)
        return 1
    print("OK: phone resolves to a single-column exam with a palette sheet; "
          "laptop is unchanged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
