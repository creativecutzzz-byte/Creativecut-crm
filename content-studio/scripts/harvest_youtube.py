#!/usr/bin/env python3
"""Harvest public YouTube search results (no login, no API key).

Usage: harvest_youtube.py <queries.txt> <out.jsonl> [--filter month|any]

Each line of queries.txt is "niche | query". Every result records title, channel,
views, relative upload age, duration and the query/niche that found it.
Re-running appends only videos not already in out.jsonl (resumable).
"""
import json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)", "Accept-Language": "en-US,en;q=0.9"}
FILTERS = {"month": "EgIIBA%3D%3D", "any": ""}


def fetch(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:  # network hiccup: back off and retry
            time.sleep(2 * (i + 1))
    return ""


def renderers(obj, key="videoRenderer"):
    out, stack = [], [obj]
    while stack:
        o = stack.pop()
        if isinstance(o, dict):
            if key in o:
                out.append(o[key])
            stack.extend(o.values())
        elif isinstance(o, list):
            stack.extend(o)
    return out


def initial_data(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html)
    return json.loads(m.group(1)) if m else {}


def views(text):
    if not text:
        return None
    t = text.replace(",", "").lower()
    m = re.search(r"([\d.]+)\s*([kmb]?)", t)
    if not m:
        return 0 if "no views" in t else None
    n = float(m.group(1)) * {"k": 1e3, "m": 1e6, "b": 1e9, "": 1}[m.group(2)]
    return int(n)


def age_days(text):
    """'3w ago', '9 days ago', '2mo ago', '1y ago', 'Streamed 5h ago' -> approx days."""
    if not text:
        return None
    m = re.search(r"(\d+)\s*(seconds?|s\b|minutes?|min|hours?|h\b|days?|d\b|weeks?|w\b|months?|mo|years?|y\b)", text)
    if not m:
        return None
    n, u = int(m.group(1)), m.group(2)
    unit = {"s": 0, "m": 0, "h": 0.04, "d": 1, "w": 7, "y": 365}
    if u.startswith("mo"):
        return n * 30
    if u.startswith("min"):
        return 0
    return n * unit[u[0]]


def parse(v):
    txt = lambda k: (v.get(k) or {}).get("simpleText") or "".join(r.get("text", "") for r in (v.get(k) or {}).get("runs", []))
    owner = (v.get("ownerText") or {}).get("runs", [{}])[0]
    nav = owner.get("navigationEndpoint", {}).get("browseEndpoint", {})
    return {
        "id": v.get("videoId"),
        "url": f"https://www.youtube.com/watch?v={v.get('videoId')}",
        "title": txt("title"),
        "channel": owner.get("text"),
        "channel_url": "https://www.youtube.com" + nav.get("canonicalBaseUrl", "") if nav.get("canonicalBaseUrl") else None,
        "views": views(txt("viewCountText")),
        "published": txt("publishedTimeText"),
        "age_days": age_days(txt("publishedTimeText")),
        "length": txt("lengthText"),
    }


def search(niche, query, flt):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query) + (f"&sp={FILTERS[flt]}" if FILTERS[flt] else "")
    rows = [parse(v) for v in renderers(initial_data(fetch(url)))]
    for r in rows:
        r.update(niche=niche, query=query, filter=flt)
    return rows


def main():
    qfile, out = sys.argv[1], sys.argv[2]
    flt = sys.argv[sys.argv.index("--filter") + 1] if "--filter" in sys.argv else "month"
    seen = set()
    try:
        for line in open(out):
            seen.add(json.loads(line)["id"])
    except FileNotFoundError:
        pass
    qs = [tuple(p.strip() for p in l.split("|", 1)) for l in open(qfile) if "|" in l and not l.startswith("#")]
    new = 0
    with ThreadPoolExecutor(6) as ex, open(out, "a") as f:
        for rows in ex.map(lambda q: search(q[0], q[1], flt), qs):
            for r in rows:
                if r["id"] and r["id"] not in seen:
                    seen.add(r["id"])
                    f.write(json.dumps(r) + "\n")
                    new += 1
    print(f"queries={len(qs)} new_videos={new} total_unique={len(seen)}")


if __name__ == "__main__":
    main()
