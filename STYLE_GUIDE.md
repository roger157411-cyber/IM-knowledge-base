---
type: guide
tags:
  - style-guide
  - quality-gate
  - senior-im
last_updated: 2026-12-08
---

# 《小麻風格》內科九大專科高密度臨床筆記撰寫規範與驗收標準 (`STYLE_GUIDE.md`)

> **核心理念**：將既有的 `IM-Knowledge-Base`（62 篇九大專科筆記・66 組 SVG・353 張 Anki 閃卡）全面升級為 MGH *Pocket Medicine*（「小麻」）等級的高密度實戰手冊——**每一行都能在查房、值班或內專考場直接拿來下決策**，保留既有 SVG 視覺圖解與 Anki 閃卡優勢，並強制執行「具體 Cut-off、分步 Workup、五大維度用藥比較表、臨床陷阱、禁止空泛摘要」的品管紅線。

---

## 一、檔案架構與與既有 Vault 整合規範

1. **沿用既有九大專科一主題一檔架構（不重來，原地升級！）**：
   - `02_Subspecialties/01_Cardiology/`（心臟內科＆CCU）
   - `02_Subspecialties/02_Pulmonology_CCM/`（胸腔暨重症）
   - `02_Subspecialties/03_Nephrology/`（腎臟內科）
   - `02_Subspecialties/04_Infectious_Disease/`（感染科）
   - `02_Subspecialties/05_Gastroenterology/`（胃腸肝膽）
   - `02_Subspecialties/06_Endocrinology/`（新陳代謝）
   - `02_Subspecialties/07_Hematology_Oncology/`（血液腫瘤）
   - `02_Subspecialties/08_Rheumatology/`（過敏免疫風濕）
   - `02_Subspecialties/09_General_IM_Neuro/`（神經＆一般內科）
2. **YAML Frontmatter 升級欄位**（保留原有 Obsidian Dataview 欄位，新增 `style_version` 與 `tables_included`）：
   ```yaml
   ---
   type: disease
   subspecialty: CV
   aliases: [...]
   tags: [board/high-yield, senior-im]
   guideline_version: "2026 Second Universal Definition & 2026 ESC HF Guidelines"
   style_version: "pocket-im-v2-gold" # legacy | pocket-im-v2-gold
   review_status: learning
   last_reviewed: 2026-12-08
   next_review: 2026-12-22
   tables_included:
     - "表 5A：心衰竭六本柱個別劑量、使用時機、優缺點與禁忌症比較表"
     - "表 5B：ADHF 序貫利尿劑與靜脈強心／擴血管藥物比較表"
   ---
   ```
3. **SVG 圖解與 Anki 閃卡相容紅線**：
   - 既有 `<figure class="diagram-card"><svg ...>...</svg></figure>` **全數保留**：所有 `var(--xxx)` 必加顯式 hex fallback（如 `var(--error, #dc2626)`），且 `<figure>` 內**嚴禁出現空行 (`\n\n`)**（防 Obsidian CommonMark 截斷）。
   - 文末保留 `## 🃏 內專實戰閃卡 (Anki Export Ready)`，格式維持 `- Q: ... :: A: ...` 確保 `99_Tools/export_anki.py` 自動解析。

---

## 二、每篇筆記「八大必備臨床欄位」（§1–§8 缺一不可）

黃金範本見 [[Heart_Failure_HFrEF]]（`02_Subspecialties/01_Cardiology/Heart_Failure_HFrEF.md`），新筆記模板見 [[TPL_Disease_Note]]：

### §1. 定義、分類與具體診斷 Cut-off（Definitions & Cut-offs）
- **強制要求**：列出國際指引之精確診斷門檻（數值＋單位＋分級），並明確註記**假陽性／假陰性干擾因子**（如肥胖假低 BNP、CKD 假高 Troponin、低白蛋白校正 AG/Ca）。
- 標註最新指引年份與近期重大分類變動（如 2026 取消 HFmrEF、2026 5th UDMI 取消 Type 1–5）。

### §2. 病因、誘因與病生理分型（Etiology, Precipitants & Pathophysiology）
- 列出「急性失代償誘因（如 `FAILURES`）」、「必查可逆／致命病因」與「絕對不能漏診的偽裝者（Mimickers）」。
- 濃縮直指臨床選藥的病生理核心（如 PV Loop、受體路徑），不寫教科書冗長敘述。

### §3. 臨床表現與分步 Workup 順序（Stepwise Workup Order）
- **強制依臨床時間軸拆成三步驟**，禁止把所有檢查混寫成雜亂清單：
  - **Step 1｜立即床邊評估（0–15 min）**：生命徵象分型、必做床邊檢驗／ECG／POCUS／關鍵理學徵象。
  - **Step 2｜核心實驗室與一線影像（1–24 h）**：必抽項目、一線影像量化切點。
  - **Step 3｜進階確診與病因定型（> 24 h 或警訊觸發）**：**明確標示「先做 A 再做 B」的順序紅線**（例：先驗 `FLC + SPEP/UPEP+IFE` 排除 AL，全陰性才照 `99mTc-PYP` 確診 ATTR-CM！）。

### §4. 風險分層與處置決策樹（Risk Stratification & Management Algorithm）
- 寫出明確的**住院／ICU 分流標準**、**急性期劑量與再評估時鐘**（如 `2h` 追 `Spot UNa` 未達標即倍增）以及**慢性期階梯啟動時序與達標數字**。

### §5. 核心用藥比較表（Mandatory Drug Comparison Tables — 至少 1–2 張）
- 每張用藥比較表**強制包含下列五大決策維度**：
  1. **藥名／代表藥與精確劑量**：`起始劑量 → 目標劑量`、途徑與頻率。
  2. **使用時機與最適表型（When to Start）**：住院第幾天？哪種血壓／心率／腎功能／共病表型最先選？
  3. **核心優勢與實證終點（Pros & Evidence）**：具體降幅、試驗名稱、HR / ARR / NNT。
  4. **缺點、副作用與監測（Cons & Monitoring）**：特定毒性、追蹤時間點與處置切點。
  5. **絕對／相對禁忌與腎／肝調量紅線（Contraindications & Cut-offs）**：明確 `eGFR / CrCl`、`K+`、`SBP`、Child-Pugh、懷孕與致命配伍禁忌。

### §6. 診斷／表型鑑別比較表（Mandatory Diagnostic Differentiation Table — 至少 1 張）
- 針對最易混淆的 2–4 個表型或鑑別診斷，用具體數值與決定性特徵逐項對照（如 `HFrEF vs HFpEF`、`Constrictive vs Restrictive`）。

### §7. 臨床陷阱、常見誤區與查房秒殺題（Clinical Pitfalls & Pearls）
- 至少 **6 條**病房與內專最高頻犯錯紅線，強制採雙段格式：
  - `🚨 陷阱`：寫出具體的錯誤醫囑或直覺誤判。
  - `✅ 正解`：給出病生理理由與正確替代動作（含數字切點）。

### §8. 關鍵實證試驗速查表（Landmark Trials Cheat Sheet）
- 表列 **6–10 個**改變臨床決策的指標試驗：`試驗名 (年份)｜納入族群｜介入 vs 對照｜具體結果 (HR / ARR / NNT)｜一句話臨床改變`。

---

## 三、「禁止空泛摘要」強制驗收標準（Anti-Fluff Quality Gate）

凡出現無操作性、不能直接下醫囑的模糊空話，**一律視為驗收不通過，必須退回重寫**。

### 1. 黑名單空話 vs 小麻級合規改寫對照

| ❌ 禁止出現的空泛摘要（退件！） | ✅ 合格的小麻級高密度寫法（通過！） |
| :--- | :--- |
| 「密切監測生命徵象、腎功能與電解質」 | 「啟動後 `1–2 週` 追 `K+ / Cr`；容忍初期 `eGFR` 血流動力學降 `≤ 30%`；`K+ 5.1–5.5` 加 `SZC / Patiromer` 守藥，`> 5.5` 減半或暫停」 |
| 「視病人尿量適時調整利尿劑劑量」 | 「首劑給居家口服量 `1–2.5× IV`；給藥後 `2h` 測 `Spot UNa`，若 `< 50–70 mEq/L` 或 `6h UOP < 100–150 mL/h` **立即將 IV Loop 倍增**」 |
| 「依指引給予標準心衰四聯藥物」 | 「住院 `24–72h` 先上 `SGLT2i 10 mg QD` ＋低量 `MRA` (`K+ ≤ 5.0, eGFR ≥ 30`)；轉乾穩壓補 `ARNI 24/26 → 97/103 BID` ＋低量實證 `BB`；出院 `2–6 週` 每 `1–2 週` 滴定 (`STRONG-HF`)」 |
| 「注意藥物交互作用與嚴重副作用」 | 「`ACEi` 換 `ARNI` 必洗出 `36h` 防血管性水腫；`Vericiguat` 絕禁併 `PDE-5i`／長效 `Nitrate`；`Statin` 併降 TG 絕禁 `Gemfibrozil`」 |
| 「必要時安排進階影像或專科評估」 | 「疑 `ATTR-CM` **必先驗 `FLC + SPEP/UPEP+IFE` 排 AL**，全陰性後照 `99mTc-PYP Grade 2–3` 確診；最佳 FMT `≥ 3 月` 仍 `LVEF ≤ 35%` 評 ICD/CRT」 |

### 2. 單篇升級完稿 10 項量化驗收打勾清單（Definition of Done）
- [ ] 具備 `§1`–`§8` 全部八大欄位，並保留既有 SVG 圖解與文末 Anki 閃卡。
- [ ] 全文至少含 **≥ 15 個具體數值 Cut-off／劑量／時間窗**（附單位）。
- [ ] `§3` Workup 嚴格分成 `Step 1 → Step 2 → Step 3` 並標註順序紅線。
- [ ] 完整展開 [[TOC]] 該主題指定之 **2–3 張比較表**，用藥表必具五大決策維度。
- [ ] 表格內**零空泛敷衍格**（無「依情況調整」、「注意副作用」等空話）。
- [ ] `§7` 至少 **6 條**具具體數值的 `🚨 陷阱 → ✅ 正解`。
- [ ] `§8` 至少 **6 個**含具體數據（HR / ARR / NNT）之指標試驗。
- [ ] 所有主力用藥皆標註 `eGFR` 下限、血鉀／血壓門檻與特殊族群（高齡／懷孕／AF／洗腎）例外。
- [ ] 符合電報體排版（`→`、`±`、`↑/↓`、`🚨`、`✅`、反引號標數值與藥名），單段純文字不超過 3 行。
- [ ] 若含 SVG，通過 `0` 裸 `var(--)`、`0` `<figure>` 內空行、合法 XML 檢核。

---
**核心入口**：[[00_Dashboard]] ｜ [[TOC|九大專科總目錄與比較表藍圖]] ｜ [[Heart_Failure_HFrEF|⭐ 黃金範本：心臟衰竭]] ｜ [[TPL_Disease_Note|小麻新版筆記模板]]
