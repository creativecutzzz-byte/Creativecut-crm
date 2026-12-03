"""One-off: convert the 9 Hinglish posts to plain American English (Hemant, 3 Dec 2026: 'all in English, no Hinglish')."""
import json, glob, os
P = os.path.join(os.path.dirname(__file__), "..")
def load(pid):
    f = glob.glob(f"{P}/*/{pid}-*/content.json")[0]; return f, json.load(open(f))
def upd(slide, **kw):
    for k, v in kw.items():
        if v is None: slide.pop(k, None)
        else: slide[k] = v

# ---------- C01
f, d = load("C01"); S = d["slides"]
d["title"] = "I analyzed 2,654 editing videos from the last 30 days"
upd(S[1], headline="How I did it (no guesswork)", items=[
 {"t": "108 searches, 6 niches", "d": "Premiere · After Effects · Blender · AI tools · motion · post-production"},
 {"t": "Views ÷ age = views/day", "d": "A 3-day-old video is never compared with a 3-year-old one"},
 {"t": "Compared with the niche median", "d": "Each video against similar-age videos in its own niche"},
 {"t": "Compared with the creator's normal", "d": "The top 84 checked against the median of that creator's last ~30 uploads"}])
upd(S[2], headline="“Claude” titles vs pure craft tutorials",
    body="Median views/day: titles with <b>“Claude”</b> = <b>2,141</b>. After Effects / Premiere / Blender / motion tutorials <b>with no AI words</b> = <b>82</b>.")
upd(S[3], headline="Hype is still <em>winning</em>")
S[3]["visual"]["items"][0]["label"] = "Hindi “how to make”"
upd(S[4], kicker="But here's the trap", headline="Everyone is making the same video",
    body="In our sample alone: <b>47</b> “INSANE / crazy” titles and <b>27</b> money-claim titles in one month. Same promise, same thumbnails.",
    after="Very few people run <b>honest tests</b> on real footage: timings, what broke, what was client-ready. That's the gap.")
upd(S[5], headline="Which videos beat their creator's normal")
upd(S[6], headline="No hype.<br>Just <em>tests</em>",
    body="This month I'm testing every AI claim on real project files: time saved, what broke, whether it's client-ready. Results right here.",
    action="Save + follow for the tests")
S[6]["visual"]["cols"] = ["Every test will report", ""]
S[6]["visual"]["rows"] = [["⏱ Time", "Manual vs AI, in minutes"], ["✂ What broke", "Errors, retries, fixes"], ["✓ Client-ready?", "Yes / no, and why"]]
d["caption"] = """I pulled data on 2,654 editing and motion design videos from the last 30 days (Premiere, After Effects, Blender, AI tools). 📊

The biggest pattern: tutorials with "Claude" in the title had ~26× the median views/day of pure craft tutorials. But hype titles are just as crowded, and honest tests on real footage are rare.

So in December I'm testing every AI claim on my own real project files and sharing the results.

Method: public YouTube search (108 queries, collected 3 Dec 2026), views ÷ age, compared with the niche median and each creator's own median. Not a random sample of YouTube, only our searches.

Which tool should I test first? Comment below 👇

#videoediting #motiondesign #aftereffects #premierepro #blender3d #aitools"""
d["alt"][3] = "Horizontal bar chart of median views per day by title style, from Hindi how-to titles at 13,321 down to tested or review titles at 190 and craft titles at 82."
d["alt"][6] = "Closing slide: 'No hype. Just tests', with a scorecard of what each test will report (time, what broke, client-ready or not) and a save and follow prompt."
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- C02
f, d = load("C02"); S = d["slides"]
d["title"] = "After Effects 27: 6 updates that change your workflow"
upd(S[1], headline="It now <em>explains</em> expressions too",
    body="It reads an expression back in plain language, writes new ones from a description, explains errors, and updates references when you rename a layer.")
upd(S[2], headline="Layers can now be <em>3D materials</em>",
    body="Use an animated precomp, solid, image or video as a 3D object's material. Translation: your UI animation comp goes straight onto a 3D phone screen.")
upd(S[3], body="Apply Substance 3D materials to 3D text and shape layers. Chrome, metal or plastic titles with fewer trips to Blender or C4D.")
upd(S[4], kicker="Small updates, daily wins", headline="Don't miss these 3 either", items=[
 {"i": "04", "t": "Auto-Save recovery", "d": "Get work back faster after a crash. Keep your incremental-save habit anyway."},
 {"i": "05", "t": "PNG export compression slider", "d": "Same lossless quality; balance file size against export speed."},
 {"i": "06", "t": "Adobe Stock panel", "d": "Stock assets inside AE, no app switching. (Plus the new Contour Paint effect.)"}])
upd(S[5], kicker="Before you update", headline="Don't go <em>straight</em> to client work", items=[
 {"t": "Back up the project", "d": "Assume a file saved in 27 won't open in older versions."},
 {"t": "Check your plugins", "d": "Confirm AE 27 support for third-party plugins."},
 {"t": "Don't blindly approve AI changes", "d": "Review every expression change on important files yourself."},
 {"t": "AI Assistant access", "d": "It's beta and uses credits; on team plans an admin enables it."}])
upd(S[6], kicker="My next test", headline="Which should I <em>test</em> first?",
    body="I'll test it on a real client-style comp and share the time and results.", action="Comment: 1, 2, 3 or 4")
d["caption"] = """After Effects 27 (10 Nov 2026) shipped a lot. These 6 actually change your workflow:

1. AI Assistant (beta): explains, writes and fixes expressions
2. Layers as 3D materials: use a precomp as a material on a 3D object
3. Substance materials on 3D text & shapes
4. Auto-Save recovery
5. PNG export compression slider
6. Adobe Stock panel (+ Contour Paint)

Before you update: back up, check your plugins, and don't blindly approve AI changes.

Which should I test first? Comment the number 👇

Sources: Adobe AI Assistant docs, CG Channel, ProVideo Coalition, Digital Production.

#aftereffects #motiondesign #motiongraphics #adobe #aitools"""
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- C03
f, d = load("C03"); S = d["slides"]
upd(S[1], kicker="What changed", headline="Grading now sits <em>next to</em> the edit",
    body="Color Mode is a new grading workspace right next to the edit timeline. The <b>Lumetri Color panel</b> is retired, but the <b>Lumetri effect</b> stays and old grades remain editable.")
upd(S[2], headline="What moved where")
S[2]["visual"]["left"] = {"label": "Before (26.x)", "items": ["Lumetri Color panel", "Basic grading, export to Resolve to finish", "Grade = effect on clip"]}
S[2]["visual"]["right"] = {"label": "Now (27.0)", "items": ["Color Mode workspace", "More editors can finish inside Premiere", "Lumetri effect still works, edit it in Properties"]}
upd(S[3], headline="What's still <em>missing</em>", items=[
 {"t": "RGB curves", "d": "The ProVideo Coalition reviewer specifically missed RGB curves."},
 {"t": "Pen tablet control", "d": "One user report on Adobe's forum: controls feel too sensitive with a Wacom. (A single report, may not apply to everyone.)"},
 {"t": "A Resolve replacement?", "d": "Videomaker: not Hollywood-level grading, but enough for most editors."}])
upd(S[4], headline="Mid-project? Finish it in <em>26.x</em>",
    body="Adobe's own advice: finish projects that lean heavily on Lumetri in Premiere 26.x first, then start new projects in Color Mode.",
    after="You can keep the older version installed side by side from the Creative Cloud app.")
upd(S[5], kicker="Also in 27.0", headline="Worth noting", items=[
 {"t": "Enhance Audio: new controls", "d": "Plus Separate Crosstalk (Premiere Pro Club)."},
 {"t": "Live Ripple Edit can be turned off", "d": "New preference: the ripple trim updates after you release the mouse."},
 {"t": "8 new effects", "d": "Bevel Alpha, Posterize, Zoom Blur and more."},
 {"t": "Faster AI on NVIDIA RTX", "d": "Enhance Audio and Auto Reframe run faster on Windows + RTX."}])
upd(S[6], kicker="Next video answers your questions", headline="What's <em>confusing</em> about Color Mode?",
    body="I'll make a screen-recorded breakdown of the most common questions.", action="Drop your question in the comments")
d["caption"] = """Premiere 27 retired the Lumetri Color panel and took Color Mode out of beta.

Short version:
• Grading now sits next to the edit timeline (Color Mode)
• The Lumetri effect still works and old grades stay editable
• Missing: RGB curves (ProVideo Coalition review)
• Mid-project on a Lumetri-heavy edit? Adobe's advice: finish it in 26.x

Bonus: you can now turn off Live Ripple Edit, plus new Enhance Audio controls and 8 new effects.

What's confusing you about Color Mode? Comment, and the next breakdown covers it 👇

#premierepro #videoediting #colorgrading #adobe #editingtips"""
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- C07
f, d = load("C07"); S = d["slides"]
d["title"] = "An AI pipeline made this month's posts. Here's what stayed human."
upd(S[1], headline="From brief to 20 posts")
S[1]["visual"]["steps"][4] = {"x": "I approve", "y": "Topics, claims, final publish", "human": True}
upd(S[2], kicker="What worked", headline="Where AI was <em>strong</em>", items=[
 {"t": "Scale", "d": "Data on 2,654 videos, each compared with its creator's normal: weeks of manual work."},
 {"t": "Consistency", "d": "All 20 posts on one grid, type and colour system."},
 {"t": "QA caught mistakes", "d": "A half-empty slide and a story where text could hit the poll sticker, before publishing."}])
upd(S[3], kicker="What broke", headline="Where AI got <em>stuck</em>", items=[
 {"t": "No Instagram data", "d": "Public profiles sit behind a login wall, so research came from YouTube and the web."},
 {"t": "Official pages blocked", "d": "Adobe and Blender release pages refused automated access; facts were cross-checked across multiple sources."},
 {"t": "Unverified claims dropped", "d": "Two 'breaking' AI news claims had no primary source, so they were cut."}])
upd(S[4], kicker="Rules I kept fixed", headline="<em>Zero</em> fake proof", body="AI made the work faster. The judgement stayed mine.")
upd(S[5], kicker="For you", headline="Want the full <em>breakdown</em>?",
    body="If there's interest, I'll record a screen walkthrough of the whole pipeline.", action="Comment “PIPELINE”")
d["caption"] = """Honest confession: this month's 20 posts came out of an AI pipeline.

What AI did: pulled data on 2,654 YouTube videos from 108 searches, scored every idea out of 100, designed from templates, and ran automatic QA (size, overflow, text size, story safe zones).

What I did: approved topics and claims, kept fake proof at zero (UI diagrams are labeled), and made the final publish call.

What broke: Instagram data sits behind a login wall, Adobe/Blender pages refused automated access, and two unverified AI news claims had to be dropped.

Want the full walkthrough? Comment "PIPELINE" 👇

#aiworkflow #contentcreation #motiondesign #behindthescenes #automation"""
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- C10
f, d = load("C10"); S = d["slides"]
upd(S[1], headline="Client footage had to be <em>uploaded</em>",
    body="Most caption tools send audio to the cloud. A client's unreleased launch or a private interview? That's not a risk I wanted to take.",
    after="And fixing Hinglish captions by hand every single time was its own headache.")
upd(S[2], kicker="How it works", headline="Everything stays <em>local</em>")
S[2]["visual"]["steps"] = [{"x": "Select audio/clip in AE", "y": "One click"}, {"x": "Speech model on your computer", "y": "Downloaded once, the first time"},
 {"x": "Word-level timing", "y": "Every word on its own timing"}, {"x": "Styled caption layers in AE", "y": "Editable, on-brand, in your comp", "human": True}]
upd(S[3], headline="What you get")
upd(S[4], headline="Who it's <em>not</em> for", items=[
 {"t": "AE older than 2022", "d": "Not supported. Some per-word typography needs AE 24.3+."},
 {"t": "Phone-only editing", "d": "It's an After Effects plugin, not a mobile app."},
 {"t": "Mac setup", "d": "You'll need to install Homebrew, whisper-cpp and ffmpeg."}])
upd(S[5], kicker="Want to try it?", headline="Link in <em>bio</em>",
    body="14-day money-back guarantee on your first purchase. Got a feature request? Comment and it goes on the roadmap.")
d["caption"] = """One problem kept coming up in Creative Cut's client work: uploading footage to the cloud just to get captions, then fixing Hinglish captions by hand.

So I built Creative Captions, an After Effects plugin:
• Speech → animated captions in one click
• Transcription runs on your computer (no footage upload)
• Hindi, Hinglish, English (+22 languages in Pro)
• 37+ styles, AE 2022+, Windows & Mac

Honest note: it won't run on AE older than 2022, and Mac needs a little setup.

Link in bio: tools.creativecut.in

#aftereffects #captions #videoediting #motiondesign #aeplugin"""
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- Stories
f, d = load("S01")
upd(d["slides"][0], kicker="2,654 videos · last 30 days", text="What were editors <em>watching</em> most?",
    body="I pulled data on 2,654 recent editing videos. Guess first 👇")
d["sticker"].update(copy="Which had higher median views/day?")
d["caption"] = "Story only. Add the poll sticker in the dashed area (see guide.png). Reveal: AI/Claude-titled tutorials had ~26× the median views/day of craft tutorials without AI words (C01)."
d["title"] = "Guess poll: what editors watched most"; d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

f, d = load("S02")
upd(d["slides"][0], text="What's <em>most</em> confusing in Color Mode?",
    body="The Lumetri panel is gone. Send your questions; the next breakdown answers them.")
d["sticker"].update(copy="What didn't make sense in Color Mode?")
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

f, d = load("S03")
upd(d["slides"][0], text="Tried the <em>AI Assistant</em>?",
    body="It's beta, uses credits, and admins enable it on team plans. Can't see it? That's likely why.")
d["sticker"].update(options=["Yes, it's useful", "No access yet"])
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)

# ---------- P04
f, d = load("P04"); s = d["slides"][0]
upd(s, kicker="Ripple trims lagging?", headline="Premiere 27 lets you turn off <em>Live Ripple</em>",
    body="New preference: the ripple trim updates <b>after</b> you release the mouse. Smoother trimming on heavy timelines.")
d["caption"] = """Does Premiere stutter when you ripple trim on big timelines? Premiere 27.0 adds a preference to turn off Live Ripple Edit: the other clips shift only when you release the mouse.

Small change, much smoother on heavy edits.

Source: Adobe Premiere 27.0 release notes.

#premierepro #editingtips #videoediting #premiere27"""
d["language"] = "English"; json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
print("translated")
