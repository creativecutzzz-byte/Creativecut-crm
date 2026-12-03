#!/usr/bin/env python3
"""Compare shortlisted videos with each creator's normal performance.

Usage: channel_baseline.py <youtube.jsonl> <ids.txt> <out.json>
For each video id, loads the creator's /videos page (latest ~30 uploads),
computes the creator's median views/day for uploads aged 3-120 days, and reports
the shortlisted video's multiple of that baseline. Missing data is labelled.
"""
import json, re, statistics as st, sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import harvest_youtube as h


def channel_uploads(url):
    d = h.initial_data(h.fetch(url.rstrip("/") + "/videos"))
    out = []
    for l in h.renderers(d, "lockupViewModel"):
        s = json.dumps(l)
        vid = l.get("contentId")
        v = re.search(r'"content": "([\d.,]+\s?[KMB]?(?: views?)?)"', s)
        a = re.search(r'"content": "([^"]*? ago)"', s)
        if vid and v and a:
            out.append({"id": vid, "views": h.views(v.group(1)), "age_days": h.age_days(a.group(1))})
    return out


def main():
    rows = {json.loads(l)["id"]: json.loads(l) for l in open(sys.argv[1])}
    ids = [i.strip() for i in open(sys.argv[2]) if i.strip()]
    chans = {rows[i]["channel_url"] for i in ids if i in rows and rows[i].get("channel_url")}
    with ThreadPoolExecutor(6) as ex:
        ups = dict(zip(chans, ex.map(channel_uploads, chans)))
    res = []
    for i in ids:
        r = rows.get(i)
        if not r:
            continue
        u = [x for x in ups.get(r.get("channel_url"), []) if x["age_days"] and 3 <= x["age_days"] <= 120 and x["views"] is not None and x["id"] != i]
        vpd = r["views"] / max(r["age_days"] or 1, 1) if r.get("views") is not None else None
        base = st.median(x["views"] / x["age_days"] for x in u) if len(u) >= 5 else None
        res.append({**r, "vpd": vpd, "channel_baseline_vpd": base, "baseline_n": len(u),
                    "vs_channel": round(vpd / base, 2) if vpd and base else None,
                    "confidence": "ok" if base else "low: fewer than 5 comparable uploads"})
    json.dump(res, open(sys.argv[3], "w"), indent=1)
    for r in res:
        print(f"{r['id']} x{r['vs_channel']} (n={r['baseline_n']}) {r['title'][:70]} | {r['channel']}")


if __name__ == "__main__":
    main()
