#!/usr/bin/env python3
"""One-off seed for the December 2026 pack: writes content.json for C02-C10, S02-S05, P02-P05.
Pilot items (C01, S01, P01) were authored directly. After seeding, edit each content.json, not this file.
Run with --force to overwrite existing content.json files."""
import json, os, sys

PACK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YT = lambda i: f"https://www.youtube.com/watch?v={i}"
FOOT = "#creativecut"

POSTS = {}

# ---------------------------------------------------------------- C02 After Effects 27
POSTS["carousels/C02-after-effects-27-updates"] = {
 "id": "C02", "format": "carousel", "language": "Hinglish", "pillar": "Editing / motion breakdown (tool update)",
 "title": "After Effects 27: 6 updates that change the workflow", "tag": "After Effects 27 · Nov 2026", "timely": True,
 "slides": [
  {"layout": "cover", "kicker": "Released 10 Nov 2026", "headline": "After Effects 27: <em>6 updates</em> jo workflow badalte hain",
   "sub": "Hype hata ke: kya daily kaam me farak dalega, kya abhi beta hai, aur update se pehle kya check karna hai."},
  {"layout": "point", "num": "01", "kicker": "AI Assistant · beta", "headline": "Expressions ab <em>samjha</em> bhi deta hai", "hclass": "h3",
   "body": "Expression ko plain language me padh ke batata hai, description se naya likhta hai, errors explain karta hai, aur layer rename karne pe references update karta hai.",
   "visual": {"type": "code", "code": "<span class=\"c\">// You: \"Explain this\"</span>\n<span class=\"k\">loopOut</span>(<span class=\"s\">\"pingpong\"</span>)\n<span class=\"c\">// AI: plays keyframes forward,\n// then backward, forever.</span>", "label": "Diagram · not a screenshot"},
   "source": "Adobe AI Assistant docs, via Adobe Community & CG Channel"},
  {"layout": "point", "num": "02", "kicker": "Advanced 3D renderer", "headline": "Layers ab <em>3D materials</em> ban sakte hain", "hclass": "h3",
   "body": "Animated precomp, solid, image ya video ko 3D object ka material banao. Matlab: UI animation comp seedha 3D phone ki screen pe.",
   "visual": {"type": "layers", "title": "Comp: Phone_Hero", "rows": [
     {"name": "Phone_Model.glb", "tag": "3D"}, {"name": "UI_Screen_Anim (precomp)", "tag": "MATERIAL", "on": True},
     {"name": "Key_Light", "tag": "LIGHT"}, {"name": "Camera_01", "tag": "CAM"}], "label": "Diagram · example setup"},
   "source": "CG Channel, Nov 2026"},
  {"layout": "point", "num": "03", "kicker": "3D text + shapes", "headline": "Substance materials on <em>3D text</em>", "hclass": "h2",
   "body": "3D text aur shape layers pe Substance 3D materials lagao. Chrome, metal ya plastic title ke liye ab har baar Blender/C4D jaane ki zarurat kam."},
  {"layout": "list", "kicker": "Chhote updates, daily kaam ke", "headline": "Ye 3 bhi miss mat karna", "items": [
     {"i": "04", "t": "Auto-Save recovery", "d": "Crash ke baad kaam jaldi wapas. Phir bhi apna incremental save habit mat chhodo."},
     {"i": "05", "t": "PNG export compression slider", "d": "Same lossless quality, file size vs export speed ka balance."},
     {"i": "06", "t": "Adobe Stock panel", "d": "Stock assets AE ke andar se, app switch kiye bina. (Plus naya Contour Paint effect.)"}],
   "source": "CG Channel; ProVideo Coalition AE Portal, Nov 2026"},
  {"layout": "list", "theme": "paper", "kicker": "Update karne se pehle", "headline": "Client project pe <em>seedha</em> mat jao", "items": [
     {"t": "Project ka backup lo", "d": "27 me save kiya file purane version me nahi khulega, assume karo."},
     {"t": "Plugins check karo", "d": "Third-party plugins ka AE 27 support confirm karo."},
     {"t": "AI changes blindly approve mat karo", "d": "Important files pe har expression change khud review karo."},
     {"t": "AI Assistant access", "d": "Beta hai, credits use karta hai; team plans pe admin enable karta hai."}],
   "source": "Digital Production review, 17 Nov 2026; Adobe Community"},
  {"layout": "cta", "kicker": "Mera next test", "headline": "Kaunsa pehle <em>test</em> karun?", "theme": "forest",
   "body": "Real client-style comp pe test karke time aur results share karunga.",
   "visual": {"type": "chips", "items": [{"t": "1 · AI Assistant", "on": True}, {"t": "2 · Layers as materials"}, {"t": "3 · Substance text"}, {"t": "4 · Auto-Save"}]},
   "action": "Comment karo: 1, 2, 3 ya 4"}
 ],
 "caption": "After Effects 27 (10 Nov 2026) me kaafi updates aaye. Ye 6 actually workflow badalte hain:\n\n1. AI Assistant (beta): expressions explain karta hai, likhta hai, errors dhoondhta hai\n2. Layers as 3D materials: precomp ko 3D object pe material banao\n3. Substance materials on 3D text & shapes\n4. Auto-Save recovery\n5. PNG export compression slider\n6. Adobe Stock panel (+ Contour Paint)\n\nUpdate se pehle: backup lo, plugins check karo, aur AI ke changes blindly approve mat karo.\n\nKaunsa pehle test karun? Comment me number likho 👇\n\nSources: Adobe AI Assistant docs, CG Channel, ProVideo Coalition, Digital Production.\n\n#aftereffects #motiondesign #motiongraphics #adobe #aitools " + FOOT,
 "alt": [
  "Cover: 'After Effects 27: 6 updates jo workflow badalte hain', released 10 November 2026.",
  "Update 1, AI Assistant beta: explains, writes and fixes expressions. Code diagram shows loopOut pingpong with a plain-language explanation.",
  "Update 2: layers as 3D materials. Diagram of a layer panel where an animated UI precomp is the material for a 3D phone model.",
  "Update 3: Substance 3D materials on 3D text and shape layers.",
  "Updates 4 to 6: Auto-Save recovery, PNG export compression slider, Adobe Stock panel.",
  "Light checklist before updating: back up projects, check plugins, review AI changes yourself, AI Assistant is beta and uses credits.",
  "Closing slide asking which update to test first, with four option chips and a comment prompt."],
 "sources": [
  {"label": "CG Channel — Adobe releases After Effects 27.0 (Nov 2026)", "url": "https://www.cgchannel.com/2026/11/adobe-releases-after-effects-27-0/"},
  {"label": "ProVideo Coalition — After Effects Portal, November 2026", "url": "https://www.provideocoalition.com/after-effects-portal-november-2026/"},
  {"label": "Adobe Community — New in AE 27.0: AI Assistant", "url": "https://community.adobe.com/announcements-527/new-in-ae-27-0-tidy-your-project-and-decode-expressions-with-the-after-effects-ai-assistant-1653284"},
  {"label": "Adobe Help — After Effects AI Assistant overview (search-indexed; direct fetch blocked)", "url": "https://helpx.adobe.com/after-effects/desktop/work-with-after-effects-ai-assistant/after-effects-ai-assistant-overview.html"},
  {"label": "Digital Production — After Effects 27 review (17 Nov 2026)", "url": "https://digitalproduction.com/2026/11/17/after-effects-27-an-ai-assistant-because-apparently-we-needed-one/"},
  {"label": "Jake In Motion — All the After Effects 2027 updates (7.7× creator normal)", "url": YT("RcNUE6lg3fE")}],
 "review_notes": "Adobe helpx pages returned 403 to automated fetch; features cross-checked across CG Channel, ProVideo Coalition, Adobe Community and search-indexed helpx text. 'Files saved in 27 won't open in older versions' is stated as a safe assumption, not an Adobe quote."}

# ---------------------------------------------------------------- C03 Premiere 27 Color Mode
POSTS["carousels/C03-premiere-27-color-mode"] = {
 "id": "C03", "format": "carousel", "language": "Hinglish", "pillar": "Editing breakdown (tool update)",
 "title": "Premiere 27: Lumetri panel retired, Color Mode explained", "tag": "Premiere 27 · Nov 2026", "timely": True,
 "slides": [
  {"layout": "cover", "kicker": "Premiere 27.0", "headline": "Lumetri panel <em>retire</em> ho gaya. Ab kya?",
   "sub": "Color Mode out of beta hai. Kya badla, kya missing hai, aur running projects ke saath safe upgrade kaise karein."},
  {"layout": "point", "kicker": "Kya badla", "headline": "Grading ab edit ke <em>bagal</em> me", "hclass": "h3",
   "body": "Color Mode ek naya grading workspace hai, edit timeline ke right next to. <b>Lumetri Color panel</b> retire hua hai, lekin <b>Lumetri effect</b> abhi bhi hai aur purane grades editable rehte hain.",
   "visual": {"type": "timeline", "title": "Sequence 01 · Color Mode", "ruler": ["00:00", "00:05", "00:10", "00:15"],
     "tracks": [{"name": "V2", "clips": [{"x": 30, "w": 22, "label": "Title", "color": "#9fd3ff"}]},
                {"name": "V1", "clips": [{"x": 0, "w": 30, "label": "A-cam  ✓ graded"}, {"x": 31, "w": 34, "label": "B-cam  ✓ graded"}, {"x": 66, "w": 34, "label": "A-cam", "color": "#3a3f42", "ink": True}]},
                {"name": "A1", "clips": [{"x": 0, "w": 100, "label": "VO + music", "color": "#2e5a3a", "ink": True}]}],
     "playhead": 70, "label": "Diagram · not a screenshot"},
   "source": "Adobe Premiere release notes (via ProVideo Coalition, Premiere Pro Club)"},
  {"layout": "point", "kicker": "26.x vs 27.0", "headline": "Kahan gaya kya", "hclass": "h2",
   "visual": {"type": "split",
     "left": {"label": "Pehle (26.x)", "items": ["Lumetri Color panel", "Basic grading, finishing ke liye Resolve export", "Grade = effect on clip"]},
     "right": {"label": "Ab (27.0)", "items": ["Color Mode workspace", "Zyada editors Premiere me hi finish kar sakte hain", "Lumetri effect still works, Properties me edit"]}},
   "source": "ProVideo Coalition; Videomaker; Premiere Pro Club"},
  {"layout": "list", "kicker": "Honest review", "headline": "Kya abhi <em>missing</em> hai", "items": [
     {"t": "RGB curves", "d": "ProVideo Coalition ke reviewer ne specifically RGB curves ko miss kiya."},
     {"t": "Pen tablet control", "d": "Adobe forum pe ek user report: Wacom ke saath controls bahut sensitive. (User report, sab pe lagu ho zaruri nahi.)"},
     {"t": "Resolve replacement?", "d": "Videomaker: Hollywood-level grading ke liye nahi, par zyada editors ke liye kaafi."}],
   "source": "ProVideo Coalition; Adobe Community thread; Videomaker"},
  {"layout": "point", "theme": "paper", "kicker": "Safe upgrade rule", "headline": "Running project? <em>26.x</em> me khatam karo", "hclass": "h3",
   "body": "Adobe khud kehta hai: jo project Lumetri pe heavily depend karta hai, use pehle Premiere 26.x me complete karo, phir naye projects Color Mode me shuru karo.",
   "after": "Creative Cloud app se purana version side-by-side install rakh sakte ho."},
  {"layout": "list", "kicker": "27.0 me aur kya", "headline": "Ye bhi note karo", "items": [
     {"t": "Enhance Audio: naye controls", "d": "Plus Separate Crosstalk (Premiere Pro Club)."},
     {"t": "Live Ripple Edit off kar sakte ho", "d": "Naya preference: ripple trim mouse chhodne ke baad update hota hai."},
     {"t": "8 naye effects", "d": "Bevel Alpha, Posterize, Zoom Blur aur aur bhi."},
     {"t": "NVIDIA RTX pe faster AI", "d": "Enhance Audio, Auto Reframe Windows + RTX pe tez."}],
   "source": "Adobe release notes via ProVideo Coalition & Premiere Pro Club"},
  {"layout": "cta", "theme": "forest", "kicker": "Next video aapke questions pe", "headline": "Color Mode me kya <em>confuse</em> kar raha hai?",
   "body": "Sabse common sawaalon pe screen-recorded breakdown banaunga.", "action": "Comment me apna sawaal likho"}
 ],
 "caption": "Premiere 27 me Lumetri Color panel retire ho gaya aur Color Mode out of beta aa gaya.\n\nShort version:\n• Grading ab edit timeline ke bagal me (Color Mode)\n• Lumetri effect abhi bhi kaam karta hai, purane grades editable\n• Missing: RGB curves (ProVideo Coalition review)\n• Running Lumetri-heavy project? Adobe ki salah: 26.x me khatam karo\n\nBonus: ab Live Ripple Edit off kar sakte ho, Enhance Audio ke naye controls, 8 naye effects.\n\nColor Mode me kya confuse kar raha hai? Comment karo, next breakdown unhi pe 👇\n\n#premierepro #videoediting #colorgrading #adobe #editingtips " + FOOT,
 "alt": [
  "Cover: 'Lumetri panel retire ho gaya. Ab kya?' about Premiere 27 Color Mode.",
  "Diagram of a Premiere timeline in Color Mode with graded A-cam and B-cam clips; text says Lumetri panel retired but Lumetri effect remains.",
  "Before and after comparison: Premiere 26.x with Lumetri panel versus 27.0 with Color Mode workspace.",
  "List of what's missing: RGB curves, pen tablet sensitivity (user report), not a full Resolve replacement.",
  "Light slide with the safe upgrade rule: finish Lumetri-heavy projects in 26.x first.",
  "Other 27.0 changes: Enhance Audio controls, option to turn off Live Ripple Edit, 8 new effects, faster AI on NVIDIA RTX.",
  "Closing slide asking what's confusing about Color Mode, with a comment prompt."],
 "sources": [
  {"label": "ProVideo Coalition — Adobe ships Premiere 27 with Color Mode", "url": "https://www.provideocoalition.com/adobe-ships-premiere-27-with-color-mode/"},
  {"label": "Premiere Pro Club — Premiere Pro 2026 updates: 27.0", "url": "https://premiereproclub.com/premiere-pro-2026-updates/"},
  {"label": "Videomaker — Color Mode brings real grading to Premiere", "url": "https://www.videomaker.com/news/new-color-mode-page-brings-real-grading-to-adobe-premiere/"},
  {"label": "Adobe Community — Introducing Color Mode (user thread incl. tablet report)", "url": "https://community.adobe.com/announcements-732/available-now-in-27-0-introducing-color-mode-1557519/index7.html"},
  {"label": "Adobe Premiere release notes (search-indexed; direct fetch blocked)", "url": "https://helpx.adobe.com/premiere/desktop/whats-new/release-notes.html"},
  {"label": "Lila — Lumetri → New Color Mode (25× creator normal)", "url": YT("nRxOQkDJKUg")}],
 "review_notes": "Adobe's 'finish in 26.x' advice is quoted from coverage of Adobe's page. Tablet issue is one user report and is labelled as such."}

# ---------------------------------------------------------------- C04 MCP safety
POSTS["carousels/C04-mcp-safety-checklist"] = {
 "id": "C04", "format": "carousel", "language": "Hinglish", "pillar": "Tested AI workflow / safety",
 "title": "5 checks before connecting Claude to After Effects, Blender or Premiere", "tag": "AI workflow · MCP",
 "slides": [
  {"layout": "cover", "kicker": "Claude + AE / Blender / Premiere", "headline": "Install karne se <em>pehle</em> ye 5 checks", "size": 172,
   "sub": "MCP servers AI ko aapke creative apps control karne dete hain. Powerful hai, par ye code aapki machine aur client files pe chalta hai."},
  {"layout": "point", "kicker": "MCP kya hai, 10 sec me", "headline": "AI → bridge → aapka app", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"k": "AI", "x": "Claude / any MCP client", "y": "Aap prompt likhte ho"},
     {"k": "MCP", "x": "MCP server (local)", "y": "npx / uvx se aapki machine pe chalta hai"},
     {"k": "⇄", "x": "Bridge add-on / panel", "y": "AE panel, Blender add-on, Premiere extension"},
     {"k": "APP", "x": "After Effects · Blender · Premiere", "y": "Layers, keyframes, files edit hote hain", "human": True}]},
   "after": "Matlab: jo bhi install karte ho, use <b>project files tak access</b> milta hai."},
  {"layout": "point", "kicker": "Real data · GitHub, 3 Dec 2026", "headline": "Popular repos ka haal", "hclass": "h3",
   "visual": {"type": "table", "cols": ["Repo", "Stars", "Last push", "License"], "mono_cols": [1, 2, 3], "rows": [
     ["ahujasid/mcp-for-blender", "36.9k", "3 Dec", "GPL-3.0"],
     ["samuelgursky/davinci-resolve-mcp", "4.6k", "3 Dec", "MIT"],
     ["hetpatel-11/Adobe_Premiere_Pro_MCP", "975", "28 Nov", "MIT"],
     ["Dakkshin/after-effects-mcp", "974", "<span class=\"no\">1 Apr</span>", "MIT"],
     ["kumoproductions/mcp-aftereffects", "203", "23 Oct", "MIT"]]},
   "after": "Stars ≠ safety. Ye ranking nahi, example hai.", "source": "GitHub REST API search, 3 Dec 2026"},
  {"layout": "list", "kicker": "Checks 1–2", "headline": "Asli repo? <em>Updated</em> hai?", "items": [
     {"t": "Official source se hi install", "d": "Blender MCP ke kai forks aur zip-download mirrors hain. Original README ab naye installs ko mcp-for-blender pe bhejta hai."},
     {"t": "Last update dekho", "d": "AE 27 Nov 2026 me aaya. Jo repo April se update nahi hua, usse naye version pe test karke hi bharosa karo."}]},
  {"layout": "list", "kicker": "Checks 3–4", "headline": "License aur <em>install script</em>", "items": [
     {"t": "License padho", "d": "MIT/GPL personal use ke liye theek. Client deliverable ya tool bundle karna ho to terms check karo."},
     {"t": "Install command samjho", "d": "npx/uvx code download karke chalata hai. Bridge panels extension permissions maangte hain. Pata hona chahiye kya chal raha hai."}]},
  {"layout": "point", "theme": "paper", "kicker": "Check 5 · sabse important", "headline": "Client file pe <em>pehla</em> test kabhi nahi", "hclass": "h3",
   "body": "Duplicate project pe test karo. Backup on rakho. AI ka har change khud review karo, khaas kar expressions aur deletes.",
   "after": "Adobe ne MAX 2026 me apne <b>official local MCP</b> ka preview dikhaya (timing abhi clear nahi). Tab tak community servers carefully."},
  {"layout": "cta", "theme": "forest", "kicker": "Is mahine ka test", "headline": "Main kaunsa MCP <em>test</em> karun?",
   "visual": {"type": "chips", "items": [{"t": "Blender MCP", "on": True}, {"t": "AE MCP"}, {"t": "Premiere MCP"}, {"t": "Resolve MCP"}]},
   "action": "Save karo + comment me vote"}
 ],
 "caption": "Claude ko After Effects, Blender ya Premiere se connect karne wale MCP tutorials abhi har jagah hain (hamare data me ek Claude + Blender video creator ke normal se 106× chal rahi thi).\n\nInstall se pehle 5 checks:\n1. Official repo se hi install (forks/zip mirrors avoid)\n2. Last update dekho (AE 27 Nov me aaya)\n3. License padho\n4. Install command samjho (npx/uvx code run karta hai)\n5. Client file pe pehla test kabhi nahi: duplicate + backup + har change review\n\nRepo data: GitHub API, 3 Dec 2026. Stars safety ka proof nahi hain.\n\nKaunsa MCP main test karun? Comment karo 👇\n\n#aitools #aftereffects #blender3d #premierepro #claude #workflow " + FOOT,
 "alt": [
  "Cover: 'Install karne se pehle ye 5 checks' about connecting Claude to After Effects, Blender or Premiere via MCP.",
  "Flow diagram: AI client, local MCP server, bridge add-on or panel, then the creative app where files are edited.",
  "Table of five GitHub MCP repos with stars, last push date and license as of 3 December 2026; the After Effects one last updated 1 April is highlighted.",
  "Checks 1 and 2: install only from the official source, and check when the repo was last updated.",
  "Checks 3 and 4: read the license and understand the install command.",
  "Light slide, check 5: never test first on a client file; note that Adobe previewed an official local MCP at MAX 2026.",
  "Closing slide asking which MCP to test, with option chips."],
 "sources": [
  {"label": "GitHub — ahujasid/mcp-for-blender", "url": "https://github.com/ahujasid/mcp-for-blender"},
  {"label": "Blender MCP README (new installs → mcp-for-blender)", "url": "https://raw.githubusercontent.com/ahujasid/blender-mcp/HEAD/README.md"},
  {"label": "GitHub — Dakkshin/after-effects-mcp", "url": "https://github.com/Dakkshin/after-effects-mcp"},
  {"label": "GitHub — kumoproductions/mcp-aftereffects", "url": "https://github.com/kumoproductions/mcp-aftereffects"},
  {"label": "GitHub — hetpatel-11/Adobe_Premiere_Pro_MCP", "url": "https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP"},
  {"label": "GitHub — samuelgursky/davinci-resolve-mcp", "url": "https://github.com/samuelgursky/davinci-resolve-mcp"},
  {"label": "cut.pro — Adobe MAX 2026: Premiere agent, local MCP", "url": "https://cut.pro/en/blog/adobe-max-premiere-firefly-agents-mcp-2026"},
  {"label": "Thomas Lundström — Claude + Blender for AI commercials (106× creator normal)", "url": YT("jc0Qh09Qrlo")}],
 "review_notes": "GitHub numbers are a snapshot from 3 Dec 2026; refresh with scripts in research/ before publishing. Adobe local MCP timing is reported by third parties only."}

# ---------------------------------------------------------------- C05 Blender 5.3
POSTS["carousels/C05-blender-5-3-motion-designers"] = {
 "id": "C05", "format": "carousel", "language": "Hinglish", "pillar": "Motion breakdown (tool update)",
 "title": "Blender 5.3 for motion designers", "tag": "Blender 5.3 · Nov 2026", "timely": True,
 "slides": [
  {"layout": "cover", "kicker": "Blender 5.3 · 2026 ka last release", "headline": "Motion designers ke liye <em>5 kaam ki</em> cheezein", "size": 160,
   "sub": "Saare 100+ changes nahi. Sirf woh jo product shots, titles aur client edits me time bachate hain."},
  {"layout": "point", "num": "01", "kicker": "Officially announced", "headline": "Native <em>Gaussian splats</em>", "hclass": "h2",
   "body": "3D Gaussian splats ab seedha Blender me import aur render. Use case: real location ka scan as backdrop, uske saamne aapka product ya title.",
   "after": "<b>Note:</b> coverage ke hisaab se export abhi nahi hai.", "source": "Blender official announcement; GameFromScratch"},
  {"layout": "point", "num": "02", "kicker": "Officially announced", "headline": "Viewport me <em>DLSS denoiser</em>", "hclass": "h2",
   "body": "NVIDIA GPUs pe Cycles viewport ke liye DLSS denoiser. Lookdev aur lighting previews jaldi saaf dikhte hain, final render se pehle.",
   "after": "Recent NVIDIA driver chahiye (coverage me 620+ bataya gaya).", "source": "Blender official announcement; Maverick Frame"},
  {"layout": "list", "kicker": "Reported in coverage", "headline": "03–05: chhote par <em>useful</em>", "items": [
     {"i": "03", "t": "Video Sequencer ripple editing", "d": "Aur initial OpenTimelineIO support: edit ko doosre NLE tak le jaana aasaan."},
     {"i": "04", "t": "Loop Tools ab built-in", "d": "Teen Loop Tools operators Edit Mode me, add-on ke bina."},
     {"i": "05", "t": "Vulkan default (Windows/Linux)", "d": "Naya graphics backend. Purane GPU pe issue aaye to report/test karo."}],
   "source": "GameFromScratch; Maverick Frame; 3DArt; Motionist (Nov 2026)"},
  {"layout": "point", "theme": "paper", "kicker": "Upgrade rule", "headline": "Client project <em>beech</em> me hai?", "hclass": "h2",
   "body": "Running project ko usi version me khatam karo jisme shuru kiya. Naya version alag folder me install karo aur add-ons pehle test karo.",
   "after": "Blender multiple versions side-by-side chala sakta hai."},
  {"layout": "point", "kicker": "Mera test plan", "headline": "Splat backdrop + <em>product</em> shot", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"x": "Phone se location scan", "y": "Splat capture app"},
     {"x": "Blender 5.3 me import", "y": "Scale + camera match"},
     {"x": "Product model + lighting", "y": "DLSS viewport se lookdev"},
     {"x": "Render + time note", "y": "Results next week", "human": True}]}},
  {"layout": "cta", "theme": "forest", "kicker": "Aapki baari", "headline": "Kaunsa feature <em>pehle</em> try karoge?",
   "body": "Official 5.3 overview video Blender ke normal views se 142× chal rahi thi. Interest real hai.", "action": "Comment: splats, DLSS ya VSE?"}
 ],
 "caption": "Blender 5.3 aa gaya (2026 ka last release). Motion designers ke liye 5 kaam ki cheezein:\n\n1. Native Gaussian splats (import + render)\n2. DLSS viewport denoiser (NVIDIA)\n3. VSE ripple editing + initial OpenTimelineIO\n4. Loop Tools built-in\n5. Vulkan default on Windows/Linux\n\n1–2 Blender ke official announcement se; 3–5 release coverage se. Full list ke liye blender.org release notes dekho.\n\nRunning client project? Usi version me khatam karo, naya version alag install karo.\n\nKaunsa pehle try karoge? 👇\n\n#blender3d #b3d #motiondesign #3dart #productanimation " + FOOT,
 "alt": [
  "Cover: 'Motion designers ke liye 5 kaam ki cheezein' for Blender 5.3.",
  "Feature 1: native Gaussian splats import and render, used as a scanned backdrop for product shots.",
  "Feature 2: DLSS viewport denoiser for Cycles on NVIDIA GPUs.",
  "Features 3 to 5: Video Sequencer ripple editing with OpenTimelineIO, built-in Loop Tools, Vulkan default.",
  "Light slide: finish running client projects in the version you started; install new versions separately.",
  "Test plan flow: scan a location, import splat in Blender 5.3, add product and lighting, render and note time.",
  "Closing slide: which feature will you try first; official overview video ran 142 times Blender's normal views."],
 "sources": [
  {"label": "Blender on X — Blender 5.3 announcement (splats, DLSS denoiser)", "url": "https://x.com/Blender/status/2120186918793072864"},
  {"label": "Blender — What's New in Blender 5.3 (official video, 142× channel normal)", "url": YT("pvUy69I_Xuk")},
  {"label": "GameFromScratch — Blender 5.3 Released", "url": "https://gamefromscratch.com/blender-5-3-released/"},
  {"label": "Maverick Frame — Blender 5.3: Gaussian Splats, DLSS Denoising", "url": "https://maverickframe.com/blog/blender-latest-version/"},
  {"label": "Motionist — Blender 5.3 for motion designers", "url": "https://motionist.studio/post/blender-5-3-release/"},
  {"label": "Blender developer release notes 5.3 (direct fetch blocked, 403)", "url": "https://developer.blender.org/docs/release_notes/5.3/"}],
 "review_notes": "blender.org release pages returned 403 to automated fetch. Items 1-2 confirmed via Blender's official X post snippet and official video title; items 3-5 are from secondary coverage and labelled 'reported'. Hemant: verify on blender.org before posting. Test plan (slide 6) is a promise for a later post."}

# ---------------------------------------------------------------- C06 AI slop vs assisted (client)
POSTS["carousels/C06-ai-slop-vs-ai-assisted"] = {
 "id": "C06", "format": "carousel", "language": "English", "pillar": "Point of view / client trust",
 "title": "Your audience can spot AI slop. Here's where AI belongs in your video.", "tag": "For brands & SaaS teams",
 "slides": [
  {"layout": "cover", "kicker": "For brands and SaaS teams", "headline": "Your audience can spot <em>AI slop</em>", "size": 176,
   "sub": "Here's where AI genuinely improves a launch video, and where it quietly costs you trust."},
  {"layout": "stat", "kicker": "Sprout Social, 2026", "value": "56%", "headline": "of social users see AI slop often",
   "body": "And half of Gen Z users say they've unfollowed or blocked a brand or creator over low-effort AI content.", "source": "Sprout Social 2026 social media report (vendor research)"},
  {"layout": "stat", "kicker": "Animoto survey", "value": "77.9%", "size": 300, "headline": "of consumers still trust videos with real people most",
   "body": "Even as 84% of marketers say they use AI to make video.", "source": "Animoto consumer survey on AI video (vendor research)"},
  {"layout": "point", "kicker": "The line we draw", "headline": "Slop vs <em>assisted</em>", "hclass": "h2",
   "visual": {"type": "split",
     "left": {"label": "Costs trust", "items": ["Fake faces and testimonials", "Unlabelled AI voice-over", "Generic AI b-roll that could be anyone's"]},
     "right": {"label": "Improves the work", "items": ["Captions and transcripts", "Audio cleanup, roto, resizing", "Concept frames before the shoot"]}}},
  {"layout": "list", "kicker": "What stays human", "headline": "The parts AI <em>doesn't</em> own", "items": [
     {"t": "The story", "d": "What your feature means to a real customer."},
     {"t": "Timing and pacing", "d": "Where the viewer needs a beat to understand the UI."},
     {"t": "Taste and brand", "d": "Whether it looks like you, not like a template."},
     {"t": "Final review", "d": "A person signs off every frame you publish."}]},
  {"layout": "stat", "theme": "paper", "kicker": "Top grievance", "value": "28%", "size": 300, "headline": "say the worst offence is <em>unlabelled</em> AI",
   "body": "So when we use AI on your project, we tell you where and why.", "source": "Sprout Social 2026"},
  {"layout": "cta", "theme": "forest", "kicker": "Launching something?", "headline": "Get a free <em>15-second</em> teaser",
   "body": "Send your product link. We'll animate one product screen, yours to keep whether or not we work together.", "action": "DM us “teaser”"}
 ],
 "caption": "AI is in every editing tool now, and audiences have noticed. In Sprout Social's 2026 report, 56% of users said they see AI slop often or very often, and the top grievance was AI content posted without a label.\n\nOur line:\n✕ Fake faces, unlabelled AI voice, generic AI b-roll\n✓ Captions, cleanup, resizing, concept frames\n\nStory, timing, taste and final review stay human, and we tell clients where AI was used.\n\nLaunching a feature? DM us “teaser” for a free 15-second motion teaser of one product screen.\n\nSources: Sprout Social 2026 social media report; Animoto AI video survey (both vendor research).\n\n#saasmarketing #videomarketing #motiondesign #productmarketing #aiworkflow " + FOOT,
 "alt": [
  "Cover: 'Your audience can spot AI slop' for brands and SaaS teams.",
  "Stat 56%: share of social users who see AI slop often, per Sprout Social 2026; half of Gen Z unfollowed or blocked a brand over it.",
  "Stat 77.9%: consumers who still trust videos with real people most, per Animoto, while 84% of marketers use AI for video.",
  "Comparison: what costs trust (fake faces, unlabelled AI voice, generic AI b-roll) versus what improves work (captions, cleanup, concept frames).",
  "What stays human: story, timing and pacing, taste and brand, final review.",
  "Light slide stat 28%: top grievance is unlabelled AI; we tell clients where AI is used.",
  "Closing offer: free 15-second teaser of one product screen; DM 'teaser'."],
 "sources": [
  {"label": "Sprout Social — Less slop, more intention: 2026 on social", "url": "https://sproutsocial.substack.com/p/less-slop-more-intention-how-2026"},
  {"label": "Animoto — What consumers think about AI-generated video", "url": "https://animoto.com/blog/news/what-people-think-about-ai-video"},
  {"label": "Creative Cut playbook — free teaser offer", "url": "playbook/09-marketing-content-and-ads.md"}],
 "review_notes": "Stats are vendor research and labelled as such. Free teaser offer comes from the playbook; confirm capacity before publishing."}

# ---------------------------------------------------------------- C07 BTS pipeline
POSTS["carousels/C07-built-by-ai-pipeline-bts"] = {
 "id": "C07", "format": "carousel", "language": "Hinglish", "pillar": "Behind-the-scenes proof",
 "title": "This month's posts were built by an AI pipeline. Here's what stayed human.", "tag": "Behind the scenes",
 "slides": [
  {"layout": "cover", "kicker": "December ka sach", "headline": "Is mahine ke posts ek <em>AI pipeline</em> ne banaye", "size": 156,
   "sub": "Research se PNG export tak. Kya automate hua, kya toota, aur kya maine human hi rakha."},
  {"layout": "point", "kicker": "Pipeline", "headline": "Brief se 20 posts tak", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"x": "Research harvester", "y": "108 searches · 2,654 YouTube videos · GitHub repos"},
     {"x": "Score every idea /100", "y": "Fit · momentum · save potential · proof · originality"},
     {"x": "Write + design from templates", "y": "One design system, HTML → PNG"},
     {"x": "Automatic QA", "y": "Size, overflow, text size, story safe zones"},
     {"x": "Main approve karta hoon", "y": "Topics, claims, final publish", "human": True}],
     "legend": [{"color": "var(--lime)", "label": "AI"}, {"color": "var(--paper)", "label": "Human"}]}},
  {"layout": "list", "kicker": "Kya achha chala", "headline": "AI kahan <em>strong</em> tha", "items": [
     {"t": "Scale", "d": "2,654 videos ka data, har creator ke normal se comparison: manually hafte lagte."},
     {"t": "Consistency", "d": "Saare 20 posts ek hi grid, type aur colour system me."},
     {"t": "QA ne galti pakdi", "d": "Ek half-empty slide aur ek story jahan text poll sticker se takra sakta tha, publish se pehle."}]},
  {"layout": "list", "kicker": "Kya toota", "headline": "AI kahan <em>atka</em>", "items": [
     {"t": "Instagram data band", "d": "Public profile login wall ke peeche. Isliye research YouTube + web se."},
     {"t": "Official pages blocked", "d": "Adobe aur Blender ke release pages ne automated access mana kiya; facts multiple sources se cross-check kiye."},
     {"t": "Unverified claims drop", "d": "Do 'breaking' AI news claims ka primary source nahi mila, to post hi hata diya."}]},
  {"layout": "point", "theme": "paper", "kicker": "Rules jo maine fix rakhe", "headline": "Fake proof <em>zero</em>", "hclass": "h2",
   "body": "Koi fake screenshot nahi: UI diagrams pe <b>“Diagram”</b> label. Har number ka source. Aur publish sirf meri approval ke baad.",
   "after": "AI ne kaam tez kiya. Judgement mera raha."},
  {"layout": "cta", "theme": "forest", "kicker": "Aapke liye", "headline": "Full <em>breakdown</em> chahiye?",
   "body": "Agar interest hai to pipeline ka screen-recorded walkthrough banaunga.", "action": "Comment “PIPELINE”"}
 ],
 "caption": "Sach bataun? Is mahine ke 20 posts ek AI pipeline se bane.\n\nAI ne kiya: 108 searches me 2,654 YouTube videos ka data, har idea ko 100 me score, templates se design, aur automatic QA (size, overflow, text size, story safe zones).\n\nMaine kiya: topics aur claims approve, fake proof zero (UI diagrams labelled), aur final publish.\n\nKya toota: Instagram data login wall ke peeche, Adobe/Blender pages ne automated access mana kiya, aur do unverified AI news claims drop karne pade.\n\nFull walkthrough chahiye? Comment “PIPELINE” 👇\n\n#aiworkflow #contentcreation #motiondesign #behindthescenes #automation " + FOOT,
 "alt": [
  "Cover: 'Is mahine ke posts ek AI pipeline ne banaye', behind the scenes.",
  "Flow diagram: research harvester, idea scoring out of 100, writing and design from templates, automatic QA, and a human approval step.",
  "What worked: scale of data, consistent design system, QA caught a half-empty slide and a sticker collision before publishing.",
  "What broke: Instagram data behind login, official release pages blocked automated access, unverified claims were dropped.",
  "Light slide: rules kept fixed, no fake screenshots, every number sourced, publishing only after approval.",
  "Closing slide inviting comments with the word PIPELINE for a full breakdown."],
 "sources": [
  {"label": "Creative Cut content studio run log (this pack)", "url": "run-log.json"},
  {"label": "Research summary", "url": "research/summary.md"}],
 "review_notes": "First-hand facts from this production run. Publishing this discloses that the pack was AI-assisted; Hemant decides whether to post. 'Comment PIPELINE' commits to a follow-up video."}

# ---------------------------------------------------------------- C08 SaaS storyboard (client)
POSTS["carousels/C08-screenshot-to-launch-video"] = {
 "id": "C08", "format": "carousel", "language": "English", "pillar": "Motion breakdown / client education",
 "title": "Turn a feature screenshot into a 30-second launch video: 6 frames", "tag": "For SaaS teams",
 "slides": [
  {"layout": "cover", "kicker": "For SaaS & AI teams", "headline": "Shipped a feature? Don't post a <em>screenshot</em>", "size": 160,
   "sub": "Here's the 6-frame storyboard we use to turn one UI screen into a 30-second launch video."},
  {"layout": "point", "kicker": "The whole video at a glance", "headline": "30 seconds, <em>6 frames</em>", "hclass": "h3",
   "visual": {"type": "timeline", "title": "Launch_30s · storyboard", "ruler": ["0s", "10s", "20s", "30s"],
     "tracks": [{"name": "V1", "clips": [{"x": 0, "w": 10, "label": "1"}, {"x": 10.5, "w": 12, "label": "2"}, {"x": 23, "w": 22, "label": "3"}, {"x": 45.5, "w": 20, "label": "4"}, {"x": 66, "w": 16, "label": "5"}, {"x": 82.5, "w": 17.5, "label": "6"}]},
                {"name": "TXT", "clips": [{"x": 0, "w": 10, "label": "Hook", "color": "#9fd3ff"}, {"x": 45.5, "w": 20, "label": "Result", "color": "#9fd3ff"}, {"x": 82.5, "w": 17.5, "label": "CTA", "color": "#9fd3ff"}]},
                {"name": "A1", "clips": [{"x": 0, "w": 100, "label": "Music + UI sound design", "color": "#2e5a3a", "ink": True}]}],
     "label": "Concept storyboard · demo"}},
  {"layout": "list", "kicker": "Frames 1–3", "headline": "Hook, unfreeze, <em>zoom</em>", "items": [
     {"i": "1", "t": "Hook in their words (0–3s)", "d": "“Still exporting reports by hand?” Problem first, product second."},
     {"i": "2", "t": "The screenshot unfreezes (3–7s)", "d": "The familiar static UI starts moving. Instant pattern break."},
     {"i": "3", "t": "Zoom to the one action (7–14s)", "d": "One click, one flow. Cursor, highlight, nothing else on screen."}]},
  {"layout": "list", "kicker": "Frames 4–6", "headline": "Result, proof, <em>CTA</em>", "items": [
     {"i": "4", "t": "Show the result state (14–20s)", "d": "The report generated, the task done. Use only numbers you've measured."},
     {"i": "5", "t": "Who it's for (20–25s)", "d": "One real use case or customer type, not a feature list."},
     {"i": "6", "t": "Logo + one CTA (25–30s)", "d": "“Try it today” beats five links."}]},
  {"layout": "point", "kicker": "One edit, four assets", "headline": "Then <em>cut it down</em>", "hclass": "h2",
   "visual": {"type": "bars", "items": [
     {"label": "Launch video 16:9", "pct": 100, "display": "30s"},
     {"label": "Reel / Short 9:16", "pct": 60, "display": "15–20s"},
     {"label": "Ad variant 1:1 / 4:5", "pct": 50, "display": "15s"},
     {"label": "Bumper", "pct": 22, "display": "6s"}]},
   "after": "Plan the cut-downs during storyboarding, not after the edit."},
  {"layout": "cta", "theme": "forest", "kicker": "Want to see yours?", "headline": "Free <em>15-second</em> teaser",
   "body": "Send your product link. We'll animate one product screen, yours to keep whether or not we work together.", "action": "DM us “teaser”"}
 ],
 "caption": "Most feature launches get announced with a static screenshot. Here's the 6-frame storyboard we use to turn that same screen into a 30-second launch video:\n\n1. Hook in your customer's words\n2. The screenshot “unfreezes”\n3. Zoom to the one action\n4. Show the result (only measured numbers)\n5. Who it's for\n6. Logo + one CTA\n\nThen plan cut-downs up front: 9:16 reel, 15s ad, 6s bumper.\n\nShipping something this month? DM us “teaser” and we'll animate one product screen for free.\n\n#saas #productmarketing #motiondesign #explainervideo #uianimation " + FOOT,
 "alt": [
  "Cover: 'Shipped a feature? Don't post a screenshot' for SaaS teams.",
  "Storyboard timeline diagram of a 30-second launch video split into six numbered frames with hook, result and CTA text marks.",
  "Frames 1 to 3: hook in the customer's words, the screenshot unfreezes, zoom to one action.",
  "Frames 4 to 6: result state with measured numbers only, who it's for, logo and one CTA.",
  "Bar diagram of cut-downs: 30-second launch video, 15 to 20 second reel, 15-second ad, 6-second bumper.",
  "Closing offer: free 15-second teaser; DM 'teaser'."],
 "sources": [
  {"label": "Creative Cut playbook — video ad script and pillars", "url": "playbook/09-marketing-content-and-ads.md"},
  {"label": "SonduckFilm — 5 Trendy SaaS Motion Graphics (8.6× creator normal)", "url": YT("qe8_xGizSF0")}],
 "review_notes": "Storyboard is labelled as a concept demo. Replace slide 2 diagram with a real still sequence from a Creative Cut SaaS project if client permission exists."}

# ---------------------------------------------------------------- C09 AE expressions
POSTS["carousels/C09-ae-expressions-ask-ai"] = {
 "id": "C09", "format": "carousel", "language": "Hinglish", "pillar": "Tested AI workflow / AE technique",
 "title": "5 After Effects expressions to ask AI for, and how to check them", "tag": "After Effects · Expressions",
 "slides": [
  {"layout": "cover", "kicker": "AE 27 AI Assistant ya koi bhi AI", "headline": "AI se ye <em>5 expressions</em> likhwao", "size": 172,
   "sub": "Plus ek 4-step check, taaki galat expression client project me na ghuse. Save kar lo."},
  {"layout": "point", "num": "01 + 02", "kicker": "Loop aur jitter", "headline": "wiggle + loopOut", "hclass": "h3",
   "visual": {"type": "code", "code": "<span class=\"c\">// 2 baar/second, 30px tak hilta hai</span>\n<span class=\"k\">wiggle</span>(2, 30)\n\n<span class=\"c\">// keyframes repeat (kam se kam 2 chahiye)</span>\n<span class=\"k\">loopOut</span>(<span class=\"s\">\"cycle\"</span>)"},
   "after": "Prompt: <b>“Position pe halka hand-held shake, 2 per second, 30px.”</b>"},
  {"layout": "point", "num": "03", "kicker": "Follow with delay", "headline": "Leader ko follow karo", "hclass": "h3",
   "visual": {"type": "code", "code": "<span class=\"k\">thisComp</span>.layer(<span class=\"s\">\"Leader\"</span>)\n  .transform.position\n  .<span class=\"k\">valueAtTime</span>(time - 0.1)"},
   "after": "Har layer pe delay badhao (0.1, 0.2, 0.3) aur cascade ready. Text reveals aur UI cards ke liye best."},
  {"layout": "point", "num": "04", "kicker": "Slider → rotation", "headline": "linear() se <em>map</em> karo", "hclass": "h3",
   "visual": {"type": "code", "code": "s = <span class=\"k\">thisComp</span>.layer(<span class=\"s\">\"Ctrl\"</span>)\n  .effect(<span class=\"s\">\"Slider Control\"</span>)(<span class=\"s\">\"Slider\"</span>);\n<span class=\"k\">linear</span>(s, 0, 100, 0, 360)"},
   "after": "Slider 0–100 → rotation 0–360°. Ek control se poora rig. Clients ke templates ke liye perfect."},
  {"layout": "point", "num": "05", "kicker": "Overshoot bounce", "headline": "Keyframe ke baad <em>bounce</em>", "hclass": "h3",
   "visual": {"type": "code", "code": "n = 0;\n<span class=\"k\">if</span> (numKeys > 0) { n = nearestKey(time).index;\n  <span class=\"k\">if</span> (key(n).time > time) n--; }\n<span class=\"k\">if</span> (n == 0) { value } <span class=\"k\">else</span> {\n  t = time - key(n).time;\n  v = velocityAtTime(key(n).time - thisComp.frameDuration/10);\n  value + v*0.05*Math.sin(4*t*2*Math.PI)/Math.exp(6*t) }"},
   "after": "0.05 = amplitude, 4 = frequency, 6 = decay. Inhe hi tweak karo."},
  {"layout": "list", "theme": "paper", "kicker": "Paste karne se pehle", "headline": "4-step <em>check</em>", "items": [
     {"t": "AI se line-by-line explain karwao", "d": "AE 27 ka assistant expression plain language me padh ke batata hai."},
     {"t": "Error bar dekho", "d": "Yellow warning = kuch toota. Assistant se error explain karwao."},
     {"t": "Extreme frames pe scrub karo", "d": "Pehla frame, keyframe ke turant baad, aur last frame."},
     {"t": "Layer rename test", "d": "Layer ka naam badlo: expression tootna nahi chahiye (AE 27 references update kar sakta hai)."}]},
  {"layout": "cta", "theme": "forest", "kicker": "Next", "headline": "Kaunsa expression <em>todta</em> hai aapka?",
   "body": "Comment me bhejo, next post me fix karke dikhaunga.", "action": "Save + comment karo"}
 ],
 "caption": "AI se After Effects expressions likhwana ab normal hai (AE 27 me AI Assistant bhi aa gaya). Ye 5 sabse kaam ke hain:\n\n1. wiggle(2, 30): hand-held shake\n2. loopOut(\"cycle\"): keyframes repeat\n3. valueAtTime(time - 0.1): follow with delay\n4. linear(): slider ko rotation pe map\n5. Overshoot bounce\n\nPaste karne se pehle 4-step check: line-by-line explain, error bar, extreme frames pe scrub, layer rename test.\n\nCode standard AE expression syntax hai, phir bhi apne comp me test karo.\n\nKaunsa expression aapka todta hai? Comment karo 👇\n\n#aftereffects #expressions #motiondesign #motiongraphics #aetips " + FOOT,
 "alt": [
  "Cover: 'AI se ye 5 expressions likhwao' with a 4-step check, for After Effects.",
  "Code card: wiggle(2, 30) for a hand-held shake and loopOut('cycle') to repeat keyframes, with an example prompt.",
  "Code card: valueAtTime(time - 0.1) on the Leader layer's position to follow with a delay for cascades.",
  "Code card: linear() mapping a 0 to 100 slider control to 0 to 360 degrees rotation.",
  "Code card: overshoot bounce expression using nearest keyframe velocity with amplitude, frequency and decay.",
  "Light checklist: have AI explain line by line, watch the error bar, scrub extreme frames, test a layer rename.",
  "Closing slide asking which expression breaks for you, with save and comment prompt."],
 "sources": [
  {"label": "Adobe Help — After Effects AI Assistant overview (expressions)", "url": "https://helpx.adobe.com/after-effects/desktop/work-with-after-effects-ai-assistant/after-effects-ai-assistant-overview.html"},
  {"label": "Adobe Help — Expression language reference", "url": "https://helpx.adobe.com/after-effects/using/expression-language-reference.html"}],
 "review_notes": "Expressions use standard AE expression syntax; they were not executed in After Effects in this environment. Hemant: paste each into a test comp before publishing (2 minutes)."}

# ---------------------------------------------------------------- C10 Creative Captions
POSTS["carousels/C10-creative-captions-bts"] = {
 "id": "C10", "format": "carousel", "language": "Hinglish", "pillar": "Behind-the-scenes proof (own tool)",
 "title": "Why I built my own After Effects caption plugin", "tag": "Creative Captions · v0.9.9",
 "slides": [
  {"layout": "cover", "kicker": "Behind the scenes", "headline": "Maine apna <em>caption plugin</em> kyun banaya", "size": 168,
   "sub": "Creative Cut ke kaam se nikla ek After Effects tool: Hindi, Hinglish aur English captions, bina footage upload kiye."},
  {"layout": "point", "kicker": "Problem", "headline": "Client footage <em>upload</em> karna padta tha", "hclass": "h3",
   "body": "Zyada caption tools audio cloud pe bhejte hain. Client ka unreleased launch ya private interview? Wahan ye risk lena theek nahi lagta.",
   "after": "Aur Hinglish captions ko har baar manually theek karna, alag sir-dard."},
  {"layout": "point", "kicker": "Kaise kaam karta hai", "headline": "Sab kuch <em>local</em>", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"x": "AE me audio/clip select", "y": "One click"},
     {"x": "Speech model aapke computer pe", "y": "Model sirf pehli baar download hota hai"},
     {"x": "Word-level timing", "y": "Har shabd apni timing pe"},
     {"x": "Styled caption layers in AE", "y": "Editable, on-brand, aapki comp me", "human": True}]}},
  {"layout": "point", "kicker": "Specs", "headline": "Kya milta hai", "hclass": "h3",
   "visual": {"type": "table", "cols": ["", ""], "rows": [
     ["Styles", "37+ caption styles"], ["Languages", "22+ (Basic: English, Hindi, Hinglish)"], ["Sound FX", "24 synced sounds (Pro)"],
     ["Works with", "After Effects 2022+ · Windows & Mac"], ["Disk", "~1 GB (up to 2 GB for larger models)"]]},
   "source": "tools.creativecut.in/captions · v0.9.9 (11 Nov 2026)"},
  {"layout": "list", "theme": "paper", "kicker": "Honest fit check", "headline": "Kiske liye <em>nahi</em> hai", "items": [
     {"t": "AE 2022 se purana version", "d": "Support nahi. Kuch per-word typography ke liye AE 24.3+ chahiye."},
     {"t": "Sirf phone pe editing", "d": "Ye After Effects plugin hai, mobile app nahi."},
     {"t": "Mac pe setup", "d": "Homebrew, whisper-cpp aur ffmpeg install karne padte hain."}]},
  {"layout": "cta", "theme": "forest", "kicker": "Try karna hai?", "headline": "Link <em>bio</em> me",
   "body": "First purchase pe 14-day money-back guarantee. Feature request ho to comment karo, roadmap me jayega.", "action": "tools.creativecut.in"}
 ],
 "caption": "Creative Cut ke client kaam me ek problem baar-baar aati thi: captions ke liye footage cloud pe upload karna, aur Hinglish captions ko manually theek karna.\n\nIsliye Creative Captions banaya, ek After Effects plugin:\n• Speech → animated captions, one click\n• Transcription aapke computer pe hi (footage upload nahi hota)\n• Hindi, Hinglish, English (+22 languages in Pro)\n• 37+ styles, AE 2022+, Windows & Mac\n\nHonest note: AE 2022 se purane version pe nahi chalega, aur Mac pe thoda setup lagta hai.\n\nLink bio me: tools.creativecut.in\n\n#aftereffects #captions #hinglish #videoediting #motiondesign " + FOOT,
 "alt": [
  "Cover: 'Maine apna caption plugin kyun banaya', behind the scenes of Creative Captions for After Effects.",
  "Problem slide: most caption tools upload client footage to the cloud; Hinglish captions need manual fixing.",
  "Flow: select audio in After Effects, local speech model, word-level timing, styled editable caption layers.",
  "Specs table: 37+ styles, 22+ languages with English, Hindi and Hinglish on Basic, 24 sound effects on Pro, After Effects 2022+ on Windows and Mac, about 1 to 2 GB disk.",
  "Light honest-fit slide: not for After Effects older than 2022, not a mobile app, Mac needs Homebrew, whisper-cpp and ffmpeg.",
  "Closing slide: link in bio, tools.creativecut.in, 14-day money-back guarantee on first purchase."],
 "sources": [
  {"label": "Creative Captions product page", "url": "https://tools.creativecut.in/captions"},
  {"label": "Creative Cut tools home (14-day guarantee)", "url": "https://tools.creativecut.in"}],
 "review_notes": "All specs from Hemant's own product page (self-reported). The 'problem' slide describes a motivation inferred from the page's privacy claim; Hemant should confirm it matches why he built it. Prices intentionally left out because the page shows promotional pricing."}

# ---------------------------------------------------------------- Stories
def story(id_, slug, title, supports, kicker, text, body, sticker, caption, alt, sources, theme="", lang="Hinglish", size=150, top_right="creativecut.in", tag="Quick poll"):
    POSTS[f"stories/{id_}-{slug}"] = {"id": id_, "format": "story", "language": lang, "pillar": f"Engagement / supports {supports}", "supports": supports,
        "title": title, "tag": tag, "top_right": top_right,
        "slides": [{"layout": "quote", "kicker": kicker, "text": text, "body": body, "size": size, "theme": theme}],
        "sticker": sticker, "caption": caption, "alt": [alt], "sources": sources}

story("S02", "color-mode-question", "Question box: Color Mode confusion", "C03", "Premiere 27 · Color Mode",
      "Color Mode me <em>sabse</em> confusing kya laga?", "Lumetri panel retire ho gaya. Aapke sawaal bhejo, next breakdown unhi pe banega.",
      {"type": "question", "copy": "Color Mode me kya samajh nahi aaya?", "placement": {"x": 140, "y": 1130, "w": 800, "h": 340}},
      "Story only. Add an Instagram question sticker in the dashed area (guide.png). Use answers to script the follow-up to C03.",
      "Dark story frame asking 'Color Mode me sabse confusing kya laga?' with space for a question sticker.",
      [{"label": "ProVideo Coalition — Premiere 27 with Color Mode", "url": "https://www.provideocoalition.com/adobe-ships-premiere-27-with-color-mode/"}], tag="Ask me")
story("S03", "ae-ai-assistant-poll", "Poll: tried the AE 27 AI Assistant?", "C02", "After Effects 27",
      "AI Assistant <em>try</em> kiya?", "Takeaway: abhi beta hai, credits use karta hai, aur team plans pe admin enable karta hai. Access nahi dikh raha? Wahi reason ho sakta hai.",
      {"type": "poll", "copy": "AE 27 AI Assistant?", "options": ["Haan, kaam ka hai", "Abhi access nahi"], "placement": {"x": 140, "y": 1160, "w": 800, "h": 300}},
      "Story only. Add a poll sticker in the dashed area (guide.png). Results decide which AE test runs first (C02).",
      "Dark story frame asking 'AI Assistant try kiya?' with a note that it is beta, uses credits and may need admin access; space for a poll sticker.",
      [{"label": "Adobe Community — AE 27.0 AI Assistant", "url": "https://community.adobe.com/announcements-527/new-in-ae-27-0-tidy-your-project-and-decode-expressions-with-the-after-effects-ai-assistant-1653284"}], size=170)
story("S04", "blender-5-3-quiz", "Quiz: what's new in Blender 5.3?", "C05", "Blender 5.3 quiz",
      "Blender 5.3 me <em>natively</em> kya aaya?", "Guess karo, answer kal ke carousel me (aur sticker pe turant).",
      {"type": "quiz", "copy": "Blender 5.3 me natively kya aaya?", "options": ["Gaussian splats ✓ (correct)", "Built-in AI video generator", "After Effects project import"], "placement": {"x": 140, "y": 1100, "w": 800, "h": 400}},
      "Story only. Add a quiz sticker in the dashed area (guide.png); mark 'Gaussian splats' as the correct answer.",
      "Dark story frame asking 'Blender 5.3 me natively kya aaya?' with space for a three-option quiz sticker.",
      [{"label": "Blender on X — 5.3 announcement", "url": "https://x.com/Blender/status/2120186918793072864"}], tag="Quiz")
story("S05", "free-teaser-link", "Link: free 15-second teaser for SaaS teams", "C08", "For SaaS & AI teams",
      "Shipped a feature this month?", "We'll animate one of your product screens into a 15-second motion teaser. Free, and yours to keep.",
      {"type": "link", "copy": "Get my free teaser", "link": "https://creativecut.in", "placement": {"x": 240, "y": 1220, "w": 600, "h": 160}},
      "Story only. Add a link sticker in the dashed area (guide.png) pointing to the teaser landing page.",
      "Dark green story frame: 'Shipped a feature this month?' offering a free 15-second motion teaser, with space for a link sticker.",
      [{"label": "Creative Cut playbook — free teaser offer", "url": "playbook/09-marketing-content-and-ads.md"}], theme="forest", lang="English", tag="Free offer")
POSTS["stories/S05-free-teaser-link"]["review_notes"] = "Confirm the link: playbook says ads go to the landing page, not the homepage. Replace https://creativecut.in with the teaser landing URL if different."

# ---------------------------------------------------------------- Static posts
POSTS["static/P02-ai-cant-find-the-story"] = {
 "id": "P02", "format": "static", "language": "English", "pillar": "Point of view",
 "title": "AI can cut the silences. It can't find the story.", "tag": "Point of view",
 "slides": [{"layout": "quote", "kicker": "Editing in 2026", "text": "AI can cut the silences. <em>It can't find the story.</em>", "size": 150,
   "body": "Tools now remove silences and bad takes automatically. Deciding what the video is actually about is still the job."}],
 "caption": "Silence removal, bad-take detection, auto reframe: the mechanical part of editing is getting automated fast (one AutoCut silence-removal tutorial in our December scan was pulling ~21,000 views a day).\n\nGood. That leaves more time for the part that matters: deciding what the video is about, what to cut, and when the viewer needs a beat.\n\nAgree or disagree? 👇\n\n#videoediting #editing #aiworkflow #storytelling #creativecut",
 "alt": ["Bold typographic poster: 'AI can cut the silences. It can't find the story.' with a line about deciding what the video is about."],
 "sources": [{"label": "Jon Law — AutoCut silence removal tutorial (21k views/day)", "url": YT("fVyhKfEUF8w")}]}

POSTS["static/P03-106x-claude-blender-stat"] = {
 "id": "P03", "format": "static", "language": "Hinglish", "pillar": "Original data",
 "title": "106x: Claude + Blender tutorial vs its creator's normal", "tag": "Original data",
 "slides": [{"layout": "stat", "kicker": "Last 30 days · YouTube", "value": "106<small>×</small>", "size": 330,
   "headline": "Claude + Blender tutorial vs creator ka <em>normal</em>",
   "body": "Agentic 3D workflows hamare 2,654-video scan ka sabse tez topic tha. Is mahine main ek real product shot pe test karunga.",
   "source": "Views/day vs median of the creator's uploads aged 3–120 days · 3 Dec 2026"}],
 "caption": "Ek “Claude + Blender for AI commercials” tutorial apne creator ke normal views/day se 106× chal raha tha (hamare 2,654-video December scan me).\n\nAgentic 3D workflows abhi sabse tez topic hai. Par views ≠ client-ready results. Isliye main ise ek real product shot pe test karunga: time, quality, kya toota.\n\nTest dekhna hai? Follow karo.\n\n#blender3d #aitools #claude #motiondesign #productanimation #creativecut",
 "alt": ["Large lime '106×' stat: a Claude plus Blender tutorial versus its creator's normal views per day, with a note about testing it on a real product shot."],
 "sources": [{"label": "Thomas Lundström — Claude + Blender for AI commercials", "url": YT("jc0Qh09Qrlo")}, {"label": "Creator baselines", "url": "research/raw/baselines.json"}]}

POSTS["static/P04-premiere-live-ripple-off"] = {
 "id": "P04", "format": "static", "language": "Hinglish", "pillar": "Editing tip",
 "title": "Premiere 27 lets you turn off Live Ripple Edit", "tag": "Premiere 27 tip",
 "slides": [{"layout": "point", "kicker": "Ripple trim laggy lagta hai?", "headline": "Premiere 27 me <em>Live Ripple</em> off kar sakte ho", "hclass": "h2",
   "body": "Naya preference: ripple trim ka result mouse chhodne ke <b>baad</b> update hota hai. Heavy timelines pe trimming smooth.",
   "visual": {"type": "timeline", "title": "Ripple trim · Live Ripple off", "ruler": ["00:00", "00:04", "00:08", "00:12"],
     "tracks": [{"name": "V1", "clips": [{"x": 0, "w": 34, "label": "Clip A ⟷ trimming"}, {"x": 35, "w": 30, "label": "Clip B (waits)", "color": "#3a3f42", "ink": True}, {"x": 66, "w": 34, "label": "Clip C (waits)", "color": "#3a3f42", "ink": True}]},
                {"name": "A1", "clips": [{"x": 0, "w": 100, "label": "Audio", "color": "#2e5a3a", "ink": True}]}],
     "playhead": 34, "label": "Diagram · not a screenshot"},
   "source": "Adobe Premiere 27.0 release notes (via coverage)"}],
 "caption": "Bade timelines pe ripple trim karte waqt Premiere atakta hai? Premiere 27.0 me naya preference hai jisse Live Ripple Edit off ho jata hai: baaki clips tab shift hote hain jab aap mouse chhodte ho.\n\nChhota change, par heavy edits me kaafi smooth.\n\nSource: Adobe Premiere 27.0 release notes.\n\n#premierepro #editingtips #videoediting #premiere27 #creativecut",
 "alt": ["Tip poster: 'Premiere 27 me Live Ripple off kar sakte ho' with a timeline diagram where clips B and C wait until the trim on clip A is released."],
 "sources": [{"label": "Adobe Premiere release notes (search-indexed)", "url": "https://helpx.adobe.com/premiere/desktop/whats-new/release-notes.html"}],
 "review_notes": "Exact menu location not stated because the official page could not be fetched; Hemant can add it after checking Preferences in 27.0."}

POSTS["static/P05-43-projects-proof"] = {
 "id": "P05", "format": "static", "language": "English", "pillar": "Proof / portfolio",
 "title": "43 projects across 7 kinds of work", "tag": "Our work", "top_right": "creativecut.in/work",
 "slides": [{"layout": "point", "kicker": "Since 2022 · 25+ brands & creators", "headline": "<em>43</em> projects. 7 kinds of work.", "hclass": "h2",
   "visual": {"type": "bars", "items": [
     {"label": "Creator & social reels", "pct": 100, "display": "10"}, {"label": "Product & brand ads", "pct": 90, "display": "9"},
     {"label": "SaaS & tech explainers", "pct": 80, "display": "8"}, {"label": "Real estate", "pct": 50, "display": "5"},
     {"label": "Motion graphics", "pct": 50, "display": "5"}, {"label": "AI creatives", "pct": 40, "display": "4"},
     {"label": "Events", "pct": 20, "display": "2"}]},
   "source": "creativecut.in/work · portfolio counts"}],
 "caption": "43 projects, 25+ brands and creators, 7 kinds of work, all on one monthly plan: editing, motion graphics, ad creatives and AI-assisted content.\n\nSee the work: creativecut.in/work\n\n#videoproduction #motiongraphics #saasvideo #videoediting #creativecut",
 "alt": ["Bar chart poster of Creative Cut's 43 portfolio projects by type: creator reels 10, product and brand ads 9, SaaS explainers 8, real estate 5, motion graphics 5, AI creatives 4, events 2."],
 "sources": [{"label": "Creative Cut — Our work (43 projects)", "url": "https://creativecut.in/work"}]}


if __name__ == "__main__":
    force = "--force" in sys.argv
    for rel, post in POSTS.items():
        d = os.path.join(PACK, rel); os.makedirs(d, exist_ok=True)
        f = os.path.join(d, "content.json")
        if os.path.exists(f) and not force:
            print("skip (exists)", rel); continue
        json.dump(post, open(f, "w"), indent=1, ensure_ascii=False)
        print("wrote", rel)
