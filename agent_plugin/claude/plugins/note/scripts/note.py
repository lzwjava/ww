#!/usr/bin/env python3
"""Queue a Claude Code assistant response to the ww note queue.

Port of the pi `note` extension. Writes the same JSON array format as
ww/note/note_queue.py so `ww note watch` picks entries up.

Usage:
  note.py [--session ID] [N] [--title "Title"] [-p|--private]
"""

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

QUEUE_FILE = Path.home() / ".config" / "ww" / "note_queue.json"
PROJECTS_DIR = Path.home() / ".claude" / "projects"
REASONING_RE = re.compile(
    r"<(thinking|reasoning|scratchpad)>[\s\S]*?</\1>", re.IGNORECASE
)


def parse_args(argv):
    parser = argparse.ArgumentParser(prog="/note")
    parser.add_argument("number", nargs="?", type=int)
    parser.add_argument("--session", default="")
    parser.add_argument("--title")
    parser.add_argument("-p", "--private", action="store_true")
    return parser.parse_args(argv)


def project_slug(cwd):
    return re.sub(r"[^A-Za-z0-9]", "-", cwd)


def find_by_session(session):
    matches = sorted(PROJECTS_DIR.glob(f"*/{session}.jsonl"))
    if matches:
        return matches[0]
    else:
        return None


def newest_in_cwd_project():
    project_dir = PROJECTS_DIR / project_slug(os.getcwd())
    files = sorted(project_dir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if files:
        return files[-1]
    else:
        raise FileNotFoundError(f"No Claude Code transcript in {project_dir}")


def find_transcript(session):
    looks_valid = re.fullmatch(r"[0-9a-fA-F-]{36}", session) is not None
    if looks_valid:
        found = find_by_session(session)
        if found is not None:
            return found
        else:
            return newest_in_cwd_project()
    else:
        return newest_in_cwd_project()


def read_entries(path):
    entries = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            stripped = line.strip()
            if stripped:
                entries.append(json.loads(stripped))
            else:
                pass
    return entries


def text_blocks(content):
    if isinstance(content, str):
        return [content]
    elif isinstance(content, list):
        return [
            b["text"]
            for b in content
            if isinstance(b, dict) and b.get("type") == "text" and "text" in b
        ]
    else:
        return []


def is_main_assistant(entry):
    message = entry.get("message") or {}
    is_assistant = (
        entry.get("type") == "assistant" and message.get("role") == "assistant"
    )
    return is_assistant and not entry.get("isSidechain", False)


def assistant_texts(entries):
    """Merge text blocks per assistant message id, in order; drop empty ones."""
    merged = {}
    for entry in filter(is_main_assistant, entries):
        message = entry["message"]
        key = message.get("id") or entry.get("uuid")
        merged.setdefault(key, []).extend(text_blocks(message.get("content")))
    texts = [clean("\n".join(parts)) for parts in merged.values()]
    return [t for t in texts if t]


def clean(text):
    return REASONING_RE.sub("", text).strip()


def pick(texts, number):
    if not texts:
        raise ValueError("No assistant responses to save.")
    elif number is None:
        return texts[-1]
    elif 1 <= number <= len(texts):
        return texts[number - 1]
    else:
        raise ValueError(f"Invalid response number. Use 1-{len(texts)}.")


def load_queue():
    if not QUEUE_FILE.exists():
        return []
    else:
        try:
            parsed = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
        return parsed if isinstance(parsed, list) else []


def save_queue(queue):
    QUEUE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = QUEUE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(queue, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, QUEUE_FILE)


def make_entry(text, title, private):
    digest = hashlib.sha256(text.encode()).hexdigest()[:12]
    entry = {
        "id": digest,
        "content": text,
        "content_hash": digest,
        "queued_at": datetime.now().isoformat(timespec="seconds"),
        "status": "pending",
        "type": "note",
        "note_path": None,
    }
    if title:
        entry["title"] = title
    else:
        pass
    if private:
        entry["private"] = True
    else:
        pass
    return entry


def enqueue(entry):
    queue = load_queue()
    dupes = [
        e
        for e in queue
        if e.get("content_hash") == entry["content_hash"]
        and e.get("status") == "pending"
    ]
    if dupes:
        raise ValueError(
            f"Duplicate content already queued (id={dupes[0]['id']}, "
            f"queued at {dupes[0].get('queued_at')})"
        )
    else:
        queue.append(entry)
        save_queue(queue)


def main(argv):
    args = parse_args(argv)
    try:
        transcript = find_transcript(args.session)
        text = pick(assistant_texts(read_entries(transcript)), args.number)
        entry = make_entry(text, args.title, args.private)
        enqueue(entry)
    except (ValueError, FileNotFoundError, OSError) as err:
        print(err)
        return 1
    label = " (private)" if args.private else ""
    print(
        f"Enqueued{label} (id={entry['id']}, {len(text)} chars). Queue: {QUEUE_FILE}\n"
        "External watcher (if running) will process it automatically."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
