#!/usr/bin/env python3
"""Reconcile a daily task list against the submissions registry.

Usage: python3 reconcile.py registry.jsonl today.jsonl > out.csv
Output columns: ref,decision,reason
  duplicate      -> ref already present in registry with a final status
  already_seen   -> second+ occurrence inside today's file
  new            -> ref can be worked now (first time seen)
"""
import csv, json, sys

FINAL = {"sukses", "menunggu", "DITOLAK"}


def load(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def main():
    registry = {r["ref"]: r.get("status", "") for r in load(sys.argv[1])}
    seen_today = set()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["ref", "decision", "reason"])
    for r in load(sys.argv[2]):
        ref = r["ref"]
        if ref in seen_today:
            out.writerow([ref, "already_seen", "repeat in today's batch"])
            continue
        seen_today.add(ref)
        if registry.get(ref) in FINAL:
            out.writerow([ref, "duplicate", "registry status=" + registry[ref]])
        else:
            out.writerow([ref, "new", "not in registry"])


if __name__ == "__main__":
    main()
