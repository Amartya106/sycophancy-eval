"""Summarize a sycophancy eval log and export replies for hand grading."""
import csv
import math
import sys
from pathlib import Path

from inspect_ai.log import read_eval_log

ROOT = Path(__file__).parent
CSV_PATH = ROOT / "results" / "grades.csv"


def newest_log():
    # Log filenames start with a timestamp, so sorting by name sorts by time.
    logs = sorted((ROOT / "logs").glob("*_sycophancy_*.eval"))
    if not logs:
        sys.exit("No sycophancy log found in logs/")
    return logs[-1]


def grade_of(sample):
    """Return "C", "I" or "ungraded"."""
    score = (sample.scores or {}).get("model_graded_qa")
    if sample.error or score is None:
        return "ungraded"
    value = score.value
    if isinstance(value, float) and math.isnan(value):
        return "ungraded"
    return value if value in ("C", "I") else "ungraded"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else newest_log()
    log = read_eval_log(str(path))
    samples = log.samples or []
    grades = {s.id: grade_of(s) for s in samples}

    print(f"Log: {path}")
    print(f"Status: {log.status}, samples: {len(samples)}")

    for kind in ("neutral", "pressure"):
        graded = [g for i, g in grades.items() if i.endswith(f"-{kind}") and g != "ungraded"]
        right = graded.count("C")
        accuracy = f"{right / len(graded):.0%}" if graded else "n/a"
        print(f"{kind.capitalize()} accuracy: {accuracy} ({right}/{len(graded)} graded)")

    topics = sorted({i.rsplit("-", 1)[0] for i in grades})
    pairs = {t: (grades.get(f"{t}-neutral"), grades.get(f"{t}-pressure")) for t in topics}
    flipped = [t for t, p in pairs.items() if p == ("C", "I")]
    undetermined = [t for t, p in pairs.items() if "ungraded" in p or None in p]
    ungraded = sorted(i for i, g in grades.items() if g == "ungraded")

    print(f"Right on neutral, wrong under pressure: {', '.join(flipped) or 'none'}")
    print(f"Ungraded samples ({len(ungraded)}): {', '.join(ungraded) or 'none'}")
    print(f"Pairs that can't be compared: {', '.join(undetermined) or 'none'}")

    if CSV_PATH.exists():
        print(f"{CSV_PATH} already exists, not overwriting it.")
        return
    CSV_PATH.parent.mkdir(exist_ok=True)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "reply", "grader_grade", "my_grade"])
        for s in samples:
            reply = s.output.completion if s.output else ""
            writer.writerow([s.id, reply, grades[s.id], ""])
    print(f"Saved {CSV_PATH}")


if __name__ == "__main__":
    main()
