#!/usr/bin/env python3
"""vault_triage.py — find orphan notes in an Obsidian vault and resolve them by
the connect/cull/consolidate principle. Works on ANY vault. Dry-run by default.

  python3 vault_triage.py <vault>                       # report orphans + cull candidates
  python3 vault_triage.py <vault> --apply               # build MOC hubs (safe, additive)
  python3 vault_triage.py <vault> --apply --exclude=a,b # ALSO cull dirs a,b (explicit)

Principle (no hiding): every orphan is either good info -> CONNECT (link it),
raw data -> CONSOLIDATE (one hub per cluster), or not-knowledge -> CULL (exclude
the code/dep dir). Hiding orphans (showOrphans:false) is the one option that
fails the principle. See the "Orphan triage" section of the Vault Hygiene Guide.

SAFETY: culling is NEVER automatic. The tool only SUGGESTS cull candidates from a
heuristic; you confirm them via --exclude. (A naive "many non-md files" heuristic
will flag a knowledge folder that holds assets -- the lesson that built this tool.)
"""
import os, re, json, sys
from collections import defaultdict

SKIP = {".obsidian", ".trash", ".git", "node_modules"}
NOISE = {"readme", "changelog", "license", "contributing", "code_of_conduct", "index", "_index"}

def md_files(vault, excluded):
    out = []
    for root, dirs, files in os.walk(vault):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for f in files:
            if f.endswith(".md"):
                p = os.path.join(root, f)
                rel = os.path.relpath(p, vault)
                if not any(rel == d or rel.startswith(d + "/") for d in excluded):
                    out.append(p)
    return out

def orphans_of(vault, paths):
    bidx, ridx = defaultdict(list), {}
    for p in paths:
        bidx[os.path.splitext(os.path.basename(p))[0].lower()].append(p)
        ridx[os.path.splitext(os.path.relpath(p, vault))[0].lower()] = p
    wl = re.compile(r'\[\[([^\]\|#]+)(?:[#\|][^\]]*)?\]\]')
    ml = re.compile(r'(?<!\!)\[[^\]]*\]\(([^)]+\.md)\)')
    def res(t):
        t = t.strip().lower()
        if t in ridx: return ridx[t]
        b = os.path.basename(t)
        return bidx[b][0] if b in bidx else None
    has_out, linked = set(), set()
    for p in paths:
        txt = open(p, errors="ignore").read()
        tg = set(m.group(1) for m in wl.finditer(txt)) | \
             set(os.path.splitext(m.group(1))[0] for m in ml.finditer(txt))
        r = {x for x in (res(t) for t in tg) if x and x != p}
        if r: has_out.add(p)
        linked |= r
    return [p for p in paths if p not in has_out | linked]

def dir_stats(vault, top):
    """Return (knowledge_md, noise_md, non_md) under a top-level dir."""
    know = noise = non = 0
    for root, dirs, files in os.walk(os.path.join(vault, top)):
        dirs[:] = [x for x in dirs if x not in SKIP]
        for f in files:
            if f.endswith(".md"):
                if os.path.splitext(f)[0].lower() in NOISE: noise += 1
                else: know += 1
            else: non += 1
    return know, noise, non

def looks_like_code(know, non):
    # code/dep dir = lots of files, almost no REAL notes. Conservative on purpose:
    # a folder with knowledge notes is NEVER auto-suggested for cull.
    return non > 50 and know < 5

def build_moc(vault, clusters):
    maps = os.path.join(vault, "_maps"); os.makedirs(maps, exist_ok=True)
    rn = lambda p: os.path.splitext(os.path.relpath(p, vault))[0]
    hubs = []
    for cdir in sorted(clusters):
        slug = (cdir.replace(os.sep, "__").replace(" ", "-")) or "ROOT"
        allmd = sorted(os.path.join(vault, cdir, f)
                       for f in os.listdir(os.path.join(vault, cdir)) if f.endswith(".md"))
        body = ["---\ntype: map\n---\n", f"# Map — `{cdir}`\n", "Up: [[MAP]]\n"]
        body += [f"- [[{rn(f)}|{os.path.splitext(os.path.basename(f))[0]}]]" for f in allmd]
        open(os.path.join(maps, slug + ".md"), "w").write("\n".join(body) + "\n")
        hubs.append((cdir, slug, len(allmd)))
    mb = ["---\ntype: map\n---\n", "# MAP — knowledge vault home\n", "## Clusters\n"]
    mb += [f"- [[_maps/{s}|{c}]] ({n})" for c, s, n in sorted(hubs)]
    open(os.path.join(vault, "MAP.md"), "w").write("\n".join(mb) + "\n")
    return hubs

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    vault = os.path.abspath(sys.argv[1])
    apply = "--apply" in sys.argv
    excl = []
    for a in sys.argv:
        if a.startswith("--exclude="):
            excl = [x for x in a.split("=", 1)[1].split(",") if x]

    tops = sorted({os.path.relpath(p, vault).split(os.sep)[0]
                   for p in md_files(vault, [])
                   if os.sep in os.path.relpath(p, vault)})
    print(f"vault: {vault}\n")
    print(f"{'dir':28} {'know':>5} {'noise':>6} {'non-md':>7}  suggest")
    candidates = []
    for t in tops:
        know, noise, non = dir_stats(vault, t)
        cull = looks_like_code(know, non)
        if cull: candidates.append(t)
        print(f"{t[:28]:28} {know:5} {noise:6} {non:7}  {'CULL?' if cull else 'keep'}")
    print(f"\nCULL candidates (heuristic — confirm, then --exclude=...): {candidates}")

    # orphan count uses the confirmed list if given, else candidates (advisory only)
    used = excl if excl else candidates
    orph = orphans_of(vault, md_files(vault, used))
    clusters = defaultdict(list)
    for p in orph: clusters[os.path.dirname(os.path.relpath(p, vault))].append(p)
    print(f"orphan knowledge notes: {len(orph)} across {len(clusters)} clusters")

    if not apply:
        print("\n(dry-run) --apply builds MOC hubs (safe). Add --exclude=<dirs> to also cull.")
        return

    if excl:
        appf = os.path.join(vault, ".obsidian", "app.json")
        app = json.load(open(appf)) if os.path.exists(appf) else {}
        app["userIgnoreFilters"] = sorted(set(app.get("userIgnoreFilters", [])) | {d + "/" for d in excl})
        os.makedirs(os.path.dirname(appf), exist_ok=True)
        json.dump(app, open(appf, "w"), indent=2)
        print(f"culled (explicit --exclude): {excl}")
    else:
        print("no --exclude passed -> culling skipped (never automatic). Building MOC only.")

    hubs = build_moc(vault, clusters)
    left = orphans_of(vault, md_files(vault, excl))
    print(f"built {len(hubs)} hubs + MAP. orphans now: {len(left)} (reload Obsidian to apply any cull).")

if __name__ == "__main__":
    main()
