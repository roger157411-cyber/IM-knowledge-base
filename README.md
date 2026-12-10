# 🏥 內科臨床與內專複習知識庫 (IM Knowledge Base — 小麻風格 v2.0)

這是一套以 **Obsidian / Markdown** 為核心、**九大專科 64 / 64 篇全數達標「小麻風格 (`§1–§8` 黃金範本)」** 的離線可持續更新內科知識庫：
- 📚 **64 篇核心疾病筆記**（涵蓋心臟/CCU、胸腔/重症、腎臟、感染、胃腸肝膽、新陳代謝、血液腫瘤、風濕免疫、神經/一般內科）
- 📊 **68 組高密度臨床視覺 SVG 圖解**（100% 離線向量顯示，放大不失真）
- 🚨 **439 條查房／值班必考陷阱 (`🚨 陷阱 → ✅ 正解`)** ＋ **457 篇關鍵實證試驗速查**
- 🃏 **371 張 Anki 閃卡**（跨 9 大專科＋值班急症，匯入即可排程記憶）
- 🌐 **100% 離線單檔網頁版 (`IM_Knowledge_Base_WebApp.html`)**（醫院電腦、平板、手機免裝軟體直接開！）

---

## 🚀 三種「馬上落地」使用方式（任選或並用）

### 方式 A：Obsidian 本機＋跨裝置同步（⭐ 最推薦，最適合長期改寫更新）
1. 下載並解壓 `IM-Knowledge-Base.zip` 到你的同步資料夾（**iCloud Drive**、**Google Drive**、**OneDrive** 或本機 Git 資料夾）。
2. 開啟 **Obsidian** → 點選 **Open folder as vault** → 選擇 `IM-Knowledge-Base`。
3. 到 **Settings → Appearance → CSS snippets** 開啟 `im-clinical.css`；**Core plugins → Templates** 設為 `90_Templates`。
4. 從 `00_Dashboard.md` 或 `TOC.md` 開始看，按 `Cmd/Ctrl + O` 可中英文秒搜任何疾病！
5. *(選用外掛)* 安裝 **Dataview**（首頁自動追蹤未讀與到期複習）、**Obsidian Git**（自動備份同步至 GitHub）。

### 方式 B：零安裝即開即查（醫院電腦／iPad／手機）
- 直接用 Chrome / Safari / Edge 雙擊開啟 **`IM_Knowledge_Base_WebApp.html`**！
- 不需網路、不需裝 Obsidian，內建全部 **91 篇 Markdown 全文、68 組圖解、372 張互動閃卡、全文搜尋與雙向連結**。
- **想用手機網址隨時查？** 推上 GitHub 並開啟 **GitHub Pages**（見下方步驟），免費獲得私人/專屬行動網頁！

### 方式 C：匯入 Anki 碎片時間刷題（未來更新不會洗掉複習紀錄！）
1. 開啟 Anki → **File → Import** → 選擇 `99_Tools/anki_export.tsv`。
2. 欄位設定：分隔符 `Tab`、勾選 **Allow HTML in fields**、第 1 欄設為 Front、第 2 欄設為 Back、第 3 欄設為 Tags。
3. **重複匯入規則**選 **Update existing notes when first field matches**：以後你新增閃卡再重新匯入時，舊卡的排程進度會完整保留，只會新增新卡！

---

## 🔄 未來如何「隨時更新」？（1 秒自動化工作流）

以後無論你在查房、值班、讀 UpToDate 或新指引時，只要直接修改對應的 `.md` 檔（或用 `90_Templates/TPL_Disease_Note.md` 新增一篇），接著執行 **一鍵同步**：

- **Mac / Linux**：終端機輸入 `./update.sh`（或 `python3 99_Tools/update_all.py`）
- **Windows**：直接雙擊 **`update.bat`**
- **若要同步部署 GitHub Pages**：執行 `python3 99_Tools/update_all.py --pages`（自動更新 `index.html`）

這個一鍵腳本會自動完成 4 件事：
1. 重建最新離線網頁版 `IM_Knowledge_Base_WebApp.html`
2. 匯出最新 Anki 閃卡 `99_Tools/anki_export.tsv`
3. 跑 `audit_vault.py` 抓出逾期應複習或超過 180 天未更新指引的筆記
4. 驗證全庫所有 SVG 圖解 XML 合法、無斷裂排版

---

## ☁️ 綁定 GitHub 進行永久版本控管與多裝置同步（選用）

資料夾已內建 `.gitignore`，在本機解壓後只要跑一次以下指令即可推上自己的私人 GitHub Repo：

```bash
cd IM-Knowledge-Base
git init -b main
git add .
git commit -m "init: IM Knowledge Base v2.0 (64 gold notes, 68 SVGs, 371 Anki)"
git remote add origin https://github.com/<你的帳號>/IM-Knowledge-Base.git
git push -u origin main
```

- **每次修改筆記後更新同步**：
  ```bash
  ./update.sh --pages && git add . && git commit -m "update: 新增臨床筆記" && git push
  ```
- 到 GitHub Repo 的 **Settings → Pages → Source 選 `main / root`**，1 分鐘後即可在手機開啟專屬網址隨時查詢！

---

## 📁 資料夾結構速覽

| 路徑 | 說明 |
| :--- | :--- |
| `00_Dashboard.md` | 首頁儀表板（值班速查＋九大專科入口＋複習追蹤） |
| `TOC.md` | 九大專科 64 篇總目錄與核心比較表總覽 |
| `STYLE_GUIDE.md` | 小麻風格 `§1–§8` 撰寫規範與禁止空泛驗收標準 |
| `01_OnCall_QuickRef/` | 值班急症速查（高血鉀、呼吸困難、發燒嗜中性低下、常用劑量） |
| `02_Subspecialties/` | 九大內科次專科（64 篇 `⭐ 小麻v2` 黃金範本＋9 篇專科 MOC） |
| `03_Scores_and_Labs/` | ABG 酸鹼判讀、體液分析、臨床評分速查 |
| `04_Charting_Templates/` | I-PASS 交班、會診與出院核對清單 |
| `05_Board_Exam_Review/` | 內專複習中樞、2024–2026 指引變動總覽、錯題本範例 |
| `90_Templates/` | 標準模板（新增疾病筆記、主訴流程、錯題本、指引摘要） |
| `99_Tools/` | `update_all.py`、`build_webapp.py`、`export_anki.py`、`audit_vault.py`、`clinical_calculator.html` |

> [!NOTE] 醫療免責聲明
> 本知識庫供醫學教育、內專複習與臨床工作流整理之用；實際臨床處方劑量與決策請務必依據病人個別腎肝功能、院內藥品品項及最新官方指引核對。
