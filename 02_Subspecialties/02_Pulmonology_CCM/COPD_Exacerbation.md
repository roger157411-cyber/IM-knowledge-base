---
type: disease
subspecialty: Chest
aliases:
  - 慢性阻塞性肺病
  - COPD
  - AECOPD
  - GOLD 2026
  - Dupilumab
  - Mepolizumab
  - Ensifentrine
  - BLVR
  - Auto-PEEP
tags:
  - board/high-yield
  - on-call
  - Chest
  - ICU
  - senior-im
  - gold-standard
guideline_version: "GOLD 2026 Report (Group E >= 1 Exacerbation, Rome Proposal, Dupilumab/Mepolizumab/Ensifentrine, Vaccines)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：GOLD 2026 ABE 吸入劑 (LAMA / LABA / 三聯 ICS 嗜伊紅 ≥300) 與進階新藥 (Dupilumab / Mepolizumab / Ensifentrine / Roflumilast / Azithromycin) 五大維度比較表"
  - "表 5B：COPD 急性惡化 (AECOPD) 抗生素指徵、短程類固醇 (5 天) 與 NIV (BiPAP) 啟動／絕對禁忌門檻比較表"
  - "表 6A：肺氣腫 (Pink Puffer) vs 慢性支氣管炎 (Blue Bloater) vs 氣喘 vs CPFE 病生理／影像／PFT 鑑別表"
  - "表 6B：吸入裝置 PIFR 匹配與肺減容術 (BLVR 單向瓣膜 vs 外科 LVRS) 決策比較表"
---

# 慢性阻塞性肺病與急性惡化全解析 (COPD / AECOPD — GOLD 2026) `⭐ 小麻風格 v2`

> **一頁總綱**：**GOLD 2026 做出近年最重要門檻調整——`Group E` 由「≥ 2 次中度惡化」大幅下修為「過去 1 年只要 `≥ 1 次` 中度或重度惡化即歸 `Group E`！」** 邁向「零惡化／疾病穩定 (`Disease Stability`)」目標，並正式納入 **Rome Proposal 客觀惡化分級**、雙生物製劑 (**`Dupilumab` ＋ `Mepolizumab`**)、霧化 PDE3/4i (**`Ensifentrine`**)、**吸藥器 `PIFR < 60 L/min` 盲點**、**支氣管鏡肺減容 (`BLVR`)** 與 **成人六大必打疫苗**。急性惡化核心四鐵律：**控氧 `SpO2 88–92%`**、**`Prednisolone 40 mg × 5 天` (`REDUCE`)**、**`pH ≤ 7.35 + PaCO2 ≥ 45` 立即上 `BiPAP`（`1–2h` 追 ABG）**、必排 **PE / ADHF / ACS** 偽裝者！

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 肺功能確診切點、`Pre-COPD / PRISm` 與 GOLD 1–4 分級
- **確診必要條件**：吸入支氣管擴張劑後 (`Post-bronchodilator`) **`FEV1 / FVC < 0.70`**（固定性或僅部分可逆之氣流受限）。
  - ⚠️ **假陽性／假陰性干擾因子**：**邊界值 (`0.65–0.70`)** 建議擇日重測防過度診斷；高齡 (`> 70 歲`) 用固定比值 `0.70` 較 `LLN` 易高估輕度阻塞，年輕人 (`< 45 歲`) 則易低估；急性惡化期間肺功能會暫時假性惡化，應於**穩定後 `≥ 4 週`** 確診！
- **`Pre-COPD` 與 `PRISm`**：**`PRISm`** (`FEV1/FVC ≥ 0.70` 但 `FEV1 < 80%`) 與 **`Pre-COPD`**（有 CT 肺氣腫／低 DLCO／慢性咳痰但比值仍 `≥ 0.70`）均具高度進展為 COPD 與心血管死亡風險。
- **氣流阻塞嚴重度 (`Post-BD FEV1 % predicted`)**：`GOLD 1 (≥ 80%)` · `GOLD 2 (50–79%)` · `GOLD 3 (30–49%)` · `GOLD 4 (< 30%)`。
- **`BODE` 預後指數（預測 4 年死亡率遠勝單看 `FEV1`！）**：**B**MI (`≤ 21` 計 1 分) ＋ **O**bstruction (`FEV1 %`) ＋ **D**yspnea (`mMRC`) ＋ **E**xercise (`6MWD`)。

### 1.2 GOLD 2026 ABE 分組重大更新 ＆ 疾病穩定度 (`Disease Stability`)
| GOLD 2026 分組 | **惡化史切點（過去 12 個月 — 🔥 2026 新制！）** | 症狀分數 (`mMRC` / `CAT`) | 初始首選處方 |
| :--- | :--- | :--- | :--- |
| **`Group A`** | **`0 次`** 中／重度惡化 | `mMRC 0–1` 且 `CAT < 10` | 任一長效支氣管擴張劑（優先 `LAMA` 或 `LABA`） |
| **`Group B`** | **`0 次`** 中／重度惡化 | `mMRC ≥ 2` 或 `CAT ≥ 10` | **`LABA + LAMA`** 雙聯擴張劑 |
| **`Group E`** | **🔥 `≥ 1 次` 中度或重度惡化！**<br>*(舊版需 ≥ 2 次中度或 ≥ 1 次住院；2026 單次中度惡化即列高危！)* | 不論症狀分數 | **`LABA + LAMA`**；若血中嗜伊紅球 **`BEC ≥ 300 cells/µL`** → 直接上 **`LABA + LAMA + ICS` 三合一**！（**不再推薦單純 `LABA + ICS`！**） |

- **ICS 退場 (`De-escalation`) 紅線**：若反覆肺炎或無適應症且 **`BEC < 100 cells/µL`** 可安全撤除 ICS 轉回 `LABA + LAMA`；🚨 **但若 `BEC ≥ 300 cells/µL`，GOLD 2026 明確反對撤除 ICS（停藥後惡化率顯著反彈！）**。

<figure class="diagram-card">
<svg viewBox="0 0 900 245" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GOLD 2026 COPD ABE 分組與生物標記升級圖解">
  <rect x="0" y="0" width="900" height="245" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 GOLD 2026 COPD 新版 ABE 初始決策 ＆ 持續惡化生物標記升級路徑圖解</text>
  <!-- Left: Group A / B / E boxes -->
  <g transform="translate(16,38)">
    <rect width="384" height="84" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="2"/>
    <text x="12" y="21" font-size="12.5" font-weight="800" fill="var(--error, #dc2626)">🔥 Group E（過去 1 年 ≥ 1 次中度或重度惡化！）</text>
    <text x="12" y="44" font-size="11.5" fill="var(--foreground, #0f172a)">首選 LABA + LAMA ｜ 若 BEC ≥ 300/µL 直上三合一！</text>
    <text x="12" y="66" font-size="10.5" fill="var(--muted-foreground, #64748b)">（舊版需 ≥2 次中度才入 E；2026 單次惡化即列高危！）</text>
    <rect x="0" y="96" width="186" height="96" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--success, #16a34a)"/>
    <text x="10" y="116" font-size="12" font-weight="700" fill="var(--success, #16a34a)">Group A（0 次惡化）</text>
    <text x="10" y="138" font-size="11" fill="var(--foreground, #0f172a)">mMRC 0–1 且 CAT &lt;10</text>
    <text x="10" y="160" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">➔ 單方支氣管擴張劑</text>
    <rect x="198" y="96" width="186" height="96" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)"/>
    <text x="208" y="116" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">Group B（0 次惡化）</text>
    <text x="208" y="138" font-size="11" fill="var(--foreground, #0f172a)">mMRC ≥2 或 CAT ≥10</text>
    <text x="208" y="160" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">➔ LABA + LAMA 雙擴張</text>
  </g>
  <text x="412" y="128" font-size="22" font-weight="800" fill="var(--primary, #2563eb)">➔</text>
  <!-- Right: Escalation on Triple Therapy -->
  <g transform="translate(442,38)">
    <rect width="442" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="22" font-size="12.5" font-weight="700" fill="var(--primary, #2563eb)">已用 LABA+LAMA+ICS 三合一仍惡化／喘之精準升級 (GOLD 2026)</text>
    <text x="12" y="50" font-size="11.5" fill="var(--foreground, #0f172a)">• T2 高嗜伊紅球表型 (BEC ≥300，Mepolizumab &gt;150 亦有效)：</text>
    <text x="24" y="72" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">① Dupilumab (Anti-IL-4Rα, BOREAS/NOTUS) 或 ② Mepolizumab (Anti-IL-5, MATINEE)</text>
    <text x="12" y="98" font-size="11.5" fill="var(--foreground, #0f172a)">• 非 T2 / 低 BEC 持續惡化：</text>
    <text x="24" y="120" font-size="11" fill="var(--foreground, #0f172a)">- FEV1 &lt;50% + 慢性支氣管炎：Roflumilast (口服 PDE4i)</text>
    <text x="24" y="140" font-size="11" fill="var(--foreground, #0f172a)">- 已戒菸者：Azithromycin（必先查 QTc + 痰排 NTM + 聽力！）</text>
    <text x="12" y="168" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">• 持續呼吸困難輔助：霧化雙重 PDE3/4i Ensifentrine (ENHANCE) / 肺減容 BLVR</text>
  </g>
</svg>
</figure>

---

## §2. 病因、誘因與病生理分型

- **核心病因**：吸菸（佔開發國家 `> 70%`，小葉中央型上葉肺氣腫）、生質燃料煙霧／PM2.5／職業粉塵、早產兒肺發育不良、既往肺結核 (`TB-associated COPD`)、遺傳性 **`α1-Antitrypsin Deficiency (AATD)`**（下肺葉全小葉型肺氣腫＋年輕肝硬化 → **GOLD 建議所有 COPD 一生至少驗一次血清 α1-AT！**）。
- **AECOPD 急性惡化誘因**：① 呼吸道感染（佔 `70–80%`：病毒、*H. influenzae*、*S. pneumoniae*、*M. catarrhalis*；重度 `FEV1 < 50%` 或支擴注意 ***P. aeruginosa***）；② 空氣污染／氣溫驟降；③ 用藥中斷或 **`PIFR < 60 L/min`** 吸不動乾粉吸入劑 (`DPI`)。
- **🚨 每次「AECOPD」必排五大致命偽裝者（且 GOLD 2026 強調 AECOPD 後 `30–90 天` 心梗、心衰與中風風險暴增！）**：
  1. **急性肺栓塞 (`PE`)**：無膿痰感染徵象卻突發極喘／嚴重低血氧者，**高達 `10–25%` 合併 PE！**
  2. **急性失代償心衰竭 (`ADHF`)**：追 `NT-proBNP` 與床邊 TTE/POCUS B-lines。
  3. **肺炎 (`CAP`)** · **次發性氣胸 (`SSP`)** · **急性冠心症 (`ACS`) / 快 AF**。
- **兩大核心病生理機制**：
  1. **動態過度充氣 (`Dynamic Hyperinflation / Auto-PEEP`)**：小氣道失去彈性回縮而在吐氣提早塌陷 → 呼吸加快時氣來不及吐完即開始下一口 → 肺內正壓累積 (`Auto-PEEP = Total PEEP − Set PEEP`) 壓平橫膈致**無效觸發 (`Ineffective triggering`)** 與靜脈回流受阻休克！
  2. **高濃度氧氣加重高碳酸血症雙機轉**：① **解除缺氧性肺血管收縮 (`HPV`)** 使血流灌入通氣極差之肺泡 → **V/Q mismatch 與死腔劇增（最主要機制！）**；② **`Haldane Effect`**（氧合血紅素攜帶 CO2 親和力下降，將 CO2 釋放回血漿）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min — AECOPD 分流）
1. **GOLD 2026 `Rome Proposal` 客觀五項嚴重度評估**：喘 `VAS (≥ 5)`、`RR (≥ 24)`、`HR (≥ 95)`、靜息 `SpO2 (< 92% 或降 ≥ 3%)`、`CRP (≥ 10 mg/L)`：
   - **Mild**：以上皆未達標 → 加短效擴張劑門診處理。
   - **Moderate**：符合 **`≥ 3/5 項`** → 短效擴張劑 ＋ **`Prednisolone 40 mg × 5d`** ± 抗生素。
   - **Severe**：合併**高碳酸呼吸酸中毒 (`PaCO2 > 45` 且 `pH < 7.35`)** → 立即住院＋早期 **`BiPAP (NIV)`**！
2. **立即精準控氧（`SpO2 88–92%`）＋ 12-lead ECG（必排 ACS / AF w/ RVR）**。

### Step 2｜核心實驗室與一線影像（1–24 h）
1. **ABG（中重度惡化必抽！上 NIV 後 `1–2 小時` 必複驗！）**：精判急性 (`pH < 7.35`) vs 慢性代償 (`HCO3-` 升高、`pH 7.36–7.40`) 高碳酸血症。
2. **必抽血檢**：CBC（看**血中嗜伊紅球 `BEC`** 指引出院後 ICS 與生物製劑！）、BMP（查低鉀／高碳酸代償 HCO3-）、`CRP`、`NT-proBNP`、`hs-cTn`（排心衰與 MI）。
3. **CXR**：排除肺炎、氣胸、肺水腫；僅在膿痰、住院重症、`FEV1 < 50%` 或近 3 月用過抗生素者留痰培養（查 *P. aeruginosa*）。

### Step 3｜穩定門診進階評估與表型定型（> 24 h / 出院後 — 🚨 嚴守順序紅線！）
1. **Step 3a 穩定肺功能＋結構表型**：惡化穩定 `≥ 4 週` 測 `Post-BD Spirometry + DLCO + TLC/RV`；**一生必驗一次血清 `α1-Antitrypsin`**（尤 `< 45 歲`、少菸、下葉肺氣腫）。
2. **Step 3b 吸藥前必查 `PIFR` 與技巧**：高齡、衰弱、剛出院或重度肺氣腫必確認吸氣力是否 **`PIFR ≥ 60 L/min`**，否則 **`DPI` 完全無效**，改 `SMI / pMDI+Spacer / Nebulizer`！
3. **Step 3c 進階介入前順序紅線**：
   - 開長期 **`Azithromycin`** 前**必先完成三篩檢**：**`ECG QTc` ＋ 留痰分枝桿菌培養排除 `NTM` ＋ 基準聽力**！
   - 擬行 **`BLVR` 支氣管鏡肺減容**前：**必先做高解析 CT / `Chartis` 確認「葉間裂完整、無側支通氣 (`CV−`)」**，否則裝瓣膜 100% 無效！
   - 合併不成比例肺高壓（心超重度 PH 或 RHC `PVR > 5 WU`）→ 必轉介 PH 中心排除 Group 1 PAH / CTEPH / HFpEF（**絕不可常規開口服 PAH 擴張劑！**）。

---

## §4. 風險分層與處置決策樹

### 4.1 AECOPD 急診／病房黃金處置時鐘與插管 Auto-PEEP 調機鐵律
> [!on-call] AECOPD 急救與 BiPAP (`1–2 h`) 再評估協議
> 1. **精準控氧**：使用 `Venturi mask` (`24–28%`) 或低流量鼻管，嚴守 **`SpO2 88–92%`**（`Austin BMJ 2010` 降死亡率 **`58%`**！）。
> 2. **短效支氣管擴張劑**：`Salbutamol 2.5 mg` ＋ `Ipratropium 0.5 mg` 霧化 `q20min × 3` → `q4–6h`。
> 3. **系統性類固醇（`REDUCE` 5 天定案！）**：**`Prednisolone 40 mg PO QD × 5 天`**（免漸減！口服與靜脈等效，無法吞嚥或休克改 `IV Methylprednisolone 40 mg QD`）。
> 4. **抗生素（療程 `5 天`）**：符合 Anthonisen 三主症（喘增、痰量增、**膿痰**）全部，或**具二項且其中必含膿痰**，或**需 NIV / 插管通氣支持**（一律給抗生素！）。
> 5. **早期 `BiPAP (NIV)` 與 `1–2 h` 複驗紅線**：
>    - 適應症：**`pH ≤ 7.35` 且 `PaCO2 ≥ 45`**、嚴重呼吸功／輔助肌疲乏。
>    - 起始設定：**`IPAP 12–14 cmH2O`**（漸調至 `16–20` 達 `VT 6–8 mL/kg`）、**`EPAP 4–6 cmH2O`**（克服 Auto-PEEP 並防 CO2 再吸入）、`PS ≥ 8 cmH2O`。
>    - 🚨 **上機 `1–2 小時` 複驗 ABG**：若 **`pH` 不升反降 (`< 7.25`)、`PaCO2` 續升、意識昏迷惡化、或 `HACOR Score > 5`** → **立即氣管插管，切忌拖延！**
> 6. **插管後解除 `Auto-PEEP` 四鐵律**：① 降 **`RR 10–14/min`**（最有效！）；② 縮短 `Ti`／高流速 `60–80 L/min` 創 **`I:E ≥ 1:3–1:4`**；③ 自主觸發困難時設外加 **`PEEP = Auto-PEEP × 75–85%`**；④ 容許性高碳酸（守 `pH > 7.25`，勿硬壓 `PaCO2` 回 40！）。

### 4.2 慢性期明確「降低死亡率」五大實證介入 ＋ GOLD 2026 六大疫苗
- **明確降死亡率五支柱**：① **戒菸**（最強減緩 `FEV1` 衰退！）；② **長程氧氣 `LTOT ≥ 15 h/d`**（靜息室氣 **`PaO2 ≤ 55` 或 `SpO2 ≤ 88%`**；或 `PaO2 56–59` 併肺高壓／肺心症／`Hct > 55%` — `NOTT / MRC`；⚠️ 中度低血氧 `SpO2 89–93%` 不建議常規 LTOT [`LOTT`]！）；③ **單一裝置三合一吸入劑** (`IMPACT / ETHOS`)；④ 特定上葉非均質肺氣腫 **`LVRS`** (`NETT`)；⑤ **惡化出院 `4 週` 內肺復原** ＋ **慢性重度高碳酸血症 (`PaCO2 ≥ 52 mmHg`) 居家高強度 `NIV`**（降 1 年死亡率 `12% vs 33%` — `Köhnlein`!）。
- **GOLD 2026 成人必打六大疫苗**：① **流感疫苗（每年）**；② **COVID-19**；③ **肺炎鏈球菌（`PCV20` / `PCV21` 或 `PCV15 + PPSV23`）**；④ **`RSV` 疫苗（`≥ 60 歲` 或高危）**；⑤ **帶狀疱疹重組疫苗 (`RZV`, `≥ 50 歲`)**；⑥ **百日咳 `Tdap`**（青少年未補打者）。

---

## §5. 核心用藥與介入比較表

### 表 5A｜GOLD 2026 吸入劑 (`LAMA / LABA / 三合一 ICS`) 與進階標靶／新藥五大維度比較表

| 藥名／類別與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測 (Cons & Monitoring) | 絕對／相對禁忌與器官調量紅線 (Contraindications & Cut-offs) |
| :--- | :--- | :--- | :--- | :--- |
| **`LABA + LAMA` 雙聯吸入劑**<br>例：`Umeclidinium/Vilanterol 62.5/25 QD` 或 `Tiotropium/Olodaterol 5/5 QD (SMI)` | **Group B** 與 **Group E（`BEC < 300`）** 初始一線首選骨幹！ | **`FLAME` (*NEJM* 2016)**：較 `LABA+ICS` 降惡化 **`11%`** 且肺炎少 **`35%`**；顯著改善 `FEV1` 與喘 (`mMRC/CAT`) | 口乾、尿滯留（攝護腺肥大注意）、輕微心悸手抖；**必查 `PIFR ≥ 60` 決定選 DPI 還是 SMI (`Respimat`)** | • 窄角青光眼避免噴入眼；重度 `BPH` 監測排尿<br>• `CrCl < 50` 監測 `LAMA` 抗膽鹼效應 |
| **單一裝置三合一 (`LABA + LAMA + ICS`)**<br>例：`FF/UMEC/VI (Trelegy)` QD 或 `BUD/GLY/FORM (Breztri)` BID | • **Group E 初始即用**：若 **`BEC ≥ 300 /µL`**<br>• **升級用**：雙擴張劑仍惡化且 **`BEC ≥ 100 /µL`** | **`IMPACT` / `ETHOS` (*NEJM* 2018/2020)**：降中重度惡化 **`24–25%`**，且皆見**全因死亡率顯著下降 (`HR 0.51–0.72`)**！ | **肺炎風險上升 (`~1.5×`)**、口腔念珠菌（必漱口！）、聲音沙啞、輕度骨密度降 | • **🚨 `BEC < 100 /µL` 或反覆細菌肺炎／既往分枝桿菌 (`NTM/TB`) 感染強烈反對加 ICS！**<br>• 🚨 **`BEC ≥ 300` 反對貿然停掉 ICS！** |
| **`Dupilumab` (Dupixent)**<br>Anti-IL-4Rα<br>**`300 mg SC q2w`** | **已用三合一仍惡化 ＋ 慢性支氣管炎 ＋ `BEC ≥ 300 /µL`**（GOLD 2025–2026 首款獲批 COPD 生物製劑！） | **`BOREAS` / `NOTUS` (*NEJM* 2023/2024)**：中重度惡化大降 **`30–34%` (`RR 0.66–0.70`)**、`FEV1` 大增 **`+82–83 mL`**、改善 `SGRQ` | 注射反應、結膜炎、暫時性血中嗜伊紅球上升（`1–3 月` 追 CBC） | • 基準 **`BEC > 1,500 /µL`** 必先排除 EGPA / 寄生蟲並慎用<br>• 腎／肝衰免調量 |
| **`Mepolizumab` (Nucala)**<br>Anti-IL-5<br>**`100 mg SC q4w`** | **🔥 GOLD 2026 正式新增第二款 COPD 生物製劑！** 三合一仍惡化且 **`BEC ≥ 300 /µL`**（研究顯示 `> 150` 亦有獲益，**不限是否具慢性支氣管炎！**） | **`MATINEE` (*NEJM* 2025)**：顯著降低中重度年化惡化率 **`21%` (`RR 0.79`, `p = 0.01`)**，涵蓋肺氣腫與慢支全表型 | 頭痛、背痛、帶狀疱疹風險略增（建議先打 `RZV`） | • 啟用前排除寄生蟲感染<br>• 腎／肝衰免調量 |
| **`Ensifentrine` (Ohtuvayre)**<br>霧化雙重 `PDE3 / PDE4` 抑制劑<br>**`3 mg` 霧化吸入 `BID`** | **GOLD 2026 新增輔助療法**：用於已用標準吸入劑但仍**持續呼吸困難 (`Dyspnea`)** 之病人 | **`ENHANCE-1/2` (*AJRCCM* 2024)**：兼備支氣管擴張 (`PDE3`) 與局部抗發炎 (`PDE4`)，顯著增 `FEV1` (`+87–94 mL`) 並降惡化 **`~36–43%`**，**無口服 PDE4i 胃腸失重副作用！** | 背痛、高血壓、輕微腹瀉；需每日兩次霧化器操作較耗時 | • **不可取代**急性發作急救 `SABA`；重度肝功能不全 (`Child C`) 慎用 |
| **`Roflumilast` (Daxas)**<br>口服選擇性 `PDE4` 抑制劑<br>`250 mcg QD × 4w` → **`500 mcg PO QD`** | 非 T2 三合一仍惡化：**`FEV1 < 50%` ＋ 慢性支氣管炎** ＋ 曾因惡化住院 | 降低中重度惡化 **`~15–20%`**（於低 BEC 或無法用生物製劑之慢支表型有效） | **嚴重腹瀉、噁心、體重減輕 (`BMI < 20` 慎！)、失眠／憂鬱／自殺意念**（停藥率高！） | • **絕對禁忌**：中重度肝衰 (**`Child-Pugh B / C`**)<br>• 相對禁忌：低體重 (`BMI < 20`)、嚴重憂鬱病史；禁併強 CYP 誘導劑 (`Rifampin`) |
| **長期預防性 `Azithromycin`**<br>`250 mg PO QD` 或 `500 mg PO TIW`（療程 `1 年` 後重評） | 三合一仍頻繁惡化之**已戒菸者 (`Former smokers`)**（目前仍在抽菸者效果差！） | **`MACRO` (*NEJM* 2011)**：降低惡化率 **`27%` (`HR 0.73`, `NNT ≈ 3–4`)**，兼抗發炎與免疫調節 | **聽力下降 (`25% vs 20%`)**、`QTc` 延長 (`TdP`)、腹瀉、抗藥性菌株篩選 | • **🚨 開藥前三大強制紅線**：① `ECG` 確認 **`QTc < 450–470 ms`**；② **痰液分枝桿菌培養排除 `NTM`**（防製造抗 Macrolide MAC！）；③ 評估基準聽力！ |

### 表 5B｜AECOPD 急性期核心治療（抗生素、短程類固醇與 `NIV` 啟動／禁忌）比較表

| 治療項目與精確劑量／參數 | 明確啟動指徵 (Indications) | 核心優勢與實證終點 | 監測時間點與不良反應 | 絕對禁忌與調整紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **短程系統性類固醇**<br>**`Prednisolone 40 mg PO QD × 5 天`**<br>（無法口服改 `IV Methylprednisolone 40 mg QD`） | 所有 **Moderate / Severe AECOPD**（急診／住院全給） | **`REDUCE` (*JAMA* 2013)**：**`5 天` 與 `14 天` 復發率完全非劣效 (`37.2% vs 38.4%`)**，大幅減少累積類固醇與高血糖；縮短住院、加速 `FEV1` 恢復 | 監測指尖血糖（`BG > 180` 控制）、失眠、體液滯留；**5 天療程免漸減 (`No taper`)** | • **勿常規給超高劑量 (`> 60–80 mg/d`) 或長療程 (`> 7 天`)**（徒增高血糖、肌無力與續發感染，無額外獲益！） |
| **急性惡化經驗性抗生素（療程 `5 天`）**<br>• 門診輕中度：`Amox-clav 875/125 BID` 或 `Doxycycline` 或 `Azithromycin`<br>• 住院無綠膿風險：`Ceftriaxone` / `Amp-Sulb`<br>• **有 *P. aeruginosa* 風險**：`Levofloxacin 750` / `Cefepime` / `Pip-tazo` | 符合任一：① Anthonisen **三主症全中**（喘↑、痰量↑、**膿痰**）；② **二主症且含膿痰**；③ **需 NIV 或侵襲性機械通氣**（不論痰色！） | 降低住院死亡率 **`~77%`** 與治療失敗率 **`~53%`**（於重症／膿痰組最顯著） | *P. aeruginosa* 四風險：近 3 月住院／用抗生素、`FEV1 < 30–50%`、曾分離綠膿、合併支擴；依痰培養 `48h` 降階 | • 無膿痰且無需通氣之輕度惡化**免常規給抗生素**（`CRP < 20` 或 `PCT < 0.25` 輔助停藥）<br>• 台灣開 `FQ` 前必排 `TB`！ |
| **非侵入性正壓通氣 (`BiPAP / NIV`)**<br>起始 **`IPAP 12–14`** → `16–20`、`EPAP 4–6`、`PS ≥ 8 cmH2O`<br>守 `SpO2 88–92%` | **Class I**：**`pH ≤ 7.35` 且 `PaCO2 ≥ 45 mmHg`**、嚴重呼吸功／輔助肌疲乏、或持續低血氧 | 統合分析 (`Cochrane`)：降插管率 **`65%` (`RR 0.36`, `NNT ≈ 5`)**、降住院死亡率 **`46%` (`RR 0.54`, `NNT ≈ 12`!)** | **上機 `1–2 小時` 強制複驗 ABG** 與計算 `HACOR`；觀察面罩壓傷、胃脹氣、誤吸 | • **絕對禁忌**：呼吸心跳停止、無法保護氣道／嚴重吐血大量痰液、臉部創傷／上消化道剛手術<br>• 🚨 **`1–2h` `pH < 7.25` 惡化或 `HACOR > 5` 立即插管！** |

---

## §6. 診斷／表型、吸藥裝置與肺減容鑑別比較表

### 表 6A｜肺氣腫 (`Pink Puffer`) vs 慢性支氣管炎 (`Blue Bloater`) vs 氣喘 vs `CPFE` 鑑別表

| 比較面向 | **肺氣腫 (`Emphysema`)** | **慢性支氣管炎 (`Chronic Bronchitis`)** | **典型氣喘 (`Asthma`)** | **`CPFE`（肺氣腫併肺纖維化）** |
| :--- | :--- | :--- | :--- | :--- |
| **核心病理** | 蛋白酶過強 → **肺泡壁不可逆破壞**、彈性回縮力喪失、小氣道塌陷 | 黏液腺增生 (`Reid index > 0.5`)、氣道壁發炎增厚、嚴重 `V/Q mismatch` | 嗜伊紅／肥大細胞可逆性氣道發炎與平滑肌痙攣 | 上肺葉肺氣腫 ＋ 下肺葉 `UIP` 纖維化並存 |
| **解剖分布與遺傳** | 吸菸＝**上葉小葉中央型 (`Centriacinar`)**；**`AATD`**＝**下葉全小葉型 (`Panacinar`)** | 大／小氣道瀰漫發炎；連續 `≥ 2 年`、每年 `≥ 3 個月` 咳痰 | 全肺氣道可逆收縮 | 重度吸菸老年男性為主 |
| **`PFT` 與 `DLCO`** | `FEV1/FVC < 0.70`、**`TLC ↑↑ / RV ↑↑`**、**`DLCO ↓↓`**（微血管床破壞！） | `FEV1/FVC < 0.70`、`TLC` 正常或微升、**`DLCO` 正常或僅微降** | 可逆性（`+12% & +200 mL`）、**`DLCO` 正常或偏高** | **吹氣 `FEV1/FVC` 與 `TLC` 假性正常**，唯獨 **`DLCO < 30–40%` 崩跌！** |
| **臨床與併發症** | 消瘦、噘嘴呼吸、桶狀胸、橫膈平、低血氧較晚期出現 | 發紺、早期低血氧＋高碳酸、續發紅血球增多、**肺心症 (`Cor pulmonale`)** | 夜間喘鳴、過敏／鼻息肉史 | **極高比率併發重度肺高壓與肺癌！** |

### 表 6B｜吸入裝置 `PIFR` 選擇與嚴重肺氣腫肺減容 (`BLVR` vs `LVRS`) 比較表

| 決策維度 | 乾粉吸入劑 (`DPI`: Ellipta / Turbuhaler / HandiHaler) | 軟霧 (`SMI: Respimat`) / `pMDI + Spacer` / 霧化器 | 支氣管鏡單向瓣膜 (`BLVR` — `LIBERATE`) | 外科肺減容手術 (`LVRS` — `NETT`) |
| :--- | :--- | :--- | :--- | :--- |
| **關鍵門檻／先決條件** | 必須 **`PIFR ≥ 60 L/min`**（有力深快吸氣解聚藥粉！） | **`PIFR < 60 L/min`**（高齡、衰弱、極重度肺氣腫、剛出院）首選！ | `FEV1 15–45%`、`RV > 175–200%` ＋ **CT / `Chartis` 確認「葉間裂完整、無側支通氣 (`CV−`)」** | **唯一降死亡族群**：**上葉為主非均質性肺氣腫 ＋ 基準運動耐受力低** |
| **優勢與風險禁忌** | 攜帶方便免手口協調；吸力不足＝**零藥效**！ | 免高速吸氣即可直達小氣道；霧化器耗時 | 微創改善 `FEV1 / 6MWD`；**最常見併發症：氣胸 `20–30%`**（術後必住院觀察 `≥ 3 天`！） | 🚨 **高死亡禁忌**：**`FEV1 < 20%` 且 `DLCO < 20%`**（或均質性分布）30d 手術死亡率 `16%`！ |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：病人過去 1 年僅在門診因 AECOPD 吃過「1 次」口服類固醇（沒住院），仍照舊 GOLD 2023 把他歸在 `Group B` 而非 `Group E`。**
   - `✅ 正解`：**GOLD 2026 重大修訂！** 只要過去 1 年有 **`≥ 1 次` 中度（需口服類固醇/抗生素）或重度惡化**，即直接歸入 **`Group E`**（`Group A/B` 僅限 `0 次` 惡化！），並立即測 **`BEC`**（`≥ 300` 直上三合一）。
2. **`🚨 陷阱`：AECOPD 急診病人 `SpO2 87%`，護理師直接給非再吸入面罩把 `SpO2` 拉到 `99%`，結果 1 小時後病人嗜睡昏迷、`PaCO2` 飆到 `92 mmHg`。**
   - `✅ 正解`：高濃度純氧在 COPD 會**解除缺氧性肺血管收縮（惡化 V/Q 死腔 — 最主因！）**並引發 **`Haldane Effect`** 釋放血漿 CO2！嚴守 **`SpO2 88–92%`** 可降低死亡率達 **`58%`** (`Austin BMJ 2010`)。
3. **`🚨 陷阱`：AECOPD 住院病人打完 5 天類固醇已經不喘，出院怕復發又多開 2 週 `Prednisolone` 慢慢減量。**
   - `✅ 正解`：**`REDUCE` (*JAMA* 2013)** 證實 **`Prednisolone 40 mg × 5 天`（免減量！）** 療效完全非劣於 `14 天`，拉長療程徒增高血糖、肺炎、股骨頭壞死與肌無力。
4. **`🚨 陷阱`：78 歲衰弱重度 COPD 病人三合一乾粉吸入劑 (`DPI`) 規律吸卻還是每個月惡化，直接加昂貴生物製劑或長期口服類固醇。**
   - `✅ 正解`：高齡衰弱者常 **`PIFR < 60 L/min`** 根本吸不動 `DPI` 藥粉！升級藥物前必先查技巧與 `PIFR`，改用 **`SMI (Respimat)`、`pMDI + Spacer` 或霧化吸入劑**常立刻見效！
5. **`🚨 陷阱`：對已用三合一仍惡化但 **`BEC = 40 /µL`** 的病人撤掉 ICS 不敢停，或反過來對 **`BEC = 420 /µL`** 的病人因一次小感冒就把 ICS 砍掉。**
   - `✅ 正解`：GOLD 2026 明定：**`BEC < 100`** 加 ICS 無效徒增肺炎可安全退場；但 **`BEC ≥ 300`** 強烈反對撤除 ICS（停藥惡化率顯著反彈！）。
6. **`🚨 陷阱`：對 COPD 合併肺高壓 (`Group 3 PH`, `mPAP 32, PVR 3.5 WU`) 直接開立 `Sildenafil` 或 `Bosentan` 想幫病人降肺壓。**
   - `✅ 正解`：**絕對禁忌常規使用口服 PAH 擴張劑！** 擴張通氣不良肺泡的血管會破壞缺氧性血管收縮，使 **V/Q mismatch 與低血氧急遽惡化**！（除非轉介 PH 中心證實合併 Group 1 PAH 或 CTEPH）。
7. **`🚨 陷阱`：COPD 病人無發燒、無膿痰，突然極喘且低血氧，照慣例只給霧化＋類固醇，忽略查 D-dimer / CTPA。**
   - `✅ 正解`：無明確感染線索之「COPD 急性惡化」，**高達 `10–25%` 其實是急性肺栓塞 (`PE`)**（`PEP` Study），且 AECOPD 後 `30–90 天` MI／心衰／中風暴增，必常規排查 PE、ADHF 與 ACS！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`Austin` Controlled O2** (2010, *BMJ*) | 救護車疑似 AECOPD (`n = 405`) | 滴定控氧 **`SpO2 88–92%`** vs 高流量氧 (`8–10 L/min`) | 整體死亡率降 **`58%` (`RR 0.42`)**；確診 COPD 組更降 **`78%` (`RR 0.22`, `NNT ≈ 14`!)** | 奠定 AECOPD 精準控氧 **`88–92%`** 救命黃金鐵律 |
| **`REDUCE`** (2013, *JAMA*) | 急診／住院 AECOPD (`n = 314`) | `Prednisone 40 mg × 5 天` vs `14 天` | 6 個月再惡化率 **`37.2% vs 38.4%`**（完全非劣效），累積類固醇減半 | 確立 AECOPD 口服類固醇標準為 **`5 天` 免漸減** |
| **`IMPACT` / `ETHOS`** (2018/2020, *NEJM*) | 頻繁惡化中重度 COPD (`n = 10,355` / `8,509`) | 單一三合一 (`LABA+LAMA+ICS`) vs `LABA+LAMA` / `LABA+ICS` | 惡化降 **`24–25%`**；`ETHOS` 全因死亡 **`HR 0.51`**、`IMPACT` **`HR 0.72`**（高 `BEC` 獲益最大！） | 確立高惡化高嗜伊紅 (`BEC ≥ 300`) COPD 單一三合一降死亡地位 |
| **`BOREAS` & `NOTUS`** (2023/2024, *NEJM*) | 三合一仍惡化＋慢支＋`BEC ≥ 300` (`n = 939` / `935`) | **`Dupilumab 300 mg SC q2w`** vs 安慰劑 | 中重度年化惡化大降 **`30%` (`RR 0.70`) / `34%` (`RR 0.66`)**、`FEV1 +82–83 mL` | 成為史上首款獲批治療 T2 高嗜伊紅 COPD 之生物製劑 |
| **`MATINEE`** (2025, *NEJM*) | 三合一仍惡化＋`BEC ≥ 300`（不限慢支！`n = 804`) | **`Mepolizumab 100 mg SC q4w`** vs 安慰劑 | 中重度年化惡化率 **`0.80 vs 1.01/yr` (`RR 0.79`, `p = 0.01`)** | **GOLD 2026 正式納入第二款 COPD 生物製劑** |
| **`ENHANCE-1 & 2`** (2024, *AJRCCM*) | 中重度症狀 COPD (`n = 1,549`) | 霧化 **`Ensifentrine 3 mg BID`** (PDE3/4i) vs 安慰劑 | `FEV1 AUC` 增 **`+87–94 mL`**、惡化率降 **`36–43%`**、安全耐受極佳 | GOLD 2026 納入持續呼吸困難之新機轉非類固醇霧化選擇 |
| **`MACRO`** (2011, *NEJM*) | 高惡化風險 COPD (`n = 1,142`) | `Azithromycin 250 mg PO QD × 1yr` vs 安慰劑 | 惡化率 **`1.48 vs 1.83/yr` (`HR 0.73`)**；聽力減退 **`25% vs 20%`**（吸菸者無效！） | 確立已戒菸頻繁惡化者之預防性巨環類角色（先查 QTc/NTM/聽力） |
| **`NETT` / `LIBERATE`** (2003 *NEJM* / 2018 *AJRCCM*) | 重度過度充氣肺氣腫 | 外科 `LVRS` / 支氣管鏡 `BLVR` 單向瓣膜 vs 內科 | `NETT` 上葉非均質＋低運動力降死亡；`LIBERATE` `CV−` 病人 `FEV1 ≥ 15%` 達標 **`47.7% vs 16.8%`**（氣胸 `26.6%`） | 確立精準影像篩選 (`CV−`) 進行肺減容術之適應症與禁忌 |
| **`Köhnlein` Home NIV** (2014, *Lancet RM*) | 穩定慢性重度高碳酸 COPD (`PaCO2 ≥ 52`, `n = 195`) | 居家高強度 `NIV` vs 常規治療 | 1 年全因死亡率 **`12% vs 33%` (`HR 0.24`, `NNT ≈ 5`!)** | 確立穩定重度高碳酸血症 COPD 居家高強度 `NIV` 之降死亡地位 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Chest-2026新制】GOLD 2026 對 Group E 的惡化門檻做了什麼重大修改？並新增了哪一個生物製劑？ :: A: Group E 門檻由「≥ 2 次中度惡化」下修為「過去 1 年只要 ≥ 1 次中度或重度惡化」即進 Group E（Group A/B 限 0 次惡化）；對三合一仍惡化且 BEC ≥ 300 者，除 Dupilumab 外新增 Mepolizumab (Anti-IL-5)。
- Q: 【Chest-進階】肺氣腫 (Emphysema) 與氣喘 (Asthma) 在肺功能檢查 DLCO 上有何關鍵差異？年輕不吸菸且下肺葉為主之全小葉肺氣腫必驗什麼？ :: A: 肺氣腫因肺泡微血管床破壞導致 DLCO 顯著下降，氣喘 DLCO 正常或偏高；年輕/不吸菸/下肺葉全小葉肺氣腫 (Panacinar) 必驗血清 α1-Antitrypsin (AATD)（GOLD 建議所有 COPD 一生至少驗一次）。
- Q: 【Chest-進階】為何 COPD 惡化給予過高濃度氧氣會加重高碳酸血症？兩大生理機轉為何？ :: A: 1. 解除缺氧性肺血管收縮使 V/Q mismatch 與死腔 (Dead space) 惡化（最主要！）；2. Haldane effect（氧合血紅素攜帶 CO2 親和力下降，將 CO2 釋放回血漿）。
- Q: 【Chest-呼吸器】插管 COPD 病人出現嚴重 Auto-PEEP 時，最有效的呼吸器調整方向為何？若病人有自主呼吸觸發困難，外加 Extrinsic PEEP 應設多少？ :: A: 降低呼吸頻率 (RR 10–14)、提高吸氣流速縮短吸氣時間以拉長吐氣時間 (I:E ≥ 1:3–1:4) 並積極支氣管擴張；對自主呼吸觸發困難者可設 Extrinsic PEEP 約為測得 Auto-PEEP 的 75–85% 以降低觸發功。
- Q: 【Chest-進階】高齡衰弱或剛惡化出院的 COPD 病人，若吸氣流速 (PIFR) < 60 L/min，使用哪一類吸入劑會失效？應改用何種裝置？ :: A: 乾粉吸入劑 (DPI) 會因吸力不足無法解聚藥粉而失效；應改用軟霧吸入劑 (SMI/Respimat)、pMDI 加吸藥輔助艙 (Spacer) 或霧化吸入器。
- Q: 【Chest-進階】支氣管鏡置放單向肺減容瓣膜 (BLVR) 治療嚴重過度充氣肺氣腫的「關鍵成功先決條件」與「最常見併發症」為何？ :: A: 必須確認目標肺葉「葉間裂完整且無側支通氣 (Collateral ventilation negative)」；最常見併發症為氣胸 (~20–30%)。
- Q: 【Chest-進階】為何不可對一般 COPD 合併肺高壓 (WHO Group 3 PH) 病人常規開立肺動脈高壓標靶擴張劑 (如 Bosentan / Sildenafil)？ :: A: 肺血管擴張劑會解除缺氧性肺血管收縮，使血流灌入通氣不良的肺泡，反而加重 V/Q mismatch 與嚴重低血氧（除非轉介中心確認合併 Group 1 PAH 或不成比例重度肺高壓）。
- Q: 【Chest-進階】針對已用三合一仍頻繁惡化的已戒菸 COPD 病人，開立長期預防性 Azithromycin 前必須完成哪三項安全篩檢？ :: A: 1. 12-lead ECG 確認無 QTc 延長；2. 留痰液分枝桿菌培養排除 NTM 感染（防單藥誘發抗藥）；3. 評估基準聽力障礙。

---
**關聯筆記**：[[Asthma_GINA]] ｜ [[ARDS_Ventilation]] ｜ [[Pulmonary_Embolism]] ｜ [[Pulmonary_Hypertension]] ｜ [[_Chest_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
