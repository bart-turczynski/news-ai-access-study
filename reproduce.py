#!/usr/bin/env python3
"""Recompute the share of news domains that refused a research bot, by blocklist answer.

    python3 -I reproduce.py            print the results
    python3 -I reproduce.py --check    compare them with expected.txt; exit 1 on a difference
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def results():
    with open(ROOT / "data/raw/domaininfo-2026-11-10/answers.tsv", encoding="utf-8", newline="") as f:
        can_fetch = {r["name"]: r["can_fetch"] for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
                     if r["final"] == "TRUE"}
    with open(ROOT / "data/derived/bot-answers.csv", encoding="utf-8", newline="") as f:
        rows = [(can_fetch[r["root"]], r["answer"]) for r in csv.DictReader(f)]
    for label, want in [("on the blocklist", "FALSE"), ("not on the blocklist", "TRUE")]:
        group = [a for c, a in rows if c == want]
        refused, opened = group.count("enforced"), group.count("open")
        yield (f"{label}: {len(group)} domains, {refused + opened} with a clear answer, "
               f"{refused} refused or challenged the bot ({100 * refused / (refused + opened):.2f}%)")


if __name__ == "__main__":
    text = "\n".join(results()) + "\n"
    if sys.argv[1:] == ["--check"]:
        if text != (ROOT / "expected.txt").read_text(encoding="utf-8"):
            sys.exit("DIFFERENT from expected.txt; run without --check to see the results")
        print("OK: the results match expected.txt")
    else:
        sys.stdout.write(text)
