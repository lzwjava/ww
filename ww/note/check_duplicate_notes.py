import os
import re
from pathlib import Path
from typing import Optional

from ww.note.create_note_utils import (
    get_base_path,
    get_clipboard_content,
    clean_grok_tags,
    clean_content,
)

_WHITESPACE_RE = re.compile(r"\s+")


def _char_similarity(text1, text2):
    """Character-by-character similarity ratio between two strings."""
    if not text1 or not text2:
        return 0.0
    matches = sum(c1 == c2 for c1, c2 in zip(text1, text2))
    return matches / max(len(text1), len(text2))


def _normalize_for_comparison(text):
    """Strip formatting noise before comparing two notes.

    The queue stores raw LLM output while the notes on disk go through
    post-processing (MathJax fix, table fix, trailing-whitespace hooks,
    end-of-file fixer). Two notes with identical bodies therefore used to
    look different at creation time: a single "Answer: " vs "Answer:" shift
    made the character-by-character similarity drop below the threshold, and
    the duplicate only got caught later by the pre-commit hook.

    Removing *all* whitespace makes the comparison insensitive to line
    wrapping, blank lines, trailing spaces and Markdown table padding.
    """
    if not text:
        return ""
    return _WHITESPACE_RE.sub("", text)


def _are_notes_quick_similar(content1, content2):
    """Fast similarity check between two note contents.

    Contents are whitespace-normalized first (see
    ``_normalize_for_comparison``), then the first N and last N characters
    are compared. If either region matches, the notes are duplicates.
    """
    if not content1 or not content2:
        return False

    # Whitespace-only content: compare as-is instead of normalizing to "".
    stripped1 = content1.strip()
    stripped2 = content2.strip()
    if not stripped1 or not stripped2:
        return stripped1 == stripped2

    content1 = _normalize_for_comparison(content1)
    content2 = _normalize_for_comparison(content2)

    len1 = len(content1)
    len2 = len(content2)
    if max(len1, len2) == 0:
        return False

    # Exact match once formatting noise is removed.
    if content1 == content2:
        return True

    # Quick length check within 5% tolerance
    if abs(len1 - len2) / max(len1, len2) > 0.05:
        return False

    # Short content: exact match
    if len1 < 100 or len2 < 100:
        return content1.strip() == content2.strip()

    # Check first 200 chars
    first_match = False
    first200_1 = content1[:200]
    first200_2 = content2[:200]
    if first200_1[:100] == first200_2[:100]:
        if _char_similarity(first200_1, first200_2) >= 0.90:
            first_match = True

    # Check last 200 chars
    last_match = False
    last200_1 = content1[-200:]
    last200_2 = content2[-200:]
    if last200_1[-100:] == last200_2[-100:]:
        if _char_similarity(last200_1, last200_2) >= 0.90:
            last_match = True

    return first_match or last_match


def strip_frontmatter(content):
    """Remove a leading YAML front-matter block from a string, if present."""
    if content.startswith("---"):
        sections = content.split("---", 2)
        if len(sections) >= 3:
            return sections[2]
    return content


def _extract_content_without_frontmatter(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return strip_frontmatter(content).strip()
    except Exception as e:
        print(f"[warn] Error reading {file_path}: {e}")
        return ""


def find_duplicate_note(
    content: str, notes_dir: Optional[str] = None, limit: int = 200
) -> Optional[Path]:
    """Return the first existing note whose body matches ``content``.

    This is the single source of truth used both when a note is enqueued and
    right before it is written to disk. Comparing normalized content means the
    check behaves the same on raw queue input and on already-processed notes.
    """
    if not content or not content.strip():
        return None

    if notes_dir is None:
        notes_dir = os.path.join(get_base_path(), "notes")

    notes_path = Path(notes_dir)
    if not notes_path.exists():
        return None

    body = strip_frontmatter(content)
    if not _normalize_for_comparison(body):
        return None

    note_files = sorted(
        notes_path.glob("*.md"), key=lambda f: f.stat().st_mtime, reverse=True
    )

    for note_file in note_files[:limit]:
        existing_content = _extract_content_without_frontmatter(note_file)
        if _are_notes_quick_similar(body, existing_content):
            return note_file

    return None


def _is_duplicate_of_any(clipboard_content, note_files):
    for note_file in note_files:
        try:
            note_content = _extract_content_without_frontmatter(note_file)
            if _are_notes_quick_similar(clipboard_content, note_content):
                print(f"[warn] DUPLICATE FOUND: Content similar to {note_file.name}")
                return True
        except Exception as e:
            print(f"[warn] Error checking {note_file.name}: {e}")
    return False


def check_duplicate_notes(notes_dir=None) -> bool:
    """Check if clipboard content already exists in the latest 200 notes.

    Returns True if a duplicate is found, False otherwise.
    """
    if notes_dir is None:
        notes_dir = os.path.join(get_base_path(), "notes")
    clipboard_content = get_clipboard_content()
    if not clipboard_content or not clipboard_content.strip():
        print("[info] No content in clipboard")
        return False

    clipboard_content = clean_grok_tags(clipboard_content)
    clipboard_content = clean_content(clipboard_content)

    notes_path = Path(notes_dir)
    if not notes_path.exists():
        print(f"[warn] Notes directory not found: {notes_path}")
        return False

    note_files = list(notes_path.glob("*.md"))
    if not note_files:
        print("[info] No notes found")
        return False

    note_files.sort(key=lambda f: f.stat().st_mtime, reverse=True)
    latest_notes = note_files[1:]  # Exclude newest file (current clipboard)

    print(f"[info] Checking against latest {len(latest_notes)} notes...")
    return _is_duplicate_of_any(clipboard_content, latest_notes)
