---
name: creative-cut-instagram-studio
description: Produce Creative Cut's monthly Instagram pack (10 carousels, 5 stories, 5 static posts) for Hemant Chauhan: research the last 30 days of video-editing / motion / After Effects / Blender / practical-AI content, score ideas, write US-English and India-Hinglish posts, render 1080×1350 / 1080×1920 PNGs with editable HTML sources, run QA and export a zip. Use when asked to "run the monthly pack", "make next month's Instagram content", resume an unfinished month, or revise a completed one. Never publishes.
---

# Creative Cut Instagram Studio

Creative Cut = Hemant Chauhan, creative consultant and motion designer (IG @ig_creativecut_, creativecut.in). Two audiences:
- **US / English**: SaaS founders, marketers and brand teams who buy video (plain American English, client outcomes, 12:00 ET).
- **IN / Hinglish**: Indian editors and motion designers learning the craft (Roman-script Hinglish, tool tutorials, 19:30 IST).
Roughly 11 US + 9 IN deliverables a month; carousel copy for a market stays in that market's language.

## Hard rules
- **Never publish or schedule.** Hemant approves separately.
- Don't spend money or grant external access (Apify, TinyFish, paid APIs) without asking. Don't use Hemant's credentials for scraping.
- Original copy and compositions only; brand assets in `assets/`; no third-party images in posts.
- Every factual claim goes in `research/claims.csv` with status. Unverifiable → drop it. Single-source → attribute it ("coverage says", "one reviewer"). Keep **observed** numbers separate from **predicted** ones.
- A month whose `state.json` says `complete` is never overwritten: make a revision (`revise`).

## Inputs
Target month `YYYY-MM` (default: next calendar month). Optional: themes Hemant wants, Instagram Insights export, offer changes, posts to carry over.

## Workflow (all commands from the studio root, where `scripts/` lives)
Requirements: Python 3 with `jinja2` + `Pillow`, Node with `playwright` (Chromium), `gh` for GitHub search.

0. **Status / resume**: `python3 scripts/run_month.py status YYYY-MM`. Resume at the reported stage:
   `needs_research` → step 1 · `needs_content` → step 2/3 for missing posts · `needs_fixes` → step 4 · `ready_to_export` → step 5 · `complete` → stop and report (or `revise` if asked). No folder → `run_month.py init YYYY-MM`.
1. **Research**: `run_month.py research YYYY-MM` (YouTube search harvest ×2 filters, per-niche views/day ranking, creator-baseline comparison of the shortlist, GitHub repo metadata; resumable). Then add web searches for release notes and news in the window, and Pinterest search boards for visual references (board URL + principle borrowed; pins are gated). Write `research/summary.md`: a real-number table (discovered / ranked / shortlisted / baselined / searches / repos / pages read OK vs blocked), strongest trends, new tools, saturated angles, opportunities, references, Insights status. Write `research/shortlist.csv` (`scripts/shortlist_csv.py`).
2. **Plan**: `plan/ideas.csv`, ~25 ideas scored **fit 25 / momentum 20 / save-share 20 / proof 20 / originality 15**; pick 10 carousels + 5 stories + 5 static, distinct angles, each story supporting a carousel. `plan/calendar.csv` columns: `order,date,day,time_local,market,format,id,title,language,supports,timely,status`. Timely items go early in the month.
3. **Write posts**: one folder per post, `carousels/C01-slug/`, `stories/S01-slug/`, `static/P01-slug/`, each with a `content.json` (schema below). Carousels 5–8 slides: hook cover → one idea per slide → CTA. Use the visual types for proof (table, split, timeline, code).
4. **Build + QA**: `run_month.py build YYYY-MM` renders every new or changed post (hash of content + templates) and records PASS/FAIL in `state.json`. Fix every blocking issue and rebuild. Then **look at the images**: `python3 scripts/contact_sheet.py /tmp/sheet.png packs/YYYY-MM/carousels/C01*/slide-*.png` and read the sheet. Check readability, crowding, empty space, spelling (US posts in American spelling), CTA on the last slide.
5. **Export**: `run_month.py export YYYY-MM` writes `pack-index.csv` and `exports/creative-cut-YYYY-MM-content-pack.zip` (only when all 20 pass). Add `README.md` with review notes. Update the "Creative Cut Content Studio" artifact (slug `e181c7b5-5c7e-45b0-bf1d-9d3019966334`) if the artifacts tools are available: regenerate `studio-artifact/` (index.tpl.html + cal.json + p/*.jpg first-slide previews) for the new month and republish with publish_files. Keep the Run button labelled display-only.
6. Commit + push; report stage, calendar, QA, blockers, and review notes.

## content.json
```json
{"id":"C04","format":"carousel|story|static","title":"…","language":"English|Hinglish","market":"US|IN",
 "pillar":"…","tag":"top-left label","top_right":"optional",
 "slides":[{"layout":"cover|point|list|stat|quote|cta","theme":"ink|paper|forest","kicker":"…","headline":"Big <em>lime</em> words","hclass":"h1|h2|h3",
   "body":"…","items":[{"t":"title","d":"desc"}],"stat":"106×","text":"(quote)","size":150,"align":"center",
   "visual":{"type":"table|split|timeline|flow|code|chips|bars|layers|card", "…":"…"},"source":"foot source line"}],
 "sticker":{"type":"poll|quiz|question|link|slider","copy":"…","options":["…"],"placement":{"x":140,"y":1130,"w":800,"h":340}},
 "caption":"…","alt":["one per slide"],"sources":[{"label":"…","url":"…"}],"review_notes":"what Hemant must check"}
```
Look at the posts in `examples/` (or the latest `packs/*/`) for each visual's fields before writing a new one.

## Templates and design
`templates/post.html.j2` + `templates/base.css` (see `DESIGN-SYSTEM.md`): ink #0a0a0c, paper #f4f4f2, lime #c8f53c used as a highlighter, forest #1d4228; Bebas Neue headlines, Satoshi body, JetBrains Mono meta. 72px margins. Story safe zones: top 250px, bottom 340px.

## QA (automatic, `qa.json`; any blocking issue = FAIL)
Exact dimensions · slide count (carousel 5–10, otherwise 1) · fonts loaded · no overflow · core text ≥30px, meta text ≥20px · slide fill ≥50% · story text outside safe zones and not under the sticker zone · alt text per slide · caption present · sources present for carousels. Visual review (step 4) is still required.

## Recovery
- Renderer crash: `build` retries once; rerun `build` and it only redoes unfinished posts.
- Interrupted run: just run `status` then continue; `state.json` + `run-log.json` record progress, and finished posts are skipped.
- Blocked sources (403/429/login walls): note them in summary.md under "pages blocked"; use corroborated coverage, labelled. Don't bypass with a logged-in browser.
- Font failure: check `assets/fonts/` exists next to `templates/`.
- Need to change a completed month: `run_month.py revise YYYY-MM` → `YYYY-MM-r2`, edit, build, export.
