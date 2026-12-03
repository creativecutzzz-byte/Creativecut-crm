#!/usr/bin/env python3
"""Rank harvested YouTube videos. Usage: analyze.py <youtube.jsonl> [max_age_days=31] [top=10]

Prints, per niche, the recent videos with the most views/day, plus each niche's
median so a "hit" is judged against similarly aged peers, not raw view counts.
"""
import collections, json, statistics as st, sys

path = sys.argv[1]
max_age = float(sys.argv[2]) if len(sys.argv) > 2 else 31
top = int(sys.argv[3]) if len(sys.argv) > 3 else 10
rows = [json.loads(l) for l in open(path)]
rec = [r for r in rows if r.get("age_days") is not None and r["age_days"] <= max_age and r.get("views") is not None]
for r in rec:
    r["vpd"] = r["views"] / max(r["age_days"], 1)
by = collections.defaultdict(list)
for r in rec:
    by[r["niche"]].append(r)
print(f"total={len(rows)} recent(<= {max_age:.0f}d)={len(rec)}")
for n, l in sorted(by.items()):
    l.sort(key=lambda r: -r["vpd"])
    med = st.median(r["vpd"] for r in l)
    print(f"\n## {n}  n={len(l)}  median views/day={med:.0f}")
    for r in l[:top]:
        print(f"  {r['vpd']:>8.0f}/d x{r['vpd']/max(med,1):>5.1f} {r['views']:>9} {r['published']:>7} | {r['title'][:78]} | {r['channel']} | {r['id']}")
