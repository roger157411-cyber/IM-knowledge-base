---
type: disease
subspecialty: ID
aliases:
  - 敗血症
  - 敗血性休克
  - Sepsis
  - Septic Shock
  - ESBL
  - AmpC
  - CRE
  - CRAB
  - IDSA AMR 2024
  - BALANCE Trial
  - BLING III
tags:
  - board/high-yield
  - on-call
  - ID
  - Chest
  - ICU
  - senior-im
  - gold-standard
guideline_version: "SSC 2021, IDSA AMR 2024 Guidance & 2023–2024 Landmark Trials (BALANCE NEJM 2024, BLING III JAMA 2024, CLOVERS, ANDROMEDA-SHOCK)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 4A：敗血性休克升壓劑進階階梯與輔助類固醇處方表"
  - "表 5A：抗 MRSA 藥物（Vancomycin AUC/MIC vs Daptomycin vs Linezolid vs Ceftaroline）五大維度比較表"
  - "表 5B：廣效抗革蘭陰性 β-lactam（Cefepime / Pip-Tazo / Meropenem / Ertapenem）抗菌譜、劑量與毒性五大維度比較表"
  - "表 5C：多重抗藥菌（ESBL / AmpC / KPC / OXA-48 / NDM-CRE / DTR-PA / CRAB）首選新藥五大維度對照表"
  - "表 6A：分佈性休克 vs 其他休克血流動力學與 Type A vs Type B 乳酸中毒鑑別表"
---

# 敗血症、休克與多重抗藥菌全解析 (Sepsis, Septic Shock & IDSA AMR 2024)

> **一頁總綱**：以 **`Sepsis-3` (`SOFA ↑ ≥ 2`)** 確診器官衰竭，敗血性休克（升壓劑守 `MAP ≥ 65` ＋ `Lactate > 2 mmol/L`）須於 **`1 小時內`** 給廣效抗生素並採 **`BLING III`（Loading 後 3–4h 延長輸注）**拉滿 `fT>MIC`；依 **`IDSA AMR 2024`** 精準鎖定台灣 ICU 抗藥菌（`ESBL` 禁 Pip-Tazo、`HECK-Yes AmpC` 禁三代頭孢、`NDM-CRE` 用 `CZA + Aztreonam`、`CRAB` 用 `Sulbactam-Durlobactam` 或高量 `Unasyn 9g q8h`）；復甦採平衡晶體液＋早期近端周邊 `Norepinephrine`（`CLOVERS`）＋ `CRT < 3s` 導引（`ANDROMEDA-SHOCK`）；一般革蘭陰性菌血症打 **`7 天` (`BALANCE` NEJM 2024)** 即足（嚴格排除 `SAB / Candida / IE / 未引流膿瘍`）。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 `Sepsis-3` 核心診斷門檻與篩檢紅線
- **Sepsis**：疑似或確診感染引發宿主失調，導致 **`SOFA` 分數急性上升 `≥ 2 分`**（基線未知者預設為 `0`；代表院內死亡率 `≥ 10%`）。
- **Septic Shock**：敗血症經適當輸液復甦後，**同時**符合兩項（院內死亡率 `> 40%`）：
  1. 需升壓劑維持 **`MAP ≥ 65 mmHg`**。
  2. 血清 **`Lactate > 2.0 mmol/L` (`18 mg/dL`)**。
- **SOFA 六大器官系統關鍵切點（每項 0–4 分）**：
  - **呼吸 (`PaO2/FiO2`)**：`< 400` (1) → `< 300` (2) → `< 200` 併通氣 (3) → `< 100` 併通氣 (4)。
  - **凝血 (`Platelets, ×10³/μL`)**：`< 150` (1) → `< 100` (2) → `< 50` (3) → `< 20` (4)。
  - **肝臟 (`Total Bilirubin, mg/dL`)**：`1.2–1.9` (1) → `2.0–5.9` (2) → `6.0–11.9` (3) → `≥ 12.0` (4)。
  - **心血管**：`MAP < 70` (1) → 低量 Dopamine/Dobutamine (2) → `NE ≤ 0.1` (3) → **`NE > 0.1 mcg/kg/min`** (4)。
  - **中樞 (`GCS`)**：`13–14` (1) → `10–12` (2) → `6–9` (3) → `< 6` (4)。
  - **腎臟 (`SCr mg/dL` 或尿量)**：`1.2–1.9` (1) → `2.0–3.4` (2) → `3.5–4.9` 或 `< 500 mL/d` (3) → `≥ 5.0` 或 `< 200 mL/d` (4)。
- **🚨 `SSC 2021` 篩檢紅線與檢驗干擾因子**：
  - **強烈反對單獨以 `qSOFA ≥ 2`（RR ≥ 22、SBP ≤ 100、GCS < 15）篩檢敗血症**（敏感度僅 `~50%`，易延誤給藥；改用 `NEWS2` / `MEWS` / `SIRS` 篩檢）。
  - **Procalcitonin (`PCT`) 限制**：**不可單靠 `PCT` 決定是否「啟動」抗生素**（早期或局部膿瘍可假陰性；嚴重外傷、大手術、心因性休克、CKD `eGFR < 30` 可假陽性）；核心價值在於指導**停藥**（`PCT < 0.5 ng/mL` 或較峰值降 `≥ 80%`）。
  - **Lactate 假性干擾**：止血帶綁太久、抽血未冰浴延遲送檢、肝衰竭清除受阻、`Epinephrine / Linezolid / Metformin` 均會致非缺氧性 **Type B 乳酸飆高**。

---

## §2. 病因、誘因與病生理分型

- **常見解剖感染源佔比**：肺部 (`~40–50%`) > 腹腔／膽道 (`~20%`) > 泌尿道 (`~15%`) > 軟組織／導管 `CLABSI` (`~10%`) > 中樞神經／心內膜炎。
- **敗血性休克病生理四部曲（直指臨床選藥）**：
  1. **血管麻痺 (`Vasoplegia`)**：PAMP/DAMP 結合 `TLR` → `NF-κB` 釋放 `TNF-α / IL-1β / IL-6` → 血管平滑肌 **`iNOS` 大量產 `NO`** ＋ **`K_ATP` 通道開啟超極化** ＋ 相對 **`Vasopressin` 耗竭** → **`SVR` 崩跌**（`CO ↑`, `SVR ↓↓`, `ScvO2 ≥ 70%`）。
  2. **內皮糖萼脫落 (`Endothelial Glycocalyx Shedding`)**：微血管滲漏 → 過度灌注等張液將直接滲入肺泡、腸壁與腎包膜（加重 ARDS、腹腔高壓與 AKI！）。
  3. **免疫血栓與細胞病變缺氧 (`Immunothrombosis & Cytopathic Hypoxia`)**：組織因子活化併 `Protein C / Antithrombin` 耗竭 → 瀰漫微血栓 (`SIC / DIC`) ＋ 粒線體氧化磷酸化受阻 → 即使 `MAP ≥ 65`，微循環與 `CRT` 仍持續異常。
  4. **敗血性心肌病變 (`Sepsis-Induced Cardiomyopathy, SICM`)**：`20–50%` 休克病人出現急性雙心室收縮／舒張下降（或 Takotsubo 型），**`7–10 天` 內完全可逆**；POCUS 見低 EF 併高 Lactate / 低 `ScvO2 < 65%` 時，須評估疊加 `Dobutamine` 或 `Epinephrine`。
- **🚨 絕對不可漏診的五大偽裝者（Sepsis Mimickers）**：① 腎上腺危象 (`Adrenal crisis`)；② 急性壞死性胰臟炎／腸系膜缺血；③ 大面積肺栓塞 (`PE`) 或心包填塞；④ 惡性症候群 (`NMS` / `Serotonin syndrome`) / 甲狀腺風暴；⑤ `HLH`（噬血球症候群：`Ferritin > 10,000`, `TG ↑`, `Fibrinogen ↓`）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與黃金 1 小時啟動（0–15 min）
1. **生命徵象與灌流分型**：立即量 `MAP`、血氧、神智 (`GCS`)、床邊指端**微血管再充盈時間 (`CRT`, 正常 `< 3 秒`)**、花斑評分 (`Mottling score`)。
2. **立即抽 `2 套獨立血培養`（需氧＋厭氧，每套 `≥ 20 mL`，不同穿刺點；若有 CVC ≥ 48h 同步抽 1 套周邊＋1 套導管看 `DTP > 2h`）**＋ **ABG / VBG 含 `Lactate`**（若初始 `> 2 mmol/L`，每 `2–4 h` 追蹤清除率）＋ CBC/DC、BMP (`Na/K/Cl/HCO3/Cr`)、LFT、PT/aPTT/Fibrinogen/D-dimer。
3. **🚨 給藥順序紅線**：**先抽血培養 → 立刻打首劑廣效靜脈抗生素**，但**抽血絕不可延誤休克病人給藥超過 `45 分鐘`**（敗血性休克每晚 1 小時死亡率增 `~7–8%`）。
4. **床邊 `POCUS`（RUSH 協議）**：評估心臟收縮力（抓 `SICM`）、`IVC` 呼吸變異、雙肺 `B-lines`、腹水／膽囊／水腎（阻塞性腎盂腎炎須急引流！）。

### Step 2｜核心檢驗與感染源定位（1–6 h）
1. **依疑似部位採檢**：尿液分析＋培養（先拔舊導管留新管尿）、痰液 Gram stain/培養（含 `MRSA` 鼻拭子陰性預測值 `> 95%` 助早停 `Vancomycin`）、腹水／肋膜液穿刺、傷口深部組織培養。
2. **一線影像**：CXR；腹痛／黃疸／休克不明源 → **腹部＋骨盆顯影 CT**（切勿因 AKI 懼怕顯影劑而漏診穿孔、膽管炎或壞死性腸炎！）。
3. **動態容量反應性評估（灌完初期 `1–2 L` 後必做）**：執行被動抬腿試驗 (**`PLR`**) 搭配心超 `LVOT VTI` 變化 `≥ 10–12%`，或機械通氣竇律者看 **`PPV / SVV ≥ 12–13%`**，有反應才補液。

### Step 3｜進階感染源控制、快速分子定型與 48–72 h 降階（6–72 h — 🚨 順序紅線！）
1. **黃金 `6–12 小時` 感染源控制 (`Source Control`)**：阻塞性腎盂腎炎（急置 `PCN / Double-J`）、急性化膿性膽管炎（急 `ERCP`）、壞死性筋膜炎（急進開刀房清創）、膿胸（胸管）、腹腔穿孔／膿瘍（引流或手術）、**`CLABSI`（長 *S. aureus*、*P. aeruginosa*、*Candida*、隧道感染或休克 → 立即拔除 CVC！）**。
2. **抗藥機制精準分子檢測**：若血培養長出 `CRE`，**必先驗碳青黴烯酶基因型（`KPC` / `OXA-48` / `NDM-VIM-IMP`）**再選新藥（`KPC` 選 `CZA` 或 `MVB`；`OXA-48` 唯選 `CZA`；`NDM` 必用 **`CZA + Aztreonam`** 或 `Cefiderocol`！）。
3. **`48–72 小時` 強制抗生素降階審視 (Time-out)**：核對藥敏窄化光譜；若 `MRSA` 鼻拭子陰性且無皮膚／導管證據停 `Vancomycin`；符合 `BALANCE` 條件者鎖定 **`7 天`** 療程。

---

## §4. 風險分層與處置決策樹

### 4.1 抗生素啟動時鐘 (`SSC 2021`) 與 `BLING III` 延長輸注
> [!on-call] 敗血症抗生素時間窗與療程鐵律
> 1. **敗血性休克 或 高度確定敗血症**：**`≤ 1 小時`** 內打完首劑廣效靜脈抗生素。
> 2. **可能敗血症但「無休克」**：允許 **`≤ 3 小時`** 快速完成鑑別排查，確認感染再給藥（降非感染濫用）。
> 3. **給藥動力學（`BLING III` JAMA 2024）**：`Pip-Tazo`、`Cefepime`、`Meropenem` 第 1 劑給標準 **Loading dose（30 min）**，第 2 劑起改 **`3–4 小時` 延長輸注**（或 24h 連續輸注）以最大化 `fT>MIC`（90 天死亡率綜合分析 `NNT ≈ 26`）。
> 4. **療程革命（`BALANCE` NEJM 2024）**：一般革蘭陰性菌血症（含 ICU）已達臨床穩定與源控制 → **`7 天`** 非劣於 `14 天`（90d 死亡 `14.5% vs 16.1%`）。**🚨 絕對排除 7 天的五大紅線**：① ***S. aureus* / *S. lugdunensis*（≥ 14d）**；② ***Candida* 念珠菌血症**；③ **感染性心內膜炎 (`IE`)**；④ **未引流深部膿瘍／人工物**；⑤ **重度嗜中性球低下 (`ANC < 500`)**。

### 4.2 輸液復甦與升壓劑進階階梯
- **晶體液選擇**：首選 **平衡晶體液（`LR` / `Plasma-Lyte`）**降高氯代酸與 AKI（`SMART`）；**唯一例外：嚴重創傷性腦損傷 (`TBI`) 選 `0.9% NaCl`**。禁用人工膠體 (`HES/Starch`)；大量輸液需求或低白蛋白休克可輔助 `Albumin`。
- **限制性輸液＋早期升壓（`CLOVERS` NEJM 2023）**：不再機械式狂灌水；初期 `1–2 L`（傳統上限 `30 mL/kg` 僅作起點參考）後若仍低血壓，**即刻啟動升壓劑**，並每 **`30 分鐘`** 以 **`CRT < 3 秒`**（`ANDROMEDA-SHOCK`）＋ 動態前負荷導引補水。

### 表 4A｜敗血性休克升壓劑進階階梯與輔助類固醇處方表

| 階梯 | 藥物與標準劑量 | 臨床啟動切點與血流動力學目標 | 關鍵安全規範與毒性警示 |
| :--- | :--- | :--- | :--- |
| **第一線** | **`Norepinephrine (NE)`**<br>`0.01–3.0 mcg/kg/min` | 守 **`MAP ≥ 65 mmHg`**（`65 Trial`：高齡 `≥ 65 歲` 容許 `60–65 mmHg` 即可，勿硬拉至 75–85） | ✅ **免等插 CVC！** 可先經肘前窩以上近端 **`≥ 20G`** 周邊靜脈安全輸注（每 `1–2h` 查外滲；**外滲解毒劑：局部皮下注射 `Phentolamine 5–10 mg`**！） |
| **第二線** | **`Vasopressin`**<br>固定 **`0.03 units/min`** *(不滴定)* | 當 **`NE` 達 `0.25–0.5 mcg/kg/min`** 仍未達標即疊加（`V1` 非兒茶酚胺路徑） | 顯著減少 NE 劑量與 **心房顫動 (`AF`) 發生率**；切勿超過 `0.04 U/min`（防腸缺血與指端壞死） |
| **第三線** | **`Epinephrine`** (`0.01–0.5 mcg/kg/min`)<br>或 **`Angiotensin II`** (`ATHOS-3`) | 合併低 `CO` (`SICM`)／緩脈選 `Epi`；高腎素純血管麻痺頑固休克選 `Ang II` | `Epi` 易誘發 **`Type B` 乳酸飆高**與心律不整；`Ang II` 具血栓風險需預防；救援可用 **`Methylene Blue`**（禁 `G6PD` 缺乏及併 `SSRI` 防血清素症候群！） |
| **強心輔助** | **`Dobutamine`**<br>`2–20 mcg/kg/min` | 已補足容量、守住 `MAP ≥ 65`，但 `POCUS` 見 **`SICM` 低 EF ＋ 低灌流 (`ScvO2 < 65%` / 高 Lactate)** | 易誘快 `AF / VT` 與低血壓；切勿為追求超正常心輸出而常規使用 |
| **輔助類固醇** | **`IV Hydrocortisone 200 mg/d`** (`50 mg q6h`)<br>`±` **`Fludrocortisone 50 mcg PO QD`** `× 7d` | 持續需中等以上升壓劑（**`NE ≥ 0.25 mcg/kg/min` 逾 `4 小時`**）啟動 | **`APROCCHSS` (NEJM 2018)** 加 `Fludrocortisone` 降 90 天死亡 **`43% vs 49%` (`NNT ≈ 17`)**；副作用為高血糖、高鈉與 ICU 肌無力 |

---

## §5. 核心用藥比較表

<figure class="diagram-card">
<svg viewBox="0 0 900 250" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="IDSA AMR 2024多重抗藥菌選藥矩陣與敗血性休克升壓劑階梯及BALANCE七天療程圖解">
  <rect x="0" y="0" width="900" height="250" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 IDSA AMR 2024 多重抗藥菌秒殺選藥矩陣 ＆ 敗血性休克升壓階梯／BALANCE 7 天紅線</text>
  <g transform="translate(16,38)">
    <rect width="452" height="196" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--error, #dc2626)">① 台灣 ICU 抗藥革蘭氏陰性菌 (MDRO) 精準靶向</text>
    <text x="12" y="42" font-size="10" fill="var(--foreground, #0f172a)">• ESBL 菌血症 (MERINO)：禁 Pip-Tazo！一律 Carbapenem (Mero/Erta)</text>
    <text x="12" y="61" font-size="10" fill="var(--foreground, #0f172a)">• 誘導 AmpC (Enterobacter / K. aerogenes / C. freundii)：禁三代頭孢 ➔ Cefepime(MIC≤2)</text>
    <text x="12" y="80" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">• CRE-KPC：CAZ-AVI 或 Meropenem-Vaborbactam ｜ OXA-48：唯選 CAZ-AVI！</text>
    <text x="12" y="99" font-size="10" font-weight="800" fill="var(--error, #dc2626)">• CRE-NDM (金屬酶 MBL)：CAZ-AVI ＋ Aztreonam 雙藥協同（或 Cefiderocol）！</text>
    <text x="12" y="118" font-size="10" fill="var(--foreground, #0f172a)">• CRAB 鮑氏不動：Sulbactam-Durlobactam 或 高量 Unasyn (含9g Sulbactam/d)+第二藥</text>
    <text x="12" y="137" font-size="10" fill="var(--foreground, #0f172a)">• DTR-綠膿桿菌：Ceftolozane-Tazobactam 或 CAZ-AVI</text>
    <rect x="12" y="148" width="428" height="38" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.4"/>
    <text x="18" y="165" font-size="10" font-weight="800" fill="var(--success, #16a34a)">⚡ BLING III：β-lactam 首劑 Loading 後改「延長 3–4h 輸注」拉滿 fT&gt;MIC！</text>
    <text x="18" y="180" font-size="9.5" fill="var(--muted-foreground, #64748b)">*Tigecycline 血清與尿液濃度極低，絕對禁單用於菌血症或 UTI！</text>
  </g>
  <g transform="translate(482,38)">
    <rect width="402" height="196" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">② 敗血性休克升壓階梯 ＆ BALANCE 菌血症療程</text>
    <text x="12" y="42" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">1. 平衡晶體液 LR 復甦（免等 CVC，近端 ≥20G 周邊即可推 NE！）</text>
    <text x="12" y="61" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">2. 一線 Norepinephrine 控 MAP ≥65（外滲打皮下 Phentolamine！）</text>
    <text x="12" y="80" font-size="10" fill="var(--foreground, #0f172a)">3. NE 達 0.25–0.5 疊加 Vasopressin 0.03 U/min ＋ IV Hydrocortisone 200mg/d</text>
    <line x1="12" y1="92" x2="390" y2="92" stroke="var(--border, #cbd5e1)"/>
    <rect x="12" y="102" width="378" height="82" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="18" y="120" font-size="10.5" font-weight="800" fill="var(--success, #16a34a)">🔥 BALANCE (NEJM 2024)：一般革蘭氏陰性菌血症「7 天」足夠！</text>
    <text x="18" y="139" font-size="10" font-weight="800" fill="var(--error, #dc2626)">🚨 絕對禁用 7 天的五大排除紅線：</text>
    <text x="18" y="157" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">① S. aureus / S. lugdunensis（≥14d）｜ ② Candida 念珠菌血症</text>
    <text x="18" y="173" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">③ 感染性心內膜炎 IE ｜ ④ 未引流深部膿瘍/人工物 ｜ ⑤ 重度 ANC 低下</text>
  </g>
</svg>
</figure>

### 表 5A｜抗 MRSA 藥物（`Vancomycin` vs `Daptomycin` vs `Linezolid` vs `Ceftaroline`）五大維度比較表

| 藥名與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對禁忌與腎／肝調量紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Vancomycin`**<br>LD `25–30 mg/kg` IV（極重症上限 `3g`）→ `15–20 mg/kg q8–12h` | • 經驗性重症敗血症、MRSA 菌血症、腦膜炎、骨髓炎一線骨幹 | • 涵蓋 MRSA、MRSE、Ampicillin 抗藥 *Enterococcus*<br>• 2020 ASHP/IDSA 改以 **`AUC/MIC 400–600`** 取代單純 Trough 15–20，腎毒降 `~30–50%` | • **腎毒性 (`AIN / ATN`)**：尤其併 **`Pip-Tazo`** 協同傷腎（AKI 風險飆 `2–3×`！）<br>• 輸注反應（`Vancomycin Flushing` 放慢至 `≥ 1–2h`）<br>• 第 4 劑前追 TDM（或 Bayesian AUC） | • `CrCl < 50` 延長間隔至 `q24–48h`；HD 按透析前血中濃度給藥<br>• **MSSA 確診後必降階回 `Cefazolin/Oxacillin`**（續用 Vanco 死亡率高！）<br>• `MRSA MIC ≥ 2` 臨床失敗率高，應換藥 |
| **`Daptomycin`**<br>SSTI `4–6 mg/kg`；**菌血症／IE 高劑量 `8–10 mg/kg` IV QD** | • **MRSA 菌血症 / 右側或左側 IE**、Vanco 腎毒或 `MIC ≥ 2`、VRE 菌血症首選 | • 濃度依賴型**快速殺菌**（穿透 Biofilm 優於 Vanco）<br>• 腎毒性遠低於 Vancomycin；QD 給藥方便門診 OPAT | • **肌溶解症 (`CPK ↑`)**：每週必追 `CPK`（無症狀 `> 10× ULN` 或肌痛 `> 5× ULN` 停藥，並暫停 `Statin`！）<br>• 罕見**嗜酸性球肺炎 (`AEP`)** | • 🚨 **絕對禁用於任何肺炎！**（會被肺泡表面張力素 **`Surfactant` 100% 去活化失效**！）<br>• **`CrCl < 30` 或 HD**：改 **`q48h`**（劑量不減，僅拉長間隔！） |
| **`Linezolid`**<br>`600 mg IV 或 PO q12h` *(口服生體可用率 `100%`!)* | • **MRSA 院內肺炎 (`HAP/VAP`)**、VRE 感染、合併嚴重腎衰竭需避 Vanco、口服降階 | • 肺泡上皮襯液 (`ELF`) 濃度極高，**`ZEPHyR`** 顯示 MRSA 肺炎臨床治癒優於 Vanco (`57.6% vs 46.6%`)<br>• **具 50S 抑毒素作用**（可代 Clindamycin 治壞死性筋膜炎） | • **用藥 `> 2 週` 爆發骨髓抑制（血小板低下最常見，每週追 CBC！）**<br>• **粒線體毒性**：**`Type B` 乳酸中毒**、不可逆**視神經／周邊神經病變**（`> 28 天` 風險急升） | • 🚨 具弱 `MAOI` 活性：**禁併高劑量 `SSRI / SNRI / Meperidine`（防致命血清素症候群！）**<br>• ✅ **全腎功能／洗腎免調量**（但 CKD 血小板低下機率更高）；非菌血症／IE 首選（抑菌劑） |
| **`Ceftaroline`**<br>`600 mg IV q12h` *(菌血症／重症救援常增量至 `q8h`)* | • MRSA 社區／院內肺炎、嚴重 SSTI；或與 `Daptomycin` 併用救援**頑固性 MRSA 菌血症** | • 唯一具抗 MRSA 活性（結合 `PBP2a`）之五代頭孢菌素，兼具 β-lactam 快速殺菌與安全性<br>• `Daptomycin + Ceftaroline` 具「seesaw effect」強效清菌 | • Coombs test 轉陽（偶致溶血性貧血）、用藥 `> 2 週` 注意**嗜中性球低下**（追 CBC）<br>• **不涵蓋 `Pseudomonas` 或 `ESBL`** | • `CrCl 30–50`：`400 mg q12h`；`CrCl 15–30`：`300 mg q12h`；ESRD/HD：`200 mg q12h`<br>• 嚴重立即型 β-lactam 過敏史禁用 |

### 表 5B｜廣效抗革蘭陰性 β-lactam（`Cefepime` / `Pip-Tazo` / `Meropenem` / `Ertapenem`）五大維度比較表

| 藥名與精確劑量<br>（含延長輸注） | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對禁忌與腎／肝調量紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Cefepime`**<br>`2 g IV q8h`（Loading 30m → `3h` 延長輸注） | • 需抗 **`Pseudomonas`** 併經驗性併用 **`Vancomycin`**（避 Pip-Tazo 腎毒!）、嗜中性球發燒、**誘導性 `AmpC` (`MIC ≤ 2`)** | • **`ACORN` (JAMA 2023)**：與 Pip-Tazo 相比 14 天 AKI 風險較低且不增死亡<br>• 對 `AmpC` 穩定、可穿透血腦屏障（用於術後腦膜炎） | • **🚨 `Cefepime` 神經毒性 (`CIN`)**：意識混亂、肌陣攣、**非驚厥性癲癇重積 (`NCSE`)**（`ACORN` 神經障礙/譫妄率高於 Pip-Tazo：`20.8% vs 17.3%`）<br>• **不蓋厭氧菌**（腹腔／吸入必加 `Metronidazole`！） | • **`CrCl 30–60`**：`2g q12h`；**`CrCl 11–29`**：`2g q24h`；**`CrCl < 10 / HD`**：`1g q24h`（腎衰未減量極易誘發腦病變癲癇！） |
| **`Piperacillin-Tazobactam`**<br>`4.5 g IV q6–8h`（Loading 30m → `3–4h` 延長輸注） | • 腹腔感染、吸入性肺炎、需同時蓋 **`Pseudomonas` ＋ 厭氧菌 ＋ *E. faecalis*** 且不併 Vanco 者 | • 單藥廣涵蓋 GNB（含綠膿）、厭氧菌與部分革蘭陽性<br>• **`BLING III`** 延長輸注提升 ICU 臨床治癒率 | • **🚨 併 `Vancomycin` 顯著增加 AKI**（選 `Cefepime + Vanco` 更護腎！）<br>• 高鈉負荷（每 `4.5g` 含 `~11 mEq Na+`）、血小板功能異常 | • 🚨 **`MERINO` 紅線：ESBL 菌血症絕對禁用（即使藥敏 S！）**<br>• 不穿過 BBB（禁治腦膜炎）；`CrCl 20–40`：`2.25g q6h`（綠膿 `3.375g q6h`）；`CrCl < 20`：`2.25g q8h` |
| **`Meropenem`**<br>`1 g IV q8h`（腦膜炎／重度抗藥 `2 g IV q8h`，Loading → `3h` 延長輸注） | • **敗血性休克 ESBL 菌血症**、重度院內感染（需蓋綠膿＋厭氧）、中樞神經抗藥菌感染 | • **`MERINO`**：ESBL 菌血症 30d 死亡率 **`3.7%` 完勝 Pip-Tazo `12.3%`**<br>• **`BLING III`**：延長輸注顯著提升治癒；極低癲癇風險（遠優於 `Imipenem`） | • 強力篩選出 **`CRE` 與 `CRAB`**（穩定後應盡速降階！）<br>• 偶致肝指數升高、嗜酸性球增多、腹瀉 | • 🚨 **絕對禁併 `Valproic Acid (Depakine)`**（Carbapenem 會使 Valproate 血中濃度 **`24–48h` 驟降 `> 80%`** 引爆癲癇重積！）<br>• `CrCl 26–50`：`1g q12h`；`10–25`：`500mg q12h`；`< 10`：`500mg q24h` |
| **`Ertapenem`**<br>`1 g IV / IM QD` | • **非休克 `ESBL` 尿路／腹腔／菌血症**、門診 OPAT 每日一針降階首選 | • 涵蓋 `ESBL`、厭氧菌，**完全不具抗綠膿桿菌活性** → 不易篩選抗藥綠膿，屬優秀抗菌管理用藥 | • 高度蛋白結合（低白蛋白敗血性休克患者游離態清除極快，易濃度不足！）<br>• 具誘發癲癇風險（腎衰者留意） | • 🚨 **對 `Pseudomonas aeruginosa`、`Acinetobacter` 與 `Enterococcus` 100% 無效！**（勿用於院內休克經驗性治療）<br>• **`CrCl ≤ 30` 或 HD**：減半為 **`500 mg QD`**；亦禁併 `Valproic Acid` |

### 表 5C｜多重抗藥菌（`IDSA AMR 2024`）首選新藥五大維度對照表

| 目標抗藥菌與首選藥<br>（標準劑量） | 鎖定抗藥表型與時機<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對禁忌與腎／肝調量紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`ESBL` → `Meropenem` / `Ertapenem`**<br>*（單純膀胱炎改 `Nitrofurantoin / TMP-SMX / Fosfo`）* | • 任何 `ESBL-E` 菌血症或重症感染立即啟動 | • `MERINO` 證實死亡率降 `8.6%` (`3.7% vs 12.3%`)；降階非重症腎盂腎炎可轉口服 `TMP-SMX / FQ` | • 過度廣效易誘導 `CRE / CDI`；併 `Valproate` 致抽搐 | • 🚨 菌血症**禁降階 `Pip-Tazo` 或 `Cefepime`**（體內 `Inoculum effect` 失敗）<br>• 依 `CrCl` 調量（見表 5B） |
| **中高度誘導 `AmpC` (`HECK-Yes`) → `Cefepime`**<br>`2 g IV q8h` *(MIC ≤ 2)* | • ***E. cloacae*, *K. aerogenes*, *C. freundii*** 侵襲性感染 | • 弱 `AmpC` 誘導性＋抗水解，保留 Carbapenem；口服可降階 `TMP-SMX / FQ` | • 若 **`Cefepime MIC 4–8` (SDD)**，可能共帶 ESBL → 應改 **`Carbapenem`**<br>• 腎衰防 `Cefepime` 腦病變 | • 🚨 **即使初始藥敏顯示 `Ceftriaxone / Ceftazidime S`，侵襲性感染絕對禁用三代頭孢！**（*Serratia/Morganella/Providencia* 已改列低風險） |
| **`CRE-KPC / OXA-48` → `Ceftazidime-Avibactam (CZA)`**<br>`2.5 g IV q8h` (`2h` 輸注) | • **`KPC`**（與 `Meropenem-Vaborbactam` 並列首選）、**`OXA-48`（唯一首選！）**、部分 `DTR-PA` | • 較傳統 `Colistin` 方案降 30 天死亡率 **`9% vs 32%` (`CRACKLE`)**，且腎毒性銳減 | • 單用 `CZA` 治 `KPC` 約 `5–10%` 可能出現 `blaKPC` 突變抗藥（`MVB` 突變率更低）<br>• 追腎功能與腹瀉 | • 🚨 **單用對金屬酶 `NDM / VIM / IMP (MBL)` 100% 無效！**<br>• `MVB` 與 `Imipenem-Relebactam` 對 `OXA-48` 無效；`CrCl 31–50` 改 `1.25g q8h`、`16–30` 改 `0.94g q12h` |
| **`CRE-NDM (MBL)` → `CZA + Aztreonam` 協同**<br>`CZA 2.5g q8h` ＋ `Aztreonam 2g q8h` *(同步 2h 輸注)* 或 **`Cefiderocol 2g q8h`** (`3h` 輸注) | • 確診產金屬 β-內醯胺酶（`NDM / VIM / IMP`）之 `CRE` 立即啟動 | • **`MBL` 天生不水解 `Aztreonam`**，`Avibactam` 則封鎖共帶之 `ESBL/AmpC` → 雙藥協同將 30d 死亡率從 `44%` 降至 **`19%`**<br>• `Cefiderocol` 為鐵載體頭孢，單藥通殺 MBL | • `CZA + Aztreonam` 需確認管路相容性並同步輸注<br>• `Cefiderocol` 在 **`CREDIBLE-CR`** 中對 `CRAB` 死亡率較高（不作 CRAB 首選） | • `Aztreonam` 對嚴重青黴素過敏安全（唯對 `Ceftazidime` 過敏有側鏈交叉風險）<br>• `Cefiderocol`：`CrCl ≥ 120` 增至 **`2g q6h`**（防清除過快失效！）；`CrCl 30–59` 改 `1.5g q8h` |
| **`CRAB` → `Sulbactam-Durlobactam` ＋ `Carbapenem`**<br>*(無新藥：高量 `Amp-Sulbactam` 達 **`9g Sulbactam/d`** ＋ 第二藥)* | • **台灣 ICU 夢魘**：碳青黴烯抗藥 *A. baumannii* 重症肺炎／菌血症 | • **`ATTACK` (Lancet ID 2023)**：`Sulbactam-Durlobactam` 28 天死亡率 **`19% vs Colistin 32%`**，腎毒 **`13% vs 38%`** | • 無新藥時高量 `Unasyn 9g q8h`（延長 `4h` 輸注）須併 `Polymyxin B / Minocycline / 高量 Tigecycline` | • 🚨 **絕不可單藥治重症 CRAB！常規 Unasyn `1.5–3g q6h` 劑量完全不足！**<br>• 🚨 **`Tigecycline` 血清與尿液濃度極低，絕對禁單用於菌血症或 UTI！** |
| **`DTR-Pseudomonas` → `Ceftolozane-Tazobactam (C/T)`**<br>肺炎 **`3 g IV q8h`**（非肺炎 `1.5 g q8h`） | • 對傳統抗綠膿 β-lactam 與 FQ 全抗藥之 `DTR-PA` 首選（並列 `CZA` / `IMI-REL`） | • 對綠膿桿菌 `AmpC` 與外排幫浦具極高穩定性，較多黏菌素大幅降腎毒與死亡 | • 肺部感染必須使用**雙倍劑量 (`3g q8h`)** 才達標<br>• 需送驗排除 `MBL` 綠膿（MBL 改 `Cefiderocol`） | • 🚨 **`Ceftolozane-Tazobactam` 對任何 `CRE` 均無效！**（勿與 `CZA` 混淆）<br>• `CrCl 30–50` 減半；`CrCl 15–29` 減至 1/4 |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜休克四大血流動力學分型 ＆ `Type A vs Type B` 乳酸中毒鑑別表

| 臨床表型 | `CO / CI` | `SVR` | `CVP / PCWP` | `ScvO2 / SvO2` | 決定性床邊 POCUS 線索與一線搶救動作 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **分佈性休克（敗血性休克早期）** | **`↑`（或正常）** | **`↓↓`** | `↓` 或正常 | **`↑` (`≥ 70%`)** | 高動力心室（若 `SICM` 則轉低 EF）、`IVC` 塌陷 → 平衡晶體液＋早期 **`NE`**＋`1h` 抗生素 |
| **低血容性休克（出血／脫水）** | **`↓`** | **`↑↑`** | **`↓↓`** | **`↓` (`< 65%`)** | 雙室小且高動力（Kissing walls）、`IVC < 1.5 cm` 完全塌陷 → 輸血 (`pRBC`) 或等張晶體液＋止血 |
| **心因性休克（MI / ADHF）** | **`↓↓`** | **`↑↑`** | **`↑↑`** | **`↓↓` (`< 60%`)** | 嚴重低 EF / 節段室壁異常、雙肺瀰漫 `B-lines`、`IVC > 2.1 cm` 飽滿 → `NE` ＋ 強心藥 (`Dobut/Milrinone`) ＋ 評估 `MCS` |
| **阻塞性休克（PE / 填塞 / 張力氣胸）** | **`↓↓`** | **`↑↑`** | **`↑↑`** | **`↓↓`** | 心包積液右室塌陷（急穿刺）、`RV > LV` D-shape（PE 溶栓）、單側無肺滑動（急針刺減壓） |

| 乳酸中毒分型 | 核心機轉與代表病因 | 臨床線索與必驗項目 | 正確處置紅線 |
| :--- | :--- | :--- | :--- |
| **`Type A`（組織缺氧低灌流）** | 休克、腸系膜缺血、肢體壞死、嚴重低血氧／貧血、CO／氰化物中毒 | `CRT > 3s`、皮膚花斑、少尿、低血壓或腸壞死劇痛 | 導向灌流復甦（`CRT` 導引）、升壓、緊急清創／解除缺血 |
| **`Type B`（非缺氧機轉）** | **藥物**：`Epinephrine`、`Albuterol`、`Metformin (MALA)`、**`Linezolid` (>2w 粒線體毒)**、`Propofol (PRIS)`、`INH`；**代謝／腫瘤**：肝衰竭、**`Thiamine (Vit B1)` 缺乏**、血液腫瘤 (`Warburg`) | **血壓穩定、四肢溫暖、`CRT < 2s`、`ScvO2` 正常／偏高**，卻見乳酸持續 `> 4–6 mmol/L` | 🚨 **切勿看到乳酸高就盲目狂灌水致肺水腫！** 立刻停致病藥（如停 `Linezolid`）、酗酒／TPN 補 **`IV Thiamine 200–500 mg q8h`**、`MALA` 急洗腎 |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：藥敏報告寫 `ESBL-E. coli` 對 `Pip-Tazo` 顯示 `S`，就放心降階回 `Pip-Tazo` 治菌血症。**
   - `✅ 正解`：**`MERINO` (JAMA 2018)** 證實 ESBL 菌血症用 `Pip-Tazo` 30 天死亡率高達 **`12.3%`**（`Meropenem` 僅 **`3.7%`**），因體內高菌量 `Inoculum effect` 導致水解失敗。重症 ESBL 菌血症一律給 **`Meropenem / Ertapenem`**。
2. **`🚨 陷阱`：*Enterobacter cloacae* 菌血症藥敏顯示 `Ceftriaxone S`，就繼續打 `Ceftriaxone`。**
   - `✅ 正解`：`HECK-Yes` 三大中高度誘導 `AmpC` 菌（*E. cloacae*, *K. aerogenes*, *C. freundii*）接觸三代頭孢數日後會去抑制突變致臨床崩潰；侵襲性感染必換 **`Cefepime` (`MIC ≤ 2`)** 或 `Carbapenem`。
3. **`🚨 陷阱`：為了等住院醫師插好中央靜脈導管 (`CVC`)，讓敗血性休克病人 `MAP 48 mmHg` 拖延 40 分鐘才掛 `Norepinephrine`。**
   - `✅ 正解`：`SSC 2021` 明確建議**免等 CVC**，先經肘前窩以上近端 **`≥ 20G`** 大口徑周邊靜脈立刻啟動 `Norepinephrine` 守 `MAP ≥ 65`，每 `1–2h` 檢查外滲（備皮下 `Phentolamine`）。
4. **`🚨 陷阱`：套用 `BALANCE` 7 天新制，把金黃色葡萄球菌菌血症 (`SAB`) 或念珠菌血症打滿 7 天就停藥。**
   - `✅ 正解`：`BALANCE` 7 天短療程**嚴格排除 `S. aureus / S. lugdunensis`（至少 `≥ 14 天`）、`Candida`（轉陰後 `14 天`）、`IE`（`4–6 週`）、未引流膿瘍與重度 `ANC < 500`**！
5. **`🚨 陷阱`：經驗性敗血症將 `Vancomycin` 與 `Pip-Tazo` 並開，或把 `Daptomycin` 開給 MRSA 肺炎病人。**
   - `✅ 正解`：`Vanco + Pip-Tazo` 協同腎毒性使 AKI 飆升 `2–3 倍`，經驗性抗綠膿＋抗 MRSA 首選 **`Cefepime + Vancomycin`**；`Daptomycin` 會被肺泡 **`Surfactant` 100% 去活化**，嚴禁用於任何肺炎！
6. **`🚨 陷阱`：正在吃 `Valproic Acid` 控制癲癇的 ICU 病人，因 ESBL 感染開立 `Meropenem` 或 `Ertapenem`。**
   - `✅ 正解`：所有 `Carbapenem` 皆會抑制醯基葡萄糖醛酸水解酶，使 `Valproate` 血中濃度於 `24–48h` 驟降 **`> 80%`** 引爆癲癇重積！須換非 Carbapenem 抗生素或改用 `Levetiracetam`。
7. **`🚨 陷阱`：產金屬酶 `NDM-CRE` 菌血症單開 `Ceftazidime-Avibactam (CZA)`，或把 `Ceftolozane-Tazobactam` 當成 CRE 藥物開立。**
   - `✅ 正解`：`MBL (NDM/VIM/IMP)` 不被 `Avibactam` 抑制，必用 **`CZA + Aztreonam` 雙藥協同**或 **`Cefiderocol`**；`Ceftolozane-Tazobactam` 僅抗 `DTR-Pseudomonas`，對所有 `CRE` 完全無效。
8. **`🚨 陷阱`：MRSA 骨髓炎口服 `Linezolid` 第 3 週血壓正常卻見 `Lactate 6.5 mmol/L`，直覺以為敗血性休克猛灌生理食鹽水。**
   - `✅ 正解`：`Linezolid > 2 週` 抑制粒線體蛋白合成會引發 **`Type B` 乳酸中毒**（常伴血小板低下），灌水只會害病人肺水腫，正解為**立即停用 `Linezolid`** 並更換抗 MRSA 藥物。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份／期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`BALANCE`** (2024, *NEJM*) | 住院菌血症 (`n=3,608`, 含 ICU；排除 `SAB/Candida/IE`) | `7 天` vs `14 天` 抗生素 | 90 天死亡 **`14.5% vs 16.1%`**（差 `-1.6%`, `95% CI -4.0 to 0.8`, 達非劣性） | 確立無併發症革蘭陰性菌血症 **`7 天`** 為全球新標準 |
| **`BLING III`** (2024, *JAMA*) | ICU 敗血症 (`n=7,031`, 用 Pip-Tazo 或 Meropenem) | 連續／延長輸注 vs 間歇 30m 輸注 | 90 天死亡 `24.9% vs 26.8%` (`P=0.08`)；臨床治癒 **`55.7% vs 50.0%`**；統合分析降死亡 (`NNT ≈ 26`) | 確立重症 β-lactam Loading 後一律採 **`3–4h` 延長／連續輸注** |
| **`MERINO`** (2018, *JAMA*) | Ceftriaxone 抗藥 `E. coli / K. pneumoniae` (`ESBL`) 菌血症 (`n=391`) | `Pip-Tazo 4.5g q6h` vs `Meropenem 1g q8h` | 30 天死亡率 **`12.3% vs 3.7%`**（風險差 **`+8.6%`**, 提前終止！） | 終結爭議：**ESBL 菌血症絕對禁用 Pip-Tazo**，一律 `Carbapenem` |
| **`CLOVERS`** (2023, *NEJM*) | 敗血症誘發低血壓 (`n=1,563`) | 限制輸液＋早期升壓 vs 積極輸液 | 90 天死亡 **`14.0% vs 14.9%`**（差異無統計顯著，安全相當） | 打破機械式狂灌水迷思：初期 `1–2L` 後可**提早啟動 `NE`** |
| **`ANDROMEDA-SHOCK`** (2019, *JAMA*) | 敗血性休克 (`n=424`) | 每 `30m` **`CRT < 3s`** 導向 vs 每 `2h` 追 `Lactate` | 28 天死亡 **`34.9% vs 43.4%`** (`HR 0.75, P=0.06`)；72h 器官衰竭與輸液量顯著更少 | 確立床邊 `CRT < 3s` 為即時微循環復甦黃金指標 |
| **`APROCCHSS`** (2018, *NEJM*) | 頑固性敗血性休克 (`n=1,241`) | `Hydrocortisone 200mg/d + Fludrocortisone 50mcg` vs 安慰劑 | 90 天死亡率 **`43.0% vs 49.1%`** (`RR 0.88, P=0.03, NNT ≈ 17`) | 確立頑固休克（`NE ≥ 0.25` 逾 4h）疊加 `Hydrocortisone ± Fludrocortisone` |
| **`SMART`** (2018, *NEJM*) | ICU 危重病人 (`n=15,802`) | 平衡晶體液 (`LR/Plasma-Lyte`) vs `0.9% NaCl` | 30 天重大腎臟事件 (`MAKE30`) **`14.3% vs 15.4%`** (`P=0.04`)；敗血症亞群死亡率顯著更低 | 確立平衡晶體液為敗血症復甦首選（唯 `TBI` 除外） |
| **`ACORN`** (2023, *JAMA*) | 急診／ICU 需廣效抗綠膿抗生素成人 (`n=2,511`) | `Cefepime` vs `Pip-Tazo` | 14 天 AKI／死亡無顯著差（`OR 0.95`），但 `Cefepime` **神經障礙／譫妄較高 (`20.8% vs 17.3%`)** | 指導個體化取捨：腎差併 `Vanco` 慎防 Pip-Tazo 腎毒，但需嚴密防 `Cefepime` 腦病變 |
| **`ATTACK`** (2023, *Lancet ID*) | 重症 `CRAB` 肺炎／菌血症 (`n=181`) | `Sulbactam-Durlobactam + Imipenem` vs `Colistin + Imipenem` | 28 天全因死亡 **`19% vs 32%`**；腎毒性 **`13% vs 38%`** (`P<0.001`) | 促成 **IDSA AMR 2024** 將 `Sulbactam-Durlobactam` 列為 `CRAB` 首選 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【ID-2024新試驗】BALANCE 試驗 (NEJM Nov 2024) 針對住院菌血症 (Bloodstream infection) 的抗生素療程得出什麼結論？哪幾類菌血症絕對不可套用 7 天短療程？ :: A: **7 天抗生素療程完全非劣於 14 天**（90 天死亡率 14.5% vs 16.1%）；但絕對排除 ***S. aureus* / *S. lugdunensis*、*Candida* 念珠菌血症、感染性心內膜炎 (IE)、未引流膿瘍與嚴重嗜中性球低下者**！
- Q: 【ID-進階】血液培養長出 ESBL-producing E. coli，藥敏報告顯示 Piperacillin-Tazobactam 為 Susceptible (S)，可以降階改用 Pip-Tazo 嗎？依據哪項試驗？ :: A: 不可以！MERINO 試驗證實 ESBL 菌血症使用 Pip-Tazo 30 天死亡率高達 12.3%（Meropenem 僅 3.7%），重症 ESBL 菌血症應堅持使用 Carbapenem (Meropenem / Ertapenem)。
- Q: 【ID-進階】IDSA AMR 2024 定義具中高度誘導性 AmpC 風險的「HECK-Yes」三隻主要菌種為何？為何即使藥敏 S 仍禁用 Ceftriaxone？首選為何？ :: A: Enterobacter cloacae、Klebsiella aerogenes、Citrobacter freundii；因使用三代頭孢菌素極易於治療中誘導 AmpC 過度表現導致突發失敗；首選 Cefepime（前提 MIC ≤ 2）或 Carbapenem。
- Q: 【ID-進階】針對產生 NDM (Metallo-β-lactamase) 的 CRE 菌血症，為何單用 Ceftazidime-Avibactam 無效，而必須採用「CAZ-AVI + Aztreonam」合併療法？ :: A: MBL (NDM) 會水解幾乎所有 β-lactam 且不被 Avibactam 抑制，唯獨不能水解 Aztreonam；合併 CAZ-AVI 是利用 Avibactam 保護 Aztreonam 免被菌株共表現的 ESBL/AmpC 水解（或直接改用 Cefiderocol）。
- Q: 【ID-進階】IDSA AMR 2024 對重症 CRAB (碳青黴烯抗藥鮑氏不動桿菌) 的首選方案與無新藥時的替代高劑量策略為何？ :: A: 首選 Sulbactam-Durlobactam + Carbapenem；替代方案須採「高劑量 Ampicillin-Sulbactam（總量達 9 g Sulbactam/day）」合併第二種活性藥物（Polymyxin B / Colistin / Minocycline / 高劑量 Tigecycline）。
- Q: 【ID-進階】BLING III (JAMA 2024) 試驗支持重症敗血症使用 β-lactam 的哪一種給藥方式？藥動學原理為何？ :: A: 給予 1 劑 Loading dose 後改採「延長輸注 (3–4h) 或連續輸注」；因 β-lactam 屬時間依賴型殺菌，可最大化血中游離藥物濃度高於 MIC 的時間比例 (fT>MIC)。
- Q: 【ICU-升壓劑】敗血性休克使用 Norepinephrine 到什麼劑量時應疊加第二線 Vasopressin？周邊靜脈給 Norepinephrine 不慎外滲時的局部解毒劑為何？ :: A: 當 NE 達 **0.25–0.5 mcg/kg/min** 仍未達 MAP 65 時疊加固定劑量 **Vasopressin 0.03 units/min**（不須等插 CVC，可先由近端 ≥20G 周邊靜脈啟動）；外滲局部皮下浸潤解毒劑為 **Phentolamine**。
- Q: 【ID-進階】住院病人血壓穩定、手腳溫暖但 Lactate 持續 6 mmol/L，最近使用抗生素治療 MRSA 已滿 3 週，最應警覺哪一種抗生素引起的 Type B 乳酸中毒？ :: A: Linezolid（抑制粒線體蛋白質合成導致乳酸中毒，常伴隨血小板低下與周邊/視神經病變）。

---
**關聯筆記**：[[CAP_Pneumonia]] ｜ [[Infective_Endocarditis]] ｜ [[CNS_Infections_Meningitis]] ｜ [[AKI_Approach]] ｜ [[_ID_MOC]]
