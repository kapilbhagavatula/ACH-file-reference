#!/usr/bin/env python3
"""Decode and validate Nacha ACH records using data/record_layouts.json.

Usage:
  python ach_tool.py decode  < file.ach      # field-by-field breakdown of every record
  python ach_tool.py validate < file.ach     # structural checks (VR-### rule IDs)
Directional tool only — see the disclaimer in references/00_START_HERE.md.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from achlib import LAYOUTS, validate


def kind(line, sec):
    t = line[:1]
    if t == "1": return "FH"
    if t == "5": return "BH"
    if t == "6": return {"WEB": "ED_WEB_TEL", "TEL": "ED_WEB_TEL", "CIE": "ED_CIE_MTE", "MTE": "ED_CIE_MTE"}.get(sec, "ED_PPD_CCD")
    if t == "7": return {"99": "AD99", "98": "AD98"}.get(line[1:3], "AD05")
    if t == "8": return "BC"
    if t == "9": return "PAD" if line == "9" * 94 else "FC"
    return None


def decode(lines):
    sec = ""
    for n, raw in enumerate(lines, 1):
        line = raw.ljust(94)
        if line[:1] == "5":
            sec = line[50:53]
        k = kind(line, sec)
        if not k:
            print(f"\nLine {n}: unknown record type '{line[:1]}'"); continue
        r = LAYOUTS[k]
        print(f"\nLine {n}: {r['title']} ({k})" + ("" if len(raw) == 94 else f"  [LENGTH {len(raw)} ≠ 94]"))
        if k == "PAD":
            continue
        for f in r["fields"]:
            v = line[f["start"] - 1:f["end"]]
            print(f"  {f['id']:<14} {f['positions']:>6}  {f['name'][:42]:<42} [{v}]")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("decode", "validate"):
        print(__doc__); sys.exit(1)
    lines = [l.rstrip("\r\n") for l in sys.stdin if l.strip("\r\n")]
    if sys.argv[1] == "decode":
        decode(lines)
    else:
        f = validate(lines)
        print("No findings." if not f else "\n".join(f"{r}: {m}" for r, m in f))


if __name__ == "__main__":
    main()
