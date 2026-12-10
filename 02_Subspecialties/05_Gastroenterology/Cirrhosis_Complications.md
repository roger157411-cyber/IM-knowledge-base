---
type: disease
subspecialty: GI
aliases:
  - Cirrhosis
  - SBP
  - Spontaneous Bacterial Peritonitis
  - HRS-AKI
  - Hepatorenal Syndrome
  - Terlipressin
  - Hepatic Encephalopathy
  - Hepatopulmonary Syndrome
  - Portopulmonary Hypertension
  - Portal Vein Thrombosis
  - Budd-Chiari Syndrome
  - ACLF
  - MELD 3.0
  - 肝硬化併發症
  - 自發性細菌性腹膜炎
  - 肝腎症候群
  - 肝肺症候群
  - 肝性腦病變
  - 門靜脈血栓
tags:
  - board/high-yield
  - on-call
  - GI
  - Nephro
  - ICU
  - senior-im
  - gold-standard
guideline_version: "AASLD 2024 Portal Hypertension, ICA/AASLD 2024 HRS-AKI, CONFIRM Trial, Baveno VII, EASL ACLF & MELD 3.0"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：HRS-AKI 血管收縮劑（Terlipressin [CONFIRM] vs NE vs Midodrine+Octreotide）、腹水利尿劑（100:40）與白蛋白比較表"
  - "表 5B：肝性腦病變（HE）West Haven 分級與 Lactulose / Rifaximin / LOLA / BCAA 比較表"
  - "表 6A：腹水 SAAG 與蛋白鑑別、SBP（PMN ≥ 250）vs 續發性腹膜炎（Runyon）vs Bacterascites 比較表"
  - "表 6B：肝肺症候群（HPS）vs 門脈肺高壓（PoPH）＆ 門靜脈血栓（PVT）vs Budd-Chiari 症候群鑑別表"
---

# 肝硬化失代償與門脈高壓併發症全解析 (SBP / HRS-AKI / HE / HPS vs PoPH / PVT) `⭐ 小麻風格`

> **一頁總綱**：肝硬化住院五大鐵律——**① 凡有腹水入院當天必做診斷性穿刺排 `SBP`（`PMN ≥ 250`，INR 高免先輸 FFP！），`Cr > 1 / BUN > 30 / Bili > 4` 必補雙日白蛋白 `1.5 → 1.0 g/kg`**；**② `HRS-AKI` 已廢除舊版固定 Cr > 1.5 門檻，停利尿劑/NSBB 並打 `Albumin 1 g/kg/d × 48h` 無效即上 `Terlipressin + Albumin`，但必背 `CONFIRM` 呼吸衰竭黑框警訊（`SpO2 < 90%`、`ACLF Grade 3`、`SCr > 5.0` 禁用改 ICU `NE`！）**；**③ `HE` 80% 靠抓誘因＋`Lactulose` (2–3 軟便)＋`Rifaximin`，嚴禁限蛋白！** **④ `HPS`（直立低血氧 → 加分優先換肝）vs `PoPH`（`mPAP ≥ 45–50` 絕對禁換肝！）**；**⑤ `MELD 3.0` 補女權 (`+1.33`) 與白蛋白、`PVT` 必排腫瘤血栓、`Budd-Chiari` 查 `JAK2 V617F`！**

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 腹水 `SAAG` 與 `SBP` 精確診斷切點
- **血清-腹水白蛋白梯度 (`SAAG = Serum Albumin − Ascites Albumin`)**：
  - **`SAAG ≥ 1.1 g/dL`**：確立**門脈高壓性腹水**（準確度 `97%`），再看腹水總蛋白切點 **`2.5 g/dL`**（`< 2.5`＝肝硬化／晚期 Budd-Chiari；`≥ 2.5`＝心因性腹水／縮窄性心包膜炎／早期 Budd-Chiari）。
  - **`SAAG < 1.1 g/dL`**：非門脈高壓（腹膜轉移癌、結核性腹膜炎、胰性腹水、腎病症候群）。
- **`SBP` 確診金標準**：腹水絕對嗜中性球 **`PMN ≥ 250 cells/mm³`**（不待細菌培養結果即刻打抗生素！）。
  - ⚠️ **血性腹水校正切點**：若腹水 `RBC > 10,000 /mm³`，**每 `250 個 RBC` 扣除 `1 個 PMN`**（防穿刺沾血假陽性！）。
- **續發性細菌性腹膜炎（腸穿孔／腹腔膿瘍）`Runyon's Criteria`（符合 `≥ 2/3` 項高度懷疑！）**：
  1. 腹水 **`Total Protein > 1.0 g/dL`**
  2. 腹水 **`Glucose < 50 mg/dL`**
  3. 腹水 **`LDH > 血清正常上限`**（或 Gram stain/培養見多種菌／厭氧菌／念珠菌，或治療 48h 重抽 PMN 降幅 `< 25%`！）

### 1.2 `2024 ICA / AASLD HRS-AKI` 診斷五要件與 `MELD 3.0` / `ACLF`
- **`HRS-AKI` 診斷五要件（已全面廢除舊版固定 `Cr > 1.5 / 2.5` 門檻！）**：
  1. 肝硬化併腹水 ＋ 符合 KDIGO AKI（**`48h` 內 `SCr ↑ ≥ 0.3 mg/dL`** 或 **`7 天` 內 `≥ 1.5×`** 基準值）；
  2. **停所有利尿劑、NSBB (`Carvedilol/Propranolol`)、NSAID**，並給予 **`IV Albumin 1 g/kg/d`（單日上限 `100 g`）擴容 `24–48 小時`**後仍無改善；
  3. 排除休克；4. 近期無腎毒藥／顯影劑暴露；5. 無實質腎病（蛋白尿 `< 500 mg/d`、尿 RBC `< 50/HPF`、腎超無水腎／萎縮）。
- **`MELD 3.0`（現行美國／國際換肝排序標準）**：納入 **6 項變數**——**`女性 (+1.33 分)`、`Bilirubin`、`INR`、`Creatinine`（上限鎖 `3.0 mg/dL`）、`Sodium`、`Albumin`**，矯正過往女性因肌少低 Cr 在換肝名單吃虧問題。
- **`ACLF`（EASL-CLIF 慢加急性肝衰竭）**：肝硬化失代償合併多器官衰竭（肝 `Bili ≥ 12`、腎 `Cr ≥ 2`、腦 `HE 3–4`、凝血 `INR ≥ 2.5`、循環升壓藥、呼吸 `P/F ≤ 200`）；28 天死亡率 **`Grade 1 ~22%`、`Grade 2 ~32%`、`Grade 3 > 70%`**！

### 1.3 `HPS` vs `PoPH` 診斷切點與血氨判讀陷阱
- **肝肺症候群 (`HPS`)**：肝病／門脈高壓 ＋ 氧合異常（**`A-a gradient ≥ 15 mmHg`**，`> 64 歲 ≥ 20`；**`PaO2 < 60 mmHg`** 獲 MELD 例外加分優先換肝！）＋ **氣泡顯影心超 (`Agitated Saline Contrast TTE`) 於右心顯影後「延遲 `3–6 個心搏`」於左心出現氣泡**（肺內微血管分流；`< 3` 跳為心內 PFO/ASD！）。
- **門脈肺高壓 (`PoPH`, Group 1 PAH)**：右心導管 **`mPAP > 20 mmHg`、`PVR > 2 Wood units`、`PAWP ≤ 15 mmHg`**（**`mPAP ≥ 45–50 mmHg` 為肝臟移植絕對禁忌**！）。
- ⚠️ **血氨 (`Ammonia`) 檢驗干擾紅線**：靜脈血氨**不可用來追蹤 HE 療效或對應 West Haven 分級**（止血帶綁太久、未冰浴送檢皆假高！）；僅「昏迷但動脈血氨完全正常」有助**排除 HE** 迫使快查腦中風／SDH／非痙攣癲癇！

---

## §2. 病因、誘因與病生理分型

- **門脈高壓「內臟血管擴張假說」（貫穿腹水、低血鈉與 HRS-AKI！）**：門脈高壓誘發腸道內皮過量產生 `NO` → **內臟小動脈極度擴張** → 有效動脈血容積 (`EABV`) 崩潰 → 強烈活化 **RAAS（水鈉滯留）、SNS（腎血管劇烈收縮）、ADH（非滲透性釋放致稀釋性低血鈉）** → 腎絲球入球動脈被捏死即成 **`HRS-AKI`**！
- **肝硬化 AKI 三大病因比例**：① **腎前性低血容積 (`~50%`)**（過度利尿、Lactulose 腹瀉、UGIB）；② **急性腎小管壞死 `ATN` (`~30%`)**（敗血症休克、膽鹽管型、腎毒藥；見**泥棕色顆粒管型**、`uNGAL` 飆高）；③ **`HRS-AKI` (`~20%`)**。
- **肝性腦病變 (`HE`) 必查八大誘因（80% 治好誘因就醒！）**：① **感染 (`SBP / UTI / 肺炎`)**；② **消化道出血**（紅血球富含氮質猶如狂吃高蛋白！）；③ **便秘**；④ **低血鉀與代謝鹼中毒**（低鉀刺激腎近端小管氨生成，鹼中毒使 $\text{NH}_4^+$ 轉為脂溶性 $\text{NH}_3$ 狂穿血腦障壁！）；⑤ 利尿脫水／AKI；⑥ **BZD／鴉片／安眠藥**；⑦ TIPS 術後；⑧ 新發 **門靜脈血栓 (`PVT`)** 或肝癌破裂。
- **Budd-Chiari 症候群 (`BCS`) 必查頭號病因**：**骨髓增生性腫瘤 (`MPN` — 必驗 `JAK2 V617F` 突變，佔 `40–50%`！)**，次為 PNH (`Flow cytometry CD55/59`)、APS、Factor V Leiden、口服避孕藥。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與診斷性腹水穿刺（`0–1 h` — 🚨 入院當天必做！）
1. **生命徵象與意識分級**：量 `SpO2`（區分坐姿 vs 仰臥測 **`Orthodeoxia`：站起 `PaO2` 降 `≥ 5%` 或 `≥ 4 mmHg`** 抓 HPS！）、評 **West Haven HE 分級**（抓拍翼震顫 `Asterixis`）、查有無發燒與腹部反彈痛。
2. **🚨 立即執行診斷性腹水穿刺 (`Diagnostic Paracentesis`)**：
   - **指徵**：**所有肝硬化腹水住院病人**（不論有無發燒腹痛！）或門診出現惡化／AKI／HE／UGIB 時。
   - **凝血紅線**：即使 `INR 2.5`、`PLT 30k` 亦**完全免先輸 FFP 或血小板**（超音波導引出血風險 `< 0.2%`，僅活動性 DIC / 原發纖溶才禁忌！）。
   - **送檢與採集技巧**：送 `Cell count + Diff`（算 `PMN`）、`Albumin`（同步抽血算 `SAAG`）、`Total Protein`、`Glucose / LDH`（排續發性腹膜炎）；**床邊直接將 `≥ 10 mL` 腹水打入需氧＋厭氧血培養瓶**（陽性率由 `40%` 升至 **`> 80%`**！）。

### Step 2｜核心實驗室與一線影像（`1–24 h`）
1. **必抽檢驗**：`CBC`、`BMP`（嚴抓 `Na+`、`K+`、`Cr`、`BUN`、`HCO3`）、`LFT / Bili / Albumin`、`PT/INR`（算 `Child-Pugh` 與 `MELD 3.0`）、血液培養 × 2 套、尿液常規＋顯微鏡沉渣（抓 `Muddy brown casts` 鑑別 `ATN` vs `HRS`）、CXR。
2. **一線影像**：**腹部超音波 ＋ 門脈／肝靜脈都卜勒 (`Doppler US`)**（評估門脈流速 `< 15 cm/s`、排除 `PVT`、篩檢 `HCC`、查腎臟排除水腎）；呼吸喘或低血氧者做 **氣泡顯影心超 (`Contrast TTE`)**（同時測 `TR Vmax` 篩 `PoPH` 並看 `3–6 跳` 延遲氣泡抓 `HPS`！）。

### Step 3｜進階確診與順序紅線（`> 24 h`）
1. **`HRS-AKI` 48 小時試水順序紅線**：**Step 3a** 停利尿劑/NSBB/NSAID ＋ 連續輸注 `IV Albumin 1 g/kg/d × 24–48h` → **Step 3b** 仍無改善且尿沉渣排 ATN／休克 → 確認 `SpO2 ≥ 90%`、非 `ACLF Grade 3`、非 `SCr > 5.0` → 立即啟動 **`Terlipressin + Albumin`**（或 ICU **`Norepinephrine`**）。
2. **`PVT` 順序紅線**：都卜勒見門脈血栓 → **必先照三相動態 CT / MRI 排除肝癌「腫瘤血栓 (`Tumor thrombus`：動脈期血栓內強化＋門脈撐大！)」** → 確認為非腫瘤良性血栓 → **開抗凝前先做胃鏡處理高危靜脈曲張 (`NSBB / EVL`)** 再給 `LMWH / DOAC`！
3. **`PoPH` 確診紅線**：心超 `TR Vmax > 2.8 m/s`（或 `RVSP > 40–45 mmHg`）→ 必做 **右心導管 (`RHC`)** 區分真性 PAH (`PVR > 2, PAWP ≤ 15`) 與單純體液過載高心輸出！

---

## §4. 風險分層與處置決策樹

<figure class="diagram-card">
<svg viewBox="0 0 900 260" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="肝硬化門脈高壓全身併發症：HRS-AKI CONFIRM警訊與肝肺症候群HPS vs 門脈肺高壓PoPH對照圖解">
  <rect x="0" y="0" width="900" height="260" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 肝硬化重症雙大考點：HRS-AKI (CONFIRM 安全紅線) ＆ 肝肺症候群 (HPS) vs 門脈肺高壓 (PoPH) 換肝決策</text>
  <!-- Left: HRS-AKI 2024 Algorithm -->
  <g transform="translate(16,38)">
    <rect width="424" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="2"/>
    <text x="12" y="21" font-size="12" font-weight="800" fill="var(--error, #dc2626)">① 2024 HRS-AKI 診斷與 Terlipressin 處置鐵律</text>
    <text x="12" y="45" font-size="11" fill="var(--foreground, #0f172a)">Step 1：AKI (48h Cr升≥0.3 或 1.5倍) ➔ 全停利尿劑 + NSBB + NSAID</text>
    <text x="12" y="67" font-size="11" fill="var(--foreground, #0f172a)">Step 2：給 IV Albumin 1 g/kg/d × 2 天擴容仍未改善且排休克/ATN</text>
    <text x="12" y="91" font-size="11.5" font-weight="700" fill="var(--primary, #2563eb)">Step 3：一線給 Terlipressin (優選連續滴注) ＋ Albumin 20–40g/d</text>
    <rect x="12" y="106" width="400" height="86" rx="6" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="20" y="126" font-size="11" font-weight="800" fill="var(--error, #dc2626)">🚨 CONFIRM 試驗黑框警訊（防致命呼吸衰竭肺水腫！）：</text>
    <text x="20" y="147" font-size="10.5" fill="var(--foreground, #0f172a)">• 給藥前必確認 SpO2 ≥90% 且無體液過載！</text>
    <text x="20" y="166" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">• ACLF Grade 3、SpO2 &lt;90%、或 SCr &gt;5.0 禁用 Terlipressin</text>
    <text x="20" y="183" font-size="10.5" fill="var(--success, #16a34a)">  （ICU 改用 Norepinephrine 0.5–3 mg/h，療效相當且好調控！）</text>
  </g>
  <!-- Right: HPS vs PoPH -->
  <g transform="translate(454,38)">
    <rect width="430" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="2"/>
    <text x="12" y="21" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">② 肝硬化低血氧雙胞胎：HPS vs PoPH（病生理完全相反！）</text>
    <rect x="12" y="34" width="198" height="158" rx="6" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.6"/>
    <text x="20" y="54" font-size="11" font-weight="800" fill="var(--success, #16a34a)">肝肺症候群 (HPS)</text>
    <text x="20" y="74" font-size="10" fill="var(--foreground, #0f172a)">• 肺微血管「極度擴張」(NO↑)</text>
    <text x="20" y="92" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">• 坐立呼吸/直立低血氧</text>
    <text x="20" y="108" font-size="10" fill="var(--muted-foreground, #64748b)">  (Platypnea-orthodeoxia!)</text>
    <text x="20" y="128" font-size="10" fill="var(--foreground, #0f172a)">• 氣泡心超「延遲 3–6 跳」現左心</text>
    <text x="20" y="150" font-size="10.5" font-weight="800" fill="var(--success, #16a34a)">✅ PaO2 &lt;60 加分優先換肝</text>
    <text x="20" y="168" font-size="10" fill="var(--success, #16a34a)">（肝移植是唯一根治手段！）</text>
    <rect x="220" y="34" width="198" height="158" rx="6" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.6"/>
    <text x="228" y="54" font-size="11" font-weight="800" fill="var(--error, #dc2626)">門脈肺高壓 (PoPH, Group 1)</text>
    <text x="228" y="74" font-size="10" fill="var(--foreground, #0f172a)">• 肺小動脈「極度收縮重塑」</text>
    <text x="228" y="92" font-size="10" fill="var(--foreground, #0f172a)">• 勞力喘、右心擴大暈厥</text>
    <text x="228" y="110" font-size="10" fill="var(--foreground, #0f172a)">• 右心導管 mPAP&gt;20, PVR&gt;2</text>
    <text x="228" y="128" font-size="10" font-weight="700" fill="var(--error, #dc2626)">• 停用 NSBB（降心輸出有害！）</text>
    <text x="228" y="150" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">🚨 mPAP ≥45–50 絕對禁換肝！</text>
    <text x="228" y="168" font-size="10" fill="var(--foreground, #0f172a)">必先用 PAH 藥壓至 &lt;35 才能換</text>
  </g>
</svg>
</figure>

### 4.1 失代償住院分流、SBP 抗生素預防與頑固腹水階梯
- **SBP 初級與次級預防**：
  - **次級預防**（曾得過 SBP 存活者 1 年復發率 `70%`）：終身每日 **`Norfloxacin 400 mg` / `Ciprofloxacin 500 mg` 或 `TMP-SMX DS`** 至腹水消失或換肝。
  - **初級預防**：① 急性 UGIB 給 **`Ceftriaxone 1 g IV q24h × 5–7d`**；② 腹水蛋白 **`< 1.5 g/dL`** 且合併重度肝衰（`Child ≥ 9 + Bili ≥ 3`）或腎差低鈉（`Cr ≥ 1.2 / BUN ≥ 25 / Na+ ≤ 130`）。
- **腹水減重安全速限與頑固腹水**：
  - 限鈉 **`< 2 g/d (88 mmol)`**；減重上限：**無水腫 `≤ 0.5 kg/d`**、**有下肢水腫 `≤ 1.0 kg/d`**；**`Na+ ≥ 125 mEq/L` 免限水！**（`< 125` 才限水 `< 1–1.5 L/d`，**肝硬化絕對禁用 `Tolvaptan` 肝毒性黑框！**）。
  - 頑固腹水（達極量 `400:160` 無效或反覆低鈉/AKI/HE）→ 定期 **LVP (`> 5L` 每公升補 `6–8 g Albumin`)** ＋ 早期評估 **覆膜小口徑 `TIPS`（改善無移植存活！）** 或肝臟移植。

---

## §5. 核心用藥比較表

### 表 5A｜HRS-AKI 血管收縮劑（Terlipressin vs NE vs Midodrine）、腹水利尿劑與白蛋白 5 維度比較表

| 藥名與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與安全紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Terlipressin` + `Albumin`**<br>• **優選連續輸注**：**`2 mg/24h`**（Day 3–4 Cr 降 `< 25%` 漸調至上限 `12 mg/24h`）<br>• 或 `0.5–1 mg IV q4–6h`<br>• 併 `Albumin 20–40 g/d` | • **一般病房／ICU 確診 `HRS-AKI` 全球與台灣第一線首選！**（可周邊靜脈給藥免 CVC） | • **`CONFIRM` (NEJM 2021)**：HRS 逆轉率 **`32% vs 17%`** (`p=0.006`)<br>• **`Cavallin` (Hepatology 2016)**：連續滴注總劑量低且缺血／呼吸不良反應**減半 (`35% vs 62%`)** | • **呼吸衰竭／肺水腫 (`14% vs 5%`!)**、冠脈／腸繫膜／肢端缺血、低血鈉、腹瀉<br>• 每日監測 **`SpO2`、肺音、SCr、心電圖** | • 🚨 **`CONFIRM` 黑框三禁**：① **`SpO2 < 90%`** 或肺水腫；② **`ACLF Grade 3`**；③ 基準 **`SCr > 5.0 mg/dL`**（無效且高死！）<br>• 冠心症、嚴重 PAD、懷孕絕對禁用 |
| **`Norepinephrine` + `Albumin`**<br>**`0.5–3 mg/hr` (`~0.1–0.5 mcg/kg/min`)** 連續 IV 滴注（目標 MAP 升 `≥ 10 mmHg`）＋ `Albumin 20–40 g/d` | • **ICU（具中央靜脈 `CVC`）確診 `HRS-AKI` 首選**<br>• **`ACLF Grade 3` 或有 `Terlipressin` 禁忌者之唯一首選！** | • 多項 RCT 與統合分析證實 HRS 逆轉率與存活率**與 `Terlipressin` 完全相當 (`~40–50%`)**，且半衰期短好調控、費用低 | • 必須在 ICU 經 CVC 輸注與動脈壓監測；心律不整、末梢缺血 | • 無 ACLF Grade 3 呼吸衰竭黑框；未矯正嚴重低血容積前須同步擴容 |
| **`Midodrine` + `Octreotide` + `Albumin`**<br>`Midodrine 7.5–12.5 mg PO TID` ＋ `Octreotide 100–200 mcg SC TID` ＋ `Albumin` | • 僅限**無 `Terlipressin` 可用且病人未入 ICU** 之折衷替代 | • 口服／皮下於一般病房易給、安全性高 | • **臨床療效顯著最弱！**（`Cavallin 2015` 逆轉率僅 **`20% vs Terlipressin 70%`**） | • 嚴重冠心症、未控仰臥高血壓、尿瀦留慎用；不可作為重症首選延誤轉 ICU |
| **`Spironolactone` : `Furosemide`**<br>黃金 **`100 mg : 40 mg` PO QD** 起跳 → 等比每 3–5d 調升至上限 **`400 : 160 mg/d`** | • **中大量肝硬化腹水（第 2–3 級）一線長期排水**（併限鈉 `< 2 g/d`） | • 肝硬化屬極度續發性高醛固酮症，**100:40 黃金比例維持血鉀平衡**（單給 Furosemide 排水極差且爆低鉀誘 HE！） | • 高／低血鉀、低血鈉、AKI、男性女乳症（可換 **`Amiloride 10–40 mg`** 或 `Eplerenone`） | • 🚨 發生 **`AKI`、`Na+ < 125`、顯性 `HE`、`K+ > 5.5` 或 `< 3.0`** 立即暫停！<br>• 🚨 **肝硬化絕對禁用 `NSAID` 與 `Tolvaptan`！** |
| **`IV Albumin`（20% / 25%）**<br>• **SBP**：**Day 1 `1.5 g/kg`** (上限 `100g`) ＋ **Day 3 `1.0 g/kg`**<br>• **LVP `> 5L`**：每抽 1L 補 **`6–8 g`**<br>• **HRS 試水**：`1 g/kg/d × 48h` | • **SBP 高危 (`Cr > 1` / `BUN > 30` / `Bili > 4`)**<br>• 大容量抽腹水 `> 5 L`<br>• `HRS-AKI` 診斷與治療 | • **`Sort` (NEJM 1999)**：SBP 腎衰 **`10% vs 33%`**、院內死亡 **`10% vs 29%` (`NNT ≈ 5`!)**<br>• LVP 補白蛋白防穿刺後循環衰竭 (`PICD`) 與降死亡 | • 過度灌注誘發**肺水腫／呼吸衰竭**（`ATTIRE` 證實非上述指徵常規盲補將 Albumin 拉到 `> 3.0` 無益反增肺水腫！） | • 🚨 **急性肺水腫／體液過載、`SpO2 < 90%` 減停**；僅限上述實證指徵精準給藥！ |

### 表 5B｜肝性腦病變 (`HE`) West Haven 分級與核心用藥 5 維度比較表

| 藥名與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與營養紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Lactulose`**<br>• **急性**：`25 mL (15–30 mL) PO q1–2h` 至排便 → 維持調至 **每日 `2–3 次軟便`**<br>• **昏迷灌腸**：**`300 mL + 水 700 mL` 留置 `30–60m`** | • **所有顯性 `HE`（West Haven Grade 1–4）急性期與一線預防復發絕對基石！** | • 酸化結腸腔將脂溶性 $\text{NH}_3$ 質子化鎖成不可吸收 $\text{NH}_4^+$ 排出 ＋ 滲透導瀉；顯著縮短昏迷並降復發與死亡 | • **過度腹瀉致脫水、高血鈉與腎前 AKI 反更惡化 HE！**、嚴重腹脹絞痛、低血鉀 | • 🚨 **腸阻塞或穿孔禁用**；Grade 3–4 昏迷無氣道保護者**嚴禁硬灌口服**（改灌腸或插管後 NG 灌！）<br>• 營養鐵律：**嚴禁限蛋白！給 `1.2–1.5 g/kg/d` 蛋白＋睡前點心** |
| **`Rifaximin`**<br>**`550 mg PO BID`**（長期維持） | • **發生第 2 次顯性 `HE` 後加於 Lactulose 上作二線預防**（或無法耐受 Lactulose 時單用） | • **`Bass` (NEJM 2010)**：加於 Lactulose 上 6 個月 HE 復發率 **`22.1% vs 45.9%` (`HR 0.42`, `NNT ≈ 4`)**、HE 住院降 `50%`！腸道幾乎不吸收（`< 0.4%`） | • 費用高、輕微頭痛與周邊水腫；單獨用於急性昏迷起效不及 Lactulose | • 腎衰免調量；`Child C` 雖血中濃度略升仍安全可用；腸阻塞禁用 |
| **`IV LOLA` (`L-Ornithine L-Aspartate`)** / **`口服 BCAA`**<br>• `LOLA 20–30 g IV QD`（或口服顆粒）<br>• `BCAA 0.25 g/kg/d PO` | • `Lactulose + Rifaximin` 反應不佳之輔助治療；合併肌少症／蛋白不耐加口服 **`BCAA`** | • `LOLA` 活化肝臟尿素循環與骨骼肌穀胺醯胺合成清氨；`BCAA` 改善肌少症與反覆 HE | • `IV LOLA` 滴速過快致噁心嘔吐；停藥後效果易回彈 | • **嚴重腎衰竭 (`SCr > 3.0 mg/dL`) 禁用 `LOLA`**；不可取代 Lactulose 作單一治療 |

*West Haven HE 分級速記：`Grade 1`（日夜顛倒、注意力降、輕度欣快／焦慮）→ `Grade 2`（嗜睡、時間定向失調、**拍翼震顫 `Asterixis` 最經典！**）→ `Grade 3`（木僵仍可痛覺喚醒、語無倫次）→ `Grade 4`（完全昏迷，必插管護氣道！）。*

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜腹水 `SAAG` 與蛋白鑑別 ＆ `SBP` vs 續發性腹膜炎 vs `Bacterascites` 對照表

| 類別／診斷 | `SAAG` / 腹水蛋白 / `PMN` 切點 | 細菌學與關鍵附加指標 | 標準抗生素與處置 |
| :--- | :--- | :--- | :--- |
| **單純肝硬化門脈高壓腹水** | **`SAAG ≥ 1.1` ＋ `Protein < 2.5 g/dL`** ＋ `PMN < 250` | 培養陰性 | 限鈉 `< 2g` ＋ `Spironolactone:Furosemide (100:40)`；`> 5L` LVP 補 Albumin |
| **心因性／縮窄性心包炎腹水** | **`SAAG ≥ 1.1` ＋ `Protein ≥ 2.5 g/dL`** ＋ `PMN < 250` | 肝竇內皮完整蛋白易漏出；BNP 高、JVD 高 | 治心衰／縮窄心包膜（切忌當肝硬化盲灌大量 Albumin 致肺水腫！） |
| **自發性細菌性腹膜炎 (`SBP`)** | **`PMN ≥ 250 /mm³`**（不待培養！） | **單一腸內菌**（*E. coli / K. pneumoniae / Strep*）；血培養瓶陽性率 `> 80%` | • 社區：**`Cefotaxime 2g q8h` 或 `Ceftriaxone 2g QD × 5d`**（禁 Aminoglycoside！）<br>• 院內／休克／曾吃 FQ：**`Meropenem / Ertapenem`**<br>• **`Cr > 1 / BUN > 30 / Bili > 4`**：**Day 1 `Albumin 1.5 g/kg` ＋ Day 3 `1.0 g/kg`** |
| **🚨 續發性細菌性腹膜炎（腸穿孔）** | **`PMN ≥ 250`** ＋ **`Runyon ≥ 2/3`**（`Protein > 1.0`, `Glucose < 50`, `LDH > ULN`） | **多種混合菌、厭氧菌或念珠菌**；或治療 `48h` 重抽 `PMN` 降幅 `< 25%`！ | **急排顯影腹部 CT ＋ 外科急診手術！** 抗生素必涵蓋厭氧菌（`Meropenem` 或 `Ceftriaxone + Metro`） |
| **細菌性腹水 (`Bacterascites`)** | **`PMN < 250`** 但培養長單一菌 | 無症狀 vs 有發燒／腹痛／HE 惡化 | 有症狀比照 **SBP** 治；完全無症狀者 **`48h` 重抽腹水**，若轉 `PMN ≥ 250` 才治 |

### 表 6B｜`HPS` vs `PoPH` ＆ 非腫瘤門脈血栓 (`PVT`) vs `Budd-Chiari` 鑑別表

| 鑑別面向 | **肝肺症候群 (`HPS`)** | **門脈肺高壓 (`PoPH` — Group 1 PAH)** | **非腫瘤門靜脈血栓 (`PVT`)** | **`Budd-Chiari` 症候群 (`BCS`)** |
| :--- | :--- | :--- | :--- | :--- |
| **核心病生理與血管位置** | **肺泡微血管極度擴張分流 (`NO↑`)** → 彌散受限＋動靜脈分流 | **肺小動脈極度收縮與纖維重塑** → `PVR ↑↑` → 右心衰竭 | **肝前門脈主幹／分支血栓**（肝硬化流速 `< 15 cm/s`；**必排肝癌腫瘤血栓！**） | **肝靜脈或肝後段 `IVC` 阻塞**；#1 病因 **`MPN (JAK2 V617F 佔 40–50%!)`** |
| **經典臨床表現** | **坐立呼吸／直立低血氧 (`Platypnea-orthodeoxia`)**、杵狀指、蜘蛛痣 | 勞力呼吸困難、暈厥、頸靜脈怒張、下肢水腫、響亮 `P2` | 突發腹水惡化、曲張難止血；延及 `SMV` 致腸缺血劇痛 | 經典三聯：**突發右上腹劇痛 ＋ 肝急速腫大 ＋ 大量腹水** |
| **決定性確診檢查** | 氣泡心超 **延遲 `3–6 跳` 見左心氣泡** ＋ `A-a ≥ 15` | 右心導管 **`mPAP > 20`、`PVR > 2`、`PAWP ≤ 15`** | 三相 CT/MRI 排除動脈期血栓強化（腫瘤血栓！） | 都卜勒／CT 見肝靜脈無血流 ＋ **尾狀葉代償肥大 (`Caudate lobe hypertrophy`)** |
| **處置與肝臟移植鐵律** | 長期氧氣；**無有效藥物**；✅ **`PaO2 < 60` 獲加分優先換肝（唯一根治！）** | 停用 `NSBB`！用 PAH 藥（`PDE5i / ERA / Prostacyclin`）；🚨 **`mPAP ≥ 45–50` 絕對禁換肝！** 壓至 `< 35` 始可換 | 先穩靜脈曲張 → 移植候選／完全阻塞 `> 50%`／延及 SMV 給 **`LMWH` 或 Child A/B `DOAC`**（`IMPORTAL` 降死亡！） | 階梯：**立即終身抗凝 → 血管成形支架 → `TIPS` → 肝移植**（同步治 MPN） |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：肝硬化腹水病人入院無發燒、肚子也不痛，且抽血 `INR 2.4 / PLT 38k`，決定不抽腹水怕出血，等發燒再抽。**
   - `✅ 正解`：**`10–30%` SBP 病人完全無發燒或腹痛**（僅表現 AKI 或輕微 HE）！凡肝硬化腹水住院當天**一律必做診斷性穿刺**，且 `INR` 延長與血小板低**免先輸 FFP/血小板**（穿刺出血率 `< 0.2%`），延遲穿刺每拖延 1 小時死亡率增 `3.3%`！
2. **`🚨 陷阱`：肝硬化 `HRS-AKI` 合併 `ACLF Grade 3`（肝＋腎＋呼吸衰竭 `SpO2 88%`），依然按標準開立 `Terlipressin + 高劑量 Albumin`。**
   - `✅ 正解`：**`CONFIRM` 黑框致命禁忌！** `Terlipressin` 增後負荷配 Albumin 增前負荷使呼吸衰竭暴增至 `14%`（於 `ACLF Grade 3` 更致死）；凡 **`SpO2 < 90%`、`ACLF Grade 3` 或 `SCr > 5.0`** 嚴禁 `Terlipressin`，應立即轉 ICU 改 **`Norepinephrine`**！
3. **`🚨 陷阱`：肝硬化門脈肺高壓 (`PoPH`, `mPAP 52 mmHg`) 合併低血氧，誤以為跟 `HPS` 一樣「趕快換肝就會好」，直接送上換肝手術台。**
   - `✅ 正解`：**`HPS` 與 `PoPH` 換肝決策完全相反！** `HPS (PaO2 < 60)` 是**優先換肝適應症**；但 **`PoPH` (`mPAP ≥ 45–50`) 是換肝絕對禁忌**（術中再灌流右心瞬間崩潰死亡率 `> 70%`！），必須先停 `NSBB` 並用 PAH 藥物將 `mPAP` 壓至 **`< 35 mmHg`** 才能換肝！
4. **`🚨 陷阱`：肝性腦病變 (`HE`) 病人住院後醫囑開「低蛋白飲食 `0.5 g/kg/d`」想降血氨，且每天抽血氨看指數有沒有下降。**
   - `✅ 正解`：**雙重過時錯誤！** 限蛋白會加速**肌少症 (`Sarcopenia`)** 並使骨骼肌清氨能力喪失、反而加重 HE（正確為 **`1.2–1.5 g/kg/d` 高蛋白＋睡前點心**！）；且**血氨數值不對應 HE 嚴重度**，不應反覆抽血氨調藥，應依臨床意識與排便次數 (`2–3 次/d`) 調整！
5. **`🚨 陷阱`：肝硬化腹水 `Na+ 128 mEq/L`，覺得低血鈉就開嚴格限水 `800 mL/d` 甚至加 `Tolvaptan` 拉血鈉。**
   - `✅ 正解`：血鈉 **`≥ 125 mEq/L` 免限水**（過度限水降灌流反誘 AKI）；且 **`Tolvaptan` 具嚴重肝毒性黑框警告，肝硬化絕對禁用**！
6. **`🚨 陷阱`：`SBP` 治療 48 小時病人仍高燒腹痛、重抽腹水 `PMN` 從 `1,200` 飆到 `2,500` 且培養長出 *E. coli* ＋ *Enterococcus* ＋ 厭氧菌，只是把抗生素從 Ceftriaxone 換成 Meropenem 繼續觀察。**
   - `✅ 正解`：混合菌／厭氧菌 ＋ `Runyon ≥ 2/3` ＋ 48h `PMN` 不降反升＝**續發性細菌性腹膜炎（腸穿孔／膿瘍）**！單換抗生素死亡率接近 `100%`，必**急照腹部顯影 CT 並緊急會診外科手術**！
7. **`🚨 陷阱`：肝硬化病人因膝蓋痛或頭痛，門診開 3 天 `Ibuprofen` 或 `Celecoxib` 止痛。**
   - `✅ 正解`：肝硬化腎臟完全依賴局部前列腺素 (`PGE2 / PGI2`) 維持入球動脈擴張，**任何 `NSAID / COX-2i` 都會瞬間阻斷前列腺素引發急性腎衰竭、頑固腹水與曲張出血，絕對禁用**！（止痛首選限額 **`Acetaminophen ≤ 2 g/day`**）。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`Sort` SBP Albumin RCT** (1999, *NEJM*) | 肝硬化併 `SBP` (n=126) | `Cefotaxime` ＋ **Day 1 `1.5 g/kg` + Day 3 `1.0 g/kg` Albumin** vs 單用抗生素 | 腎功能惡化 **`10% vs 33%`** (`p=0.002`)；院內死亡 **`10% vs 29%` (`NNT ≈ 5`)** | 確立高危 SBP (`Cr>1/BUN>30/Bili>4`) 雙日白蛋白救命鐵律 |
| **`CONFIRM`** (2021, *NEJM*) | 肝硬化 `HRS-1 / HRS-AKI` (n=300) | **`Terlipressin` + Albumin** vs 安慰劑 + Albumin | 確認 HRS 逆轉 **`32% vs 17%`** (`p=0.006`)；但**呼吸衰竭 `14% vs 5%`**（90 天呼吸死亡 `11% vs 2%`） | FDA 核准 Terlipressin 並設 **`SpO2 < 90%` / `ACLF-3` / `SCr > 5`** 黑框禁令 |
| **`Cavallin` Continuous Terlipressin** (2016, *Hepatology*) | `HRS-AKI` (n=78) | **連續輸注 `Terlipressin 2 mg/24h`** vs 間歇 bolus `0.5 mg q4h` | 療效相當 (`76% vs 65%`)，但**嚴重不良事件減半 (`35.3% vs 62.2%`, `p<0.025`)** 且總劑量低 | 推動現代首選 **`Terlipressin` 連續靜脈輸注**大幅降副作用 |
| **`Bass` Rifaximin HE RCT** (2010, *NEJM*) | 曾發 `≥ 2` 次顯性 `HE` 之肝硬化 (n=299) | **`Rifaximin 550 mg BID` + Lactulose** vs 安慰劑 + Lactulose | 6 個月 HE 復發 **`22.1% vs 45.9%` (`HR 0.42`, `NNT ≈ 4`)**；HE 住院 **`HR 0.50`** | 確立 **`Rifaximin`** 為顯性 HE 次級預防標準雙藥搭檔 |
| **`ATTIRE`** (2021, *NEJM*) | 失代償肝硬化住院（Albumin `< 3.0`, n=777） | 常規盲補 `20% Albumin` 拉至 `≥ 3.0` vs 標準照護 | 感染／腎衰／死亡 **`29.7% vs 30.2%`** (無效！)；**肺水腫與體液過載顯著較高** | 終結盲目把 Albumin 補到 `> 3.0` 習慣：白蛋白僅限 SBP/LVP/HRS 實證指徵！ |
| **`IMPORTAL` IPD Meta-Analysis** (2023, *J Hepatol*) | 肝硬化非腫瘤 `PVT` (n=500) | **抗凝治療 (`LMWH / DOAC / VKA`)** vs 不抗凝 | 血管再通 **`OR 3.45`**；**全因死亡率顯著降低 (`HR 0.59`, `p=0.008`)** 且不增曲張出血 | 確立肝硬化 `PVT` 抗凝不僅通血管更能直接降低全因死亡率 |
| **`MELD 3.0` Validation** (2021, *Gastroenterology*) | 美國肝移植等候名單 (n=29,410) | **`MELD 3.0`**（加性別、白蛋白、Cr 上限 3.0）vs `MELD-Na` | 顯著提高 90 天死亡預測力並減少等候名單死亡（特別消除女性劣勢） | 2023 起正式取代 `MELD-Na` 成為現代肝臟移植排序金標準 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【GI】SBP 診斷的腹水 PMN 門檻為何？給予「Day 1 白蛋白 1.5 g/kg ＋ Day 3 1.0 g/kg」最具降死亡率獲益的三項高危檢驗切點為何？ :: A: PMN ≥ 250 cells/mm³（不待培養）。三大高危切點：Cr > 1.0 mg/dL、BUN > 30 mg/dL 或 Total Bilirubin > 4.0 mg/dL！
- Q: 【GI-HRS新制】2024 HRS-AKI 一線給予 Terlipressin + Albumin 時，依 CONFIRM 試驗哪三類病人因極高致命呼吸衰竭風險應避免使用 Terlipressin（改用 ICU Norepinephrine）？ :: A: 1. 靜息血氧 SpO2 < 90% 或體液過載肺水腫者；2. 慢加急性肝衰竭 ACLF Grade 3（≥ 3 器官衰竭）；3. 基準 SCr > 5.0 mg/dL（幾無反應）。
- Q: 【GI-肺肝考點】比較「肝肺症候群 (HPS)」與「門脈肺高壓 (PoPH)」的肺血管機轉與對肝臟移植的決定性差異？ :: A: HPS 為肺內微血管擴張分流，表現坐立呼吸/直立低血氧（氣泡心超延遲 3–6 跳進左心），PaO2 < 60 可加分「優先換肝根治」；PoPH 為肺小動脈收縮重塑 (Group 1 PAH)，若右心導管 mPAP ≥ 45–50 mmHg 為「換肝絕對禁忌」，須先用 PAH 藥物壓至 < 35 才能換肝！
- Q: 【GI-血管肝病】年輕女性無 B/C 肝卻突發右上腹痛、肝腫大與大量腹水，CT 見「尾狀葉代償性肥大」及肝靜脈血栓 (Budd-Chiari)，最常見的潛在血液病與必驗基因突變為何？ :: A: 真性紅血球增多症等骨髓增生性腫瘤 (MPN)，必驗「JAK2 V617F」基因突變（佔近半數 Budd-Chiari，另需查 PNH 與 APS）並立即抗凝與評估 TIPS。

---
**關聯筆記**：[[UGIB_Approach]] ｜ [[Viral_Hepatitis_ALF]] ｜ [[MASLD_Autoimmune_Metabolic_Liver]] ｜ [[AKI_Approach]] ｜ [[Pulmonary_Hypertension]] ｜ [[_GI_MOC]]
