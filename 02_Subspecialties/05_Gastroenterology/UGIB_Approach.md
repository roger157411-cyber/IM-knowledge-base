---
type: disease
subspecialty: GI
aliases:
  - 上消化道出血
  - UGIB
  - Variceal Bleeding
  - Baveno VII
  - Pre-emptive TIPS
  - Carvedilol
  - Forrest Classification
  - Glasgow-Blatchford Score
tags:
  - board/high-yield
  - on-call
  - GI
  - ICU
  - senior-im
  - gold-standard
guideline_version: "ACG 2021, ESGE 2021, Baveno VII Portal Hypertension Consensus, AASLD 2024 Portal HTN & Lau NEJM 2020"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：血管活性藥（Terlipressin vs Octreotide vs Somatostatin）、IV PPI 與 Erythromycin 劑量、使用時機、優缺點與禁忌症比較表"
  - "表 5B：UGIB 止血後抗血小板與抗凝血藥安全重啟時間表"
  - "表 6A：非靜脈曲張（Forrest 分級）vs 靜脈曲張出血輸血門檻（Hb < 7）、內視鏡與 Pre-emptive TIPS 比較表"
  - "表 6B：五大非潰瘍 UGIB 特殊病因（Dieulafoy / AEF / Mallory-Weiss / GAVE vs PHG / Cameron）鑑別表"
---

# 上消化道出血全解析 (UGIB: Non-Variceal & Variceal Bleeding / Baveno VII) `⭐ 小麻風格`

> **一頁總綱**：UGIB（Treitz 韌帶以上）搶救鐵律：**① 復甦優先於半夜急照胃鏡（`Lau NEJM 2020`：非曲張 `6–24h` 即可；疑似曲張 `≤ 12h`）**；**② 限制性輸血 `Hb < 7 g/dL`（目標 `7–9`，僅 ACS `< 8` 或噴血休克例外）**；**③ 懷疑曲張出血不等胃鏡立刻上「血管活性藥 ＋ `Ceftriaxone 1 g QD`」，Child C (10–13) 或 Child B 併活動出血於 `72h` 內做 `Pre-emptive TIPS`**；**④ Baveno VII「Rule of 5」無創篩檢免全面照胃鏡（`LSM ≥ 25 kPa` 直開 `Carvedilol`），且禁常規 FFP、禁 `TXA (HALT-IT)`、二級預防 Aspirin 止血後 `1–3 天` 速復！**

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 解剖定義與生化切點
- **上消化道出血 (`UGIB`)**：出血點位於 **Treitz 韌帶（十二指腸空腸交界）以上**（食道、胃、十二指腸）。
- **核心實驗室線索**：
  - **`BUN / Cr ratio > 20–30`**（mg/dL 單位；敏感度 ~70%、特異度 >90%）：血紅蛋白於上消化道消化吸收產氨轉尿素 ＋ 低血容積致近端小管尿素再吸收增加。
  - ⚠️ **假陰性／假陽性干擾因子**：
    - **急性大出血前 `6–24 小時` 初始 `Hb / Hct` 假性正常**（全血同步流失尚未稀釋，切勿看首抽 `Hb 11` 就低估休克！）。
    - **假性低 BUN/Cr**：肝硬化合成尿素障礙、營養不良；**假性高 BUN/Cr**：脫水、類固醇、高蛋白飲食。
    - **假性黑便 (`Melena`)**：鐵劑、鉍劑 (`Bismuth`)、活性碳（大便潛血陰性）；反之 **約 `15%` 伴隨休克之大量鮮血便 (`Hematochezia`) 實為猛爆 UGIB**！

### 1.2 門脈高壓 (`HVPG`) 與 Baveno VII / AASLD 2024 無創切點（Rule of 5）
- **肝靜脈壓力梯度 (`HVPG = WHVP − FHVP`，正常 `1–5 mmHg`)**：
  - **`≥ 10 mmHg`**：**臨床顯著門脈高壓 (`CSPH`)** — 開始出現靜脈曲張、腹水與失代償（`PREDESCI` 證實 CSPH 即給 `Carvedilol` 防初次失代償）。
  - **`≥ 12 mmHg`**：**靜脈曲張破裂出血門檻**。
  - **`≥ 20 mmHg`**：急性曲張出血極高止血失敗／死亡風險 → **`72h Pre-emptive TIPS` 適應症**。
- **Baveno VII 無創篩檢「Rule of 5」（免全面硬照篩檢胃鏡！）**：
  - **`LSM < 15 kPa` ＋ `PLT > 150,000 /µL`**：排除 CSPH（陰性預測值 `> 90%`）。
  - **`LSM < 20 kPa` ＋ `PLT > 150,000 /µL`**：漏掉需治療高危靜脈曲張機率 `< 5%` → **安全免做篩檢胃鏡**，每年追 VCTE ＋ PLT。
  - **`LSM ≥ 25 kPa`**（肥胖 MASLD 須校正 `ANTICIPATE-NASH` 模型）或 **`LSM 20–24.9 kPa` ＋ `PLT < 150k`**：**無創直接確診 CSPH → 免做胃鏡直接開 `Carvedilol 6.25–12.5 mg/d`** 防首次失代償！（僅無法耐受 NSBB 者才照胃鏡結紮）。

### 1.3 胃靜脈曲張 `Sarin` 分類與風險評分切點
- **`Glasgow-Blatchford Score (GBS)`**（入院前即可算，0–23 分，含 BUN、Hb、SBP、HR、黑便、暈厥、肝病、心衰）：
  - **`GBS = 0–1 分`**（ESGE / ACG 強烈建議）：需內視鏡介入或死亡率 `< 1%` → **直接門診排胃鏡、免住院**。
  - **`GBS ≥ 12 分`**：極高風險，仍依 `Lau 2020` 先復甦再於 `6–24h` 內照胃鏡。
- **胃靜脈曲張 (`Sarin` 分類)**：**`GOV1`**（食道延伸至胃小彎 ~75% → 處置同食道曲張 EVL 或組織膠）；**`GOV2`**（延伸至胃底大彎）與 **`IGV1`**（孤立性胃底靜脈曲張 → **必照 CT 排除脾靜脈栓塞！**）→ 急性止血首選 **組織膠 (`Cyanoacrylate / Glue`)** 或 **EUS-guided Coil + Glue**。

---

## §2. 病因、誘因與病生理分型

- **UGIB 病因分佈**：
  - **非靜脈曲張 (~80–85%)**：**消化性潰瘍 (`PUD`, ~40–50%，#1 病因：`H. pylori` 與 `NSAID/Aspirin`)**、糜爛性胃炎/食道炎 (~15%)、Mallory-Weiss tear (~5–10%)、Dieulafoy lesion (~2%)、上消化道惡性腫瘤、GAVE/PHG、Cameron lesion、主動脈腸道瘻管 (`AEF`)、膽道/胰管出血 (`Hemobilia / Hemosuccus pancreaticus`)。
  - **靜脈曲張 (~10–20%)**：食道靜脈曲張 (`EV`)、胃靜脈曲張 (`GV`)。
- **門脈高壓雙重病生理（直指選藥核心！）**：
  1. **肝內血管阻力大增**：固定結構性纖維化結節 ＋ **動態肝星狀細胞收縮 (`↓NO`、`↑Endothelin-1`)** → **`Carvedilol` 阻斷肝內 `α1` 受體可直接壓降動態阻力**，降 HVPG 威力勝過單純 β 阻斷劑 `Propranolol`！
  2. **內臟動脈血管擴張**：內臟過量 `NO` 致門脈入血量暴增、高輸出低阻力循環 → **急性期用 `Terlipressin / Octreotide` 收縮內臟小動脈**瞬間斷血壓降門脈壓；慢性期靠 **β2 阻斷**使內臟 α 收縮無對抗＋β1 降心輸出。
- **絕對不能漏診的致命偽裝者 (`Mimickers`)**：① **主動脈腸道瘻管 (`AEF`)**（AAA 修補史＋前哨小出血 → **先做 CTA 嚴禁硬插胃鏡！**）；② **孤立性胃底曲張 (`IGV1`)** 背後之**脾靜脈栓塞**（胰臟炎／胰臟癌）；③ **鼻咽／咯血吞入**偽裝吐血。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與復甦（0–15 min）
1. **氣道與雙管路**：大量吐血合併意識不清（HE Grade 3–4）或反覆嗆咳 → **立即氣管插管保護氣道**（防吸入性肺炎窒息！）；立打 **2 條大口徑周邊靜脈 (`≥ 18G`)**，輸入平衡晶體液 (`LR` / `0.9% NaCl`) 穩定灌流。
2. **休克分級與病史關鍵字**：算 **`Shock Index = HR / SBP`**（`> 1.0` 代表嚴重失血休克）；直問 **肝硬化／B/C 肝／酗酒史、AAA 手術史、NSAID / 抗血小板 / DOAC / Warfarin 用藥史**。
3. **風險即時分流**：立算 **`GBS`**（`0–1` 分可門診；`≥ 2` 分住院）；**不建議常規置放鼻胃管 (`NG`) 洗胃**（敏感度低且增食道黏膜傷害）。

### Step 2｜核心實驗室、跨血與內視鏡前用藥（15 min–6 h）
1. **必抽檢驗**：`CBC`（每 `4–6h` 複測 Hb）、`Type & Screen / Crossmatch`、`BUN / Cr`（算 `BUN/Cr > 20–30`）、`LFT / Albumin`、`PT/INR / aPTT`、`Lactate`、**12-lead ECG ＋ `hs-cTn`**（高齡／CAD 失血易誘 Type 2 MI！）。
2. **限制性輸血紅線 (`Villanueva NEJM 2013`)**：
   - 一般與**肝硬化曲張出血**：**`Hb < 7 g/dL`** 才輸 PRBC，目標 **`7–9 g/dL`**（過度輸血推高門脈壓衝破血塊、增死亡率！）。
   - **唯二放寬例外**：合併 **`ACS` 急性冠心症 (`Hb < 8 g/dL`)** 或**活動性噴血休克**（不等 Hb 報告直接啟動大輸血）。
   - **凝血矯正紅線**：Warfarin 危及生命大出血且 `INR > 2.5` 給 **`4F-PCC + IV Vit K 10 mg`**；DOAC 危及生命出血考慮 `Idarucizumab` (Dabigatran) 或 `Andexanet alfa / 4F-PCC`；**🚨 肝硬化病人嚴禁常規輸 FFP / rFVIIa 矯正 INR！**（INR 不反映肝硬化再平衡凝血，狂輸 FFP 只會撐爆門脈壓！）。
3. **不等胃鏡即刻啟動之藥物**：
   - **疑似曲張出血**：① 立即給 **血管活性藥**（`Terlipressin` 或 `Octreotide`）；② 立即給 **預防性抗生素 `Ceftriaxone 1 g IV q24h × 5–7 天`**（顯著降 SBP、再出血與死亡率！）。
   - **疑似非曲張出血**：給 **`IV PPI`**（`Pantoprazole 80 mg IV bolus → 8 mg/hr` 或 `40 mg IV q12h` 間歇給藥，可降內視鏡高危病灶比率）；大量吐血疑胃內積血者，於胃鏡前 **`30–60 分鐘` 給 `IV Erythromycin 250 mg`**（滴注 20–30 min）促胃排空增視野清晰度。

### Step 3｜進階確診、內視鏡與救援順序（6–72 h — 🚨 嚴守順序紅線！）
1. **🚨 疑似 `Aortoenteric Fistula` 順序紅線**：凡有 **AAA 人工血管／支架史** ＋ 吐血／黑便（特別是前哨出血）→ **Step 3a 先照「腹部骨盆 CTA」**，確認無瘻管才做 EGD（直接插胃鏡頂掉主動脈血塊會當場噴血暴斃！）。
2. **胃鏡黃金時限**：
   - **疑似靜脈曲張 (`Baveno VII`)**：復甦穩定後 **`≤ 12 小時`** 完成 EGD ＋ **內視鏡靜脈曲張結紮術 (`EVL`)**（胃底曲張 GOV2/IGV1 打 **Cyanoacrylate 組織膠**）。
   - **非靜脈曲張 (`Lau NEJM 2020`)**：充分復甦後 **`6–24 小時`** 內完成 EGD（僅復甦後仍持續休克不止血才 `< 6h` 急照）；依 **Forrest 分級** 執行**雙重止血**（`Ia/Ib/IIa` 禁單打 Epinephrine，必配止血夾／熱凝）。
3. **高危再出血與頑固出血救援階梯**：
   - **非曲張再出血**：重做 EGD 升級 **`Over-the-Scope Clip (OTSC / 熊掌夾，STING 勝傳統夾)`** 或止血粉 (`TC-325 / Hemospray` 暫時橋接) → 二次內視鏡失敗首選 **放射科經導管動脈栓塞術 (`TAE`)**（死亡率低於開腹手術）。
   - **曲張難治大噴血橋接**：插管保護氣道後置放 **自膨式覆膜金屬支架 (`SX-ELLA Danis Stent`，可放達 `7 天` 優於氣球)** 或傳統 `Sengstaken-Blakemore / Minnesota` 氣球（限 `≤ 24h` 防食道壞死）→ 橋接 **救援 `TIPS`**。
   - **胃潰瘍 (`GU`) 必做追蹤**：急性出血期 **`H. pylori` 檢驗（RUT/UBT/糞便抗原）易假陰性**，若陰性須於停 PPI `≥ 2 週`、停抗生素 `≥ 4 週` 後複檢；所有疑惡性 GU 必於 **`8–12 週` 複照胃鏡切片排胃癌**！

---

## §4. 風險分層與處置決策樹

<figure class="diagram-card">
<svg viewBox="0 0 900 245" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Baveno VII 門脈高壓無創分層與消化性潰瘍 Forrest 分級再出血率圖解">
  <rect x="0" y="0" width="900" height="245" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 Baveno VII 門脈高壓無創分層 (Rule of 5) ＆ 消化性潰瘍 Forrest 分級處置圖解</text>
  <g transform="translate(16,38)">
    <rect width="420" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="21" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">① Baveno VII / AASLD 2024 代償期肝硬化無創決策</text>
    <text x="12" y="46" font-size="11" font-weight="700" fill="var(--success, #16a34a)">• LSM &lt;15 kPa ＋ PLT &gt;150k：排除 CSPH（&gt;90%）</text>
    <text x="12" y="68" font-size="11" font-weight="700" fill="var(--success, #16a34a)">• LSM &lt;20 kPa ＋ PLT &gt;150k：安全免做篩檢胃鏡！</text>
    <text x="12" y="92" font-size="11" font-weight="800" fill="var(--error, #dc2626)">• LSM ≥25 kPa（或 20–25 + PLT &lt;150k）：確診 CSPH！</text>
    <text x="20" y="112" font-size="10.5" fill="var(--foreground, #0f172a)">➔ 直接開 Carvedilol 6.25–12.5 mg/d 防首次腹水/出血！</text>
    <line x1="12" y1="126" x2="404" y2="126" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="146" font-size="10.5" font-weight="700" fill="var(--warning, #d97706)">🚨 急性曲張出血黃金組合（12h 內胃鏡結紮 EVL）：</text>
    <text x="12" y="166" font-size="10.5" fill="var(--foreground, #0f172a)">Hb &lt;7 限制輸血 ＋ Terlipressin/Octreotide ＋ Ceftriaxone</text>
    <text x="12" y="183" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">Child C (10–13) 或 Child B+活動噴血 ➔ 72h Pre-emptive TIPS！</text>
  </g>
  <g transform="translate(450,38)">
    <rect width="434" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.8"/>
    <text x="12" y="21" font-size="12" font-weight="800" fill="var(--error, #dc2626)">② 非靜脈曲張胃鏡時機 (6–24h, Lau 2020) ＆ Forrest 分級</text>
    <rect x="12" y="34" width="410" height="44" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.12"/>
    <text x="20" y="53" font-size="11" font-weight="800" fill="var(--error, #dc2626)">Forrest Ia (噴血) / Ib (滲血) [55%] ＆ IIa (裸露血管) [43%]</text>
    <text x="20" y="70" font-size="10.5" fill="var(--foreground, #0f172a)">➔ 內視鏡雙重止血（禁單打 Epi！必配夾/熱凝）＋ 高量 PPI 72h</text>
    <rect x="12" y="86" width="410" height="38" rx="5" fill="var(--warning, #d97706)" fill-opacity="0.12"/>
    <text x="20" y="103" font-size="11" font-weight="700" fill="var(--warning, #d97706)">Forrest IIb (附著血塊) [22%]：沖洗評估基底止血 ＋ 高量 PPI</text>
    <rect x="12" y="132" width="410" height="48" rx="5" fill="var(--success, #16a34a)" fill-opacity="0.12"/>
    <text x="20" y="151" font-size="11" font-weight="700" fill="var(--success, #16a34a)">Forrest IIc (平坦黑斑) [&lt;10%] ＆ III (乾淨白底) [&lt;5%]</text>
    <text x="20" y="169" font-size="10.5" fill="var(--foreground, #0f172a)">➔ 免做內視鏡止血！改口服每日 1 次 PPI、早進食早出院</text>
  </g>
</svg>
</figure>

### 4.1 住院／ICU 分流與 `72h Pre-emptive TIPS` 黃金決策
> [!on-call] UGIB 住院／ICU 分流與 Baveno VII 黃金時鐘
> 1. **門診直返**：`GBS = 0–1`、無嚴重共病且生命徵象穩定 → 門診排 EGD。
> 2. **ICU 收治門檻**：休克 (`SBP < 90` 或 `Shock Index > 1`)、持續大量吐血／需插管護氣道、肝硬化靜脈曲張大出血、合併 ACS 或多器官衰竭。
> 3. **`Pre-emptive (Early) TIPS` 三大精確指徵（EVL 止血後 `≤ 72h` 內完成，最理想 `≤ 24h`！）**：
>    - **`Child-Pugh Class C (10–13 分)`**（*14–15 分末期肝衰多屬禁忌*）
>    - **`Child-Pugh Class B (8–9 分)` ＋ 內視鏡下活動性出血**
>    - **`HVPG ≥ 20 mmHg`**
>    - *註*：出血誘發之 HE **不是** TIPS 絕對禁忌；真正禁忌為重度心衰、重度肺高壓 (`mPAP > 45 mmHg`)、不可控敗血症或廣泛門脈海綿樣變性。

### 4.2 靜脈曲張初級／次級預防與 `NSBB Window Hypothesis` 停藥紅線
- **初級預防**：CSPH（`LSM ≥ 25 kPa` 或有中大型曲張）首選 **`Carvedilol 6.25 mg QD → 12.5 mg/d`**（無法耐受 NSBB 者改序列 `EVL`；不可併用兩者做初級預防）。
- **次級預防（曾曲張出血存活者）**：**`NSBB (Carvedilol / Propranolol)` ＋ 序列 `EVL`（每 `2–4 週` 至曲張根除）**；胃底曲張 (`GOV2 / IGV1`) 合併胃腎分流者評估 **`BRTO`** 或 **`TIPS`**。
- **🚨 `NSBB Window Hypothesis` — 出現以下任一項立即暫停或減量 NSBB**：
  1. **收縮壓 `SBP < 90 mmHg`**（或 `MAP < 65 mmHg`）
  2. **血清鈉 `Na+ < 130 mEq/L`**
  3. **發生 `AKI / HRS-AKI`**（或急性 SBP 伴低血壓）

---

## §5. 核心用藥比較表

### 表 5A｜血管活性藥（Terlipressin vs Octreotide vs Somatostatin）、IV PPI 與 Erythromycin 比較表

| 藥名與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與腎／肝紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Terlipressin`**<br>*(`Glypressin` — V1 促效)*<br>首劑 `2 mg IV q4h × 48h` → 止血後降 **`1 mg q4h`**（共 `2–5 天`） | • **懷疑靜脈曲張出血立即啟動**（不等胃鏡！）<br>• 歐亞與台灣一線首選 | • 唯一在統合分析單藥證實**降低曲張出血全因死亡率 (`RR 0.66`)** 之血管活性藥<br>• 可間歇 q4h 給藥免占專用滴注幫浦 | • **冠狀動脈／腸繫膜／肢端缺血**、高血壓、心律不整<br>• **嚴重稀釋性低血鈉 (`V2` 殘餘作用 — 每 `12–24h` 必追 `Na+`!)**、腹痛腹瀉 | • 🚨 **冠心症 (CAD/ACS)、周動脈阻塞 (PAD)、嚴重心律不整、懷孕（子宮收縮）絕對禁忌！**<br>• 肺水腫／`SpO2 < 90%` 慎用；腎／肝衰免調量但密追心電圖與 `Na+` |
| **`Octreotide`**<br>*(體抑素類似物)*<br>**`50 mcg IV bolus` → `50 mcg/hr` 連續滴注** × `2–5 天` | • **懷疑曲張出血立即啟動**<br>• **合併 CAD、高齡、高血壓、低血鈉或 PAD 之曲張出血首選！** | • **心血管極安全**（無顯著冠脈／肢端缺血與低血鈉）<br>• 頭對頭 RCT（`Seo Hepatology 2014`）止血率與 5 天存活率**非劣於 Terlipressin** | • 血糖波動（低／高血糖）、噁心、輕微緩脈、膽結石（長期）<br>• 快速耐受性 (`Tachyphylaxis`) 致單用降壓效應稍短，須配 EVL | • 無絕對器官禁忌；腎／肝功能不全**免調劑量**<br>• 須注意 QTc 延長併用藥；須連續 IV pump 輸注防中斷反彈 |
| **`Somatostatin`**<br>*(天然體抑素)*<br>**`250 mcg IV bolus` → `250 mcg/hr`** 連續滴注 × `2–5 天` | • 疑似靜脈曲張出血替代一線（尤其無法用 Terlipressin 時） | • 止血率與 Octreotide / Terlipressin 相當 (`Seo 2014`)<br>• 無全身血管收縮缺血風險 | • 半衰期極短 (`1–3 min`)，**幫浦一斷線門脈壓瞬間反彈**；偶致高血糖與噁心 | • 腎／肝衰免調量；**嚴禁中斷輸注**（換袋須無縫銜接）；懷孕慎用 |
| **`IV PPI`**<br>*(如 `Pantoprazole` / `Esomeprazole`)*<br>• **間歇**：`80 mg bolus` → **`40 mg IV q12h`**<br>• **連續**：`80 mg bolus` → **`8 mg/hr`** × `72h` | • **非曲張高危潰瘍 (`Forrest Ia / Ib / IIa / IIb`) 止血後連打 `72h`**<br>• 胃鏡前可先上降高危徵象；`Forrest IIc/III` 直改 PO QD | • 維持胃內 **`pH > 6`** 防止胃蛋白酶溶解血塊；降再出血 **`~50%`**<br>• **`Sachar JAMA IM 2014`**：**間歇 `40 mg q12h` 非劣於連續 `8 mg/hr`**（省管路與費用！） | • 長期使用增 `C. diff`、低鎂血症、B12 缺乏、骨折與急性間質性腎炎<br>• 曲張出血**無須常規高量 72h IV PPI**（僅 EVL 術後短程降潰瘍） | • **肝／腎衰免調量**<br>• 🚨 `Omeprazole / Esomeprazole` 強抑 `CYP2C19` 避併 `Clopidogrel`（改 **`Pantoprazole`**！）<br>• `Forrest Ia–IIb` 72h 後必續 **PO PPI BID × 11 天**再轉 QD |
| **`IV Erythromycin`**<br>**`250 mg IV` 滴注 `20–30 min`**（胃鏡前 `30–60 min`） | • 疑似**大量新鮮吐血**或胃內大量血塊者，胃鏡前單劑促排空 | • Motilin 受體促效劑：顯著提升胃黏膜視野清晰度、減少二次重照胃鏡與輸血量 | • 腹絞痛、噁心、**`QTc` 延長誘發 TdP**、強 `CYP3A4` 抑制 | • 🚨 **基準 `QTc > 450–500 ms`、併高危延長 QT 藥（Amiodarone/Quinolone）或嚴重低鉀／低鎂絕對禁用！** |

### 表 5B｜UGIB 止血後抗血小板與抗凝血藥安全重啟時間表

| 原使用抗血栓藥 | 急性出血期處置與逆轉紅線 | 安全重啟時間窗<br>（When to Restart） | 核心實證與血栓風險<br>（Pros & Evidence） | 副作用監測與禁忌／特例<br>（Cons & Special Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **一級預防 `Aspirin`** | **立即停用** | **永久停用（不重啟！）** | 出血風險遠大於零實證獲益（`ARRIVE / ASPREE`） | 無須重啟；改控血壓、血脂與糖尿病 |
| **二級預防 `Aspirin`**<br>*(CAD / 缺血中風 / PAD)* | 暫停或低危續用；**絕勿停超過 3–5 天** | **內視鏡止血確認後 `≤ 1–3 天` 立即恢復！** | **`Sung (Ann Intern Med 2010)`**：停 8 週雖略降再出血 (`5.4% vs 10.3%`)，但 **8 週全因死亡率暴增 10 倍 (`12.9% vs 1.3%`!)** | 恢復同時**必終身併用每日 `PPI`**；根除 *H. pylori* |
| **`DAPT` 雙抗**<br>*(近期冠脈支架 `DES`)* | **立即會診心臟科**；**持續 `Aspirin`**，僅短暫暫停 `P2Y12i` | `P2Y12i`（Clopidogrel/Ticagrelor）於止血後 **`≤ 5 天` 內恢復** | 🚨 **同時停雙抗致支架內血栓死亡率高達 `20–45%`！**（尤其置放 `< 1–3 個月` 極高危） | 吃 `Clopidogrel` 必配 **`Pantoprazole`**（避 Omeprazole/Esomeprazole 抑 CYP2C19） |
| **`Warfarin` / `DOAC`**<br>*(非瓣膜性 AF / VTE)* | • **穩定黑便**：停藥待自然代謝（免盲打逆轉劑！）<br>• **危及生命休克**：Warfarin 給 **`4F-PCC + IV Vit K 10 mg`**；Dabigatran 給 **`Idarucizumab 5 g`**；Xa 抑制劑給 `Andexanet` 或 `4F-PCC` | **止血穩定後第 `4–7 天` 重啟**<br>*(延遲 `> 14 天` 中風與死亡暴增！)* | 統合分析重啟抗凝顯著降低血栓 (`HR 0.68`) 與全因死亡 (`HR 0.76`)；`Dabigatran / Rivaroxaban` GI 出血率較高，復發者可考慮轉 **`Apixaban`** | • 🚨 **機械二尖瓣**極高血栓：止血後 **`24–48h` 先以無 bolus `IV UFH` 橋接**再轉回 Warfarin<br>• 重啟期間必長期併用 `PPI` 降 GI 再出血 ~35–50% |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜非靜脈曲張（Forrest Ia–III）vs 靜脈曲張出血（Baveno VII）全維度處置對照表

| 比較項目 | **非靜脈曲張 UGIB (`Forrest Ia / Ib / IIa / IIb`)** | **非靜脈曲張低危 (`Forrest IIc / III`)** | **肝硬化靜脈曲張出血 (`EV / GV` — Baveno VII)** |
| :--- | :--- | :--- | :--- |
| **內視鏡表現與自然再出血率** | `Ia` 噴血 / `Ib` 滲血 (**~55%**)<br>`IIa` 裸露血管 (**~43%**)<br>`IIb` 附著血塊 (**~22%**) | `IIc` 平坦色素黑斑 (**`< 10%`**)<br>`III` 乾淨白底潰瘍 (**`< 5%`**) | 食道曲張活動噴血／白色乳頭栓 (`White nipple`)、胃底曲張 (`GOV2 / IGV1`)；未治 6 週死亡率 **15–20%** |
| **輸血門檻** | **`Hb < 7 g/dL`**（目標 `7–9`；ACS 改 `< 8`） | **`Hb < 7 g/dL`** | **嚴格 `Hb < 7 g/dL`**（目標 `7–9`，防過輸爆門脈壓！）；**禁常規 FFP 矯正 INR** |
| **內視鏡前藥物** | **`IV PPI`** ± 胃鏡前 `IV Erythromycin 250 mg` | 標準口服 `PPI` | 立即 **血管活性藥 (`Terlipressin / Octreotide` × 2–5d)** ＋ **`Ceftriaxone 1 g IV QD × 5–7d`** |
| **胃鏡黃金時限** | **`6–24 小時`**（`Lau NEJM 2020`；休克不止血才 `< 6h`） | `6–24 小時`（`GBS 0–1` 門診做） | **`≤ 12 小時`**（復甦穩定後） |
| **內視鏡止血與術後處置** | **雙重止血**（`Epi` 禁單用，必配止血夾／雙極熱凝；`IIb` 沖洗評估基底）＋ **高量 `IV PPI 72h`** → 再出血用 **`OTSC` / `TAE`** | **免內視鏡止血！** 直接轉每日 1 次口服 PPI、當天進食早出院 | EV 首選 **`EVL` 結紮**；GOV2/IGV1 打 **`Cyanoacrylate` 組織膠 / EUS-Coil**；難治放 **`Danis Stent`** 橋接 TIPS |
| **進階介入與次級預防** | 根除 *H. pylori*（陰性停藥複檢）、避 NSAID（必需改 `COX-2i + PPI`）、GU `8–12w` 複照胃鏡 | 同左 | **Child C (10–13) 或 Child B+活動出血 / HVPG ≥ 20 → `72h Pre-emptive TIPS`**；長期 **`Carvedilol + 序列 EVL`** |

### 表 6B｜五大非潰瘍 UGIB 特殊病因鑑別表

| 特殊病因 | 經典臨床線索與好發族群 | 關鍵解剖位置與內視鏡／影像特徵 | 決定性診斷與處置鐵律 |
| :--- | :--- | :--- | :--- |
| **`Dieulafoy Lesion`** | **無痛性突發大量鮮血吐血**，常反覆出血才被抓到 | 胃底近端小彎側（食道胃交界下方 `6 cm` 內）異常粗大黏膜下動脈穿出，**周圍黏膜完全正常無潰瘍** | 內視鏡直接**止血夾 (`Hemoclip / OTSC`)** 或結紮（必要時血管栓塞 TAE） |
| **主動脈腸道瘻管 (`AEF`)** | **曾接受腹主動脈瘤修補術 (`AAA graft / EVAR`)** ＋ 先前有一次自限小量「**前哨出血 (`Herald bleed`)**」 | 最常侵犯 **十二指腸第三部**（緊貼腹主動脈前方） | 🚨 **先照腹部 `CTA`（嚴禁盲插胃鏡頂掉血塊致當場噴血暴斃！）** → 急會血管外科急診手術！ |
| **`Mallory-Weiss Tear`** | 劇烈乾嘔、酗酒嘔吐、孕吐後吐鮮血 | 食道胃交界 (`GEJ`) 遠端食道／近端胃黏膜**縱向線狀撕裂** | **`> 90%` 自行止血**；僅活動性噴血／滲血時夾止血夾，給短期 PPI |
| **`GAVE` (西瓜胃) vs `PHG` (門脈高壓性胃病)** | **GAVE**：慢性缺鐵貧血、與 **硬皮症 (`CREST`) / 肝硬化 / CKD** 相關<br>**PHG**：門脈高壓肝硬化慢性滲血 | **GAVE**：**胃竇 (`Antrum`)** 放射狀鮮紅條紋如西瓜皮<br>**PHG**：**胃底／胃體 (`Fundus/Body`)** 蛇皮樣馬賽克網紋 | **GAVE 對降門脈壓 (`NSBB / TIPS`) 完全無效** → 須靠內視鏡 **氬氣電漿凝固 (`APC`)** 或 RFA！<br>**PHG 對 `NSBB / TIPS` 有效！** |
| **`Cameron Lesions`** | **大型食道裂孔疝氣 (`Hiatal hernia`)** 合併慢性缺鐵性貧血 | 橫膈裂孔壓迫胃黏膜處呈現線狀糜爛／潰瘍 | 長期每日 **`PPI` ＋ 補鐵**（反覆頑固出血才手術修補疝氣） |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：高風險非靜脈曲張 UGIB (`GBS ≥ 12`) 剛到急診尚未輸血復甦，就半夜 2 點急衝做 `< 6h` 胃鏡。**
   - `✅ 正解`：**`Lau et al. (NEJM 2020)`** 證實 `< 6h` 緊急胃鏡 30 天死亡率並不優於 `6–24h`（`8.9% vs 6.6%`），過早插鏡反增復甦不足風險；非曲張應先完成輸液／限制性輸血／PPI 復甦再於 `6–24h` 內照鏡（唯有復甦後持續休克大噴血例外；靜脈曲張則維持 `≤ 12h`）。
2. **`🚨 陷阱`：肝硬化曲張出血抽血 `INR 2.6`、`Hb 7.8`，立刻狂輸 4 袋 FFP 矯正 INR 再輸 2 袋 PRBC 把 Hb 拉到 `10`。**
   - `✅ 正解`：**雙重致命錯誤！** ① `Baveno VII` 明確反對常規輸 FFP/rFVIIa（肝硬化屬再平衡凝血，狂輸血漿只會撐爆門脈壓）；② `Villanueva (NEJM 2013)` 證實嚴格限制性輸血 **`Hb < 7`（目標 `7–9`）** 顯著降低 6 週死亡率與再出血！
3. **`🚨 陷阱`：急性消化道大出血常規開立高劑量 `IV Tranexamic Acid (TXA)` 想要輔助止血。**
   - `✅ 正解`：**`HALT-IT` (Lancet 2020, n=12,009)** 證實 TXA 完全不降 GI 出血死亡率 (`4% vs 4%`)，反而顯著增加**靜脈血栓栓塞 (`VTE, RR 1.85`) 與癲癇 (`RR 1.73`)**，現代指引強烈反對用於急性 GI 出血！
4. **`🚨 陷阱`：冠心症裝過支架或長期吃二級預防 `Aspirin` 的病人，潰瘍止血後怕再出血直接停 `Aspirin` 1–2 個月。**
   - `✅ 正解`：**`Sung (Ann Intern Med 2010)`** 證實停 Aspirin 8 週使 8 週全因死亡率暴增 **10 倍 (`12.9% vs 1.3%`)**！二級預防 Aspirin 須於止血後 **`≤ 1–3 天`** 恢復並併用 PPI；DAPT 更是**絕對不可同時停雙抗**！
5. **`🚨 陷阱`：曾開過腹主動脈瘤 (`AAA`) 手術的阿伯主訴昨晚吐一小口血今天穩定，按常規先排胃鏡。**
   - `✅ 正解`：此為典型**主動脈腸道瘻管 (`AEF`) 前哨出血 (`Herald bleed`)**！直接插胃鏡可能頂開十二指腸第三部血塊引爆瞬間致命大噴血，**第一步必先做腹部骨盆 `CTA`！**
6. **`🚨 陷阱`：肝硬化併腹水吃 `Carvedilol` 出現 `SBP 84 mmHg`、`Na+ 126 mEq/L` 與 `Cr` 升至 `2.1`，怕靜脈曲張破裂堅持續吃 `Carvedilol`。**
   - `✅ 正解`：觸發 **`NSBB Window Hypothesis`** 三大警訊（`SBP < 90`、`Na+ < 130`、發生 `AKI/HRS`），此時 NSBB 壓垮心輸出反致腎衰竭與死亡，**必須立即暫停或減量**！
7. **`🚨 陷阱`：急性潰瘍出血做胃鏡時快速尿素酶 (`RUT`) 陰性，就直接宣告病人沒有幽門桿菌不再追蹤。**
   - `✅ 正解`：急性出血血液鹼化＋使用 PPI 會使 RUT／UBT／糞便抗原高度**假陰性（高達 `20–30%`）**！初測陰性者須於**停 PPI `≥ 2 週`、停抗生素 `≥ 4 週`** 後複檢確認，免得潰瘍反覆再出血！
8. **`🚨 陷阱`：把胃竇紅條紋的西瓜胃 (`GAVE`) 當作門脈高壓性胃病 (`PHG`) 去安排 `TIPS` 降壓。**
   - `✅ 正解`：`GAVE` 好發**胃竇**，對 NSBB 與 TIPS **完全無效**（須做內視鏡 `APC` 燒灼）；`PHG` 好發**胃底**呈蛇皮狀，才對 NSBB / TIPS 有反應！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`Villanueva` Transfusion RCT** (2013, *NEJM*) | 嚴重急性 UGIB（n=921，含 31% 肝硬化） | 限制性輸血 (`Hb < 7`) vs 寬鬆輸血 (`Hb < 9`) | 6 週存活 **`95% vs 91%`** (`HR 0.55`, `p=0.02`)；再出血 **`10% vs 16%`**（肝硬化獲益最大） | 確立全體 UGIB **`Hb < 7`** 限制性輸血黃金標準 |
| **`Lau` Urgent EGD Trial** (2020, *NEJM*) | 高風險急性 UGIB (`GBS ≥ 12`, n=516) | 緊急胃鏡 (`< 6h`) vs 早期胃鏡 (`6–24h`) | 30 天死亡 **`8.9% vs 6.6%`** (`HR 1.35`, `p=0.34`, NS)；再出血 `10.9% vs 7.8%` | 終結非曲張 UGIB 半夜急照迷思：**先復甦，`6–24h` 內照鏡即可** |
| **`HALT-IT`** (2020, *Lancet*) | 急性上／下消化道大出血 (n=12,009) | 高劑量 `IV TXA 1g + 3g/24h` vs 安慰劑 | 出血死亡 **`4% vs 4%`** (`RR 0.99`)；**VTE `0.8% vs 0.4%` (`RR 1.85`)**、癲癇 `RR 1.73` | **明確禁用 `TXA`** 於急性消化道出血 |
| **`García-Pagán` Early TIPS** (2010, *NEJM*) & **Meta-analysis** (*Lancet GH* 2021) | 肝硬化 Child C (10–13) 或 Child B+活動曲張出血 | **`72h Pre-emptive TIPS`** vs 藥物+序列 EVL | 1 年存活率 **`86% vs 61%`** (`p < 0.001`)；免再出血 **`97% vs 50%`** | 確立 Baveno VII 高危曲張出血 **`72h Pre-emptive TIPS`** 降死亡標準 |
| **`PREDESCI`** (2019, *Lancet*) | 代償期肝硬化合併 `CSPH` (`HVPG ≥ 10`) (n=201) | **`NSBB` (`Propranolol` / `Carvedilol`)** vs 安慰劑 | 失代償或死亡 **`16% vs 27%`** (`HR 0.51`, `p=0.041`, `NNT ≈ 9`) | 推動 Baveno VII 在無創確診 `CSPH` (`LSM ≥ 25`) 時**直開 `Carvedilol` 防首次失代償** |
| **`Sung` Aspirin Restart RCT** (2010, *Ann Intern Med*) | 需二級預防 Aspirin 之潰瘍出血止血後 (n=156) | 立即續用 `Aspirin 80 mg + PPI` vs 停藥 8 週 | 30 天再出血 `10.3% vs 5.4%`；但 **8 週全因死亡 `1.3% vs 12.9%` (`HR 0.20`!)** | 确立二級預防 Aspirin 止血後 **`≤ 1–3 天` 速復**免死於心血管事件 |
| **`STING`** (2018, *Gastroenterology*) | 復發性嚴重非曲張潰瘍出血 (n=66) | **`OTSC` 熊掌夾** vs 傳統經鏡通道止血夾 | 持續出血率 **`15.2% vs 57.6%`** (`p=0.001`)；臨床止血成功 **`84.8% vs 42.4%`** | 確立 **`OTSC`** 為頑固／再出血潰瘍內視鏡救援首選 |
| **`Sachar` Intermittent PPI Meta** (2014, *JAMA Intern Med*) | 高危潰瘍出血 (`Forrest Ia–IIb`) 止血後 | **間歇 `IV/PO PPI`** vs 連續 `80 mg + 8 mg/hr` | 7 天再出血 **`RR 0.72`**（完全非劣於連續滴注！） | 允許改用 **`Pantoprazole 40 mg IV q12h`** 簡化病房醫囑 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【GI-進階】依 Lau et al. (NEJM 2020) 隨機試驗，高風險上消化道出血 (GBS ≥ 12) 於 6 小時內緊急胃鏡相較 6–24 小時內早期胃鏡，何者死亡率較低？靜脈曲張出血胃鏡時限又是幾小時？ :: A: 非靜脈曲張 UGIB 在 6 小時內緊急胃鏡「並不優於」6–24 小時內胃鏡（先充分復甦再於 24 小時內完成 EGD）；但疑似肝硬化靜脈曲張出血依 Baveno VII 仍建議於 12 小時內完成 EGD。
- Q: 【GI-進階】依 Baveno VII 共識，哪兩類肝硬化食道靜脈曲張出血病人即使初次 EVL 止血成功，仍應於 72 小時內安排 Pre-emptive TIPS？ :: A: 1. Child-Pugh Class C (10–13 分)；2. Child-Pugh Class B (8–9 分) 合併內視鏡下活動性出血（或 HVPG ≥ 20 mmHg）。
- Q: 【GI-進階】肝硬化併腹水病人長期服用 Carvedilol，出現哪三項「Window Hypothesis」警訊時必須暫停或減量 NSBB？ :: A: 1. 收縮壓 SBP < 90 mmHg (或 MAP < 65)；2. 血清鈉 < 130 mEq/L；3. 發生急性腎損傷 (AKI / HRS)。
- Q: 【GI-進階】曾接受腹主動脈瘤支架/移植術 (AAA repair) 病人出現一次小量吐血（「前哨出血」）後暫時止血，最應先安排胃鏡還是腹部 CTA？為何？ :: A: **立即安排腹部 CTA 排除主動脈腸道瘻管 (Aortoenteric fistula，常侵犯十二指腸第三部)**！若直接做胃鏡可能將止血血塊頂落引發瞬間致命大噴血。
- Q: 【GI-進階】HALT-IT 大型隨機試驗 (Lancet 2020) 對急性腸胃道出血使用高劑量 IV Tranexamic Acid (TXA) 的核心結論為何？ :: A: 無法降低出血相關死亡率，反而顯著增加靜脈血栓栓塞 (VTE, RR 1.85) 與癲癇風險，故不建議用於急性 GI 出血。
- Q: 【GI-進階】冠心症次級預防長期服用 Aspirin 的病人發生消化性潰瘍出血 (Forrest IIa) 並完成內視鏡止血後，應停用 Aspirin 多久？為什麼？ :: A: 應於 1–3 天內儘速恢復；Sung 等 RCT 證實長期停用 Aspirin 雖略降再出血，但會導致 8 週全因死亡率暴增約 10 倍。
- Q: 【GI-進階】比較西瓜胃 (GAVE) 與門脈高壓性胃病 (PHG) 的內視鏡好發位置與對 TIPS/NSBB 治療反應的關鍵差異？ :: A: GAVE 好發於**胃竇**（與硬皮症/肝硬化相關），**對 TIPS 與 NSBB 無效**，須靠內視鏡 APC 燒灼；PHG 好發於**胃底**（蛇皮狀），對降門脈壓治療 (NSBB / TIPS) 有效。
- Q: 【GI-進階】胃鏡發現孤立性胃底靜脈曲張 (IGV1) 且無明顯肝硬化徵象，必須優先安排腹部 CT 排除什麼局部病因？ :: A: 脾靜脈栓塞 (Splenic vein thrombosis，導致左側節段性門脈高壓)，常見於慢性胰臟炎、胰臟假性囊腫或胰臟癌。

---
**關聯筆記**：[[Cirrhosis_Complications]] ｜ [[PUD_H_pylori]] ｜ [[Acute_Pancreatitis]] ｜ [[Viral_Hepatitis_ALF]] ｜ [[_GI_MOC]]
