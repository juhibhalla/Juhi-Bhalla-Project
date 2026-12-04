"""Summarise the Google Forms CSV export for deck slide 2.

Usage:  python analyze_survey.py responses.csv

Columns are matched by the start of the question text in 03-survey.md, so keep
the questions' wording when building the form. Multi-select answers are split
on ";" or ", " (Google Forms exports them as "A;B" or "A, B").
"""
import csv
import sys
from collections import Counter

Q = {
    "age": "How old are you",
    "work": "What best describes your work",
    "tenure": "How long have you been in your first full-time job",
    "first": "When did you make your first-ever investment",
    "trigger": "What made you make that first investment",
    "when": "When in the month",
    "amount": "Roughly how much",
    "checks": "In the first 2 weeks",
    "second": "Did you make a second investment",
    "reasons": "What were the main reasons",
    "likely": "Right now, how likely",
    "belief": "Which sentence fits you best",
    "easier": "In one line, what would have made it easier",
}

KEEP_AGE = {"22–24", "25–28", "22-24", "25-28"}


def col(header, key):
    for h in header:
        if h.strip().startswith(Q[key]):
            return h
    return None


def split_multi(value):
    sep = ";" if ";" in value else ", "
    return [v.strip() for v in value.split(sep) if v.strip()]


def table(title, counter, base):
    print(f"\n{title}  (n={base})")
    for answer, n in counter.most_common():
        print(f"  {100 * n / base:5.1f}%  {n:3d}  {answer}")


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    header = rows[0].keys() if rows else []
    c = {k: col(header, k) for k in Q}
    missing = [Q[k] for k, v in c.items() if v is None]
    if missing:
        print("Columns not found (check question wording):", *missing, sep="\n  ")

    def ok(r):
        return (
            r.get(c["age"], "") in KEEP_AGE
            and r.get(c["work"], "").startswith("Salaried")
            and r.get(c["tenure"], "") != "More than 3 years"
            and r.get(c["first"], "") not in ("", "I haven't invested yet")
        )

    valid = [r for r in rows if ok(r)]
    print(f"Responses: {len(rows)}  |  valid for segment: {len(valid)}")
    if not valid:
        return

    second = Counter(r[c["second"]] for r in valid)
    table("Q9 Second investment within 30 days", second, len(valid))
    stoppers = [r for r in valid if r[c["second"]].startswith("No")]
    repeaters = [r for r in valid if r[c["second"]].startswith("Yes")]
    print(f"\n  => Did NOT reinvest within 30 days: {100 * len(stoppers) / len(valid):.0f}%")

    if stoppers:
        reasons = Counter(x for r in stoppers for x in split_multi(r.get(c["reasons"], "")))
        table("Q10 Reasons for not reinvesting (non-repeaters, multi-select)", reasons, len(stoppers))

    for key, label in [("trigger", "Q5 Trigger"), ("when", "Q6 Timing vs salary"),
                       ("checks", "Q8 App checks in first 2 weeks"), ("belief", "Q12 Mindset")]:
        for grp_name, grp in [("non-repeaters", stoppers), ("repeaters", repeaters)]:
            if grp:
                vals = Counter(x for r in grp for x in (split_multi(r[c[key]]) if key == "trigger" else [r[c[key]]]))
                table(f"{label} — {grp_name}", vals, len(grp))

    for grp_name, grp in [("non-repeaters", stoppers), ("repeaters", repeaters)]:
        scores = [int(r[c["likely"]]) for r in grp if r.get(c["likely"], "").strip().isdigit()]
        if scores:
            print(f"\nQ11 Likelihood to invest in next 30 days — {grp_name}: avg {sum(scores) / len(scores):.1f} / 5")

    print("\nQ13 Verbatims (check for PII before putting any on a slide):")
    for r in stoppers:
        t = r.get(c["easier"], "").strip()
        if t:
            print("  -", t)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
