# Creative Cut · December 2026 content pack

**Status: complete, all 20 pass QA, awaiting Hemant's review. Nothing has been published or scheduled.**

| | Count | Folder |
|---|---|---|
| Carousels (1080×1350, 5–8 slides) | 10 | `carousels/C01…C10-*` |
| Stories (1080×1920) | 5 | `stories/S01…S05-*` |
| Static feed posts (1080×1350) | 5 | `static/P01…P05-*` |

Markets: **US / English** (C04 C05 C06 C08 C09 P01 P02 P03 P05 S04 S05, posting 12:00 ET) and **India / Hinglish** (C01 C02 C03 C07 C10 S01 S02 S03 P04, posting 19:30 IST).

## Each post folder
`slide-01.png …` upload in order · `post.html` editable source (open in Chrome; edit text in `content.json` and run `scripts/run_month.py build 2026-12` to re-render) · `caption.txt` · `alt-text.txt` (one line per slide) · `sticker.txt` + `guide.png` (stories: sticker copy, placement and safe zones) · `qa.json` · `content.json`.

## Plan and research
- `plan/calendar.csv`: publishing order 4–30 Dec, times, market, timely flags, review notes
- `plan/ideas.csv`: 26 scored ideas (fit 25 / momentum 20 / save-share 20 / proof 20 / originality 15), 20 selected, 6 rejected with reasons
- `research/summary.md`: real research counts, trends, tools, saturated angles, opportunities, visual references
- `research/claims.csv`: 43 claims with status · `research/sources.md`: sources per post · `research/shortlist.csv`: 84 videos vs creator normal
- `state.json` / `run-log.json`: pipeline state and history · `pack-index.csv`: one row per deliverable

## Before publishing (review notes)
1. C09: run the 5 expressions in AE once (syntax checked, not executed here).
2. C05 / S04: confirm Blender 5.3 items against blender.org (blocked from here; secondary-only items are labelled "reported").
3. S05 / C06 / C08: confirm teaser-offer capacity and the link sticker URL.
4. C10: confirm the plugin-origin story is accurate in your words.
5. C07: decide whether to disclose the AI pipeline (BTS post).
6. Replace assumed posting times once Instagram Insights are available.
