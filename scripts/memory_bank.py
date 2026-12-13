#!/usr/bin/env python3
"""
memory_bank.py - Permanent searchable local learning memory for Hajar.

Stores lessons, solved tasks, working commands, and gotchas as UTF-8 JSONL at:
    E:\\hajar\\memory\\learning_log.jsonl

Commands:
  python memory_bank.py add --topic "..." --summary "..." [--steps "..."] [--gotchas "..."] [--tags "a,b"]
  python memory_bank.py search "<query>" [--limit 5]
  python memory_bank.py recent [--n 10]
  python memory_bank.py stats

Security: automatically redacts common secret patterns (API keys, private keys)
so credentials are never saved into permanent memory.
"""

import argparse
import datetime as dt
import json
import os
import pathlib
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
except Exception:
    pass

MEMORY_DIR = pathlib.Path(os.environ.get("MEMORY_BANK_DIR") or (pathlib.Path.home() / ".opencode-agent-memory"))
LOG_PATH = MEMORY_DIR / "learning_log.jsonl"

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9_\-]{16,}"),
    re.compile(r"gsk_[A-Za-z0-9_\-]{16,}"),
    re.compile(r"nvapi-[A-Za-z0-9_\-]{16,}"),
    re.compile(r"AIza[A-Za-z0-9_\-]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def _redact(text):
    if not text:
        return ""
    out = str(text)
    for rx in SECRET_PATTERNS:
        out = rx.sub("[REDACTED_SECRET]", out)
    return out


def _load_all():
    if not LOG_PATH.exists():
        return []
    rows = []
    with open(LOG_PATH, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except Exception:
                continue
    return rows


def cmd_add(args):
    MEMORY_DIR.mkdir(parents=True, exist_ok=True)
    tags = [t.strip().lower() for t in (args.tags or "").split(",") if t.strip()]
    entry = {
        "id": dt.datetime.now().strftime("%Y%m%d-%H%M%S"),
        "ts": dt.datetime.now().isoformat(timespec="seconds"),
        "topic": _redact(args.topic.strip()),
        "tags": tags,
        "summary": _redact(args.summary.strip()),
        "steps": _redact((args.steps or "").strip()),
        "gotchas": _redact((args.gotchas or "").strip()),
    }
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"SAVED id={entry['id']} topic={entry['topic']}")
    return 0


def cmd_search(args):
    query = args.query.strip().lower()
    tokens = [t for t in re.split(r"[\s,;:/\\|_]+", query) if t]
    if not tokens:
        print("EMPTY_QUERY")
        return 2
    rows = _load_all()
    scored = []
    for r in rows:
        hay = " ".join([
            r.get("topic", ""),
            " ".join(r.get("tags") or []),
            r.get("summary", ""),
            r.get("steps", ""),
            r.get("gotchas", ""),
        ]).lower()
        score = sum(3 if t in r.get("topic", "").lower() else (2 if t in " ".join(r.get("tags") or []) else (1 if t in hay else 0)) for t in tokens)
        if score > 0:
            scored.append((score, r))
    scored.sort(key=lambda x: (-x[0], x[1].get("ts", "")), reverse=False)
    hits = scored[: args.limit]
    if not hits:
        print(f"NO_MATCHES query={args.query!r} total_entries={len(rows)}")
        return 0
    print(f"MATCHES={len(hits)} (of {len(rows)} total)")
    for score, r in hits:
        print(f"\n[{r.get('id')}] (score={score}) {r.get('topic')}  tags={','.join(r.get('tags') or [])}")
        print(f"  summary: {r.get('summary')}")
        if r.get("steps"):
            print(f"  steps:   {r.get('steps')}")
        if r.get("gotchas"):
            print(f"  gotchas: {r.get('gotchas')}")
    return 0


def cmd_recent(args):
    rows = _load_all()
    if not rows:
        print("MEMORY_EMPTY")
        return 0
    for r in rows[-args.n :][::-1]:
        print(f"[{r.get('id')}] {r.get('topic')} — {r.get('summary')}")
    return 0


def cmd_stats(_args):
    rows = _load_all()
    tags = {}
    for r in rows:
        for t in r.get("tags") or []:
            tags[t] = tags.get(t, 0) + 1
    top = sorted(tags.items(), key=lambda x: -x[1])[:10]
    print(json.dumps({
        "file": str(LOG_PATH),
        "total_entries": len(rows),
        "top_tags": top,
    }, ensure_ascii=False, indent=2))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="Hajar permanent local learning memory")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("add")
    p.add_argument("--topic", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--steps", default="")
    p.add_argument("--gotchas", default="")
    p.add_argument("--tags", default="")

    p = sub.add_parser("search")
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=5)

    p = sub.add_parser("recent")
    p.add_argument("--n", type=int, default=10)

    sub.add_parser("stats")

    a = ap.parse_args(argv)
    if a.cmd == "add":
        return cmd_add(a)
    if a.cmd == "search":
        return cmd_search(a)
    if a.cmd == "recent":
        return cmd_recent(a)
    if a.cmd == "stats":
        return cmd_stats(a)
    return 2


if __name__ == "__main__":
    sys.exit(main())
