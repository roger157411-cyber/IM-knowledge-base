---
type: reference
subspecialty: Nephro
aliases:
  - ABG
  - 酸鹼平衡
  - Anion Gap
  - Winter's Formula
  - Delta-Delta
tags:
  - on-call
  - board/high-yield
  - Nephro
  - Chest
last_reviewed: 2026-11-25
---

# 動脈血氣與酸鹼平衡五步判讀法 (ABG & Acid-Base)

> **離線自動計算機**：開啟 `99_Tools/clinical_calculator.html` 直接輸入 Na, Cl, HCO3, Albumin, pH, PaCO2 立即幫你算完！

---

## 🧭 標準五步驟判讀流程

### Step 1：看 pH 判斷酸鹼方向
- **pH < 7.35** → 酸血症 (Acidemia)；**pH > 7.45** → 鹼血症 (Alkalemia)。
- *提醒*：即使 pH 在 7.35–7.45 正常範圍，若 PaCO2 與 HCO3 明顯異常，仍可能是**混合型酸鹼障礙 (Mixed disorder)**（身體幾乎不會「完全代償」回到正常 pH，唯獨慢性呼吸性鹼中毒例外）。

### Step 2：判斷原發異常（呼吸 vs 代謝）
- 看 **PaCO2**（正常 35–45）與 **HCO3**（正常 22–26）哪一個與 pH 方向一致：
  - pH ↓ + PaCO2 ↑ → 原發呼吸性酸中毒
  - pH ↓ + HCO3 ↓ → 原發代謝性酸中毒
  - pH ↑ + PaCO2 ↓ → 原發呼吸性鹼中毒
  - pH ↑ + HCO3 ↑ → 原發代謝性鹼中毒

### Step 3：檢查代償公式（揪出隱藏的混合型異常！）
| 原發異常 | 預期代償公式 |
| :--- | :--- |
| **代謝性酸中毒** (**Winter's Formula**) | $\text{Expected PaCO}_2 = 1.5 \times \text{HCO}_3^- + 8 \pm 2$ |
| **代謝性鹼中毒** | $\text{Expected PaCO}_2 = 0.7 \times (\text{HCO}_3^- - 24) + 40 \pm 2$ （或 $0.7 \times \text{HCO}_3^- + 20$） |
| **急性呼吸性酸中毒** | PaCO2 每 ↑ 10 → HCO3 ↑ **1** mEq/L |
| **慢性呼吸性酸中毒** | PaCO2 每 ↑ 10 → HCO3 ↑ **3.5–4** mEq/L |
| **急性呼吸性鹼中毒** | PaCO2 每 ↓ 10 → HCO3 ↓ **2** mEq/L |
| **慢性呼吸性鹼中毒** | PaCO2 每 ↓ 10 → HCO3 ↓ **4–5** mEq/L |

### Step 4：一律計算「白蛋白校正陰離子間隙」(Corrected Anion Gap)
> [!board-trap] 內專經典陷阱：低白蛋白會掩蓋 HAGMA！
> - $\text{AG} = \text{Na}^+ - (\text{Cl}^- + \text{HCO}_3^-)$ （正常約 8–12）
> - $\text{Corrected AG} = \text{AG} + 2.5 \times (4.0 - \text{Albumin})$
> - 即使病人看似「呼吸性酸中毒」或 pH 正常，**只要 Corrected AG > 12（尤其 > 20）就一定存在隱藏的 HAGMA！**

#### HAGMA 病因口訣 (**GOLD MARK**，比舊版 MUDPILES 更精準現代！)
- **G**lycols (Ethylene glycol, Propylene glycol — 靜脈 Lorazepam 溶劑!)
- **O**xoproline (5-oxoproline / Pyroglutamic acid — 長期吃 **Acetaminophen** + 營養不良女性！)
- **L**-Lactate（組織低灌流/休克、Metformin）
- **D**-Lactate（短腸症候群）
- **M**ethanol
- **A**spirin (Salicylates — 典型表現：**呼吸性鹼中毒 ＋ HAGMA**！)
- **R**enal failure (Uremia)
- **K**etoacidosis (DKA, 酒精性, 飢餓性)

#### NAGMA（高氯性代謝性酸中毒）病因口訣 (**HARD-UP / FUSEDCARS**)
- 腹瀉 / 腸液流失（看 **Urine Anion Gap = UNa + UK - UCl**：**負值**代表腎臟努力排 NH4+ → **GI 流失**；**正值**代表腎臟排酸障礙 → **RTA**！）
- 腎小管酸中毒 (RTA Type 1, 2, 4)、大量輸注 0.9% Normal Saline、Acetazolamide、早期腎衰竭、輸尿管改道。

### Step 5：若為 HAGMA → 必算 Delta-Delta (Delta Ratio) 與 Osmolar Gap
- **Delta Ratio** = $\frac{\Delta \text{AG}}{\Delta \text{HCO}_3^-} = \frac{\text{Corrected AG} - 12}{24 - \text{HCO}_3^-}$
  - **< 0.4**：純 NAGMA
  - **0.4 – 0.8**：**HAGMA + NAGMA**（例如 DKA 合併腹瀉、或大量輸注 NS 復甦後）
  - **1.0 – 2.0**：純 HAGMA（注意乳酸中毒常偏 ~1.6）
  - **> 2.0**：**HAGMA + 代謝性鹼中毒**（如 DKA 合併劇烈嘔吐），或合併**慢性呼吸性酸中毒**（原本 HCO3 就高）
- **Osmolar Gap**（懷疑甲醇、乙二醇中毒必算！）：
  - $\text{Calculated Posm} = 2 \times \text{Na}^+ + \frac{\text{Glucose}}{18} + \frac{\text{BUN}}{2.8}$
  - $\text{Osmolar Gap} = \text{Measured Posm} - \text{Calculated Posm}$
  - 正常 < 10；**> 10–15 mOsm/kg** 高度懷疑有毒醇類（Methanol、Ethylene glycol、Isopropanol — 注意 Isopropanol 會高 Osmolar gap＋酮體陽性，但**沒有代謝性酸中毒**！）。

## 🃏 主動回憶閃卡
- Q: 【ABG】低白蛋白病人計算校正陰離子間隙 (Corrected AG) 的公式為何？ :: A: Corrected AG = Measured AG + 2.5 × (4.0 - Albumin)。
- Q: 【ABG】水楊酸 (Aspirin) 急性中毒最經典的混合型酸鹼異常為何？ :: A: 原發性呼吸性鹼中毒（直接刺激腦幹呼吸中樞）合併 高陰離子間隙代謝性酸中毒 (HAGMA)。
- Q: 【ABG】在正常陰離子間隙代謝性酸中毒 (NAGMA) 中，Urine Anion Gap (UNa + UK - UCl) 為負值與正值分別代表什麼？ :: A: 負值（如 -20）代表腎臟正常代償排泄大量 NH4Cl，病因是腸胃道流失 (如腹瀉)；正值代表腎臟排酸受損，病因是遠端腎小管酸中毒 (RTA Type 1 或 4)。
- Q: 【ABG】哪一種醇類中毒會造成「高 Osmolar Gap ＋ 酮體陽性」但「沒有」高陰離子間隙代謝性酸中毒？ :: A: Isopropanol（異丙醇，代謝產物為丙酮 Acetone，不會產生有機酸）。
