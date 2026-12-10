#!/usr/bin/env python3
"""
IM Knowledge Base — Zero-Dependency Offline Web App Builder
Scans ALL Markdown notes in the vault and builds a single self-contained,
100% offline interactive HTML web app (IM_Knowledge_Base_WebApp.html).

Usage:
    python3 99_Tools/build_webapp.py
"""

import html
import json
import os
import re
from pathlib import Path

VAULT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_HTML = VAULT_ROOT / "IM_Knowledge_Base_WebApp.html"

CATEGORY_MAP = {
    "01_Cardiology": "❤️ 心臟內科 & CCU (CV)",
    "02_Pulmonology_CCM": "🫁 胸腔暨重症 (Chest/ICU)",
    "03_Nephrology": "🫘 腎臟內科 (Nephro)",
    "04_Infectious_Disease": "🦠 感染科 (ID)",
    "05_Gastroenterology": "🍽️ 胃腸肝膽 (GI)",
    "06_Endocrinology": "🧪 新陳代謝 (Endo)",
    "07_Hema_Onco": "🩸 血液腫瘤 (Hema/Onco)",
    "07_Hematology_Oncology": "🩸 血液腫瘤 (Hema/Onco)",
    "08_Rheumatology": "🦴 風濕免疫 (Rheuma)",
    "09_GIM_Neuro": "🧠 一般內科/神經 (GIM)",
    "09_General_IM_Neuro": "🧠 一般內科/神經 (GIM)",
    "01_OnCall_QuickRef": "🚨 值班急症速查 (On-Call)",
    "03_Scores_and_Labs": "📊 評分與檢驗判讀 (Labs)",
    "04_Charting_Templates": "📋 交班與會診清單 (Workflow)",
    "05_Board_Exam_Review": "🎯 內專複習與指引 (Board)",
}


def parse_frontmatter(text: str):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if not m:
        return {}, text
    raw = m.group(1)
    body = text[m.end():]
    meta = {}
    current_key = None
    for line in raw.splitlines():
        if re.match(r"^\s*-\s+", line) and current_key:
            item = re.sub(r"^\s*-\s+", "", line).strip().strip('"').strip("'")
            if not isinstance(meta.get(current_key), list):
                meta[current_key] = []
            meta[current_key].append(item)
            continue
        kv = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line.strip())
        if kv:
            k, v = kv.group(1), kv.group(2).strip().strip('"').strip("'")
            current_key = k
            meta[k] = v if v != "" else []
    return meta, body


def inline_md(s: str, slug_set: set) -> str:
    # Escape HTML first, then apply inline markdown rules safely
    s = html.escape(s)

    # Inline code `...`
    code_spans = []
    def _save_code(m):
        code_spans.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{len(code_spans)-1}\x00"
    s = re.sub(r"`([^`]+)`", _save_code, s)

    # Wikilinks [[Target|Label]] or [[Target]] (handle escaped pipe \| too)
    def _wikilink(m):
        inner = m.group(1).replace("\\|", "|")
        parts = inner.split("|", 1)
        target = parts[0].strip()
        label = parts[1].strip() if len(parts) > 1 else target
        if target in slug_set:
            return f'<a href="#" class="wikilink" onclick="selectNote(\'{target}\');return false;">{label}</a>'
        return f'<span class="wikilink-missing" title="尚未建立筆記：{target}">{label}</span>'
    s = re.sub(r"\[\[([^\]]+)\]\]", _wikilink, s)

    # Bold & Italic
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)

    # Restore code spans
    for idx, val in enumerate(code_spans):
        s = s.replace(f"\x00CODE{idx}\x00", val)
    return s


def md_to_html(body: str, slug_set: set) -> str:
    lines = body.splitlines()
    out = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Skip dataview code blocks cleanly
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            code_lines = []
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            if lang == "dataview":
                out.append('<div class="callout callout-note"><div class="callout-title">📊 Dataview 動態查詢（於 Obsidian 內自動即時更新）</div><pre class="code-block">' + html.escape("\n".join(code_lines)) + "</pre></div>")
            else:
                code_txt = "\n".join(code_lines)
                out.append(
                    '<div class="code-wrap"><button class="copy-mini" onclick="copyCodeBlock(this)">複製</button>'
                    '<pre class="code-block">' + html.escape(code_txt) + "</pre></div>"
                )
            continue

        # Horizontal rule
        if re.match(r"^-{3,}$", stripped):
            out.append("<hr/>")
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if hm:
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{inline_md(hm.group(2), slug_set)}</h{lvl}>")
            i += 1
            continue

        # Callouts / Blockquotes
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            first = bq_lines[0] if bq_lines else ""
            cm = re.match(r"^\[!([a-zA-Z0-9_-]+)\]\s*(.*)$", first)
            if cm:
                ctype = cm.group(1).lower()
                ctitle = cm.group(2).strip() or ctype.upper()
                cls = "callout-primary"
                if ctype in ("danger", "caution", "error", "red-flag"):
                    cls = "callout-danger"
                elif ctype in ("warning", "warn", "board-trap"):
                    cls = "callout-warn"
                elif ctype in ("success", "tip", "chart-ap"):
                    cls = "callout-success"
                inner_html = md_to_html("\n".join(bq_lines[1:]), slug_set)
                out.append(f'<div class="callout {cls}"><div class="callout-title">{inline_md(ctitle, slug_set)}</div>{inner_html}</div>')
            else:
                inner_html = "<br/>".join(inline_md(x, slug_set) for x in bq_lines)
                out.append(f'<div class="callout callout-primary">{inner_html}</div>')
            continue

        # Markdown Table
        if "|" in stripped and i + 1 < n and re.match(r"^\|?[\s:\-|]+\|?$", lines[i + 1].strip()):
            def split_row(r):
                r = r.strip()
                if r.startswith("|"):
                    r = r[1:]
                if r.endswith("|"):
                    r = r[:-1]
                # Keep escaped pipes inside wikilinks
                r = r.replace("\\|", "\x01PIPE\x01")
                return [c.strip().replace("\x01PIPE\x01", "|") for c in r.split("|")]
            headers = split_row(lines[i])
            i += 2
            rows = []
            while i < n and "|" in lines[i].strip() and lines[i].strip() != "":
                rows.append(split_row(lines[i]))
                i += 1
            ths = "".join(f"<th>{inline_md(h, slug_set)}</th>" for h in headers)
            trs = []
            for r in rows:
                tds = "".join(f"<td>{inline_md(c, slug_set).replace('&lt;br&gt;', '<br/>').replace('&lt;br/&gt;', '<br/>')}</td>" for c in r)
                trs.append(f"<tr>{tds}</tr>")
            out.append(f'<div class="table-wrap"><table class="note-table"><thead><tr>{ths}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>')
            continue

        # Unordered / Ordered lists (skip flashcard lines handled nicely too)
        if re.match(r"^(\s*[-*+]\s+|\s*\d+\.\s+)", line):
            is_ol = bool(re.match(r"^\s*\d+\.\s+", line))
            tag = "ol" if is_ol else "ul"
            items = []
            while i < n and re.match(r"^(\s*[-*+]\s+|\s*\d+\.\s+)", lines[i]):
                item_txt = re.sub(r"^(\s*[-*+]\s+|\s*\d+\.\s+)", "", lines[i])
                # Render checkboxes nicely
                item_txt = re.sub(r"^\[x\]\s*", "✅ ", item_txt, flags=re.I)
                item_txt = re.sub(r"^\[\s\]\s*", "⬜ ", item_txt)
                # Render flashcards nicely inside note view
                fm = re.match(r"^Q:\s*(.+?)\s*::\s*A:\s*(.+)$", item_txt)
                if fm:
                    items.append(
                        f'<li class="fc-inline"><strong>Q:</strong> {inline_md(fm.group(1), slug_set)}'
                        f'<details><summary>顯示答案</summary><div class="fc-ans">{inline_md(fm.group(2), slug_set)}</div></details></li>'
                    )
                else:
                    items.append(f"<li>{inline_md(item_txt, slug_set)}</li>")
                i += 1
            out.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue

        # Empty line
        if stripped == "":
            i += 1
            continue

        # Display math $$...$$
        if stripped.startswith("$$"):
            math_txt = stripped.strip("$")
            out.append(f'<div class="math-box">{html.escape(math_txt)}</div>')
            i += 1
            continue

        # Raw SVG / diagram figure passthrough
        if stripped.startswith("<figure"):
            fig_lines = [line]
            i += 1
            while i < n and "</figure>" not in fig_lines[-1]:
                fig_lines.append(lines[i])
                i += 1
            out.append("\n".join(fig_lines))
            continue

        # Paragraph
        para = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                nxt == ""
                or nxt.startswith("#")
                or nxt.startswith(">")
                or nxt.startswith("```")
                or nxt.startswith("<figure")
                or re.match(r"^-{3,}$", nxt)
                or re.match(r"^(\s*[-*+]\s+|\s*\d+\.\s+)", lines[i])
                or ("|" in nxt and i + 1 < n and re.match(r"^\|?[\s:\-|]+\|?$", lines[i + 1].strip()))
            ):
                break
            para.append(nxt)
            i += 1
        out.append(f"<p>{inline_md(' '.join(para), slug_set)}</p>")

    return "\n".join(out)


def collect_vault():
    md_files = []
    for root, dirs, files in os.walk(VAULT_ROOT):
        dirs[:] = sorted([d for d in dirs if not d.startswith(".") and d not in ("90_Templates", "99_Tools")])
        for fn in sorted(files):
            if fn.endswith(".md"):
                md_files.append(Path(root) / fn)

    slug_set = {p.stem for p in md_files}
    notes = []
    flashcards = []

    for path in md_files:
        rel = path.relative_to(VAULT_ROOT)
        slug = path.stem
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)

        # Determine category
        parts = rel.parts
        if slug == "00_Dashboard":
            cat = "🏠 總覽儀表板 (Home)"
        elif slug == "README":
            cat = "🏠 總覽儀表板 (Home)"
        elif len(parts) >= 2 and parts[0] == "02_Subspecialties":
            cat = CATEGORY_MAP.get(parts[1], parts[1])
        else:
            cat = CATEGORY_MAP.get(parts[0], "📁 其他")

        # Extract H1 title
        m_title = re.search(r"^#\s+(.+)$", body, flags=re.M)
        title = m_title.group(1).strip() if m_title else slug
        sub = str(meta.get("subspecialty", "General"))
        guideline = str(meta.get("guideline_version", ""))
        last_rev = str(meta.get("last_reviewed", ""))
        aliases = meta.get("aliases", [])
        if isinstance(aliases, list):
            aliases_str = " ".join(aliases)
        else:
            aliases_str = str(aliases)

        # Extract flashcards
        for q, a in re.findall(r"^\s*-\s*Q:\s*(.+?)\s*::\s*A:\s*(.+)$", body, flags=re.M):
            flashcards.append({
                "sub": sub,
                "source": slug,
                "q": q.strip(),
                "a": a.strip(),
            })

        # Strip H1 from body HTML so header isn't duplicated
        body_no_h1 = re.sub(r"^#\s+.+\n?", "", body, count=1, flags=re.M)
        rendered = md_to_html(body_no_h1, slug_set)

        # Plain text search index snippet
        plain_search = re.sub(r"[#*`>|_\[\]]", " ", body)
        plain_search = re.sub(r"\s+", " ", plain_search)[:2500]

        notes.append({
            "id": slug,
            "category": cat,
            "sub": sub,
            "title": title,
            "path": str(rel),
            "guideline": guideline,
            "lastReviewed": last_rev,
            "aliases": aliases_str,
            "searchText": plain_search,
            "html": rendered,
        })

    # Sort categories logically
    cat_order = [
        "🏠 總覽儀表板 (Home)",
        "❤️ 心臟內科 & CCU (CV)",
        "🫁 胸腔暨重症 (Chest/ICU)",
        "🫘 腎臟內科 (Nephro)",
        "🦠 感染科 (ID)",
        "🍽️ 胃腸肝膽 (GI)",
        "🧪 新陳代謝 (Endo)",
        "🩸 血液腫瘤 (Hema/Onco)",
        "🦴 風濕免疫 (Rheuma)",
        "🧠 一般內科/神經 (GIM)",
        "🚨 值班急症速查 (On-Call)",
        "📊 評分與檢驗判讀 (Labs)",
        "📋 交班與會診清單 (Workflow)",
        "🎯 內專複習與指引 (Board)",
    ]
    notes.sort(key=lambda x: (cat_order.index(x["category"]) if x["category"] in cat_order else 99, x["id"].startswith("_"), x["id"]))
    return notes, flashcards


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>內科臨床＆內專知識庫 — 離線可擴充網頁版</title>
  <style>
    :root {
      --bg: #f8fafc; --card: #ffffff; --fg: #0f172a; --muted: #64748b;
      --border: #e2e8f0; --primary: #2563eb; --primary-fg: #ffffff;
      --secondary: #f1f5f9; --danger: #dc2626; --warn: #d97706; --success: #16a34a;
      --foreground: var(--fg); --muted-foreground: var(--muted); --error: var(--danger); --warning: var(--warn);
    }
    [data-theme="dark"] {
      --bg: #0b1120; --card: #111827; --fg: #f1f5f9; --muted: #94a3b8;
      --border: #1e293b; --primary: #3b82f6; --primary-fg: #ffffff;
      --secondary: #1e293b; --danger: #f87171; --warn: #fbbf24; --success: #4ade80;
      --foreground: var(--fg); --muted-foreground: var(--muted); --error: var(--danger); --warning: var(--warn);
    }
    .diagram-card { margin: 16px 0; padding: 0; }
    .diagram-card svg { display: block; max-width: 100%; height: auto; border-radius: 10px; }
    * { box-sizing: border-box; }
    body { margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans TC", sans-serif; background: var(--bg); color: var(--fg); line-height: 1.65; }
    header { position: sticky; top: 0; z-index: 30; background: var(--card); border-bottom: 1px solid var(--border); padding: 10px 18px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px; }
    .brand { display: flex; align-items: center; gap: 10px; }
    .brand-icon { width: 34px; height: 34px; border-radius: 10px; background: var(--primary); color: var(--primary-fg); display: flex; align-items: center; justify-content: center; font-weight: 800; }
    .brand h1 { margin: 0; font-size: 15px; }
    .brand p { margin: 0; font-size: 11px; color: var(--muted); }
    nav { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
    .btn { padding: 6px 12px; border-radius: 8px; border: 1px solid var(--border); background: var(--card); color: var(--fg); font-size: 12px; font-weight: 600; cursor: pointer; }
    .btn:hover { background: var(--secondary); }
    .btn.active { background: var(--primary); color: var(--primary-fg); border-color: var(--primary); }
    main { max-width: 1280px; margin: 0 auto; padding: 16px; }
    .hidden { display: none !important; }
    .grid-notes { display: grid; grid-template-columns: 310px 1fr; gap: 16px; align-items: start; }
    @media (max-width: 900px) { .grid-notes { grid-template-columns: 1fr; } }
    .panel { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }
    .sidebar { position: sticky; top: 68px; max-height: calc(100vh - 88px); overflow-y: auto; }
    input, select { width: 100%; padding: 8px 10px; border-radius: 8px; border: 1px solid var(--border); background: var(--bg); color: var(--fg); font-size: 13px; }
    .cat-hdr { font-size: 11px; font-weight: 700; color: var(--muted); margin: 12px 4px 4px; }
    .note-item { width: 100%; text-align: left; padding: 7px 10px; border-radius: 8px; border: 1px solid transparent; background: transparent; color: var(--fg); font-size: 12.5px; cursor: pointer; display: block; margin-bottom: 2px; }
    .note-item:hover { background: var(--secondary); }
    .note-item.active { background: var(--primary); color: var(--primary-fg); font-weight: 600; }
    .meta-bar { display: flex; flex-wrap: wrap; gap: 6px; margin: 8px 0 14px; font-size: 11px; }
    .pill { padding: 2px 8px; border-radius: 999px; background: var(--secondary); border: 1px solid var(--border); color: var(--muted); }
    .pill-primary { color: var(--primary); border-color: var(--primary); }
    .note-body h2 { font-size: 17px; margin: 22px 0 8px; padding-bottom: 4px; border-bottom: 1px solid var(--border); }
    .note-body h3 { font-size: 14.5px; margin: 16px 0 6px; }
    .note-body h4 { font-size: 13.5px; margin: 12px 0 4px; }
    .note-body p, .note-body li { font-size: 13.5px; }
    .note-body ul, .note-body ol { padding-left: 20px; }
    .note-body code { background: var(--secondary); padding: 1px 5px; border-radius: 4px; font-size: 12px; }
    .wikilink { color: var(--primary); text-decoration: none; font-weight: 600; border-bottom: 1px dashed var(--primary); }
    .wikilink-missing { color: var(--muted); border-bottom: 1px dotted var(--muted); }
    .table-wrap { overflow-x: auto; margin: 10px 0; }
    .note-table { width: 100%; border-collapse: collapse; font-size: 12.5px; }
    .note-table th, .note-table td { border: 1px solid var(--border); padding: 7px 9px; text-align: left; vertical-align: top; }
    .note-table th { background: var(--secondary); font-weight: 700; }
    .callout { border-radius: 10px; padding: 11px 14px; margin: 10px 0; border-left: 4px solid var(--primary); background: var(--secondary); font-size: 13px; }
    .callout-danger { border-left-color: var(--danger); }
    .callout-warn { border-left-color: var(--warn); }
    .callout-success { border-left-color: var(--success); }
    .callout-title { font-weight: 700; margin-bottom: 4px; }
    .code-wrap { position: relative; margin: 8px 0; }
    .code-block { background: var(--bg); border: 1px solid var(--border); border-radius: 8px; padding: 12px; overflow-x: auto; font-size: 12px; white-space: pre-wrap; margin: 0; }
    .copy-mini { position: absolute; top: 6px; right: 6px; padding: 3px 8px; border-radius: 6px; border: 1px solid var(--border); background: var(--card); color: var(--fg); font-size: 11px; cursor: pointer; }
    .math-box { background: var(--secondary); border: 1px solid var(--border); padding: 8px 12px; border-radius: 8px; font-family: monospace; font-size: 12.5px; margin: 8px 0; }
    .fc-inline details { margin-top: 4px; }
    .fc-inline summary { cursor: pointer; color: var(--primary); font-size: 12px; font-weight: 600; }
    .fc-ans { margin-top: 4px; padding: 6px 10px; background: var(--secondary); border-radius: 6px; }
    .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 14px; }
    .calc-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 8px; margin: 10px 0; }
    .calc-grid label span { display: block; font-size: 11px; color: var(--muted); margin-bottom: 3px; }
    .fc-stage { max-width: 760px; margin: 0 auto; }
    .fc-box { min-height: 180px; cursor: pointer; display: flex; flex-direction: column; justify-content: center; gap: 12px; }
  </style>
</head>
<body>
  <header>
    <div class="brand">
      <div class="brand-icon">IM</div>
      <div>
        <h1>內科臨床＆內專知識庫（離線可無限擴充版）</h1>
        <p id="statsLine"></p>
      </div>
    </div>
    <nav>
      <button class="btn active" data-view="notes" onclick="switchView('notes')">📚 全部筆記</button>
      <button class="btn" data-view="flashcards" onclick="switchView('flashcards')">🃏 互動閃卡</button>
      <button class="btn" data-view="calc" onclick="switchView('calc')">🧮 CCU/內科計算機</button>
      <button class="btn" onclick="toggleTheme()">🌓 深/淺色</button>
    </nav>
  </header>

  <main>
    <!-- NOTES VIEW -->
    <section id="view-notes" class="view-sec grid-notes">
      <aside class="panel sidebar">
        <input id="noteSearch" type="text" placeholder="🔍 全文/別名秒搜 (ECMO, A-line, PE, HF...)" oninput="renderList()" />
        <div id="noteList" style="margin-top:8px;"></div>
      </aside>
      <article class="panel">
        <h1 id="noteTitle" style="margin:0;font-size:20px;"></h1>
        <div id="noteMeta" class="meta-bar"></div>
        <div id="noteBody" class="note-body"></div>
      </article>
    </section>

    <!-- FLASHCARDS VIEW -->
    <section id="view-flashcards" class="view-sec hidden fc-stage">
      <div class="panel" style="margin-bottom:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;">
        <div id="fcFilters" style="display:flex;flex-wrap:wrap;gap:6px;"></div>
        <div id="fcProgress" style="font-size:12px;color:var(--muted);"></div>
      </div>
      <div class="panel fc-box" onclick="toggleAnswer()">
        <div style="display:flex;justify-content:space-between;font-size:11px;color:var(--muted);">
          <span id="fcTag"></span>
          <span id="fcCounter"></span>
        </div>
        <div id="fcQ" style="font-size:16px;font-weight:700;"></div>
        <div id="fcA" class="callout callout-success hidden"></div>
        <div id="fcHint" style="font-size:12px;color:var(--muted);">（點擊卡片或按空白鍵翻面）</div>
      </div>
      <div style="display:flex;gap:8px;justify-content:center;margin-top:12px;flex-wrap:wrap;">
        <button class="btn" onclick="moveFC(-1)">← 上一張</button>
        <button class="btn" onclick="markFC(false)">🔴 不熟 (留著再複習)</button>
        <button class="btn active" onclick="markFC(true)">🟢 已掌握</button>
        <button class="btn" onclick="moveFC(1)">下一張 →</button>
        <button class="btn" onclick="shuffleFC()">🔀 隨機洗牌</button>
      </div>
    </section>

    <!-- CALCULATOR VIEW -->
    <section id="view-calc" class="view-sec hidden">
      <div class="grid-2">
        <div class="panel">
          <h3 style="margin-top:0;">🫀 CCU 心因性休克 PAC (CPO / PAPi / SVR)</h3>
          <div class="calc-grid">
            <label><span>MAP</span><input id="c_map" type="number" value="64" oninput="calcCCU()"/></label>
            <label><span>CO (L/min)</span><input id="c_co" type="number" step="0.1" value="3.5" oninput="calcCCU()"/></label>
            <label><span>RAP/CVP</span><input id="c_rap" type="number" value="16" oninput="calcCCU()"/></label>
            <label><span>PASP</span><input id="c_pasp" type="number" value="38" oninput="calcCCU()"/></label>
            <label><span>PADP</span><input id="c_padp" type="number" value="25" oninput="calcCCU()"/></label>
            <label><span>PCWP</span><input id="c_pcwp" type="number" value="22" oninput="calcCCU()"/></label>
          </div>
          <div id="c_ccu_out" class="callout"></div>
        </div>
        <div class="panel">
          <h3 style="margin-top:0;">📈 A-line PPV &amp; Transducer 歸零誤差</h3>
          <div class="calc-grid">
            <label><span>PPmax</span><input id="p_max" type="number" value="48" oninput="calcPPV()"/></label>
            <label><span>PPmin</span><input id="p_min" type="number" value="38" oninput="calcPPV()"/></label>
            <label><span>偏移 cm (+高/-低)</span><input id="p_cm" type="number" value="0" oninput="calcPPV()"/></label>
          </div>
          <div id="c_ppv_out" class="callout"></div>
        </div>
        <div class="panel">
          <h3 style="margin-top:0;">🧂 低血鈉 Furst Ratio</h3>
          <div class="calc-grid">
            <label><span>Serum Na</span><input id="f_pna" type="number" value="122" oninput="calcFurst()"/></label>
            <label><span>Urine Na</span><input id="f_una" type="number" value="95" oninput="calcFurst()"/></label>
            <label><span>Urine K</span><input id="f_uk" type="number" value="42" oninput="calcFurst()"/></label>
          </div>
          <div id="c_furst_out" class="callout"></div>
        </div>
        <div class="panel">
          <h3 style="margin-top:0;">🧪 ABG / Corrected AG / Winter's</h3>
          <div class="calc-grid">
            <label><span>pH</span><input id="a_ph" type="number" step="0.01" value="7.22" oninput="calcABG()"/></label>
            <label><span>PaCO2</span><input id="a_pco2" type="number" value="24" oninput="calcABG()"/></label>
            <label><span>HCO3</span><input id="a_hco3" type="number" value="10" oninput="calcABG()"/></label>
            <label><span>Na</span><input id="a_na" type="number" value="138" oninput="calcABG()"/></label>
            <label><span>Cl</span><input id="a_cl" type="number" value="102" oninput="calcABG()"/></label>
            <label><span>Albumin</span><input id="a_alb" type="number" step="0.1" value="3.0" oninput="calcABG()"/></label>
          </div>
          <div id="c_abg_out" class="callout"></div>
        </div>
        <div class="panel">
          <h3 style="margin-top:0;">🫘 Cockcroft-Gault CrCl</h3>
          <div class="calc-grid">
            <label><span>年齡</span><input id="g_age" type="number" value="72" oninput="calcCG()"/></label>
            <label><span>體重 kg</span><input id="g_wt" type="number" value="62" oninput="calcCG()"/></label>
            <label><span>SCr</span><input id="g_cr" type="number" step="0.01" value="1.6" oninput="calcCG()"/></label>
            <label><span>性別</span><select id="g_sex" onchange="calcCG()"><option value="M">男</option><option value="F">女 (×0.85)</option></select></label>
          </div>
          <div id="c_cg_out" class="callout"></div>
        </div>
      </div>
    </section>
  </main>

  <script>
    const NOTES = __NOTES_JSON__;
    const FLASHCARDS = __FLASHCARDS_JSON__;

    let currentId = NOTES.find(n => n.id === '00_Dashboard') ? '00_Dashboard' : (NOTES[0] ? NOTES[0].id : '');
    let deck = [...FLASHCARDS], fcIdx = 0, showAns = false, fcSub = 'ALL';
    const mastery = JSON.parse(localStorage.getItem('im_kb_mastery') || '{}');

    if (localStorage.getItem('im_kb_theme') === 'dark') document.documentElement.setAttribute('data-theme', 'dark');
    function toggleTheme() {
      const dark = document.documentElement.getAttribute('data-theme') === 'dark';
      document.documentElement.setAttribute('data-theme', dark ? '' : 'dark');
      localStorage.setItem('im_kb_theme', dark ? 'light' : 'dark');
    }

    document.getElementById('statsLine').textContent = `自動編譯自本機 Markdown Vault：${NOTES.length} 篇筆記 ｜ ${FLASHCARDS.length} 張閃卡（新增 .md 後執行 build_webapp.py 即可無限擴充）`;

    function switchView(v) {
      document.querySelectorAll('.view-sec').forEach(s => s.classList.add('hidden'));
      document.getElementById('view-' + v).classList.remove('hidden');
      document.querySelectorAll('nav .btn[data-view]').forEach(b => b.classList.toggle('active', b.dataset.view === v));
    }

    function renderList() {
      const q = (document.getElementById('noteSearch').value || '').trim().toLowerCase();
      const grouped = {};
      NOTES.forEach(n => {
        if (q && !(n.title + ' ' + n.aliases + ' ' + n.searchText).toLowerCase().includes(q)) return;
        if (!grouped[n.category]) grouped[n.category] = [];
        grouped[n.category].push(n);
      });
      const el = document.getElementById('noteList');
      const cats = Object.keys(grouped);
      el.innerHTML = cats.length ? cats.map(c =>
        `<div class="cat-hdr">${c}</div>` +
        grouped[c].map(n => `<button class="note-item ${n.id === currentId ? 'active' : ''}" onclick="selectNote('${n.id}')">${n.title}</button>`).join('')
      ).join('') : '<div style="font-size:12px;color:var(--muted);padding:12px;text-align:center;">無符合筆記</div>';
    }

    function selectNote(id) {
      currentId = id;
      switchView('notes');
      renderList();
      const n = NOTES.find(x => x.id === id);
      if (!n) return;
      document.getElementById('noteTitle').textContent = n.title;
      document.getElementById('noteMeta').innerHTML =
        `<span class="pill pill-primary">${n.category}</span>` +
        (n.guideline ? `<span class="pill">📖 ${n.guideline}</span>` : '') +
        (n.lastReviewed ? `<span class="pill">🕒 ${n.lastReviewed}</span>` : '') +
        `<span class="pill">📄 ${n.path}</span>`;
      document.getElementById('noteBody').innerHTML = n.html;
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function copyCodeBlock(btn) {
      const txt = btn.nextElementSibling.textContent;
      navigator.clipboard.writeText(txt).then(() => { btn.textContent = '已複製 ✓'; setTimeout(() => btn.textContent = '複製', 1200); });
    }

    function renderFCFilters() {
      const subs = ['ALL', ...new Set(FLASHCARDS.map(f => f.sub))];
      document.getElementById('fcFilters').innerHTML = subs.map(s =>
        `<button class="btn ${s === fcSub ? 'active' : ''}" onclick="setFCSub('${s}')">${s === 'ALL' ? '全部 (' + FLASHCARDS.length + ')' : s}</button>`
      ).join('');
    }
    function setFCSub(s) { fcSub = s; deck = s === 'ALL' ? [...FLASHCARDS] : FLASHCARDS.filter(f => f.sub === s); fcIdx = 0; showAns = false; renderFCFilters(); renderFC(); }
    function renderFC() {
      if (!deck.length) return;
      const c = deck[fcIdx];
      document.getElementById('fcTag').textContent = `[${c.sub}] 來源：${c.source}.md`;
      document.getElementById('fcCounter').textContent = `${fcIdx + 1} / ${deck.length}`;
      document.getElementById('fcQ').textContent = c.q;
      const aEl = document.getElementById('fcA');
      aEl.textContent = c.a;
      aEl.classList.toggle('hidden', !showAns);
      document.getElementById('fcHint').classList.toggle('hidden', showAns);
      const done = Object.values(mastery).filter(Boolean).length;
      document.getElementById('fcProgress').textContent = `已掌握：${done} / ${FLASHCARDS.length}`;
    }
    function toggleAnswer() { showAns = !showAns; renderFC(); }
    function moveFC(d) { fcIdx = (fcIdx + d + deck.length) % deck.length; showAns = false; renderFC(); }
    function markFC(ok) { mastery[deck[fcIdx].q] = ok; localStorage.setItem('im_kb_mastery', JSON.stringify(mastery)); moveFC(1); }
    function shuffleFC() { deck.sort(() => Math.random() - 0.5); fcIdx = 0; showAns = false; renderFC(); }
    document.addEventListener('keydown', e => {
      if (document.getElementById('view-flashcards').classList.contains('hidden')) return;
      if (e.code === 'Space') { e.preventDefault(); toggleAnswer(); }
      if (e.code === 'ArrowRight') moveFC(1);
      if (e.code === 'ArrowLeft') moveFC(-1);
    });

    const num = id => parseFloat(document.getElementById(id).value);
    function calcCCU() {
      const map=num('c_map'), co=num('c_co'), rap=num('c_rap'), pasp=num('c_pasp'), padp=num('c_padp'), pcwp=num('c_pcwp');
      if ([map,co,rap,pasp,padp,pcwp].some(isNaN) || co<=0 || rap<=0) return;
      const cpo=(map*co)/451, papi=(pasp-padp)/rap, svr=((map-rap)*80)/co, mpap=(pasp+2*padp)/3, pvr=(mpap-pcwp)/co;
      const box=document.getElementById('c_ccu_out');
      box.className='callout ' + (cpo<0.6 || papi<0.9 ? 'callout-danger' : 'callout-success');
      box.innerHTML=`<strong>CPO = ${cpo.toFixed(2)} W</strong> ${cpo<0.6?'🚨 (<0.6 評估 tMCS)':''}<br/><strong>PAPi = ${papi.toFixed(2)}</strong> ${papi<0.9?'🚨 (<0.9 重度右心衰)':''}<br/>SVR = ${Math.round(svr)} ｜ PVR = ${pvr.toFixed(1)} WU ｜ RAP/PCWP = ${(rap/pcwp).toFixed(2)}`;
    }
    function calcPPV() {
      const mx=num('p_max'), mn=num('p_min'), cm=num('p_cm');
      if ([mx,mn,cm].some(isNaN) || (mx+mn)<=0) return;
      const ppv=((mx-mn)/((mx+mn)/2))*100, err=-cm*0.74;
      document.getElementById('c_ppv_out').innerHTML=`<strong>PPV = ${ppv.toFixed(1)}%</strong> (${ppv>=13?'≥12–13% 預測輸液有效，確認 5 前提！':'預測無明顯反應'})<br/>高度誤差：${cm===0?'0 mmHg (已對齊)':`假性${err>0?'高估 +':'低估 '}${err.toFixed(1)} mmHg`}`;
    }
    function calcFurst() {
      const pna=num('f_pna'), una=num('f_una'), uk=num('f_uk');
      if ([pna,una,uk].some(isNaN) || pna<=0) return;
      const r=(una+uk)/pna;
      const box=document.getElementById('c_furst_out');
      box.className='callout ' + (r>1?'callout-danger':r>=0.5?'callout-warn':'callout-success');
      box.innerHTML=`<strong>Furst Ratio = ${r.toFixed(2)}</strong><br/>${r>1?'🚨 > 1.0：單靠限水必敗！改用 Urea / Loop+鹽錠 / Tolvaptan':r>=0.5?'須嚴格限水 < 500 mL/d':'限水 < 1000 mL/d 有效'}`;
    }
    function calcABG() {
      const ph=num('a_ph'), pco2=num('a_pco2'), hco3=num('a_hco3'), na=num('a_na'), cl=num('a_cl'), alb=num('a_alb');
      if ([ph,pco2,hco3,na,cl,alb].some(isNaN)) return;
      const ag=na-(cl+hco3), cag=ag+2.5*(4-alb), exp=1.5*hco3+8;
      document.getElementById('c_abg_out').innerHTML=`Measured AG = ${ag.toFixed(1)} ｜ <strong>Corrected AG = ${cag.toFixed(1)}</strong><br/>Winter's 預期 PaCO2 (代酸時) = ${(exp-2).toFixed(1)}–${(exp+2).toFixed(1)}`;
    }
    function calcCG() {
      const age=num('g_age'), wt=num('g_wt'), cr=num('g_cr'), sex=document.getElementById('g_sex').value;
      if ([age,wt,cr].some(isNaN) || cr<=0) return;
      let c=((140-age)*wt)/(72*cr); if (sex==='F') c*=0.85;
      document.getElementById('c_cg_out').innerHTML=`<strong>CrCl = ${c.toFixed(1)} mL/min</strong>`;
    }

    renderList(); selectNote(currentId); renderFCFilters(); renderFC();
    calcCCU(); calcPPV(); calcFurst(); calcABG(); calcCG();
  </script>
</body>
</html>
"""


def main():
    notes, flashcards = collect_vault()
    html_out = (
        HTML_TEMPLATE
        .replace("__NOTES_JSON__", json.dumps(notes, ensure_ascii=False))
        .replace("__FLASHCARDS_JSON__", json.dumps(flashcards, ensure_ascii=False))
    )
    OUTPUT_HTML.write_text(html_out, encoding="utf-8")
    size_kb = OUTPUT_HTML.stat().st_size / 1024
    print(f"✅ 成功編譯離線互動網頁版：{OUTPUT_HTML} ({size_kb:.1f} KB)")
    print(f"   收錄 {len(notes)} 篇 Markdown 筆記 ｜ {len(flashcards)} 張閃卡")


if __name__ == "__main__":
    main()
