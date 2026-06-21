#!/usr/bin/env python3
"""link_graph.py [vault_dir] — deterministic link-graph health for this Obsidian vault.

Completes the audit sketched in `04-Resources/Vault Hygiene Guide.md`. Reports:
  - dead [[wikilinks]]        (link target has no matching note)
  - ambiguous basenames       (two notes share a name -> short [[links]] are unreliable)
  - broken relative md-links   ](path.md) pointing nowhere
  - orphans                    (notes with no inbound link)

Orphan exclusions mirror the `vault-health` skill: entry-point notes, Templates/,
Examples/, and 00-Inbox/ are expected to be unlinked and are not flagged.

STATUS trips only on broken relative md-links (the fixable-to-zero class). Dead
wikilinks / orphans / ambiguous names are reported as backlog metrics, not alarms.

Read-only. Stdlib only — no install, runs on any vault:  python3 link_graph.py .
"""
import os, re, sys, collections, urllib.parse

base = sys.argv[1] if len(sys.argv) > 1 else "."
# Templates/ + Examples/ hold intentional placeholder links; .claude/ is tooling, not
# vault notes. The vault-health skill excludes the same set.
SKIP_DIRS = ('/.git', '/.obsidian', '/Attachments', '/__pycache__',
             '/.claude', '/Templates', '/Examples')
# Entry points: expected to have no inbound links, so not counted as orphans.
ENTRY = {'Home.md', 'START HERE.md', 'NEXT SESSION PROMPT.md', 'README.md', 'CLAUDE.md'}
NO_ORPHAN_DIRS = ('00-Inbox/',)

md = {}
for r, dirs, files in os.walk(base):
    if any(s in r.replace(os.sep, '/') for s in SKIP_DIRS):
        dirs[:] = []  # prune
        continue
    for f in files:
        if f.endswith('.md'):
            p = os.path.relpath(os.path.join(r, f), base).replace(os.sep, '/')
            try:
                md[p] = open(os.path.join(r, f), encoding='utf-8', errors='ignore').read()
            except Exception:
                md[p] = ''

basenames = collections.defaultdict(list)
for p in md:
    basenames[os.path.basename(p)[:-3]].append(p)
ambiguous = {k: v for k, v in basenames.items() if len(v) > 1}

wikilink = re.compile(r'\[\[([^\]|#]+)')          # ignore |alias and #heading parts
mdlink = re.compile(r'\]\(([^)]+\.md)[)#]')
dead_links = collections.Counter()
amb_uses = collections.Counter()
broken_md = []
inbound = set()

for p, text in md.items():
    for m in wikilink.findall(text):
        tgt = os.path.basename(m.strip())
        hits = basenames.get(tgt, [])
        if len(hits) == 1:
            inbound.add(hits[0])
        elif len(hits) > 1:
            amb_uses[tgt] += 1
            inbound.update(hits)
        else:
            dead_links[tgt] += 1
    for m in mdlink.findall(text):
        if m.startswith(('http://', 'https://')):
            continue
        tp = os.path.normpath(os.path.join(os.path.dirname(p), urllib.parse.unquote(m)))
        tp = tp.replace(os.sep, '/')
        if tp in md:
            inbound.add(tp)
        else:
            broken_md.append(f"{m}  <- {p}")

def excluded(p):
    return (os.path.basename(p) in ENTRY
            or any(p.startswith(d) for d in NO_ORPHAN_DIRS))

orphans = [p for p in md if p not in inbound and not excluded(p)]

print(f"=== LINK-GRAPH · {base} ===")
print(f"  notes: {len(md)}")
print(f"  dead wikilinks (missing note): {sum(dead_links.values())}  "
      f"top: {dead_links.most_common(5)}")
print(f"  ambiguous basenames (defeat short [[link]]): {len(ambiguous)}  "
      f"top: {amb_uses.most_common(4)}")
print(f"  broken relative md-links (fix to zero): {len(broken_md)}")
for x in broken_md[:8]:
    print("    -", x)
print(f"  orphans (no inbound link): {len(orphans)}")
for x in orphans[:10]:
    print("    -", x)
print(f"  STATUS: {'OK' if not broken_md else 'NEEDS-ATTENTION ('+str(len(broken_md))+' broken md-links)'}")
