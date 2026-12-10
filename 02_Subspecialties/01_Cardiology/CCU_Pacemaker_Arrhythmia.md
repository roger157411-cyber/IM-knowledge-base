---
type: disease
subspecialty: CV
aliases:
  - Temporary Pacemaker
  - TVP
  - TCP
  - Pacemaker Troubleshooting
  - Oversensing
  - Undersensing
  - Failure to Capture
  - AV Block
  - Wide Complex Tachycardia
  - VT Storm
  - Brugada Criteria
  - Torsades de Pointes
  - VANISH2
  - 暫時性心律調節器
  - 寬QRS心搏過速
  - 心室頻脈風暴
tags:
  - board/high-yield
  - on-call
  - CV
  - CCU
  - senior-im
  - gold-standard
guideline_version: "2022 ESC VA/SCD, 2023 HRS Physiological Pacing, VANISH2 (NEJM 2024 / JACC 2026)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：急性心律不整靜脈用藥（Amiodarone / Procainamide / Lidocaine / Propranolol / MgSO4 / Isoproterenol / Atropine）比較表"
  - "表 6A：暫時節律器 (TVP) 三大故障排錯 ＆ AV Block 分級與 PPM 適應症表"
  - "表 6B：寬 QRS 心搏過速（單形 VT vs SVT w/ Aberrancy vs AF+WPW vs 多形 VT/TdP）鑑別表"
---

# CCU 核心：暫時性節律器調校、房室阻斷、寬 QRS 與 VT 風暴 (Pacemaker & WCT)

> **一頁總綱**：半夜 CCU 兩大心電圖急症速解——① **TVP 調校鐵律**：`Sensitivity (mV)` **數值越「小」越敏感**（`Oversensing` 沒打釘子 → **調高 `mV`**／切 `VOO`；`Undersensing` 亂打釘子 `R-on-T` → **調低 `mV`**；`Failure to capture` 有釘子沒 QRS → **拉高 `Output mA`**＋查 `K+`/導線！）；磁鐵貼 `PPM` 切 `VOO/DOO`，貼 `ICD` **僅關電擊不改起搏**！② **寬 QRS 規則心搏過速**：有 MI／結構病 **`> 85–90%` 是 VT**（禁 `Verapamil/Diltiazem`！）；**不規則極快寬 QRS (`AF + WPW`) 禁 `ABCD + Amiodarone`**！**`VANISH2` (NEJM 2024)** 確立缺血性 VT 第一線導管電燒勝抗心律不整藥（`HR 0.75, NNT 11`）！

---

## §1. 定義、分類與具體診斷 Cut-off

- **TVP 兩大旋鈕安全設定切點**：
  - **`Output (mA)`**：測試最低能抓到 QRS 之 `Capture Threshold`（通常 `< 1–2 mA`）→ 設為閾值 **`2–3 倍`**（常規 `5 mA`；急症未測先開 **`10–20 mA`** 保命）。
  - **`Sensitivity (mV)`**：🚨 **數值越小 (如 `1 mV`) ＝ 圍牆越矮 ＝ 越敏感**；數值越大 (`10 mV`) ＝ 越遲鈍（轉到底變非同步 `VOO/DOO`）。測得 `Sensing Threshold` 後設為 **`1/2` 值**（常規 `2–3 mV`）。
- **寬 QRS 心搏過速 (`WCT`) 與電氣風暴切點**：
  - **`WCT`**：`HR > 100 bpm` 且 `QRS ≥ 120 ms`。
  - **`VT Electrical Storm`**：**24 小時內發生 `≥ 3 次`** 獨立持續性 VT（`≥ 30 秒` 或需治療終止）或 ICD 適當電擊。
  - **`Torsades de Pointes (TdP)`**：多形性 VT（QRS 軸繞基線扭轉）合併基線 **`QTc > 500 ms`**（多為 Pause-dependent 觸發）。
- **AV Block 與生理性起搏切點**：`1° AVB` (`PR > 200 ms`)；`Mobitz I` (PR 漸長掉拍，AV node)；`Mobitz II` (PR 固定突掉拍，His-Purkinje — **不論症狀 Class I PPM**！)；`3° CHB`（完全房室分離）。預期心室起搏 **`> 20–40%`** 併輕中度 EF 降 → 優先 **`CRT` 或左束支起搏 (`LBBAP`)** 防起搏器心肌病變 (`PICM`)。

---

## §2. 病因、誘因與病生理分型

- **高度 AV Block 必排可逆病因（裝永久 PPM 前先排除！）**：**高血鉀 (`K+ > 6.0`)**、**急性下壁 MI**（RCA 供 AV node 90%，窄 QRS 逸搏多數日內自癒免急裝 PPM！）、藥物過量（`β-blocker` / `Non-DHP CCB` / `Digoxin` / `Amiodarone`）、甲狀腺低下、Lyme disease、感染性心內膜炎（主動脈瓣根部膿瘍新發 AVB＝急刀指徵！）。
- **單形性 VT vs 多形性 VT 病生理**：
  - **單形性 VT**：陳舊心肌梗塞疤痕周邊形成固定折返迴路（`Re-entry`）→ 交感風暴火上加油！
  - **正常 QTc 多形性 VT**：**急性心肌缺血**為頭號元兇 → 急做心導管！
  - **長 QTc 多形性 VT (`TdP`)**：早期後去極化 (`EAD`) — 誘因包括低血鉀、低血鎂、緩脈、延長 QT 藥物（`Amiodarone` / `Sotalol` / `Haloperidol` / `Quinolone` / `Macrolide` / `Ondansetron`）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–5 min）
1. **血流動力學判定**：休克 (`SBP < 90`)、意識改變、急性肺水腫或胸痛 → **WCT 立即同步雙相電擊 (`100–200 J`)；無脈 VT/VF 立即非同步去顫；症狀性緩脈立即 `IV Atropine 1 mg`（Mobitz II/CHB 寬 QRS 效差，直接貼 `TCP`！）**。
2. **磁鐵 (`Magnet`) 急救判讀**：貼在 **`PPM`** → 切非同步 `VOO/DOO (85–100 bpm)` 救 Oversensing 停頓；貼在 **`ICD`** → **只關電擊／ATP** 救導線斷裂不當電擊，**不改緩脈起搏**！

### Step 2｜12-lead ECG 秒殺定位與急檢（5–30 min）
1. **規則 WCT 確診 VT 三大工具**：① 找 **AV Dissociation / Capture beat（窄奪獲） / Fusion beat（混血融合）**（特異度 `≈ 100%`！）；② **Brugada 四步驟**（胸前無 RS / `RS > 100 ms` / AV 分離 / 形態學）；③ **Vereckei `aVR` 四步驟**（起始 R 波 / 起始 r 或 q `> 40 ms` / 起始負波頓挫 / `Vi/Vt ≤ 1` → 任一即 VT！）。
2. **不規則 WCT 警訊**：`HR > 200`、QRS 寬窄不一 → 立即辨識 **`AF + WPW`** vs 多形性 VT！
3. **急抽血液**：`K+`（目標拉高至 **`> 4.0–4.5`**）、`Mg2+`（目標 **`> 2.0`**）、`Ca2+`、`hs-cTn`、ABG、Digoxin 濃度。

### Step 3｜根治缺血、交感阻斷與電燒評估（> 1 h）
1. 正常 QTc 多形性 VT 或新缺血單形 VT → 緊急冠脈攝影（CAG）再灌流。
2. 缺血性心肌病變合併 ICD 與 VT → 依 **`VANISH2`** 評估早期／一線**導管電燒 (`Catheter Ablation`)**。

---

## §4. 風險分層與處置決策樹（VT Storm 四階梯 ＆ TVP 波形圖解）

- **Monomorphic VT 電氣風暴四階梯處置**：
  1. **不穩電擊 ＋ 強補電解質**（`K+ > 4.0–4.5`, `Mg2+ > 2.0`）；關閉 ICD 不必要之過度低閾值電擊並調優 ATP。
  2. **強效交感阻斷 ＋ 靜脈抗心律不整**：首選非選擇性 **`Propranolol`**（同時阻 β1+β2 勝 `Metoprolol`！）＋ **`IV Amiodarone`**（疑急性缺血加 **`IV Lidocaine`**）。
  3. **頑固風暴三連擊**：① **深度鎮靜＋氣管插管 (`Propofol/Midazolam`)** 切斷中樞交感風暴；② **左側星狀神經節阻斷 (`Stellate Ganglion Block`)**；③ **緊急導管電燒** 或 `VA-ECMO` 橋接！
- **後天長 QT `TdP` 頑固復發**：`IV MgSO4 2g`（血鎂正常也必打！）＋ 停所有 QT 延長藥 ＋ 補鉀 `> 4.5` → 仍反覆發作立即提心率至 **`90–110 bpm`** 縮短 QT（**暫時性 `Overdrive Pacing (TVP)`** 或無缺血者給 **`IV Isoproterenol`**！🚨 先天性 LQT 禁用 Isoproterenol）。

<figure class="diagram-card">
<svg viewBox="0 0 900 320" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="節律器三大故障與心室頻脈融合波 ECG 圖解">
  <rect x="0" y="0" width="900" height="320" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 暫時性節律器 (TVP) 三大故障條帶 ＆ VT 鐵證（房室分離／奪獲波／融合波）圖解</text>
  <g transform="translate(16,36)">
    <rect width="868" height="62" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="18" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">① Failure to Capture（有釘子沒 QRS）→ 拉高 Output (mA↑)、查 K⁺/導線移位</text>
    <path d="M 18 46 L 78 46 L 78 18 L 78 46 L 86 24 L 98 56 L 112 46 L 128 34 L 146 46 L 238 46 L 238 18 L 238 46 L 398 46 L 398 18 L 398 46 L 558 46 L 558 18 L 558 46 L 566 24 L 578 56 L 592 46 L 610 34 L 628 46 L 740 46" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.2"/>
    <circle cx="238" cy="18" r="3.5" fill="var(--error, #dc2626)"/>
    <circle cx="398" cy="18" r="3.5" fill="var(--error, #dc2626)"/>
    <text x="248" y="34" font-size="11" font-weight="700" fill="var(--error, #dc2626)">空包彈 Spike（無寬 QRS！）</text>
  </g>
  <g transform="translate(16,106)">
    <rect width="868" height="62" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="18" font-size="11.5" font-weight="700" fill="var(--warning, #d97706)">② Oversensing / Failure to Pace（太敏感誤把雜訊/T波當R波 → 停頓無釘子）→ 調高 mV 變鈍／切 VOO！</text>
    <path d="M 18 46 L 68 46 L 68 18 L 68 46 L 76 24 L 88 56 L 102 46 L 120 32 L 138 46 L 240 46 L 246 40 L 252 50 L 258 41 L 264 49 L 270 46 L 560 46 L 560 18 L 560 46 L 568 24 L 580 56 L 594 46 L 740 46" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.2"/>
    <text x="278" y="38" font-size="11" font-weight="700" fill="var(--error, #dc2626)">肌電/電燒雜訊抑制發電 → 危險長 Asystole 停頓！</text>
  </g>
  <g transform="translate(16,176)">
    <rect width="868" height="62" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="18" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">③ Undersensing（太遲鈍沒看到自跳 R 波 → 亂打釘子在 T 波上引爆 VF！）→ 調低 mV 變敏感！</text>
    <path d="M 18 46 L 72 46 L 80 24 L 88 52 L 96 46 L 122 32 L 132 32 L 132 14 L 132 48 L 146 22 L 160 56 L 174 20 L 188 56 L 202 22 L 216 54 L 230 24 L 246 54 L 262 24 L 460 46" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.2"/>
    <circle cx="132" cy="14" r="4" fill="var(--error, #dc2626)"/>
    <text x="280" y="42" font-size="11" font-weight="800" fill="var(--error, #dc2626)">🚨 R-on-T Spike 直接誘發心室顫動 (VF)！</text>
  </g>
  <g transform="translate(16,246)">
    <rect width="868" height="62" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="18" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">④ 寬 QRS 確診 VT 三大黃金鐵證：AV Dissociation ＋ Capture Beat（窄奪獲）＋ Fusion Beat（混血融合）</text>
    <path d="M 18 46 L 38 22 L 58 56 L 78 46 L 98 22 L 118 56 L 138 46 L 158 22 L 178 56 L 202 46 L 210 38 L 222 46 L 228 20 L 234 52 L 240 46 L 274 46 L 288 26 L 302 52 L 316 46 L 338 22 L 358 56 L 378 46" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.3"/>
    <text x="206" y="33" font-size="10.5" font-weight="800" fill="var(--success, #16a34a)">Capture (窄)</text>
    <text x="276" y="33" font-size="10.5" font-weight="800" fill="var(--warning, #d97706)">Fusion (半寬)</text>
    <text x="410" y="44" font-size="11" font-weight="700" fill="var(--foreground, #0f172a)">特異度 ≈100% 確診 VT！（嚴禁給 Verapamil / Diltiazem）</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表（使用時機・優缺點・禁忌症全展開）

### 表 5A｜急性心律不整靜脈急救藥物比較表

| 藥物與標準靜脈劑量 | 最適使用時機（When to Start） | 核心優勢（Pros） | 缺點與監測（Cons & Monitoring） | 絕對禁忌與紅線（Contraindications） |
| :--- | :--- | :--- | :--- | :--- |
| **`IV Procainamide`**<br>`20–50 mg/min` *(上限 `17 mg/kg`)* → `1–4 mg/min` | • **穩定單形性 VT（`PROCAMIO` 轉律勝 Amiodarone！）**<br>• **穩定 `AF + WPW` 首選！** | 同時阻斷副傳導路與心室折返；轉律率高且快 | 降壓、延長 QRS/QTc（QRS 增 `> 50%` 或低血壓即停）；腎衰累積活性代謝物 `NAPA` | 🚨 **重度 HFrEF 休克、嚴重低血壓、長 QT / TdP、SLE 禁用！** |
| **`IV Amiodarone`**<br>`150 mg/10m` → `1 mg/m ×6h` → `0.5 mg/m` | • **HFrEF 合併單形 VT / VT 風暴**一線主力<br>• 頑固 VF/pVT ACLS (`300 mg` → `150 mg`) | 幾乎無負性肌力、洗腎免調量、防 VT 復發強 | 單次轉律較慢、靜脈溶劑可降壓、靜脈炎；長期系統毒性 | 🚨 **絕對禁用於 `AF + WPW`（阻 AV node 誘 VF!）與長 QT `TdP`！** |
| **`IV Lidocaine`**<br>`1–1.5 mg/kg` → `1–4 mg/min` | **急性心肌缺血誘發之 VT / VF**（Class Ib 專攻缺血心肌！） | 幾乎不降血壓、不延長 QT，對缺血組織選擇性高 | CNS 神經毒性（口周麻木、耳鳴、嗜睡、癲癇）；肝衰／心衰減量 | 對非缺血慢性疤痕 VT 效較差；重度心傳導阻斷慎用 |
| **`Propranolol`**<br>`40 mg PO q6h`（或 IV `1–3 mg`） | **VT 電氣風暴交感阻斷首選**（優於選擇性 `Metoprolol`！） | 同時阻斷 **β1 + β2** 強力壓制心室交感風暴 | 低血壓、緩脈、誘發支氣管痙攣 | 濕冷休克、重度未控氣喘、高度 AV block 禁用 |
| **`IV MgSO4`**<br>`2 g IV` 10–15 分鐘慢推 | **所有 `Torsades de Pointes (TdP)` 第一線首選（血鎂正常也給！）** | 立即穩定心肌膜電位抑制 EAD，安全起效快 | 過快致潮紅/低血壓；重度腎衰防高血鎂（追深腱反射！） | 重症肌無力慎用；對正常 QT 單形 VT 無效 |
| **`IV Isoproterenol`**<br>`2–10 mcg/min` | **後天性長 QT 頑固 `TdP`** 提心率至 `90–110 bpm` 橋接（無 TVP 時） | 快速提心率縮短 QT 終止 Pause-dependent TdP | 增心肌耗氧、降 DBP、誘發缺血 | 🚨 **急性心肌缺血與先天性長 QT (`cLQTS`) 絕對禁用！** |
| **`IV Atropine`**<br>`1 mg IV q3–5m` *(上限 `3 mg`)* | 症狀性竇緩、**`Mobitz I` 或下壁 MI AV nodal block** | 阻迷走神經、快速恢復 AV 結傳導 | 劑量過小 (`< 0.5 mg`) 偶致悖論緩脈 | 🚨 **`Mobitz II` / 寬 QRS `3° AVB`（His-Purkinje 以下）無效甚至反惡化！** 心臟移植去神經心臟完全無效！ |

---

## §6. 診斷／故障鑑別比較表

### 表 6A｜TVP 三大故障排錯 ＆ AV Block 分級與 PPM 指徵

| 類別／故障 | 關鍵 ECG 特徵 | 背後原因 | 立即處置 / PPM 指徵 |
| :--- | :--- | :--- | :--- |
| **`Failure to Capture`** | 有 Pacing spike，後面**沒寬 QRS** | 導線移位、**高血鉀**、酸中毒、MI、Output 太低 | **拉高 `Output (mA ↑` 至 20)**、查接線與 **`K+`/ABG**、備 TCP |
| **`Oversensing` (Failure to Pace)** | 該打釘子卻**沒打（危險長停頓）** | **`mV` 設太小（太敏感）** 把 T 波／雜訊誤當 R 波 | **調高 `mV` 變遲鈍**；危急直接切 **`VOO / DOO`**！ |
| **`Undersensing` (Failure to Sense)** | 沒看到自跳 R 波，**亂打釘子在 T 波 (`R-on-T`!)** | **`mV` 設太大（太遲鈍）** 或導線接觸差 | **調低 `mV` 變敏感**；自體心跳夠穩時暫降 Rate 防 VF |
| **`2° Mobitz Type I`** | PR 漸長掉拍（AV Node，多窄 QRS） | 下壁 MI、迷走張力、藥物 | 多可逆、對 **`Atropine` 有反應**；無症狀不需 PPM |
| **`2° Mobitz Type II` / `3° CHB`** | PR 固定突掉拍 / 完全房室分離（His-Purkinje） | 傳導系統退化、前壁 MI、高鉀、IE 膿瘍 | 🚨 **對 Atropine 常無效！排可逆因後不論症狀皆 `Class I PPM`！** |

### 表 6B｜寬 QRS 心搏過速 (`WCT, QRS ≥ 120 ms`) 四大鑑別表

| 類型 | 節律與心率 | 核心 ECG 辨識特徵 | 首選治療與絕對禁忌 |
| :--- | :---: | :--- | :--- |
| **單形性 `VT`** | 規則 `140–220` | 結構心臟病 `>85–90%`；**AV 分離 / Capture / Fusion**；`Brugada` / `Vereckei aVR` 陽性 | 不穩電擊；穩定 `Procainamide` / `Amiodarone`；🚨 **禁 `Verapamil / Diltiazem`！** |
| **`SVT w/ Aberrancy`** | 規則 `150–220` | 年輕無結構病、既有完全一致之 LBBB/RBBB 形態、無 AV 分離 | 迷走刺激 → `Adenosine`（若不確定一律當 VT！） |
| **`AF + WPW` (Pre-excited AF)** | **極度不規則 `HR > 200`!** | **QRS 寬窄不一**、可見 Delta 波（極易誤認多形性 VT！） | 不穩電擊；穩定 **`IV Procainamide`**；🚨 **絕禁 `ABCD + Amiodarone`！** |
| **多形性 `VT` (`TdP` vs 缺血)** | 不規則 `> 200` | QRS 軸不斷翻轉；量基線 **`QTc > 500`**（TdP）vs **正常 QTc**（急性缺血） | TdP：`IV MgSO4 2g`＋`K+ > 4.5`＋Overdrive Pacing；正常 QT：急導管＋BB/Amio/Lido |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：見到 TVP `Oversensing`（沒打釘子心跳停頓），直覺把 `Sensitivity (mV)` 往下調想讓它更敏感。**
   - `✅ 正解`：`mV` 越小越敏感！`Oversensing` 是**太敏感**誤判雜訊抑制發電，必須**調高 `mV`（拉高圍牆變遲鈍）**或直接切 `VOO`！
2. **`🚨 陷阱`：ICD 病人發生導線斷裂不當電擊，貼上磁鐵後擔心他的心臟會停止起搏（變沒心跳）。**
   - `✅ 正解`：磁鐵貼在 **ICD** 上**只會關閉電擊與 ATP，完全不影響原本的緩脈起搏功能**！貼在 **PPM** 才會切換為固定心率 `VOO/DOO`。
3. **`🚨 陷阱`：急診見到不規則極快寬 QRS (`HR 230`, `AF + WPW`)，打 `IV Amiodarone` 或 `IV Diltiazem` 想幫忙降心跳。**
   - `✅ 正解`：**`ABCD + Amiodarone`**（Adenosine、BB、CCB、Digoxin、Amiodarone）阻斷 AV node 後會迫使所有心房脈衝狂衝副傳導路徑，**瞬間誘發致命 `VF`！** 穩定唯一首選 `IV Procainamide`（不穩立即電擊）。
4. **`🚨 陷阱`：70 歲陳舊 MI 病人出現規則寬 QRS (`HR 170`)，心想「血壓還 110 很穩應該是 SVT 合併傳導異常」，直接打 `IV Verapamil`。**
   - `✅ 正解`：結構性心臟病＋規則 WCT **`> 85–90%` 就是 VT**！給 Verapamil/Diltiazem 會因擴血管＋負性肌力瞬間致休克與 VF 猝死！不確定一律當 VT！
5. **`🚨 陷阱`：下壁 STEMI 合併 `3° AV Block`（窄 QRS 逸搏），當天就急著安排裝永久心律調節器 (`PPM`)。**
   - `✅ 正解`：RCA 供 AV node，下壁 MI 的 CHB 多屬缺血水腫可逆性，常於**再灌流後數天至 1 週內自行恢復**，先用 TVP 過渡觀察即可（反之**前壁 MI 併 Mobitz II/CHB** 代表廣泛中膈壞死，預後極差需永久 PPM！）。
6. **`🚨 陷阱`：後天長 QT 反覆 `TdP` 病人血鎂報告 `2.1 mg/dL` 正常，就跳過不打 `IV MgSO4`。**
   - `✅ 正解`：`IV MgSO4 2 g` 透過抑制心肌細胞鈣內流與 EAD 發揮藥理穩膜作用，**不論血清鎂高低均為 TdP 第一線必打！**

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`VANISH2`** (NEJM 2024 / JACC 2026) | 缺血性心肌病變併 ICD 與 VT | **第一線導管電燒** vs `Sotalol / Amiodarone` | 死亡/VT 風暴/ICD 電擊 **`50.7% vs 60.6%` (`HR 0.75, NNT 11`)** | 缺血性 VT 可直接選**導管電燒作第一線** |
| **`PROCAMIO`** (EHJ 2017) | 血流穩定單形性 VT | `IV Procainamide` vs `IV Amiodarone` | 40 分鐘轉律 **`67% vs 38%`**，嚴重不良事件更少 (`9% vs 41%`) | 穩定單形 VT（無重度心衰）首選 `Procainamide` |
| **`Chatzidou VT Storm`** (JACC 2018) | ICD 患者 VT 電氣風暴 | 非選擇性 **`Propranolol`** vs `Metoprolol`（併 IV Amio） | `Propranolol` 終止風暴速度與復發率顯著大勝 (`HR 0.37`) | VT 風暴交感阻斷**首選非選擇性 `Propranolol`** |
| **`ALPS`** (NEJM 2016) | 院外頑固 VF/pVT 心跳停止 | `Amiodarone` vs `Lidocaine` vs 安慰劑 | 目擊倒下亞組兩藥皆提高出院存活率且彼此等效 | ACLS 頑固 VF/pVT 兩藥並列 |
| **`BLOCK-HF` / `MELOS`** | AVB 需高比例起搏併輕中度 EF↓ | **`CRT` / `LBBAP`** vs 傳統右室心尖起搏 | 顯著降低心衰住院、死亡與起搏器心肌病變 (`PICM`) | 2023 HRS / 2026 ESC 推動生理性起搏 (`LBBAP/CRT`) |
| **`SAVER` / 星狀神經節登錄** | 頑固 VT 電氣風暴 | **左側星狀神經節阻斷 (`SGB`)** | 24–72 小時內 VT/VF 負荷驟降 **`> 80–90%`** | 確立 SGB 為頑固 VT 風暴關鍵床邊救援橋接 |

---

## 🃏 內專與 CCU 實戰閃卡 (Anki Export Ready)
- Q: 【CCU-TVP】暫時性節律器 (TVP) 的 Sensitivity 設 1 mV 與 10 mV 哪一個比較「敏感」？出現「Oversensing (沒打釘子心跳停頓)」與「Undersensing (亂打釘子 R-on-T)」分別該往哪個方向調 mV？ :: A: 數值越「小」(1 mV) 越敏感！Oversensing (太敏感誤判雜訊) 應「調高 mV」讓它變遲鈍（急症切 VOO）；Undersensing (太遲鈍看不到自體 R 波) 應「調低 mV」讓它變敏感！
- Q: 【CCU-裝置】將磁鐵 (Magnet) 貼在「永久心律調節器 (PPM)」與「體內去顫器 (ICD)」上，產生的效應有何完全不同？ :: A: 貼在 PPM 會切換為「非同步固定心率起搏 (VOO/DOO)」；貼在 ICD「只會暫停電擊/ATP 治療」（用來制止不當電擊），完全不改變緩脈起搏模式！
- Q: 【CCU-WCT】看到不規則寬 QRS 心搏過速（心率 > 200 bpm、QRS 寬窄不一，懷疑 AF + WPW 預激）時，哪五大類藥物絕對禁用？首選治療為何？ :: A: 絕對禁用所有 AV node blocker：Adenosine、β-blocker、Non-DHP CCB、Digoxin、Amiodarone（會迫使電衝動全走副傳導路徑引發 VF！）。首選同步電擊或 IV Procainamide / Ibutilide。
- Q: 【CCU-VT Storm】Monomorphic VT 電氣風暴首選哪一種 β-blocker（優於 Metoprolol）？VANISH2 (NEJM 2024) 試驗對缺血性心肌病變併 VT 的第一線策略給出什麼結論？ :: A: 首選非選擇性 β-blocker「Propranolol」（同時阻斷 β1+β2 壓制交感風暴優於選擇性 β1 阻斷劑）。VANISH2 證實第一線導管電燒較 Sotalol/Amiodarone 顯著降低死亡/ICD 電擊/VT 風暴複合終點 (51% vs 61%, HR 0.75)。
- Q: 【CCU-TdP】後天性長 QT 引發反覆 Torsades de Pointes，給了 IV MgSO4 2g 且補鉀 > 4.5 後仍一直復發，下一步縮短 QT 的最有效處置為何？ :: A: 提高心率至 90–110 bpm 以縮短心室復極時間：執行暫時性「Overdrive Pacing (TVP)」或給予 IV Isoproterenol（無心肌缺血者）。

---
**關聯筆記**：[[Atrial_Fibrillation]] ｜ [[ACS_STEMI_NSTEMI]] ｜ [[Heart_Failure_HFrEF]] ｜ [[CCU_Hemodynamics_Aline]] ｜ [[_CV_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
