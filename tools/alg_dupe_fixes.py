"""Replacement items for the 13 algebra drills that repeated inside a subtopic.

The auditor's cross-drill duplicate rule found these: the tail of each subtopic
Mock 01 was re-used as part of Mock 02 for inequalities, logs and functions, so
a student working both mocks met the same question twice.

Each replacement pairs a new prompt with new options, because the auditor
re-derives every algebra answer from the prompt text; changing an answer
without changing the prompt is exactly what it is there to catch. Every prompt
below is evaluated by `tools.algebra_text.derive_value` at build time, and the
builder refuses to write an item whose keyed option disagrees with that
independent derivation or whose options are not distinct.

Run with `--check` to validate without writing.
"""
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_text import derive_value  # noqa: E402

EXPL = "Key Concept: {c}\nStep-by-Step Solution: {s}\nShortcut: {sh}\nExam Trap: {t}"

ITEMS = []


def add(qid, prompt, opts, key, concept, steps, shortcut, trap):
    ITEMS.append(dict(id=qid, prompt=prompt, opts=opts, key=key,
                      explanation=EXPL.format(c=concept, s=steps, sh=shortcut, t=trap)))


def fmt(value):
    """Render a derived value the way it appears in an option."""
    if isinstance(value, float) and abs(value - round(value)) < 1e-9:
        value = int(round(value))
    return str(value)


# ====================================================================== #
# Inequalities & Modulus -- Mock 02
# ====================================================================== #
add("alg-ineq-m2-q17",
    "For how many integer values of p is x² + px + 64 non-negative for every real x?",
    ["31", "33", "35", "37"], 1,
    "A monic quadratic is non-negative for every real x exactly when its discriminant is at most zero.",
    "The discriminant is p² − 4 × 64 = p² − 256, so the condition is |p| ≤ 16. The integers "
    "−16 through 16 inclusive number 33.",
    "When the constant is a perfect square k² = 64, the count of valid p is 4k + 1 = 33.",
    "Using D < 0 and dropping p = ±16, where D = 0 and the quadratic is still non-negative.",
    )

add("alg-ineq-m2-q18",
    "For how many integer values of p is x² + px + 81 non-negative for every real x?",
    ["37", "35", "39", "41"], 0,
    "A monic quadratic is non-negative for every real x exactly when its discriminant is at most zero.",
    "The discriminant is p² − 4 × 81 = p² − 324, so the condition is |p| ≤ 18. That admits "
    "−18 through 18 inclusive, which is 37 integers.",
    "With a perfect-square constant k² = 81 the count is 4k + 1 = 37, where k = 9.",
    "Counting only strictly interior values and answering 35.",
    )

# ====================================================================== #
# Logs, Surds & Indices -- Mock 02
# ====================================================================== #
add("alg-log-m2-q02",
    "Simplify log₂(64) + log₃(81).",
    ["7", "8", "9", "10"], 3,
    "log_a(b) is the exponent that turns a into b, so write each argument as a power of its own base.",
    "64 = 2⁶, so log₂(64) = 6. 81 = 3⁴, so log₃(81) = 4. The sum is 6 + 4 = 10.",
    "Powers to know by heart: 2¹⁰ = 1024 and 3⁴ = 81, so these two logs are 6 and 4.",
    "Multiplying 6 × 4 = 24 instead of adding, which confuses this with a chain of logs.",
    )

add("alg-log-m2-q16",
    "If log₂(log₃ x) = 0, find x.",
    ["0", "1", "3", "9"], 2,
    "Unwrap the logarithms from the outside in; a logarithm equal to zero means its argument is 1.",
    "log₂(log₃ x) = 0 gives log₃ x = 2⁰ = 1, and log₃ x = 1 gives x = 3¹ = 3.",
    "An outer log of 0 always leaves the inner log equal to 1, whose argument is the base itself.",
    "Answering 0 because the right-hand side is 0, although 0 is not in any logarithm's domain.",
    )

add("alg-log-m2-q19",
    "Simplify log₂(8) + log₅(25).",
    ["4", "5", "6", "7"], 1,
    "log_a(b) is the exponent that turns a into b.",
    "8 = 2³ so log₂(8) = 3, and 25 = 5² so log₅(25) = 2. Their sum is 5.",
    "Read the exponent straight off: 2³ = 8 and 5² = 25.",
    "Forgetting that a repeated multiplication such as 5 × 5 = 25 is a single squaring, not a fifth power.",
    )

add("alg-log-m2-q11",
    "Let t = 2ˣ. If 2⁽²ˣ⁾ − 10·2ˣ + 16 = 0 and 2ˣ > 3, find 2ˣ.",
    ["2", "4", "6", "8"], 3,
    "Substituting t = 2ˣ turns the equation into a quadratic in t.",
    "With t = 2ˣ the equation reads t² − 10t + 16 = 0, so (t − 2)(t − 8) = 0 and t = 2 or t = 8. "
    "The condition 2ˣ > 3 eliminates t = 2, leaving 2ˣ = 8.",
    "2 and 8 multiply to 16 and add to 10; factor by inspection.",
    "Keeping t = 2 by overlooking the inequality 2ˣ > 3.",
    )

add("alg-log-m2-q22",
    "Simplify log₃(27) + log₂(16).",
    ["5", "6", "7", "9"], 2,
    "Read each logarithm as the exponent that produces its argument.",
    "27 = 3³ so log₃(27) = 3, and 16 = 2⁴ so log₂(16) = 4. The sum is 3 + 4 = 7.",
    "3³ = 27 and 2⁴ = 16 are worth memorising.",
    "Multiplying 3 × 4 = 12, which is not even offered and signals the wrong operation.",
    )

add("alg-log-m2-q17",
    "Simplify log₂(32) + log₄(64).",
    ["7", "8", "9", "11"], 1,
    "Each logarithm needs its argument written as a power of its own base, and the bases may differ.",
    "32 = 2⁵ so log₂(32) = 5, and 64 = 4³ so log₄(64) = 3. The sum is 5 + 3 = 8.",
    "For log₄(64), ask what power of 4 gives 64; doubling the exponent of 2 is a quick check.",
    "Using base 2 for the second term and writing log₂(64) = 6, which gives 11.",
    )

add("alg-log-m2-q18",
    "Simplify log₂(16) + log₃(243).",
    ["7", "8", "9", "12"], 2,
    "Each logarithm is the exponent that turns its base into its argument.",
    "16 = 2⁴ so log₂(16) = 4, and 243 = 3⁵ so log₃(243) = 5. The sum is 4 + 5 = 9.",
    "3⁵ = 243 is the standard fifth power to recognise.",
    "Reading 243 as a power of 2, or multiplying 4 × 5 = 20.",
    )

add("alg-log-m2-q20",
    "Simplify log₅(125) + log₂(64).",
    ["7", "8", "9", "10"], 2,
    "Read each logarithm as the exponent that produces its argument.",
    "125 = 5³ so log₅(125) = 3, and 64 = 2⁶ so log₂(64) = 6. The sum is 3 + 6 = 9.",
    "5³ = 125 and 2⁶ = 64 are both worth knowing on sight.",
    "Answering 6, keeping only the larger term.",
    )

# ====================================================================== #
# Functions & Extrema -- Mock 02
# ====================================================================== #
add("alg-fun-m2-q11",
    "For x>0, find the minimum value of x² + 36/x².",
    ["6", "9", "12", "18"], 2,
    "By AM–GM, x² + k²/x² ≥ 2k for x > 0, with equality when x² = k.",
    "x² + 36/x² ≥ 2√(x² · 36/x²) = 2√36 = 12, attained at x = √6.",
    "x² + k²/x² has minimum 2k, so the answer is twice the square root of the constant.",
    "Answering √6, the position of the minimum, rather than the minimum itself.",
    )

add("alg-fun-m2-q12",
    "For x>0, find the minimum value of x² + 49/x².",
    ["7", "14", "24.5", "49"], 1,
    "By AM–GM, x² + k²/x² ≥ 2k for x > 0, with equality when x² = k.",
    "x² + 49/x² ≥ 2√49 = 14, attained at x = √7.",
    "x² + k²/x² has minimum 2k.",
    "Halving the constant (24.5) instead of doubling its square root.",
    )

add("alg-fun-m2-q13",
    "For x>0, find the minimum value of x² + 64/x².",
    ["8", "16", "32", "64"], 1,
    "By AM–GM, x² + k²/x² ≥ 2k for x > 0, with equality when x² = k.",
    "x² + 64/x² ≥ 2√64 = 16, attained at x = 8.",
    "x² + k²/x² has minimum 2k, so twice the square root of the constant.",
    "Answering 8, the point where the minimum occurs, instead of 16.",
    )

add("alg-fun-m2-q14",
    "For x>0, find the minimum value of x² + 100/x².",
    ["10", "20", "50", "100"], 1,
    "By AM–GM, x² + k²/x² ≥ 2k for x > 0, with equality when x² = k.",
    "x² + 100/x² ≥ 2√100 = 20, attained at x = 10.",
    "x² + k²/x² has minimum 2k.",
    "Halving 100 to get 50, which is the arithmetic-mean value of the two terms, not the minimum.",
    )

add("alg-fun-m2-q15",
    "For x>0, find the minimum value of x² + 144/x².",
    ["12", "24", "72", "144"], 1,
    "By AM–GM, x² + k²/x² ≥ 2k for x > 0, with equality when x² = k.",
    "x² + 144/x² ≥ 2√144 = 24, attained at x = 12.",
    "x² + k²/x² has minimum 2k.",
    "Answering 12, the position of the minimum.",
    )


# ------------------------------------------------------------------ build --- #
def build(spec):
    opts = spec["opts"]
    key = spec["key"]
    if len(opts) != 4:
        raise SystemExit(f"{spec['id']}: needs exactly 4 options")
    if len({str(o) for o in opts}) != 4:
        raise SystemExit(f"{spec['id']}: duplicate options {opts}")
    if not 0 <= key < 4:
        raise SystemExit(f"{spec['id']}: key out of range")

    derived = derive_value(spec["prompt"])
    if derived is None:
        raise SystemExit(f"{spec['id']}: the solver cannot derive this prompt: {spec['prompt']!r}")
    if fmt(derived) != str(opts[key]):
        raise SystemExit(
            f"{spec['id']}: keyed option {opts[key]!r} but the solver derives {fmt(derived)}")
    return {"prompt": spec["prompt"], "options": opts, "answer": key,
            "explanation": spec["explanation"]}


def main(argv):
    built = {}
    for spec in ITEMS:
        if spec["id"] in built:
            raise SystemExit(f"duplicate id in this file: {spec['id']}")
        built[spec["id"]] = build(spec)
    print(f"{len(built)} algebra replacements validated against the solver")
    if "--check" in argv:
        return
    path = "src/mock-data.js"
    src = open(path).read()
    start, end = src.index("{"), src.rindex("}") + 1
    data = json.loads(src[start:end])
    for qid, fields in built.items():
        if qid not in data["bank"]:
            raise SystemExit(f"{qid} missing")
        data["bank"][qid].update(fields)
    open(path, "w").write(src[:start] + json.dumps(data, ensure_ascii=False, indent=2) + src[end:])
    print(f"wrote {path}")


if __name__ == "__main__":
    main(sys.argv[1:])
