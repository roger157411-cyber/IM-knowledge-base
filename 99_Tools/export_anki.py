#!/usr/bin/env python3
"""
Obsidian IM Knowledge Base -> Anki Flashcard Exporter (Zero External Dependencies)

Scans all Markdown files in the vault for standardized flashcard lines:
    - Q: <question> :: A: <answer>

Automatically attaches hierarchical Anki tags based on each file's YAML frontmatter
(subspecialty, tags, and source note filename), and writes an Anki-importable TSV file.

Usage:
    python3 99_Tools/export_anki.py
    python3 99_Tools/export_anki.py --subspecialty CV
    python3 99_Tools/export_anki.py --output 99_Tools/my_deck.tsv
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

CARD_PATTERN = re.compile(r"^\s*[-*]\s*Q:\s*(.+?)\s*::\s*A:\s*(.+?)\s*$")
IGNORED_DIRS = {".obsidian", "90_Templates", "99_Tools", "99_Attachments", ".git"}


def parse_frontmatter(text: str) -> Dict[str, object]:
    """Minimal zero-dependency YAML frontmatter parser for subspecialty & tags."""
    meta: Dict[str, object] = {"subspecialty": "General", "tags": []}
    if not text.startswith("---"):
        return meta

    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return meta

    in_tags = False
    tags: List[str] = []
    for raw_line in lines[1:end_idx]:
        line = raw_line.split("#", 1)[0].rstrip()
        if not line.strip():
            continue

        if re.match(r"^subspecialty\s*:", line):
            in_tags = False
            val = line.split(":", 1)[1].strip().strip('"').strip("'")
            if val:
                meta["subspecialty"] = val
        elif re.match(r"^tags\s*:", line):
            val = line.split(":", 1)[1].strip()
            if val.startswith("[") and val.endswith("]"):
                for item in val[1:-1].split(","):
                    cleaned = item.strip().strip('"').strip("'")
                    if cleaned:
                        tags.append(cleaned)
                in_tags = False
            else:
                in_tags = True
        elif in_tags and line.lstrip().startswith("- "):
            cleaned = line.lstrip()[2:].strip().strip('"').strip("'")
            if cleaned:
                tags.append(cleaned)
        elif not line.startswith(" ") and not line.startswith("\t"):
            in_tags = False

    meta["tags"] = tags
    return meta


def format_html_field(text: str) -> str:
    """Escape HTML and convert simple Markdown bold/code for clean Anki rendering."""
    escaped = html.escape(text.strip())
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped)
    escaped = re.sub(r"`(.+?)`", r"<code>\1</code>", escaped)
    return escaped


def normalize_tag(raw: str) -> str:
    """Convert Obsidian tags (e.g., board/high-yield) into Anki hierarchical tags (board::high-yield)."""
    cleaned = raw.strip().lstrip("#").replace("/", "::").replace(" ", "_")
    return re.sub(r"[^A-Za-z0-9_:\-]", "", cleaned)


def extract_cards(vault_root: Path, subspecialty_filter: str | None = None) -> List[Tuple[str, str, str, str]]:
    """Return list of (front, back, anki_tags, subspecialty)."""
    cards: List[Tuple[str, str, str, str]] = []

    for md_file in sorted(vault_root.rglob("*.md")):
        rel_parts = md_file.relative_to(vault_root).parts
        if any(part in IGNORED_DIRS for part in rel_parts):
            continue

        content = md_file.read_text(encoding="utf-8")
        meta = parse_frontmatter(content)
        subspecialty = str(meta.get("subspecialty", "General"))

        if subspecialty_filter and subspecialty.lower() != subspecialty_filter.lower():
            continue

        note_tags = [f"IM::{normalize_tag(subspecialty)}", f"source::{normalize_tag(md_file.stem)}"]
        for t in meta.get("tags", []):  # type: ignore[union-attr]
            nt = normalize_tag(str(t))
            if nt:
                note_tags.append(nt)
        anki_tags = " ".join(dict.fromkeys(note_tags))

        for line in content.splitlines():
            match = CARD_PATTERN.match(line)
            if not match:
                continue
            q_raw, a_raw = match.group(1), match.group(2)
            # Skip unfilled template placeholders
            if not a_raw.strip() or "題目內容" in q_raw:
                continue
            front = format_html_field(q_raw)
            back = format_html_field(a_raw)
            cards.append((front, back, anki_tags, subspecialty))

    return cards


def main() -> int:
    vault_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Export IM Obsidian Vault flashcards to Anki TSV.")
    parser.add_argument(
        "--subspecialty",
        "-s",
        help="Optional filter by subspecialty (e.g., CV, Chest, Nephro, ID, GI, Endo)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=str(vault_root / "99_Tools" / "anki_export.tsv"),
        help="Output TSV path (default: 99_Tools/anki_export.tsv)",
    )
    args = parser.parse_args()

    cards = extract_cards(vault_root, args.subspecialty)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("#separator:tab\n")
        fh.write("#html:true\n")
        fh.write("#tags column:3\n")
        for front, back, tags, _ in cards:
            fh.write(f"{front}\t{back}\t{tags}\n")

    counts = Counter(sub for _, _, _, sub in cards)
    print(f"✅ 成功匯出 {len(cards)} 張 Anki 閃卡至：{out_path}")
    if counts:
        print("\n各次專科／分類閃卡統計：")
        for sub, cnt in sorted(counts.items()):
            print(f"  - {sub}: {cnt} 張")
    else:
        print("⚠️ 未找到符合條件的閃卡。請確認筆記內格式為：- Q: 問題 :: A: 答案")
    return 0


if __name__ == "__main__":
    sys.exit(main())
