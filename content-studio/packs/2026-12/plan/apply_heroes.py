"""One-off: restyle Dec 2026 posts with 3D hero renders (heroes/*.png). Re-runnable (overwrites only the keys below)."""
import json, glob, os
from PIL import Image
P = os.path.join(os.path.dirname(__file__), "..")
def size(src, w):
    im = Image.open(f"{P}/heroes/{src}.png"); return round(im.height * w / im.width)
def hero(src, w, x=None, y=None, bottom=60, right=40, **kw):
    h = size(src, w); x = 1080 - w - right if x is None else x; y = 1350 - h - bottom if y is None else y
    return {"src": src, "w": w, "x": x, "y": y, **kw}

COVERS = {  # headline, size, sub, hero width, extra
 "C01": ("I analyzed <em>2,654</em> editing videos", 176, "What editors are actually watching right now. With numbers.", 610, {}),
 "C02": ("After Effects 27: <em>6 updates</em>", 184, "The ones that change your daily workflow, and what's still beta.", 540, {}),
 "C03": ("Lumetri panel <em>retired</em>. Now what?", 176, "Color Mode is out of beta. What changed, and what's missing.", 600, {"bottom": 50}),
 "C04": ("5 checks <em>before</em> you install", 184, "AI can now drive your creative apps. That code runs next to your client files.", 520, {}),
 "C05": ("Blender 5.3: <em>5 updates</em> you'll use", 176, "Not all 100+ changes. Just the ones that save motion designers time.", 460, {}),
 "C06": ("Your audience can spot <em>AI slop</em>", 184, "Where AI helps a launch video, and where it quietly costs you trust.", 480, {"bottom": 0, "right": 0}),
 "C07": ("An <em>AI pipeline</em> made these posts", 176, "From research to export: what got automated, what stayed human.", 560, {}),
 "C08": ("Shipped a feature? Skip the <em>screenshot</em>", 160, "Our 6-frame storyboard turns one UI screen into a launch video.", 420, {"bottom": 40, "rot": 4}),
 "C09": ("5 expressions to <em>ask AI</em> for", 196, "Plus a 4-step check before anything reaches a client project.", 580, {}),
 "C10": ("Why I built my own <em>caption plugin</em>", 176, "Hindi, Hinglish and English captions. No footage upload.", 500, {}),
}
OBJ = {"C01":"stacked video-tile bar chart","C02":"keyframe diamond","C03":"colour-grading trackball dials","C04":"padlock with a plug cable",
 "C05":"glowing particle sphere on a pedestal","C06":"mannequin head with a glowing glitch crack","C07":"conveyor belt with a robotic arm",
 "C08":"smartphone with a play button bursting out","C09":"curly braces with a bouncing ball","C10":"speech bubble with caption bars and a microphone",
 "P01":"three question-mark sculptures","P02":"scissors cutting an audio waveform","P03":"bar chart with one bar shooting up",
 "P04":"toggle switch set to off","P05":"pyramid of cubes","S01":"balance scale with a cube and a film reel","S02":"colour wheel tangled in a cable",
 "S03":"chat bubble with a sparkle","S04":"half-wireframe sphere","S05":"film clapperboard"}
import re
plain = lambda s: re.sub(r"<[^>]+>", "", s)

for f in sorted(glob.glob(f"{P}/*/*/content.json")):
    d = json.load(open(f)); pid = d["id"]; S = d["slides"]
    if pid in COVERS:
        hl, sz, sub, w, kw = COVERS[pid]
        c = S[0]; c.update(headline=hl, size=sz, sub=sub, tw=440, align="start", pt=40, hero=hero(pid, w, **kw)); c.pop("visual", None)
        d["alt"][0] = f"Dark cover: '{plain(hl)}'. {plain(sub)} A black and lime 3D {OBJ[pid]} sits bottom right."
        cta = S[-1]; cta.update(theme="", align="start", pt=40); cta["hero"] = {"src": "CTA1", "w": 900, "x": 360, "y": 1130 if pid == "C01" else 960, "decor": True, "glow": False}
    if d["format"] == "story":
        q = S[0]; w = {"S01": 400, "S02": 300, "S03": 330, "S04": 380, "S05": 330}[pid]; h = size(pid, w)
        q.update(hero={"src": pid, "w": w, "x": (1080 - w) // 2, "y": 290}, pt=h + 50, size=min(q.get("size", 150), 108 if pid == "S02" else 124))
        d["sticker"]["placement"].update(y=1250, h=310)
        d["alt"][0] = f"Story frame with a black and lime 3D {OBJ[pid]} at the top, then the question '{plain(q['text'])}', with space for a {d['sticker']['type']} sticker below."
    if d["format"] == "static":
        s = S[0]
        if pid == "P01": s.update(hero=hero("P01", 330, x=690, y=70), hw=600)
        if pid == "P02": s.update(hero=hero("P02", 380, bottom=30), tw=520, hw=620, size=132, body="Tools remove silences automatically. Deciding what the video is about is still the job.")
        if pid == "P03": s.update(hero=hero("P03", 300, x=720, y=80), tw=600)
        if pid == "P04": s.update(hero=hero("P04", 330, x=700, y=90), hw=620)
        if pid == "P05": s.update(hero=hero("P05", 330, x=700, y=80), hw=620)
        tail = f" Accent object: a black and lime 3D {OBJ[pid]}."
        d["alt"][0] = re.sub(r" (A black and lime 3D .*? accents the layout|Accent object: a black and lime 3D [^.]*)\.", "", d["alt"][0]).rstrip(".") + "." + tail  # idempotent on re-runs
    json.dump(d, open(f, "w"), indent=1, ensure_ascii=False)
print("applied")
