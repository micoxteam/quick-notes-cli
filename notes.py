#!/usr/bin/env python3
"""Minimal CLI for managing local Markdown notes."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
import re
import sys

DEFAULT_NOTES_DIR = Path.home() / ".quick-notes"


def slugify(title: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", title.strip().lower()).strip("-")
    return slug or "note"


def add_note(notes_dir: Path, title: str, body: str) -> Path:
    notes_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = notes_dir / f"{timestamp}-{slugify(title)}.md"
    content = f"# {title.strip()}\n\n{body.strip()}\n"
    path.write_text(content, encoding="utf-8")
    return path


def list_notes(notes_dir: Path) -> list[Path]:
    if not notes_dir.exists():
        return []
    return sorted(notes_dir.glob("*.md"), reverse=True)


def search_notes(notes_dir: Path, query: str) -> list[Path]:
    needle = query.lower()
    matches: list[Path] = []
    for path in list_notes(notes_dir):
        if needle in path.name.lower() or needle in path.read_text(encoding="utf-8").lower():
            matches.append(path)
    return matches


def delete_note(notes_dir: Path, filename: str) -> bool:
    target = (notes_dir / filename).resolve()
    if target.parent != notes_dir.resolve() or not target.exists():
        return False
    target.unlink()
    return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage plain-text and Markdown notes.")
    parser.add_argument(
        "--dir",
        type=Path,
        default=DEFAULT_NOTES_DIR,
        help="Directory where notes are stored (default: ~/.quick-notes)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Create a new note")
    p_add.add_argument("title", help="Note title")
    p_add.add_argument("body", nargs="?", default="", help="Note content")

    sub.add_parser("list", help="List saved notes")

    p_search = sub.add_parser("search", help="Search notes by keyword")
    p_search.add_argument("query", help="Search query")

    p_delete = sub.add_parser("delete", help="Delete a note by filename")
    p_delete.add_argument("filename", help="Filename inside the notes directory")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    notes_dir: Path = args.dir

    if args.command == "add":
        path = add_note(notes_dir, args.title, args.body)
        print(f"Saved: {path.name}")
        return 0

    if args.command == "list":
        files = list_notes(notes_dir)
        if not files:
            print("No notes found.")
            return 0
        for path in files:
            print(path.name)
        return 0

    if args.command == "search":
        matches = search_notes(notes_dir, args.query)
        if not matches:
            print("No matching notes.")
            return 0
        for path in matches:
            print(path.name)
        return 0

    if args.command == "delete":
        if delete_note(notes_dir, args.filename):
            print(f"Deleted: {args.filename}")
            return 0
        print(f"Note not found: {args.filename}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
