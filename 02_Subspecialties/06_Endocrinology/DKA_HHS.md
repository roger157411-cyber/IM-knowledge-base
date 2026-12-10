---
type: disease
subspecialty: Endo
aliases:
  - DKA
  - HHS
  - Euglycemic DKA
  - ADA 2024
  - Alcoholic Ketoacidosis
  - AKA
  - 糖尿病酮酸中毒
  - 高滲透壓高血糖狀態
tags:
  - board/high-yield
  - on-call
  - Endo
  - ICU
  - senior-im
guideline_version: "ADA / EASD / JBDS / AACE / DTS 2024 Hyperglycemic Crises Consensus"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：DKA / HHS 四大急救支柱與輔助用藥（輸液、胰島素、補鉀、NaHCO3、補磷、抗凝）五大維度比較表"
  - "表 5B：DKA 解除轉接皮下胰島素 (Transition Protocol) 與特殊情境（euDKA / AKA）處置執行表"
  - "表 6A：DKA（輕／中／重）vs HHS vs AKA vs SGLT2i euDKA 生化切點與病生理鑑別表"
---

# 高血糖危象全解析：DKA / HHS (ADA 2024 改版)、逐時補液補鉀協議、euDKA 與 AKA

> **一頁總綱**：**ADA / EASD 2024 共識**做出歷史性修訂——DKA 血糖門檻下修為 **`≥ 200 mg/dL` 或已有糖尿病史（納入 `euDKA`）**、移除 Anion Gap 作為必要條件、改以血中 **`β-OHB ≥ 3.0 mmol/L`** 為主、**暫停胰島素補鉀切點由 `3.3` 提高至 `K+ < 3.5 mEq/L`**、並認可穩定輕中度 DKA 用**皮下速效胰島素**。臨床鐵律：**先補液（首選平衡晶體液 `LR`）→ 驗 `K+ ≥ 3.5` 才開 `IV RI` → 血糖 `< 250` 改掛 `D5W` 護血糖清酮體 → 關機前先打長效 Basal 重疊 `1–2 h`**！

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 ADA / EASD / JBDS / AACE / DTS 2024 診斷與解除標準（必考更新！）
| 項目 | 2009 舊版 ADA 標準 | **🔥 2024 新版國際共識（必背！）** |
| :--- | :--- | :--- |
| **DKA 血糖門檻** | `> 250 mg/dL` | **`≥ 200 mg/dL`（`11.1 mmol/L`）或已有糖尿病史（不限血糖！）** — 正式納入 `SGLT2i euDKA` |
| **DKA 酮體標準** | 尿酮或血酮陽性 | 首選 **血清 `β-hydroxybutyrate (β-OHB) ≥ 3.0 mmol/L`**（若無血酮改尿酮 `≥ 2+`） |
| **DKA 酸中毒定義** | `pH < 7.30` 且 `HCO3 ≤ 18` 且高 AG | **`pH < 7.30` 及／或 `HCO3 < 18 mEq/L`**（**移除 AG 為必要條件**，避開低白蛋白／嘔吐鹼中毒漏診！） |
| **HHS 診斷定義** | 血糖 `> 600` ＋ 有效滲透壓 `> 320` | 血糖 **`≥ 600 mg/dL`** ＋ **有效滲透壓 `> 300 mOsm/kg`（或總滲透壓 `> 320`）** ＋ `β-OHB < 3.0` ＋ `pH ≥ 7.30` ＋ `HCO3 ≥ 15` |
| **暫停胰島素血鉀切點** | `K+ < 3.3 mEq/L` | **提高安全門檻至 `K+ < 3.5 mEq/L`**（先補 `KCl 10–20 mEq/h` 至 `≥ 3.5` 始可啟動胰島素！） |
| **DKA 解除標準** | BG `< 200` ＋ 任兩項 | **`β-OHB < 0.6 mmol/L` 且靜脈 `pH ≥ 7.30`（或 `HCO3 ≥ 18 mEq/L`）**，理想搭配血糖 `< 200 mg/dL` |
| **HHS 解除標準** | 滲透壓恢復與意識清醒 | **有效滲透壓 `< 300 mOsm/kg`** ＋ 尿量 `≥ 0.5 mL/kg/h` ＋ 意識改善 ＋ 血糖 `< 250 mg/dL` |
| **輕中度 DKA 路線** | 一律 ICU `IV RI drip` | **正式認可輕度及部分穩定中度 DKA 於一般病房以「皮下速效胰島素 `q1–2h` ＋ 基礎胰島素」治療！** |

### 1.2 核心換算公式與假陽／假陰干擾因子
1. **校正血鈉 (`Corrected Na`)**：`Measured Na + 1.6 × [(Glucose − 100) / 100]`（血糖 `> 400 mg/dL` 時係數升至 **`2.4`**）→ 用來決定第 2 小時後換 `0.45% NaCl` 或續用等張液。
2. **有效滲透壓 (`Effective Osmolality`)**：`2 × Measured Na + (Glucose / 18)`（**不計 `BUN`**，因尿素自由穿透細胞膜屬無效滲透壓！）。
3. **白蛋白校正陰離子間隙 (`Corrected AG`)**：`AG + 2.5 × (4.0 − Albumin)`；並算 **`Delta-Delta` (`ΔAG / ΔHCO3`)**：`< 1` 合併 NAGMA（如大量 0.9% NaCl 或腹瀉），`> 2` 合併代謝性鹼中毒（劇吐）。
4. ⚠️ **四大生化干擾陷阱**：
   - **尿酮試紙 (`Nitroprusside`) 假陰性／假惡化**：只測 `Acetoacetate`，**測不到佔比 3:1–10:1 的主要酮體 `β-OHB`**！酒精性酮酸 (`AKA`) 常假陰性；且 DKA 治療好轉時 `β-OHB` 氧化回 `Acetoacetate`，導致尿酮反而「越治越濃」！
   - **假性低血鈉**：高血糖吸出細胞內水稀釋血鈉；**嚴禁依未校正 Na 誤判真低血鈉！**
   - **假性高血鉀**：酸中毒（`H+` 換 `K+`）＋ 缺胰島素 ＋ 高滲拖曳使血鉀看似正常或高，實則**全身總鉀短缺 `3–5 mEq/kg`（300–500 mEq）**。
   - **假性肌酸酐升高 / 非特異白血球增多**：`Acetoacetate` 干擾 Jaffé 比色法致 Cr 假高；脫水與兒茶酚胺常使 WBC 升至 `10,000–15,000/μL`（**`> 25,000` 或明顯 Bandemia 必強力追感染！**）；高血糖抑制 Amylase/Lipase 清除可輕升 `< 3× ULN`（未必是胰臟炎）。

---

## §2. 病因、誘因與病生理分型

### 2.1 六大急性誘因（口訣 `6 I's` — 每個病人都要全篩！）
1. **I**nfection（最常見 `30–50%`：肺炎、UTI、蜂窩性組織炎、COVID-19）
2. **I**nsulin omission / Pump failure（停藥、胰島素幫浦堵管、經濟因素 `20–40%`）
3. **I**schemia / Infarction（靜默性心肌梗塞 `Silent MI`、缺血性中風、腸繫膜缺血）
4. **I**ntoxication / Drugs：**`SGLT2i`（`euDKA` 頭號元兇！）**、高劑量類固醇、**ICI 免疫檢查點抑制劑**（暴發性 T1DM）、非典型抗精神病藥（Olanzapine / Clozapine）、Thiazide、酒精、Cocaine
5. **I**nflammation（急性胰臟炎、急性膽囊炎、重大創傷／手術）
6. **I**nitial presentation（新發 T1DM 或 **`Ketosis-Prone T2DM` ["Flatbush Diabetes"]** — 中年肥胖、`GAD65 (−)`、因糖毒性暫時性 β 細胞休克，數週胰島素後可恢復轉口服藥！）

### 2.2 病生理核心：為何 DKA 生酮而 HHS 不生酮？
- **DKA（絕對胰島素缺乏 ＋ 反調節荷爾蒙 [Glucagon / Catecholamine / Cortisol / GH] 飆升）**：
  1. 脂肪組織解除對 **Hormone-Sensitive Lipase (`HSL`)** 抑制 → 大量游離脂肪酸 (`FFA`) 湧入肝臟。
  2. 肝臟高 `Glucagon / Insulin` 比值 → `Malonyl-CoA ↓` → 解除對粒線體 **`CPT-1`** 抑制 → `FFA` 大量 β-氧化生成過量 `Acetyl-CoA` → 合成三大酮體（**`β-OHB` [主要]、`Acetoacetate`、`Acetone`**）→ **HAGMA** ＋ 滲透性利尿（缺水 **`3–6 L`**）。
- **HHS（相對胰島素不足 — 仍有微量殘餘胰島素！）**：
  - 抑制脂肪分解 (`HSL`) 所需胰島素僅為促進周邊葡萄糖攝取的 **`1/10`** → 微量內源胰島素**足以封鎖酮體生成**，卻無法擋住高血糖 → 拖延數日至數週的劇烈滲透性利尿、**極度缺水 (`6–10 L`)**、高血漿有效滲透壓 (`> 300 mOsm/kg`) → 神經意識昏迷與嚴重高凝血血栓風險！
- **必排 Mimickers**：**酒精性酮酸中毒 (`AKA`)**、饑餓性酮酸 (`Starvation ketosis`, `HCO3` 罕低於 `18`)、**毒性醇中毒（Methanol / Ethylene glycol — 高滲透壓差 `Osmolar gap > 10`）**、Salicylate 中毒、乳酸中毒、尿毒症。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **ABC 與意識／體液狀態**：評估呼吸道保護（`GCS ≤ 8` 考慮插管，注意過度換氣 Kussmaul 呼吸勿在插管後調低分鐘通氣量致致命酸中毒惡化！）、脫水徵象（心搏過速、黏膜乾、姿態性低血壓、休克）、體溫（**感染於 DKA 常呈正常或低體溫**因周邊血管擴張！）。
2. **立即床邊檢驗與 12-lead ECG**：
   - **POC 血糖 ＋ POC 血酮 (`β-OHB`)** ＋ **VBG**（與 ABG `pH` 僅差 `0.03`、`HCO3` 差 `1–2`，除非低血氧／休克否則不需反覆動脈穿刺！）。
   - **12-lead ECG**（必做！抓高血鉀尖 T 波／低血鉀 U 波、排除 Silent MI）。
   - 建立**兩條大口徑靜脈管路 (`≥ 18G`)**，抽血送檢同時即開始第 1 公升晶體液！

### Step 2｜核心實驗室與一線影像（15 min – 2 h）
1. **必抽基準生化**：`BMP (Na / K / Cl / HCO3 / BUN / Cr)`、**`Albumin`**（算校正 AG）、`Phosphate`、`Magnesium`、`Serum Osmolality`（算滲透壓差排毒醇）、`Lactate`、`CBC/DC`、`Urinalysis + Culture`、育齡女性必驗 **`Urine β-hCG`**（孕期 DKA 胎兒死亡率高且常呈 `euDKA`！）。
2. **誘因掃描**：`hs-cTn`（胸痛／高齡／風險高者）、`CXR`、`Blood culture × 2`（疑感染）、`HbA1c`（區分長期失控 vs 急性事件）。
3. 🚨 **順序紅線**：**一定要等第一個「實測血清 `K+`」回報（或 VBG 血鉀）確認 `≥ 3.5 mEq/L` 才能啟動胰島素**；**但靜脈補液絕不可等任何抽血結果！**

### Step 3｜動態追蹤時鐘與進階鑑別（> 2 h）
1. **固定監測時鐘**：
   - **POC 血糖**：每 **`1 小時`**（目標降速 **`50–75 mg/dL/h`**）。
   - **`BMP (Na/K/Cl/HCO3/AG)` ＋ `VBG` ＋ `β-OHB`**：每 **`2–4 小時`**直至 DKA/HHS 解除。
   - **尿量 (`UOP`) 與神經學 GCS**：每 **`1–2 小時`**（特別留意 4–12 小時腦水腫警訊）。
2. **出院前病因定型（新發 DKA）**：若表現非典型（中年肥胖無誘因），穩定後加驗 **`GAD65 / IA-2 / ZnT8` 自體抗體 ＋ `C-peptide`** 區分 T1DM vs `Ketosis-Prone T2DM`。

---

## §4. 風險分層與處置決策樹

### 4.1 住院 vs ICU 分流標準（ADA 2024）
- **一般病房（可採 SC Rapid-acting 協議）**：**輕度 DKA**（`pH 7.25–7.30`、`HCO3 15–18`、意識完全清醒 `Alert`、血流動力穩定、無嚴重共病／無懷孕）及部分穩定的中度 DKA。
- **ICU / 加護病房必收指徵**：**重度 DKA**（`pH < 7.0`、`HCO3 < 10`、`β-OHB > 6.0`、嗜睡／昏迷）、**所有中重度 HHS**、血流動力不穩定／需升壓劑、嚴重低血鉀 (`K+ < 3.0`) 或高血鉀心律不整、需機械通氣、懷孕、高齡併心衰／ESRD（須精算防肺水腫）。

### 4.2 床邊逐時搶救決策樹（Four Pillars Clock）
> [!on-call] ADA 2024 DKA / HHS 四大急救支柱時鐘
> 1. **0–1 h｜補液先行 (`Fluid First`)**：首選平衡晶體液 **`LR / Plasma-Lyte 1,000 mL`（`15–20 mL/kg`）** 於第 1 小時輸入（心衰／CKD 減速至 `250–500 mL/h` 並配 POCUS 盯肺 B-lines）。
> 2. **1–2 h｜血鉀煞車線決定胰島素**：
>    - **`K+ < 3.5 mEq/L`** → 🚨 **暫停胰島素！** 先補 `KCl 10–20 mEq/h` 至 `K+ ≥ 3.5`！
>    - **`K+ 3.5–5.0 mEq/L`** → 啟動胰島素 ＋ 每公升點滴加 `20–30 mEq KCl`（守 `K+ 4.0–5.0`）。
>    - **`K+ > 5.0 mEq/L`** → 啟動胰島素，暫不補鉀，每 `2 h` 追 `K+`。
> 3. **1–4 h｜胰島素與維持液切換**：
>    - **DKA**：`IV RI 0.1 U/kg/h`（免常規 bolus；首小時血糖未降 `≥ 10%` 速率加倍）；**HHS**：先補足血管內液體再給半量 **`0.05 U/kg/h`**（嚴控有效滲透壓降速 **`≤ 3–8 mOsm/kg/h`**！）。
>    - 依**校正血鈉**調整維持液（`250–500 mL/h`）：校正 Na 正常/偏高 → 換 `0.45% NaCl`；校正 Na 偏低 → 續用等張 `LR` 或 `0.9% NaCl`。
> 4. **改糖水 (`Dextrose Switch`)**：**DKA 血糖降至 `< 250 mg/dL`**（**HHS `< 250–300 mg/dL`**）→ 改掛含 **`D5W`**（如 `D5 0.45% NaCl`），胰島素減半至 **`0.05 U/kg/h`**，維持血糖 **`150–200` (DKA) / `200–250` (HHS)** 直至完全清酮！（**`euDKA` 從第 1 小時即同步掛 `D5/D10` ＋ `IV RI`！**）
> 5. **關機重疊 (`Overlap`)**：達解除標準（`β-OHB < 0.6` 且 `pH ≥ 7.30` / `HCO3 ≥ 18`）→ 先打皮下長效 `Basal`（`TDD 0.5–0.6 U/kg/d` 取 50%），**續掛 IV RI 重疊 `1–2 小時` 才能關機**！

<figure class="diagram-card">
<svg viewBox="0 0 900 245" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="ADA 2024 DKA逐時補液補鉀胰島素協議與正常血糖DKA及酒精性酮酸AKA鑑別圖解">
  <rect x="0" y="0" width="900" height="245" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 ADA 2024 DKA / HHS 床邊搶救三支柱時鐘 ＆ 正常血糖 DKA / 酒精性酮酸 (AKA) 陷阱圖解</text>
  <g transform="translate(16,38)">
    <rect width="440" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">① 逐時三支柱：1. 晶體液 LR ➔ 2. 血鉀紅線 ➔ 3. 胰島素</text>
    <text x="12" y="42" font-size="10" fill="var(--foreground, #0f172a)">• 輸液：首選 LR 1L/1st hr；血糖降 &lt;250 必加 D5W 糖水維持 150–200 直至清酮！</text>
    <rect x="12" y="52" width="416" height="52" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.12"/>
    <text x="18" y="70" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">🚨 ADA 2024 血鉀煞車線：K⁺ &lt; 3.5 mEq/L 絕對禁止啟動胰島素！</text>
    <text x="18" y="88" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">先補 KCl 10–20 mEq/h 至 ≥3.5；K⁺ 3.5–5.0 每公升加 20–30 mEq；&gt;5.0 暫不補</text>
    <text x="12" y="124" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">• 胰島素：DKA 0.1 U/kg/h（HHS 先補水再 0.05 U/kg/h＋打預防 LMWH 防血栓!）</text>
    <text x="12" y="144" font-size="10" font-weight="700" fill="var(--success, #16a34a)">• 解除關機鐵律 (β-OHB&lt;0.6 且 pH≥7.3)：先打皮下長效 Basal 重疊 1–2h 才能關 IV！</text>
    <text x="12" y="164" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">*pH ≥7.0 禁給 NaHCO3！血磷 ≥1.0 免常規補磷！</text>
  </g>
  <g transform="translate(470,38)">
    <rect width="414" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--warning, #d97706)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--warning, #d97706)">② 兩大酮酸中毒特殊陷阱（Euglycemic DKA vs AKA）</text>
    <rect x="12" y="30" width="390" height="66" rx="5" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.4"/>
    <text x="18" y="48" font-size="10.5" font-weight="800" fill="var(--primary, #2563eb)">● SGLT2i 正常血糖 DKA（血糖僅 160 但 β-OHB &gt;3.0）：</text>
    <text x="18" y="66" font-size="9.5" fill="var(--foreground, #0f172a)">切忌不敢打胰島素！第 1 小時起「同步掛 D5/D10 糖水 ＋ IV RI」關生酮！</text>
    <text x="18" y="82" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">（擇期手術前必停 SGLT2i 3–4 天！）</text>
    <rect x="12" y="106" width="390" height="74" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="18" y="124" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">● 酒精性酮酸中毒 AKA（暴飲後劇吐斷食、高 NADH/NAD⁺）：</text>
    <text x="18" y="142" font-size="9.5" fill="var(--foreground, #0f172a)">酮體 90% 為 β-OHB ➔ 傳統尿酮試紙常「假陰性」（必直接驗血中 β-OHB！）</text>
    <text x="18" y="160" font-size="9.5" font-weight="800" fill="var(--success, #16a34a)">➔ 救命順序：先打 IV Thiamine 再給 D5NS 糖水（免打胰島素防致命低血糖!）</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表

### 表 5A｜DKA / HHS 四大急救支柱與輔助用藥五大維度比較表
| 藥物與精確劑量<br>（起始 → 維持／切換） | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與腎／肝紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **1. 平衡晶體液 (`LR` / `Plasma-Lyte`)**<br>首小時 `1,000 mL` (`15–20 mL/kg`) → 後 `250–500 mL/h`；血糖 `< 250` 換 `D5 0.45% NaCl` | • **所有 DKA / HHS 第 0 分鐘首選復甦液**（不等血檢即開打！）<br>• 校正 Na 低續用等張液，正常/高換 `0.45% NaCl` | • **`SMART/SALT-ED` DKA 亞組** (*JAMA Netw Open* 2020)：比 `0.9% NaCl` **提早 ~4 小時解除 DKA**（`13.0 vs 16.9 h`, `aHR 1.68`）<br>• 大幅減少高氯性 NAGMA | • 內含 `4–5 mEq/L K+`（實證不加重高鉀反因改善酸中毒更快降鉀！）<br>• 監測肺音、I/O 與每 `2–4 h` 校正血鈉 | • **HFrEF / ESRD 無尿洗腎者**：改小量試水 **`250–500 mL`** 並以 POCUS 盯肺水腫<br>• **嚴重腦水腫**（高張需求）改用 `0.9% / 3% NaCl` |
| **2. `IV Regular Insulin (RI)`**<br>• **DKA**：`0.1 U/kg/h`（免常規 bolus）→ 血糖 `< 250` 改 `0.05 U/kg/h` ＋ `D5W`<br>• **HHS**：先補液後 **`0.05 U/kg/h`** | • 確認 **`K+ ≥ 3.5 mEq/L`** 後立即啟動<br>• **重度 DKA (`pH < 7.0`)、HHS、懷孕、休克、無法進食首選** | • 精確逐時滴定（半衰期 `5–7 min`），穩定抑脂解清酮體<br>• 早期加打低量 `SC Glargine 0.15–0.3 U/kg` 可縮短靜脈時間並減反彈 (`Hsia` RCT) | • 誘發**低血鉀**與**低血糖**（每 `1 h` 測血糖，目標降 `50–75 mg/dL/h`）<br>• 停機未重疊皮下 Basal 極易 `1–2 h` 內反彈 DKA | • 🚨 **`K+ < 3.5 mEq/L` 絕對禁啟用！**<br>• 需 ICU / 高護病比監測；`ESRD` 胰島素清除慢，改 `0.05 U/kg/h` 防重度低血糖 |
| **3. 皮下速效胰島素 (`SC Lispro / Aspart`)**<br>首劑 `0.2 U/kg SC` → **`0.1 U/kg q1h`**（或 `0.2 U/kg q2h`）＋ `Basal 0.15–0.3 U/kg` | • **ADA 2024 正式認可**：**輕度及穩定中度 DKA**（`Alert`、無休克、無懷孕、無重度低鉀）於一般病房執行 | • **Umpierrez RCTs & 2022 Kaiser 隊列**：解除時間與 `IV RI` 相當，**減少 ICU 佔床 57% 且不增低血糖** | • 周邊循環極差／休克時吸收不可預測<br>• 仍須每 `1–2 h` 測血糖、`2–4 h` 追 `K+ / VBG`；血糖 `< 250` 同樣換 `D5W` 並減半劑量 | • 🚨 **重度 DKA (`pH < 7.0`)、意識昏迷、休克、懷孕、HHS、ESRD 禁用**（一律走 ICU `IV RI`！） |
| **4. 靜脈補鉀 (`IV KCl`)**<br>• `K+ < 3.5`：`10–20 mEq/h`（暫停 RI）<br>• `3.5–5.0`：`20–30 mEq/L` 輸液<br>• `> 5.0`：暫不補 | • 確認排尿（`UOP ≥ 0.5 mL/kg/h`）且 `K+ ≤ 5.0` 立即啟動<br>• 目標守 **`K+ 4.0–5.0 mEq/L`** | • 彌補全身 `3–5 mEq/kg` 總鉀赤字，預防胰島素驅動鉀進細胞導致致命 VT/VF 猝死 | • 周邊靜脈最高速率 **`≤ 10 mEq/h`**（防靜脈炎）；`> 10–20 mEq/h` 需中央靜脈導管＋心電圖監視器<br>• 每 `2 h` 複檢 `K+` | • 🚨 **無尿 (`Anuria`) 或 `ESRD` 洗腎病人極高風險致高鉀猝死**：非 `K+ < 3.5` 不常規補鉀，若需補減半速率密追 |
| **5. `IV NaHCO3`（重碳酸鈉）**<br>`100 mEq` 稀釋於 `400 mL` 無菌水 `+ 20 mEq KCl` 滴注 `2 h` | • **僅限極重度酸中毒 `pH < 6.9–7.0`**（尤併致命高血鉀或升壓無效休克）<br>• 至 `pH > 7.0` 即停 | • 短期減緩極端酸血症造成的心肌收縮力抑制與兒茶酚胺阻抗 | • **反常性 CSF 酸中毒**、加劇**低血鉀**、左移氧離曲線（組織缺氧）、高鈉容量過荷、延緩酮體清除、**增兒童腦水腫風險** | • 🚨 **`pH ≥ 7.0` 絕對不建議常規使用！**（多個 RCT 證實無存活益處且增併發症） |
| **6. `IV Potassium Phosphate`**<br>`20–30 mEq` 緩慢滴注（`4–6 h`） | • **僅限嚴重低血磷 `< 1.0 mg/dL`**，或合併**心衰、呼吸肌衰竭、橫紋肌溶解、溶血性貧血** | • 補回 ATP 與 `2,3-DPG`，避免脫離呼吸器失敗與溶血 | • 過度補磷結合血鈣致**急性低血鈣手足抽搐**與轉移性鈣化；必同步追 `Ca / Mg` | • 🚨 **血磷 `≥ 1.0 mg/dL` 無症狀者免常規補磷**；`eGFR < 30` 或高鈣血症極慎用 |
| **7. 預防性抗凝 (`LMWH / UFH`)**<br>`Enoxaparin 40 mg SC QD`（`CrCl < 30` 改 `UFH 5,000 U SC q8–12h`） | • **所有中重度 HHS 住院病人**（無活動出血禁忌即啟動！）<br>• 重度 DKA 臥床／高齡者 | • 對抗 HHS 極端高滲高黏滯與內皮損傷誘發之高 VTE（DVT / PE / 腦靜脈血栓）風險 | • 輕微注射瘀青、極少見 HIT（追蹤 PLT） | • 活動性重大出血、`PLT < 50,000`、近期顱內出血禁用；**`CrCl < 30` 禁 Enoxaparin 改 UFH** |

### 表 5B｜DKA 轉接皮下胰島素 (`Transition Protocol`) ＆ 特殊情境 (`euDKA / AKA / 腦水腫`) 執行表
| 特殊臨床情境 | 精準給藥處方與執行切點 | 絕對紅線與避坑要訣 |
| :--- | :--- | :--- |
| **DKA 解除轉接皮下 (`Transition`)** | 1. 達 `β-OHB < 0.6` 且 `pH ≥ 7.30`（或 `HCO3 ≥ 18`）且能進食<br>2. 初用者 **`TDD = 0.5–0.6 U/kg/d`**（50% 長效 Basal / 50% 三餐速效）；或取過去 `6–8 h` 穩定 IV 率推算 `24 h` 量之 **`60–80%`**（原有用藥者續原本適當劑量）<br>3. 打完皮下 Basal 後**續掛 `IV RI` 重疊 `1–2 小時`**再關機 | 🚨 `IV RI` 半衰期僅 `5–7 min`，未重疊直接關機必爆反彈 DKA！<br>✅ 住院早期（`2–6 h` 內）預打低量 `Glargine 0.15–0.3 U/kg` 可大幅降反彈率 |
| **`SGLT2i` 正常血糖 DKA (`euDKA`)** | 第 1 小時起**同步掛 `D5W` 或 `D10W`（`100–150 mL/h`）＋ `IV RI 0.05–0.1 U/kg/h`**，維持血糖 `150–200` 直至 `β-OHB < 0.6` | 🚨 切忌因血糖僅 `150–190` 而不敢打胰島素！<br>✅ **擇期手術前必停 SGLT2i `3–4 天`**（`Ertugliflozin 4d`），急病住院立即停 |
| **酒精性酮酸中毒 (`AKA`)** | **Step 1**：先推 **`IV Thiamine 100–500 mg`** → **Step 2**：給 **`D5NS` 含糖輸液** ＋ 積極補 `K+ / Mg2+ / PO4` | 🚨 **絕不可先給糖水再給 B1**（引爆 Wernicke 腦病變！）；**大多免打胰島素**（補糖即啟動自體胰島素關生酮，亂打反致致命低血糖！） |
| **急性腦水腫 (`Cerebral Edema`)** | 治療後 `4–12 h` 見劇烈頭痛、意識急墜、緩脈高血壓 (`Cushing triad`) → **立即減慢輸液 ＋ 抬頭 `30°` ＋ `IV Mannitol 0.5–1 g/kg`（或 `3% NaCl 5–10 mL/kg`）** | 🚨 **絕不可為了等頭部 CT 延誤降腦壓給藥！**（多見於兒童／年輕人，偶見極重度成人 HHS） |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜DKA（輕／中／重）vs HHS vs AKA vs SGLT2i `euDKA` 生化切點與病生理鑑別表
| 判讀指標 | **輕度 DKA** | **中度 DKA** | **重度 DKA** | **HHS** | **`SGLT2i` `euDKA`** | **酒精性酮酸 (`AKA`)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **血漿葡萄糖 (`mg/dL`)** | `≥ 200` *(ADA 2024)* | `≥ 200` | `≥ 200` | **`≥ 600`** | **`< 200–250`** *(常 130–190)* | 低、正常或 `< 250` |
| **動脈／靜脈 `pH`** | **`7.25–7.30`** | **`7.00–7.24`** | **`< 7.00`** | **`≥ 7.30`** | `< 7.30`（可重度 `< 7.1`） | 變異大（常併吐鹼＋呼鹼呈三重酸鹼！） |
| **血清 `HCO3` (`mEq/L`)** | **`15–18`** | **`10–< 15`** | **`< 10`** | **`≥ 15`** | `< 18` | 明顯下降（`< 18`） |
| **血清 `β-OHB` (`mmol/L`)** | **`3.0–6.0`** | **`3.0–6.0`** | **`> 6.0`** | **`< 3.0`** | **`≥ 3.0`** | **`↑↑↑`**（`β-OHB:AcAc` 高達 **`10:1`**！） |
| **尿酮試紙 (`Nitroprusside`)** | `≥ 2+` | `≥ 2+` | `≥ 2+` | 陰性或微量 | `≥ 2+`（血酮最準） | 🚨 **常假陰性或僅微陽性！** |
| **有效滲透壓 (`mOsm/kg`)** | 變異（多 `< 300`） | 變異 | 變異 | **`> 300`** *(總 `> 320`)* | 正常 | 正常或偏高（若飲酒含乙醇） |
| **意識狀態** | 清醒 (`Alert`) | 清醒／嗜睡 | **木僵／昏迷** | **木僵／昏迷**（滲透壓驅動） | 清醒至嗜睡 | 清醒至躁動（排戒斷/Wernicke） |
| **體液赤字 (`L`)** | `3–4 L` | `4–5 L` | `5–6 L` | **`6–10 L`（最重！）** | `2–4 L`（尿糖持續利尿） | `3–5 L`（劇吐） |
| **核心處置關鍵** | 平衡液＋可採 **`SC` 速效胰島素** | 平衡液＋`IV RI`（穩定可 `SC`） | **ICU**＋平衡液＋`IV RI 0.1` | **ICU**＋積極補液→**`0.05 U/kg/h`**＋**抗凝** | **第 1h 即同步 `D5/D10` ＋ `IV RI`** | **先 `IV Thiamine` 再 `D5NS`**，**免胰島素！** |

*(註：約 `20–30%` 病人同時符合 DKA 與 HHS 條件呈 **`Mixed DKA-HHS`**，按 DKA 流程給 `0.1 U/kg/h` 同時兼顧 HHS 大量補水與抗凝！)*

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：大量 `0.9% NaCl` 灌完 `12 小時` 後，血糖 `175`、校正 `AG` 已降回 `10`、`β-OHB 0.4`，但 `HCO3` 卡在 `15 mEq/L`，於是繼續綁住 `IV RI drip` 甚至加量。**
   - `✅ 正解`：這是大量生理食鹽水（`Cl⁻ 154 mEq/L`）與尿液流失酮體前驅物引起的**醫源性高氯性 `NAGMA`**！只要 **`β-OHB < 0.6` 且校正 AG 閉合**，DKA 實質已解除，應立即轉接皮下胰島素並改用 `LR` 預防。
2. **`🚨 陷阱`：看見病人 `K+ 3.1 mEq/L` 且血糖 `520 mg/dL`、`pH 7.12`，焦急直接推 `IV RI 0.1 U/kg/h` 想先救酸中毒。**
   - `✅ 正解`：**ADA 2024 煞車紅線 `K+ < 3.5 mEq/L` 嚴禁啟動胰島素！** 胰島素會把僅存的細胞外鉀瞬間打入細胞內引發 `Torsades / VF` 猝死；必先補 `KCl 10–20 mEq/h` 爬回 `≥ 3.5` 再啟動胰島素。
3. **`🚨 陷阱`：吃 `Empagliflozin` 的手術後病人出現噁心喘、`pH 7.16`、`AG 22`、`β-OHB 5.4`，但血糖僅 `168 mg/dL`，值班醫師覺得「血糖不高不是 DKA」而不敢打胰島素。**
   - `✅ 正解`：典型 **`SGLT2i` 誘發 `euDKA`**（2024 共識已正式納管！）——尿糖持續排泄掩蓋了高血糖，但體內仍極度缺胰島素狂生酮。必從第 1 小時起**同步掛 `D5/D10` 糖水 ＋ `IV RI`**，用糖水護血糖、靠胰島素關生酮！
4. **`🚨 陷阱`：長期酗酒者暴飲後劇吐斷食 2 天、`AG 26`、`血糖 92`，尿酮試紙僅 `Trace` 就排除酮酸，並直接先掛 `D5NS` 甚至因酸中毒偷打胰島素。**
   - `✅ 正解`：**酒精性酮酸 (`AKA`)** 高 `NADH/NAD+` 比值把 `90%` 酮體轉為尿酮試紙測不到的 **`β-OHB`**（必直接抽血酮！）；救命順序為**「先推 `IV Thiamine 100–500 mg` → 再掛 `D5NS`」**防 Wernicke 腦病變，且**切忌打胰島素**免誘發致命低血糖！
5. **`🚨 陷阱`：DKA `pH 7.08` 病人喘得很厲害，主治未查房前值班醫師「怕太酸」先推 `2 支 NaHCO3`；或見血糖 `185` 就直接關掉 `IV RI` 隔天再打長效胰島素。**
   - `✅ 正解`：**`pH ≥ 7.0` 給 `NaHCO3` 有害無益**（低血鉀、反常 CSF 酸中毒、腦水腫）；**停 `IV RI` 前必先打皮下長效 Basal 並重疊 `1–2 h`**，否則 `5–7 min` 內血中胰島素歸零必瞬間反彈 DKA！
6. **`🚨 陷阱`：HHS 病人血糖 `950 mg/dL`、有效滲透壓 `345`，急著一來就打 `IV RI 0.1 U/kg/h` 加 bolus，且沒開 VTE 預防。**
   - `✅ 正解`：HHS 缺水 `6–10 L`，**單靠靜脈補液血糖就會每小時掉 `75–100 mg/dL`**；過早過高劑量胰島素會讓血管內水分急劇湧回細胞內致休克與腦水腫！必**先補水穩定灌流 → 再以半量 `0.05 U/kg/h` 啟動**（滲透壓降速 `≤ 3–8 mOsm/kg/h`），並給**預防性 `LMWH/UFH`** 防血栓！
7. **`🚨 陷阱`：DKA 病人呼吸深快 (`RR 32`) 且血氧掉需要插管，插管後把呼吸器設成一般成人標準 `RR 14, VT 450 mL`。**
   - `✅ 正解`：DKA 重度酸中毒極度依賴高分鐘通氣量 (`MV 12–18 L/min`) 把 `PaCO2` 吹低至 `15–20 mmHg` 代償！插管後若未匹配其插管前高分鐘通氣量，`PaCO2` 瞬間回升將使 `pH` 暴跌 `< 6.9` 致心跳停止！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`SMART / SALT-ED` DKA Subgroup** (2020, *JAMA Netw Open*) | 172 例急診成人 DKA | 平衡晶體液 (`LR / Plasma-Lyte`) vs `0.9% NaCl` | DKA 解除中位時間 **`13.0 vs 16.9 h`**（`aHR 1.68`, `p = 0.004`）；停胰島素快 **`3.6 h`** | 確立平衡晶體液為 DKA 首選輸液，大幅減少高氯性 NAGMA |
| **`Umpierrez` SC Insulin RCTs** (2004, *Diabetes Care* / *Am J Med*) | 無併發症輕中度 DKA 成人 | 一般病房 `SC Lispro q1–2h` vs ICU `IV RI` | 解除時間 **`10–11 h vs 11 h`**（無差異）；住院費用降 **`39%`**、低血糖相同 | 奠定 ADA 2024 認可穩定輕中度 DKA 走一般病房 SC 協議 |
| **`Kaiser Permanente` SQuID Cohort** (2022, *JAMA Netw Open*) | 7,989 例輕中度 DKA 住院 | 全面推行 `SC Fast-Acting` 協議 vs 傳統 ICU `IV RI` | ICU 入住率大降 **`57%`**（`aIRR 0.43`）、30 天再住院降 **`50%`**，零額外死亡 | 大型真實世界證實 SC 協議安全省床且減併發症 |
| **`Hsia` Early Glargine RCT** (2012, *Diabetes Care*) | 61 例急性 DKA 成人 | 入院 `2 h` 內預打 `SC Glargine 0.2 U/kg` ＋ `IV RI` vs 單用 `IV RI` | 關機後 12h 反彈高血糖 **`33.3% vs 93.5%`**（`p < 0.001`），零嚴重低血糖 | 支持住院早期預打低量長效 Basal 顯著阻斷停機反彈 |
| **`PECARN FLUID`** (2018, *NEJM*) | 1,389 例兒科 DKA | 快速 vs 慢速輸液、`0.9%` vs `0.45% NaCl`（2×2 設計） | 神經惡化（`0.9%`）與臨床腦水腫（`0.9%`）**四組無統計差異** | 推翻「單純補液快慢致腦水腫」舊迷思，聚焦灌流缺血與再灌注機轉 |
| **`Morris` Bicarbonate RCT** (1986, *Ann Intern Med*) | 重度 DKA (`pH 6.90–7.14`) | `IV NaHCO3` vs 無 NaHCO3 | 酸中毒、血糖與酮體回復速度**完全無差異**，但 NaHCO3 組**延遲恢復且增低鉀** | 確立 **`pH ≥ 7.0` 禁給重碳酸鈉**之全球共識紅線 |
| **`Kitabchi` Low-Dose Insulin RCT** (1976, *Ann Intern Med* / 2008 *Diabetes Care*) | 成人 DKA 病人 | `0.1 U/kg/h` 無 Bolus vs 含 Bolus / 高劑量 | 血糖與酮體清除相當，但**免 Bolus 可防滲透壓驟降與低血鉀** | 確立現代標準 **`0.1 U/kg/h` 連續輸注免常規 Bolus** |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Endo-2024新制】ADA/EASD 2024 共識對 DKA 診斷血糖門檻、停胰島素血鉀切點與輕中度 DKA 治療路線做了哪三項重大更新？ :: A: 1. 血糖門檻由 >250 下修為 **≥ 200 mg/dL 或已有糖尿病史（納入 Euglycemic DKA）**；2. 暫停胰島素先補鉀門檻提高至 **K+ < 3.5 mEq/L**；3. 正式認可輕度及穩定中度 DKA 於一般病房使用**皮下速效胰島素 q1–2h + 基礎胰島素**。
- Q: 【Endo-進階】DKA 病人以大量 0.9% NaCl 治療 12 小時後，血糖 180、白蛋白校正 AG 已降至 10、β-OHB 0.4，但 HCO3 仍只有 15 mEq/L，原因是什麼？此時應繼續打 IV 胰島素嗎？ :: A: 這是大量 0.9% NaCl 引起的醫源性高氯性正常陰離子間隙酸中毒 (Hyperchloremic NAGMA)；因酮酸已清除（AG 閉合且 β-OHB < 0.6），DKA 實質已解除，應轉接皮下胰島素而非繼續掛 IV drip！
- Q: 【Endo-進階】SGLT2i 誘發之 Euglycemic DKA（血糖 175 mg/dL、pH 7.18、β-OHB 5.2）第 1 小時處置與傳統 DKA 有何關鍵不同？ :: A: 不可因血糖不高而延遲或省略胰島素！必須從一開始就「同步輸注 D5 或 D10 含糖點滴 ＋ IV 胰島素」，用糖水維持血糖防低血糖，靠胰島素抑制脂解與生酮。
- Q: 【Endo-進階】DKA 治療中，何時才應考慮給予重碳酸鈉 (NaHCO3)？何時才應補充靜脈血磷 (Phosphate)？ :: A: NaHCO3 僅限於 **pH < 6.9–7.0**（pH ≥ 7.0 給予反增低血鉀與腦水腫風險）；血磷僅在 **Phosphate < 1.0 mg/dL** 或合併心衰/呼吸肌無力/溶血時補充。
- Q: 【Endo-進階】為何酒精性酮酸中毒 (AKA) 的尿酮試紙 (Nitroprusside) 常呈現「假陰性」甚至越治療越濃？其核心處置順序為何？ :: A: 酒精代謝產生高 NADH/NAD+ 比值使酮體幾乎全以 β-hydroxybutyrate 存在（BHB:AcAc 達 10:1），而尿酮試紙只能測 Acetoacetate；處置須**先打 IV Thiamine 再給 D5NS 含糖輸液**（多數不需打胰島素！）。
- Q: 【Endo-進階】為何 HHS 病人較 DKA 更強調先積極補液、採較低胰島素起始劑量 (0.05 U/kg/hr) 且務必給予 DVT 預防？ :: A: HHS 缺水極重（6–10 L），單靠補液血糖即會大幅下降，過高胰島素易使滲透壓驟降致腦水腫或低血鉀；且極度高滲透壓造成高凝血狀態，VTE 風險顯著高於 DKA。
- Q: 【Endo-進階】DKA 解除準備停掉靜脈胰島素 (IV RI drip) 時，施打皮下長效基礎胰島素後必須維持 IV RI 重疊 (Overlap) 多久？為何？ :: A: 至少重疊 **1–2 小時**；因靜脈 RI 半衰期僅 5–7 分鐘，而皮下長效胰島素需 1–2 小時才開始起效，直接關機極易引發反彈 DKA。

---
**關聯筆記**：[[Diabetes_Calcium_Bone]] ｜ [[Approach_Hyperkalemia]] ｜ [[Hyponatremia]] ｜ [[ABG_AcidBase_Interpreter]] ｜ [[_Endo_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
