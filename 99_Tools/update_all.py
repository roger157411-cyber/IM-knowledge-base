#!/usr/bin/env python3
"""
IM Knowledge Base — One-Click Full Sync & Health Check
Run this after editing or adding ANY .md note:
    python3 99_Tools/update_all.py
Optional flag:
    python3 99_Tools/update_all.py --pages   # Also copies WebApp to index.html for GitHub Pages
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
VAULT_ROOT = TOOLS_DIR.parent


def run_step(title: str, script: Path):
    print(f"\n▶ {title} ...")
    res = subprocess.run([sys.executable, str(script)], cwd=str(VAULT_ROOT))
    if res.returncode != 0:
        sys.exit(f"❌ 執行失敗：{script.name} (exit={res.returncode})")


def check_svg_and_hygiene():
    print("\n▶ 4/4 SVG XML 與格式健康檢查 ...")
    svg_cnt = 0
    errors = []
    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "99_Tools"]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            p = Path(root) / fn
            txt = p.read_text(encoding="utf-8")
            if fn == "STYLE_GUIDE.md":
                continue
            for m in re.finditer(r"<figure[^>]*>.*?</figure>", txt, re.S):
                if "\n\n" in m.group(0):
                    errors.append(f"{p.relative_to(VAULT_ROOT)}: <figure> 內含空白行")
            for m in re.finditer(r"<svg\b.*?</svg>", txt, re.S):
                svg_cnt += 1
                try:
                    ET.fromstring(m.group(0))
                except Exception as e:
                    errors.append(f"{p.relative_to(VAULT_ROOT)}: SVG XML 錯誤 ({e})")
    if errors:
        for err in errors:
            print("  ❌", err)
        sys.exit(1)
    print(f"  ✅ 全庫 {svg_cnt} 組 SVG 皆為合法 XML，0 處格式錯誤！")


def main():
    parser = argparse.ArgumentParser(description="一鍵同步重建 IM Knowledge Base")
    parser.add_argument("--pages", action="store_true", help="同步複製 IM_Knowledge_Base_WebApp.html 至 index.html (供 GitHub Pages 部署)")
    args = parser.parse_args()

    print("=" * 64)
    print("🔄 IM Knowledge Base 一鍵更新管線啟動")
    print("=" * 64)

    run_step("1/4 重建離線單檔網頁版 (IM_Knowledge_Base_WebApp.html)", TOOLS_DIR / "build_webapp.py")
    run_step("2/4 匯出最新 Anki 閃卡 (99_Tools/anki_export.tsv)", TOOLS_DIR / "export_anki.py")

    sync_script = TOOLS_DIR / "sync_preview.py"
    if sync_script.exists():
        run_step("3/4 同步預覽介面（若本機環境無預覽檔將自動略過）", sync_script)

    run_step("3.5/4 指引保鮮與複習日期稽核", TOOLS_DIR / "audit_vault.py")
    check_svg_and_hygiene()

    if args.pages:
        src = VAULT_ROOT / "IM_Knowledge_Base_WebApp.html"
        dst = VAULT_ROOT / "index.html"
        shutil.copy2(src, dst)
        print(f"\n🌐 已同步產生 GitHub Pages 入口：{dst.name}")

    print("\n" + "=" * 64)
    print("🎉 全部同步完成！可直接開啟 Obsidian、IM_Knowledge_Base_WebApp.html 或匯入 Anki。")
    print("=" * 64)


if __name__ == "__main__":
    main()
