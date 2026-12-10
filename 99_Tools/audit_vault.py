#!/usr/bin/env python3
"""
IM Knowledge Base — Vault Health & Guideline Freshness Auditor
Usage: python3 99_Tools/audit_vault.py [--stale-days 180]
Zero external dependencies (Python 3 standard library only).
"""

import argparse
import datetime
import os
import re
import sys
from pathlib import Path


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        kv = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line.strip())
        if kv:
            meta[kv.group(1)] = kv.group(2).strip().strip('"').strip("'")
    return meta


def parse_date(val: str):
    if not val:
        return None
    try:
        return datetime.date.fromisoformat(val[:10])
    except ValueError:
        return None


def main():
    parser = argparse.ArgumentParser(description="Audit IM Knowledge Base note freshness & flashcard coverage.")
    parser.add_argument("--stale-days", type=int, default=180, help="Flag notes older than N days (default: 180)")
    args = parser.parse_args()

    vault_root = Path(__file__).resolve().parent.parent
    today = datetime.date.today()

    disease_notes = []
    overdue_reviews = []
    stale_guidelines = []
    total_cards = 0

    for root, dirs, files in os.walk(vault_root):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("90_Templates", "99_Tools")]
        for fn in sorted(files):
            if not fn.endswith(".md"):
                continue
            path = Path(root) / fn
            text = path.read_text(encoding="utf-8")
            meta = parse_frontmatter(text)
            cards = len(re.findall(r"^\s*-\s*Q:\s*.+?::\s*A:\s*.+$", text, flags=re.M))
            total_cards += cards

            if meta.get("type") == "disease":
                rel = path.relative_to(vault_root)
                lr = parse_date(meta.get("last_reviewed", ""))
                nr = parse_date(meta.get("next_review", ""))
                gv = meta.get("guideline_version", "N/A")
                sub = meta.get("subspecialty", "?")
                disease_notes.append((sub, str(rel), gv, lr, nr, cards))
                if nr and nr <= today:
                    overdue_reviews.append((str(rel), str(nr)))
                if lr and (today - lr).days > args.stale_days:
                    stale_guidelines.append((str(rel), str(lr), (today - lr).days))

    print("=" * 68)
    print(f"🏥 IM Knowledge Base 健康度與指引保鮮報告 ({today.isoformat()})")
    print("=" * 68)
    print(f"📚 核心疾病／專題筆記：{len(disease_notes)} 篇 ｜ 🃏 總閃卡數：{total_cards} 張\n")

    print(f"{'科別':<8} {'閃卡':>4}  {'最後檢視':<12} {'檔案路徑'}")
    print("-" * 68)
    for sub, rel, gv, lr, nr, cards in sorted(disease_notes):
        print(f"{sub:<8} {cards:>4}  {str(lr or '未填'):<12} {rel}")

    print("\n⏰ 排程到期應複習筆記 (next_review <= 今天):")
    if overdue_reviews:
        for rel, nr in overdue_reviews:
            print(f"  - {rel} (排定：{nr})")
    else:
        print("  ✅ 目前無逾期複習筆記")

    print(f"\n⚠️ 超過 {args.stale_days} 天未查核最新指引之筆記:")
    if stale_guidelines:
        for rel, lr, days in stale_guidelines:
            print(f"  - {rel} (上次檢視：{lr}，已 {days} 天)")
    else:
        print(f"  ✅ 所有筆記皆於近 {args.stale_days} 天內更新！")
    print("=" * 68)


if __name__ == "__main__":
    main()
