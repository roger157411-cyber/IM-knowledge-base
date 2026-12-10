---
type: disease
subspecialty: CV
aliases:
  - 心臟衰竭
  - 心衰
  - HFrEF
  - HFpEF
  - HFimpEF
  - DHF
  - FMT
  - Diastolic Dysfunction
  - Cardiac Amyloidosis
  - 心衰六本柱
tags:
  - board/high-yield
  - on-call
  - CV
  - senior-im
  - gold-standard
guideline_version: "2026 Second Universal Definition (AHA/ACC/ESC/WHF) & 2026 ESC HF Guidelines"
style_version: "pocket-im-v2-gold"
review_status: gold
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：心衰竭六本柱個別劑量、使用時機、優缺點與禁忌症比較表"
  - "表 5B：ADHF 序貫利尿劑與靜脈強心／擴血管藥物比較表"
  - "表 5C：臨床四大瓶頸（低血壓／高血鉀／重度 CKD／AF）一秒選柱矩陣"
  - "表 6A：HFrEF vs HFpEF 病生理、PV Loop 與心超對照表"
  - "表 6B：縮窄性心包膜炎 vs 限制型心肌病變鑑別表"
---

# 心臟衰竭全解析 (Heart Failure: HFrEF / HFpEF / ADHF) `⭐ 小麻風格黃金範本`

> **一頁總綱**：**2026 第二版通用定義與 2026 ESC 指引**正式**取消 `HFmrEF`**，改為 **`HFrEF (LVEF < 50%)`、`HFpEF (LVEF ≥ 50% 且不曾 < 50%)`、`HFimpEF`（緩解期，禁停藥）**；治療重構為 **FMT（基礎）／AMT（附加）／GDIT（介入）**，並將 **`MRA` 推升至全 LVEF 光譜 Class I A**。臨床實戰鐵律：**急性期依 Forrester 四象限＋2h `Spot UNa` 強力去充血（別被 Pseudo-WRF 嚇停！）；慢性期以「六本柱」於住院即同步低劑量啟動、出院 `2–6 週` 加速滴定**。*(本篇為 [[STYLE_GUIDE]] §1–§8 全庫黃金範本)*

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 通用診斷要件（2026 2nd Universal Definition — 兩項必備）
1. **目前或曾經有心衰症狀及／或徵象**，由心臟**結構及／或功能異常**引起。
2. **並有客觀佐證（至少一項）**：
   - **利鈉肽升高**：
     - 門診慢性評估：`BNP ≥ 35 pg/mL` 或 `NT-proBNP ≥ 125 pg/mL`（合併 AF 門檻上調：`NT-proBNP ≥ 365 pg/mL`）。
     - 急性失代償：`BNP ≥ 100 pg/mL`（`< 100` 陰性預測值 > 90%）或 `NT-proBNP ≥ 300 pg/mL`；**年齡確診切點**：`< 50 歲 ≥ 450`、`50–75 歲 ≥ 900`、`> 75 歲 ≥ 1,800 pg/mL`。
     - ⚠️ **假低／假高干擾因子**：**假性偏低**＝肥胖（`BMI ≥ 30` 加速清除，HFpEF 甚可正常！）、閃電肺水腫極早期、縮窄性心包膜炎；**假性升高**＝高齡、CKD (`eGFR < 60`)、AF、PE、敗血症、吃 `ARNI` 時測 `BNP`（必改追 `NT-proBNP`！）。
   - **客觀充血或高充盈壓證據**：CXR 肺水腫、POCUS 雙側 `≥ 3` 條 B-lines、心超 `Average E/e' > 14`、或右心導管靜息 `PCWP ≥ 15 mmHg`（運動 `≥ 25 mmHg`）。

### 1.2 2026 最新表型分類與分期（Stage A–D）
| 分類／分期 | 精確 Cut-off 與條件 | 臨床與治療核心意義（內專必考紅線！） |
| :--- | :--- | :--- |
| **`HFrEF`** | **`LVEF < 50%`** ＋ 心衰症狀/徵象 *(原 HFmrEF 41–49% 已正式併入！)* | • 全區間適用**基礎四支柱 FMT**（`ARNI/ACEi`＋`BB`＋`MRA`＋`SGLT2i`）<br>• ⚠️ 41–49% 屬病生理與統合分析外推；**ICD / CRT 裝置門檻仍維持 `LVEF ≤ 35%`！** |
| **`HFpEF`** | **`LVEF ≥ 50%`** ＋ 症狀 ＋ 舒張／高充盈壓證據 ＋ **明文「不曾 `< 50%`」** | • **2026 ESC 兩支柱 FMT**：`SGLT2i` ＋ `MRA`（steroidal 或 `Finerenone`，全光譜 Class I A！）<br>• 肥胖 (`BMI ≥ 30`) 加 `GLP-1 / GIP RA`；積極排偽裝者（Amyloidosis / Constrictive） |
| **`HFimpEF`** | 曾 `LVEF < 50%`，經治療回升（常 `≥ 50%` 或增幅 `≥ 10%`） | • 屬 **Remission（緩解）非痊癒！絕不可改歸 HFpEF**<br>• **終身維持 FMT (Class I C)**（`TRED-HF` 停藥 6 月內 **40–44% 復發**！） |
| **Stage A / B** | A＝高危無結構病（HTN 目標 `< 130/80`）；B＝**無症狀但已有結構／EF 異常** | 🚨 **Stage B 禁套 Stage C 四支柱！** 2026 三條 Class I：`LVEF ≤ 40%` 給 `ACEi/ARB`、`LVEF < 50%` 給 `BB`、Post-MI `≤ 40%` 併徵象/DM 給 `Eplerenone` |
| **Stage C / D** | C＝現有或曾有症狀（在此分 HFrEF/HFpEF）；D＝最佳 FMT+AMT+GDIT 下仍頑固／反覆住院 | Stage D 依 **`I-NEED-HELP`** 轉介末期心衰中心（`INTERMACS 2–4` 評 LVAD / 心臟移植 / 安寧） |

### 1.3 ASE/EACVI 舒張功能異常切點 ＆ `H2FPEF` 評分
- **Step A 確認有無舒張異常（四大核心指標中符合 `≥ 3/4` 確診，`≤ 1/4` 正常，`2/4` 灰區加做 Diastolic Stress Echo 或運動 RHC 看 `PCWP ≥ 25`）**：
  1. `Septal e' < 7 cm/s` 或 `Lateral e' < 10 cm/s`
  2. `Average E/e' > 14`（`Septal > 15` / `Lateral > 13`）
  3. `LAVI > 34 mL/m²`（左室充盈壓長期升高的「HbA1c」，不受當下利尿波動影響）
  4. `TR Vmax > 2.8 m/s`（`PASP > 35 mmHg`）
- **Step B 舒張分級**：`Grade I`（`E/A ≤ 0.8` 且 `E ≤ 50 cm/s` → LAP 正常）→ `Grade II` 假正常化（`E/A 0.8–2.0` ＋ `≥ 2` 項補充指標異常，Valsalva 使 `E/A` 掉 `< 0.8` → **LAP 升高**）→ `Grade III` 限制性充盈（`E/A ≥ 2.0`, `DT < 140–160 ms` → **LAP 極高、順應性極差、預後最差**）。
- **`H2FPEF Score`（0–9 分）**：**H**eavy `BMI > 30` (2)、**H**TN `≥ 2` 藥 (1)、**A**F (3)、**P**H `PASP > 35` (1)、**E**lder `> 60y` (1)、**F**illing `E/e' > 9` (1) → `0–1` 排除、`2–5` 中度機率、**`6–9` 分 HFpEF 機率 `> 90%`**。

---

## §2. 病因、失代償誘因與病生理分型

- **急性失代償八大誘因（口訣 `FAILURES`）**：**F**orgot meds（停藥／高鹽攝取 — 最常見）、**A**rrhythmia（AF w/ RVR / 緩脈）、**I**schemia（ACS — 住院必排！）、**L**ungs / **L**ifestyle（肺炎 / PE / COPD 惡化）、**U**ncontrolled HTN（SCAPE 閃電肺水腫）、**R**enal failure / NSAIDs（水鈉滯留）、**E**ndocrine（甲亢/甲低/失控 DM）、**S**epsis / Anemia / 負性肌力藥（`Diltiazem`、`Verapamil`、`TZD`、`Itraconazole`）。
- **HFrEF 必查可逆病因**：冠心症（佔 `> 50–60%`）、心搏過速心肌病變（未控 AF / `PVC 負荷 > 10–15%`）、酒精、化療（Anthracycline / Trastuzumab）、甲狀腺疾病、心肌炎、周產期心肌病變、血鐵沉積症、Takotsubo。
- **HFpEF 必排三大偽裝者（Mimickers）**：① **`Cardiac Amyloidosis`（ATTR-CM / AL）**（雙側腕隧道早 5–10 年、腰椎狹窄、二頭肌腱斷裂 Popeye sign、高血壓「不藥而癒」、**ECG 低電壓卻心超 LVH**、GLS **Apical Sparing 紅心徵**）；② **`Constrictive Pericarditis`**（可手術治癒！）；③ **`HCM` / `Fabry` / 瓣膜病**。
- **核心病生理對比**：`HFrEF` 為心肌大量喪失＋體積負荷驅動**離心性肥大**（`RWT ≤ 0.42`, ESPVR 斜率變平右移）；`HFpEF` 為肥胖／共病致微血管內皮慢性發炎（`↓NO → ↓sGC → ↓cGMP → ↓PKG` → **Titin 磷酸化不足**）驅動**向心性肥大**（`RWT > 0.42`, EDPVR 陡峭上移、**極窄容量安全窗**且高度依賴 Atrial kick）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **Forrester 濕冷四象限定位（決定 15 分鐘內急救方向）**：
   - **充血（Wet vs Dry，`PCWP` 切點 `18 mmHg`）**：端坐呼吸、JVD `> 8 cmH2O`、肝頸靜脈逆流、雙下肺濕囉音、S3、下肢水腫、POCUS 雙側 B-lines ＋ `IVC > 2.1 cm` 且吸氣塌陷 `< 50%`。
   - **灌流（Warm vs Cold，`CI` 切點 `2.2 L/min/m²`）**：脈壓窄 (`< 25%` SBP)、四肢濕冷斑駁、意識變差、`Lactate > 2.0 mmol/L`、少尿 AKI。
2. **立即 12-lead ECG**（排 STEMI/OMI、抓 AF w/ RVR、LBBB `QRS ≥ 150 ms`、低電壓警訊）＋ **SpO2 / VBG or ABG** ＋ 血壓／心率監測。

### Step 2｜核心實驗室與一線影像（1–24 h）
1. **必抽檢驗**：`NT-proBNP`（或 BNP）、`hs-cTn`（連測排 ACS）、CBC、BMP（`Na/K/Cr/eGFR/HCO3`）、LFT（查鬱血肝／缺血肝）、`TSH`、`HbA1c`、Fasting Lipid、**鐵質四項（`Ferritin` + `TSAT`，即使無貧血亦必驗！）**。
2. **胸部 X 光 (CXR)**：心胸比 `> 0.5`、肺門蝶翼浸潤、Kerley B lines、上肺葉靜脈擴張、右側為主肋膜積水。
3. **經胸心臟超音波 (TTE)**：必讀 `LVEF (Biplane Simpson)`、`LVEDD` 與 `RWT`（`2×PWTd/LVIDd`，切點 `0.42`）、`RWMA`、舒張四指標（`e'`、`E/e'`、`LAVI`、`TR Vmax`）、次發 MR、`TAPSE < 17 mm`、`GLS` 應變圖。

### Step 3｜進階確診與病因定型（> 24 h — 🚨 嚴守順序紅線！）
1. **冠狀動脈評估**：新診斷 HFrEF 或合併心絞痛／RWMA → 心導管（CAG）或 CTCA。*`REVIVED-BCIS2`（穩定缺血性 `EF ≤ 35%` 單做 PCI 不優於最佳 FMT）vs `STICH`（多支病變 CABG 具 10 年生存優勢）*。
2. **🚨 懷疑 `Cardiac Amyloidosis` 絕對不可顛倒之二步驟**：
   - **Step 3a 先排除致命 `AL Amyloidosis`**：開齊 **`Serum Free Light Chains (κ/λ ratio)` ＋ `SPEP + Immunofixation` ＋ `UPEP + Immunofixation`** → 任一單株蛋白陽性即**絕不可單靠 PYP 診斷 ATTR**（`10–20%` AL 病人 PYP 也會亮 Grade 2–3！），必行組織切片＋質譜分型。
   - **Step 3b 確認無單株蛋白後 → `99mTc-PYP` 核醫閃爍攝影**：`Perugini Grade 2–3`（心肌攝取 ≥ 肋骨且 SPECT 確認為心肌）即可**免心肌切片確診 `ATTR-CM`** → 驗 `TTR` 基因 → 啟用 `Tafamidis` / `Acoramidis` / `Vutrisiran (HELIOS-B)`（**禁 Digoxin 與 Non-DHP CCB**；併 AF 不論分數一律抗凝！）。
3. **Cardiac MRI / 右心導管 (RHC)**：心肌炎／浸潤病看 LGE；休克或縮窄 vs 限制難分時做 RHC（`CPO < 0.6 W`、`PAPi < 0.9`、`Ventricular Discordance`）。

---

## §4. 風險分層與處置決策樹

### 4.1 急性失代償 (ADHF / DHF) 分流與 `Spot UNa` 利尿劑阻抗協議
> [!on-call] ADHF 急性去充血黃金時鐘（ESC 2021–2026）
> 1. **Profile B（Warm & Wet ~80%）**：若為高血壓肺水腫（`SCAPE`, `SBP > 160`）→ 立即 **`NIV (BiPAP/CPAP)` ＋ 高量 `IV Nitroglycerin`**（`50–200 mcg/min`）再配 IV Loop。
> 2. **首劑 `IV Furosemide`** ＝ 居家每日口服劑量 **`1–2.5 倍 IV`**（未曾用者 `20–40 mg IV`；`DOSE` 試驗 Bolus 與 Continuous 相當）。
> 3. **給藥後 `2 小時` 測 `Spot Urine Na`（或 `6 小時` 累積尿量）**：
>    - 達標：`Spot UNa ≥ 50–70 mEq/L` 且 `UOP ≥ 100–150 mL/h` → 維持 `q12h` 直至完全去充血。
>    - 未達標：**立即將 IV Loop 劑量倍增** → 仍不足立即啟動 **Sequential Nephron Blockade**（`IV Acetazolamide 500 mg QD × 3d` [`ADVOR`] 或 `Metolazone/Thiazide` [`CLOROTIC`] ＋ 住院早期加 `SGLT2i` [`EMPULSE`]）。
> 4. **Profile C（Cold & Wet — 心因性休克）**：`SBP < 90` 立即掛 **`Norepinephrine`** 守 `MAP ≥ 65` ＋ 強心劑（`Dobutamine` 或 `Milrinone`，見表 5B）；頑固休克（`CPO < 0.6 W`）評估短期 MCS（[[CCU_ECMO_MCS]]）。

### 4.2 慢性期「六本柱」住院→出院→門診四步驟啟動時序與裝置／末期決策
1. **Step 1｜住院去充血穩定 `24–72 h`（`EMPULSE`）**：先上幾乎不降壓又助利尿的 **`④ SGLT2i 10 mg QD`** ＋ **`③ 低量 MRA`**（`K+ ≤ 5.0`、`eGFR ≥ 30`）。
2. **Step 2｜去充血轉乾、無休克（出院前 — `PIONEER-HF`）**：補齊 **`① 低量 ARNI`**（`SBP ≥ 95–100`；原用 ACEi 必洗出 `36 h`）＋ **`② 低量實證 β-Blocker`**——**鐵律：「同時低劑量集滿四柱」遠勝「單一藥加到頂才開下一顆」！**
3. **Step 3｜出院後 `2–6 週` 快速滴定（`STRONG-HF`, Class I）**：每 **`1–2 週`** 追 `K+ / Cr / NT-proBNP` 調升至目標劑量（180 天死亡/再住院 `15.2% vs 23.3%`, **NNT ≈ 12**）。
4. **Step 4｜殘餘高危精準疊加 ⑤⑥ 柱、補鐵與裝置（AMT + GDIT）**：
   - 達最大耐受 BB 仍**竇律 `HR ≥ 70 bpm`** → 加 **`⑤ Ivabradine`**；近期惡化（`6 月內`住院或 `3 月內` IV 利尿劑）且 `LVEF < 45%` → 加 **`⑥ Vericiguat`**。
   - 缺鐵（`Ferritin < 100` 或 `100–299 + TSAT < 20%`）→ **IV 補鐵 (`FCM/FDI`)**（口服鐵無效）。
   - 最佳 FMT **`≥ 3 個月`** 仍 **`LVEF ≤ 35%`**：評估 **ICD**（缺血性 Class I；非缺血性 `DANISH` 獲益集中 **`≤ 70 歲`** Class IIa）、**CRT**（竇律＋**`LBBB + QRS ≥ 150 ms`** Class I）、**TEER/MitraClip**（`COAPT` 不成比例嚴重次發 MR 且 `LVEDD < 70 mm`）。
   - **Stage D (`I-NEED-HELP`) ＆ 心腎症候群 (`CRS 1–5`)**：
     - 轉介口訣 **`I-NEED-HELP`**：Inotropes / NYHA IIIB–IV / End-organ dysfunction / EF ≤ 35% / Defibrillator shocks / Hospitalizations (>1/yr) / Edema 頑固 / Low BP (≤90) / Prognostic med intolerance；最經典 LVAD 評估時機為 **`INTERMACS 2–4`**（1 級休克先用短期 MCS 橋接）。
     - **HeartMate 3 LVAD**：連續流無脈搏以 **Doppler 第一聲 = MAP（目標 `70–80 mmHg`）**；三大併發症為 GI 出血（高剪力致 Acquired vWD + AVM）、Driveline 感染、右心衰／中風；**`ARIES-HM3` (JAMA 2023)** 證實單用 `Warfarin (INR 2.0–3.0)` **免加 Aspirin** 降出血 `34%` 且不增血栓！
     - **CRS 1–5**：Type 1 急性心→腎（高 `CVP > 12–15` 腎靜脈背壓壓垮 `MAP − CVP`！）、Type 2 慢性心→腎、Type 3 急性腎→心、Type 4 慢性腎→心、Type 5 系統雙傷（敗血症/SLE/澱粉樣）。

---

## §5. 核心用藥比較表（使用時機・優缺點・禁忌症全展開）

<figure class="diagram-card">
<svg viewBox="0 0 900 415" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="心衰竭六本柱個別比較與住院到門診黃金啟動時機圖譜">
  <rect x="0" y="0" width="900" height="415" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">🏛️ 心衰竭「六本柱」個別特性對照 ＆ 住院→出院→門診黃金啟動時機圖譜（2026 ESC / ACC）</text>
  <rect x="16" y="36" width="576" height="20" rx="4" fill="var(--primary, #2563eb)" fill-opacity="0.12" stroke="var(--primary, #2563eb)" stroke-width="1"/>
  <text x="304" y="50" text-anchor="middle" font-size="10.2" font-weight="800" fill="var(--primary, #2563eb)">⭐ 基礎四支柱 FMT（HFrEF &lt;50% 全員一線 Class I ｜ 同時低劑量全上 → 2–6 週加速滴定）</text>
  <rect x="602" y="36" width="282" height="20" rx="4" fill="var(--warning, #d97706)" fill-opacity="0.14" stroke="var(--warning, #d97706)" stroke-width="1"/>
  <text x="743" y="50" text-anchor="middle" font-size="10.2" font-weight="800" fill="var(--warning, #d97706)">🚀 進階二支柱 AMT（特定殘餘風險精準補位）</text>
  <g transform="translate(16,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--primary, #2563eb)">① ARNI</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">Sacubitril/Valsartan</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="700" fill="var(--foreground, #0f172a)">• 降壓：強 (SBP≥95)</text>
    <text x="8" y="65" font-size="8.4" fill="var(--foreground, #0f172a)">• 腎/鉀：升 K+ · 慎用&lt;30</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--primary, #2563eb)">• 目標：97/103 BID</text>
    <text x="8" y="95" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">🚨 換 ACEi 洗出 36h!</text>
    <text x="8" y="109" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">追 NT-proBNP (非BNP)</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--primary, #2563eb)" fill-opacity="0.12"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.2" font-weight="800" fill="var(--primary, #2563eb)">時機：穩壓後住院即上</text>
  </g>
  <g transform="translate(162,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--error, #dc2626)">② 實證 BB</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">Biso / Carve / Meto-XL</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="700" fill="var(--foreground, #0f172a)">• 降壓：中 (降 HR!)</text>
    <text x="8" y="65" font-size="8.4" font-weight="700" fill="var(--success, #16a34a)">• 腎/鉀：洗腎皆可用!</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--error, #dc2626)">• 降猝死效力最強!</text>
    <text x="8" y="95" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">🚨 濕冷休克勿新開!</text>
    <text x="8" y="109" font-size="8.2" fill="var(--foreground, #0f172a)">低壓選 Biso 避 Carve</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--error, #dc2626)" fill-opacity="0.12"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">時機：去充血轉乾即上</text>
  </g>
  <g transform="translate(308,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--warning, #d97706)" stroke-width="1.8"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--warning, #d97706)">③ MRA</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">Spiro / Epler / Finer</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="700" fill="var(--success, #16a34a)">• 降壓：極微 (安全!)</text>
    <text x="8" y="65" font-size="8.4" font-weight="700" fill="var(--error, #dc2626)">• 腎/鉀：eGFR≥30 K≤5</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--warning, #d97706)">• 2026 全EF Class I!</text>
    <text x="8" y="95" font-size="8.2" fill="var(--foreground, #0f172a)">女乳症換 Eplerenone</text>
    <text x="8" y="109" font-size="8.2" fill="var(--foreground, #0f172a)">高鉀加 SZC/Patiromer</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--warning, #d97706)" fill-opacity="0.14"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.2" font-weight="800" fill="var(--warning, #d97706)">時機：住院早期並發上</text>
  </g>
  <g transform="translate(454,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--success, #16a34a)" stroke-width="2.2"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--success, #16a34a)">④ SGLT2i ⭐首發</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">Dapa / Empa 10mg QD</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="700" fill="var(--success, #16a34a)">• 降壓：極微 (~2mmHg)</text>
    <text x="8" y="65" font-size="8.4" font-weight="700" fill="var(--success, #16a34a)">• 腎/鉀：eGFR≥20 不升K</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--primary, #2563eb)">• 免滴定・全EF Class I</text>
    <text x="8" y="95" font-size="8.2" fill="var(--foreground, #0f172a)">不分 DM 均護心護腎</text>
    <text x="8" y="109" font-size="8.2" font-weight="700" fill="var(--error, #dc2626)">⚠️ 術前停 3–4d (euDKA)</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--success, #16a34a)" fill-opacity="0.16"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.2" font-weight="800" fill="var(--success, #16a34a)">時機：入院 24–72h 先上!</text>
  </g>
  <g transform="translate(602,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8" stroke-dasharray="4 2"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--primary, #2563eb)">⑤ Ivabradine</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">If 通道阻斷 (SHIFT)</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="800" fill="var(--success, #16a34a)">• 降壓：完全 0 mmHg!</text>
    <text x="8" y="65" font-size="8.4" font-weight="700" fill="var(--success, #16a34a)">• 腎/鉀：CrCl≥15 零升K</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--foreground, #0f172a)">• 劑量：5 → 7.5mg BID</text>
    <text x="8" y="95" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">🚨 AF 完全無效 (限竇律)</text>
    <text x="8" y="109" font-size="8.2" fill="var(--foreground, #0f172a)">副作用：閃光 Phosphenes</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--primary, #2563eb)" fill-opacity="0.12"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.1" font-weight="800" fill="var(--primary, #2563eb)">時機：竇律 HR≥70 補上</text>
  </g>
  <g transform="translate(746,62)">
    <rect width="138" height="148" rx="7" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8" stroke-dasharray="4 2"/>
    <text x="69" y="18" text-anchor="middle" font-size="10.8" font-weight="800" fill="var(--error, #dc2626)">⑥ Vericiguat</text>
    <text x="69" y="31" text-anchor="middle" font-size="8.3" fill="var(--muted-foreground, #64748b)">sGC 刺激劑 (VICTORIA)</text>
    <line x1="8" y1="37" x2="130" y2="37" stroke="var(--border, #cbd5e1)"/>
    <text x="8" y="51" font-size="8.4" font-weight="700" fill="var(--foreground, #0f172a)">• 降壓：微 (~1–2mmHg)</text>
    <text x="8" y="65" font-size="8.4" font-weight="800" fill="var(--success, #16a34a)">• 腎/鉀：eGFR≥15 零升K</text>
    <text x="8" y="79" font-size="8.4" font-weight="700" fill="var(--foreground, #0f172a)">• 劑量：2.5 → 10mg QD</text>
    <text x="8" y="95" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">🚨 禁 PDE5i / 長效NTG!</text>
    <text x="8" y="109" font-size="8.2" fill="var(--foreground, #0f172a)">NT-proBNP&lt;8000 最有效</text>
    <rect x="6" y="118" width="126" height="24" rx="4" fill="var(--error, #dc2626)" fill-opacity="0.12"/>
    <text x="69" y="133" text-anchor="middle" font-size="8.1" font-weight="800" fill="var(--error, #dc2626)">時機：近期心衰惡化後</text>
  </g>
  <g transform="translate(16,220)">
    <rect width="430" height="180" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.5"/>
    <text x="12" y="19" font-size="11.2" font-weight="800" fill="var(--primary, #2563eb)">⏱️ 臨床實戰四步驟：住院 ➔ 出院 ➔ 門診六本柱黃金上藥順序</text>
    <rect x="10" y="28" width="410" height="32" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.3"/>
    <text x="16" y="42" font-size="9" font-weight="800" fill="var(--success, #16a34a)">Step 1｜住院去充血穩定 24–72h (EMPULSE)：先上 ④ SGLT2i ＋ ③ 低量 MRA</text>
    <text x="16" y="55" font-size="8.3" fill="var(--muted-foreground, #64748b)">不降血壓且輔助利尿去水腫，確認 K+≤5.0、eGFR≥30 (SGLT2i 至 ≥20) 即可直接開！</text>
    <rect x="10" y="65" width="410" height="32" rx="5" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.3"/>
    <text x="16" y="79" font-size="9" font-weight="800" fill="var(--primary, #2563eb)">Step 2｜轉乾無休克 (出院前 — PIONEER-HF)：補齊 ① ARNI ＋ ② 低量 BB</text>
    <text x="16" y="92" font-size="8.3" fill="var(--muted-foreground, #64748b)">原則「同時低劑量集滿四柱」勝過單藥加到頂！原吃 BB 無休克時勿停 (可減半)</text>
    <rect x="10" y="102" width="410" height="32" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.3"/>
    <text x="16" y="116" font-size="9" font-weight="800" fill="var(--warning, #d97706)">Step 3｜出院後 2–6 週快速滴定 (STRONG-HF Class I)：每 1–2 週調升目標量</text>
    <text x="16" y="129" font-size="8.3" fill="var(--muted-foreground, #64748b)">密集追 K+ / Cr / NT-proBNP，180 天死亡/再住院大降 8.1% (NNT≈12)！</text>
    <rect x="10" y="139" width="410" height="33" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.3"/>
    <text x="16" y="153" font-size="9" font-weight="800" fill="var(--error, #dc2626)">Step 4｜殘餘高危精準加 ⑤⑥ 柱：竇律 HR≥70 加 Ivabradine ｜ 惡化加 Vericiguat</text>
    <text x="16" y="166" font-size="8.3" fill="var(--muted-foreground, #64748b)">並同步補齊：缺鐵打 IV FCM/FDI ｜ LVEF≤35% 滿 3 月評 ICD/CRT ｜ 肥胖 HFpEF 加 GLP-1</text>
  </g>
  <g transform="translate(456,220)">
    <rect width="428" height="180" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.5"/>
    <text x="12" y="19" font-size="11.2" font-weight="800" fill="var(--error, #dc2626)">🎯 門診／查房四大難題「一秒精準選柱」對照指南</text>
    <rect x="10" y="28" width="408" height="33" rx="5" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.2"/>
    <text x="16" y="42" font-size="9" font-weight="800" fill="var(--primary, #2563eb)">1. 低血壓 (SBP 85–95 無頭暈)：保 ④ SGLT2i + ③ MRA + ⑤ Ivabradine (零降壓!)</text>
    <text x="16" y="55" font-size="8.3" fill="var(--muted-foreground, #64748b)">BB 改 Bisoprolol 避 Carvedilol；ARNI 減量 24/26 BID 並先撤非必要 CCB/Nitrate</text>
    <rect x="10" y="66" width="408" height="33" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.2"/>
    <text x="16" y="80" font-size="9" font-weight="800" fill="var(--error, #dc2626)">2. 重度 CKD (eGFR 15–29)：② BB + ④ SGLT2i (≥20) + ⑤ Ivab + ⑥ Vericiguat (≥15)</text>
    <text x="16" y="93" font-size="8.3" fill="var(--muted-foreground, #64748b)">停 MRA（&lt;30）防高鉀；若無法耐受 RAASi 則以 Hydralazine + ISDN 替代後負荷保護</text>
    <rect x="10" y="104" width="408" height="32" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.2"/>
    <text x="16" y="118" font-size="9" font-weight="800" fill="var(--warning, #d97706)">3. 合併心房顫動 (AF)：① ARNI + ② BB + ③ MRA + ④ SGLT2i ± ⑥ Vericiguat</text>
    <text x="16" y="130" font-size="8.3" fill="var(--muted-foreground, #64748b)">🚨 排除 ⑤ Ivabradine（AF 完全無效！）＋ 依評分終身抗凝 (DOAC) ＋ 評估 PVI 電燒</text>
    <rect x="10" y="141" width="408" height="32" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.2"/>
    <text x="16" y="155" font-size="9" font-weight="800" fill="var(--success, #16a34a)">4. HFpEF (LVEF ≥50%)：④ SGLT2i + ③ MRA/Finerenone (雙柱 Class I) ± GLP-1/GIP</text>
    <text x="16" y="167" font-size="8.3" fill="var(--muted-foreground, #64748b)">肥胖 (BMI≥30) 加 Semaglutide / Tirzepatide (SUMMIT)；排除 ATTR-CM 偽裝者！</text>
  </g>
</svg>
</figure>

### 表 5A｜心衰竭「六本柱」個別劑量、使用時機、優缺點與禁忌症比較表
*(前四柱合用較舊時代單純 ACEi+BB 降全因死亡 **~73%**；肥胖型 HFpEF `BMI ≥ 30` 另加表型支柱 `GLP-1 / GIP-GLP-1 RA`)*

| 支柱與代表藥<br>（起始 → 目標劑量） | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與腎／鉀紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **① `ARNI`**<br>`Sacubitril/Valsartan`<br>`24/26` 或 `49/51` → **`97/103 mg BID`**<br>*(無法用改 `ACEi/ARB`)* | • 住院穩壓 (`SBP ≥ 95–100`) 後可直接啟動（`PIONEER-HF`，免先吃 ACEi）<br>• 所有 `HFrEF (<50%)` 一線基石 | • `PARADIGM-HF`：勝 Enalapril，降 CV 死亡／住院 **20%**、全因死亡 **16%**<br>• 強效降 `NT-proBNP` 並逆轉心室重塑 | • **降壓明顯 (`BP ↓↓`)**<br>• 輕升 `K+`、初期 `eGFR` 可逆微降<br>• 啟動／調量 `1–2 週` 追 `K+ / Cr`；**必追 `NT-proBNP`（BNP 假性升高!）** | • 🚨 **絕對禁與 `ACEi` 併用；`ACEi` 換 `ARNI` 必洗出 `36 小時`** 防血管性水腫<br>• 血管性水腫史、懷孕、雙側腎動脈狹窄絕對禁用<br>• `eGFR < 30` 從 `24/26 BID` 密追 |
| **② 實證 `β-Blocker`**<br>*限 3 藥*：<br>• `Bisoprolol 1.25 → 10 QD`<br>• `Carvedilol 3.125 → 25–50 BID`<br>• `Metoprolol-XL 12.5 → 200 QD` | • 住院去充血**轉乾 (`Euvolemic`)**、停用強心劑且無休克即低量導入<br>• 原長期服用者住院無休克**勿貿然全停**（可減半） | • **六柱中降「心因性猝死」與全因死亡 (~34%) 效力最強！**<br>• ✅ **全腎功能／洗腎皆安全**（`Bisoprolol` 腎差減半），不升 `K+` | • 降 `HR ↓↓`、降壓（`Carvedilol` 兼 α1 阻斷降壓最強）<br>• 初期疲倦；濕冷期新開或調過快易惡化心衰<br>• 低血壓／COPD 優先選 β1 選擇性 `Bisoprolol` | • 🚨 **嚴重濕冷休克、急性肺水腫、需 IV 強心劑當下嚴禁新開或加量！**<br>• 二／三度 AV Block（無節律器）、病竇、嚴重緩脈 (`HR < 50`)、重度未控氣喘禁用 |
| **③ `MRA`**<br>• `Spironolactone 12.5–25 → 50 QD`<br>• `Eplerenone 25 → 50 QD`<br>• `Finerenone 10–40 QD` *(HFpEF)* | • 住院早期去充血即可與 `SGLT2i` 同步啟動（幾乎不降壓！）<br>• **2026 ESC 全 LVEF 光譜 Class I A**（含 HFrEF 與 HFpEF！） | • 強力抗心肌纖維化；`RALES` 降死亡 **30%**、`FINEARTS-HF` 於 HFpEF 降心衰事件 **16%**<br>• **對 `BP` 影響極微**，低血壓易耐受 | • **最易高血鉀 (`K+ ↑↑`)**（啟動後 `1 週`、`4 週` 追 `K+/Cr`）<br>• `Spironolactone` 致**男性女乳症**（~10%，換 `Eplerenone` 解決！） | • 🚨 啟動門檻：**`eGFR ≥ 30`**（`Finerenone ≥ 25`）且 **`K+ ≤ 5.0 mEq/L`**<br>• `K+ 5.1–5.5` 優先加 **`SZC / Patiromer`** 守藥；`> 5.5` 減半或暫停<br>• 懷孕禁用 |
| **④ `SGLT2i` ⭐住院首發**<br>• `Dapagliflozin 10 mg QD`<br>• `Empagliflozin 10 mg QD` | • 🌟 **六柱中住院最早啟動（`EMPULSE` 入院 `24–72h` 穩定即上！）**<br>• **不分有無糖尿病、全 LVEF 光譜 Class I A** | • **起手即目標劑量，完全免滴定！**<br>• 降心衰住院 **~30%**、輔助利尿、護腎延緩洗腎、**反助降高鉀！**<br>• 僅微降 SBP `~2 mmHg` | • 泌尿生殖道黴菌感染（衛教清潔）<br>• 初期 `eGFR` 血流動力學微降 `10–25%`（容忍 `≤ 30%`，切勿亂停！）<br>• 罕見**正常血糖酮酸血症 (`euDKA`)** | • ✅ 可啟動至 **`eGFR ≥ 20`**（啟動後即使跌破 20，**洗腎前免停藥！**）<br>• Type 1 DM（防 DKA）、反覆敗血性 UTI 禁用<br>• ⚠️ **擇期手術前停 `3–4 天`**、急病禁食暫停 |
| **⑤ `Ivabradine`**<br>*(`Coralan` — 進階柱 5)*<br>`5 mg BID` (`≥75y` `2.5`) → **`7.5 mg BID`** | • 四柱達最大耐受 BB（或因低血壓/氣喘無法加 BB）後，**竇性節律且靜息 `HR ≥ 70 bpm`**（`LVEF ≤ 35%`）<br>• **低血壓高心跳族群救星！** | • 🌟 **對血壓影響 ＝ `0 mmHg`（完全不降壓！）**<br>• `SHIFT` 降心衰住院／CV 死亡 **18%**<br>• ✅ **`CrCl ≥ 15` 免調量、零升鉀！** | • 專一降 `HR`（目標 `50–60 bpm`，`< 50` 減量停藥）<br>• 獨特副作用：**視覺閃光 (`Phosphenes`)**（良性多自癒）、緩脈、微增 AF | • 🚨 **心房顫動 (`AF`) 完全無效且禁單靠其控率！**（僅作用竇房結 `If` 通道）<br>• 急性失代償、病竇／重度 AVB、重度肝硬化 (`Child C`)、強 `CYP3A4` 抑制劑、懷孕禁用 |
| **⑥ `Vericiguat`**<br>*(`Verquvo` — 進階柱 6)*<br>`2.5 → 5 → 10 mg QD` *(每 2 週倍增，隨餐)* | • 四柱下仍發生**近期惡化（`6 個月內`住院或 `3 個月內`需 IV 利尿劑）**且 `LVEF < 45%`<br>• **重度 CKD (`eGFR 15–29`) 或高鉀族群補位！** | • 修復 `NO–sGC–cGMP` 路徑；`VICTORIA` 降 CV 死亡或心衰住院 **10%**（`ARR 4.2%/yr`, `NNT ≈ 24`）<br>• ✅ **`eGFR ≥ 15` 免調量、零升鉀！** 僅微降 SBP `1–2 mmHg` | • 輕度低血壓、貧血（追蹤 Hb）<br>• ⚠️ **`NT-proBNP > 8,000 pg/mL` 獲益顯著減弱**（應於惡化穩定後盡早切入！） | • 🚨 **絕對禁用併用 `PDE-5i`（Sildenafil/Tadalafil）、長效 `Nitrate` 或 `Riociguat`**（致命低血壓！）<br>• 啟動需 **`SBP ≥ 100 mmHg`**；懷孕致畸絕對禁用 |
| *（表型補充 AMT）*<br>• **`Semaglutide` / `Tirzepatide`**<br>• **`Hydralazine + ISDN`** | • **肥胖型 HFpEF (`BMI ≥ 30`)**：`GLP-1 / GIP RA`<br>• **無法耐受 RAASi / `eGFR < 30` 或非裔 HFrEF**：`Hydralazine + ISDN` | • `SUMMIT`（Tirzepatide）降 HFpEF 惡化/CV 死亡 **38% (`HR 0.62`)**；`STEP-HFpEF` 大升 KCCQ<br>• `A-HeFT`：`Hydralazine+ISDN` 降死亡 **43%** | • `GLP-1`：GI 噁心、膽結石、術前防吸入<br>• `Hydralazine+ISDN`：TID 順從性差、頭痛、藥物性狼瘡 | • `GLP-1` 禁甲狀腺髓質癌/MEN2；`ISDN` 禁併 `PDE-5i` 或 `Vericiguat` |

### 表 5B｜ADHF 序貫利尿劑 ＆ 靜脈強心／擴血管藥物比較表

| 藥物與標準劑量 | 作用部位／血流動力學 | 最適臨床情境（When to Use） | 核心優勢（Pros） | 缺點、副作用與禁忌紅線（Cons & Contraindications） |
| :--- | :--- | :--- | :--- | :--- |
| **`IV Furosemide`**<br>居家 `1–2.5× IV`（未用者 `20–40 mg`）`q12h` | 亨利氏環上升支 `NKCC2` | 所有 **Warm & Wet** 一線去充血主軸 | 快速降 `PCWP`；`2h Spot UNa` 可即時量化倍增 | 低鉀／低鎂、代謝鹼中毒、高尿酸、耳毒性；Pseudo-WRF 勿誤停！ |
| **`IV Acetazolamide`**<br>`500 mg IV QD × 3d` (`ADVOR`) | 近端腎小管碳酸酐酶抑制 | IV Loop 阻抗，尤其**合併代謝性鹼中毒 (`HCO3 > 27`)** | `ADVOR` 成功去充血 **42.2% vs 30.5%**；低血鉀較輕 | 正常 AG 代酸 (`pH < 7.35`) 避用、磺胺過敏慎用；`eGFR < 10` 無效 |
| **`Metolazone` / `Thiazide`**<br>Metolazone `2.5–5 mg PO`（IV Loop 前 `30m`） | 遠端腎小管 `NCC` 序貫阻斷 | 頑固性利尿劑阻抗（高劑量 IV Loop 仍少尿） | 排水減重威力最強（`CLOROTIC`） | 🚨 **重度低血鉀（`40% vs 16%`！）**、低血鈉與 Cr 上升顯著高，必密集補鉀追 BMP |
| **`Dobutamine`**<br>`2–20 mcg/kg/min IV` | `β1 >> β2` 促效：`CO ↑↑`、輕降 `SVR` | **Cold & Wet 休克**（常併 `NE` 守 `MAP ≥ 65`）且未吃高量 BB 者 | 半衰期極短 (`~2 min`) 好調控，腎衰免調量 | 長期吃高量 BB 者效果差；增耗氧、易誘 **VT / 快 AF**、72h 耐受 |
| **`Milrinone`**<br>`0.125–0.75 mcg/kg/min` *(低壓免 LD!)* | **`PDE-3` 抑制劑**（繞過 β 受體）：`CO ↑↑`、**`SVR ↓↓`、`PVR ↓↓`** | **已長期吃高量 `β-blocker`**、**肺高壓／右心衰竭 (`RV failure`)** | 顯著降 `PVR` 救右心，不受 β-blocker 干擾 | 🚨 **腎臟排泄（`CrCl < 50` 劑量減半！）**、半衰期長 (`~2.5 h`)、擴血管低壓強（低壓禁 LD） |
| **`Levosimendan`**<br>`0.05–0.2 mcg/kg/min` | 鈣增敏劑 (`Troponin C`) ＋ `K-ATP` 擴張 | 已用 BB 之失代償／右心衰（不顯著增耗氧） | 活性代謝物延續 `7–10 天` 助脫離強心劑 | 低血壓、低血鉀、AF；半衰期長難以瞬間停藥 |
| **`IV Nitroglycerin` / `Nitroprusside`** | `NTG` 靜脈為主（高量擴動脈）；`NTP` 動靜脈均衡 | **高血壓肺水腫 (`SCAPE`, `SBP > 160`)**、急性重度 MR/AR | `NTG` `50–200 mcg/min` 快速降負荷免插管 | 🚨 **嚴重 AS、右室梗塞 (RV MI)、近期 `PDE-5i` 絕對禁用！** `NTP` 腎差大劑量防 **Cyanide 中毒** |

### 表 5C｜臨床四大瓶頸「一秒精準選柱」調藥矩陣

| 臨床瓶頸 | 保底留用哪幾柱？ | 精準調整與解套步驟 |
| :--- | :--- | :--- |
| **低血壓 (`SBP 85–95`, 無頭暈少尿)** | **`④ SGLT2i` ＋ `③ MRA` ＋ `⑤ Ivabradine`**（零降壓！） | 先撤非必要降壓藥（CCB/α-blocker/Nitrate）與過量利尿劑；BB 改 `Bisoprolol` 避 `Carvedilol`；ARNI 暫調 `24/26 BID`；竇律 `HR ≥ 70` 加零降壓 `Ivabradine` |
| **高血鉀 (`K+ 5.1–5.5 mEq/L`)** | **全四柱盡量保留！**（`SGLT2i`/`Ivab`/`Vericiguat` 均不升鉀） | **加鉀結合劑 `SZC` 或 `Patiromer` (`DIAMOND`)** 守住目標量 `MRA/ARNI`！排除 NSAID/低鹽醬油；僅 `K+ > 5.5` 才暫減半／停藥 |
| **重度 CKD (`eGFR 15–29`)** | **`② BB` ＋ `④ SGLT2i (≥20)` ＋ `⑤ Ivab (≥15)` ＋ `⑥ Vericiguat (≥15)`** | 停 `MRA` (`< 30`) 防高鉀；無法耐受 RAASi 改 **`Hydralazine + ISDN`**；容忍初期 `eGFR` 微降 `≤ 30%` |
| **合併心房顫動 (`AF`)** | **`① ARNI` ＋ `② BB` ＋ `③ MRA` ＋ `④ SGLT2i` ± `⑥ Vericiguat`** | 🚨 **排除 `⑤ Ivabradine`（AF 完全無效！）**；依 `CHA2DS2-VA` 終身 `DOAC`；症狀性 HFrEF+AF 積極評估 **PVI 電燒 (`CASTLE-AF`)** |

---

## §6. 診斷／表型鑑別比較表

<figure class="diagram-card">
<svg viewBox="0 0 900 265" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="縮窄性心包炎 Annulus Reversus 與急性心衰濕冷四象限圖解">
  <rect x="0" y="0" width="900" height="265" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 縮窄 vs 限制組織都卜勒 (Annulus Reversus) ＆ ADHF 濕冷四象限治療決策圖解</text>
  <g transform="translate(16,36)">
    <rect width="424" height="214" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="20" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">① 組織都卜勒 e&apos; 秒辨：正常 vs 縮窄心包炎 vs 限制心肌病</text>
    <line x1="20" y1="86" x2="404" y2="86" stroke="var(--border, #cbd5e1)" stroke-width="1.5"/>
    <text x="34" y="54" font-size="11" font-weight="700" fill="var(--muted-foreground, #64748b)">正常人</text>
    <path d="M 36 86 L 46 132 L 56 86" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5"/>
    <path d="M 74 86 L 84 156 L 94 86" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.5"/>
    <text x="26" y="174" font-size="10" fill="var(--foreground, #0f172a)">Lateral &gt; Septal</text>
    <text x="156" y="54" font-size="11" font-weight="700" fill="var(--error, #dc2626)">縮窄心包炎</text>
    <path d="M 164 86 L 176 158 L 188 86" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.8"/>
    <path d="M 206 86 L 216 118 L 226 86" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.5"/>
    <text x="142" y="174" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">Septal ≥8 &gt; Lateral!</text>
    <text x="144" y="191" font-size="10" fill="var(--foreground, #0f172a)">(Annulus Reversus)</text>
    <text x="296" y="54" font-size="11" font-weight="700" fill="var(--warning, #d97706)">限制型 / 類澱粉</text>
    <path d="M 310 86 L 320 108 L 330 86" fill="none" stroke="var(--muted-foreground, #64748b)" stroke-width="2.5"/>
    <path d="M 350 86 L 360 112 L 370 86" fill="none" stroke="var(--muted-foreground, #64748b)" stroke-width="2.5"/>
    <text x="294" y="174" font-size="10.5" font-weight="700" fill="var(--foreground, #0f172a)">雙側 e&apos; 皆 &lt;7 cm/s</text>
    <text x="296" y="191" font-size="10" fill="var(--muted-foreground, #64748b)">(心肌僵硬 + 紅心徵)</text>
  </g>
  <g transform="translate(456,36)">
    <rect width="428" height="214" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="20" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">② ADHF 濕冷四象限 (Forrester Profile: CI 2.2 × PCWP 18)</text>
    <rect x="14" y="32" width="194" height="82" rx="6" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)"/>
    <text x="22" y="50" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">A. Warm &amp; Dry（暖乾）</text>
    <text x="22" y="69" font-size="10.5" fill="var(--foreground, #0f172a)">CI ≥2.2, PCWP &lt;18</text>
    <text x="22" y="88" font-size="10.5" fill="var(--muted-foreground, #64748b)">門診積極滴定四支柱 FMT</text>
    <rect x="220" y="32" width="194" height="82" rx="6" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)"/>
    <text x="228" y="50" font-size="11.5" font-weight="700" fill="var(--primary, #2563eb)">B. Warm &amp; Wet（暖濕 ~80%！）</text>
    <text x="228" y="69" font-size="10.5" fill="var(--foreground, #0f172a)">IV Loop (2h 追 UNa &lt;50–70 倍增)</text>
    <text x="228" y="88" font-size="10.5" fill="var(--foreground, #0f172a)">高血壓肺水腫加高量 NTG！</text>
    <rect x="14" y="122" width="194" height="82" rx="6" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)"/>
    <text x="22" y="140" font-size="11.5" font-weight="700" fill="var(--warning, #d97706)">L. Cold &amp; Dry（冷乾）</text>
    <text x="22" y="159" font-size="10.5" fill="var(--foreground, #0f172a)">低灌流但無肺充血（小心右心衰）</text>
    <text x="22" y="178" font-size="10.5" fill="var(--foreground, #0f172a)">小量審慎試水 → 無效上強心藥</text>
    <rect x="220" y="122" width="194" height="82" rx="6" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)"/>
    <text x="228" y="140" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">C. Cold &amp; Wet（冷濕 — 心因休克！）</text>
    <text x="228" y="159" font-size="10.5" fill="var(--foreground, #0f172a)">SBP&lt;90 先掛 NE + Dobut/Milrinone</text>
    <text x="228" y="178" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">吃 BB/右心衰選 Milrinone；評估 MCS</text>
  </g>
</svg>
</figure>

### 表 6A｜`HFrEF` vs `HFpEF` 病生理、PV Loop 與心超參數全對照

| 比較項目 | **`HFrEF` (`LVEF < 50%`)** | **`HFpEF` (`LVEF ≥ 50%`, 不曾 `< 50%`)** |
| :--- | :--- | :--- |
| **核心病生理驅動** | 原發心肌大量喪失 → `RAAS / SNS` 強烈代償惡性循環 | 肥胖/HTN/DM 促冠脈微血管發炎 → **`↓NO → ↓sGC → ↓cGMP → ↓PKG`** → **Titin 僵硬** |
| **負荷與幾何重塑** | 體積負荷 → 肌節**串聯增生** → **離心性肥大**（腔大 `LVEDD ↑`、`RWT ≤ 0.42`、次發 MR） | 壓力負荷 → 肌節**並聯增生** → **向心性肥大**（壁厚 `≥ 12 mm`、腔小、`RWT > 0.42`、`LAVI > 34` 易 AF） |
| **PV Loop 與容量窗** | **ESPVR 斜率變平**、環整體右移（`LVEDV ↑↑`, `SV ↓`） | **EDPVR 陡峭上移** → **極窄容量安全窗**（多一點水即肺水腫；稍過度利尿即休克；高度依賴 **Atrial kick**） |
| **心超關鍵指標** | `LVEF < 50%`、`|GLS|` 顯著差（`-6%` 至 `-12%`）、常見 `RWMA` | `LVEF ≥ 50%` 但 `|GLS|` 常 `< 16–18%`；`e'` 降 (`<7/<10`)、`E/e' > 14`、`LAVI > 34`、`TR Vmax > 2.8` |
| **2026 基礎支柱 (FMT)** | **四支柱**：`ARNI/ACEi`＋`BB`＋`MRA`＋`SGLT2i` | **兩支柱**：`SGLT2i`＋`MRA`（`Spironolactone` 或 `Finerenone`）± 肥胖型 `GLP-1/GIP RA` |

### 表 6B｜縮窄性心包膜炎 (`Constrictive`) vs 限制型心肌病變 (`Restrictive / Amyloid`) 鑑別表

| 判讀指標 | **縮窄性心包膜炎 (`Constrictive` — 可手術治癒！)** | **限制型心肌病變 (`Restrictive / Amyloidosis`)** |
| :--- | :--- | :--- |
| **組織都卜勒 `e'`** | **`Septal e' ≥ 8 cm/s` 且 `Septal e' > Lateral e'`（`Annulus Reversus`！）** | **`Septal` 與 `Lateral e'` 雙側皆明顯下降 (`< 7 cm/s`)** |
| **中膈呼吸連動** | **明顯 `Septal bounce` / 吸氣時中膈推向左室** (`Ventricular Interdependence`) | 無顯著呼吸性中膈偏移 |
| **二尖瓣血流呼吸變異** | **顯著呼吸變異 (`Mitral E variation > 25%`)** | 無顯著變異 (`< 15%`) |
| **肝靜脈舒張逆流** | **吐氣期 (`Expiratory`)** 舒張逆流增強 | **吸氣期 (`Inspiratory`)** 逆流增強 |
| **右心導管壓力波形** | 皆見 Square root sign，但吸氣時 LV 與 RV 收縮壓**反向變動 (`Ventricular Discordance` — 最特異！)** | 吸氣時 LV 與 RV 收縮壓**同向變動 (`Concordance`)** |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：積極利尿時見 `SCr` 微升 `0.3–0.5 mg/dL` 就手軟停利尿劑甚至倒打生理食鹽水。**
   - `✅ 正解`：急性心腎症候群（CRS Type 1）多因**高 `CVP (> 12–15 mmHg)` 腎靜脈背壓壓垮腎灌流壓 (`MAP − CVP`)**。若合併體重降、肺音清、`NT-proBNP` 降 `≥ 30%` 且無低灌流，屬 **`Pseudo-WRF`（長期存活率反而更高！）**，絕不可因假性惡化提早停脫水。
2. **`🚨 陷阱`：`ACEi` 直接隔天換 `ARNI`，或吃 `ARNI` 後仍抽 `BNP` 追蹤療效。**
   - `✅ 正解`：`ACEi` 換 `ARNI` **必洗出滿 `36 小時`** 防 Bradykinin 血管性水腫（`ARB` 換 `ARNI` 免洗出）；`Sacubitril` 會抑制 `BNP` 降解致其假性升高，服 `ARNI` 一律追 **`NT-proBNP`**。
3. **`🚨 陷阱`：濕冷休克當下新開 `β-Blocker`；或相反地，平時已吃 `BB` 的 Warm & Wet 住院病人一入院就把 `BB` 全砍停。**
   - `✅ 正解`：急性濕冷休克或嚴重肺水腫**絕對禁新開／加量 BB**；但原已長期服藥且**無休克、無低灌流、無緩脈**者續用或減半劑量可顯著降低住院死亡與再住院。
4. **`🚨 陷阱`：把「無症狀＋`LVEF 45%`」套用 Stage C 四支柱；或把 `LVEF` 從 `30%` 進步到 `55%` 的病人改叫 `HFpEF` 並幫他停藥。**
   - `✅ 正解`：無症狀 `LVEF 45%` 屬 **Stage B**（僅依 2026 指引給 `BB`）；曾 `< 50%` 後回升者屬 **`HFimpEF`（緩解非痊癒）**，`TRED-HF` 停藥 6 月內 **40–44% 復發**，必終身維持 FMT！
5. **`🚨 陷阱`：懷疑 `Cardiac Amyloidosis` 未先驗單株蛋白就直接照 `99mTc-PYP` 診斷 `ATTR-CM`。**
   - `✅ 正解`：**`10–20%` 致命性 `AL Amyloidosis` 也會亮 `PYP Grade 2–3`！** 第一步必先驗齊 **`FLC + SPEP/IFE + UPEP/IFE`** 排除 AL 血液急症，全陰性才可解讀 PYP！
6. **`🚨 陷阱`：合併心房顫動 (`AF`) 的病人開立 `Ivabradine`，或將 `Vericiguat` 與 `PDE-5i / 長效 Nitrate` 併用。**
   - `✅ 正解`：`Ivabradine` 專一阻竇房結 `If` 通道，**AF 完全無效**；`Vericiguat` 與 `PDE-5i / 長效 Nitrate` 併用會誘發**致命低血壓**，屬絕對禁忌。
7. **`🚨 陷阱`：HFrEF 合併快 AF 給予 `Diltiazem / Verapamil`，或合併 DM 給予 `Pioglitazone (TZD)`。**
   - `✅ 正解`：Non-DHP CCB 負性肌力強、TZD 與 NSAID 致嚴重水鈉滯留，均會引爆 HFrEF 肺水腫休克（Class III: Harm；HFrEF 快 AF 急處改 `IV Amiodarone` 或 `Digoxin`）。
8. **`🚨 陷阱`：啟動 `SGLT2i / ARNI` 後 `eGFR` 掉 `20%` 就停藥，或 `K+ 5.2` 就直接拔掉 `MRA`。**
   - `✅ 正解`：容忍初期血流動力學 **`eGFR` 下降 `≤ 30%`**；`K+ 5.1–5.5` 優先加 **`SZC / Patiromer` (`DIAMOND`)** 守住四支柱！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`PARADIGM-HF`** (2014) | 慢性 HFrEF (`EF ≤ 40%`) | `ARNI` vs `Enalapril` | CV 死亡/心衰住院 **`HR 0.80`**；全因死亡 **`HR 0.84`** (`NNT ≈ 21`) | 確立 `ARNI` 優於 `ACEi` 成為柱 1 首選 |
| **`PIONEER-HF`** (2019) | 急性 HFrEF 住院穩壓後 | 住院直上 `ARNI` vs `Enalapril` | `NT-proBNP` 降幅多 **29%**；8 週再住院顯著降且安全 | 住院穩壓免先吃 ACEi 即可直接啟動 `ARNI` |
| **`DAPA-HF` / `EMPEROR-R`** (2019–20) | HFrEF（含無糖尿病！） | `Dapa` / `Empa 10 mg` vs 安慰劑 | CV 死亡/心衰住院 **`HR 0.74–0.75`** (`NNT ≈ 21`) | 確立 `SGLT2i` 不分有無 DM 皆為柱 4 Class I |
| **`EMPULSE`** (2022) | 急性心衰住院 `24–72h` 穩定後 | `Empagliflozin 10 mg` vs 安慰劑 | 90 天臨床綜合獲益 **`Win ratio 1.36`** | 支持住院極早期優先啟動 `SGLT2i` |
| **`STRONG-HF`** (2022) | 急性心衰出院前患者 | `2 週` 內高速滴定全劑量 FMT vs 常規 | 180 天死亡/再住院 **`15.2% vs 23.3%`** (`NNT ≈ 12`) | **2026 ESC 將「出院快速滴定」本身升格為 Class I** |
| **`FINEARTS-HF`** (2024) | `LVEF ≥ 40%` (HFpEF) | 非類固醇 MRA `Finerenone` vs 安慰劑 | 心衰惡化/CV 死亡 **`RR 0.84`** | **2026 ESC 將 `MRA` 推升為全 LVEF 光譜 Class I A！** |
| **`STEP-HFpEF` / `SUMMIT`** (2023–24) | 肥胖型 HFpEF (`BMI ≥ 30`) | `Semaglutide` / `Tirzepatide` vs 安慰劑 | `SUMMIT` 降心衰惡化/CV 死亡 **`HR 0.62`**；KCCQ 大升 | 肥胖型 HFpEF 新增 `GLP-1 / GIP RA` 成為關鍵 AMT |
| **`SHIFT`** (2010) | HFrEF `EF ≤ 35%` 竇律 `HR ≥ 70` | `Ivabradine` vs 安慰劑 | 心衰住院/CV 死亡 **`HR 0.82`**（零降壓！） | 確立柱 5 `Ivabradine` 控率護心角色（限竇律） |
| **`VICTORIA`** (2020) | 近期惡化 HFrEF `EF < 45%` | `Vericiguat 10 mg` vs 安慰劑 | CV 死亡/心衰住院 **`HR 0.90`** (`ARR 4.2%/yr`, `eGFR ≥ 15`) | 確立柱 6 `Vericiguat` 惡化後與 CKD 補位（`NT-proBNP < 8000` 最佳） |
| **`ADVOR` / `ARIES-HM3` / `TRED-HF`** | ADHF / HeartMate 3 / HFimpEF | `IV Acetazolamide` / 免 ASA / 停藥 | `ADVOR` 去充血 **42.2% vs 30.5%**；`ARIES` 出血 **↓34%**；`TRED-HF` 停藥復發 **44%** | 指導利尿阻抗加藥、LVAD 單用 Warfarin、HFimpEF 終身禁停藥 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【CV-2026新制】2026 第二版通用定義 (AHA/ACC/ESC/WHF) 與 2026 ESC 心衰指引對 LVEF 分類做了什麼重大改革？HFpEF 新增了哪一項必要排除條件？ :: A: 正式取消 HFmrEF！HFrEF 擴大至 LVEF < 50%（涵蓋原 41–49%）；HFpEF 定義為 LVEF ≥ 50% 且明文要求「不曾低於 50%」（曾低於 50% 現回升者屬 HFimpEF，視為緩解須終身維持 FMT）。
- Q: 【CV-2026新制】2026 ESC 指引中「無症狀＋LVEF 45%」屬於哪一個分期？可以直接套用 HFrEF 四支柱嗎？ :: A: 屬於 Stage B (Pre-HF)，不可套用 Stage C 四支柱！Stage B 的三條 Class I 為：LVEF ≤ 40% 給 ACEi/ARB、LVEF < 50% 給 β-blocker、Post-MI 且 LVEF ≤ 40% 併徵象或 DM 給 Eplerenone（SGLT2i 與 MRA 之 HF 適應症限於有症狀 Stage C）。
- Q: 【CV-2026新制】2026 ESC 將 GDMT 拆分為哪三層命名？HFpEF 的基礎藥物治療 (FMT) 包含哪兩支柱？ :: A: 拆分為 FMT (基礎藥物治療)、AMT (附加藥物治療) 與 GDIT (指引導向介入治療)。HFpEF 的 FMT 為「SGLT2i ＋ MRA (steroidal 或 Finerenone)」，MRA 正式成為全 LVEF 光譜 Class I A！
- Q: 【CV-HF-六本柱比較】心衰竭「六本柱」是哪六類藥？① 哪兩柱「完全不影響血鉀」且可用至 `eGFR ≥ 15`？② 哪一柱「完全不降血壓 (0 mmHg)」但合併 AF 完全無效？③ `Vericiguat` 絕對禁用與哪兩類藥併用？ :: A: 六本柱＝基礎四柱 FMT（ARNI/ACEi、實證 β-blocker、MRA、SGLT2i）＋ 進階二柱 AMT（Ivabradine、Vericiguat）。① `Ivabradine` 與 `Vericiguat`（及全腎功能可用之 β-blocker）均不升血鉀且可用至 CrCl/eGFR ≥ 15（SGLT2i 至 ≥ 20 且反助降鉀！）；② `Ivabradine` 完全不降血壓，但專一作用於竇房結 If 通道，AF 完全無效；③ `Vericiguat` 絕對禁止併用 `PDE-5i (Sildenafil 等)` 與 `長效 Nitrate / Riociguat`（防致命低血壓），且 NT-proBNP > 8,000 獲益減弱！
- Q: 【CV-HF-六本柱使用時機】急性心衰住院病人從入院到出院門診，六本柱的黃金啟動順序為何？為何住院早期應先開 `SGLT2i + MRA` 而 `β-blocker` 須等去充血轉乾再上？ :: A: ① 入院去充血穩定 24–72h (EMPULSE)：先上不降壓不傷鉀又助利尿的 `SGLT2i` ＋ `低量 MRA` (K≤5, eGFR≥30)；② 穩壓轉乾無休克 (PIONEER-HF)：補齊 `ARNI`（ACEi 換 ARNI 必洗出 36h！）＋ `低量實證 BB`（急性濕冷休克新開 BB 會惡化低心輸出；但原已吃 BB 無休克者勿貿然全停）；③ 出院 2–6 週 (STRONG-HF)：每 1–2 週快速滴定四柱；④ 殘餘高危精準補 ⑤⑥ 柱：竇律 HR ≥ 70 加 `Ivabradine`，6 個月內住院或 3 個月內需 IV 利尿劑惡化加 `Vericiguat`！
- Q: 【CV-進階】比較 HFrEF 與 HFpEF 在心肌重塑幾何結構、肌節增生方向與 PV Loop 上的核心差異？ :: A: HFrEF 為體積負荷驅動之離心性肥大（肌節串聯增生、腔室擴大、RWT ≤ 0.42），PV loop 表現為 ESPVR 斜率變平且整體右移；HFpEF 為壓力負荷與微血管發炎 (↓NO-cGMP-PKG 致 Titin 僵硬) 驅動之向心性肥大（肌節並聯增生、壁厚腔小、RWT > 0.42），PV loop 表現為 EDPVR 曲線陡峭上移。
- Q: 【CV-進階】ASE/EACVI 診斷 LVEF 正常者「舒張功能異常」的四大心超參數與精確切點為何？符合幾項確診？ :: A: 1. Septal e' < 7 cm/s 或 Lateral e' < 10 cm/s；2. Average E/e' > 14；3. LAVI > 34 mL/m²；4. TR Vmax > 2.8 m/s。符合 ≥ 3 項 (>50%) 確診舒張功能障礙。
- Q: 【CV-進階】心超如何利用組織都卜勒與呼吸變異區分 Constrictive Pericarditis 與 Restrictive Cardiomyopathy？ :: A: Constrictive 見「Annulus reversus (Septal e' 正常 ≥ 8 且大於 Lateral e')」、明顯呼吸性二尖瓣 E 波變異 (> 25%)、Septal bounce 與吐氣期肝靜脈反流；Restrictive 則是雙側 e' 均顯著下降 (< 7) 且無明顯呼吸變異。
- Q: 【CV-進階】懷疑 Cardiac Amyloidosis 時，為何必須先驗 Serum FLC 與 SPEP/UPEP+IFE 才能解讀 99mTc-PYP 核醫掃描？ :: A: 因約 10–20% 的 AL Amyloidosis 也會出現 99mTc-PYP Grade 2–3 陽性！未先排除單株蛋白直接診斷 ATTR 會誤殺致命性 AL 病人。
- Q: 【CV-進階】ADHF 給予 IV Loop 後 2 小時測 Spot Urine Na 未達多少應立即倍增劑量？ADVOR 與 CLOROTIC 試驗的選擇差異？ :: A: Spot UNa < 50–70 mEq/L（或 UOP < 100–150 mL/hr）即應倍增；合併代謝性鹼中毒首選 IV Acetazolamide 500 mg QD × 3d (ADVOR)，嚴重頑固水腫可加 Thiazide (CLOROTIC) 但須嚴防重度低血鉀 (40%)。
- Q: 【CV-進階】為何 COAPT 試驗顯示次發性 MR 做 MitraClip (TEER) 能降死亡率，但 MITRA-FR 試驗卻無效？ :: A: COAPT 納入的是「不成比例嚴重 MR（瓣膜逆流極重但左心室尚未過度擴大）」；MITRA-FR 納入的病人左心室已過度擴大 (Proportionate MR)，主要問題在心肌本身而非瓣膜。
- Q: 【CV-進階】長期服用高劑量 β-blocker 的心衰病人發生 Cold & Wet 休克合併肺高壓，選用哪支強心劑優於 Dobutamine？有何腎臟與血壓注意事項？ :: A: 首選 **Milrinone**（PDE-3 抑制劑繞過 β 受體，且顯著降 PVR 保護右心）；但經腎臟排泄（CrCl < 50 須減半量）且強效擴張血管，低血壓時不可給 Loading dose。
- Q: 【CV-LVAD】裝有連續流 HeartMate 3 LVAD 的病人摸不到脈搏時，如何量血壓？目標 MAP 為何？且 ARIES-HM3 (JAMA 2023) 改變了哪項抗血栓處方？ :: A: 以血管都卜勒 (Doppler) 聽到的第一聲視為 MAP，目標 **70–80 mmHg**；ARIES-HM3 證實 HeartMate 3 單用 Warfarin (INR 2.0–3.0) **免加 Aspirin** 可顯著降出血 34% 且不增血栓。
- Q: 【CV-心腎】為何急性心腎症候群 (CRS Type 1) 最常見的血流動力學驅動因子不是「缺水」，而是高 CVP？ :: A: 腎臟灌流壓近似於 `MAP − CVP`；當右房壓/腎靜脈壓 (CVP > 12–15 mmHg) 顯著升高時會產生腎包膜內充血背壓，直接壓垮腎絲球濾過率，此時過度輸液反而更傷腎，積極去充血降 CVP 才能救腎！

---
**關聯筆記**：[[CCU_ECMO_MCS]] ｜ [[CCU_Hemodynamics_Aline]] ｜ [[Atrial_Fibrillation]] ｜ [[Valvular_Heart_Disease]] ｜ [[AKI_Approach]] ｜ [[_CV_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
