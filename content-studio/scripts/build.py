#!/usr/bin/env python3
"""Build one post: content.json -> post.html (editable source) -> PNGs + caption/alt files + qa.json.

Usage: build.py <post_dir> [--guides]
  post_dir contains content.json. Outputs go in the same folder:
  post.html, NN.png (slide order), story only: guide.png (sticker + safe-zone overlay),
  caption.txt, alt-text.txt, qa.json. Exit code 1 if QA finds a blocking issue.
"""
import json, os, subprocess, sys
from PIL import Image
from jinja2 import Environment, FileSystemLoader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SIZES = {"carousel": (1080, 1350), "static": (1080, 1350), "story": (1080, 1920)}


def rel(frm, to):
    return os.path.relpath(to, frm)


def render(post, d, guides):
    env = Environment(loader=FileSystemLoader(os.path.join(ROOT, "templates")), autoescape=False)
    html = env.get_template("post.html.j2").render(post=post, guides=guides, root=rel(d, ROOT), css=rel(d, os.path.join(ROOT, "templates/base.css")))
    name = "guide.html" if guides else "post.html"
    open(os.path.join(d, name), "w").write(html)
    out = subprocess.run(["node", os.path.join(ROOT, "scripts/render.js"), os.path.join(d, name), d, "guide" if guides else "slide"],
                         capture_output=True, text=True, cwd=ROOT)
    if out.returncode:
        raise RuntimeError(out.stderr[-2000:])
    return json.loads(out.stdout.strip().splitlines()[-1])


def main():
    d = os.path.abspath(sys.argv[1])
    post = json.load(open(os.path.join(d, "content.json")))
    fmt = post["format"]
    rep = render(post, d, guides=False)
    if fmt == "story" and post.get("sticker"):
        g = render(post, d, guides=True)
        os.replace(g["slides"][0]["file"], os.path.join(d, "guide.png"))
        os.remove(os.path.join(d, "guide.html")) if os.path.exists(os.path.join(d, "guide.html")) else None
    # verify dimensions from the actual files
    blocking = []
    if not all(rep["fonts"].values()):
        blocking.append(f"fonts not loaded: {rep['fonts']}")
    for s in rep["slides"]:
        w, h = Image.open(s["file"]).size
        s["png_size"] = [w, h]
        if (w, h) != SIZES[fmt]:
            blocking.append(f"{os.path.basename(s['file'])}: {w}x{h} != {SIZES[fmt]}")
        blocking += [f"{os.path.basename(s['file'])}: {i}" for i in s["issues"]]
    n = len(rep["slides"])
    if fmt == "carousel" and not 5 <= n <= 10:
        blocking.append(f"carousel has {n} slides (target 5-8, IG max 20)")
    if fmt != "carousel" and n != 1:
        blocking.append(f"{fmt} must be a single frame, got {n}")
    alts = post.get("alt", [])
    if len(alts) != n:
        blocking.append(f"alt text count {len(alts)} != slides {n}")
    if not post.get("caption"):
        blocking.append("missing caption")
    if fmt == "carousel" and not post.get("sources"):
        blocking.append("missing sources")
    open(os.path.join(d, "caption.txt"), "w").write(post.get("caption", "").strip() + "\n")
    open(os.path.join(d, "alt-text.txt"), "w").write("\n".join(f"Slide {i+1}: {a}" for i, a in enumerate(alts)) + "\n")
    if post.get("sticker"):
        st = post["sticker"]
        open(os.path.join(d, "sticker.txt"), "w").write(
            f"Sticker type: {st['type']}\nCopy: {st['copy']}\n" + "".join(f"Option: {o}\n" for o in st.get("options", [])) +
            f"Placement: x={st['placement']['x']} y={st['placement']['y']} w={st['placement']['w']} h={st['placement']['h']} px on the 1080x1920 frame (see guide.png)\n" +
            (f"Link: {st['link']}\n" if st.get("link") else ""))
    qa = {"post": post["id"], "format": fmt, "slides": n, "fonts": rep["fonts"], "blocking": blocking,
          "detail": [{k: v for k, v in s.items() if k != "file"} | {"file": os.path.basename(s["file"])} for s in rep["slides"]]}
    json.dump(qa, open(os.path.join(d, "qa.json"), "w"), indent=1)
    print(f"{post['id']}: {n} slide(s) -> {'PASS' if not blocking else 'FAIL'}")
    for b in blocking:
        print("   -", b)
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()
