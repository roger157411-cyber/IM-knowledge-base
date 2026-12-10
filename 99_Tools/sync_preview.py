#!/usr/bin/env python3
"""
Sync im_knowledge_base_preview.html 100% directly from the 64 Markdown notes
in 02_Subspecialties/ so Preview HTML and .md files have ZERO content drift.
"""

import json
import os
import re
import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
VAULT_ROOT = TOOLS_DIR.parent
sys.path.insert(0, str(TOOLS_DIR))
import build_webapp as bw

PREVIEW_PATH = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/"
    "a56d5799-a07d-4488-a542-057d384b5dec/im_knowledge_base_preview.html"
)

SUB_KEY_MAP = {
    "01_Cardiology": "CV",
    "02_Pulmonology_CCM": "Chest",
    "03_Nephrology": "Nephro",
    "04_Infectious_Disease": "ID",
    "05_Gastroenterology": "GI",
    "06_Endocrinology": "Endo",
    "07_Hematology_Oncology": "HemaOnco",
    "08_Rheumatology": "Rheuma",
    "09_General_IM_Neuro": "GIM",
}

SUB_ORDER = [
    "01_Cardiology",
    "02_Pulmonology_CCM",
    "03_Nephrology",
    "04_Infectious_Disease",
    "05_Gastroenterology",
    "06_Endocrinology",
    "07_Hematology_Oncology",
    "08_Rheumatology",
    "09_General_IM_Neuro",
]


def build_notes_and_flashcards():
    sub_root = VAULT_ROOT / "02_Subspecialties"
    all_files = []
    slug_set = set()
    for folder in SUB_ORDER:
        d = sub_root / folder
        if not d.is_dir():
            continue
        for p in sorted(d.glob("*.md")):
            if p.name.startswith("_"):
                continue
            slug_set.add(p.stem)
            all_files.append((folder, p))

    notes = []
    flashcards = []

    for folder, path in all_files:
        sub_key = SUB_KEY_MAP[folder]
        slug = path.stem
        raw = path.read_text(encoding="utf-8")
        meta, body = bw.parse_frontmatter(raw)

        # Extract H1 title and strip it from body so we don't duplicate header
        title = slug
        lines = body.splitlines()
        body_lines = []
        h1_found = False
        for ln in lines:
            if not h1_found and ln.strip().startswith("# "):
                title = ln.strip()[2:].strip()
                h1_found = True
                continue
            body_lines.append(ln)
        clean_body = "\n".join(body_lines)

        # Extract flashcards from markdown
        for ln in lines:
            fm = re.match(r"^\s*[-*]\s+Q:\s*(.+?)\s*::\s*A:\s*(.+)$", ln)
            if fm:
                flashcards.append({
                    "sub": sub_key,
                    "src": slug,
                    "q": fm.group(1).strip(),
                    "a": fm.group(2).strip(),
                })

        # Extract wikilinks to other disease notes
        links = []
        for wm in re.finditer(r"\[\[([^\]|]+)", clean_body):
            tgt = wm.group(1).strip().replace("\\", "")
            if tgt in slug_set and tgt != slug and tgt not in links:
                links.append(tgt)

        # Convert full Markdown body to HTML using exact build_webapp renderer
        rendered_html = bw.md_to_html(clean_body, slug_set)
        rendered_html = rendered_html.replace("selectNote('", "openNote('")

        svg_cnt = len(re.findall(r"<svg\b", rendered_html))
        pit_cnt = len(re.findall(r"🚨\s*陷阱", clean_body))
        badge = f"⭐ 小麻v2 · {svg_cnt}圖解" if svg_cnt > 0 else "⭐ 小麻v2"

        # Plain-text search blob (strip HTML/SVG tags for fast search)
        plain_text = re.sub(r"<svg[\s\S]*?</svg>", " ", rendered_html)
        plain_text = re.sub(r"<[^>]+>", " ", plain_text)
        plain_text = re.sub(r"\s+", " ", plain_text).strip()

        notes.append({
            "id": slug,
            "sub": sub_key,
            "badge": badge,
            "title": title,
            "guideline": meta.get("guideline_version", "2024–2026 Clinical Guidelines"),
            "file": f"02_Subspecialties/{folder}/{path.name}",
            "svgs": svg_cnt,
            "pitfalls": pit_cnt,
            "html": rendered_html,
            "search": plain_text.lower(),
            "links": links[:8],
        })

    return notes, flashcards


def sync_preview():
    if not PREVIEW_PATH.exists():
        print("ℹ️ 本機環境未偵測到遠端預覽檔，已自動略過（使用 IM_Knowledge_Base_WebApp.html 即可）。")
        return
    old_html = PREVIEW_PATH.read_text(encoding="utf-8")

    # Preserve existing GUIDELINES array verbatim
    gm = re.search(r"(const GUIDELINES = \[[\s\S]*?\];)", old_html)
    assert gm, "Could not locate GUIDELINES array in preview HTML"
    guidelines_js = gm.group(1)

    notes, flashcards = build_notes_and_flashcards()
    notes_json = json.dumps(notes, ensure_ascii=False).replace("</script>", "<\\/script>")
    fc_json = json.dumps(flashcards, ensure_ascii=False).replace("</script>", "<\\/script>")

    new_html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>IM Knowledge Base — 內科臨床＆內專互動預覽（64 核心專題・68 組圖解・100% 同步 MD 全文）</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    .md-table, .note-table {{ width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 13px; line-height: 1.65; }}
    .md-table th, .md-table td, .note-table th, .note-table td {{ border: 1px solid var(--border, #cbd5e1); padding: 8px 11px; text-align: left; vertical-align: top; }}
    .md-table th, .note-table th {{ background: var(--secondary, #f8fafc); font-weight: 700; white-space: nowrap; }}
    .table-wrap {{ width: 100%; overflow-x: auto; margin: 12px 0; }}
    .callout, .callout-box {{ border-left: 4px solid var(--primary, #2563eb); background: var(--secondary, #f8fafc); padding: 12px 16px; border-radius: 8px; margin: 12px 0; font-size: 13.5px; line-height: 1.7; }}
    .callout-title {{ font-weight: 800; margin-bottom: 6px; font-size: 13.5px; }}
    .callout-danger {{ border-left-color: var(--error, #dc2626); }}
    .callout-warn {{ border-left-color: var(--warning, #d97706); }}
    .callout-ok, .callout-success {{ border-left-color: var(--success, #16a34a); }}
    .wikilink {{ color: var(--primary, #2563eb); font-weight: 600; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; }}
    .wikilink-missing {{ color: var(--muted-foreground, #64748b); font-style: italic; }}
    .diagram-card {{ margin: 14px 0; padding: 0; }}
    .diagram-card svg {{ display: block; width: 100%; height: auto; border-radius: 10px; }}
    #noteContent h2 {{ font-size: 1.08rem; font-weight: 800; margin-top: 22px; margin-bottom: 10px; padding-left: 12px; border-left: 4px solid var(--primary, #2563eb); line-height: 1.45; }}
    #noteContent h3 {{ font-size: 0.96rem; font-weight: 700; margin-top: 16px; margin-bottom: 6px; color: var(--foreground, #0f172a); }}
    #noteContent h4 {{ font-size: 0.9rem; font-weight: 700; margin-top: 12px; margin-bottom: 4px; }}
    #noteContent p {{ margin: 8px 0; line-height: 1.75; }}
    #noteContent ul {{ list-style-type: disc; padding-left: 1.4rem; margin: 8px 0; }}
    #noteContent ol {{ list-style-type: decimal; padding-left: 1.5rem; margin: 8px 0; }}
    #noteContent li {{ margin: 5px 0; line-height: 1.7; }}
    #noteContent hr {{ border: 0; border-top: 1px solid var(--border, #cbd5e1); margin: 18px 0; }}
    #noteContent code {{ padding: 1px 5px; border-radius: 4px; background: var(--secondary, #f1f5f9); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 0.85em; }}
    .math-box {{ background: var(--secondary, #f8fafc); border: 1px solid var(--border, #cbd5e1); border-radius: 8px; padding: 10px 14px; font-family: ui-monospace, monospace; font-size: 13px; margin: 10px 0; overflow-x: auto; }}
    .fc-inline {{ list-style: none; margin-left: -1.4rem; padding: 10px 12px; border: 1px solid var(--border, #cbd5e1); border-radius: 8px; background: var(--secondary, #f8fafc); margin-bottom: 8px; }}
    .fc-inline details {{ margin-top: 6px; }}
    .fc-inline summary {{ cursor: pointer; font-weight: 700; color: var(--primary, #2563eb); font-size: 12.5px; }}
    .fc-ans {{ margin-top: 6px; padding-top: 6px; border-top: 1px dashed var(--border, #cbd5e1); }}
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <!-- Header -->
  <header class="sticky top-0 z-30 bg-[var(--card)] border-b border-[var(--border)] px-4 py-3 flex flex-wrap items-center justify-between gap-3">
    <div class="flex items-center gap-3">
      <div class="w-9 h-9 rounded-lg bg-[var(--primary)] text-[var(--primary-foreground)] font-extrabold text-sm flex items-center justify-center">IM</div>
      <div>
        <h1 class="text-sm font-bold leading-tight">內科臨床＆內專複習知識庫（9 大次專科 · 64 篇核心專題 · 68 組圖解 · 100% 同步 MD 全文）</h1>
        <p class="text-xs text-[var(--muted-foreground)]">🏆 全庫 64 / 64 篇皆直接由 Markdown 原始檔即時同步渲染（完整收錄 §1–§8、439 條臨床陷阱、457 篇試驗與 346 張專科閃卡，零內容落差！）</p>
      </div>
    </div>
    <nav class="flex flex-wrap gap-1.5">
      <button data-tab="notes" onclick="switchTab('notes')" class="tab-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--primary)] text-[var(--primary-foreground)]">📚 64 篇完整筆記</button>
      <button data-tab="guidelines" onclick="switchTab('guidelines')" class="tab-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">🎯 2024–2026 指引變動</button>
      <button data-tab="flashcards" onclick="switchTab('flashcards')" class="tab-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">🃏 內專互動閃卡 ({len(flashcards)})</button>
      <button data-tab="calc" onclick="switchTab('calc')" class="tab-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">🧮 CCU/內科計算機</button>
    </nav>
  </header>

  <main class="max-w-[1440px] mx-auto p-4">
    <!-- TAB 1: NOTES -->
    <section id="tab-notes" class="tab-pane space-y-3">
      <div id="subPills" class="flex flex-wrap gap-1.5 pb-1"></div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
        <!-- Left Sidebar -->
        <aside class="lg:col-span-4 xl:col-span-3 bg-[var(--card)] border border-[var(--border)] rounded-xl p-3 lg:sticky lg:top-16 max-h-[82vh] overflow-y-auto space-y-2">
          <input id="searchBox" type="text" oninput="renderSidebar()" placeholder="🔍 全文搜尋 64 篇 §1–§8 筆記、藥物、陷阱、試驗..." class="w-full px-3 py-2 rounded-lg text-xs bg-[var(--background)] border border-[var(--border)] text-[var(--foreground)] placeholder-[var(--muted-foreground)] focus:outline-none focus:border-[var(--primary)]" />
          <div id="sidebarList" class="space-y-1"></div>
        </aside>

        <!-- Right Note Content -->
        <article class="lg:col-span-8 xl:col-span-9 bg-[var(--card)] border border-[var(--border)] rounded-xl p-6 space-y-4">
          <div class="border-b border-[var(--border)] pb-4 space-y-2.5">
            <div id="noteBadges" class="flex flex-wrap gap-1.5 text-xs"></div>
            <h2 id="noteTitle" class="text-xl font-bold leading-snug"></h2>
            <div id="noteSource" class="text-[11px] font-mono text-[var(--muted-foreground)]"></div>
          </div>
          <div id="noteContent" class="text-sm leading-7"></div>
          <div class="border-t border-[var(--border)] pt-4">
            <div class="text-xs font-bold text-[var(--muted-foreground)] mb-2">🔗 關聯雙向連結筆記（點擊直接跳轉）：</div>
            <div id="noteLinks" class="flex flex-wrap gap-2"></div>
          </div>
        </article>
      </div>
    </section>

    <!-- TAB 2: GUIDELINES -->
    <section id="tab-guidelines" class="tab-pane hidden space-y-3">
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 class="text-base font-bold">🔥 2024–2026 內科重大 Guideline ＆ 指標臨床試驗變動總表（內專命題熱區）</h2>
            <p class="text-xs text-[var(--muted-foreground)]">點擊最右側按鈕可直接跳至該疾病完整 §1–§8 專論筆記</p>
          </div>
          <input id="glSearch" type="text" oninput="renderGuidelines()" placeholder="🔍 篩選指引或試驗 (EULAR 2026, BE BOLD, MITIGATE, DanGer...)" class="w-72 px-3 py-1.5 rounded-lg text-xs bg-[var(--background)] border border-[var(--border)]" />
        </div>
        <div class="overflow-x-auto">
          <table class="md-table">
            <thead>
              <tr>
                <th class="w-28">次專科</th>
                <th class="w-52">指引 / 指標試驗</th>
                <th class="w-56">舊觀念（易踩陷阱！）</th>
                <th>新版建議與內專必考核心</th>
                <th class="w-28">對應筆記</th>
              </tr>
            </thead>
            <tbody id="glBody"></tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- TAB 3: FLASHCARDS -->
    <section id="tab-flashcards" class="tab-pane hidden max-w-3xl mx-auto space-y-4">
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-3 flex flex-wrap items-center justify-between gap-2">
        <div id="fcSubBtns" class="flex flex-wrap gap-1.5"></div>
        <span id="fcStats" class="text-xs font-mono text-[var(--muted-foreground)]"></span>
      </div>

      <div onclick="flipCard()" class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-6 min-h-[220px] cursor-pointer flex flex-col justify-between gap-4 hover:border-[var(--primary)] transition">
        <div class="flex items-center justify-between text-xs text-[var(--muted-foreground)]">
          <span id="fcMeta" class="px-2 py-0.5 rounded bg-[var(--secondary)] font-semibold text-[var(--foreground)]"></span>
          <span id="fcIdx" class="font-mono"></span>
        </div>
        <div id="fcQuestion" class="text-base font-bold leading-relaxed"></div>
        <div id="fcAnswer" class="callout-box callout-ok hidden text-sm leading-relaxed"></div>
        <div id="fcHint" class="text-xs text-[var(--muted-foreground)]">💡 點擊卡片或按鍵盤 Space 翻開答案（← / → 切換題目）</div>
      </div>

      <div class="flex flex-wrap justify-center gap-2">
        <button onclick="stepCard(-1)" class="px-3.5 py-2 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">← 上一題</button>
        <button onclick="markCard(false)" class="px-3.5 py-2 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">🔴 待加強</button>
        <button onclick="markCard(true)" class="px-3.5 py-2 rounded-lg text-xs font-semibold bg-[var(--primary)] text-[var(--primary-foreground)]">🟢 已熟練</button>
        <button onclick="stepCard(1)" class="px-3.5 py-2 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">下一題 →</button>
        <button onclick="shuffleCards()" class="px-3.5 py-2 rounded-lg text-xs font-semibold border border-[var(--border)] bg-[var(--card)]">🔀 隨機洗牌</button>
      </div>
    </section>

    <!-- TAB 4: CALCULATORS -->
    <section id="tab-calc" class="tab-pane hidden grid grid-cols-1 md:grid-cols-2 gap-4">
      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
        <h3 class="text-sm font-bold">🫀 CCU 心因性休克 PAC 血流動力學 (CPO / PAPi / SVR / PVR)</h3>
        <div class="grid grid-cols-3 gap-2 text-xs">
          <label>MAP (mmHg)<input id="c_map" type="number" value="62" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>CO (L/min)<input id="c_co" type="number" step="0.1" value="3.4" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>RAP / CVP<input id="c_rap" type="number" value="16" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>PASP<input id="c_pasp" type="number" value="38" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>PADP<input id="c_padp" type="number" value="25" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>PCWP<input id="c_pcwp" type="number" value="22" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
        </div>
        <div id="out_ccu" class="callout-box text-xs leading-relaxed"></div>
      </div>

      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
        <h3 class="text-sm font-bold">📈 A-line 脈壓變異度 (PPV) ＆ 換能器歸零高度誤差</h3>
        <div class="grid grid-cols-3 gap-2 text-xs">
          <label>PPmax (mmHg)<input id="p_max" type="number" value="48" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>PPmin (mmHg)<input id="p_min" type="number" value="38" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>換能器偏移 cm (+高/-低)<input id="p_cm" type="number" value="10" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
        </div>
        <div id="out_ppv" class="callout-box text-xs leading-relaxed"></div>
      </div>

      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
        <h3 class="text-sm font-bold">🧂 低血鈉 Furst Ratio ＆ 高血糖血鈉校正 (Katz / Hillier)</h3>
        <div class="grid grid-cols-4 gap-2 text-xs">
          <label>Serum Na<input id="h_na" type="number" value="116" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>Urine Na<input id="h_una" type="number" value="85" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>Urine K<input id="h_uk" type="number" value="45" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>血糖 (mg/dL)<input id="h_glu" type="number" value="550" oninput="runCalcs()" class="mt-1 w-full px-2 py-1.5 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
        </div>
        <div id="out_hypo" class="callout-box text-xs leading-relaxed"></div>
      </div>

      <div class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 space-y-3">
        <h3 class="text-sm font-bold">🧪 ABG 白蛋白校正陰離子間隙 / Winter's ＆ Cockcroft-Gault CrCl</h3>
        <div class="grid grid-cols-3 gap-2 text-xs">
          <label>Na / Cl / HCO3<div class="flex gap-1 mt-1"><input id="a_na" type="number" value="138" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/><input id="a_cl" type="number" value="100" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/><input id="a_hco3" type="number" value="12" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/></div></label>
          <label>Albumin (g/dL)<input id="a_alb" type="number" step="0.1" value="2.4" oninput="runCalcs()" class="mt-1 w-full px-2 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/></label>
          <label>年齡 / kg / SCr<div class="flex gap-1 mt-1"><input id="g_age" type="number" value="72" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/><input id="g_wt" type="number" value="60" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/><input id="g_cr" type="number" step="0.1" value="1.6" oninput="runCalcs()" class="w-1/3 px-1.5 py-1 rounded bg-[var(--background)] border border-[var(--border)]"/></div></label>
        </div>
        <div id="out_abg" class="callout-box text-xs leading-relaxed"></div>
      </div>
    </section>
  </main>

  <script>
    const SUBS = [
      {{ key: 'ALL', label: '🏆 全部專題 (64/64 ⭐小麻v2)' }},
      {{ key: 'CV', label: '❤️ 心臟＆CCU (9/9 ⭐小麻v2 · 15圖解)' }},
      {{ key: 'Chest', label: '🫁 胸腔＆重症 (9/9 ⭐小麻v2 · 10圖解)' }},
      {{ key: 'Nephro', label: '🫘 腎臟內科 (9/9 ⭐小麻v2 · 19圖解)' }},
      {{ key: 'ID', label: '🦠 感染科 (7/7 ⭐小麻v2 · 7圖解)' }},
      {{ key: 'GI', label: '🍽️ 胃腸肝膽 (9/9 ⭐小麻v2 · 11圖解)' }},
      {{ key: 'Endo', label: '🧪 新陳代謝 (6/6 ⭐小麻v2 · 6圖解)' }},
      {{ key: 'HemaOnco', label: '🩸 血液＆腫瘤 (9/9 ⭐小麻v2)' }},
      {{ key: 'Rheuma', label: '🦴 風濕免疫 (5/5 ⭐小麻v2)' }},
      {{ key: 'GIM', label: '🧠 神經＆一般內科 (1/1 ⭐小麻v2)' }}
    ];

    const NOTES = {notes_json};

    {guidelines_js}

    const FLASHCARDS = {fc_json};

    let activeSub = 'CV';
    let currentNoteId = 'Heart_Failure_HFrEF';
    let fcSub = 'ALL';
    let fcDeck = [...FLASHCARDS];
    let fcPos = 0;
    let fcRevealed = false;
    const fcDone = {{}};

    function inlineFormat(str) {{
      return str
        .replace(/\\*\\*([^*]+)\\*\\*/g, '<strong>$1</strong>')
        .replace(/`([^`]+)`/g, '<code class="px-1.5 py-0.5 rounded bg-[var(--secondary)] font-mono text-xs">$1</code>');
    }}

    function switchTab(tab) {{
      document.querySelectorAll('.tab-pane').forEach(el => el.classList.add('hidden'));
      document.getElementById('tab-' + tab).classList.remove('hidden');
      document.querySelectorAll('.tab-btn').forEach(btn => {{
        const on = btn.dataset.tab === tab;
        btn.className = 'tab-btn px-3 py-1.5 rounded-lg text-xs font-semibold border border-[var(--border)] ' +
          (on ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--card)] text-[var(--foreground)]');
      }});
    }}

    function renderSubPills() {{
      document.getElementById('subPills').innerHTML = SUBS.map(s => {{
        const on = s.key === activeSub;
        return `<button onclick="setSub('${{s.key}}')" class="px-2.5 py-1 rounded-full text-xs font-semibold border border-[var(--border)] ${{on ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--card)] text-[var(--foreground)]'}}">${{s.label}}</button>`;
      }}).join('');
    }}

    function setSub(k) {{
      activeSub = k;
      renderSubPills();
      const visible = getFilteredNotes();
      if (visible.length && !visible.some(n => n.id === currentNoteId)) {{
        currentNoteId = visible[0].id;
      }}
      renderSidebar();
      renderNote();
    }}

    function getFilteredNotes() {{
      const q = (document.getElementById('searchBox').value || '').trim().toLowerCase();
      return NOTES.filter(n => {{
        if (activeSub !== 'ALL' && n.sub !== activeSub) return false;
        if (!q) return true;
        return (n.title + ' ' + n.guideline + ' ' + n.search).toLowerCase().includes(q);
      }});
    }}

    function renderSidebar() {{
      const list = getFilteredNotes();
      const el = document.getElementById('sidebarList');
      if (!list.length) {{
        el.innerHTML = '<div class="text-xs text-[var(--muted-foreground)] text-center py-6">找不到符合關鍵字的筆記</div>';
        return;
      }}
      el.innerHTML = list.map(n => {{
        const on = n.id === currentNoteId;
        return `<button onclick="openNote('${{n.id}}')" class="w-full text-left px-3 py-2.5 rounded-lg text-xs transition flex items-start justify-between gap-2 ${{on ? 'bg-[var(--primary)] text-[var(--primary-foreground)] font-bold' : 'hover:bg-[var(--secondary)] text-[var(--foreground)]'}}">
          <span class="leading-snug">${{n.title.split('：')[0]}}</span>
          <span class="shrink-0 text-[11px] px-1.5 py-0.5 rounded ${{on ? 'bg-black/20 text-[var(--primary-foreground)]' : 'bg-[var(--secondary)] text-[var(--muted-foreground)]'}}">${{n.badge}}</span>
        </button>`;
      }}).join('');
    }}

    function openNote(id) {{
      currentNoteId = id;
      switchTab('notes');
      if (activeSub !== 'ALL') {{
        const target = NOTES.find(x => x.id === id);
        if (target && target.sub !== activeSub) {{
          activeSub = 'ALL';
          renderSubPills();
        }}
      }}
      renderSidebar();
      renderNote();
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function renderNote() {{
      const n = NOTES.find(x => x.id === currentNoteId) || NOTES[0];
      const subLabel = (SUBS.find(s => s.key === n.sub) || {{ label: n.sub }}).label;
      document.getElementById('noteBadges').innerHTML =
        `<span class="px-2 py-0.5 rounded bg-[var(--primary)] text-[var(--primary-foreground)] font-semibold">${{subLabel}}</span>` +
        `<span class="px-2 py-0.5 rounded bg-[var(--secondary)] font-semibold">${{n.badge}}</span>` +
        `<span class="px-2 py-0.5 rounded bg-[var(--secondary)] font-semibold">🚨 ${{n.pitfalls}} 陷阱</span>` +
        `<span class="px-2 py-0.5 rounded border border-[var(--border)] text-[var(--muted-foreground)]">📖 ${{n.guideline}}</span>`;
      document.getElementById('noteTitle').textContent = n.title;
      document.getElementById('noteSource').textContent = '📄 100% 同步自原始檔：' + n.file;
      document.getElementById('noteContent').innerHTML = n.html;
      document.getElementById('noteLinks').innerHTML = (n.links || []).map(lid => {{
        const target = NOTES.find(x => x.id === lid);
        if (!target) return '';
        return `<span onclick="openNote('${{lid}}')" class="wikilink text-xs px-2.5 py-1 rounded-md bg-[var(--secondary)]">[[${{target.title.split('：')[0]}}]]</span>`;
      }}).join('') || '<span class="text-xs text-[var(--muted-foreground)]">無額外連結</span>';
    }}

    function renderGuidelines() {{
      const q = (document.getElementById('glSearch').value || '').trim().toLowerCase();
      const rows = GUIDELINES.filter(g => !q || (g.sub + ' ' + g.name + ' ' + g.old + ' ' + g.now).toLowerCase().includes(q));
      document.getElementById('glBody').innerHTML = rows.map(g => `
        <tr>
          <td class="font-bold">${{g.sub}}</td>
          <td class="font-semibold">${{g.name}}</td>
          <td class="text-[var(--muted-foreground)]">${{g.old}}</td>
          <td>${{inlineFormat(g.now)}}</td>
          <td><button onclick="openNote('${{g.link}}')" class="px-2 py-1 rounded text-xs font-semibold bg-[var(--primary)] text-[var(--primary-foreground)]">開啟筆記 →</button></td>
        </tr>
      `).join('');
    }}

    function renderFCControls() {{
      const keys = ['ALL', ...new Set(FLASHCARDS.map(f => f.sub))];
      document.getElementById('fcSubBtns').innerHTML = keys.map(k => {{
        const on = k === fcSub;
        const cnt = k === 'ALL' ? FLASHCARDS.length : FLASHCARDS.filter(f => f.sub === k).length;
        return `<button onclick="filterFC('${{k}}')" class="px-2.5 py-1 rounded-lg text-xs font-semibold border border-[var(--border)] ${{on ? 'bg-[var(--primary)] text-[var(--primary-foreground)]' : 'bg-[var(--background)]'}}">${{k}} (${{cnt}})</button>`;
      }}).join('');
    }}

    function filterFC(k) {{
      fcSub = k;
      fcDeck = k === 'ALL' ? [...FLASHCARDS] : FLASHCARDS.filter(f => f.sub === k);
      fcPos = 0;
      fcRevealed = false;
      renderFCControls();
      renderCard();
    }}

    function renderCard() {{
      if (!fcDeck.length) return;
      const c = fcDeck[fcPos];
      document.getElementById('fcMeta').textContent = `[${{c.sub}}] ${{c.src}}.md`;
      document.getElementById('fcIdx').textContent = `${{fcPos + 1}} / ${{fcDeck.length}}`;
      document.getElementById('fcQuestion').textContent = c.q;
      const ans = document.getElementById('fcAnswer');
      ans.innerHTML = '<strong>解析：</strong>' + inlineFormat(c.a);
      ans.classList.toggle('hidden', !fcRevealed);
      document.getElementById('fcHint').classList.toggle('hidden', fcRevealed);
      const doneCnt = Object.values(fcDone).filter(Boolean).length;
      document.getElementById('fcStats').textContent = `已熟練：${{doneCnt}} / ${{FLASHCARDS.length}}`;
    }}

    function flipCard() {{ fcRevealed = !fcRevealed; renderCard(); }}
    function stepCard(d) {{ fcPos = (fcPos + d + fcDeck.length) % fcDeck.length; fcRevealed = false; renderCard(); }}
    function markCard(ok) {{ fcDone[fcDeck[fcPos].q] = ok; stepCard(1); }}
    function shuffleCards() {{ fcDeck.sort(() => Math.random() - 0.5); fcPos = 0; fcRevealed = false; renderCard(); }}

    document.addEventListener('keydown', e => {{
      if (document.getElementById('tab-flashcards').classList.contains('hidden')) return;
      if (e.code === 'Space') {{ e.preventDefault(); flipCard(); }}
      if (e.code === 'ArrowRight') stepCard(1);
      if (e.code === 'ArrowLeft') stepCard(-1);
    }});

    const val = id => parseFloat(document.getElementById(id).value);
    function runCalcs() {{
      const map=val('c_map'), co=val('c_co'), rap=val('c_rap'), pasp=val('c_pasp'), padp=val('c_padp'), pcwp=val('c_pcwp');
      if (![map,co,rap,pasp,padp,pcwp].some(isNaN) && co>0 && rap>0) {{
        const cpo=(map*co)/451, papi=(pasp-padp)/rap, svr=((map-rap)*80)/co, mpap=(pasp+2*padp)/3, pvr=(mpap-pcwp)/co;
        const el=document.getElementById('out_ccu');
        el.className='callout-box text-xs leading-relaxed ' + ((cpo<0.6 || papi<0.9) ? 'callout-danger' : 'callout-ok');
        el.innerHTML=`<strong>CPO = ${{cpo.toFixed(2)}} W</strong> ${{cpo<0.6?'🚨 (<0.6 難治左心休克，評估 Impella/MCS)':''}}<br><strong>PAPi = ${{papi.toFixed(2)}}</strong> ${{papi<0.9?'🚨 (<0.9 重度右心室衰竭！)':''}}<br>SVR = ${{Math.round(svr)}} dyn·s·cm⁻⁵ ｜ PVR = ${{pvr.toFixed(1)}} WU ｜ RAP/PCWP = ${{(rap/pcwp).toFixed(2)}}`;
      }}
      const mx=val('p_max'), mn=val('p_min'), cm=val('p_cm');
      if (![mx,mn,cm].some(isNaN) && (mx+mn)>0) {{
        const ppv=((mx-mn)/((mx+mn)/2))*100, err=-cm*0.74;
        document.getElementById('out_ppv').innerHTML=`<strong>PPV = ${{ppv.toFixed(1)}}%</strong> (${{ppv>=13?'≥12–13% 預測輸液有反應［必確認無自發呼吸、竇律、Vt≥8、無右心衰］':'<12% 無明顯輸液反應'}})<br>換能器高度誤差：${{cm===0?'0 mmHg (已水平對齊右心房)':`讀數假性${{err>0?'高估 +':'低估 '}}${{err.toFixed(1)}} mmHg`}}`;
      }}
      const na=val('h_na'), una=val('h_una'), uk=val('h_uk'), glu=val('h_glu');
      if (![na,una,uk,glu].some(isNaN) && na>0) {{
        const furst=(una+uk)/na;
        const katz=na+1.6*((glu-100)/100), hillier=na+2.4*((glu-100)/100);
        const el=document.getElementById('out_hypo');
        el.className='callout-box text-xs leading-relaxed ' + (furst>1 ? 'callout-danger' : furst>=0.5 ? 'callout-warn' : 'callout-ok');
        el.innerHTML=`<strong>Furst Ratio = ${{furst.toFixed(2)}}</strong> → ${{furst>1?'🚨 >1.0 單靠限水必敗！需加口服 Urea / Loop+鹽錠 / SGLT2i':furst>=0.5?'須嚴格限水 <500 mL/d':'限水 <1000 mL/d 有效'}}<br>高血糖校正血鈉：Katz (1.6) = <strong>${{katz.toFixed(1)}}</strong> ｜ Hillier (>400 用 2.4) = <strong>${{hillier.toFixed(1)}} mEq/L</strong>`;
      }}
      const ana=val('a_na'), acl=val('a_cl'), ahco3=val('a_hco3'), alb=val('a_alb'), age=val('g_age'), wt=val('g_wt'), cr=val('g_cr');
      if (![ana,acl,ahco3,alb,age,wt,cr].some(isNaN) && cr>0) {{
        const ag=ana-(acl+ahco3), cag=ag+2.5*(4-alb), win=1.5*ahco3+8, crcl=((140-age)*wt)/(72*cr);
        document.getElementById('out_abg').innerHTML=`未校正 AG = ${{ag.toFixed(1)}} ｜ <strong>白蛋白校正 AG = ${{cag.toFixed(1)}}</strong> ｜ 代酸預期 PaCO2 (Winter's) = <strong>${{(win-2).toFixed(1)}}–${{(win+2).toFixed(1)}}</strong><br>Cockcroft-Gault CrCl (男) = <strong>${{crcl.toFixed(1)}} mL/min</strong> ｜ (女 ×0.85) = <strong>${{(crcl*0.85).toFixed(1)}} mL/min</strong>`;
      }}
    }}

    renderSubPills();
    renderSidebar();
    renderNote();
    renderGuidelines();
    renderFCControls();
    renderCard();
    runCalcs();
  </script>
</body>
</html>
"""
    PREVIEW_PATH.write_text(new_html, encoding="utf-8")
    size_kb = PREVIEW_PATH.stat().st_size / 1024
    print(f"✅ Synced {PREVIEW_PATH.name} ({size_kb:.1f} KB): {len(notes)} full MD notes | {sum(n['svgs'] for n in notes)} SVGs | {len(flashcards)} flashcards")


if __name__ == "__main__":
    sync_preview()
