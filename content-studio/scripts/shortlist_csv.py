#!/usr/bin/env python3
"""shortlist_csv.py <baselines.json> <out.csv> <collected YYYY-MM-DD> [notes.json]
Turns creator-baseline results into the research shortlist table. notes.json maps video id ->
{"relevance": .., "takeaway": ..}; rows without notes are labelled 'not reviewed'."""
import csv, datetime, json, sys
rows = json.load(open(sys.argv[1])); out = sys.argv[2]
day = datetime.date.fromisoformat(sys.argv[3])
notes = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
with open(out, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["url", "approx_upload_date", "format", "hook_title", "channel", "niche_audience", "views", "views_per_day",
                "creator_baseline_views_per_day", "vs_creator_normal", "signal_confidence", "relevance_to_creative_cut", "practical_takeaway"])
    for r in sorted(rows, key=lambda r: -(r.get("vs_channel") or 0)):
        n = notes.get(r["id"], {})
        date = (day - datetime.timedelta(days=r["age_days"])).isoformat() + f" (±, from '{r['published']}')" if r.get("age_days") is not None else "unknown"
        w.writerow([r["url"], date, f"YouTube video ({r.get('length') or 'n/a'})", r["title"], r["channel"], r["niche"], r["views"],
                    round(r["vpd"]) if r.get("vpd") else "", round(r["channel_baseline_vpd"]) if r.get("channel_baseline_vpd") else "missing",
                    r.get("vs_channel") or "missing", r["confidence"], n.get("relevance", "not reviewed"), n.get("takeaway", "")])
print("rows", len(rows))
