# Research summary — Creative Cut, December 2026

Collected 3 December 2026. Window: the last 30 days (≈ 3 Nov – 3 Dec 2026), with older material used only as a baseline or for primary documentation.

## What was actually researched (real numbers)

| Stage | Count | Notes |
|---|---|---|
| YouTube search pages loaded | 216 | 108 queries × 2 filters ("this month" and "any time") across 7 niches. Videos per niche: AI tools 759, After Effects 406, post-production 369, Premiere 324, Blender 277, motion 271, agentic AI 248 |
| **Videos discovered** (unique) | **2,654** | `raw/youtube.jsonl`: title, channel, views, upload age, length, query |
| Videos ≤31 days old, ranked by views/day against their niche's median | 1,563 | `scripts/analyze.py` |
| Videos shortlisted and compared with the creator's normal | 84 | Creator's last ~30 uploads (aged 3–120 days) loaded per channel; 68 with a usable baseline, 16 labelled low-confidence/missing (`raw/baselines.json`, `shortlist.csv`) |
| Web searches (news, release notes, surveys, repos) | 24 | roughly 9–18 result links each (≈ 230, estimated) |
| GitHub repositories inspected (stars, last push, license) | 45 | `raw/github.tsv`, GitHub REST API |
| Pinterest search boards reviewed visually | 8 | ≈ 200 pins seen; individual pin URLs are gated for logged-out visitors |
| Pages read directly | 6 OK, 7 blocked | OK: creativecut.in (home, /work, /about), tools.creativecut.in (+/captions), blog.google, support.google.com/flow, help.openai.com, openai.com/news. Blocked (403/429): Adobe helpx ×3, blender.org ×2, Instagram, Dribbble |
| **Claims register** (`claims.csv`) | **43** | 39 verified: 12 from own data or Creative Cut's own pages, 27 external (corroborated, search-indexed primary text, or clearly attributed vendor research/single reviews). 2 flagged for Hemant (AE expressions not executed in AE here; teaser offer capacity). 2 dropped as unverifiable |

The 100,000 ceiling was not approached: public, logged-out sources supported about 2,700 items this month. Instagram (login wall + HTTP 429) and Pinterest pin pages (gated) were the binding limits; no credentials were used. A browser-based fetch of Adobe's blocked help pages was attempted and refused by this workspace's permission policy, so Adobe facts rely on corroborated coverage.

## Observed performance (measured) vs predicted potential (judgement)

Everything in this section is **observed** from public view counts unless marked *predicted*.

### 1. Strongest verified trends

1. **Agentic AI inside creative apps is the breakout topic.** Titles containing "Claude" had a median of **2,141 views/day**, vs **82** for After Effects / Premiere / Blender / motion tutorials with no AI words (≈26×). Outliers versus their own creator's normal: *Claude + Blender for AI commercials* **106×**, *Claude + Blender MCP full tutorial* **57×**, *Claude + Blender full course* **12×**.
   - Caveat: sample is our 108 searches, several of which targeted these topics; it is not a random sample of YouTube.
2. **Tool-release explainers spike in the 3 weeks after Adobe MAX (10 Nov 2026) and Blender 5.3.** Blender's official 5.3 overview ran at **142×** the channel's normal; *Lumetri → Color Mode: where everything went* **25×**; *Premiere 2027 is finally here* **26×**; *All the After Effects 2027 updates* **7.7×**.
3. **Hindi/Hinglish AI-video education has huge reach.** "…kaise banaye" titles: median **13,321 views/day** (n=25). Hindi Claude editing setups: **4×** and **21.7×** creator normal.
4. **SaaS / UI motion is a live sub-niche for motion designers.** *5 Trendy SaaS Motion Graphics (AE)*: **8.6×** creator normal; *5 Trendy Motion Design Styles*: **24×**.

### 2. Relevant new tools, features and workflow changes

| Change | Status | Evidence quality |
|---|---|---|
| After Effects 27 (10 Nov 2026): AI Assistant (beta; expressions explain/write/fix, rename-safe), layers as 3D materials, Substance materials on 3D text/shapes, Auto-Save, PNG compression slider, Adobe Stock panel, Contour Paint | Shipping (AI Assistant beta, credits, admin-enabled on team plans) | Corroborated: CG Channel, ProVideo Coalition, Adobe Community, Digital Production, search-indexed helpx |
| Premiere 27: Color Mode out of beta; Lumetri Color **panel** retired, Lumetri **effect** kept; Live Ripple Edit can be turned off; Enhance Audio controls; 8 new effects; faster AI on NVIDIA RTX | Shipping | Corroborated: ProVideo Coalition, Premiere Pro Club, Videomaker, No Film School |
| Blender 5.3: native Gaussian splats, DLSS viewport denoiser (NVIDIA) | Shipping | Blender's official X post + official video; VSE ripple/OTIO, Loop Tools built-in, Vulkan default are secondary-only (labelled "reported") |
| MCP servers for AE / Premiere / Blender / Resolve; Adobe previewed an official local MCP at MAX 2026 | Community repos live; Adobe's own MCP timing unclear | GitHub metadata (primary); Adobe MCP via cut.pro, Memeburn |
| DaVinci Resolve 21.1 AI-assistant integration (Sep 2026) | Shipping | Blackmagic press release |
| Magnific Move (agentic motion graphics, late Oct 2026), Seedance 2.5 (Jul 2026; 4K Oct 2026), ComfyUI v0.46 (18 Nov 2026) | Shipping | Official blogs / changelogs |

### 3. Saturated angles and weak formats (with evidence)

- **Hype titles are crowded:** 47 "INSANE / crazy" titles and 27 money-claim titles in one month of our sample alone (median 3,255 and 1,895 views/day). They still draw views (*observed*) but compete on identical promises. For a consultant brand, *predicted* trust cost outweighs reach.
- **Faceless-channel / "$X per day with Claude"**: off-audience for Creative Cut, near-identical thumbnails and claims.
- **"Will AI replace editors?"** debates: many near-duplicate videos (e.g. *Claude Vs Video Editors: Is this the END?*, *Should you choose Video Editing as a Career after AI*), low originality.
- **Pure craft tutorials without a new angle** are the weakest bucket by views (median 82/day), though they remain the audience's core need.
- **"Tested / vs / review" titles underperform on YouTube views** (median 190/day, n=122). That is the honest finding. We still choose test-led posts on Instagram because the goal is saves and trust, not raw reach (*predicted*, to be validated with Insights).
- **Unverified "breaking AI news"**: Sora's shutdown and a Flow/Veo 3.1 retirement date appeared only in secondary blogs; no primary confirmation was found on openai.com, help.openai.com or Google's Flow help, so both were **dropped**.

### 4. Where Creative Cut can add something better

1. **Honest tests on real project files** (time saved, what broke, client-ready or not). Few creators do this; it matches the consultant positioning. → C01, C04, P03, the test promises in C02/C05.
2. **Safety and pipeline judgement** for agentic tools (MCP checks, client-file hygiene). → C04, C07.
3. **First-party proof**: Creative Captions (own AE plugin, Hinglish captions, local transcription), 43-project portfolio. → C10, P05.
4. **Client-side translation of AI trends** for SaaS/brand buyers in plain English (US market). → C06, C08, P01, P02, S05.
5. **Hinglish education on Adobe's November releases**, where Hindi coverage lags English. → C02, C03, S02, S03.

## Visual references (Pinterest, logged out)

Individual pin URLs are gated for logged-out visitors, so each reference is the search board URL plus the principle borrowed. Screenshots are in `references/` (internal reference only; nothing copied into posts).

| Board | URL | Principle borrowed |
|---|---|---|
| Instagram carousel editorial | https://www.pinterest.com/search/pins/?q=instagram%20carousel%20design%20editorial | Big condensed headline + short body, consistent top/bottom bars across slides, alternating dark/light slides for rhythm |
| UI motion dashboard (dark) | https://www.pinterest.com/search/pins/?q=ui%20motion%20design%20dashboard%20dark | One glowing focal metric on near-black; card hierarchy with a single accent colour |
| Swiss typography grid | https://www.pinterest.com/search/pins/?q=bold%20typography%20poster%20grid%20swiss | Hard left alignment, oversized numerals as image, generous negative space |
| Before/after layouts | https://www.pinterest.com/search/pins/?q=before%20after%20comparison%20layout%20design | Two-column split with the "after" card highlighted, the "before" muted/struck |
| Video editor timeline UI | https://www.pinterest.com/search/pins/?q=timeline%20ui%20video%20editor%20interface | Timeline lanes, coloured clips, red playhead as the explanatory device |
| Lime + black branding | https://www.pinterest.com/search/pins/?q=lime%20green%20black%20graphic%20design%20branding | Lime used sparingly as highlighter on black; never as large background |
| Editorial magazine minimal | https://www.pinterest.com/search/pins/?q=editorial%20layout%20magazine%20minimal | Kicker → headline → deck hierarchy, monospace meta labels |
| Infographic carousel (tech) | https://www.pinterest.com/search/pins/?q=infographic%20carousel%20tech | Numbered steps, one idea per slide, source line at the foot |

## Instagram Insights

Not available (no access was provided, and Creative Cut's public profile could not be read: HTTP 429/login wall). Rankings are **not** calibrated to Creative Cut's own audience. Posting times in the calendar are assumptions to replace once Insights are shared.
