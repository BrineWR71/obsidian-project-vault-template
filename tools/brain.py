#!/usr/bin/env python3
"""brain.py — persistent FTS5 keyword search over your Obsidian vault.

Stdlib only — sqlite3's FTS5 is built in; no new deps, no services. Build the index
once, query it many times; queries return the note path plus a highlighted snippet.

Companion to link_graph.py: that audits structure, this makes the whole vault
searchable from the command line (and from the `vault-search` skill).

Usage:
    python tools/brain.py index            # (re)build the index from the vault
    python tools/brain.py query "..."      # top-k matching notes (path + snippet)
    python tools/brain.py query "..." --json --k 8
    python tools/brain.py stats            # what's indexed

By default it indexes every .md under the vault root (the parent of tools/).
Override the roots with BRAIN_ROOTS=/path/one:/path/two.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent          # the vault = repo root
ROOTS = ([Path(os.path.expanduser(p)) for p in os.environ["BRAIN_ROOTS"].split(":") if p]
         if os.environ.get("BRAIN_ROOTS") else [VAULT_ROOT])
DB_PATH = Path(__file__).with_name("brain.db")
SKIP_PARTS = {".git", ".obsidian", "node_modules", "Attachments", "tools"}

_STOP = set(
    "the a an and or of to in for on with is are be was were this that these those "
    "what who when where which how why does do did can could would should not your you "
    "about into more most some such only".split()
)


def _parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    fm_block, body = text[3:end], text[end + 4:]
    fm: dict = {}
    for line in fm_block.splitlines():
        if ":" in line and not line.lstrip().startswith("#"):
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm, body.lstrip("\n")


def _iter_notes():
    for root in ROOTS:
        if not root.exists():
            continue
        for path in root.rglob("*.md"):
            if SKIP_PARTS & set(path.parts):
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if not text.strip():
                continue
            _, body = _parse_frontmatter(text)
            yield str(path), body, path.stat().st_mtime


def build_index() -> int:
    con = sqlite3.connect(DB_PATH)
    con.execute("DROP TABLE IF EXISTS notes")
    # FTS5 over the note body; path + mtime stored unindexed alongside it.
    con.execute("CREATE VIRTUAL TABLE notes USING fts5(path UNINDEXED, mtime UNINDEXED, body)")
    rows = [(p, mt, body) for p, body, mt in _iter_notes()]
    con.executemany("INSERT INTO notes(path, mtime, body) VALUES (?,?,?)", rows)
    con.commit()
    con.close()
    return len(rows)


def _terms(q: str) -> list[str]:
    return [w for w in re.findall(r"[a-zA-Z][a-zA-Z]{2,}", q.lower()) if w not in _STOP]


def query(question: str, k: int = 5) -> list[dict]:
    if not DB_PATH.exists():
        raise SystemExit("vault not indexed yet — run: python tools/brain.py index")
    terms = _terms(question)
    if not terms:
        return []
    match = " OR ".join(terms)
    con = sqlite3.connect(DB_PATH)
    try:
        rows = con.execute(
            "SELECT path, snippet(notes, 2, '«', '»', ' … ', 18) AS snip, rank "
            "FROM notes WHERE notes MATCH ? ORDER BY rank LIMIT ?",
            (match, k),
        ).fetchall()
    except sqlite3.OperationalError:
        rows = []
    finally:
        con.close()
    return [{"path": p, "snippet": s} for p, s, _ in rows]


def main() -> None:
    ap = argparse.ArgumentParser(description="FTS5 full-text search over your Obsidian vault")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index", help="(re)build the index from the vault")
    qp = sub.add_parser("query", help="search the vault")
    qp.add_argument("question")
    qp.add_argument("--k", type=int, default=5)
    qp.add_argument("--json", action="store_true")
    sub.add_parser("stats", help="show index stats")
    args = ap.parse_args()

    if args.cmd == "index":
        n = build_index()
        print(f"indexed {n} notes -> {DB_PATH}")
    elif args.cmd == "stats":
        if not DB_PATH.exists():
            print("not indexed yet — run: python tools/brain.py index")
            return
        con = sqlite3.connect(DB_PATH)
        n = con.execute("SELECT count(*) FROM notes").fetchone()[0]
        con.close()
        print(f"{n} notes indexed in {DB_PATH} ({DB_PATH.stat().st_size // 1024} KB)")
    elif args.cmd == "query":
        hits = query(args.question, k=args.k)
        if args.json:
            print(json.dumps(hits, indent=2))
        elif not hits:
            print("(no matches)")
        else:
            for h in hits:
                print(f"\n• {h['path']}\n  {h['snippet']}")


if __name__ == "__main__":
    main()
