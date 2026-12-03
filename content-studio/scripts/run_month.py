#!/usr/bin/env python3
"""Creative Cut monthly pack runner (deterministic half of the workflow).

  run_month.py status  <YYYY-MM>            show stage + per-item state
  run_month.py init    <YYYY-MM>            scaffold a new month (never touches an existing one)
  run_month.py research <YYYY-MM>           harvest YouTube + GitHub, rank, creator baselines (resumable)
  run_month.py build   <YYYY-MM> [--force]  render + QA every post whose content changed or failed
  run_month.py export  <YYYY-MM>            calendar/index/zip, only when all 20 deliverables pass
  run_month.py revise  <YYYY-MM>            copy a COMPLETE pack to <YYYY-MM>-rN for edits (original untouched)

Writing research summaries and post copy is done by Claude following the
creative-cut-instagram-studio skill; this script handles everything repeatable.
State lives in packs/<month>/state.json and every action is appended to run-log.json.
"""
import csv, datetime, glob, hashlib, json, os, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = {"carousel": 10, "story": 5, "static": 5}
FOLDER = {"carousel": "carousels", "story": "stories", "static": "static"}


def pack(month):
    return os.path.join(ROOT, "packs", month)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def load_state(month):
    f = os.path.join(pack(month), "state.json")
    return json.load(open(f)) if os.path.exists(f) else {"month": month, "stage": "new", "items": {}, "created": now()}


def save_state(month, st):
    st["updated"] = now()
    json.dump(st, open(os.path.join(pack(month), "state.json"), "w"), indent=1)


def log(month, event, **kw):
    f = os.path.join(pack(month), "run-log.json")
    entries = json.load(open(f)) if os.path.exists(f) else []
    entries.append({"at": now(), "event": event, **kw})
    json.dump(entries, open(f, "w"), indent=1)


def posts(month):
    out = []
    for f in sorted(glob.glob(os.path.join(pack(month), "*", "*", "content.json"))):
        d = json.load(open(f))
        out.append((os.path.dirname(f), d))
    return out


def digest(d):
    h = hashlib.sha256(open(os.path.join(d, "content.json"), "rb").read())
    for t in ("templates/base.css", "templates/post.html.j2"):
        h.update(open(os.path.join(ROOT, t), "rb").read())
    return h.hexdigest()[:16]


def cmd_status(month):
    st = load_state(month)
    ps = posts(month)
    counts = {k: 0 for k in TARGET}
    passed = {k: 0 for k in TARGET}
    for d, p in ps:
        counts[p["format"]] += 1
        if st["items"].get(p["id"], {}).get("qa") == "PASS":
            passed[p["format"]] += 1
    print(f"month {month} · stage: {st['stage']} · updated {st.get('updated', '-')}")
    for k in TARGET:
        print(f"  {k:9} {passed[k]}/{TARGET[k]} passed QA ({counts[k]} written)")
    pending = [p["id"] for d, p in ps if st["items"].get(p["id"], {}).get("qa") != "PASS"]
    missing = sum(max(0, TARGET[k] - counts[k]) for k in TARGET)
    print(f"  pending QA: {', '.join(pending) or 'none'} · posts still to write: {missing}")
    return st


def cmd_init(month):
    p = pack(month)
    if os.path.exists(os.path.join(p, "state.json")):
        print(f"{month} already exists; not touching it. Use `status`, `build` to resume, or `revise` for a revision.")
        return
    for sub in ("carousels", "stories", "static", "plan", "research/raw", "research/references"):
        os.makedirs(os.path.join(p, sub), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "scripts/queries.txt"), os.path.join(p, "research/queries.txt"))
    st = {"month": month, "stage": "needs_research", "items": {}, "created": now()}
    save_state(month, st)
    log(month, "init")
    print(f"initialised packs/{month}. Next: run_month.py research {month}")


def cmd_research(month):
    p = pack(month); raw = os.path.join(p, "research/raw"); os.makedirs(raw, exist_ok=True)
    q = os.path.join(p, "research/queries.txt")
    if not os.path.exists(q):
        shutil.copy(os.path.join(ROOT, "scripts/queries.txt"), q)
    yt = os.path.join(raw, "youtube.jsonl")
    for flt in ("month", "any"):  # harvester skips videos already collected, so re-running resumes
        subprocess.run([sys.executable, os.path.join(ROOT, "scripts/harvest_youtube.py"), q, yt, "--filter", flt], check=True)
    rank = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/analyze.py"), yt, "31", "12"], capture_output=True, text=True, check=True).stdout
    open(os.path.join(raw, "ranking.txt"), "w").write(rank)
    ids = [l.split("|")[-1].strip() for l in rank.splitlines() if l.startswith("  ") and "|" in l]
    open(os.path.join(raw, "shortlist_ids.txt"), "w").write("\n".join(dict.fromkeys(ids)))
    subprocess.run([sys.executable, os.path.join(ROOT, "scripts/channel_baseline.py"), yt, os.path.join(raw, "shortlist_ids.txt"), os.path.join(raw, "baselines.json")], check=True, capture_output=True)
    gh = []
    for term in ["blender mcp", "after effects mcp", "premiere pro mcp", "davinci resolve mcp", "motion graphics claude skill", "comfyui", "remotion"]:
        r = subprocess.run(["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={term}", "-f", "sort=stars", "-f", "per_page=5",
                            "--jq", '.items[] | [.full_name, .stargazers_count, .pushed_at[:10], (.license.spdx_id // "none"), (.description // "" | .[0:80])] | @tsv'],
                           capture_output=True, text=True)
        gh += [f"{term}\t{l}" for l in r.stdout.splitlines()]
    if gh:
        open(os.path.join(raw, "github.tsv"), "w").write("\n".join(gh) + "\n")
    n = sum(1 for _ in open(yt))
    st = load_state(month); st["stage"] = "needs_content"; st["research"] = {"videos": n, "shortlist": len(ids), "github_rows": len(gh), "at": now()}
    save_state(month, st); log(month, "research", videos=n, shortlist=len(ids), github_rows=len(gh))
    print(f"research done: {n} videos, {len(ids)} shortlisted, {len(gh)} GitHub rows. Next: write research/summary.md and posts (skill steps 2-5).")


def cmd_build(month, force=False):
    st = load_state(month)
    ok = fail = skipped = 0
    for d, p in posts(month):
        h = digest(d)
        it = st["items"].get(p["id"], {})
        if not force and it.get("qa") == "PASS" and it.get("hash") == h and glob.glob(os.path.join(d, "slide-*.png")):
            skipped += 1; continue
        for attempt in (1, 2):  # retry once on renderer failure; completed files from other posts are kept
            r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts/build.py"), d], capture_output=True, text=True)
            if r.returncode in (0, 1) and os.path.exists(os.path.join(d, "qa.json")):
                break
        qa = json.load(open(os.path.join(d, "qa.json"))) if os.path.exists(os.path.join(d, "qa.json")) else {"blocking": [r.stderr[-500:]]}
        res = "PASS" if r.returncode == 0 and not qa["blocking"] else "FAIL"
        st["items"][p["id"]] = {"dir": os.path.relpath(d, pack(month)), "format": p["format"], "market": p.get("market"), "qa": res,
                                "hash": h, "blocking": qa["blocking"], "built": now()}
        ok += res == "PASS"; fail += res == "FAIL"
        save_state(month, st)  # checkpoint per post so an interrupted build resumes where it stopped
        print(r.stdout.strip() or f"{p['id']}: renderer error")
    counts = {k: sum(1 for i in st["items"].values() if i["format"] == k and i["qa"] == "PASS") for k in TARGET}
    complete = all(counts[k] >= TARGET[k] for k in TARGET)
    st["stage"] = "ready_to_export" if complete else ("needs_fixes" if fail else "needs_content")
    save_state(month, st); log(month, "build", passed=ok, failed=fail, skipped=skipped, counts=counts)
    print(f"build: {ok} passed, {fail} failed, {skipped} unchanged · totals {counts} · stage {st['stage']}")


def cmd_export(month):
    st = load_state(month)
    if st["stage"] not in ("ready_to_export", "complete"):
        sys.exit(f"not exporting: stage is {st['stage']} (all 20 deliverables must pass QA first)")
    p = pack(month)
    rows = []
    for d, post in posts(month):
        rows.append({"id": post["id"], "format": post["format"], "market": post.get("market"), "language": post["language"], "title": post["title"],
                     "slides": len(glob.glob(os.path.join(d, "slide-*.png"))), "folder": os.path.relpath(d, p),
                     "review_notes": post.get("review_notes", "")})
    with open(os.path.join(p, "pack-index.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    z = os.path.join(ROOT, "exports", f"creative-cut-{month}-content-pack.zip")
    os.makedirs(os.path.dirname(z), exist_ok=True)
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in glob.glob(os.path.join(p, "**", "*"), recursive=True):
            if os.path.isfile(f) and not f.endswith(".jsonl"):
                zf.write(f, os.path.join(month, os.path.relpath(f, p)))
        for f in glob.glob(os.path.join(ROOT, "assets", "**", "*"), recursive=True) + [os.path.join(ROOT, "templates/base.css"), os.path.join(ROOT, "templates/post.html.j2")]:
            if os.path.isfile(f):
                zf.write(f, os.path.relpath(f, ROOT))  # keeps post.html sources renderable after unzip
    st["stage"] = "complete"; st["export"] = {"zip": os.path.relpath(z, ROOT), "at": now(), "items": len(rows)}
    save_state(month, st); log(month, "export", zip=os.path.relpath(z, ROOT), items=len(rows))
    print(f"exported {len(rows)} deliverables -> {os.path.relpath(z, ROOT)}  (publishing still needs Hemant's approval)")


def cmd_revise(month):
    st = load_state(month)
    if st["stage"] != "complete":
        sys.exit(f"{month} is not complete (stage {st['stage']}); resume it with `build` instead of making a revision.")
    n = 2
    while os.path.exists(pack(f"{month}-r{n}")):
        n += 1
    new = f"{month}-r{n}"
    shutil.copytree(pack(month), pack(new), ignore=shutil.ignore_patterns("state.json", "run-log.json"))
    st2 = {"month": new, "revision_of": month, "stage": "needs_content", "items": {}, "created": now()}
    save_state(new, st2); log(new, "revision_created", source=month)
    print(f"created revision packs/{new} (copy of {month}; the completed pack is untouched). Edit content.json files, then build/export {new}.")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    c, m = sys.argv[1], sys.argv[2]
    cmds = {"status": cmd_status, "init": cmd_init, "research": cmd_research, "export": cmd_export, "revise": cmd_revise,
            "build": lambda m: cmd_build(m, "--force" in sys.argv)}
    if c not in cmds:
        sys.exit(__doc__)
    cmds[c](m)
