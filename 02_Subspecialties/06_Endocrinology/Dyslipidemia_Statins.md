---
type: disease
subspecialty: Endo
aliases:
  - Dyslipidemia
  - Hyperlipidemia
  - 2026 ACC/AHA Dyslipidemia
  - PREVENT Calculator
  - Statin
  - Ezetimibe
  - PCSK9 Inhibitor
  - Inclisiran
  - Bempedoic Acid
  - Lipoprotein(a)
  - Hypertriglyceridemia
  - Icosapent Ethyl
  - Olezarsen
  - 高血脂症
  - 降血脂治療
  - 高三酸甘油脂血症
tags:
  - board/high-yield
  - Endo
  - CV
  - GI
  - senior-im
guideline_version: "2026 ACC/AHA/ADA Multi-Society Dyslipidemia Guideline (Mar 2026), ESC 2025 Lipid Update, Taiwan Lipid Guideline"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 1A：PREVENT / CAC / 確立 ASCVD / 極端高危各族群 LDL-C、Non-HDL 與 Lp(a) 達標表"
  - "表 5A：Statin 內部強度分級、CYP450 途徑、腎臟調量與肌肉／血糖特性比較表"
  - "表 5B：七大類降血脂藥（含 Bempedoic acid / Inclisiran / Icosapent ethyl / Olezarsen）五大維度比較表"
  - "表 6A：高三酸甘油脂分層（TG 135–499 護心 vs ≥500 防胰臟炎 vs ≥1000 FCS）與遺傳型血脂鑑別處置表"
---

# 血脂異常與高三酸甘油脂全解析 (2026 ACC/AHA & ESC)

> **一頁總綱**：**2026 年 3 月 ACC/AHA/ADA 多學會血脂指引**四大變革：**① 以納入 `eGFR` 與 `HbA1c`（去種族）之 `PREVENT-ASCVD` 取代舊版 PCE，並建議所有成人一生至少驗 1 次 `Lp(a)`**；**② 確立明確達標切點（確立 ASCVD `LDL < 55`、ESC／台灣反覆極高危 `< 40 mg/dL`）**；**③ Statin 肌痛不耐受救星 `Bempedoic acid`（肝專一 `ACSVL1` 活化、骨骼肌零毒性）與半年一針 siRNA `Inclisiran` 正式進駐非 Statin 陣容**；**④ 嚴重 `TG ≥ 1,000` 家族性乳糜微粒血症 (`FCS`) 首推抗 `ApoC-III` 新藥 `Olezarsen`（且 Statin 併用降 TG 藥絕對禁用 `Gemfibrozil`！）**。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 2026 ACC/AHA ＆ ESC / 台灣各族群 `LDL-C`、`Non-HDL-C` 與 `Lp(a)` 達標表（表 1A）
| 臨床風險等級 | 代表族群與定量切點 | 目標 `LDL-C` | 目標 `Non-HDL-C` (`ApoB`) | 第一線起始強度與升級紅線 |
| :--- | :--- | :---: | :---: | :--- |
| **極端高危 *(ESC / 台灣共識)*** | **2 年內反覆 `≥ 2` 次心血管事件**、ACS 併多支冠脈病變／DM／PAD／慢性腎病 | **`< 40 mg/dL`** *(台灣極高危 `< 55` / 多支 `< 40`)* | **`< 70 mg/dL`** (`ApoB < 55`) | 最高耐受**高強度 Statin ＋ 早期直上 `Ezetimibe` (± `PCSK9i`)** |
| **臨床已確立 `ASCVD`** | ACS / MI、穩定冠心病、缺血性中風 / TIA、PAD、主動脈瘤 | **`< 55 mg/dL`** *(且降幅 `≥ 50%`)* | **`< 85 mg/dL`** (`ApoB < 65`) | **高強度 Statin**：`Atorvastatin 40–80` 或 `Rosuvastatin 20–40 mg` |
| **重度原發高膽固醇 ／ 高危 DM ／ 高危初級** | 原發 **`LDL-C ≥ 190 mg/dL`**（查 FH！）；DM 併靶器官損傷或多重危險因子；**`PREVENT 10y ≥ 10%`** | **`< 70 mg/dL`** *(降幅 `≥ 50%`)* | **`< 100 mg/dL`** (`ApoB < 80`) | **高強度 Statin**（40–75 歲單純無併發症 DM 至少中強度，目標 `< 70–100`） |
| **中危初級預防** | **`PREVENT 10y 5–< 10%`**；或邊界 `3–< 5%` 併風險增強因子 / **`CAC 1–99`** | **`< 100 mg/dL`** *(降幅 `30–49%`)* | **`< 130 mg/dL`** | **中強度 Statin**（`CAC ≥ 100` 或 `≥ 75th` 百分位升至中高強度目標 `< 70`） |
| **低危 ／ `CAC = 0` 仲裁** | **`PREVENT < 3%`**；或中／邊界危照心臟 CT **`CAC = 0`** | 生活型態調整 | — | **`CAC = 0` 可安全暫緩 Statin `3–7 年`重評**（🚨 **吸菸、DM、早發 ASCVD 家族史不可靠 CAC=0 停藥！**） |

### 1.2 核心指標公式、高危基因指標與干擾陷阱
1. **`Non-HDL-C` ＝ `Total Cholesterol − HDL-C`**（包含所有致動脈硬化 ApoB 顆粒：LDL + IDL + VLDL + Lp(a)；當 **`TG > 200 mg/dL`** 時比 LDL-C 更準！）。
2. **`Lipoprotein(a) [Lp(a)]`（2026 指引建議全員一生驗 1 次！）**：90% 由遺傳決定，不受飲食或 Statin 影響（Statin 甚可能微升 10%）；**`≥ 50 mg/dL`（或 `≥ 125 nmol/L`）** 為強動脈硬化與**鈣化性主動脈瓣狹窄 (`AS`)** 獨立因子 → 更積極壓低 `LDL-C` 與 `ApoB`（`PCSK9i` 可降 ~25%）。
3. ⚠️ **檢驗干擾紅線**：
   - **Friedewald 公式算 `LDL-C`（`TC − HDL − TG/5`）**：**`TG ≥ 400 mg/dL` 完全失準**，必改用 **Martin-Hopkins / Sampson 公式**或直接測 `Direct LDL` / `ApoB`！
   - **急性期假低陷阱**：**急性 MI、敗血症、重大手術後 `24 h` 至 `6 週`** `LDL-C` 會急性期反應假性下降 `20–30%` → **ACS 必於發作 `24 小時內` 抽基線血脂**！
   - 非空腹抽血已獲指引認可篩檢，但若**非空腹 `TG ≥ 400 mg/dL`**，必補抽 **`12 小時空腹血脂`** 確認真 TG 與乳糜微粒！

---

## §2. 病因、誘因與病生理分型

1. **開藥前必排七大次發性高血脂（不治本吃 Statin 易爆橫紋肌溶解！）**：
   - **高 `LDL-C` 為主**：**原發性甲狀腺低下（🚨 開 Statin 前必驗 `TSH`！）**、**腎病症候群 (`Nephrotic syndrome`)**、**膽汁鬱積性肝病 (`PBC` — `Lipoprotein X` 假高 LDL!)**、Anorexia nervosa、藥物（`Cyclosporine`、蛋白酶抑制劑、`SGLT2i` 微升）。
   - **高 `TG` 為主**：**失控糖尿病 / 胰島素阻抗**、**過量飲酒**、肥胖／MASLD、CKD / 尿毒症、妊娠第 3 孕期、藥物（**口服雌激素、`Thiazide`、非選擇性 `β-blocker`、類固醇、非典型抗精神病藥、`Isotretinoin`、`Sirolimus`、`L-asparaginase`**）。
2. **三大遺傳性原發血脂症**：
   - **家族性高膽固醇血症 (`FH` — `LDLR` / `ApoB` / `PCSK9` 突變)**：雜合子 `HeFH` (`1:250`, `LDL 190–400`) 見**跟腱黃瘤 (`Tendon xanthoma`)**、早發角膜環 (`Arcus cornealis < 45y`)；純合子 `HoFH` (`LDL > 500`, 童年即 MI，需 `Evinacumab [ANGPTL3 mAb]` / 血漿分離術)。
   - **家族性乳糜微粒血症 (`FCS` — `LPL / APOC2 / APOA5 / GPIHBP1` 雙等位基因缺陷)**：`TG ≥ 1,000 mg/dL`、乳白血清、發疹性黃瘤 (`Eruptive xanthoma`)、視網膜脂血症 (`Lipemia retinalis`)、反覆急性胰臟炎（**缺 `LPL` 故傳統 `Fibrate` 幾乎無效，2026 首推 `Olezarsen`！**）。
   - **家族性混合型高血脂 (`FCHL`)**：最常見遺傳型（`1:100`），`ApoB` 過度合成致 LDL 與 TG 交替升高。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜初診病史、理學與風險分層（0–15 min）
1. **必問紅旗**：早發性 ASCVD 家族史（男 `< 55` 歲、女 `< 65` 歲）、既往急性胰臟炎史、酒精／雌激素／類固醇／精神科用藥史、肌痛／痛風史（影響 `Bempedoic acid` 選擇）。
2. **關鍵理學徵象**：跟腱／指節伸側黃瘤（`FH`）、手掌紋黃瘤（`Type III Dysbetalipoproteinemia`）、四肢伸側臀部**發疹性黃瘤 (`Eruptive xanthoma`, `TG > 1,000`)**、眼瞼黃斑瘤 (`Xanthelasma`)、`< 45 歲` 角膜弓、眼底視網膜脂血症。

### Step 2｜核心基線實驗室（開藥前必備！）
1. **標準血脂四項 ＋ 風險加驗**：`TC / TG / HDL-C / LDL-C`（`TG ≥ 400` 補空腹＋算 `Non-HDL-C`）、**終身驗 1 次 `Lp(a)`**、高 TG 或 DM 患者加驗 **`ApoB`**。
2. **必查次發病因與用藥安全基線**：**`TSH`（必抽！排甲低）**、**`ALT / AST`**（基準肝功能）、`HbA1c / FPG`、`Cr / eGFR`、`UACR`（算 `PREVENT-ASCVD`）。
3. ⚠️ **不常規抽 `CK`**：僅於**基準已有肌無力／肌痛、高齡、甲低、重度 CKD 或曾有 Statin 肌病史**時測基準 `CK`！

### Step 3｜進階仲裁、家族篩檢與療效追蹤（> 24 h — 🚨 嚴守順序紅線！）
1. **初級預防灰區仲裁**：`PREVENT 10y 3–9.9%` 猶豫是否終身吃藥 → 加照心臟無顯影 CT **`CAC Score`**（`0` 暫緩、`1–99` 中強度、`≥ 100` 中高強度）。
2. **調藥後追蹤時鐘**：啟動或調整任何降血脂藥後 **`4–12 週`** 複檢血脂確認 `LDL-C` 達標與降幅 `≥ 50%`；達標穩定後每 **`3–12 個月`** 追蹤。
3. **🚨 出現 Statin 相關肌肉症狀 (`SAMS`) 標準處理順序**：
   - 先抽 **`CK` ＋ `TSH` ＋ 檢查交互作用藥（CYP3A4 抑制劑／Gemfibrozil）**。
   - 若 **`CK > 10× ULN`** 或深色尿橫紋肌溶解 → **立即停藥＋積極靜脈水化**；若 `CK` 正常或輕升 → 暫停 **`2–4 週`** 觀察症狀消退（`De-challenge`）→ **換低親脂性／不同代謝路徑 Statin（如 `Rosuvastatin` 或 `Pitavastatin` 隔日或每週 2–3 次低劑量）**；**至少試過 `2` 種不同 Statin（含低劑量）仍無法耐受**，才界定為真性 Statin 不耐受 → 立即銜接 **`Bempedoic acid` ± `Ezetimibe` ± `PCSK9i`**！

---

## §4. 風險分層與處置決策樹

### 4.1 2026 `LDL-C` 四步達標階梯
> [!on-call] 確立 ASCVD (`< 55`) / 極端高危 (`< 40`) 加速達標路線
> 1. **Step 1｜最高耐受高強度 Statin**：`Atorvastatin 40–80 mg` 或 `Rosuvastatin 20–40 mg`（若極高危且基線 `LDL > 110–130` 預估單藥無法達標，**2026 指引鼓勵住院直接雙藥起步 `Statin + Ezetimibe`！**）。
> 2. **Step 2｜4–12 週未達標加 `Ezetimibe 10 mg QD`**：口服便宜安全，疊加額外再降 `~24%`。
> 3. **Step 3｜仍未達標升級 `PCSK9` 標靶**：單株抗體 **`Evolocumab / Alirocumab`**（最完整 CV 硬終點實證）或半年一針 siRNA **`Inclisiran`**（順從性最佳），再砍 **`50–60%`** 並降 `Lp(a) ~25%`。
> 4. **Statin 不耐受支線**：**`Bempedoic acid 180 mg` ＋ `Ezetimibe 10 mg` 複方（單靠口服直降 `38%`！）** ± `PCSK9i`（`CLEAR Outcomes` 降 MACE `13%`）。

### 4.2 高三酸甘油脂 (`Hypertriglyceridemia`) 三層急救與預防決策
1. **`TG 135–499 mg/dL`（已吃 Statin 之 ASCVD 或高危 DM）**：首要目標是**降心血管殘餘風險** → 加純化高劑量 EPA **`Icosapent ethyl 2 g BID`**（`REDUCE-IT` 降 MACE `25%`；禁拿市售混合魚油充數！）。
2. **空腹 `TG 500–999 mg/dL`**：首要目標轉為**預防急性胰臟炎** → 絕對戒酒、嚴控血糖、低脂飲食（脂肪 `< 20–25%`）＋ **`Fenofibrate`**（或高量處方 Omega-3；🚨 **絕禁 `Gemfibrozil` 併 Statin！**）。
3. **空腹 `TG ≥ 1,000 mg/dL`（`FCS` 或嚴重多基因乳糜微粒血症）**：極低脂飲食（`< 10–15%` 熱量）＋ **2026 指引首推抗 `ApoC-III` `Olezarsen`（或 `Plozasiran`）**；若**已發生急性高血脂胰臟炎 (`HTGP`)** 住院 → NPO ＋ **`IV Regular Insulin 0.1–0.3 U/kg/h`（同步配 D5W 防低血糖！）** 迅速激活殘餘 LPL 將 `TG` 壓破 `< 500 mg/dL`（伴休克／器官衰竭／低鈣酸中毒再評估血漿置換 `Plasmapheresis`）。

<figure class="diagram-card">
<svg viewBox="0 0 900 260" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="2026 ACC/AHA血脂新指引LDL-C階梯達標與Bempedoic acid肝專一機轉及高三酸甘油脂Olezarsen決策圖解">
  <rect x="0" y="0" width="900" height="260" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 2026 ACC/AHA 血脂新制：PREVENT / LDL-C 階梯標靶（含 Bempedoic acid）＆ 高三酸甘油脂 (Olezarsen) 圖解</text>
  <!-- Left: 2026 LDL-C Pathway -->
  <g transform="translate(16,38)">
    <rect width="440" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">① 2026 LDL-C 精準達標階梯（全員一生驗 1 次 Lp(a)！）</text>
    <text x="12" y="42" font-size="10" fill="var(--foreground, #0f172a)">• 初級預防用新 PREVENT 公式（含 eGFR + HbA1c）；猶豫時照 CAC (=0 可暫緩!)</text>
    <text x="12" y="61" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">• 目標：高危初級 &lt;70 ｜ 確立 ASCVD &lt;55 ｜ 反覆事件極高危 (ESC/台) &lt;40！</text>
    <line x1="12" y1="71" x2="428" y2="71" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="90" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">Step 1：高強度 Statin (Atorva 40–80 / Rosuva 20–40，降 ≥50%) [肌痛先驗 TSH!]</text>
    <text x="12" y="109" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">Step 2：未達標加 Ezetimibe 10mg (擋腸道 NPC1L1，再降 24%)</text>
    <text x="12" y="128" font-size="10" font-weight="700" fill="var(--success, #16a34a)">Step 3：加 PCSK9 mAb (Evolocumab/Alirocumab) 或 半年一針 siRNA Inclisiran</text>
    <rect x="12" y="138" width="416" height="56" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.5"/>
    <text x="18" y="156" font-size="10.5" font-weight="800" fill="var(--warning, #d97706)">🌟 Statin 不耐受王牌：Bempedoic acid (ACL 抑制劑 — CLEAR Outcomes)</text>
    <text x="18" y="174" font-size="9.5" fill="var(--foreground, #0f172a)">僅在肝細胞經 ACSVL1 活化（骨骼肌無此酵素＝零肌肉痛！）⚠️ 注意高尿酸痛風＆肌腱斷裂</text>
  </g>
  <!-- Right: Hypertriglyceridemia -->
  <g transform="translate(470,38)">
    <rect width="414" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--error, #dc2626)">② 高三酸甘油脂 (TG) 雙目標：護心 vs 防急性胰臟炎</text>
    <rect x="12" y="30" width="390" height="52" rx="5" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.4"/>
    <text x="18" y="48" font-size="10.5" font-weight="800" fill="var(--primary, #2563eb)">A. 輕中度 TG 135–499 mg/dL（吃 Statin 之 ASCVD / 糖尿病）：</text>
    <text x="18" y="66" font-size="9.5" fill="var(--foreground, #0f172a)">➔ 加純化高劑量 EPA「Icosapent ethyl 2g BID」(REDUCE-IT 降25% MACE；注意微增 AF!)</text>
    <rect x="12" y="90" width="390" height="52" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.4"/>
    <text x="18" y="108" font-size="10.5" font-weight="800" fill="var(--warning, #d97706)">B. 重度空腹 TG ≥ 500–999 mg/dL（防急性胰臟炎！）：</text>
    <text x="18" y="126" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">➔ 戒酒控糖低脂 ＋ Fenofibrate（🚨 併 Statin 絕對禁用 Gemfibrozil 防橫紋肌溶解死！）</text>
    <rect x="12" y="150" width="390" height="46" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.11"/>
    <text x="18" y="167" font-size="10" font-weight="800" fill="var(--error, #dc2626)">C. 🔥 TG ≥ 1,000 家族性乳糜微粒血症 FCS（缺 LPL，Fibrate 無效！）：</text>
    <text x="18" y="185" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">2026 指引首推抗 ApoC-III 反義寡核苷酸「Olezarsen」(或 Plozasiran)；急性胰臟炎打 IV RI！</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表

### 表 5A｜`Statin` 內部強度分級、代謝路徑 (`CYP`)、腎調量與臨床特性比較表
| `Statin` 代表藥 | 高強度 (`≥ 50%`) / 中強度 (`30–49%`) 劑量 | 親水／親脂與 `CYP` 代謝 | 腎臟調量紅線 (`eGFR / CrCl`) | 獨特臨床選藥優勢與配伍注意 |
| :--- | :--- | :--- | :--- | :--- |
| **`Atorvastatin`** | **高：`40–80 mg`**｜中：`10–20 mg` | 親脂｜**`CYP3A4`** | ✅ **全腎功能至洗腎免調量！**（肝膽排泄為主） | **CKD / 洗腎高強度首選**；避強 CYP3A4 抑制劑（`Clarithromycin / Itraconazole / Paxlovid` 暫停！） |
| **`Rosuvastatin`** | **高：`20–40 mg`**｜中：`5–10 mg` | **親水**｜極少 CYP（主 `CYP2C9`） | 🚨 **`CrCl < 30` 起始 `5 mg`、上限 `10 mg/d`！**（亞洲人亦從 `5 mg` 起） | 降 LDL 最強、少 CYP 交互作用；高劑量 `40 mg` 偶見無害性腎小管蛋白尿／血尿 |
| **`Pitavastatin`** | 中強度：**`1–4 mg QD`** *(無高強度)* | 親脂｜**極少 CYP**（`UGT` 葡萄糖醛酸化） | `eGFR 15–59` 起始 `1 mg`、上限 `2 mg/d` | 🌟 **對血糖最中性（最不增新發糖尿病！）**、**HIV 抗病毒藥最安全首選 (`REPRIEVE`)** |
| **`Pravastatin`** | 中強度：`40–80 mg` *(低：`10–20`)* | **親水**｜**非 CYP**（硫酸化） | `eGFR < 30` 從 `10 mg` 起 | 極少藥物交互作用（移植抗排斥藥／高齡多藥安全選項）；併 `Bempedoic acid` 限 `≤ 40 mg` |
| **`Simvastatin`** | 中強度：`20–40 mg` *(🚨 `80 mg` 禁新開!)* | 親脂｜**強 `CYP3A4`** | `eGFR < 30` 從 `5 mg` 起 | 交互作用與肌毒最高（併 `Amlodipine / Amiodarone` 限 `≤ 20 mg`；併 `Diltiazem / Verapamil` 限 `≤ 10 mg`；併 `Bempedoic` 限 `≤ 20 mg`） |

### 表 5B｜七大類降血脂藥（含 `Bempedoic acid / Inclisiran / Olezarsen`）五大維度比較表
| 藥物與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢、降幅與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與腎／肝紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **1. `Statins`**<br>`Atorva 40–80` / `Rosuva 20–40` QD | • **所有 ASCVD、DM、FH、中高危初級預防一線基石** | • 高強度降 `LDL ≥ 50%`；**每降 `1 mmol/L (38.7 mg/dL)` LDL 降 MACE `22%` (`CTT`)**<br>• 穩定斑塊抗發炎 | • 肌痛 `SAMS`（先驗 `TSH + CK`）、無症狀 `ALT` 輕升（`< 3× ULN` 不必停！）<br>• 新發 DM 微增 `~9%`（心血管獲益遠勝風險） | • 🚨 **懷孕、哺乳、活動性失代償肝硬化 (`Child C`) 絕對禁用！**（代償期 MASLD 與 B/C 肝完全安全！）<br>• 🚨 **絕禁併 `Gemfibrozil`** |
| **2. `Ezetimibe`**<br>`10 mg PO QD` *(阻腸道 `NPC1L1`)* | • **高強度 Statin 4–12 週未達標二線首選**；極高危可與 Statin 同步起步 | • 單用降 `LDL 18–20%`；**疊加 Statin 再降 `~24%`**<br>• **`IMPROVE-IT`**：ACS 後降 MACE `6.4%` (`HR 0.936`)，便宜極安全 | • 幾乎無肌肉或血糖副作用；極少見輕度腹瀉／肝指數微升 | • 中重度肝不全 (`Child B–C`) 不建議；**✅ 全腎功能至洗腎免調量！**（`SHARP` CKD 實證） |
| **3. `PCSK9` 單株抗體**<br>`Evolocumab 140 mg SC Q2W`<br>`Alirocumab 75–150 mg Q2W` | • `Statin + Ezetimibe` 仍未達標之確立 ASCVD、FH 或 Statin 不耐受高危 | • **降 `LDL 50–60%`** ＋ **順降 `Lp(a) 20–30%`**<br>• **`FOURIER / ODYSSEY`**：降 MACE `15%` (`HR 0.85`) | • 價格較高、輕微注射紅腫／類流感症狀；零肌痛、零肝毒、不增糖尿病 | • ✅ **無腎／肝調量限制**；罕見嚴重過敏停用（極低 `LDL < 20` 經 `EBBINGHAUS` 證實不傷認知！） |
| **4. `Inclisiran` (siRNA)**<br>`284 mg SC` 第 0、3 月 → **後每 `6 個月` 1 針！** | • 需 `PCSK9` 降幅但**自我注射順從性差**或偏好門診半年打 1 針之 ASCVD / FH | • GalNAc 肝導向降解 PCSK9 mRNA，**降 `LDL ~50%`**、降 `Lp(a) ~20%`<br>• **`ORION-10/11`**（`ORION-4` CV 硬終點進行中） | • 輕微注射處反應；長期 CV 硬終點待大型試驗完全收尾（急需強硬終點者仍首選 mAb） | • ✅ **輕中重度 CKD 與輕中度肝病免調量**；懷孕禁用 |
| **5. 🔥 `Bempedoic acid`**<br>`180 mg PO QD` *(抑制上游 `ACL`)* | • **2026 指引推薦：真性 Statin 肌痛不耐受一線口服替代**（配 `Ezetimibe` 複方降 `38%`！） | • **前驅藥僅在肝臟經 `ACSVL1` 活化（骨骼肌無此酵素 → 零肌肉毒性！）**<br>• **`CLEAR Outcomes`** (*NEJM* 2023)：降 4-point MACE **`13%`** (`HR 0.87`) | • 🚨 **兩大必考毒性**：阻腎小管 `OAT2` 致**高尿酸血症／誘發痛風 (`3.1% vs 2.1%`)**；罕見**肌腱斷裂 (`Tendon rupture`)**（尤其 `> 60y`、併用類固醇/FQ）；微升 Cr | • 🚨 痛風反覆發作慎用／先降尿酸；**禁併 `Simvastatin > 20 mg` 或 `Pravastatin > 40 mg`**<br>• `eGFR < 30` / 洗腎與 `Child C` 缺乏資料避用 |
| **6. `Icosapent ethyl`**<br>`2 g PO BID` 隨餐 *(純化 EPA)* | • **已吃 Statin 且 `TG 135–499 mg/dL` 之確立 ASCVD 或 DM ＋ ≥2 危險因子** | • **`REDUCE-IT`** (*NEJM* 2019)：大降 5-point MACE **`25%`** (`HR 0.75`, **`NNT = 21`**)、降 CV 死亡 **`20%`** | • 🚨 **顯著增加心房顫動 (`AF`) 住院 (`3.1% vs 2.1%`)** 與輕微出血傾向（注意併抗凝／抗血小板）<br>• 每日 4 顆大膠囊 | • 嚴重魚類／貝類過敏慎用；既有無控制 AF 權衡風險；✅ 腎衰免調量 |
| **7. `Fenofibrate` vs 🔥 `Olezarsen`**<br>• `Fenofibrate 145–160 mg QD`<br>• **`Olezarsen 80 mg SC Q1M`** | • `Fenofibrate`：**空腹 `TG ≥ 500`** 防胰臟炎（非 `FCS`）<br>• **`Olezarsen`**：**2026 指引首推 `TG ≥ 1,000` 家族性乳糜微粒血症 (`FCS`)** | • `Fenofibrate` 降 `TG 30–50%`（但 **`PROMINENT` 證實不降 CV 事件**！）<br>• **`Olezarsen` (`BALANCE` *NEJM* 2024)**：抗 `ApoC-III` ASO，**降 `TG 44–53%` 且大降急性胰臟炎 `88%`！** | • `Fenofibrate`：可逆微升 Cr `0.1–0.2`、膽結石、肌病<br>• `Olezarsen`：輕度血小板減少（追 `PLT`）、注射反應、高價 | • 🚨 **`Fenofibrate`：`eGFR < 30` 禁用、`30–59` 減量至 `48–54 mg`**、膽囊疾病／活動肝病禁用<br>• 🚨 **`Gemfibrozil` 絕對禁併任何 Statin！** |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜高三酸甘油脂分層處置 ＆ 主要遺傳性血脂症候群鑑別表
| 分層／表型 | 關鍵血脂數值特徵 | 臨床徵象與主要併發症 | 第一線處置與 2026 核心用藥 | 絕對紅線／勿犯錯誤 |
| :--- | :--- | :--- | :--- | :--- |
| **輕中度高 `TG`**<br>*(多基因 / 代謝症候群)* | **`TG 135–499 mg/dL`**<br>`HDL ↓`、小密 LDL | **主要威脅 ＝ ASCVD 心血管事件**（非胰臟炎！） | 1. 控糖減重戒酒 ＋ **高強度 Statin** 壓 `Non-HDL`<br>2. ASCVD/高危 DM 加 **`Icosapent ethyl 2 g BID`** | 🚨 **勿用 `Fibrate` 期待護心**（`PROMINENT` 陰性！）；**勿拿一般 EPA+DHA 混合魚油**（`STRENGTH` 陰性！） |
| **重度高 `TG`**<br>*(多因素乳糜微粒血症 `MCS`)* | **空腹 `TG 500–999 mg/dL`** | **急性胰臟炎風險起跳 (`~5%`)** | 嚴格戒酒、控糖、低脂飲食 (`< 20–25%`) ＋ **`Fenofibrate`** (± 處方 Omega-3 `4 g/d`) | 🚨 併 Statin **絕禁 `Gemfibrozil`**；先排失控 DM、酗酒與口服雌激素！ |
| **極重度 `TG` / `FCS`**<br>*(單基因 `LPL` 系統缺陷)* | **空腹 `TG ≥ 1,000 mg/dL`**（常 `> 2,000`；靜置頂層乳脂） | **急性胰臟炎高危 (`10–20%`)**、發疹性黃瘤、視網膜脂血症、肝脾腫大 | 極低脂飲食 (`< 10–15%`) ＋ **2026 指引首推抗 `ApoC-III` `Olezarsen`（或 `Plozasiran`）**；急性胰臟炎打 **`IV RI + D5W`** | 🚨 **單純 `Fibrate` 對 `FCS` 幾乎無效**（因體內根本缺 LPL！）；孕期 `TG > 1,000` 需專科飲食／血漿置換 |
| **家族性高膽固醇 (`HeFH` / `HoFH`)** | `HeFH` **`LDL 190–400`**；`HoFH` **`> 500`**（`TG` 正常！） | **跟腱黃瘤**、`< 45y` 角膜環、極早發冠心病（Dutch Lipid Clinic Score `> 8` 確診） | 終身**高強度 Statin ＋ `Ezetimibe` ＋ `PCSK9i`**（`HoFH` 加 **`Evinacumab`** / `LDL Apheresis`）＋ 家族級聯篩檢 | 🚨 **絕對不可用 `PREVENT` 算分來決定是否給藥**（`LDL ≥ 190` 直接跳過算分啟動高強度 Statin！） |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：吃 `Atorvastatin 40 mg` 的病人空腹 `TG 680 mg/dL`，為了防胰臟炎加開便宜的 `Gemfibrozil 600 mg BID`。**
   - `✅ 正解`：**`Gemfibrozil` 與任何 Statin 併用屬配伍死罪！** 它強效抑制肝臟 `OATP1B1` 與 Statin 葡萄醣醛酸化，使 Statin 血中濃度暴增引爆致命性**橫紋肌溶解症**！必須選 **`Fenofibrate`**（並依 `eGFR` 調量）。
2. **`🚨 陷阱`：門診見病人 `LDL 215 mg/dL` 立刻開 `Rosuvastatin 20 mg`，沒抽 `TSH`；兩週後病人全身劇痛、`CK 18,000` 橫紋肌溶解住院。**
   - `✅ 正解`：**高 LDL 開 Statin 前與出現 Statin 肌痛時「必驗 `TSH`」**！未治療之原發性甲狀腺低下會降低肝臟 LDL 受體清除（次發高膽固醇）並極度易化 Statin 橫紋肌溶解；補 `Levothyroxine` 後血脂常自然下降！
3. **`🚨 陷阱`：吃 `Atorvastatin 80 mg` 的冠心病病人 `TG 240 mg/dL`，醫師交代病人自己去藥局買「高濃度 EPA+DHA 綜合魚油 4 顆」護心。**
   - `✅ 正解`：**`STRENGTH` (*JAMA* 2020) 證實混合型 `EPA + DHA` 魚油完全零心血管保護！** 唯一具 MACE 實證的是處方級純化 EPA **`Icosapent ethyl 2 g BID` (`REDUCE-IT`, 降 25% MACE)**，同時須留意微增 **`AF`** 風險。
4. **`🚨 陷阱`：脂肪肝 (`MASLD`) 或慢性 B/C 肝病人 `ALT 68 U/L`（`1.7× ULN`），醫師擔心「Statin 傷肝」拒絕開立 Statin 導致病人心肌梗塞。**
   - `✅ 正解`：代償期 `MASLD / MASH`、慢性 B/C 肝與無症狀輕升 `ALT < 3× ULN` **完全不是 Statin 禁忌！** Statin 在脂肪肝安全、大幅降頭號死因（心血管病）甚可降肝癌風險；僅**活動性失代償肝硬化 (`Child C`) 或急性肝炎**才禁用。
5. **`🚨 陷阱`：Statin 肌痛不耐受且有反覆痛風發作史的病人，直接開立 `Bempedoic acid 180 mg QD` 而未查尿酸；或將 `Bempedoic acid` 與 `Simvastatin 40 mg` 併用。**
   - `✅ 正解`：`Bempedoic acid` 雖零肌痛，但抑制腎小管 `OAT2` 會**升高尿酸誘發急性痛風**（及罕見肌腱斷裂），須先控尿酸再評估；且併用 **`Simvastatin` 上限 `≤ 20 mg`**（`Pravastatin ≤ 40 mg`）防肌病！
6. **`🚨 陷阱`：52 歲吸菸且有糖尿病的初級預防病人，照心臟 CT 見 `CAC = 0`，於是醫師宣布「血管乾淨不用吃 Statin」。**
   - `✅ 正解`：**`CAC = 0` 的「暫緩保命符」不適用於現役吸菸者、糖尿病患或早發 ASCVD 家族史！** 這些族群常存在尚未鈣化的高危軟斑塊（`Non-calcified plaque`），仍應依指引啟動 Statin！
7. **`🚨 陷阱`：急性心肌梗塞病人住院第 3 天才抽血脂見 `LDL 78 mg/dL`，以為不高就只開中強度 Statin。**
   - `✅ 正解`：急性 MI 後 `24 h` 至 `6 週` `LDL-C` 會假性驟降 `20–30%`！**ACS 必在入院 `24 h` 內抽基準血脂**，且不論基準數值一律啟動**最高耐受高強度 Statin**（必要時同步加 `Ezetimibe`）直奔 **`< 55`（極高危 `< 40`）**！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`CTT` Meta-Analysis** (2010, *Lancet*) | `170,000` 例、26 個 Statin RCT | 高強度 vs 低強度 / 安慰劑 | **`LDL-C` 每降 `1.0 mmol/L (38.7 mg/dL)`** → MACE **`↓22%`**、全因死亡 **`↓10%`** | 奠定「Lower is Better」與 Statin 絕對基石地位 |
| **`IMPROVE-IT`** (2015, *NEJM*) | `18,144` 例近期 ACS | `Simvastatin + Ezetimibe` vs 單 Statin | LDL `53.7 vs 69.5`；7 年 MACE **`32.7% vs 34.7%`** (`HR 0.936`, `NNT = 50`) | 確立 **`Ezetimibe`** 為 Statin 後首選二線口服加藥 |
| **`FOURIER` / `ODYSSEY OUTCOMES`** (2017–18, *NEJM*) | `27,564` 穩定 ASCVD / `18,924` ACS | `Evolocumab` / `Alirocumab` vs 安慰劑 | LDL 壓至 **`30 mg/dL`**；MACE **`HR 0.85`**（降 **`15%`**）；`ODYSSEY` 全因死亡 `HR 0.85` | 推動確立 ASCVD 目標下修至 **`< 55 mg/dL`**（極高危 `< 40`） |
| **`CLEAR Outcomes`** (2023, *NEJM*) | `13,970` 例 Statin 不耐受高危患者 | **`Bempedoic acid 180 mg`** vs 安慰劑 | LDL 降 **`21.1%`**；4-point MACE **`11.7% vs 13.3%`** (`HR 0.87`, `NNT = 63`)；痛風 `3.1% vs 2.1%` | 讓 **`Bempedoic acid`** 正式進駐 2026 指引 Statin 不耐受核心推薦 |
| **`REDUCE-IT` vs `STRENGTH`** (2019 *NEJM* / 2020 *JAMA*) | 吃 Statin 併 `TG 135–499` 高危患者 | 純化 EPA **`Icosapent ethyl 4g`** vs 混合 EPA+DHA 魚油 | `REDUCE-IT` MACE **`HR 0.75`**（`NNT = 21`, AF `3.1% vs 2.1%`）；`STRENGTH` **`HR 0.99`（完全無效！）** | 護心降殘餘 TG 風險**僅限純化 `Icosapent ethyl`**，否定普通混合魚油 |
| **`PROMINENT`** (2022, *NEJM*) | `10,497` 例 T2DM 併 `TG 200–499` | `Pemafibrate` vs 安慰劑 | TG 降 **`26.2%`**，但 MACE **`HR 1.03`（無益！）**且增 VTE 與腎事件 | 終結「吃 Statin 加 Fibrate 護心」迷思（Fibrate 僅留作 `TG ≥ 500` 防胰臟炎） |
| **`BALANCE`** (2024, *NEJM* → **2026 指引**) | 基因確診家族性乳糜微粒血症 (`FCS`) | 抗 `ApoC-III` **`Olezarsen 80 mg Q1M`** vs 安慰劑 | 6 月空腹 TG 降 **`43.5%`**；急性胰臟炎事件 **`1 vs 11` 次 (`RR 0.12`, 降 88%!)** | 2026 ACC/AHA 正式推薦 **`Olezarsen`** 成為 FCS 防胰臟炎突破療法 |
| **`REPRIEVE`** (2023, *NEJM*) | `7,769` 例低中危 HIV 成人 | **`Pitavastatin 4 mg`** vs 安慰劑 | MACE 提前終止大降 **`35%`** (`HR 0.65`)，無顯著交互作用或血糖惡化 | 確立 `40–75` 歲 HIV 患者常規給 `Pitavastatin` 初級預防 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Endo/CV-2026血脂新制】2026 ACC/AHA 血脂指引對 Statin 不耐受肌肉痛患者推薦的口服新藥 `Bempedoic acid` 為何不會引起肌肉病變？但需注意哪兩項特殊副作用？ :: A: Bempedoic acid 為抑制上游 ATP citrate lyase (ACL) 之前驅藥，必須經肝臟專屬酵素「ACSVL1」才能活化，而骨骼肌完全沒有 ACSVL1 酵素故零肌肉毒性！但會抑制腎小管排尿酸導致「高尿酸血症／痛風發作」及罕見「肌腱斷裂」。
- Q: 【Endo/CV-高三酸甘油脂】吃 Statin 病人若因空腹 `TG 750 mg/dL` 需加 Fibrate 防胰臟炎，為何只能選 `Fenofibrate` 而絕對禁用 `Gemfibrozil`？若 `TG ≥ 1,000` 屬缺乏 LPL 之家族性乳糜微粒血症 (`FCS`)，2026 指引推薦哪支標靶新藥？ :: A: Gemfibrozil 會抑制 OATP1B1 與 Statin 葡萄醣醛酸化代謝，使 Statin 血中濃度暴增引發致命性橫紋肌溶解症！FCS 患者 2026 指引推薦合併極低脂飲食與抗 ApoC-III 反義寡核苷酸「Olezarsen」降低胰臟炎風險。
- Q: 【Endo/CV-魚油與篩檢】同樣吃 Statin 但 `TG 220 mg/dL` 之冠心病患者，為何 `REDUCE-IT` 成功降 25% 心血管事件而 `STRENGTH` 卻失敗？開立降血脂藥前必抽哪項甲狀腺指標？ :: A: REDUCE-IT 使用純化高劑量 EPA「Icosapent ethyl 2g BID」（注意心房顫動微增），而一般混合型 EPA+DHA 魚油 (STRENGTH) 無心血管獲益！高膽固醇開 Statin 前必驗「TSH」，因未治療之甲狀腺低下不僅是次發性高 LDL 主因，更會大幅誘發 Statin 橫紋肌溶解症！

---
**關聯筆記**：[[Diabetes_Calcium_Bone]] ｜ [[ACS_STEMI_NSTEMI]] ｜ [[Acute_Pancreatitis]] ｜ [[MASLD_Autoimmune_Metabolic_Liver]] ｜ [[_Endo_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
