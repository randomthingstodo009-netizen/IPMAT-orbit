"""Games and tournaments — the 2026 block this set was missing.

The 2026 Quant section carried one games-and-tournaments item (tagged as such in
the question-by-question breakdown), and 2025 carried a three-question logic set
on group formation. Neither is a school-topic question: the candidate has to
read a table of results and enforce that a tournament's points are consistent
with wins, draws and losses. That is a different skill from solving a quadratic,
and a paper that leaves it out is not the 2026 paper.

Everything is computed from the round-robin results, never asserted, and the
distractors are the standard misreadings: forgetting that a win is worth three,
treating goals for as points, and counting a draw as a win for both sides.
"""
from __future__ import annotations

from fractions import Fraction

# Each table is a completed single round-robin: every pair played once.
# Row: (team, [goals for, goals against]) per match against the others in order.
LEAGUES = [
    {
        "teams": ["Asha", "Bela", "Chetan", "Divya"],
        # goals[i][j] = goals scored by i against j
        "goals": [
            [0, 2, 1, 3],
            [1, 0, 1, 2],
            [0, 0, 0, 1],
            [0, 1, 2, 0],
        ],
        "points": {"win": 3, "draw": 1, "loss": 0},
    },
    {
        "teams": ["Fiza", "Gaurav", "Hina", "Imran"],
        "goals": [
            [0, 1, 1, 0],
            [2, 0, 0, 3],
            [1, 2, 0, 0],
            [1, 1, 2, 0],
        ],
        "points": {"win": 2, "draw": 1, "loss": 0},
    },
    {
        "teams": ["Jaya", "Kiran", "Lata", "Mohan"],
        "goals": [
            [0, 0, 2, 0],
            [3, 0, 1, 1],
            [0, 1, 0, 1],
            [0, 0, 0, 0],
        ],
        "points": {"win": 3, "draw": 0, "loss": 0},
    },
    # A fourth league, appended so the first three keep their positions. The
    # three shipped mocks read entries 0, 1 and 2 and must keep doing so; the
    # fourth paper reads entry 3 through the explicit map below.
    {
        # The one league whose top scorer is NOT the team that finished first,
        # which is what makes paper 6's "most goals" question a real question
        # rather than a restatement of "who finished first". In the first
        # version of this table Neha led on both, so the item's stated trap --
        # "giving the team that finished first instead of the top scorer" --
        # named its own answer, and a candidate who fell for it scored the mark.
        # Ojas scores most (7 goals); Pooja finishes first (7 points).
        "teams": ["Neha", "Ojas", "Pooja", "Ravi"],
        "goals": [
            [0, 2, 0, 2],
            [3, 0, 2, 2],
            [0, 3, 0, 3],
            [3, 0, 2, 0],
        ],
        "points": {"win": 3, "draw": 1, "loss": 0},
    },
]


def _table(league):
    """Return per-team (won, drawn, lost, gf, ga, points) from the results."""
    teams = league["teams"]
    g = league["goals"]
    w, d, l = league["points"]["win"], league["points"]["draw"], league["points"]["loss"]
    n = len(teams)
    out = {}
    for i, t in enumerate(teams):
        won = drawn = lost = gf = ga = 0
        for j in range(n):
            if i == j:
                continue
            gf += g[i][j]
            ga += g[j][i]
            if g[i][j] > g[j][i]:
                won += 1
            elif g[i][j] == g[j][i]:
                drawn += 1
            else:
                lost += 1
        out[t] = {"won": won, "drawn": drawn, "lost": lost,
                  "gf": gf, "ga": ga, "points": won * w + drawn * d + lost * l}
    return out


def _table_text(league, stats):
    """A markdown-ish table the prompt can carry as plain text."""
    teams = league["teams"]
    head = "Team | Won | Drawn | Lost | Goals for | Goals against | Points"
    lines = [head, "--- | --- | --- | --- | --- | --- | ---"]
    for t in teams:
        s = stats[t]
        lines.append(f"{t} | {s['won']} | {s['drawn']} | {s['lost']} | "
                     f"{s['gf']} | {s['ga']} | {s['points']}")
    return "\n".join(lines)


def games_item(paper: int):
    """One games-and-tournaments MCQ for the given paper (1-based)."""
    # An explicit map, not a modulo: papers 1, 2 and 3 read entries 0, 1 and 2
    # and that is what shipped, so a fourth paper has to be routed to entry 3 by
    # hand. A modulo alone wrapped it back onto entry 0.
    league = LEAGUES[{1: 0, 2: 1, 3: 2, 6: 3}[paper]]
    stats = _table(league)
    teams = league["teams"]
    table = _table_text(league, stats)
    w = league["points"]["win"]

    top = max(teams, key=lambda t: (stats[t]["points"], stats[t]["gf"] - stats[t]["ga"]))
    best_ga = min(teams, key=lambda t: stats[t]["ga"])

    # The question rotates by paper so three mocks do not ask the same thing.
    # Which of the three shapes this paper asks. Rotated on the paper index so
    # the three mocks differ, and chosen so that a shape which needs a drawn
    # match is never paired with a league that has none.
    import itertools
    drew = sum(1 for i in range(len(teams)) for j in range(i + 1, len(teams))
               if league["goals"][i][j] == league["goals"][j][i])
    # Explicit, not a rotation. Papers 1, 2 and 3 ask "points won by the leaders",
    # "which team finished first" and "how many matches were drawn". Paper 6 asks
    # "which side scored most": a different column of the same table, and the one
    # question none of the three shipped papers puts to the candidate.
    shape = ({1: "points", 2: "leader", 3: "draws", 6: "goals"}[paper]
             if paper in (1, 2, 3, 6) else
             ("draws" if drew else "leader"))
    if shape == "points":
        key = stats[top]["points"]
        prompt = (f"Four teams played a single round robin, so each pair met "
                  f"once. A win is worth {w} points and a draw 1. The results "
                  f"give this table:\n\n{table}\n\nWhat is the total number of "
                  f"points won by the team that finished first?")
        dists = [key + w, key - 1, stats[top]["gf"]]
        expl = (f"The table already carries the points column: {top} finished "
                f"first on {key} points, from {stats[top]['won']} wins and "
                f"{stats[top]['drawn']} draws. Note what the column is not: it "
                f"is not goals for, which is {stats[top]['gf']}, and the "
                f"difference between the two is the whole reason a league "
                f"table is drawn up.")
        trap = f"Reading goals for ({stats[top]['gf']}) as points."
        topic = "Games & Tournaments"
        difficulty = "Easy"
    elif shape == "leader":
        key = top
        prompt = (f"Four teams played a single round robin. A win is worth {w} "
                  f"points and a draw 1. The results give this table:\n\n{table}"
                  f"\n\nWhich team finished first?")
        dists = [t for t in teams if t != top][:3]
        expl = (f"Rank by the points column: {top} has {stats[top]['points']}, "
                f"against " + ", ".join(f"{t} {stats[t]['points']}" for t in teams
                                        if t != top) +
                f". Goal difference only separates teams level on points, and "
                f"no two teams here are level.")
        trap = "Ranking by goals for instead of points."
        topic = "Games & Tournaments"
        difficulty = "Easy"
    elif shape == "goals":
        # Which side scored most across the round robin. The goals-for column
        # answers it; the points column does not, and a side can top one without
        # topping the other -- which is what makes this a different question from
        # paper 2's "which team finished first", not a rephrasing of it.
        key = max(teams, key=lambda t: stats[t]["gf"])
        prompt = (f"Four teams played a single round robin, so each pair met "
                  f"once. A win is worth {w} points and a draw 1. The results "
                  f"give this table:\n\n{table}\n\nWhich team scored the "
                  f"most goals in the tournament?")
        dists = [t for t in teams if t != key]
        assert len(dists) == 3, (key, dists)
        expl = (f"Read the goals-for column: {key} scored {stats[key]['gf']}, "
                f"against " + ", ".join(f"{t} {stats[t]['gf']}" for t in teams
                                        if t != key) +
                f". The points column is a different question -- the team that "
                f"finished first is {top}, on {stats[top]['points']} points, and "
                f"a side can lead on points without scoring most goals.")
        trap = f"Giving {top}, who finished first on points, instead of the top scorer."
        topic = "Games & Tournaments"
        difficulty = "Easy"
    else:
        # Count the drawn matches. Always well defined, and it cannot collapse
        # to zero the way "points after removing draws" did for a side that had
        # won nothing -- that produced a key of 0 with 0 among the distractors.
        n = len(teams)
        key = sum(1 for i in range(n) for j in range(i + 1, n)
                  if league["goals"][i][j] == league["goals"][j][i])
        played = n * (n - 1) // 2
        prompt = (f"Four teams played a single round robin, so each pair met "
                  f"once. A win is worth {w} points and a draw 1. The results "
                  f"give this table:\n\n{table}\n\nHow many of the "
                  f"{played} matches were drawn?")
        drawn_pairs = [f"{teams[i]} {league['goals'][i][j]}-{league['goals'][j][i]} {teams[j]}"
                       for i in range(n) for j in range(i + 1, n)
                       if league["goals"][i][j] == league["goals"][j][i]]
        dists = [d for d in (key + 1, key + 2, played - key, max(0, key - 1))
                 if d != key][:3]
        expl = (f"A draw is a match in which both sides scored the same, so read "
                f"the results off the draws column rather than the points: "
                f"{', '.join(drawn_pairs) or 'none'} -- {key} of the {played} "
                f"matches. Summing the drawn column gives {2 * key}, which "
                f"counts each draw once for each team.")
        trap = f"Answering {2 * key}, from adding the Drawn column down."
        topic = "Games & Tournaments"
        difficulty = "Moderate"

    from qa_mcq_extra import _mcq
    return _mcq(topic, prompt, key, dists,
                expl, "Points, not goals: the table's last column settles the ranking.",
                trap, difficulty, paper)


def statsset(paper: int):
    """Three short answers on one small data set: mean, median, and a shift.

    The 2026 short-answer section opened with a three-question set on mean and
    median, sharing one data set. Every answer is computed from the numbers.
    """
    # Three data sets, one per paper, each with an integer mean and an integer
    # median so the answers are typeable rather than fractions.
    SETS = [
        [11, 12, 14, 15, 15, 15, 18, 20],
        [21, 22, 24, 25, 25, 25, 28, 30],
        [31, 32, 34, 35, 35, 35, 38, 40],
        # A fourth set, appended after the three that shipped. Paper 6 used to
        # land back on the first one, so its mean-and-median pair reprinted the
        # stems of paper 1's pair word for word.
        [41, 42, 44, 45, 45, 45, 48, 50],
    ]
    base = SETS[{1: 0, 2: 1, 3: 2, 6: 3}[paper]]
    data = sorted(base)
    n = len(data)
    total = sum(data)
    mean = Fraction(total, n)
    med = Fraction(data[n // 2 - 1] + data[n // 2], 2) if n % 2 == 0 else Fraction(data[n // 2])
    assert mean.denominator == 1, (data, mean)
    assert med.denominator == 1, (data, med)
    mode = max(set(data), key=data.count)

    shared = ("The attendance figures, in hundreds, for the eight sessions of a "
              "workshop were " + ", ".join(str(x) for x in base) + ".")

    items = []
    # 1. the mean
    items.append({
        "topic": "Statistics",
        "difficulty": "Easy",
        "prompt": shared + " What was the mean attendance, in hundreds?",
        "answerText": str(int(mean)),
        "explanation": (f"The total is {' + '.join(str(x) for x in base)} = "
                        f"{total}, and there are {n} sessions, so the mean is "
                        f"{total}/{n} = {int(mean)}. A common slip is to divide "
                        f"by seven, counting the distinct values rather than "
                        f"the sessions."),
        "shortcut": "Mean = total over count; count the readings, not the distinct values.",
        "trap": "Dividing by the number of distinct figures.",
    })
    # 2. the median
    items.append({
        "topic": "Statistics",
        "difficulty": "Moderate",
        "prompt": (shared + " What was the median attendance, in hundreds?"),
        "answerText": (str(int(med)) if med.denominator == 1 else f"{med.numerator}/{med.denominator}"),
        "explanation": (f"In order the figures are {', '.join(str(x) for x in data)}. "
                        f"With {n} readings the median is the average of the "
                        f"{n // 2}th and {n // 2 + 1}th, which are "
                        f"{data[n // 2 - 1]} and {data[n // 2]}, so the median "
                        f"is {med}. The mean is {mean}, and the two differ "
                        f"because one high reading pulls the mean up."),
        "shortcut": "Sort first; with an even count the median is the middle pair's average.",
        "trap": "Quoting the mean, or the middle value of the unsorted list.",
    })
    # 3. a shift: what the mean becomes if one value changes
    delta = 8 * (1 + (paper - 1) % 2)      # a multiple of n, so the mean stays whole
    new_total = total + delta
    items.append({
        "topic": "Statistics",
        "difficulty": "Hard",
        "prompt": (shared + f" One figure was recorded wrongly: the lowest "
                   f"reading should have been {data[0] + delta}. What is the "
                   f"mean once it is corrected, in hundreds?"),
        "answerText": str(int(Fraction(new_total, n))) if Fraction(new_total, n).denominator == 1 else f"{Fraction(new_total, n).numerator}/{Fraction(new_total, n).denominator}",
        "explanation": (f"Correcting one reading adds {delta} to the total and "
                        f"leaves the count alone: {total} + {delta} = "
                        f"{new_total}, and {new_total}/{n} = "
                        f"{Fraction(new_total, n)}. Increasing the reading and "
                        f"then also increasing the mean by {delta} would count "
                        f"the change eight times."),
        "shortcut": "A change in one value moves the total, so the mean moves by that change divided by n.",
        "trap": f"Adding the full {delta} to the mean instead of {delta}/{n}.",
    })
    assert Fraction(new_total, n).denominator == 1, (new_total, n)
    return items
