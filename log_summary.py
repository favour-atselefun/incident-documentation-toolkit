"""Summarise a security incident log by severity and status.

Usage:
    python3 log_summary.py sample-incidents.csv
"""

import csv
import sys
from collections import Counter


def summarise(path):
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    print(f"Total incidents: {len(rows)}")
    for field in ("severity", "status", "category"):
        counts = Counter(row[field] for row in rows)
        print(f"\nBy {field}:")
        for value, count in counts.most_common():
            print(f"  {value}: {count}")

    open_items = [row for row in rows if row["status"].lower() != "closed"]
    print(f"\nNot yet closed: {len(open_items)}")
    for row in open_items:
        print(f"  {row['id']} [{row['severity']}] {row['summary']}")


if __name__ == "__main__":
    summarise(sys.argv[1] if len(sys.argv) > 1 else "sample-incidents.csv")
