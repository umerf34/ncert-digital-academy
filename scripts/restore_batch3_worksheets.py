#!/usr/bin/env python3
"""Restore the checked Batch 3 worksheet fills after the chapter builders run."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILLS = {
    "C10-MATH-CH01": (["Euclid's lemma writes a = bq + r with 0 ≤ r < ___.", "HCF(12, 18) = ___.", "LCM(12, 18) = ___."], ["b", "6", "36"]),
    "C10-MATH-CH02": (["The sum of zeroes of x² − 5x + 6 is ___.", "The product of those zeroes is ___.", "The zero of 2x + 4 is ___."], ["5", "6", "−2"]),
    "C10-MATH-CH03": (["x + y = 5 and x − y = 1 give x = ___.", "For that pair, y = ___.", "Parallel distinct lines have ___ solution."], ["3", "2", "no"]),
    "C10-MATH-CH04": (["The discriminant of x² − 5x + 6 = 0 is ___.", "Its roots are 2 and ___.", "If D < 0 there are ___ real roots."], ["1", "3", "no"]),
    "C10-MATH-CH05": (["The common difference of 3, 7, 11 is ___.", "The 10th term is ___.", "The sum of the first 10 terms is ___."], ["4", "39", "210"]),
    "C10-MATH-CH06": (["If DE ∥ BC, AD = 2, DB = 4 and AE = 3, then EC = ___.", "A side ratio of 2 gives an area ratio of ___.", "BPT needs DE ___ BC."], ["6", "4", "parallel to"]),
    "C10-MATH-CH07": (["The distance from (0, 0) to (3, 4) is ___.", "The midpoint of (0, 0) and (4, 6) is (___ , 3).", "The origin is (___ , 0)."], ["5", "2", "0"]),
}


def main():
    for cid, (questions, answers) in FILLS.items():
        path = ROOT / "content" / cid / "chapter.json"
        data = json.loads(path.read_text())
        for level in data["worksheet"].values():
            level["fill"] = questions
            level["short"] = [data["solved_examples"][0]["q"]]
            level["numerical"] = [data["solved_examples"][min(1, len(data["solved_examples"]) - 1)]["q"]]
            level["application"] = [data["applications"][0]]
        data["fill_answers"] = {key: answers for key in ("basic", "intermediate", "advanced")}
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        print("restored worksheet", cid)


if __name__ == "__main__":
    main()
