---
type: disease
subspecialty: Chest
aliases:
  - ARDS
  - Global Definition of ARDS
  - Mechanical Ventilation
  - Peak Pressure
  - Plateau Pressure
  - Driving Pressure
  - Auto-PEEP
  - Prone Positioning
  - PROSEVA
  - Weaning
  - RSBI
  - 急性呼吸窘迫症候群
  - 呼吸器設定
  - 壓差判讀
tags:
  - board/high-yield
  - on-call
  - Chest
  - CCU
  - ICU
  - senior-im
  - gold-standard
guideline_version: "2024 New Global Definition of ARDS, ATS 2024 ARDS & ESICM 2023 Guidelines"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：ARDS 依 P/F 分級之肺保護通氣、PEEP、俯臥 (PROSEVA) 與 VV-ECMO (EOLIA) 啟動門檻與輔助藥物五大維度比較表"
  - "表 5B：拔管前 SBT / RSBI / Cuff-leak 與拔管後支持 (HFNC vs NIV) 比較表"
  - "表 6A：呼吸器模式 (VC / PC / PRVC / PSV) 比較與吸氣暫停 Ppeak vs Pplat 故障排除表"
  - "表 6B：ICU 四大呼吸器人機不同步 (Patient–Ventilator Dyssynchrony) 波形排錯表"
---

# ARDS 與侵襲性機械通氣實戰全解析 (ARDS & Mechanical Ventilation) `⭐ 小麻風格 v2`

> **一頁總綱**：**2024 全球新版 ARDS 定義**打破 2012 Berlin 限制——正式納入**非插管 `HFNC ≥ 30 L/min`**、**`SpO2/FiO2 ≤ 315`（限 `SpO2 ≤ 97%`）**與**肺部超音波 (`Lung Ultrasound`)**。ICU 值班核心四鐵律：① 高壓警報 `30 秒` 按 `Inspiratory Hold` 拆 **`Ppeak − Pplat`**；② 肺保護 **`VT 6 mL/kg PBW` ＋ `Pplat ≤ 30` ＋ `ΔP < 15 cmH2O`**；③ **`P/F < 150`** 早期每日俯臥 **`≥ 16 h` (`PROSEVA`, NNT ≈ 6)**；④ **`HFNC` 必追 `ROX Index`** 切忌延誤插管引爆 `P-SILI`，拔管高危族群**立即預防性接力 `NIV + HFNC`**。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 2024 全球新版 ARDS 定義 (New Global Definition of ARDS) vs 2012 Berlin
| 評估面向 | 舊版 Berlin (2012) | **2024 全球新定義（內專與重症必考！）** | 干擾因子與臨床陷阱 |
| :--- | :--- | :--- | :--- |
| **發病時序與排除** | 已知誘因 **`≤ 7 天`** 內新發／惡化；非單純心衰或體液過載完全解釋 | 維持相同（可用床邊 TTE / POCUS 排除純心因性肺水腫） | 高度注意**心衰併 ARDS 可同時共存**；心超正常 EF 不排除高充盈壓 HFpEF |
| **影像學條件** | 雙側不透明浸潤（僅限 CXR 或 CT） | **正式納入肺部超音波 (`Lung Ultrasound`)**：雙側多發 B-lines（`≥ 3` 條/肋間）＋實變／肋膜線不規則 | 單張仰臥 AP CXR 判讀間一致性差；肥胖與皮下氣腫會干擾 LUS |
| **呼吸支持門檻** | 必須插管或 `NIV / CPAP ≥ 5 cmH2O`（HFNC 無法診斷！） | **新增「非插管 ARDS (`Non-intubated ARDS`)」**：包含 **`HFNC ≥ 30 L/min`** 或 `NIV / CPAP ≥ 5 cmH2O`；資源受限地區免 PEEP/氧流量下限 | 避免為了「湊定義」而過度延誤或提早插管；仍須嚴密追蹤 `ROX Index` |
| **氧合指標分級** | 僅用 ABG `PaO2 / FiO2 (P/F)` | **正式納入 `SpO2 / FiO2 (S/F)`（嚴格前提：`SpO2 ≤ 97%`！）**：<br>• **輕度 (Mild)**：`200 < P/F ≤ 300` 或 **`235 < S/F ≤ 315`**<br>• **中度 (Moderate)**：`100 < P/F ≤ 200` 或 **`148 < S/F ≤ 235`**<br>• **重度 (Severe)**：`P/F ≤ 100` 或 **`S/F ≤ 148`** | 🚨 **假高／假低干擾**：① `SpO2 > 97%` 處於氧合曲線平坦段，**禁算 `S/F`**！② 深膚色、周邊低灌流、指甲油、CO/變性血紅素 (`MetHb`) 均會使 `SpO2` 失真，重症仍應以 ABG `P/F` 確認！ |

### 1.2 核心呼吸力學計算公式與具體切點
- **預測體重 (`PBW` — 決定 `VT` 的唯一基準，絕非實際體重！)**：
  - 男性：`50 + 2.3 × (身高 inch − 60)` 或 `50 + 0.91 × (身高 cm − 152.4)`
  - 女性：`45.5 + 2.3 × (身高 inch − 60)` 或 `45.5 + 0.91 × (身高 cm − 152.4)`
- **氣道阻力壓差**：`Ppeak − Pplat` 正常 **`< 5 cmH2O`**（`> 5–10` ＝ 氣道阻力暴增）。
- **靜態順應性 (`Cstat`)**：`VT / (Pplat − Total PEEP)`，正常 `50–100 mL/cmH2O`；重度 ARDS 常 `< 30 mL/cmH2O`。
- **驅動壓 (`Driving Pressure`, `ΔP`)**：`Pplat − Total PEEP`，目標 **`< 15 cmH2O`**（Amato *NEJM* 2015 最強獨立預後指標）。
- **`Auto-PEEP` (`Intrinsic PEEP`)**：按 `Expiratory Hold` 得 `Total PEEP − Set PEEP`，理想 `0 cmH2O`。

---

## §2. 病因、誘因與病生理分型

- **肺內直接損傷 (Direct / Pulmonary ARDS)**：細菌／病毒性肺炎（最常見 ~40–50%，含流感／COVID-19）、胃內容物吸入（`Aspiration`）、肺挫傷、溺水、吸入性煙霧／毒氣、脂肪栓塞。
- **肺外間接損傷 (Indirect / Extrapulmonary ARDS)**：肺外敗血症（第二常見）、急性重症胰臟炎、嚴重多發創傷、大量輸血／**`TRALI`**（輸血後 `≤ 6 h` 非心因性肺水腫，無高 CVP/BNP 區別於 `TACO`！）、體外循環術後、藥物毒物（Paraquat、Amiodarone、ICI）。
- **🚨 絕對不能漏診的 ARDS 偽裝者 (ARDS Mimics — 需完全不同處置！)**：
  1. **心因性肺水腫 / SCAPE / 急性二尖瓣腱索斷裂**：床邊 TTE 查 `LVEF`、`E/e'`、急性重度 MR；給利尿劑＋血管擴張／NIV。
  2. **瀰漫性肺泡出血 (`DAH`)**：ANCA 血管炎 / Goodpasture / SLE → BAL 越沖越紅，需脈衝類固醇＋血漿置換。
  3. **急性嗜伊紅球性肺炎 (`AEP`)**：近期開始吸菸／電子菸 → BAL **`Eosinophils > 25%`** → 類固醇 `48 h` 戲劇性好轉！
  4. **間質性肺病急性惡化 (`AE-IPF`) / 機化性肺炎 (`COP`) / 癌性淋巴管炎 (`Lymphangitic carcinomatosis`)**。
- **核心病生理（「嬰兒肺 Baby Lung」概念）**：肺泡微血管內皮＋第一型上皮細胞破壞 → 富含蛋白水腫液淹沒肺泡＋表面張力素失活 → 依重力分層為**背部塌陷分流區 (Shunt)** 與**腹側僅存 20–30% 可通氣「嬰兒肺」**。若給正常成人 `VT 10–12 mL/kg` 會造成殘存肺泡**容積傷 (`Volutrauma`)、氣壓傷 (`Barotrauma`)、反覆開合剪力傷 (`Atelectrauma`) 與細胞激素風暴 (`Biotrauma`)**；未插管病人劇烈吸氣負壓同樣誘發**自發性呼吸肺損傷 (`P-SILI`)**！

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **氧合與呼吸功評估**：立即測 `SpO2`、呼吸頻率 `RR`、輔助肌使用／奇異呼吸（胸腹反向運動）、意識狀態；若已使用 `HFNC`，計算 **`ROX Index = (SpO2 / FiO2) / RR`**。
2. **立即床邊雙重點 POCUS（Lung + Focused Cardiac）**：
   - **Lung POCUS**：確認雙側瀰漫 B-lines ＋ 實變（排除單側氣胸 `No lung sliding + Barcode sign` 或大量胸水）。
   - **TTE**：快篩 `LVEF`、重度瓣膜逆流、`IVC` 充血度、RV 擴大 (`D-shaped LV`)，鑑別心因性肺水腫與急性 PE。
3. **若已插管且出現高壓警報 / 血氧驟降（`DOPES` 30 秒排錯）**：**D**isplacement（退管／滑入右主支氣管）、**O**bstruction（痰堵／咬管）、**P**neumothorax（張力氣胸）、**E**quipment（管路積水／脫接）、**S**tacking（`Auto-PEEP` 立即**斷開管路 5–10 秒放氣**！）→ 立即按 **`Inspiratory Hold 0.5–1 s`** 拆解 `Ppeak` vs `Pplat`！

### Step 2｜核心實驗室與一線影像（1–24 h）
1. **ABG（必算 `P/F ratio` 與 `A-a gradient`）＋ `Lactate`** ＋ 2 套血培養 ＋ 痰液／氣管抽吸液培養 ＋ 呼吸道多重病毒 PCR（流感／COVID-19／RSV）＋ 尿液肺炎鏈球菌／退伍軍人菌抗原。
2. **鑑別心因與器官衰竭檢驗**：`NT-proBNP`、`hs-cTn`、CBC（查血小板/凝血 DIC）、BMP、LFT、Lipase（排胰臟炎）、Procalcitonin。
3. **CXR（必核對 ETT 尖端位置：氣管隆突 `Carina` 上方 `3–5 cm`！）** 與 12-lead ECG。

### Step 3｜進階確診與病因定型（> 24 h 或警訊觸發 — 🚨 嚴守順序紅線！）
1. **無明確感染源或 48–72 h 對抗生素無反應 → 先做薄切 `Chest CT` 再做支氣管鏡 `BAL`**：
   - CT 排除未見之肺膿瘍、包裹性膿胸、PE (`CTPA`)、纖維化背景 (`AE-IPF`)。
   - **BAL 關鍵送檢**：細胞分類（**`Eos > 25%` ＝ AEP**；越沖越紅＋含鐵血黃素巨噬細胞 ＝ **DAH**）、PJP PCR、`Galactomannan`（排流感 IAPA）、分枝桿菌／病毒 PCR。
2. **懷疑自體免疫／血管炎偽裝者**：先補驗 `ANCA (PR3/MPO)`、`Anti-GBM`、`ANA/dsDNA`、肌炎抗體（`MDA5` 極易暴發性 ARDS！）。
3. **肺可復張性 (`Recruitability`) 測試**：調升 `PEEP` `2–4 cmH2O` 後重測 **`ΔP = Pplat − PEEP`**：若 **`ΔP` 下降**且氧合升 → 屬可復張肺泡；若 **`ΔP` 上升**或血壓掉 → 代表過度撐脹 (`Overdistension`)，立即調回低 PEEP！

---

## §4. 風險分層與處置決策樹

### 4.1 非插管呼吸支持：`HFNC` (`ROX Index`) vs `NIV` 與插管紅線
> [!on-call] 急性低血氧呼吸衰竭分流黃金時鐘
> 1. **純低血氧型（肺炎／早期非插管 ARDS）**：首選 **`HFNC`**（起始 `Flow 50–60 L/min`、`FiO2` 調至 `SpO2 92–96%`，`FLORALI` 降插管與 90 天死亡！）。
> 2. **必追 `ROX Index` 時鐘（切忌延誤插管 > 48 h 引發 `P-SILI`！）**：
>    $$\text{ROX Index} = \frac{\text{SpO}_2 / \text{FiO}_2}{\text{Respiratory Rate (breaths/min)}}$$
>    - **`ROX ≥ 4.88`**（2h / 6h / 12h）：成功率高，續用觀察。
>    - 🚨 **立即插管高危切點**：**`2h < 2.85`**、**`6h < 3.47`**、**`12h < 3.85`**，或呼吸肌力竭／意識惡化／休克。
> 3. **`NIV (BiPAP / CPAP)` 四大黃金強適應症**：① **COPD 高碳酸惡化** (`pH ≤ 7.35, PaCO2 ≥ 45`)；② **急性心因性肺水腫**；③ 免疫不全早期呼吸衰竭；④ **高危病人拔管後「預防性」接力**（⚠️ 拔管後已發生呼吸衰竭才用的「救援性 NIV」反增死亡！）。

### 4.2 插管後 ARDS 實證肺保護階梯與脫離時序
1. **Step 1｜立即上機設定（`0–1 h`）**：
   - 依身高性別算 **`PBW`** → 設 **`VT = 6 mL/kg PBW`**（範圍 `4–8`）、起始 **`PEEP ≥ 5–8 cmH2O`**（中重度依 ARDSNet Low/High PEEP 表滴定）、目標 **`SpO2 92–96%`**（`LOCO2` 顯示目標 88–92% 反增腸缺血與 90 天死亡！）。
   - 監測 **`Pplat ≤ 30 cmH2O`** 與 **`ΔP < 15 cmH2O`**；若超標每次下調 `VT 1 mL/kg`（最低至 `4 mL/kg PBW`）並接受**容許性高碳酸血症 (`pH ≥ 7.20–7.25`)**（🚨 腦壓升高 `ICP ↑` 或重度肺高壓右心衰為禁忌！）。
2. **Step 2｜中重度 ARDS `P/F < 150`（`12–36 h` 內早期啟動！）**：
   - 最佳化 `VT` / `PEEP` 後仍 **`P/F < 150` (`FiO2 ≥ 0.6, PEEP ≥ 5`)** → 立即啟動**每日俯臥通氣 `≥ 16 小時` (`PROSEVA`)**！
   - 合併無法控制之雙重觸發不同步或 `Pplat > 30` → 短期給予 **神經肌肉阻斷劑 (`NMB ≤ 48 h`)**（不對所有 `P/F < 150` 常規給予 — `ROSE`）。
   - 休克穩定脫離升壓劑後 → **保守輸液策略 (`FACTT`, 目標 `CVP < 4` 或淨負平衡)**；考慮**系統性類固醇**（ATS 2024 條件推薦，排除流感肺炎！）。
3. **Step 3｜頑固極重度低血氧 (`EOLIA` 啟動 `VV-ECMO` 三選一門檻)**：
   - ① **`P/F < 50 mmHg` 持續 `> 3 h`**；② **`P/F < 80 mmHg` 持續 `> 6 h`**；③ 雖已調升 `RR` 至 `35/min` 且調整設定，仍 **`pH < 7.25` 併 `PaCO2 > 60 mmHg` 持續 `> 6 h`**（詳見 [[CCU_ECMO_MCS]]）。
4. **Step 4｜每日脫離篩檢 (`SAT + SBT`)**：病因改善、`FiO2 ≤ 0.4–0.5`、`PEEP ≤ 5–8`、無／極低量升壓劑、意識清楚 → 每日停鎮靜 (`SAT`) ＋ **`30 分鐘` `PS 5–8 + PEEP 5` 自主呼吸試驗 (`SBT`)** → 測 **`RSBI < 105`** 與高危者 **`Cuff Leak ≥ 110 mL`** → 拔管！

---

## §5. 核心介入、藥物與脫離策略比較表

### 表 5A｜ARDS 依 `P/F` 分級之肺保護通氣、俯臥 (`PROSEVA`)、VV-ECMO (`EOLIA`) 與輔助藥物五大維度比較表

| 介入／藥物與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測 (Cons & Monitoring) | 絕對／相對禁忌與器官調量紅線 (Contraindications & Cut-offs) |
| :--- | :--- | :--- | :--- | :--- |
| **低潮氣容積通氣 (`LTVV`)**<br>`VT 6 mL/kg PBW`（範圍 `4–8`）<br>`Pplat ≤ 30`、`ΔP < 15 cmH2O` | **所有 ARDS（輕/中/重度全覆蓋）**，插管第 1 分鐘即啟用 | **`ARMA` (*NEJM* 2000)**：住院死亡率 **`31.0% vs 39.8%` (`ARR 8.8%`, `NNT ≈ 11`)**；`ΔP < 15` 最強存活預測 | 易致高碳酸血症、`Double triggering` 呼吸肌飢餓；**每 4h 必按 `Inspiratory Hold` 追 `Pplat` 與 `ΔP`** | • 容許性高碳酸 (`pH ≥ 7.20`) 相對禁忌：**急性腦傷／`ICP ↑`、重度右心衰肺高壓**<br>• 🚨 **嚴禁以「實際體重」計算 `VT`**（肥胖者會瞬間吹爆肺泡！） |
| **高 `PEEP` 策略（非 Recruitment Maneuver）**<br>依 ARDSNet High-PEEP 表（通常 `12–18 cmH2O`） | **中重度 ARDS (`P/F ≤ 200`)** 且調升後 `ΔP` 下降之「可復張肺」 | 統合分析 (`Briel JAMA 2010`) 於中重度 ARDS 降死亡率 **`RR 0.90`**；減少肺泡反覆開合剪力傷 | 高 PEEP 降靜脈回流致**低血壓**、增肺泡死腔、氣壓傷；調升後必追 `MAP`、`Pplat` 與 `ΔP` | • **ATS 2024 強烈反對常規長時間高壓肺復張術 (`Prolonged RM`)**：**`ART` Trial (*JAMA* 2017)** 證實增 28 天死亡 (**`55.3% vs 49.3%`**) 與氣胸/心跳停止！<br>• 單側肺炎／嚴重右心衰／休克慎用高 PEEP |
| **俯臥通氣 (`Prone Positioning`)**<br>每日持續 **`≥ 16 小時`**，直至仰臥 `4h` 仍 `P/F ≥ 150` (`FiO2 ≤ 0.6, PEEP ≤ 10`) | 中重度 ARDS 經最佳化通氣後 **`P/F < 150 mmHg`**（**插管後 `12–36 h` 內早期啟動**） | **`PROSEVA` (*NEJM* 2013)**：28 天死亡率 **`16.0% vs 32.8%` (`HR 0.39`, `ARR 16.8%`, `NNT ≈ 6`!)**；均勻化背腹側跨肺壓與 V/Q | 壓瘡（臉頰／胸前／膝蓋）、管路滑脫 (`ETT/CVC`)、角膜潰瘍、腸內營養不耐；需至少 `4–5` 人專責團隊翻身 | • **絕對禁忌**：不穩定脊椎骨折<br>• **相對禁忌**：`ICP ↑` 未控、近期開胸／不穩定骨盆或臉部創傷、大咳血、極度不穩定心律不整 |
| **系統性類固醇**<br>• `Dexamethasone 20 mg IV QD × 5d → 10 mg QD × 5d` (`DEXA-ARDS`)<br>• 或 `Methylprednisolone 1 mg/kg/d` | **ATS 2024 條件推薦**於中重度 ARDS（特別是發病 **`< 14 天`** 內早期滲出期，或合併重症非流感 CAP `CAPE COD`） | **`DEXA-ARDS` (*Lancet RM* 2020)**：60 天死亡率 **`21% vs 36%` (`ARR 15%`)**、無呼吸器天數 **`+4.8 天`** | 高血糖（`BG > 180` 啟用 Insulin 輸注）、ICU 獲得性肌無力 (`ICU-AW`)、續發感染、消化道出血；`> 14 天` 晚期啟動反增死亡 (`LaSRS`) | • **絕對／強烈避用**：**流感肺炎 ARDS**（顯著增侵襲性肺麴菌病 `IAPA` 與死亡率！）、未控制黴菌感染<br>• 腎／肝衰免調量 |
| **神經肌肉阻斷劑 (`NMB`)**<br>`Cisatracurium` 負荷 `15 mg IV` → `37.5 mg/h`（或 `1–3 mcg/kg/min`）**限 `≤ 48 h`** | **不常規用於所有 `P/F < 150`**（`ROSE`）；僅用於深度鎮靜後仍**嚴重人機不同步 (`Double triggering`) 或 `Pplat > 30`** | 消除劇烈吸氣努力、降低氧耗與 `P-SILI`；`ACURASYS` 早期有效，但 **`ROSE` (*NEJM* 2019)** 證實常規用與輕鎮靜 90 天死亡無差 (`42.5% vs 42.8%`) | 嚴重 ICU-AW、深部靜脈血栓、角膜乾燥、清醒癱瘓恐懼（**必先深度鎮靜 `RASS -4/-5` 才可上 NMB！**）；每 4h 追 `TOF` 與皮膚眼睛保護 | • **器官調量**：`Cisatracurium` 採 **Hofmann 自發降解**，**腎衰 (`CrCl < 15`) 與肝衰 (`Child C`) 皆免調量！**（避用 `Vecuronium / Rocuronium` 於重度肝腎衰防蓄留！） |
| **保守輸液策略 (`FACTT`)**<br>`IV Furosemide` 滴定至 `CVP < 4 mmHg`（或 `PAOP < 8`） | **休克已解除（停升壓劑 ≥ 12 h）**且尿量足之中重度 ARDS 病人 | **`FACTT` (*NEJM* 2006)**：顯著增加無呼吸器天數 (**`14.6 vs 12.1 天`**, `p < 0.001`) 與縮短 ICU 住院天數 | 輕度低血壓、低血鉀／低血鎂、代謝性鹼中毒（可補 `Acetazolamide`）；每 `6–12 h` 追 `K+ / Mg2+ / Cr / Lactate` | • **禁忌**：活動性休克、需升壓劑灌流不足、`Lactate > 2.0` 或急性無尿腎前性 AKI |
| **吸入型肺血管擴張劑 (`iNO` / `iEpoprostenol`)**<br>`iNO 5–20 ppm` 吸入 | 僅作為極重度低血氧（`P/F < 80`）或合併**急性肺心症／右心衰竭**之**短期橋接救援 (`Bridge to ECMO`)** | 選擇性擴張有通氣肺泡微血管，改善 `V/Q` 與降 `PVR`；**但統合分析明確「不降低 ARDS 死亡率」** | `iNO` 引發**變性血紅素血症 (`MetHb > 5%` 必減停)**、血小板抑制、**增加 AKI 風險 (`RR 1.5`)**；驟停引發**反跳性重度肺高壓低血氧**！ | • 左心衰竭（Group 2 PH，擴肺動脈灌爆左心誘發閃電肺水腫！）<br>• 禁作常規長期維持；必逐步遞減停用 |
| **`VV-ECMO` (`EOLIA`)**<br>超保護通氣 (`VT 2–4 mL/kg`, `RR 8–10`, `Pplat < 24`) | 最佳通氣＋俯臥後仍達 `EOLIA` 門檻：**`P/F < 50 > 3h`、`P/F < 80 > 6h`、或 `pH < 7.25 + PaCO2 > 60 > 6h`** | **`EOLIA` (*NEJM* 2018)**：60 天死亡 **`35% vs 46%`**（控制組 `28%` 跨組救援，事後貝氏分析生存機率 `> 96%`！） | 顱內／插管處大出血、血栓、溶血、**再循環 (`Recirculation`：回血氧高但病人低血氧)**；日追 `aPTT/Anti-Xa`、`LDH`、`Plasma-free Hb` | • **絕對禁忌**：不可逆腦傷、末期惡性腫瘤、多重器官衰竭且插管已 `> 7–10 天`（高壓通氣久肺已纖維化）<br>• 合併嚴重心因性休克改 **`VA-ECMO`** |

### 表 5B｜拔管前安全檢查 (`SBT` / `RSBI` / `Cuff-leak`) 與拔管後呼吸支持 (`HFNC` vs `NIV`) 比較表

| 評估／支持項目 | 精確執行方式與切點 | 適用族群與啟動時機 | 實證優勢與關鍵數據 | 失敗陷阱、副作用與禁忌紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **每日自主呼吸試驗 (`SBT`)** | **`PS 5–8 cmH2O + PEEP 5` 持續 `30 分鐘`**（優於 `T-piece 2h`） | 通過每日篩檢：病因改善、`FiO2 ≤ 0.4–0.5`、`PEEP ≤ 5–8`、血流穩定、能配合咳痰 | **`Subira` (*JAMA* 2019)**：`30 min PS 8` 成功拔管率 **`82.3% vs 74.0%`**（`T-piece 2h`），且不增加重插管！ | 心衰潛伏者 `T-piece` 更能暴露去正壓後肺水腫；SBT 失敗切忌硬拔，必查 `ABCDE`（氣道／腦／心／橫膈／電解質） |
| **淺快呼吸指標 (`RSBI`)** | `RR / VT (L)`（於 SBT 初期無 PS 或低 PS 測得）；**`< 105 breaths/min/L`** 預測成功 | 所有進行 SBT 準備拔管之病人（輔助指標，不可單獨取代臨床觀察） | 陰性預測值極佳（`> 105` 幾乎必失敗）；操作簡便免額外耗材 | **假低（看似 < 105 卻失敗）**：病人插管管徑過細或過高 `PS` 支持掩蓋；**假高**：焦慮疼痛 |
| **氣囊漏氣測試 (`Cuff Leak Test`)** | 抽乾氣囊後測「吸氣 `VT` − 吐氣 `VT`」；**陽性（危險）**：**`< 110 mL` 或 `< 10–15%`** | 僅限**高危族群**：插管 **`> 6 天`**、女性、創傷／反覆插管、大號管徑、氣道水腫史 | 若陽性，於拔管前 **`4–12 小時`** 給 **`IV Methylprednisolone 20–40 mg q4–6h`**（或 `Dexamethasone`）可降拔管後喘鳴 (`Stridor`) 與重插管 `~50%`！ | 切忌對低危無症狀者常規施作（假陽性反而無謂延遲拔管增加 VAP！） |
| **拔管後預防性 `HFNC`** | `Flow 40–50 L/min`，調 `FiO2` 守 `SpO2 92–96%`（COPD `88–92%`） | **低至中度重插管風險**病人拔管後「立即」預防性接上 | 較傳統氧氣面罩顯著降低 `72 h` 重插管率（`Hernandez JAMA 2016`: **`4.9% vs 12.2%`**）且舒適度極佳 | 無法提供足夠壓力支持克服高碳酸通氣疲乏；若為極高危 COPD/心衰，單用 HFNC 劣於 `NIV + HFNC` |
| **拔管後預防性 `NIV` (± 交替 `HFNC`)** | 拔管後**立即**接上 `BiPAP`（`IPAP 12–16 / EPAP 5–6`）每日 `≥ 12 h`，間歇改 `HFNC` | **高危重插管族群**：**`> 65 歲`**、**慢性心衰**、**COPD 高碳酸血症 (`PaCO2 > 45`)**、多次 SBT 失敗 | **`Thille` (*JAMA* 2019)**：高危族群拔管後立即 **`NIV + 交替 HFNC`** 較單用 HFNC 大幅降低 7 天重插管率 (**`11.8% vs 18.2%`**, `NNT ≈ 16`!) | 🚨 **絕對禁忌混用「救援性 NIV」**：一般病人拔管後**已發生急性呼吸衰竭**才架 NIV 硬撐，反而延誤重插管並顯著增加死亡率（`Esteban NEJM 2004`）！ |

---

## §6. 診斷／呼吸器模式與故障鑑別比較表

### 表 6A｜呼吸器四大模式 (`VC` / `PC` / `PRVC` / `PSV`) 與吸氣暫停 `Ppeak` vs `Pplat` 故障排除表

| 呼吸器模式 | 控制變數 (設定值) | 依賴變數 (會浮動) | 臨床最適時機 | 最大風險與必設警報 |
| :--- | :--- | :--- | :--- | :--- |
| **定容控制 (`VC-CMV / A/C-VC`)** | 固定 **`VT`**、固定流速／波形、`RR`、`PEEP` | **`Ppeak` 與 `Pplat`** 隨順應性／阻力浮動 | **ARDS 肺保護首選！**（精確鎖死 `VT 6 mL/kg PBW`，且可直接按 `Inspiratory Hold` 精測 `Pplat`） | 氣道阻力升或順應性變差時氣道壓暴衝；易發 **`Flow Starvation`**（流速固定）→ 必設 `Ppeak` 上限 `35–40 cmH2O` |
| **定壓控制 (`PC-CMV / A/C-PC`)** | 固定 **`ΔPinsp`（吸氣壓）**、吸氣時間 **`Ti`**、`RR`、`PEEP` | **`VT` 與分鐘通氣量 (`MV`)** 隨順應性／阻力浮動 | 嚴重流速飢餓病人（流速自動遞減貼合需求更舒適）、漏氣或高壓保護 | 順應性突降（痰堵／支氣管痙攣／氣胸）時 **`VT` 驟跌致隱匿低通氣酸中毒**；順應性改善時反致過大 `VT` 肺損傷 → 必設低/高 `MV` 警報！ |
| **`PRVC` (`VC+` / 雙重控制)** | 設定**目標 `VT`**，機器自動以最低恆定吸氣壓遞減流速達成 | 吸氣壓逐口微調 | 兼顧固定 `VT` 與遞減流速舒適度 | 🚨 **致命陷阱（呼吸驅動強者）**：病人猛力吸氣 → 機器誤以為「順應性變好」而**自動調降壓力支持** → 病人更餓氣、跨肺壓暴衝 (`P-SILI`)！ |
| **壓力支持 (`PSV`)** | 設定 **`PS`（高於 PEEP 之支持壓）**、`PEEP`、流量切換 `%` | `VT`、`RR`、`Ti` **全由病人自主決定** | 意識清醒、準備脫離與 **`SBT` (`PS 5–8 + PEEP 5`)** | **無備援呼吸頻率** → 鎮靜過深或中樞抑制會**直接呼吸中止 (`Apnea`)**！必設 `Apnea backup` 警報 |

**▶ 高壓警報 `30 秒` 吸氣暫停 (`Inspiratory Hold 0.5–1 s`) 壓差定位表**：

| 壓差組合 (`Ppeak` vs `Pplat`) | 核心力學機轉 | 必排前五大病因（按緊急度排序） | 床邊立即處置動作 |
| :--- | :--- | :--- | :--- |
| **↑↑ `Ppeak` ＋ 正常 `Pplat` (`≤ 30`)**<br>**(`Ppeak − Pplat > 5–10 cmH2O`)** | **氣道阻力暴增 (`↑ Raw`)**（肺泡與胸壁順應性正常！） | ① **咬管 / `ETT` 扭折 (`Kinking`)**<br>② **濃痰／血塊堵塞 (`Mucus plugging`)**<br>③ **急性支氣管痙攣 (`Asthma / COPD`)**<br>④ `ETT` 內徑過細 (`≤ 7.0`) 或熱濕交換器 (`HME`) 積水 | 放咬合器＋適度鎮靜 → 抽痰管測試通暢度（**抽痰管過不去＝折管或硬血塊，急作支氣管鏡或換管！**）→ 霧化 `SABA + SAMA` |
| **↑↑ `Ppeak` ＋ ↑↑ `Pplat` (`> 30`)**<br>**(`Ppeak − Pplat` 正常 `< 5 cmH2O`)** | **肺或胸壁順應性劇降 (`↓ Compliance`)**（肺泡變硬或受擠壓！） | ① **張力性氣胸**（單側無呼吸音＋休克＋無 `Lung sliding`！）<br>② **右主支氣管插管過深**（左側無呼吸音！）<br>③ **肺水腫 / ARDS 惡化 / 大片肺葉塌陷**<br>④ **`Auto-PEEP` 動態過度充氣**<br>⑤ 大量胸水 / **腹內高壓 (`IAH/ACS`, `IAP > 20`)** / 肥胖胸壁 | 立刻聽雙側呼吸音＋床邊 `POCUS`：<br>• 張力氣胸 → **第 4–5 肋間腋前線立即針刺減壓＋胸管**<br>• 過深 → 退管 `2–3 cm` 重聽<br>• `Auto-PEEP` → **斷開管路放氣 5–10 s**＋降 `RR` 拉長吐氣 |

<figure class="diagram-card">
<svg viewBox="0 0 900 280" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="呼吸器 Ppeak vs Pplat 壓差判讀與 Auto-PEEP 流速波形圖解">
  <rect x="0" y="0" width="900" height="280" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 呼吸器高壓警報：Inspiratory Hold 壓差判讀 (Ppeak vs Pplat) ＆ Auto-PEEP 流速未歸零圖解</text>
  <!-- Left panel: Pressure-Time Scalar -->
  <g transform="translate(16,36)">
    <rect width="540" height="228" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="20" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">① 壓力–時間波形（按吸氣末暫停鍵 Inspiratory Hold 0.5–1 秒）</text>
    <line x1="22" y1="190" x2="518" y2="190" stroke="var(--muted-foreground, #64748b)" stroke-width="1.2"/>
    <!-- Normal breath -->
    <path d="M 30 176 L 68 112 L 92 126 L 122 126 L 138 176 L 165 176" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.5"/>
    <text x="42" y="102" font-size="10.5" font-weight="700" fill="var(--success, #16a34a)">正常</text>
    <text x="34" y="208" font-size="10" fill="var(--foreground, #0f172a)">Ppeak−Pplat &lt;5</text>
    <!-- High Resistance -->
    <path d="M 185 176 L 222 42 L 246 124 L 284 124 L 302 176 L 330 176" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.6"/>
    <text x="195" y="36" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">↑↑Ppeak / Pplat 正常</text>
    <text x="248" y="88" font-size="10" font-weight="700" fill="var(--error, #dc2626)">壓差 &gt;10 cmH2O!</text>
    <text x="184" y="208" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">👉 阻力高：痰堵/咬管/痙攣</text>
    <!-- Low Compliance -->
    <path d="M 355 176 L 392 48 L 414 62 L 456 62 L 476 176 L 508 176" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.6"/>
    <text x="364" y="40" font-size="10.5" font-weight="800" fill="var(--warning, #d97706)">↑↑Ppeak ＋ ↑↑Pplat (&gt;30)</text>
    <text x="356" y="208" font-size="10.5" font-weight="700" fill="var(--warning, #d97706)">👉 順應性差：氣胸/ARDS/水腫</text>
  </g>
  <!-- Right panel: Auto-PEEP Flow-Time Scalar -->
  <g transform="translate(570,36)">
    <rect width="314" height="228" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="20" font-size="12" font-weight="700" fill="var(--error, #dc2626)">② 流速–時間波形抓 Auto-PEEP</text>
    <line x1="16" y1="108" x2="298" y2="108" stroke="var(--foreground, #0f172a)" stroke-dasharray="4 3" stroke-width="1.3"/>
    <text x="20" y="102" font-size="10" fill="var(--muted-foreground, #64748b)">0 L/min 基線</text>
    <!-- Normal flow returns to 0 vs Auto-PEEP cut off before 0 -->
    <path d="M 24 108 L 24 54 L 64 54 L 64 166 Q 94 110 124 108 L 146 108 L 146 54 L 186 54 L 186 172 Q 218 148 246 138 L 246 54 L 284 54" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5" stroke-linejoin="round"/>
    <circle cx="246" cy="138" r="5" fill="var(--error, #dc2626)"/>
    <text x="150" y="194" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">🚨 吐氣未歸零即開始下一口吸氣！</text>
    <text x="14" y="214" font-size="10.5" fill="var(--foreground, #0f172a)">對策：降 RR、拉長吐氣、急休克拔管放氣！</text>
  </g>
</svg>
</figure>

### 表 6B｜ICU 四大「人機不同步 (`Patient–Ventilator Dyssynchrony`)」波形排錯表

| 不同步類型 | 呼吸器波形特徵 | 背後機轉與危害 | 精準調機處置（勿只盲目壓鎮靜！） |
| :--- | :--- | :--- | :--- |
| **1. `Double Triggering`**<br>*(雙重觸發 / Breath stacking)* | 一口吸氣剛切吐氣立刻被吸氣負壓**連發第二口氣**（實際灌入 **`2× VT = 12 mL/kg`** 嚴重容積傷！） | 機器設定**吸氣時間 `Ti` 太短**、**`VT 6 mL/kg` 過小飢餓**、或中樞呼吸驅動極強 | ① **延長 `Ti`**（或降 PSV 切換 `%`）；② 在 `Pplat ≤ 30` 內微調 `VT` 至 `7–8 mL/kg`；③ 仍頑固才加鎮靜／短期 `NMB ≤ 48h` |
| **2. `Ineffective Triggering`**<br>*(無效觸發)* | 吐氣流速波出現**向上小凹痕**（病人胸腹用力吸氣），但機器**沒送氣** | **`Auto-PEEP` 過高**（吸氣肌跨不過內在正壓門檻）、過度 `PS` 支持或橫膈無力 | **消除 `Auto-PEEP`**（降 `RR`／降過高 `PS`）＋ 設 **外加 `PEEP` = 測得 `Auto-PEEP × 75–85%`** 降低觸發功 |
| **3. `Flow Starvation`**<br>*(流速飢餓)* | `VCV` 下吸氣期壓力–時間波**向下凹陷變形 (`Scooping`)** | 機器固定流速低於病人猛烈吸氣流速 → 呼吸功大增與跨肺壓暴增 (`P-SILI`) | **調高 `Peak Inspiratory Flow` 至 `60–80 L/min`**，或切換為流速可變之 **`PCV` / `PSV`** |
| **4. `Premature / Delayed Cycling`**<br>*(過早／延遲切換)* | 過早切換致雙重觸發；**延遲切換**見吸氣末尾端壓力**突向上翹起尖峰**（病人已主動用力吐氣抗拒機器！） | 機器切換吐氣時間與病人神經吸氣時間不匹配（COPD 氣道阻力高極易延遲切換） | 調整 `Ti`；於 `PSV` 模式調高 **`Flow Cycle-off %` 至 `40–50%`**（預設 25%）提早切吐氣！ |

<figure class="diagram-card">
<svg viewBox="0 0 900 230" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="四大呼吸器人機不同步波形圖解">
  <rect x="0" y="0" width="900" height="230" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 ICU 四大呼吸器人機不同步 (Ventilator Dyssynchrony) 波形秒判圖解</text>
  <g transform="translate(16,36)">
    <rect width="206" height="178" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">① Double Triggering</text>
    <path d="M 16 126 L 42 52 L 66 116 L 92 38 L 128 126 L 190 126" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.5" stroke-linejoin="round"/>
    <text x="12" y="150" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">連疊兩口氣＝2倍 VT 肺損傷！</text>
    <text x="12" y="167" font-size="10" fill="var(--foreground, #0f172a)">調長 Ti / 放寬 VT 7–8 mL/kg</text>
  </g>
  <g transform="translate(236,36)">
    <rect width="206" height="178" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--warning, #d97706)">② Ineffective Trigger</text>
    <line x1="14" y1="82" x2="192" y2="82" stroke="var(--border, #cbd5e1)" stroke-dasharray="3 3"/>
    <path d="M 18 82 L 18 46 L 52 46 L 52 132 Q 78 118 96 100 Q 106 116 118 96 L 188 84" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.5"/>
    <circle cx="96" cy="100" r="4" fill="var(--error, #dc2626)"/>
    <text x="12" y="150" font-size="10.5" font-weight="700" fill="var(--foreground, #0f172a)">吐氣波凸起卻吸不到氣</text>
    <text x="12" y="167" font-size="10" fill="var(--muted-foreground, #64748b)">消除 Auto-PEEP + 外加 PEEP</text>
  </g>
  <g transform="translate(456,36)">
    <rect width="206" height="178" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--primary, #2563eb)">③ Flow Starvation (凹陷)</text>
    <path d="M 20 126 L 44 64 Q 78 106 114 58 L 138 126 L 188 126" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5"/>
    <text x="52" y="114" font-size="10" font-weight="700" fill="var(--error, #dc2626)">Scooping 凹谷</text>
    <text x="12" y="150" font-size="10.5" font-weight="700" fill="var(--foreground, #0f172a)">吸氣流速不夠病人搶氣</text>
    <text x="12" y="167" font-size="10" fill="var(--muted-foreground, #64748b)">調高 Flow 60–80 或改 PCV</text>
  </g>
  <g transform="translate(676,36)">
    <rect width="208" height="178" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">④ Delayed Cycling (尾翹)</text>
    <path d="M 20 126 L 34 68 L 106 68 L 122 44 L 138 126 L 188 126" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.5"/>
    <circle cx="122" cy="44" r="4" fill="var(--error, #dc2626)"/>
    <text x="12" y="150" font-size="10.5" font-weight="700" fill="var(--foreground, #0f172a)">吸氣末尾端尖峰（主動吐氣）</text>
    <text x="12" y="167" font-size="10" fill="var(--muted-foreground, #64748b)">COPD 調高 Cycle-off 至 40–50%</text>
  </g>
</svg>
</figure>

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：身高 `160 cm`、體重 `110 kg` 肥胖 ARDS 女性，直接按實際體重算 `VT = 6 × 110 = 660 mL`。**
   - `✅ 正解`：肺臟大小決定於**身高與性別而非脂肪**！此女性 `PBW ≈ 52.4 kg`，應設 **`VT = 315 mL` (`6 mL/kg PBW`)**；按實際體重給 `660 mL` 等同 **`12.6 mL/kg PBW`** 瞬間引爆致命容積傷！
2. **`🚨 陷阱`：在 `SpO2 = 99–100%`、`FiO2 = 0.40` 時直接套用 2024 ARDS 新定義計算 `S/F = 250` 判為輕度 ARDS。**
   - `✅ 正解`：2024 全球新定義明文規定 **`S/F` 僅在 `SpO2 ≤ 97%` 時有效**！`SpO2 > 97%` 處於氧解離曲線平坦區，無法反映真實 `PaO2`，須先下調 `FiO2` 使 `SpO2 ≤ 97%` 或直接抽 ABG 算 `P/F`。
3. **`🚨 陷阱`：為提升重度 ARDS 血氧，對所有 `P/F < 150` 病人常規執行高壓長時間肺復張術 (`Prolonged RM`, PEEP 拉至 `35–45 cmH2O`) 或常規打 48h `Cisatracurium`。**
   - `✅ 正解`：**`ART` Trial (*JAMA* 2017)** 證實高壓 RM 顯著增加死亡 (`55.3% vs 49.3%`) 與心跳停止（ATS 2024 強烈反對！）；**`ROSE` (*NEJM* 2019)** 推翻常規 NMB，僅於嚴重人機不同步或 `Pplat > 30` 才短期使用。
4. **`🚨 陷阱`：插管 COPD／氣喘病人血壓掉至 `70/40` 且 `Ppeak`、`Pplat` 同步飆高，急著狂灌點滴並拉高呼吸頻率 (`RR 26`) 想洗 CO2。**
   - `✅ 正解`：元兇是 **`Auto-PEEP` 動態過度充氣壓扁上／下腔靜脈致阻塞性休克**！拉高 `RR` 會縮短吐氣時間使休克瞬間變 PEA！第一時間應**直接斷開呼吸器管路 `5–10 秒` 排氣**（血壓立刻回升！），再把 **`RR` 降至 `10–12/min`** 拉長吐氣 `I:E ≥ 1:4`。
5. **`🚨 陷阱`：一般外科術後病人拔管 `6 小時` 後開始喘、`RR 32`、氧需求飆升，為避免重插管先架 `BiPAP` 撐 12 小時看看。**
   - `✅ 正解`：**`Esteban` (*NEJM* 2004)** 證實拔管後**已發生急性呼吸衰竭才啟用「救援性 NIV」會延誤重插管並顯著增加 ICU 死亡率 (`25% vs 14%`)**！NIV 只對「高危族群拔管當下立即**預防性**接力 (`Thille JAMA 2019`)」有效。
6. **`🚨 陷阱`：ARDS 病人因 `HFNC` 看似「還沒插管比較安全」，即使 `6 小時 ROX 掉到 2.9`、`RR 36` 仍硬撐 3 天不插管。**
   - `✅ 正解`：猛烈自發吸氣負壓會拉裂肺泡引起 **`P-SILI`** 並使延遲插管死亡率暴增！`ROX < 2.85 (2h) / < 3.47 (6h) / < 3.85 (12h)` 或呼吸肌疲乏即應果斷早期氣管插管。
7. **`🚨 陷阱`：將 `LOCO2` 誤讀為「ARDS 血氧越低越安全」，故意將 `SpO2` 長期壓在 `88–90%` 省氧氣。**
   - `✅ 正解`：**`LOCO2` (*NEJM* 2020)** 證實 ARDS 保守控氧 (`SpO2 88–92%`) 反而導致 5 例**腸繫膜缺血**並增加 90 天死亡 (**`44.4% vs 30.4%`**) 而提前終止！ARDS 目標應守 **`SpO2 92–96%`**（唯有 COPD 高碳酸血症才守 `88–92%`）。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`ARMA`** (2000, *NEJM*) | 急性肺損傷 / ARDS (`n = 861`) | `VT 6 mL/kg PBW` (`Pplat ≤ 30`) vs `12 mL/kg` (`Pplat ≤ 50`) | 住院死亡率 **`31.0% vs 39.8%` (`ARR 8.8%`, `NNT ≈ 11`, `p = 0.007`)** | 奠定全球 ARDS 低潮氣容積肺保護通氣 (`Class I`) 黃金基石 |
| **`FACTT`** (2006, *NEJM*) | 休克穩定之 ARDS (`n = 1,000`) | 保守輸液 (`CVP < 4`) vs 寬鬆輸液 (`CVP 10–14`) | 60d 死亡相當 (`25.5% vs 28.4%`)；無呼吸器天數 **`14.6 vs 12.1 天` (`p < 0.001`)** | 休克穩定後採淨負平衡保守輸液可加速脫機且不增洗腎 |
| **`PROSEVA`** (2013, *NEJM*) | 重度 ARDS (`P/F < 150`, `n = 466`) | 早期俯臥 **`≥ 16 h/d`** vs 仰臥通氣 | 28d 死亡率 **`16.0% vs 32.8%` (`HR 0.39`, `NNT ≈ 6`!)**；90d **`23.6% vs 41.0%`** | 確立 `P/F < 150` ARDS 必須早期每日長時俯臥通氣 |
| **`FLORALI`** (2015, *NEJM*) | 非高碳酸低血氧呼衰 (`P/F ≤ 300`, `n = 310`) | `HFNC` vs 傳統氧氣面罩 vs `NIV` | 90d 死亡率 `HFNC` 顯著最低 (**`HR 0.42–0.50`**)；`P/F ≤ 200` 顯著降插管率 | 純低血氧呼衰插管前首選 `HFNC`（優於面罩與 NIV） |
| **`ART`** (2017, *JAMA*) | 中重度 ARDS (`n = 1,010`) | 高壓肺復張術 (`RM`) ＋ 滴定 PEEP vs 傳統低 PEEP | 28d 死亡 **`55.3% vs 49.3%` (`HR 1.20`, `p = 0.041`)**，氣壓傷暴增 | **ATS 2024 強烈反對常規長時間高壓肺復張術！** |
| **`EOLIA`** (2018, *NEJM*) | 極重度 ARDS (`P/F < 50 > 3h` 等, `n = 249`) | 早期 `VV-ECMO` vs 傳統肺保護（允許救援跨組） | 60d 死亡 **`35% vs 46%` (`RR 0.76`, `p = 0.09`)**；對照組 `28%` 需跨組救命 | 確立極重度 ARDS 啟動 `VV-ECMO` 的具體 `P/F` 與 `pH` 門檻 |
| **`ROSE`** (2019, *NEJM*) | 中重度 ARDS (`P/F < 150`, `n = 1,006`) | 早期 `48h Cisatracurium` + 深鎮靜 vs 輕鎮靜常規 | 90d 死亡 **`42.5% vs 42.8%` (`p = 0.93`)**，治療組 CV 事件略高 | 推翻 `ACURASYS`，不再常規給所有 `P/F < 150` 連續肌鬆劑 |
| **`DEXA-ARDS`** (2020, *Lancet RM*) | 持續中重度 ARDS (`P/F < 200` 滿 24h, `n = 277`) | `Dexamethasone 20 mg × 5d → 10 mg × 5d` vs 常規 | 60d 死亡 **`21% vs 36%` (`ARR 15%`, `p = 0.0047`)**；無呼吸器天數 **`+4.8 天`** | 支持 ATS 2024 對中重度非流感 ARDS 條件使用系統性類固醇 |
| **`Subira` / `Thille`** (2019, *JAMA*) | 脫機 `SBT` (`n = 1,153`) / 高危拔管 (`n = 641`) | `30m PS 8` vs `2h T-piece` / 預防性 `NIV+HFNC` vs `HFNC` | `PS 8` 拔管成功 **`82.3% vs 74.0%`**；`NIV+HFNC` 7d 重插管 **`11.8% vs 18.2%`** | 改寫脫機標準：`30 分鐘低 PS` 做 SBT ＋ 高危拔管即接 `NIV+HFNC` |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Chest/ICU-2024新制】2024 全球新版 ARDS 定義相較於 2012 Berlin 定義，新增了哪三項突破性診斷標準？ :: A: 1. 納入「非插管 ARDS」：HFNC ≥ 30 L/min（不須強制 PEEP ≥ 5）；2. 可用「SpO2/FiO2 ≤ 315（限 SpO2 ≤ 97%）」取代 ABG（輕度 235–315、中度 148–235、重度 ≤ 148）；3. 正式認可「肺部超音波 (Lung Ultrasound)」取代 CXR/CT。
- Q: 【Chest/ICU】呼吸器高壓警報時按 Inspiratory Hold 測 Pplat：「高 Ppeak + 正常 Pplat」與「高 Ppeak + 高 Pplat」分別代表什麼機轉與前三大病因？ :: A: 高 Ppeak + 正常 Pplat (壓差 > 5–10) = 氣道阻力增加（咬管/折管、痰液阻塞、支氣管痙攣）；高 Ppeak + 高 Pplat (壓差正常) = 順應性下降（張力氣胸、右主支氣管插管過深、肺水腫/ARDS/Auto-PEEP）。
- Q: 【Chest/ICU】ARDS 呼吸器設定的三個黃金目標（VT 基準、Pplat、Driving Pressure ΔP）？何時依 PROSEVA 啟動俯臥通氣？ :: A: VT = 6 mL/kg「預測體重 PBW」（依身高性別非實際體重！）、Pplat ≤ 30 cmH2O、Driving Pressure (Pplat − PEEP) < 15 cmH2O；當 P/F < 150 mmHg 早期啟動每日俯臥 ≥ 16 小時 (PROSEVA 降 28d 死亡 16% vs 32.8%)。
- Q: 【Chest/ICU】ROSE 試驗推翻了 ARDS 使用神經肌肉阻斷劑 (NMB) 的什麼舊觀念？Cuff Leak Test 陽性（漏氣量 < 110 mL）拔管前應如何處理？ :: A: ROSE 證實對 P/F < 150 ARDS「不建議常規連續使用 NMB」（僅保留於嚴重呼吸器不同步）。Cuff leak 過低高風險拔管後喉頭水腫，應於拔管前至少 4–12 小時給予系統性類固醇（如 Methylprednisolone）再拔管。

---
**關聯筆記**：[[CCU_ECMO_MCS]] ｜ [[CAP_Pneumonia]] ｜ [[COPD_Exacerbation]] ｜ [[Asthma_GINA]] ｜ [[Pleural_Effusion_Empyema]] ｜ [[_Chest_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
