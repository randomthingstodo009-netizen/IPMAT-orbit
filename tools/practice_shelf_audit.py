#!/usr/bin/env python3
"""Coverage, PYQ-calibration and replacement-key checks for the practice shelf.

The bank contains more than 6,000 live questions and the three practice streams
are assembled from different generated and imported inventories. This gate makes
coverage explicit before applying the same mechanical rigor measure to each
stream's own PYQ baseline; it also independently re-solves the upgraded items.

Run: python3 tools/practice_shelf_audit.py
"""
from __future__ import annotations

import itertools
import json
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bank_standard as bs
import rohtak_standard as rs

EXPECTED_STREAMS = {"QA": 2821, "VARC": 367, "LRDI": 62}
EXPECTED_REFERENCES = {"QA": 2821, "VARC": 381, "LRDI": 62}
EXPECTED_RECORDS = {"QA": 110, "VARC": 30, "LRDI": 7}

CAT_DUMP = r'''
const fs=require("fs"),vm=require("vm");
const ctx={window:{ORBIT_MOCK_DATA:{papers:[],topics:[],bank:{},patterns:{},sources:[],practice:[]}}};
vm.createContext(ctx);
for(const f of ["src/mock-data.js","src/cat-pyq-data.js"])
  vm.runInContext(fs.readFileSync(f,"utf8"),ctx,{filename:f});
const D=ctx.window.ORBIT_MOCK_DATA,B=D.bank,out=[];
for(const p of D.papers.filter(p=>/^cat-pyq-(2020|2021|2023|2024)/.test(p.id)))
  for(const s of p.sections||[]) for(const id of s.questionIds||[])
    if(B[id]) out.push({id,paper:p.id,section:s.key,q:B[id]});
console.log(JSON.stringify(out));
'''


def cat_pyqs():
    p = subprocess.run(["node", "-e", CAT_DUMP], cwd=ROOT, capture_output=True,
                       text=True, check=True)
    return json.loads(p.stdout)


def shelf_inventory(data):
    by_stream = defaultdict(list)
    record_counts = Counter()
    for stream in data.get("practice") or []:
        name = stream.get("stream")
        for group in stream.get("groups") or []:
            for record in group.get("items") or []:
                record_counts[name] += 1
                for section in record.get("sections") or []:
                    by_stream[name].extend(section.get("questionIds") or [])
    return by_stream, record_counts


def check_replacements(bank):
    expected = {
        "nsx-dig-m1-q04": "170", "nsx-dig-m1-q05": "98",
        "nsx-dig-m1-q09": "8", "nsx-dig-m1-q13": "7",
        "nsx-dig-m1-q18": "40", "nsx-dig-m1-q19": "42",
        "nsx-pri-m1-q01": "360", "nsx-pri-m1-q02": "22",
        "nsx-pri-m1-q03": "16", "nsx-pri-m1-q04": "32",
        "nsx-pri-m1-q07": "48", "nsx-pri-m1-q10": "144",
        "nsx-pri-m1-q17": "4", "nsx-pri-m1-q20": "7",
        "varc-vocab-m1-q01": "qualified",
        "varc-vocab-m1-q04": "bell the cat",
        "varc-vocab-m1-q06": "damning with faint praise",
        "varc-vocab-m1-q07": "frugal",
        "lrdi-circ-m1-q01": "T", "lrdi-circ-m1-q02": "S",
        "lrdi-circ-m1-q03": "P and U", "lrdi-circ-m1-q04": "V and W",
        "lrdi-circ-m1-q05": "2", "lrdi-circ-m1-q06": "Position 6",
        "lrdi-circ-m1-q07": "W", "lrdi-circ-m1-q08": "V is immediately clockwise of T.",
    }
    for qid, answer in expected.items():
        assert qid in bank, f"replacement missing: {qid}"
        q = bank[qid]
        assert q.get("prompt"), f"empty prompt: {qid}"
        assert q.get("explanation"), f"missing rationale: {qid}"
        assert isinstance(q.get("answer"), int), f"non-MCQ replacement: {qid}"
        assert q["options"][q["answer"]] == answer, (
            f"{qid}: key {q['options'][q['answer']]!r} != independently expected {answer!r}")

    # Exhaustive independent solve of all eight-person circular arrangement.
    people = "QRSTUVW"
    valid = []
    for perm in itertools.permutations(people):
        seats = "P" + "".join(perm)
        pos = {person: seats.index(person) for person in seats}
        if pos["T"] != 4:
            continue
        if pos["R"] != 7:
            continue
        if pos["S"] != (pos["U"] + 2) % 8:
            continue
        if (pos["Q"] - pos["R"]) % 8 in (1, 7):
            continue
        if (pos["V"] - pos["W"]) % 8 == 4:
            continue
        if (pos["U"] - pos["T"]) % 8 in (1, 7):
            continue
        valid.append(seats)
    assert set(valid) == {"PUQSTVWR", "PUQSTWVR"}, valid

    # Independent enumeration for the short combinatorial / divisibility keys.
    assert sum(1 for a in range(1, 7) for b in range(7) for c in range(7)
               for d in range(7) if a + b + c + d == 10) == 170
    assert sum(1 for a in range(1, 7) for b in range(7) for c in range(7)
               if (a * 49 + b * 7 + c) % 3 == 0) == 98
    assert sum(1 for a in range(1, 8) for b in range(8) for c in range(8)
               if a + b + c == 9) == 40
    assert sum(1 for digs in itertools.combinations(range(1, 10), 4)
               if sum(digs) % 3 == 0) == 42
    assert (pow(7, 2026, 13) + pow(3, 2026, 13)) % 13 == 7
    assert next(base for base in range(5, 20)
                if 2 * base**2 - 2 == 126) == 8
    assert next(base for base in range(7, 20)
                if base**2 - 3 * base + 3 == 31) == 7

    # Divisor-count and restricted-divisor keys, enumerated independently.
    def divisor_count(n):
        return sum(n % d == 0 for d in range(1, n + 1))
    assert sum(divisor_count(n) == 4 for n in range(1, 101)) == 32
    assert sum(divisor_count(n) == 3 for n in range(1, 101)) == 4
    assert next(n for n in range(1, 1000) if divisor_count(n) == 15) == 144
    exponent_pairs = [(a, b) for a in range(1, 20) for b in range(1, 20)
                      if (2 * a + 1) * (2 * b + 1) == 45]
    assert max((a + 1) * (b + 1) for a, b in exponent_pairs) == 16
    assert sum(1 for a in range(4, 11) for b in range(2, 6)
               if not (a >= 8 and b >= 4)) == 22
    assert next(n for n in range(72, 10000, 72) if divisor_count(n) == 24) == 360
    assert sum(1 for a in range(2, 6) for b in range(1, 5)
               for c in range(3) if a >= 2) == 48
    return len(expected)


def normal_section(section):
    if section in ("qa", "qa-mcq", "qa-sa"):
        return "qa"
    if section in ("lr", "dilr"):
        return "lr"
    if section == "varc":
        return "varc"
    return section


def summarize(items, section):
    scores = [rs.rigor(q, section) for q in items]
    if not scores:
        return None
    return {
        "n": len(scores),
        "median": statistics.median(scores),
        "p25": statistics.quantiles(scores, n=4, method="inclusive")[0],
        "hard": sum(s >= rs.HARD_CUT[section] for s in scores) / len(scores),
        "easy": sum(s <= rs.EASY_CUT[section] for s in scores) / len(scores),
    }


def main():
    data = bs.load()
    bank = data["bank"]
    by_stream, records = shelf_inventory(data)
    assert set(by_stream) == set(EXPECTED_STREAMS), set(by_stream)
    for stream, expected in EXPECTED_STREAMS.items():
        ids = by_stream[stream]
        unique = set(ids)
        assert len(ids) == EXPECTED_REFERENCES[stream], (
            f"{stream}: {len(ids)} shelf references, expected {EXPECTED_REFERENCES[stream]}")
        assert records[stream] == EXPECTED_RECORDS[stream], (
            f"{stream}: {records[stream]} exercise records, expected {EXPECTED_RECORDS[stream]}")
        assert len(unique) == expected, f"{stream}: {len(unique)} unique ids, expected {expected}"
        assert all(qid in bank for qid in unique), f"missing bank item in {stream}"
    assert set(bank) >= set().union(*(set(ids) for ids in by_stream.values()))

    replacement_count = check_replacements(bank)

    pyqs = []
    for paper in data.get("papers") or []:
        if not str(paper.get("id", "")).startswith("indore-py-"):
            continue
        for section in paper.get("sections") or []:
            for qid in section.get("questionIds") or []:
                if qid in bank:
                    pyqs.append({"id": qid, "paper": paper["id"],
                                 "section": section.get("key"), "q": bank[qid]})
    cat = cat_pyqs()

    real = defaultdict(list)
    for item in pyqs:
        key = normal_section(item["section"])
        if key in ("qa", "varc"):
            real[("Indore", key)].append(item["q"])
    for item in cat:
        key = normal_section(item["section"])
        if key in ("qa", "varc", "lr") and item["q"].get("void") is not True:
            real[("CAT", key)].append(item["q"])

    shelf_stats = {}
    for stream, key in (("QA", "qa"), ("VARC", "varc"), ("LRDI", "lr")):
        shelf_stats[key] = summarize([bank[qid] for qid in by_stream[stream]], key)

    print("Practice-shelf audit: complete question-ID coverage")
    total = 0
    for stream in ("QA", "VARC", "LRDI"):
        refs = len(by_stream[stream]); n = len(set(by_stream[stream])); total += n
        print(f"  {stream:4s}: {records[stream]:3d} exercise records, "
              f"{n:4d} unique questions ({refs} shelf references)")
    print(f"  Total: {total} unique shelf questions; {replacement_count} targeted items key-checked")
    print("\nRigor calibration (same mechanical measure, kept separate by exam/section)")
    for key, stream in (("qa", "QA"), ("varc", "VARC"), ("lr", "LRDI")):
        s = shelf_stats[key]
        print(f"  shelf {stream:4s}: n={s['n']:4d} median={s['median']:4.1f} "
              f"easy={s['easy']:.0%} hard={s['hard']:.0%}")
        for exam in ("Indore", "CAT"):
            base = summarize(real.get((exam, key), []), key)
            if base:
                print(f"  {exam:6s} {key.upper():4s}: n={base['n']:4d} "
                      f"median={base['median']:4.1f} easy={base['easy']:.0%} "
                      f"hard={base['hard']:.0%}")
    assert len(cat) > 0, "CAT PYQ bank was not loaded"
    print("\nCoverage and replacement-answer checks passed.")


if __name__ == "__main__":
    main()
