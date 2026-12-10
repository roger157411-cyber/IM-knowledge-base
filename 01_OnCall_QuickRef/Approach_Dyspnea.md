---
type: approach
subspecialty: OnCall
aliases:
  - 呼吸困難
  - 喘
  - Acute Dyspnea
  - Hypoxemia
tags:
  - on-call
  - approach
  - board/high-yield
last_reviewed: 2026-11-25
---

# 急性呼吸困難處置流程 (Approach to Acute Dyspnea)

## 🚨 Can't-Miss Diagnoses（致命 6 大病因）
1. **Tension Pneumothorax / Massive Hemothorax**（單側呼吸音消失、氣管偏移、低血壓）
2. **Acute Coronary Syndrome / Acute Cardiogenic Pulmonary Edema**（粉紅泡沫痰、雙側 crackles、S3、端坐呼吸）
3. **Massive Pulmonary Embolism**（突然喘＋低血氧＋心搏過速，肺音常乾淨！）
4. **Upper Airway Obstruction / Anaphylaxis**（Stridor、喉頭水腫、蕁麻疹）
5. **Severe Asthma / COPD Exacerbation**（Wheezing 或 Silent chest 危急訊號！）
6. **Cardiac Tamponade**（Beck's triad：低血壓、JVD、心音低沉）

## ⚡ 床邊前 5 分鐘評估
> [!on-call] 立即動作
> 1. **看病人**：意識狀態、輔助肌使用、無法講完整句子、發紺、盜汗。
> 2. **給氧目標**：一般病人 SpO2 **92–96%**；已知或懷疑 CO2 retainer（[[COPD_Exacerbation|COPD]]）目標 **88–92%**。
> 3. **立即檢查**：12-lead ECG、Portable CXR、ABG/VBG（懷疑高碳酸血症或休克）、Bedside POCUS（肺部 B-lines / Lung sliding / IVC / RV strain）。
> 4. **何時準備插管或 NIV**：意識下降無法保護呼吸道、呼吸疲乏（RR 反而變慢）、高流量給氧下仍嚴重低血氧、嚴重呼吸性酸中毒（COPD/肺水腫若意識清楚可優先試用 BiPAP）。

## 🧭 快速分流流程圖
```mermaid
flowchart TD
    A["急性呼吸困難 / 低血氧"] --> B{"Stridor 或上呼吸道阻塞?"}
    B -- 是 --> C["評估過敏(Epinephrine IM)/異物/緊急插管"]
    B -- 否 --> D{"聽診與床邊超音波(POCUS)"}
    D -- "單側呼吸音消失 / 無 Lung sliding" --> E["氣胸 (張力性立即針刺減壓) / 大量胸水"]
    D -- "雙側 Crackles + B-lines + JVD" --> F["心因性肺水腫: 利尿劑 + NTG + NIV (BiPAP)"]
    D -- "Wheezing / 吐氣延長" --> G["COPD / Asthma: SABA+SAMA + Steroid + 評估 NIV"]
    D -- "肺音相對乾淨 + 明顯低血氧/Tachycardia" --> H["高度懷疑 PE / 早期 ARDS / 代謝性酸中毒代償"]
    D -- "發燒 + 局部 Crackles / 實質化" --> I["肺炎 CAP/HAP: 血液/痰液培養 + 早期抗生素"]
```

## 🩺 關鍵鑑別工具：A-a Gradient（低血氧 5 大機轉）
- $\text{PAO}_2 = \text{FiO}_2 \times (760 - 47) - \frac{\text{PaCO}_2}{0.8}$ （室氣約 $150 - 1.25 \times \text{PaCO}_2$）
- 正常 A-a gradient 上限約：$\frac{\text{Age}}{4} + 4$
- **A-a gradient 正常**（肺實質正常）：
  1. **Hypoventilation**（鎮靜劑、神經肌肉疾病、中樞抑制 → PaCO2 高）
  2. **Low FiO2**（高海拔）
- **A-a gradient 升高**：
  3. **V/Q mismatch**（肺炎、COPD、PE、肺水腫 — **給 O2 可改善**）
  4. **Right-to-Left Shunt**（嚴重 ARDS、肺葉塌陷、AVM — **給 100% O2 改善極有限**）
  5. **Diffusion impairment**（ILD 肺纖維化 — 運動時特別明顯）

## 🃏 主動回憶閃卡
- Q: 【Dyspnea】低血氧合併正常 A-a gradient 的兩大機轉為何？ :: A: 1. 低通氣 (Hypoventilation，合併 PaCO2 升高)；2. 吸入氧分壓過低 (Low FiO2，如高海拔)。
- Q: 【Dyspnea】給予高濃度氧氣仍幾乎無法矯正低血氧（Refractory hypoxemia）是哪一種機轉的特徵？ :: A: 右至左分流 (Right-to-left shunt，如嚴重 ARDS、完全肺塌陷、心內分流)。

## 🔗 相關筆記
- [[Heart_Failure_HFrEF|心臟衰竭與急性肺水腫]]
- [[COPD_Exacerbation|COPD 急性惡化]]
- [[CAP_Pneumonia|社區型肺炎]]
- [[ABG_AcidBase_Interpreter|ABG 酸鹼判讀]]
