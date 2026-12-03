#!/usr/bin/env python3
"""US-market English versions of C04, C05, C09, P03, S04, plus a market tag on every post.
Applied on top of seed_posts.POSTS (user request: English content targeting the US market too)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seed_posts import POSTS, PACK, YT, FOOT

US = {"C04", "C05", "C06", "C08", "C09", "P01", "P02", "P03", "P05", "S04", "S05"}

c04 = POSTS["carousels/C04-mcp-safety-checklist"]
c04.update(language="English", title="5 checks before you connect Claude to After Effects, Blender or Premiere")
c04["slides"] = [
  {"layout": "cover", "kicker": "Claude + AE / Blender / Premiere", "headline": "5 checks <em>before</em> you install", "size": 176,
   "sub": "MCP servers let AI drive your creative apps. Powerful, but that code runs on your machine, next to your client files."},
  {"layout": "point", "kicker": "MCP in 10 seconds", "headline": "AI → bridge → your app", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"k": "AI", "x": "Claude / any MCP client", "y": "You type the prompt"},
     {"k": "MCP", "x": "MCP server (local)", "y": "Runs on your machine via npx / uvx"},
     {"k": "⇄", "x": "Bridge add-on / panel", "y": "AE panel, Blender add-on, Premiere extension"},
     {"k": "APP", "x": "After Effects · Blender · Premiere", "y": "Layers, keyframes and files get edited", "human": True}]},
   "after": "Whatever you install gets <b>access to your project files</b>."},
  {"layout": "point", "kicker": "Real data · GitHub, Dec 3 2026", "headline": "Popular repos, checked", "hclass": "h3",
   "visual": c04["slides"][2]["visual"], "after": "Stars ≠ safety. This is an example, not a ranking.", "source": "GitHub REST API search, Dec 3 2026"},
  {"layout": "list", "kicker": "Checks 1–2", "headline": "Official repo? <em>Maintained?</em>", "items": [
     {"t": "Install only from the official source", "d": "Blender MCP has many forks and zip-download mirrors. The original README now points new installs to mcp-for-blender."},
     {"t": "Check the last update", "d": "AE 27 shipped in November 2026. A repo untouched since April needs testing on the new version before you trust it."}]},
  {"layout": "list", "kicker": "Checks 3–4", "headline": "License and <em>install script</em>", "items": [
     {"t": "Read the license", "d": "MIT and GPL are fine for personal use. Check the terms before bundling a tool into client deliverables."},
     {"t": "Understand the install command", "d": "npx/uvx downloads and runs code. Bridge panels ask for extension permissions. Know what's running."}]},
  {"layout": "point", "theme": "paper", "kicker": "Check 5 · the big one", "headline": "Never test on a <em>client</em> file first", "hclass": "h3",
   "body": "Test on a duplicate project. Keep backups on. Review every change the AI makes, especially expressions and deletions.",
   "after": "Adobe previewed its own <b>official local MCP</b> at MAX 2026 (timing unclear). Until then, use community servers carefully."},
  {"layout": "cta", "theme": "forest", "kicker": "This month's test", "headline": "Which MCP should I <em>test</em>?",
   "visual": {"type": "chips", "items": [{"t": "Blender MCP", "on": True}, {"t": "AE MCP"}, {"t": "Premiere MCP"}, {"t": "Resolve MCP"}]},
   "action": "Save this + vote in the comments"}]
c04["caption"] = ("Tutorials on connecting Claude to After Effects, Blender and Premiere are everywhere right now (in our scan, one Claude + Blender video was running at 106× its creator's normal views per day).\n\n"
  "Before you install an MCP server:\n1. Install only from the official repo (skip forks and zip mirrors)\n2. Check when it was last updated (AE 27 shipped in November)\n3. Read the license\n4. Understand the install command (npx/uvx runs code)\n5. Never test on a client file first: duplicate, back up, review every change\n\n"
  "Repo data: GitHub API, Dec 3 2026. Stars aren't proof of safety.\n\nWhich MCP should I test this month? 👇\n\n#aitools #aftereffects #blender3d #premierepro #claude #motiondesign " + FOOT)
c04["alt"][0] = "Cover: '5 checks before you install' about connecting Claude to After Effects, Blender or Premiere via MCP."

c05 = POSTS["carousels/C05-blender-5-3-motion-designers"]
c05.update(language="English", title="Blender 5.3: 5 updates motion designers will actually use")
c05["slides"] = [
  {"layout": "cover", "kicker": "Blender 5.3 · last release of 2026", "headline": "5 updates <em>motion designers</em> will use", "size": 160,
   "sub": "Not all 100+ changes. Just the ones that save time on product shots, titles and client edits."},
  {"layout": "point", "num": "01", "kicker": "Officially announced", "headline": "Native <em>Gaussian splats</em>", "hclass": "h2",
   "body": "Import and render 3D Gaussian splats directly in Blender. Use case: a scanned real location as the backdrop for your product or title.",
   "after": "<b>Note:</b> coverage says export isn't supported yet.", "source": "Blender official announcement; GameFromScratch"},
  {"layout": "point", "num": "02", "kicker": "Officially announced", "headline": "<em>DLSS denoiser</em> in the viewport", "hclass": "h2",
   "body": "A DLSS denoiser for the Cycles viewport on NVIDIA GPUs. Lookdev and lighting previews clean up faster, long before the final render.",
   "after": "Needs a recent NVIDIA driver (coverage cites 620+).", "source": "Blender official announcement; Maverick Frame"},
  {"layout": "list", "kicker": "Reported in coverage", "headline": "03–05: small but <em>useful</em>", "items": [
     {"i": "03", "t": "Video Sequencer ripple editing", "d": "Plus initial OpenTimelineIO support, so edits move to other NLEs more easily."},
     {"i": "04", "t": "Loop Tools built in", "d": "Three Loop Tools operators now live in Edit Mode, no add-on needed."},
     {"i": "05", "t": "Vulkan by default (Windows/Linux)", "d": "New graphics backend. Test on older GPUs and report issues."}],
   "source": "GameFromScratch; Maverick Frame; 3DArt; Motionist (Nov 2026)"},
  {"layout": "point", "theme": "paper", "kicker": "Upgrade rule", "headline": "Mid-way through a <em>client</em> job?", "hclass": "h2",
   "body": "Finish a running project in the version you started it in. Install the new version in its own folder and test your add-ons first.",
   "after": "Blender happily runs multiple versions side by side."},
  {"layout": "point", "kicker": "My test plan", "headline": "Splat backdrop + <em>product</em> shot", "hclass": "h3",
   "visual": {"type": "flow", "steps": [
     {"x": "Scan a location on a phone", "y": "Splat capture app"},
     {"x": "Import into Blender 5.3", "y": "Match scale and camera"},
     {"x": "Product model + lighting", "y": "Lookdev with the DLSS viewport"},
     {"x": "Render and log the time", "y": "Results next week", "human": True}]}},
  {"layout": "cta", "theme": "forest", "kicker": "Your turn", "headline": "Which one will you try <em>first</em>?",
   "body": "Blender's official 5.3 overview ran at 142× the channel's normal views. The interest is real.", "action": "Comment: splats, DLSS or VSE?"}]
c05["caption"] = ("Blender 5.3 is out, the last release of 2026. Five updates motion designers will actually use:\n\n1. Native Gaussian splats (import + render)\n2. DLSS viewport denoiser (NVIDIA)\n3. VSE ripple editing + initial OpenTimelineIO\n4. Loop Tools built in\n5. Vulkan by default on Windows/Linux\n\n"
  "1–2 are from Blender's official announcement; 3–5 from release coverage. Check the full notes on blender.org.\n\nMid-project? Finish in the version you started, install the new one separately.\n\nWhich will you try first? 👇\n\n#blender3d #b3d #motiondesign #3dart #productanimation " + FOOT)
c05["alt"][0] = "Cover: '5 updates motion designers will use' for Blender 5.3."

c09 = POSTS["carousels/C09-ae-expressions-ask-ai"]
c09.update(language="English", title="5 After Effects expressions to ask AI for, and how to check them")
c09["slides"] = [
  {"layout": "cover", "kicker": "AE 27 AI Assistant or any AI", "headline": "5 expressions to <em>ask AI</em> for", "size": 172,
   "sub": "Plus a 4-step check so a broken expression never reaches a client project. Save this one."},
  {"layout": "point", "num": "01 + 02", "kicker": "Loop and jitter", "headline": "wiggle + loopOut", "hclass": "h3",
   "visual": {"type": "code", "code": "<span class=\"c\">// moves up to 30px, 2 times a second</span>\n<span class=\"k\">wiggle</span>(2, 30)\n\n<span class=\"c\">// repeats keyframes (needs at least 2)</span>\n<span class=\"k\">loopOut</span>(<span class=\"s\">\"cycle\"</span>)"},
   "after": "Prompt: <b>“Subtle handheld shake on position, 2 per second, 30px.”</b>"},
  {"layout": "point", "num": "03", "kicker": "Follow with a delay", "headline": "Follow the leader", "hclass": "h3",
   "visual": {"type": "code", "code": "<span class=\"k\">thisComp</span>.layer(<span class=\"s\">\"Leader\"</span>)\n  .transform.position\n  .<span class=\"k\">valueAtTime</span>(time - 0.1)"},
   "after": "Increase the delay per layer (0.1, 0.2, 0.3) and you have a cascade. Great for text reveals and UI cards."},
  {"layout": "point", "num": "04", "kicker": "Slider → rotation", "headline": "<em>Map</em> it with linear()", "hclass": "h3",
   "visual": {"type": "code", "code": "s = <span class=\"k\">thisComp</span>.layer(<span class=\"s\">\"Ctrl\"</span>)\n  .effect(<span class=\"s\">\"Slider Control\"</span>)(<span class=\"s\">\"Slider\"</span>);\n<span class=\"k\">linear</span>(s, 0, 100, 0, 360)"},
   "after": "Slider 0–100 → rotation 0–360°. One control drives the rig. Perfect for client templates."},
  {"layout": "point", "num": "05", "kicker": "Overshoot bounce", "headline": "<em>Bounce</em> after a keyframe", "hclass": "h3",
   "visual": c09["slides"][4]["visual"], "after": "0.05 = amplitude, 4 = frequency, 6 = decay. Tweak only these."},
  {"layout": "list", "theme": "paper", "kicker": "Before you paste", "headline": "The 4-step <em>check</em>", "items": [
     {"t": "Have AI explain it line by line", "d": "AE 27's assistant reads expressions back in plain language."},
     {"t": "Watch the error bar", "d": "A yellow warning means something broke. Ask the assistant to explain the error."},
     {"t": "Scrub the extreme frames", "d": "First frame, right after a keyframe, and the last frame."},
     {"t": "Rename-a-layer test", "d": "Rename the layer: the expression shouldn't break (AE 27 can update references)."}]},
  {"layout": "cta", "theme": "forest", "kicker": "Next", "headline": "Which expression <em>breaks</em> on you?",
   "body": "Send it in the comments and I'll fix it in a follow-up post.", "action": "Save + comment"}]
c09["caption"] = ("Asking AI to write After Effects expressions is normal now (AE 27 even ships an AI Assistant). These 5 earn their place:\n\n1. wiggle(2, 30): handheld shake\n2. loopOut(\"cycle\"): repeat keyframes\n3. valueAtTime(time - 0.1): follow with a delay\n4. linear(): map a slider to rotation\n5. Overshoot bounce\n\n"
  "Before pasting, run the 4-step check: line-by-line explanation, error bar, scrub extreme frames, rename-a-layer test.\n\nStandard AE expression syntax, but always test in your own comp.\n\nWhich expression breaks on you? 👇\n\n#aftereffects #expressions #motiondesign #motiongraphics #aetips " + FOOT)
c09["alt"][0] = "Cover: '5 expressions to ask AI for' with a 4-step check, for After Effects."

p03 = POSTS["static/P03-106x-claude-blender-stat"]
p03.update(language="English")
p03["slides"][0].update(headline="A Claude + Blender tutorial vs its creator's <em>normal</em>",
  body="Agentic 3D workflows were the fastest-moving topic in our 2,654-video scan. This month I'm testing one on a real product shot.")
p03["caption"] = ("A “Claude + Blender for AI commercials” tutorial was running at 106× its creator's normal views per day in our December scan of 2,654 editing and motion videos.\n\n"
  "Agentic 3D is the fastest-moving topic right now. But views aren't client-ready results, so I'm testing it on a real product shot: time, quality, what broke.\n\nWant the results? Follow along.\n\n#blender3d #aitools #claude #motiondesign #productanimation #creativecut")

s04 = POSTS["stories/S04-blender-5-3-quiz"]
s04.update(language="English")
s04["slides"][0].update(kicker="Blender 5.3 quiz", text="What's <em>new</em> natively in Blender 5.3?", body="Take a guess. The answer is on the sticker, and in tomorrow's carousel.")
s04["sticker"].update(copy="What's new natively in Blender 5.3?", options=["Gaussian splats ✓ (correct)", "Built-in AI video generator", "After Effects project import"])
s04["alt"] = ["Dark story frame asking 'What's new natively in Blender 5.3?' with space for a three-option quiz sticker."]

# American spelling for US posts
for rel, p in POSTS.items():
    p["market"] = "US" if p["id"] in US else "IN"
    if p["id"] in US:
        s = json.dumps(p, ensure_ascii=False)
        for a, b in [("unlabelled", "unlabeled"), ("Unlabelled", "Unlabeled"), ("labelled", "labeled"), ("analysed", "analyzed")]:
            s = s.replace(a, b)
        POSTS[rel] = json.loads(s)

if __name__ == "__main__":
    force = "--force" in sys.argv
    for rel, post in POSTS.items():
        d = os.path.join(PACK, rel); os.makedirs(d, exist_ok=True)
        f = os.path.join(d, "content.json")
        if os.path.exists(f) and not force:
            print("skip (exists)", rel); continue
        json.dump(post, open(f, "w"), indent=1, ensure_ascii=False)
        print("wrote", rel)
