---
type: disease
subspecialty: Nephro
aliases:
  - Acute Kidney Injury
  - Acute Kidney Disease
  - AKI
  - AKD
  - KDIGO 2026 AKI
  - ATN
  - AIN
  - HRS-AKI
  - Contrast Nephropathy
  - Rhabdomyolysis
  - Myeloma Cast Nephropathy
  - Cholesterol Emboli
  - CRRT
  - ICRAKI
  - 急性腎損傷
  - 急性腎臟病
  - 急性腎小管壞死
  - 急性間質性腎炎
  - 連續性腎臟替代療法
tags:
  - board/high-yield
  - on-call
  - Nephro
  - ICU
  - CCU
  - senior-im
guideline_version: "KDIGO 2026 AKI & AKD Guideline (Draft), ICRAKI (NEJM Oct 2026), BICARICU-2 (JAMA Dec 2025), PROTECTION (NEJM 2024), STOP-OR-NOT (JAMA 2024), STARRT-AKI, CONFIRM"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：AKI 內科護腎、升壓、抗酸與特殊病因核心用藥五大維度比較表"
  - "表 5B：緊急透析 AEIOU 指徵與 IHD vs SLED vs CRRT（含 ICRAKI 2026 & Citrate）模式選擇比較表"
  - "表 6A：腎前性 vs ATN vs AIN vs GN vs 腎後性之尿液指數（FENa / FEUrea / UOsm）與尿沉渣圓柱鑑別表"
  - "表 6B：藥物性 AKI 機轉（血流動力學 / ATN / AIN / 結晶）與對比劑腎病變（CA-AKI）預防表"
---

# 急性腎損傷與急性腎臟病全解析 (AKI / AKD — KDIGO 2026 × ICRAKI) `⭐ 小麻v2`

> **一頁總綱**：**KDIGO 2026** 正式導入 **`C / U / B` 三軸分期**（將 `7d Cystatin C ≥ 1.5×` 與損傷標記 `[TIMP-2]·[IGFBP7] / NGAL` 升格為診斷工具），確立 **Baseline SCr 四階層選擇法**與變動期 **`Kinetic eGFR (KeGFR)`** 調藥。處置四大翻轉：**顯影劑與擇期手術前「不常規停 RASi」(`STOP-OR-NOT`)**、心臟手術給**靜脈胺基酸護腎 (`PROTECTION`)**、重度酸血症 (`pH < 7.20`) 優先打 **`NaHCO3` 降洗腎 15.5% (`BICARICU-2`)**、以及 ICU 重症需洗腎者首選 **`CRRT` 優於 `IHD`（`ICRAKI` *NEJM* Oct 2026 90d 死亡 `53.5% vs 63.1%`）**。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 KDIGO 2026 診斷門檻與 `C / U / B` 三軸分級
- **診斷門檻（符合任一即確診 AKI）**：① **48h 內 `SCr ↑ ≥ 0.3 mg/dL` (`≥ 26.5 μmol/L`)**；② **7d 內 `SCr ≥ 1.5×` 基準**；③ **🔥 KDIGO 2026 新增：`7d 內 Serum Cystatin C ≥ 1.5×` 基準**（突破肝硬化、肌少症、截肢與懷孕低 Cr 盲點）；④ **尿量 `< 0.5 mL/kg/h` 持續 `≥ 6h`**（必以**理想體重 `IBW`** 計算，防肥胖假少尿）。
- **分級鐵律**：**`C`（濾過）**、**`U`（尿量）**、**`B`（結構損傷標記）** 三軸獨立標註並取最重級別（例 `C1U0B1`）；**啟動 `RRT` 自動歸 `Stage 3`**。

| 嚴重度分期 | **C 軸**（`SCr` 或 `Cystatin C`） | **U 軸**（依 `IBW`） | **B 軸**（`[TIMP-2]·[IGFBP7]`, `NGAL`, `KIM-1`, `L-FABP`） | 臨床決策與處置強度 |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 0 / 亞臨床** | `C0`：未達濾過下降門檻 | `U0`：尿量正常 | `B0`（正常）vs 🔥 **`B1`（`C0U0B1` 亞臨床結構性 AKI）** | 腎小管已 G1 週期停滯但 SCr 未升 → 立即停腎毒藥、優化血流動力（`PrevAKI / BigpAK-2`） |
| **Stage 1** *(輕)* | `C1`：48h `SCr ↑ ≥ 0.3` 或 7d `SCr/CysC 1.5–1.9×` | `U1`：`< 0.5 mL/kg/h` × `6–12h` | `C1U1B0` 多為血流動力學功能變化；**`C1U0B1` 進展 CKD 風險極高** | 審藥、驗尿指標與尿沉渣、校正容積/灌流、排阻塞；無低容積者可做 **`FST`** |
| **Stage 2** *(中)* | `C2`：`SCr/CysC` **`2.0–2.9×`** 基準 | `U2`：`< 0.5 mL/kg/h` × **`≥ 12h`** | `B0` / `B1` | 改用 **`KeGFR`** 調腎排藥、停 `Metformin/SGLT2i`、密追 `K+/pH/I&O`、做 **`FST`** |
| **Stage 3** *(重)* | `C3`：**`≥ 3.0×`**、**`SCr ≥ 4.0 mg/dL`**、或**啟動 `RRT`** | `U3`：**`< 0.3 mL/kg/h` × `≥ 24h`** 或 **無尿 `≥ 12h`** | `B0` / `B1`（持續 Stage 2–3 測尿 **`CCL14`** 預測難逆轉性） | 排急切片/清創病因、保護前臂靜脈（**禁 PICC/鎖骨下**）、盯 `AEIOU` 與 `AKIKI-2` 上限 |

### 1.2 KDIGO 2026 Baseline SCr 四階層選擇法與五大判讀干擾因子
- **Baseline SCr 四階層優先序（KDIGO 2026 Fig 1）**：① **住院前 `7–365 天` 門診穩定 `SCr`**（最近值或中位數）→ ② 無舊值取**入院當下 `SCr`**（前提無入院即 AKI 證據）→ ③ 入院已疑 AKI 時，待未洗腎恢復期回溯取**住院最低 `SCr`** → ④ 最後手段以 `CKD-EPI` 假設 **`eGFR = 75 mL/min/1.73m²`** 反推（⚠️ 原有未知 CKD 會被誤判為高分期 AKI）。
- **假陽性／假陰性干擾因子**：
  1. **時間延遲 (`Lag time`)**：GFR 掉 `> 50%` 且延遲 `24–48h` SCr 才爬升；雙側無尿阻塞第 1 天 `SCr` 僅升 `0.5–1.0/d`，但真實 GFR 已為 **`0`**。
  2. **非穩態公式失準（KDIGO 2026 `2B`）**：`SCr` 急升期 `CKD-EPI` 嚴重**高估** GFR（致 `Vancomycin/Cefepime` 中毒），急降期則**低估**（致抗生素不足）→ 必改算 **`Kinetic eGFR (KeGFR)`**。
  3. **假性 AKI (`Pseudo-AKI` — `SCr ↑ 0.2–0.5` 但真實 GFR 正常)**：阻斷近端小管 **`OCT2 / MATE1`** 分泌肌酸酐之藥物（**`TMP-SMX`、`Cimetidine`** [Famotidine/PPI 不影響]、**`Dolutegravir / Bictegravir / Cobicistat`**、`Pyrimethamine`、**`CDK4/6i` [`Abemaciclib/Palbociclib/Ribociclib`]**、`Olaparib`、`Dronedarone`、`Fenofibrate`）→ 驗 **`Serum Cystatin C` 完全正常** 一秒拆穿！
  4. **檢驗比色法干擾 (`Jaffe`)**：嚴重 DKA 之 **`Acetoacetate`** 或 **`Cefoxitin`** 干擾鹼性苦味酸法致假高 Cr（酵素法不受影響）。
  5. **假性低 `SCr` 掩蓋重症**：肝硬化（低肌酸合成＋肌少＋稀釋）、高齡臥床肌少症、**懷孕**（生理高濾過正常 `SCr 0.4–0.6`，升至 **`0.9`** 已屬翻倍 AKI！）。

### 1.3 時間連續體 (`AKI ⊂ AKD → CKD`) 與 90 天五大結局
- **`Transient AKI` (`≤ 48h` 逆轉)** vs **`Persistent AKI` (`> 48h–7d`)** ⊂ **`AKD` (`0–90d` 內任何結構/功能異常：AKI、或未達 AKI 速度之 `GFR < 60`、`GFR ↓ ≥ 35%`、`SCr ↑ > 50%`、新發白蛋白尿/血尿)** → **`CKD` (`> 90d`)**。
- **90 天五大結局**：① 完全恢復；② **腎功能儲備受損 (`Reduced RFR`：SCr 雖回基準但腎元已損半，下次小感染吃 NSAID 立刻再發 AKI)**；③ 新發/惡化 CKD；④ ESKD；⑤ 死亡與 MACE／心衰住院飆升。即使 `eGFR ≥ 90`，只要 **`UACR > 300–1,000 mg/g`**，AKI 風險即飆升 **`3.5–5.5×`**！

<figure class="diagram-card">
<svg viewBox="0 0 900 265" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="KDIGO 2026 AKI C/U/B三軸與AKD連續體及腎絲球入出球自動調節與藥物AKI四象限圖解">
  <rect x="0" y="0" width="900" height="265" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 KDIGO 2026 AKI/AKD 三軸新架構 ＆ 腎絲球自動調節 (Triple Whammy)／藥物 AKI 四象限 (Figure 11) 圖解</text>
  <!-- Panel 1: KDIGO 2026 C/U/B & AKI-AKD-CKD Continuum -->
  <g transform="translate(16,38)">
    <rect width="286" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--primary, #2563eb)">① KDIGO 2026 C/U/B 三軸與連續體</text>
    <text x="10" y="41" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">• C 軸：SCr (+0.3/48h 或 ≥1.5×) 或 Cystatin C ≥1.5×</text>
    <text x="10" y="59" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">• U 軸：&lt;0.5 mL/kg/h (6h/12h) → &lt;0.3(24h)/無尿12h</text>
    <text x="10" y="77" font-size="10" font-weight="800" fill="var(--error, #dc2626)">• B 軸：TIMP2·IGFBP7 / NGAL / KIM-1 (C0U0B1=亞臨床!)</text>
    <line x1="10" y1="88" x2="276" y2="88" stroke="var(--border, #cbd5e1)"/>
    <rect x="10" y="97" width="80" height="44" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.12" stroke="var(--error, #dc2626)"/>
    <text x="16" y="114" font-size="10" font-weight="800" fill="var(--error, #dc2626)">AKI (≤7天)</text>
    <text x="15" y="131" font-size="9" fill="var(--foreground, #0f172a)">≤48h vs &gt;48h</text>
    <text x="94" y="122" font-size="12" font-weight="800" fill="var(--muted-foreground, #64748b)">⊂</text>
    <rect x="108" y="97" width="82" height="44" rx="5" fill="var(--warning, #d97706)" fill-opacity="0.12" stroke="var(--warning, #d97706)"/>
    <text x="114" y="114" font-size="10" font-weight="800" fill="var(--warning, #d97706)">AKD (≤90天)</text>
    <text x="114" y="131" font-size="9" fill="var(--foreground, #0f172a)">含慢升/蛋白尿</text>
    <text x="193" y="122" font-size="11" font-weight="800" fill="var(--muted-foreground, #64748b)">➔</text>
    <rect x="206" y="97" width="70" height="44" rx="5" fill="var(--primary, #2563eb)" fill-opacity="0.12" stroke="var(--primary, #2563eb)"/>
    <text x="211" y="114" font-size="10" font-weight="800" fill="var(--primary, #2563eb)">CKD(&gt;90d)</text>
    <text x="211" y="131" font-size="9" fill="var(--foreground, #0f172a)">3m必複查!</text>
    <text x="10" y="162" font-size="9.5" fill="var(--foreground, #0f172a)">• 變動期調藥必算 Kinetic eGFR (KeGFR)</text>
    <text x="10" y="180" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">• Pseudo-AKI (CysC正常)：Baktar/Cimetidine/Dolutegravir</text>
    <text x="10" y="198" font-size="9.5" fill="var(--muted-foreground, #64748b)">• Cr 回正常仍可能「腎功能儲備 RFR 受損」易再發！</text>
  </g>
  <!-- Panel 2: Glomerular Autoregulation & Triple Whammy -->
  <g transform="translate(314,38)">
    <rect width="276" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--error, #dc2626)">② 腎絲球內壓自動調節 vs Triple Whammy</text>
    <line x1="16" y1="84" x2="96" y2="84" stroke="var(--primary, #2563eb)" stroke-width="7" stroke-linecap="round"/>
    <circle cx="138" cy="84" r="34" fill="var(--card, #ffffff)" stroke="var(--foreground, #0f172a)" stroke-width="2"/>
    <line x1="180" y1="84" x2="260" y2="84" stroke="var(--error, #dc2626)" stroke-width="4.5" stroke-linecap="round"/>
    <text x="14" y="66" font-size="9.5" font-weight="800" fill="var(--primary, #2563eb)">入球 (靠 PGE2 撐開)</text>
    <text x="174" y="66" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">出球 (靠 AngII 縮緊)</text>
    <text x="114" y="88" font-size="10.5" font-weight="800" fill="var(--foreground, #0f172a)">PGC/GFR</text>
    <text x="12" y="134" font-size="10" font-weight="700" fill="var(--error, #dc2626)">1. 入球鎖死：NSAID / CNI (Tacrolimus) / 高血鈣 / HRS</text>
    <text x="12" y="153" font-size="10" font-weight="700" fill="var(--warning, #d97706)">2. 出球鬆開：ACEi / ARB（雙側腎動脈狹窄時急崩！）</text>
    <text x="12" y="172" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">3. 低灌流/靜脈高壓：脫水/利尿劑 或 心衰高 CVP 鬱血！</text>
    <text x="12" y="194" font-size="9.5" font-weight="800" fill="var(--success, #16a34a)">✓ 2026 大翻轉：顯影劑與擇期手術前「不常規停 RASi」！</text>
  </g>
  <!-- Panel 3: KDIGO 2026 Drug-AKI 4 Quadrants -->
  <g transform="translate(602,38)">
    <rect width="282" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--foreground, #0f172a)">③ KDIGO 2026 藥物腎損傷四象限 (Fig 11)</text>
    <rect x="10" y="30" width="126" height="80" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.5"/>
    <text x="16" y="46" font-size="9.5" font-weight="800" fill="var(--success, #16a34a)">功能變(+) / 無損傷(−)</text>
    <text x="16" y="63" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">ACEi/ARB, SGLT2i</text>
    <text x="16" y="79" font-size="9" fill="var(--muted-foreground, #64748b)">Cr 微升 ≤30% 屬護腎</text>
    <text x="16" y="95" font-size="9" font-weight="700" fill="var(--success, #16a34a)">生理反應 ➔ 切勿停藥！</text>
    <rect x="144" y="30" width="128" height="80" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.5"/>
    <text x="150" y="46" font-size="9.5" font-weight="800" fill="var(--warning, #d97706)">功能正常(−) / 有損傷(+)</text>
    <text x="150" y="63" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">早期 AMG/Vanco, VEGFi</text>
    <text x="150" y="79" font-size="9" fill="var(--muted-foreground, #64748b)">SCr 還沒升但小管已傷</text>
    <text x="150" y="95" font-size="9" font-weight="700" fill="var(--warning, #d97706)">最隱蔽！靠 TDM/NGAL 抓</text>
    <rect x="10" y="118" width="262" height="84" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.10" stroke="var(--error, #dc2626)" stroke-width="1.6"/>
    <text x="16" y="136" font-size="10" font-weight="800" fill="var(--error, #dc2626)">🚨 功能惡化(+) ＋ 結構損傷(+) 雙陽性最高危群：</text>
    <text x="16" y="154" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">• NSAIDs（縮入球＋直接傷小管/AIN/MCD！）</text>
    <text x="16" y="171" font-size="9.5" fill="var(--foreground, #0f172a)">• Cisplatin / Ifosfamide、高劑量 MTX、TDF、顯影劑</text>
    <text x="16" y="189" font-size="9" font-weight="700" fill="var(--error, #dc2626)">*急性脫水生病啟動 Sick Day Rules：暫停 SADMANS！</text>
  </g>
</svg>
</figure>

---

## §2. 病因、誘因與病生理分型

### 2.1 腎前性 (`Prerenal Azotemia`, ~55–60% — 小管結構尚完整，早期可逆)
- **真性低血容積**：大出血、吐瀉／NG 引流、過度利尿、高血糖滲透性利尿、燒燙傷／胰臟炎第三空間滲漏。
- **有效動脈血容積下降 (`↓EABV`) 與靜脈背壓**：
  - **第一型心腎症候群 (`CRS-1`, `ESCAPE`)**：核心元兇為**高中心靜脈壓 (`CVP > 12–15 mmHg`) 致腎靜脈鬱血**壓垮灌流壓 (`MAP − CVP`) → 治療為**積極靜脈利尿脫水**非灌水；脫水中 `SCr ↑ 0.2–0.3` 伴血液濃縮屬 `Pseudo-WRF` 預後更佳。
  - **肝腎症候群 (`HRS-AKI`)**、**重度腎病症候群** (`Albumin < 2.0 g/dL`)。
  - **腹腔室隔症候群 (`ACS`)**：大量輸液／緊繃腹水／胰臟炎致膀胱壓 **`IAP > 20 mmHg`** 直接壓扁腎靜脈與腎實質 → 灌水惡化，必減壓引流／開腹。
- **腎內自動調節破壞 (`Triple Whammy`)**：**入球收縮**＝`NSAIDs/COX-2i`、`CNI (Tacrolimus/Cyclosporine)`、嚴重高血鈣、HRS；**出球擴張**＝`ACEi/ARB`（於**雙側腎動脈狹窄**或孤立腎狹窄時 GFR 驟崩 `> 30%`）。

### 2.2 腎因性 (`Intrinsic AKI`, ~35–40% — 四大解剖分區無漏網排查)
- **A. 腎小管 (`Tubular`, 佔腎性 85%)**：
  - **缺血性 `ATN`**：S3 近端小管＋髓質厚升支 (`mTAL`) 缺氧脫落；三期病程＝起始 → 維持少尿（1–3 週）→ **恢復多尿期 (`Post-ATN Polyuria` 日排 `3–5 L`，嚴防低鉀／低鎂／低磷與脫水)**。
  - **毒藥物 `ATN`**：`Aminoglycosides`（給藥 **5–10d** 後非少尿型＋低鉀鎂，改 `Once-daily` 降毒）、`Vancomycin`（追 `AUC/MIC 400–600`；`Vanco + Pip-Tazo` 增 Cr 風險可換 `Cefepime`）、`Cisplatin`（重度失鎂）、`Ifosfamide / TDF`（Fanconi）、`Amphotericin B`（Type 1 RTA）、`Colistin`。
  - **橫紋肌溶解 (`Rhabdomyolysis`) ＆ 血管內溶血**：**尿試紙潛血 `3–4+` 但鏡檢 `RBC 0–2/HPF`**、`CK > 5,000–20,000`、`↑K+/↑PO4/↑UA`、**`BUN/Cr < 10:1`**、初期嚴重低血鈣（**無抽搐/高鉀 ECG 變化嚴禁補 IV 鈣，防恢復期反彈高血鈣！**）。
  - **腫瘤溶解 (`TLS`)、骨髓瘤輕鏈管型 (`Myeloma Kidney`) 與結晶**：`TLS` 高尿酸＋磷酸鈣雙塞管；**骨髓瘤**呈現 **「尿蛋白落差 (`Protein Gap`)」＝試紙蛋白 `(−)/trace` 但 `UPCR > 1–3 g/g`**（立即驗 `FLC > 500–1,000 mg/L` 上 `Dara-CyBorD / Bortezomib + 高量 Dex`）；結晶塞管見 `Acyclovir`（針狀）、高量 `MTX`（需鹼化 `pH > 7.0`＋Leucovorin±`Glucarpidase`）、`Sulfadiazine`（麥束狀）、草酸鈣（信封狀）。
- **B. 腎間質 (`AIN`)**：藥物過敏佔 `70%`（**`5P`**：**`PPI` [最隱匿！]**、`Penicillins/β-lactams`、**`Painkillers [NSAIDs]` [可併發 MCD 重度蛋白尿！]**、`Sulfa [Baktar/Lasix]`、`Allopurinol/Rifampin`）＋ **`ICI-AKI`**（必同步停共犯 `PPI`）。經典三聯徵（燒＋疹＋嗜伊紅球高）僅 **`< 10%`**；**尿嗜伊紅球敏感/特異度皆差已棄用**；雙眼紅痛葡萄膜炎想 **`TINU`**。
- **C. 腎絲球 (`RPGN`)**：變形紅血球 (`> 40%`) / 棘狀紅血球 (`≥ 5%`) ＋ `RBC casts` → 三大型（`Anti-GBM`、`IC`、`Pauci-immune ANCA`，見 [[Glomerulonephritis_RTA]]）。
- **D. 腎血管 (`Renovascular`)**：
  - **微血管 `MAHA`**：`TTP/aHUS`、`DIC`、`HELLP`、惡性高血壓、**硬皮症腎危象 (`SRC` → 立即 `Captopril` 絕不停！)**。
  - **膽固醇結晶栓塞 (`Atheroembolic`)**：導管／主動脈手術／抗凝後 **延遲 `1–4 週`**（對比顯影劑 `48–72h`）＋ **藍趾 (`Blue toe`) ＋ 網狀青斑 ＋ 眼底 `Hollenhorst` 斑 ＋ 低 `C3/C4` ＋ 嗜伊紅球高** → 給高強度 Statin，**嚴禁抗凝！**
  - **急性腎動脈血栓／梗塞**：`AF` 或主動脈剝離突發單側劇腰痛＋血尿＋**血清 `LDH` 單獨飆破數千（AST/ALT 正常）**。

### 2.3 腎後性阻塞 (`Postrenal`, ~5–10%)
- 需雙側輸尿管或膀胱出口阻塞（**孤立腎／移植腎單側即爆 AKI**）。
- **🚨 腎超「無水腎」卻是真阻塞三大陷阱**：① 阻塞超早期 (`< 24–48h`) 或嚴重脫水少尿（補水後重照才現形）；② **後腹膜纖維化 (`IgG4-RD`/淋巴瘤/放療) 或骨盆腫瘤包覆 (`Encasement`)**；③ 鹿角結石填滿腎盂。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **排致命急症 (`AEIOU`)**：生命徵象、**12-lead ECG**（抓高鉀尖 T/寬 QRS）、`SpO2`、急測 `VBG/ABG`（看 `pH`、`K+`、`Lactate`）。
2. **床邊 POCUS ＋ 排阻塞**：先**沖洗／更換 `Foley`** ＋ **膀胱超音波**（`PVR > 150–200 mL` 即尿滯留）；POCUS 掃 **IVC / 肺 B-lines / 雙腎水腎**，區分真脫水 vs 高 CVP 鬱血（`CRS-1`）vs 阻塞；腹脹少尿測膀胱內壓 **`IAP`**（`> 20 mmHg` ＝ ACS）。
3. **即刻檢視用藥單**：辨識 `SADMANS`、近期顯影劑、抗生素 (`AMG/Vanco/Pip-Tazo/Baktar`)、`PPI`、`NSAID`、`ICI`、`CNI`、`Acyclovir/MTX`。

### Step 2｜核心實驗室與一線影像（1–24 h）
1. **血液必抽**：BMP (`Na/K/Cl/HCO3/BUN/Cr`)、**`Serum Cystatin C`**（疑 `Pseudo-AKI` 或肌少／肝硬化必加）、CBC（看血小板/裂紅血球）、`Ca/P/Mg/Uric acid/Albumin`、**`CK` ＆ `LDH`**（排橫紋肌溶解／TLS／腎梗塞）。
2. **尿液必驗（🚨 給利尿劑前抽最準！）**：
   - **尿液常規＋人工顯微鏡沉渣**（看 `Muddy brown casts`、`WBC casts`、`Acanthocytes ≥ 5% / RBC casts`、結晶、試紙潛血 vs 鏡檢 RBC 落差）。
   - **尿液指數**：`Spot UNa`、`UCl`（嘔吐代鹼時必看）、`UCr`、`UUrea`、`UOsm`、`UPCR`（對照試紙抓骨髓瘤 `Protein Gap`）。
3. **正式腎臟超音波 (`Renal US`)**：看雙腎大小（`< 9 cm`＋皮質變薄提示慢性 CKD；DM/澱粉樣變/HIVAN/ADPKD 腎偏大）、水腎與都卜勒腎動脈血流。

### Step 3｜進階確診與病因定型（> 24 h 或警訊觸發 — 🚨 嚴守順序紅線！）
1. **懷疑 `Pseudo-AKI`**：**先驗 `Cystatin C` 確認正常**，絕勿貿然停救命 `TMP-SMX / Dolutegravir / CDK4/6i`。
2. **Stage 1–2 少尿預後分層**：確認**無低血容積後**執行 **`Furosemide Stress Test (FST)`**（`1.0` 或曾用 Loop 者 `1.5 mg/kg IV` → `2h` 尿 `< 200 mL` 預測進展至 RRT，Sen 87% / Spe 84%）；高危心臟術後可用 **`[TIMP-2]·[IGFBP7] > 0.3`** 或持續 Stage 2–3 測 **`CCL14`**。
3. **疑 `GN / Vasculitis / TMA / Myeloma`**：**先抽血清學**（`C3/C4`、`ANA/dsDNA`、`ANCA`、`Anti-GBM`、`SPEP/UPEP+IFE`、`FLC`、周邊血片/`ADAMTS13`、`HBV/HCV/HIV`）。
4. **腎臟切片 (`Renal Biopsy`) 順序紅線**：**必先排除泌尿道阻塞、單側腎（相對禁忌）、未控高血壓 (`BP ≥ 160/95`)、凝血異常／血小板 `< 50–80k` 及抗凝/抗血小板未停藥**；高疑 `RPGN`（危及生命）抽血後即同步給脈衝類固醇，不因等切片延誤！

---

## §4. 風險分層與處置決策樹

### 4.1 急性期血流動力、輸液與內科處置協議（KDIGO 2026）
> [!on-call] AKI 急性期黃金決策樹（KDIGO 2026 × BICARICU-2 × PROTECTION）
> 1. **輸液與血壓**：無出血性休克首選**平衡晶體液 (`LR / Plasma-Lyte`)** 優於大量 `0.9% NaCl`（`SMART/SALT-ED`，但嚴重 `TBI` 除外）；**嚴禁人工澱粉 `HES` (`1B`)**。休克首選 **`Norepinephrine`** 守 **`MAP ≥ 65 mmHg`**（原慢性高血壓可上調 **`75–85 mmHg`**, `SEPSISPAM`）；**`1A` 禁腎劑量 Dopamine / Fenoldopam / ANP**。
> 2. **體液過載與酸血症**：**禁為「預防 AKI」或「把少尿洗成非少尿」打利尿劑**；僅用於臨床體液過載（`2B`，先高量 IV Loop 優於直接超濾 `1C`）。合併 **`pH < 7.20`** 且無嚴重肺水腫／高鈉時，優先打 **`4.2% IV NaHCO3` 維持 `pH ≥ 7.30`**（`BICARICU-2` 降 RRT 需求 **`15.5%`**, `2C`）。
> 3. **解除阻塞後多尿 (`Post-obstructive Diuresis`)**：暢通後若 `UOP > 200 mL/h × ≥ 2h`，禁 1:1 狂灌等張鹽水（會讓多尿永無止境！）→ 改以 **`0.45% NaCl` 補前 1–2h 尿量的 `50%`** 並密追 `Na/K/Mg/P`。
> 4. **特殊急症**：
>    - **橫紋肌溶解**：早期大量等張晶體液維持 **`UOP ≥ 200–300 mL/h`** 是唯一基石（不常規鹼化尿液或給 `Mannitol`；無症狀禁補鈣）。
>    - **高危／已發 `TLS`**：首選 **`Rasburicase`**（`1B`，**G6PD 缺乏絕禁！**）。
>    - **藥物性 `AIN` / `ICI-AKI`**：立停致病藥（ICI-AKI 必同步停 `PPI`）；`3–5d` 未改善於 `1–2 週` 內給 **`Prednisolone 0.8–1 mg/kg/d`**。
>    - **`HRS-AKI`**：停利尿劑＋`IV Albumin 1 g/kg/d` (上限 `100 g`) × `2d` 無效確認 → **`Terlipressin`（連續滴注較安全）＋ `Albumin 20–40 g/d`**（ICU 等效替代 `Norepinephrine`）；**🚨 `CONFIRM` 禁忌：`ACLF Gr3`、`SpO2 < 90%`、肺水腫或 `SCr > 5.0` 禁 Terlipressin！**

### 4.2 圍術期與藥物管理三大翻轉 (`STOP-OR-NOT` / `RELIEF` / `PROTECTION`)
- **三大不停 `RASi` 翻轉**：**① 血管內顯影劑前 (`2C`)、② 擇期心臟手術前 (`2D`)、③ 擇期重大非心臟手術前 (`2B`) 均「不常規停用 `ACEi/ARB`」**（`STOP-OR-NOT`）；僅急性脫水休克時依 **`Sick Day Rules`** 暫停 **`SADMANS`**（`SGLT2i / ACEi / Diuretics / Metformin [eGFR <30 禁] / ARB / NSAIDs / Sulfonylureas`）。
- **圍術期護腎**：重大腹手術採**適度正平衡 (`+1–2 kg/24h`, `RELIEF`, `1B`)**；心臟體外循環手術採 **生物標記導引多元護腎包 (`BigpAK-2`, `1B`)** ＋ 圍術期 **`IV 平衡胺基酸輸注 ≤ 3d` (`PROTECTION`, `2A`)**。

### 4.3 洗腎 (`RRT`) 啟動時機、處方劑量與出院追蹤
- **啟動決策**：有 **`AEIOU`** 急症立即啟動；無急症之 Stage 3 採**延遲觀察 (`STARRT-AKI`, `1C`，~40% 自癒免洗)**，但達 **`AKIKI-2` 安全上限（無尿 `> 72h` 或 `BUN > 112 mg/dL`）** 立即啟動！
- **導管順序 (`1A`)**：**`RIJ` 右內頸（首選）→ 股靜脈 → `LIJ`**；🚨 **絕對禁「鎖骨下靜脈 (`Subclavian`)」**（30–50% 中心靜脈狹窄報廢未來瘻管！）。
- **`CRRT` 脫離標準**：血壓穩且**未用利尿劑 `24h` 自發尿量 `> 400–500 mL`**（用利尿劑 `> 2,000 mL/24h`）。
- **出院後結構化追蹤 (`1B`)**：**`90 天內`（Stage 3 / AKI-D 於 `2–4 週內`）** 複查 `SCr + Cystatin C + UACR + BP`，血壓與腎穩回後**主動重啟 `RASi / SGLT2i` (`1B`)**！

<figure class="diagram-card">
<svg viewBox="0 0 900 265" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AKI尿液指標與低FENa腎性例外及尿液沉渣顯微指紋與ICRAKI 2026洗腎決策圖解">
  <rect x="0" y="0" width="900" height="265" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 小麻尿液指標與「低 FENa 腎性陷阱」· 尿沉渣顯微指紋 · 2026 洗腎時機與模式 (STARRT-AKI / ICRAKI)</text>
  <!-- Left: Urine Indices, FST & Low FENa Traps -->
  <g transform="translate(16,38)">
    <rect width="292" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--primary, #2563eb)">① 尿指標秒判 ＆ 低 FENa (&lt;1%) 五大陷阱</text>
    <text x="10" y="40" font-size="9.5" fill="var(--foreground, #0f172a)">• 腎前：BUN/Cr&gt;20, Uosm&gt;500, UNa&lt;20, FENa&lt;1%</text>
    <text x="10" y="57" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">• 打過利尿劑必改算 FEUrea (&lt;35%＝腎前性！)</text>
    <text x="10" y="74" font-size="9.5" fill="var(--foreground, #0f172a)">• 劇吐代謝鹼 UNa 假高 ➔ 改看 Urine Cl &lt;20！</text>
    <rect x="10" y="83" width="272" height="74" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.4"/>
    <text x="16" y="100" font-size="10" font-weight="800" fill="var(--error, #dc2626)">🚨 內專必考：FENa &lt;1% 卻非單純脫水的 5 病：</text>
    <text x="16" y="117" font-size="9.5" fill="var(--foreground, #0f172a)">① 顯影劑腎病 ｜ ② 早期橫紋肌溶解 / 急性溶血</text>
    <text x="16" y="134" font-size="9.5" fill="var(--foreground, #0f172a)">③ 急性腎絲球腎炎 / 血管炎 / 硬皮症腎危象 SRC</text>
    <text x="16" y="150" font-size="9.5" fill="var(--foreground, #0f172a)">④ HRS-AKI (FENa&lt;0.2%) / 早敗血 ｜ ⑤ 急性阻塞初期</text>
    <text x="10" y="176" font-size="9.5" font-weight="800" fill="var(--primary, #2563eb)">💉 FST 壓力測試 (Lasix 1.0 或 1.5 mg/kg IV)：</text>
    <text x="10" y="194" font-size="9.5" fill="var(--foreground, #0f172a)">2 小時總尿量 &lt;200 mL ➔ 高度預測惡化至洗腎！</text>
  </g>
  <!-- Middle: Urine Sediment & Special Syndromes -->
  <g transform="translate(320,38)">
    <rect width="278" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--warning, #d97706)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--warning, #d97706)">② 尿液顯微指紋與秒殺臨床破綻</text>
    <text x="10" y="41" font-size="9.5" fill="var(--foreground, #0f172a)">• 泥棕顆粒管型＋RTECs ＝ 缺血/毒性 ATN</text>
    <text x="10" y="59" font-size="9.5" fill="var(--foreground, #0f172a)">• WBC casts＋無菌膿尿 ＝ AIN (停 PPI/NSAID/ICI!)</text>
    <text x="10" y="77" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">• 棘狀變形 RBC＋RBC casts ＝ RPGN 急腎切片！</text>
    <text x="10" y="95" font-size="9.5" font-weight="800" fill="var(--primary, #2563eb)">• 試紙潛血 3+ 但鏡檢無 RBC ＝ 肌紅蛋白/溶血！</text>
    <text x="10" y="113" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">• 試紙蛋白(−) 但 UPCR 極高 ＝ 骨髓瘤輕鏈腎！</text>
    <text x="10" y="131" font-size="9.5" fill="var(--foreground, #0f172a)">• 信封結晶＝防凍劑草酸鈣 ｜ 針狀＝Acyclovir</text>
    <line x1="10" y1="141" x2="268" y2="141" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="159" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">• 導管 1–4w 藍趾+網狀青斑+低補體 ＝ 膽固醇栓塞</text>
    <text x="10" y="177" font-size="9.5" fill="var(--foreground, #0f172a)">• AF 劇烈腰痛＋LDH 單獨暴衝 ＝ 急性腎動脈梗塞</text>
    <text x="10" y="195" font-size="9.5" fill="var(--muted-foreground, #64748b)">• HRS-AKI：ACLF Gr3 / SpO2&lt;90% 禁 Terlipressin！</text>
  </g>
  <!-- Right: RRT Timing, ICRAKI 2026 & Citrate -->
  <g transform="translate(610,38)">
    <rect width="274" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="2"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--error, #dc2626)">③ 2026 RRT 洗腎時機、ICRAKI 與檸檬酸</text>
    <text x="10" y="40" font-size="9.5" font-weight="700" fill="var(--success, #16a34a)">• 時機：無 AEIOU 採延遲觀察 (STARRT-AKI, 1C)；</text>
    <text x="16" y="56" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">但無尿 &gt;72h 或 BUN &gt;112 必啟動 (AKIKI-2)！</text>
    <text x="10" y="73" font-size="9.5" fill="var(--primary, #2563eb)">• pH&lt;7.20 重度酸血症先打 NaHCO3 可降 RRT 率 15%!</text>
    <rect x="10" y="82" width="254" height="54" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.11"/>
    <text x="15" y="99" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">🔥 ICRAKI (NEJM Oct 2026 提前終止！)：</text>
    <text x="15" y="115" font-size="9" font-weight="700" fill="var(--foreground, #0f172a)">ICU 重症 AKI 首選間歇 IHD 未達非劣性，90d 死亡率</text>
    <text x="15" y="129" font-size="9" font-weight="800" fill="var(--error, #dc2626)">63.1% vs CRRT 53.5%！休克/腦腫/ALF 必用 CRRT！</text>
    <text x="10" y="153" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">• CRRT 劑量：20–25 mL/kg/h (開25–30；追血磷!)</text>
    <text x="10" y="171" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">• 管路首選右內頸 RIJ（嚴禁鎖骨下靜脈毀未來瘻管!）</text>
    <text x="10" y="189" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">• 抗凝首選局部 Citrate：Total/iCa &gt;2.5＝檸檬酸中毒！</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥與腎臟替代療法比較表

### 表 5A｜AKI 內科護腎、升壓、抗酸與特殊病因核心用藥五大維度比較表

| 藥名／代表藥與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測 (Cons & Monitoring) | 絕對／相對禁忌與腎／肝紅線 (Contraindications & Cut-offs) |
| :--- | :--- | :--- | :--- | :--- |
| **平衡晶體液**<br>`LR` / `Plasma-Lyte`<br>復甦 `250–500 mL` bolus；橫紋肌維尿 `≥ 200–300 mL/h` | 真性低血容積、敗血症、橫紋肌溶解、重大腹手術 (`+1–2 kg/24h`) | **`SMART / SALT-ED`**：較大量 `0.9% NaCl` 顯著降高氯腎血管收縮與 **`MAKE30` (`OR 0.90`)**；KDIGO `1B` | 過度輸液致高 CVP 肺水腫／ACS；LR 含 `K+ 4 mEq/L`（臨床仍較 NS 少升血鉀，因無酸血症驅鉀出細胞） | **嚴重創傷性腦損傷 (`TBI`)** 避用偏低張 `LR`（改 `0.9% NaCl`）；`CRS-1` 肺水腫或 `IAP > 20` 嚴禁盲灌；**`HES` 澱粉類 `1B` 絕禁** |
| **`IV 4.2% Sodium Bicarbonate`**<br>`125–250 mL/30 min` 滴定至 `pH ≥ 7.30`（上限 `1,000 mL/24h`） | Stage 2–3 AKI 併**重度代謝性酸血症 (`pH < 7.20`)** 且無肺水腫 | **`BICARICU-2` (*JAMA* 2025)**：降住院 RRT 需求 **`15.5%` (`35% vs 50%`)**；`BICAR-ICU` 亞組降 28d 死亡 | 高血鈉、體液過載肺水腫、降游離鈣 `iCa`、低血鉀；每 `2–4h` 追 `ABG/VBG + iCa + Na/K` | 嚴重低血氧肺水腫、`Na+ > 150 mEq/L`、或無法排除之高碳酸呼吸衰竭（CO2 產生增）；**不建議用於預防 CA-AKI (`PRESERVE`)** |
| **`IV Furosemide`**<br>FST：`1.0 mg/kg`（曾用 Loop 給 `1.5 mg/kg`）；去充血 `40–160 mg IV q8–12h` | **僅限體液過載 (`2B`)** 或無低容積之 Stage 1–2 AKI 做 **`FST` 風險分層 (`2C`)** | 降高 CVP 改善 `CRS-1`；`FST` `2h < 200 mL` 預測 RRT **Sen 87% / Spe 84%**；無 AEIOU 先利尿優於急超濾 (`1C`) | 耳毒性（高量靜推速率須 **`≤ 4 mg/min`**）、低血鉀／低血鎂、濃縮性代謝鹼中毒；給藥 `2h` 追 `Spot UNa` | **絕對禁用於「預防 AKI」或「洗少尿成非少尿」**；低血容積／休克未復甦禁給；無尿且 `FST` 失敗勿無限疊量 |
| **`IV 平衡胺基酸輸注`**<br>`2 g/kg/day`（上限 `100 g/d`）圍術期連滴 `≤ 72h` | **心臟體外循環手術**成人圍術期護腎（KDIGO 2026 `2A`） | **`PROTECTION` (*NEJM* 2024, n=3,511)**：招募腎儲備降總 AKI **`26.9% vs 31.7%` (`RR 0.85`)**、降 Stage 3 AKI **`1.6% vs 3.0%`** | 輕度 `BUN` 上升、靜脈炎；術後每日監測 `SCr / BUN / UOP` | 既有 **Stage 4–5 CKD (`eGFR < 30`)**、嚴重尿素循環障礙／高血氨肝性腦病變、胺基酸代謝異常者禁用 |
| **`Terlipressin`**（＋`Albumin 20–40 g/d`）<br>連續滴注 `2 mg/24h` 起（最高 `12 mg/24h`）或 `0.85 mg IV q6h` | 確診 **`HRS-AKI`**（停利尿＋`Albumin 1 g/kg/d × 2d` 無效） | **`CONFIRM` (*NEJM* 2021)**：HRS 逆轉率 **`32% vs 17%`**；連續滴注大幅降缺血副作用；ICU 可改 `Norepinephrine` | **急性呼吸衰竭 (`14% vs 5%`)**、冠脈／腸系膜／末梢缺血、腹瀉低血鈉；連監 `SpO2`、心電圖與末梢灌流 | 🚨 **`CONFIRM` 黑框禁忌：`ACLF Grade 3`、基準 `SpO2 < 90%`、肺水腫、`SCr > 5.0 mg/dL`、活動性冠心/周邊缺血** |
| **`Rasburicase`**<br>`3–6 mg` 固定劑量（或 `0.2 mg/kg`）IV 單劑 | 高危或已發生 **腫瘤溶解症候群 (`TLS`)** 之高尿酸 AKI（KDIGO `1B`） | 4 小時內將尿酸直接氧化成水溶性 Allantoin 暴降 `> 85%`，遠優於 `Allopurinol / Febuxostat` | 過敏反應、變性血紅素血症；送檢尿酸管**必置冰浴**防體外持續分解假低！ | 🚨 **`G6PD` 缺乏症絕對禁用**（爆發致命性血管內溶血與變性血紅素血症！）；懷孕禁用 |

### 表 5B｜緊急透析 `AEIOU` 指徵與 `IHD` vs `SLED` vs `CRRT`（含 2026 `ICRAKI`）模式選擇比較表

- **五大絕對緊急洗腎指徵 (`AEIOU` — 不等待 `STARRT-AKI` 立即上機)**：**`A`** 經 `NaHCO3` 仍 `pH < 7.15` 或肺水腫無法給鹼；**`E`** 難治性 `K+ > 6.5` 或 ECG 變化／急升（橫紋肌/TLS）；**`I`** 可透析毒藥 **`SLIME`**（Salicylates / Lithium / Isopropanol / Methanol / Ethylene glycol）＋ `Valproate / MALA / Dabigatran`；**`O`** 利尿阻抗低血氧肺水腫；**`U`** **尿毒性心包膜炎（禁肝素防心包填塞！）**／腦病變／大出血。

| RRT 模式與精準處方 | 最適臨床表型與時機 (When to Choose) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、併發症與關鍵監測 (Cons & Monitoring) | 禁忌、抗凝與調藥紅線 (Cut-offs & Anticoagulation) |
| :--- | :--- | :--- | :--- | :--- |
| **`CRRT`**<br>*(CVVH / CVVHD / CVVHDF)*<br>送達劑量 **`20–25 mL/kg/h`**（開 `25–30`） | **ICU 重症 AKI 初始首選**：① **休克需升壓劑**；② **急性腦傷／腦水腫 `ICP↑`／急性肝衰竭 `ALF`**；③ 嚴重高低血鈉需精準控速 | 🔥 **`ICRAKI` (*NEJM* Oct 2026 提前終止)**：ICU 重症 AKI 90d 死亡率 **`CRRT 53.5%` vs `IHD 63.1%`**（`IHD` 未達非劣性！）；滲透壓與血壓最穩 | 需 24h 臥床、費用高、**洗光血磷（致呼吸肌無力！）與水溶性維生素**；每 `6h` 追 `K+/P/Mg/iCa` | • **抗凝首選局部 `Citrate` (`RICH`, `1B`)**：肝衰／高乳酸休克見 **`Total Ca / iCa > 2.5` (mmol/L)＋游離鈣狂掉＋`HAGMA` 惡化** ＝ **檸檬酸蓄積極度中毒**，立即降/停 Citrate！<br>• 抗生素**需接近正常腎功能高量／延長輸注**（禁照 IHD 減到底！） |
| **`IHD`**（間歇血液透析）<br>血流 `200–400 mL/min` × `3–4h` | **血壓穩定且需超快速清小分子**：致命高血鉀、**甲醇／乙二醇／鋰鹽／水楊酸中毒 (`EXTRIP`)**、出 ICU 後過渡 | 小分子擴散清除率最高（數小時急降 `K+` 與毒醇）；白天可自由活動復健與做檢查 | **低血壓風險高（阻礙腎灌流恢復）**、**透析不平衡症候群 (`DDS`) 腦水腫**；首洗限 `BUN` 降幅 `< 40%`、時間 `≤ 2h` | 🚨 **急性腦水腫／`ICP↑`／`ALF` 與高量升壓劑休克絕對避免**；**尿毒性心包膜炎採無肝素 (`Heparin-free`)** 透析 |
| **`SLED / PIRRT`**<br>血流 `150–200`、透析液 `100–300 mL/min` × `6–12h` | 無 `CRRT` 資源時之**邊緣休克替代方案**，或日間需反覆做影像檢查／復健之重症病患 | 血流動力耐受介於 CRRT 與 IHD 間、免昂貴置換液、夜間透析不影響白天復健 | 抗生素清除呈「雙相波動」（透析中清除快、結束後慢），需依透析時間重新給補強劑量 | 極度不穩定高量雙升壓劑休克或嚴重 `ICP↑` 仍應轉 `CRRT`；導管一律優選 **`RIJ` 禁鎖骨下** |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜腎前性 vs `ATN` vs `AIN` vs `GN` vs 腎後性之尿液指數與尿沉渣圓柱鑑別表

$$\text{FE}_{\text{Na}}(\%) = \frac{U_{\text{Na}} \times P_{\text{Cr}}}{P_{\text{Na}} \times U_{\text{Cr}}} \times 100 \qquad ; \qquad \text{FE}_{\text{Urea}}(\%) = \frac{U_{\text{Urea}} \times P_{\text{Cr}}}{P_{\text{Urea}} \times U_{\text{Cr}}} \times 100$$

| 鑑別項目 | **腎前性 (`Prerenal`)** | **腎小管壞死 (`ATN`)** | **急性間質性腎炎 (`AIN`)** | **急性腎絲球腎炎 (`GN/RPGN`)** | **腎後性阻塞 (`Postrenal`)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`BUN / SCr`** | **`> 20 : 1`** *(UGIB/類固醇假高)* | **`10–15 : 1`** *(橫紋肌 `< 10:1`)* | `10–15 : 1` | `10–20 : 1` | 早期 `> 20:1` → 晚期 `10–15:1` |
| **`UOsm` (mOsm/kg)** | **`> 500`** *(比重 `> 1.020`)* | **`< 350`** *(等張 `~1.010`)* | `< 350` | 變異（早期常 `> 500`） | 早期高 → 晚期 `< 350` |
| **`Spot UNa` (mEq/L)** | **`< 20`** *(劇吐代鹼改看 **`UCl < 20`**)* | **`> 40`** | `> 40`（初期偶 `< 20`） | **`< 20`（低灌流！）** | 早期 `< 20` → 晚期 `> 40` |
| **`FENa` / `FEUrea`** | **`FENa < 1%`** / **`FEUrea < 35%`** *(打利尿劑首選 FEUrea!)* | **`FENa > 2%`** / **`FEUrea > 50%`** | `> 1–2%`（少數早期 `< 1%`） | **`FENa < 1%`！（內專必考陷阱）** | 早期 `< 1%` → 持續 `> 2%` |
| **尿沉渣與圓柱指紋** | 乾淨或**透明管型 (`Hyaline casts`)** | **泥棕色顆粒管型 (`Muddy brown`) ＋ `RTECs`** | **無菌性膿尿 ＋ `WBC casts`** *(尿嗜伊紅球已棄用！)* | **棘狀變形 `RBC ≥ 5%` ＋ `RBC casts`** ＋蛋白尿 | 乾淨或鏡下血尿／結晶；**`Bladder scan` ＋ 腎超水腎** |

- **🔥 內專必考「`FENa < 1%` 卻是腎性／血管性／阻塞性」五大例外（口訣：顯、溶、絲、敗、塞）**：① **顯**影劑腎病；② 早期橫紋肌**溶**解／急性溶血；③ 急性腎**絲**球腎炎／血管炎／`SRC`；④ `HRS-AKI` (`FENa < 0.2%`) 與早期**敗**血症／初期 AIN；⑤ 超急性阻**塞**初期。

### 表 6B｜藥物性 AKI 四大機轉（KDIGO 2026 Fig 11）與對比劑腎病變 (`CA-AKI`) 預防表

| 損傷分類／情境 | 代表藥物與機轉 | 關鍵臨床／檢驗破綻 | 標準預防與立即處置鐵律 |
| :--- | :--- | :--- | :--- |
| **① 血流動力學（功能變＋／無結構傷）** | `ACEi / ARB`（擴出球）、`SGLT2i`（管球回饋縮入球）、`NSAID / CNI`（縮入球） | 起始 `eGFR` 緩降 `≤ 30%`（`RASi/SGLT2i`）；`NSAID/CNI` 於脫水時急降 GFR | `RASi/SGLT2i` 穩定期降 `≤ 30%` **切勿停藥**；顯影劑與擇期手術前**不常規停 `RASi`**；僅急性脫水休克啟動 **`SADMANS`** 暫停 |
| **② 直接小管壞死 (`ATN`)** | `Aminoglycosides`、`Vancomycin`（`+Pip-Tazo`）、`Cisplatin`、`Amphotericin B`、`TDF / Ifosfamide` | `AMG` 給藥 **5–10d** 非少尿低鉀鎂；`TDF/Ifosfamide` 致 **Fanconi**（正常血糖尿糖＋低磷低尿酸） | `AMG` 改 `Once-daily`；`Vanco` 追 **`AUC/MIC 400–600`** 並避併 `Pip-Tazo`；`Cisplatin` 強水化補鎂；`TDF` 換 `TAF` |
| **③ 過敏性間質 (`AIN`)** | **`PPI`**（最隱匿）、`β-lactams`、`NSAIDs`（可併 `MCD`）、`Sulfa`、`Allopurinol`、**`ICI`** | 經典三聯徵 `< 10%`；無菌膿尿＋`WBC casts`；尿嗜伊紅球不準 | 立停致病藥（`ICI-AKI` 必同步停 `PPI`）；`3–5d` 無改善於 `1–2 週` 內給 **`Prednisolone 0.8–1 mg/kg/d`** |
| **④ 管腔結晶阻塞** | `Acyclovir`（針狀）、高量 `MTX`、`Sulfadiazine`（麥束）、`Indinavir`、高量 `Vit C`（草酸） | 快滴脫水急爆少尿 AKI；偏光鏡下特徵結晶 | `Acyclovir` 慢滴 (`≥ 1h`)＋強水化；高量 `MTX` 必鹼化 **`Urine pH > 7.0`** ＋ `Leucovorin` ± `Glucarpidase` |
| **⑤ 對比劑相關 (`CA-AKI` — 區分 `IA` vs `IV`)** | **動脈內 (`IA` 心導管)** 高風險 vs **靜脈內 (`IV` CT)** 於 `eGFR ≥ 30–45` 獨立風險趨近 `0` | 打藥後 `24–48h` 升 Cr、`3–5d` 達峰、`7–10d` 恢復（對比膽固醇栓塞 `1–4 週`！）；`FENa < 1%` | • 救命 `STEMI / Stroke CTA / CTPA / Dissection` **即使 `eGFR < 30` 絕不延誤**！<br>• 高危 (`eGFR < 30`/AKI/IA)：**`0.9% NaCl` 或平衡液 `1 mL/kg/h`** 術前 `6–12h` 至術後 `6–24h`（`LVEF < 35%` 減半 `0.5`）＋最小低/等滲劑量。<br>• **三禁令**：❌ 不給 `NAC/Vit C`、❌ 不改 `NaHCO3` (`PRESERVE`)、❌ 嚴禁預防性洗腎！ |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：吃 `TMP-SMX (Baktar)`、`Dolutegravir` 或 `Abemaciclib` 後 `SCr` 由 `1.0` 升到 `1.4`，當成 AKI 直接停救命藥。**
   - `✅ 正解`：此類藥阻斷近端小管 **`OCT2 / MATE1`** 肌酸酐分泌屬 **`Pseudo-AKI`**！立即加驗 **`Serum Cystatin C`**，若完全正常即證明真實 GFR 未降，絕勿冤枉停藥。
2. **`🚨 陷阱`：在 `SCr` 每日急升的 AKI 住院病人，直接看檢驗單 `CKD-EPI eGFR 45` 開抗生素劑量。**
   - `✅ 正解`：`CKD-EPI` 僅適用穩態！`SCr` 急升期（如無尿第一天）`eGFR` 嚴重**高估**腎功能致 `Vancomycin / Cefepime` 腦病變中毒；急降期反**低估**致敗血症治療失敗。必改算 **`Kinetic eGFR (KeGFR)`** 調藥。
3. **`🚨 陷阱`：看到 `FENa < 1%` 就一律狂灌生理食鹽水，或病人已打過 `Furosemide` 還拿 `FENa 3%` 診斷 `ATN`。**
   - `✅ 正解`：`FENa < 1%` 涵蓋五大腎性／血管性陷阱（**「顯、溶、絲、敗、塞」**，如 `CRS-1` 高 CVP、急性 GN、`HRS-AKI`），盲灌食鹽水會引發肺水腫！打過利尿劑後 `FENa` 必假高，應改算 **`FEUrea < 35%`**；劇吐代鹼 `UNa` 假高應改看 **`Urine Cl < 20 mEq/L`**。
4. **`🚨 陷阱`：橫紋肌溶解症見初期低血鈣 (`Ca 6.8 mg/dL`) 就急打 IV 鈣片，或常規狂灌 `NaHCO3` 與 `Mannitol`。**
   - `✅ 正解`：無高鉀 ECG 變化或抽搐時**嚴禁補 IV 鈣**，否則鈣磷續沉積肌肉且恢復期鈣回流引發嚴重反彈高血鈣！KDIGO 2026 確立**早期大量等張晶體液維持 `UOP ≥ 200–300 mL/h`** 是唯一基石，不再常規給 `NaHCO3 / Mannitol`。
5. **`🚨 陷阱`：打顯影劑 CT 或擇期大手術前習慣一律先停 `ACEi/ARB`，且打完顯影劑開 `NAC + NaHCO3` 甚至洗腎「洗掉顯影劑」。**
   - `✅ 正解`：`STOP-OR-NOT` 與 KDIGO 2026 明確反對顯影劑與擇期手術前常規停 `RASi`（反增心衰失代償）；`PRESERVE` 證實 `NAC` 與 `NaHCO3` 無效；預防性洗腎有害無益！高危者僅需等張晶體液 `1 mL/kg/h` 水化。
6. **`🚨 陷阱`：Stage 3 AKI 無 `AEIOU` 急症就提早搶先洗腎，或洗腎導管貪方便直接插「鎖骨下靜脈」。**
   - `✅ 正解`：`STARRT-AKI` 證實搶先洗腎不降死亡率反而讓 **90 天永久洗腎依賴近乎翻倍 (`10.4% vs 6.0%`)**（延遲觀察但絕勿逾 `AKIKI-2` 上限：無尿 `> 72h` 或 `BUN > 112`）；導管首選 **`RIJ`**，鎖骨下靜脈 `30–50%` 中心狹窄會永久報廢同側手臂未來瘻管！
7. **`🚨 陷阱`：ICU 重症休克 AKI 首選做 `IHD`，或做 `CRRT` 時把抗生素減到一般洗腎低劑量、且開 `35–40 mL/kg/h` 超高劑量。**
   - `✅ 正解`：**`ICRAKI` (*NEJM* Oct 2026)** 證實 ICU 重症 AKI 首選 `IHD` 90d 死亡率顯著高於 `CRRT` (`63.1% vs 53.5%`)！`CRRT` 標準送達劑量為 **`20–25 mL/kg/h`**，超高劑量只會洗光血磷與救命抗生素；`CRRT` 期間 β-lactam 抗生素需近正常腎功能高量！
8. **`🚨 陷阱`：肝衰竭或高乳酸休克用 `CRRT Citrate` 抗凝時，看到 `Total Ca` 正常偏高就停掉靜脈補鈣。**
   - `✅ 正解`：未代謝 Citrate 螯合游離鈣會推高總鈣形成假象！見 **`Total Ca / Ionized Ca (mmol/L) > 2.5`** ＋ `iCa` 持續掉 ＋ `HAGMA` 惡化 ＝ **檸檬酸蓄積極度中毒**，須立即降/停 Citrate 並維持靜脈補鈣！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`ICRAKI`** (2026, *NEJM*) | 需 RRT 之 ICU 重症 AKI 成人 | 初始 `IHD` vs 初始 `CRRT` | 提前終止！90d 死亡率 **`IHD 63.1% vs CRRT 53.5%`**（未達非劣性） | 確立 ICU 重症 AKI（尤休克/腦腫/ALF）初始首選 **`CRRT`** |
| **`BICARICU-2`** (2025, *JAMA*) | Stage 2–3 AKI 併 `pH ≤ 7.20` (`n=640`) | `4.2% IV NaHCO3`（目標 `pH ≥ 7.30`）vs 無鹼劑 | 90d 死亡無差 (`62.1% vs 61.7%`)，但 **RRT 需求大降 `15.5%` (`35% vs 50%`)** | 重度酸血症無肺水腫時，先打 `NaHCO3` 取代直上洗腎 (`2C`) |
| **`PROTECTION`** (2024, *NEJM*) | 體外循環心臟手術成人 (`n=3,511`) | 圍術期 `IV 平衡胺基酸 ≤ 3d` vs 安慰劑 | 總 AKI **`26.9% vs 31.7%` (`RR 0.85`)**；Stage 3 AKI **`1.6% vs 3.0%`** | KDIGO 2026 `2A` 推薦心臟手術圍術期靜脈胺基酸護腎 |
| **`STOP-OR-NOT`** (2024, *JAMA*) | 擇期重大非心臟手術服 RASi 者 (`n=2,222`) | 續用 `ACEi/ARB` vs 術前 `48h` 停用 | 28d 死亡/併發症與術後 AKI 均無差異（**`22% vs 22%`**） | 推翻舊習！擇期手術與顯影劑前**不常規停 `RASi`** |
| **`STARRT-AKI`** (2020, *NEJM*) | 無 AEIOU 急症 Stage 2–3 AKI (`n=3,019`) | 加速啟動 (`< 12h`) vs 標準延遲策略 | 90d 死亡無差 (`43.9% vs 43.7%`)；加速組 **90d 依賴洗腎 `10.4% vs 6.0%`** | 確立無急症採延遲觀察 (`1C`)，近 **40%** 自癒免洗腎 |
| **`AKIKI-2`** (2021, *Lancet*) | 無尿 `> 72h` 或 `BUN 112–140` 之 AKI | 正常延遲 vs 過度延遲（拖至急症/BUN >140） | 過度延遲組 60d 死亡率顯著飆升 (**`HR 1.65`**) | 劃定延遲洗腎安全天花板：**無尿 `> 72h` 或 `BUN > 112` 必洗** |
| **`PRESERVE`** (2018, *NEJM*) | 血管攝影高危 CKD 患者 (`n=5,177`) | `IV NaHCO3` vs `0.9% NaCl`；口服 `NAC` vs 安慰劑 | 90d 死亡/洗腎/腎惡化與 CA-AKI **完全無差異** | 正式淘汰顯影劑預防用 `NAC` 與 `NaHCO3`，回歸等張水化 |
| **`SMART / SALT-ED`** (2018, *NEJM*) | ICU (`n=15,802`) 與急診非重症成人 | 平衡晶體液 (`LR/Plasma-Lyte`) vs `0.9% NaCl` | 顯著降低 **`MAKE30` (`14.3% vs 15.4%`, `OR 0.90`)** | 確立無 TBI 時復甦輸液首選平衡晶體液 (`1B`) |
| **`CONFIRM`** (2021, *NEJM*) | 肝硬化 `HRS-AKI` 患者 (`n=300`) | `Terlipressin + Albumin` vs `Albumin` | HRS 逆轉 **`32% vs 17%`**，但**急性呼吸衰竭 `14% vs 5%`** | 確立 Terlipressin 療效，同時立下 `ACLF Gr3 / SpO2 < 90%` 黑框禁忌 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【AKI-KDIGO 2026新定義】KDIGO 2026 草案新增哪兩項正式診斷／分期工具（C 軸與 B 軸）？成人若無門診舊肌酸酐，四階層 Baseline SCr 選擇順序為何？ :: A: C 軸正式納入「7 天內 Serum Cystatin C 上升 ≥1.5 倍」；新增第三軸「B 軸（結構損傷生物標記如 TIMP-2·IGFBP7、NGAL、KIM-1，使 C0U0B1 亞臨床 AKI 可提早介入）」。Baseline SCr 四階層：① 住院前 365 天內門診穩定值 → ② 入院當下值（無既有急性腎傷時）→ ③ 住院恢復期最低值 → ④ 最後手段假設 eGFR = 75 反推。
- Q: 【AKI-Pseudo-AKI與調藥】病人吃 `TMP-SMX (Baktar)`、`Dolutegravir` 或乳癌 `Abemaciclib` 後 `SCr` 從 1.0 升至 1.4，如何證明是假性 AKI？若病人正處於真性 AKI 肌酸酐每日急升期，為何不能直接看檢驗單上的 CKD-EPI eGFR 調抗生素劑量？ :: A: 加驗「Serum Cystatin C」（不受腎小管 OCT2/MATE1 肌酸酐分泌抑制影響，結果會完全正常）！在 SCr 每日急速上升之非穩態期，傳統 CKD-EPI 公式會嚴重「高估」真實 GFR 導致藥物中毒，KDIGO 2026 (2B) 建議改算 Kinetic eGFR (KeGFR) 動態調藥！
- Q: 【AKI-小麻必考低FENa陷阱】臨床上出現 `FENa < 1%` 除了腎前性脫水外，務必警覺哪「五大類腎性／血管性／阻塞性」例外？若病人剛打過 Furosemide 該改看哪個指標？ :: A: 口訣「顯、溶、絲、敗、塞」：① 顯影劑腎病變、② 早期橫紋肌溶解／急性溶血色素腎病、③ 急性腎絲球腎炎／血管炎／硬皮症腎危象、④ 肝腎症候群 (HRS-AKI) 與早期敗血症、⑤ 超急性尿路阻塞初期！打過利尿劑時 FENa 會假性升高，須改算 FEUrea（<35% 支持腎前性）；若劇吐代謝鹼致 UNa 假高則改看 Urine Cl < 20 mEq/L！
- Q: 【AKI-小麻鑑別秒殺】寫出這四個病例的頭號診斷：① 尿試紙潛血 `3+` 但顯微鏡 `0–2 RBC/HPF` 且 `BUN/Cr < 10`；② 尿試紙蛋白 `(−)` 但單次尿總蛋白 `UPCR 4.5 g/g`；③ 心導管後「第 3 週」AKI＋藍趾＋網狀青斑＋低 C3/C4＋嗜伊紅球高；④ 心房顫動突發單側腰痛＋血清 `LDH` 單獨飆破 3,000？ :: A: ① 橫紋肌溶解症（肌紅蛋白尿＋肌肉釋放大量 Cr；基石為大量等張水化維持尿量 ≥200 mL/h，無高鉀心律不整禁補鈣！）；② 多發性骨髓瘤輕鏈管型腎病（試紙只測白蛋白，Protein Gap！）；③ 膽固醇結晶栓塞症候群（禁抗凝，給 Statin 支持）；④ 急性腎動脈血栓梗塞！
- Q: 【AKI-2026圍術期與RASi翻轉】KDIGO 2026 對「打顯影劑與擇期重大手術前是否常規停 ACEi/ARB (`STOP-OR-NOT`)」及「心臟手術護腎新介入 (`PROTECTION` NEJM 2024)」有何最新建議？ :: A: 顯影劑檢查前、擇期心臟與重大非心臟手術前均「不建議常規停用 RASi」（停藥不減 AKI 反增心衰失代償；僅急性脫水休克時依 Sick Day Rules 暫停 SADMANS）！心臟體外循環手術建議採用生物標記導引多元護腎包 (1B) 與圍術期「靜脈胺基酸輸注 (IV Amino Acids, 2A — PROTECTION 試驗降 AKI 與重度 AKI)」！
- Q: 【AKI-酸血症與洗腎時機】中重度 AKI 合併嚴重代謝性酸血症 (`pH ≤ 7.20`) 打靜脈 `NaHCO3` 有何效益 (`BICARICU-2` JAMA 2025)？無 AEIOU 急症之 Stage 3 AKI 洗腎窗口 (`STARRT-AKI` vs `AKIKI-2`) 為何？ :: A: BICARICU-2 證實靜脈 NaHCO3 雖不改 90 天總死亡率，但顯著降低 RRT 洗腎需求達 15.5% (35% vs 50%)，故無嚴重肺水腫時優先給鹼劑而非直上洗腎 (KDIGO 2026 2C)！無 AEIOU 急症採延遲觀察（近 40% 免洗自癒），但若持續無尿 >72 小時或 BUN >112 mg/dL (AKIKI-2) 則必須啟動 RRT！
- Q: 【AKI-2026 ICRAKI與CRRT檸檬酸】2026 年 10 月 *NEJM* `ICRAKI` 試驗如何改寫 ICU 重症 AKI 洗腎模式選擇？`CRRT` 標準劑量、首選導管位置與「局部檸檬酸抗凝 (`Citrate`) 蓄積極度中毒」的黃金比值為何？ :: A: ICRAKI 因間歇洗腎 (IHD) 組死亡率顯著高於 CRRT (90d 死亡 63.1% vs 53.5%) 提前終止，確立 ICU 重症 AKI（尤休克、腦水腫、急性肝衰竭）優先選 CRRT！CRRT 標準送達劑量為 20–25 mL/kg/h（反對 >35 高劑量洗光磷與抗生素）；導管首選「右內頸靜脈 RIJ」（嚴禁鎖骨下靜脈毀未來瘻管！）；肝衰竭或高乳酸休克用 Citrate 若出現「Total Ca / Ionized Ca (mmol/L) 比值 > 2.5 ＋ 游離鈣狂掉 ＋ HAGMA 惡化」即確診檸檬酸蓄積極度中毒！

---
**關聯筆記**：[[CKD_Management_KDIGO2024]] ｜ [[Glomerulonephritis_RTA]] ｜ [[Hyponatremia]] ｜ [[Hypernatremia_DI]] ｜ [[Cirrhosis_Complications]] ｜ [[Heart_Failure_HFrEF]] ｜ [[Oncologic_Emergencies]] ｜ [[_Nephro_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
