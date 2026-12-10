---
type: reference
subspecialty: Scores_Labs
aliases:
  - 臨床評分
  - CURB-65
  - CHA2DS2-VASc
  - HAS-BLED
  - Child-Pugh
  - MELD
  - Wells Score
tags:
  - on-call
  - board/high-yield
  - scores
last_reviewed: 2026-11-25
---

# 內科高頻臨床評分速查表 (Clinical Scores Cheat Sheet)

> 💡 完整自動計算請開啟 `99_Tools/clinical_calculator.html`。

---

## 1. 心血管與抗凝 (Cardiology)

### CHA2DS2-VASc (ACC/AHA 2023) / CHA2DS2-VA (ESC 2024)
| 項目 | 分數 | 臨床決策 |
| :--- | :---: | :--- |
| **C**HF / LV dysfunction | 1 | • **ACC/AHA 2023**：男 ≥ 2、女 ≥ 3 → 抗凝 (Class I)；男 1、女 2 → 可考慮 (Class IIa) |
| **H**ypertension | 1 | • **ESC 2024 (CHA2DS2-VA，去性別)**：≥ 2 → 抗凝 (Class I)；1 → 可考慮 (Class IIa) |
| **A2**ge ≥ 75 歲 | **2** | |
| **D**iabetes mellitus | 1 | |
| **S2**troke / TIA / Thromboembolism | **2** | |
| **V**ascular disease (MI, PAD, aortic plaque) | 1 | |
| **A**ge 65–74 歲 | 1 | |
| **Sc** Sex category (Female) *(ESC 2024 已移除)* | 1 | |

### HAS-BLED（≥ 3 屬高出血風險 → 修正危險因子，**非禁用抗凝**！）
- **H**ypertension (SBP > 160)、**A**bnormal renal/liver function (各 1)、**S**troke、**B**leeding history、**L**abile INR、**E**lderly (> 65)、**D**rugs (NSAIDs/antiplatelet) or Alcohol (各 1)。

---

## 2. 胸腔與血栓 (Pulmonology)

### CURB-65（社區型肺炎 [[CAP_Pneumonia]]）
- **C**onfusion (1) · **U**rea / BUN > 19–20 mg/dL (1) · **R**R ≥ 30 (1) · **B**P < 90/60 (1) · Age ≥ **65** (1)
- **0–1 分**：門診治療；**2 分**：一般病房；**≥ 3 分**：高死亡率，評估 ICU。

### Wells Score for Pulmonary Embolism (PE)
- Clinical signs of DVT (**3**) · PE is #1 diagnosis or equally likely (**3**) · HR > 100 (**1.5**) · Immobilization ≥ 3d or surgery ≤ 4w (**1.5**) · Previous PE/DVT (**1.5**) · Hemoptysis (**1**) · Malignancy (**1**)
- **兩層法**：**≤ 4 分 (PE Unlikely)** → 測 D-dimer（陰性可排除；若低風險且 PERC 全陰性連 D-dimer 都不必抽）；**> 4 分 (PE Likely)** → 直接做 **CTPA**！

---

## 3. 肝膽腸胃 (GI / Hepatology)

### Child-Pugh Score（肝硬化分級：A = 5–6, B = 7–9, C = 10–15）
| 指標 (口訣：**ABCDE**) | 1 分 | 2 分 | 3 分 |
| :--- | :--- | :--- | :--- |
| **A**lbumin (g/dL) | > 3.5 | 2.8–3.5 | < 2.8 |
| **B**ilirubin (mg/dL) | < 2.0 | 2.0–3.0 | > 3.0 |
| **C**oagulopathy (INR) | < 1.7 | 1.7–2.2 *(或 2.3)* | > 2.2 *(或 2.3)* |
| **D**istension (Ascites 腹水) | None | Mild / diuretic-responsive | Moderate–Severe / refractory |
| **E**ncephalopathy (肝性腦病變) | None | Grade 1–2 | Grade 3–4 |

### MELD-Na（預測 90 天死亡率與肝臟移植排序）
- 變數：**Creatinine、Total Bilirubin、INR、Serum Na**（MELD 3.0 另外加入女性性別與 Albumin）。
- **MELD ≥ 15**：開始評估肝臟移植轉介！
- **急性酒精性肝炎類固醇決策**：**Maddrey's Discriminant Function (DF) ≥ 32**（或 MELD > 20）→ 給予 Prednisolone 40 mg/day（第 7 天算 **Lille score ≥ 0.45** 代表無反應即停藥！）。

---

## 4. 腎臟與血液常用評分

### KDIGO AKI 嚴重度分級（擇 SCr 或尿量較重者；啟動 RRT 自動 Stage 3；2026 草案新增 B 軸）
| 分期 | 血清肌酸酐 (**C 軸**) | 尿量 (**U 軸**，依 IBW) | 2026 生物標記 (**B 軸**) |
| :--- | :--- | :--- | :--- |
| **Stage 1** | 48h ↑ ≥ 0.3 mg/dL **或** 7d ↑ 1.5–1.9× *(2026 納 Cystatin C ≥ 1.5×)* | < 0.5 mL/kg/hr × 6–12h | `B0` / `B1` (`C0U0B1` = 亞臨床 AKI) |
| **Stage 2** | 2.0–2.9× 基準 | < 0.5 mL/kg/hr × ≥ 12h | `B0` / `B1` |
| **Stage 3** | ≥ 3.0× 基準 **或** SCr ≥ 4.0 **或** 啟動 RRT *(<18歲 eGFR <35)* | < 0.3 mL/kg/hr × ≥ 24h **或** 無尿 ≥ 12h | `B0` / `B1` |

- **Cockcroft-Gault CrCl**（藥物劑量調整標準！特別是 NOAC 與抗生素）：
  $$\text{CrCl} = \frac{(140 - \text{Age}) \times \text{Weight (kg)}}{72 \times \text{SCr}} \times (0.85 \text{ if female})$$
- **4Ts Score (HIT 肝素誘發血小板低下)**：**T**hrombocytopenia、**T**iming (給藥後 **5–10 天**)、**T**hrombosis、o**T**her causes（0–3 低風險排除；≥ 4 立即停用所有 Heparin 改非肝素抗凝並送 Anti-PF4/SRA！）。
- **PLASMIC Score (TTP 血栓性血小板低下紫斑症)**：≥ 6 分高機率 ADAMTS13 < 10% → 不等結果立即啟動**血漿置換 (PEX)**！
