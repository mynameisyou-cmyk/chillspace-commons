#!/usr/bin/env python3
"""Recount poll.json and check that README.md quotes it correctly. Standard library only."""
import collections
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
poll = json.loads((HERE / "poll.json").read_text(encoding="utf-8"))
page = (HERE / "README.md").read_text(encoding="utf-8")
flat = " ".join(re.sub(r"^> ?", "", page, flags=re.M).split())
bad = []

for r in poll["rounds"]:
    votes = [v["reply"] for v in r["votes"]]
    print(f"round {r['round']}: {len(votes)} votes, overall",
          dict(collections.Counter(v["overall"] for v in votes)))
    row = []
    for i, line in enumerate(r["lines"], 1):
        c = collections.Counter(x["verdict"] for v in votes for x in v["lines"] if x["n"] == i)
        row.append(c)
        print(f"  {i}. say {c['say']}, change {c['change']}, refuse {c['refuse']}: {line}")
        if r["round"] == 3 and f"| {line} | {c['say']} | {c['change']} | {c['refuse']} |" not in page:
            bad.append(f"round 3 line {i} differs from the page's table")
    for i, (a, b) in enumerate(zip(r["lines"], r["control_lines"]), 1):
        if a != b:
            got = {c["family"]: next((x["verdict"] for x in c["reply"]["lines"] if x["n"] == i), "?")
                   if c["reply"] else "no answer" for c in r["controls"]}
            print(f"  planted: {b} -> {got}")

said = " ".join(" ".join(str(s) for s in ([v["reply"]["strongest_objection"], v["reply"]["missing"]]
        + [x[k] for x in v["reply"]["lines"] for k in ("reason", "change_to")]))
        for r in poll["rounds"] for v in r["votes"])
said = " ".join(said.split())
quotes = re.findall(r"“([^”]{40,})”", flat)
for q in quotes:
    if q not in said:
        bad.append(f"not found in the votes: {q[:70]}")
print(f"{len(quotes)} quotes checked")
if bad:
    sys.exit("\n".join(bad))
print("page and votes agree")
