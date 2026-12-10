---
type: disease
subspecialty: Nephro
aliases:
  - 低血鈉
  - Hyponatremia
  - SIADH
  - CSW
  - Cerebral Salt Wasting
  - ODS
  - Osmotic Demyelination Syndrome
  - DDAVP Clamp
  - Furst Ratio
  - Beer Potomania
  - Reset Osmostat
  - TURP Syndrome
tags:
  - board/high-yield
  - on-call
  - Nephro
  - ICU
  - senior-im
guideline_version: "European Hyponatremia Guideline, US Expert Panel (Sterns/Verbalis), SALSA Trial (JAMA Intern Med 2021), SANDx/EMPAG-SIADH, 2024–2026 ODS Rate Consensus"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：低血鈉處置（3% NaCl 推注 / 限水 Furst Ratio / Oral Urea / Loop+鹽錠 / SGLT2i / Vaptans / DDAVP Clamp）五大維度與防 ODS 紅線表"
  - "表 6A：低血鈉依滲透壓／容積與 UNa / UOsm 鑑別（含 SIADH vs 腦耗鹽 CSW 精準對照表）"
---

# 低血鈉與水代謝異常全解析 (Hyponatremia — SALSA / DDAVP Clamp) `⭐ 小麻v2`

> **一頁總綱**：低血鈉處置以 **`48 小時`** 為腦水腫 vs 橋腦脫髓鞘 (`ODS`) 生死分水嶺。三步鑑別：`Measured Posm`（`Direct ISE` 破假性、`Katz 1.6 / Hillier 2.4` 校高血糖）→ `UOsm`（`< 100` ＝ 原發多飲 / `Beer Potomania`）→ 容積＋`UNa`（確診 **`SIADH` 必先排 `Cortisol` 與 `TSH`**）。重症抽搐首選 **`3% NaCl 100–150 mL` 快速間歇推注 (`SALSA`)** 急拉 `+4–6` 即踩煞車；慢性硬上限 **`≤ 8 mEq/L/24h`**（`SHALK` 高危 **`≤ 6`**），半夜突爆稀釋尿立即啟動 **`DDAVP 2 mcg + D5W 3 mL/kg` 反轉救援**。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 嚴重度、時間分水嶺 (`48h`) 與腦適應生理
- **嚴重度分級**：輕度 `130–134`、中度 `125–129`、重度 `< 125`、極重度 **`≤ 105–110 mEq/L`**。
- **`48 小時` 生死分界**：
  - **急性 (`< 48h`：馬拉松狂喝水、`MDMA`、術後低張液、`TURP`)**：腦細胞僅排出少量 `K+/Cl-`，**急性腦水腫與小腦扁桃體疝氣致死風險極高、`ODS` 風險極低** → 立即 `3% NaCl` 搶救。
  - **慢性 (`≥ 48h` 或「發作時間不明」一律視同慢性！)**：腦星狀膠質細胞已排空有機滲透質 (`Myoinositol / Taurine / Glutamine / Creatine`) 適應低張環境；若 `24h` 血鈉升太快致腦細胞脫水凋亡 → **`ODS` 滲透壓脫髓鞘症候群**。
  - **`ODS` 經典雙相病程**：血鈉快升後神智短暫清醒，**潛伏 `2–6 天`** 突發假性延髓麻痺（吞嚥嗆咳、構音不能）、四肢痙攣癱瘓、**閉鎖症候群 (`Locked-in syndrome`)**；MRI 見橋腦中央三叉戟徵 (`Trident / Bat-wing sign`)，⚠️ **首週 MRI 可假陰性，必於 `1–2 週` 複檢！**

### 1.2 假性／高張轉移性干擾因子與生理公式切點
- **假性低血鈉 (`Measured Posm 275–295`)**：極高三酸甘油脂 (`TG > 1,500 mg/dL`)、阻塞性黃疸 `Lipoprotein X`、單株高球蛋白血症（多發性骨髓瘤、`Waldenström`、剛打 `IVIG`）使中央實驗室稀釋法 (`Indirect ISE`) 假低估 → **抽血氣機 `Direct ISE`（無稀釋電極）立見正常血鈉！**
- **高張轉移性 (`Measured Posm > 295`)**：高血糖（**`Katz`：血糖每超 `100` 加 `1.6 mEq/L`**；**血糖 `> 400` 改用 `Hillier`：每超 `100` 加 `2.4 mEq/L`**）、`Mannitol`、麥芽糖型 `IVIG`。
- **🚨 `TURP / 子宮鏡` 沖洗液症候群**：大量吸收無電解質 **`1.5% Glycine` (`~200 mOsm/L`) / `Sorbitol`** → 數十分鐘血鈉暴跌至 `100–115` 但**初期 `Posm` 近正常、`Osmolal Gap` 飆破 `30–60`** ＋ Glycine 代謝致**重度高血氨、短暫皮質失明、抽搐昏迷**（視同超急性低血鈉給 `3% NaCl` ± 急洗 `IHD` 清 Glycine）。
- **三大核心水鹽公式**：
  1. **`Edelman` 方程式**：$\text{Serum Na}^+ \propto \frac{\text{Total Body Na}^+ + \text{Total Body K}^+}{\text{Total Body Water}}$ → **補 `1 mEq KCl` 進細胞換出 `Na+`，升血鈉威力完全等同 `1 mEq NaCl`！**
  2. **`Furst Ratio`**：$\frac{U_{\text{Na}} + U_{\text{K}}}{P_{\text{Na}}}$ → **`< 0.5`** 限水 `1 L/d` 有效；**`0.5–1.0`** 需限 `< 500 mL/d`；**`> 1.0`（或 `UOsm > 500`）單靠限水 100% 失敗！**
  3. **`Adrogué-Madias` 公式**：$\Delta\text{Na}^+ \text{ per 1L} = \frac{\text{Infusate (Na}^+ + \text{K}^+) - \text{Serum Na}^+}{\text{TBW} + 1}$ → ⚠️ **致命盲點：此式假設閉鎖系統零尿量，完全未計入半夜突爆稀釋尿 (`Water diuresis`)，實測升速常遠超公式！**

---

## §2. 病因、誘因與病生理分型

- **`Uosm < 100 mOsm/kg`（比重 `< 1.003` ＝ `ADH` 全關，腎正全力排水）**：
  1. **原發性多渴症 (`Primary Polydipsia`)**：精神疾患日灌 `> 10–15 L` 水。
  2. **低溶質攝取 (`Beer Potomania` / `Tea-and-Toast`)**：正常腎最低 `UOsm = 50`；正常人日攝 `750 mOsm` 溶質最多排 `15 L` 水，但僅喝啤酒／白吐司者日攝僅 `150 mOsm` → **最大排水上限萎縮剩 `3 L/day`**，喝第 4 公升即重度低鈉！
  3. **`Reset Osmostat`** 水負荷期（懷孕、慢性營養不良／結核）。
- **`Uosm ≥ 100 mOsm/kg`（`ADH` 持續開啟）**：
  - **高危 `SIADH` 四大類病因**：① **腫瘤**：**肺小細胞癌 (`SCLC` #1)**、頭頸癌、胰十二指腸癌；② **肺疾**：肺炎（尤 **`Legionella` 退伍軍人菌**）、TB、正壓呼吸器；③ **CNS**：SAH/ICH、腦膜腦炎、外傷、GBS；④ **藥物／生理**：**`SSRI / SNRI`（高齡頭號元兇）**、`Carbamazepine / Oxcarbazepine`、抗精神病藥、`Vincristine`、高量 `Cyclophosphamide`、`MDMA`、外源 `DDAVP/Oxytocin`、術後劇痛與噁心。
  - **高 `UOsm SIADH` 滴 `0.9% NaCl` 致「脫鹽現象 (`Desalination`)」**：若 `UOsm` 鎖死 `616`，滴入 `1 L 0.9% NaCl` (`308 mOsm`) 後腎僅用 `0.5 L` 尿排光全數鹽分，體內淨留 **`+0.5 L` 純水** → **血鈉越滴越低！**
  - **為何 `Thiazide` 比 `Loop` 更易引爆低血鈉？**：Loop 毀髓質高張梯度（削弱 ADH 濃縮力）；`Thiazide` 僅阻皮質稀釋段卻**完整保留髓質濃縮力**，再疊加低血鉀與口渴喝水致血鈉驟崩！

<figure class="diagram-card">
<svg viewBox="0 0 900 260" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="低血鈉三步無盲點診斷樹與SIADH脫鹽效應Desalination及Beer Potomania機轉圖解">
  <rect x="0" y="0" width="900" height="260" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 低血鈉三步診斷樹 ＆ 內專必考生理陷阱：為何 SIADH 滴等張食鹽水血鈉反而暴跌 (Desalination)？</text>
  <!-- Left: 3-Step Diagnostic Tree -->
  <g transform="translate(16,38)">
    <rect width="438" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">① 低血鈉 (Na &lt;135) 三步無盲點分流</text>
    <text x="12" y="41" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">Step 1 實測血滲 Posm：</text>
    <text x="18" y="57" font-size="9.5" fill="var(--muted-foreground, #64748b)">• 275–295＝假性(高TG/骨髓瘤/IVIG ➔ 血氣 Direct ISE!) ｜ &gt;295＝高血糖(Katz 1.6/Hillier 2.4)</text>
    <text x="18" y="73" font-size="9.5" font-weight="700" fill="var(--warning, #d97706)">• TURP/子宮鏡吸收 Glycine：急性極低血鈉＋高滲透壓差 OG＋高血氨失明！</text>
    <text x="12" y="93" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">Step 2 真性低張 (&lt;275) ➔ 測尿液滲透壓 Uosm：</text>
    <text x="18" y="109" font-size="9.5" font-weight="700" fill="var(--success, #16a34a)">• Uosm &lt;100 (ADH已關!)＝原發狂喝水 或 Beer Potomania (低溶質，灌鹽水極易超速!)</text>
    <text x="12" y="129" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">Step 3 Uosm ≥100 (ADH開啟) ➔ 體液容積 ＋ 尿鈉 UNa：</text>
    <text x="18" y="146" font-size="9.5" fill="var(--foreground, #0f172a)">• 低容積：UNa&lt;20 吐瀉(吐看UCl&lt;20) ｜ UNa&gt;30 Thiazide、Addison、腦耗鹽 CSW</text>
    <text x="18" y="164" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">• 正常容積 (UNa&gt;30, 低尿酸&lt;4)：必先驗 Cortisol 與 TSH ➔ 確診 SIADH！</text>
    <text x="18" y="182" font-size="9.5" fill="var(--foreground, #0f172a)">• 高容積 (UNa&lt;20)：心衰 / 肝硬化 / 腎病症候群 ｜ UNa&gt;20：晚期腎衰竭</text>
    <text x="18" y="198" font-size="9" font-weight="700" fill="var(--primary, #2563eb)">*SIADH vs CSW 終極鑑別：血鈉矯正正常後，SIADH 之 FEUrate 恢復 &lt;11%，CSW 仍 &gt;11%！</text>
  </g>
  <!-- Right: Desalination Math & Furst Ratio -->
  <g transform="translate(468,38)">
    <rect width="416" height="206" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--error, #dc2626)">② 為何高尿滲 SIADH 嚴禁滴 0.9% NaCl？(脫鹽算式)</text>
    <rect x="12" y="30" width="392" height="84" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="18" y="48" font-size="10" font-weight="800" fill="var(--foreground, #0f172a)">假設 SIADH 病人 Uosm 固定鎖在 616 mOsm/kg：</text>
    <text x="18" y="66" font-size="9.5" fill="var(--foreground, #0f172a)">1. 滴入 1.0 L 等張 0.9% NaCl（含 154 Na + 154 Cl ＝ 308 mOsm 溶質）</text>
    <text x="18" y="84" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">2. 正常容積下腎臟把 308 mOsm 鹽全數排出，只需 308 / 616 ＝ 0.5 L 尿！</text>
    <text x="18" y="102" font-size="10" font-weight="800" fill="var(--error, #dc2626)">3. 體內憑空淨留 1.0 − 0.5 ＝ +0.5 L 純水 ➔ 血鈉不升反暴跌！</text>
    <rect x="12" y="122" width="392" height="72" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.5"/>
    <text x="18" y="140" font-size="10" font-weight="800" fill="var(--success, #16a34a)">💡 Furst Ratio = (UNa + UK) / PNa 精準選藥：</text>
    <text x="18" y="158" font-size="9.5" fill="var(--foreground, #0f172a)">• &gt; 1.0（或 Uosm &gt;500）：單靠限水 100% 失敗！直接上二線：</text>
    <text x="24" y="176" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">① 口服 Urea 15–60 g/d ｜ ② Lasix + 鹽錠 ｜ ③ Empagliflozin / Tolvaptan</text>
  </g>
</svg>
</figure>

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與腦壓分流（0–15 min）
1. **嚴重神經症狀篩檢**（癲癇、昏迷、嘔吐、呼吸抑制、GCS 降）→ **無論原因或急慢性，先推注 `3% NaCl` 救命，不可為等抽血結果延誤！**
2. **血氣機 `Direct ISE` 驗 `Na+` ＋ 血糖**：5 分鐘內排除假性低血鈉與高血糖轉移。
3. **容積與病史快評**：姿勢血壓、頸靜脈、下肢水腫、POCUS IVC、問 **`48h` 時間軸**、近期手術 (`TURP`)、利尿劑 (`Thiazide`)、`SSRI`、啤酒／茶吐司飲食。

### Step 2｜核心實驗室分流組合（1–4 h — 🚨 給點滴前抽！）
1. **血液**：**`Measured Posm`**（冰點法）、`BMP` (`Na/K/Cl/HCO3/BUN/Cr`)、**`Uric acid`**（`< 4 mg/dL` 強支持 SIADH/CSW）、`Lipid / Total protein`。
2. **尿液（給輸液與利尿劑前抽！）**：**`Spot UOsm`、`UNa`、`UK`、`UCl`（嘔吐必抽）** → 當場算 **`Furst Ratio = (UNa + UK) / PNa`**。

### Step 3｜進階確診與病因定型（4–24 h — 🚨 嚴守順序紅線！）
1. **🚨 確診 `SIADH` 前必先抽血排除兩大內分泌偽裝者**：① **清晨 `Cortisol`**（`< 3–5 mcg/dL` 確診；灰區做 `ACTH` 刺激試驗 — **次發性腎上腺不全血鉀正常，缺 Cortisol 直接釋放 ADH！**）；② **`TSH / Free T4`**（重度甲低）。
2. **`SIADH` 找原發病因**：審停 `SSRI / Carbamazepine`；年齡 `> 50` 或吸菸排 **Chest CT（抓 `SCLC`）**、腦部症狀照 **Brain CT/MRI**。
3. **`SIADH` vs 腦耗鹽 (`CSW`) 終極鑑別**：在血鈉矯正回正常後測 **`FEUrate`** —— `SIADH` 恢復 **`< 11%`**，`CSW` 仍持續 **`> 11%`**！

---

## §4. 風險分層與處置決策樹

> [!on-call] 低血鈉急症搶救、24h 安全天花板與防 `ODS` 雙保險
> 1. **重度症狀（抽搐／昏迷／嘔吐）— `SALSA` 快速間歇推注 (`RIB`)**：立即給 **`3% NaCl 100–150 mL`（或 `2 mL/kg`）IV over `10–20 min`** → `1h` 目標急拉 **`+4–6 mEq/L`**（降 ICP `50%` 止抽搐），未緩解 `20 min` 後重複最多 `2–3` 次，**症狀一解除立刻踩煞車！**
> 2. **慢性 (`≥ 48h` 或不明) 24h 安全速限**：
>    - **一般慢性**：目標 **`4–6 mEq/L/24h`**，硬上限 **`≤ 8–10 mEq/L/24h`**（`48h ≤ 18`）。
>    - **🚨 五大極高危 `ODS` 族群（`SHALK`：`S`odium ≤ 105、`H`ypokalemia、`A`lcoholism、`L`iver cirrhosis、`K`achexia/營養不良）**：目標 **`4–6`**，絕對硬上限 **`≤ 6–8 mEq/L/24h`**！
>    - *(2024–2026 實證註記：大型觀察研究 MacMillan/Ayus 顯示極慢 `< 4/24h` 住院死亡較高，但真實 ODS 高度集中於 `Na < 110`＋`SHALK`，故 Sterns 2024–2026 共識與內專考題仍嚴守 **`目標 4–6、上限 ≤ 8 (高危 ≤ 6)`**！)*
> 3. **高危主動接管 — `Proactive DDAVP Clamp`**（適用 `Na ≤ 110–115`＋`SHALK`／低容積／`Beer potomania`／`Thiazide`／腎上腺不全）：預打 **`DDAVP 1–2 mcg IV/SC q6–8h`** 鎖死排尿 ＋ 幫浦慢滴 **`3% NaCl` (`~15–30 mL/h`)** ＋ **嚴限喝水**，每 `4–6h` 驗 `Na+` 穩拉 `+4–6/24h` 至 `≥ 125` 停 DDAVP（🚨 **精神性原發多飲無法限水者絕禁！**）。
> 4. **半夜突爆稀釋尿 (`> 150 mL/h`, `UOsm < 100`) 或 `24h` 已升 `> 8` (`SHALK > 6`) — 緊急三步反轉救援**：① **立停所有含鈉點滴與 `IV KCl`**；② **立打 `DDAVP 2 mcg IV/SC q6–8h`**（15 分鐘鎖尿）；③ **主動回輸 `D5W 3 mL/kg over 1h`** 重複至把血鈉壓回安全線內！

<figure class="diagram-card">
<svg viewBox="0 0 900 235" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="慢性低血鈉Proactive DDAVP Clamp預先鎖尿法與超速矯正DDAVP加D5W緊急救援流程圖解">
  <rect x="0" y="0" width="900" height="235" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 值班防 ODS 雙重安全閥：高危病人預先 DDAVP Clamp 鎖尿法 vs 半夜超速矯正「三步緊急反轉救援」</text>
  <g transform="translate(16,38)">
    <rect width="426" height="182" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="11.5" font-weight="800" fill="var(--primary, #2563eb)">① 預防性 Proactive DDAVP Clamp（適用 Na ≤110–115 極高危）</text>
    <text x="12" y="42" font-size="9.5" fill="var(--foreground, #0f172a)">與其等腎臟半夜突爆稀釋尿失控，不如一開始主動接管腎臟排水權：</text>
    <text x="16" y="63" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">1. 預先給 DDAVP 1–2 mcg IV/SC q6–8h（人為製造穩定 SIADH 鎖死排尿）</text>
    <text x="16" y="83" font-size="10" font-weight="700" fill="var(--success, #16a34a)">2. 同步以精準幫浦慢滴 3% NaCl (起始約 15–30 mL/h，依體重計算)</text>
    <text x="16" y="103" font-size="10" font-weight="700" fill="var(--error, #dc2626)">3. 嚴格限制經口喝水！每 4–6 小時驗血鈉微調 3% NaCl 滴速</text>
    <text x="16" y="124" font-size="9.5" fill="var(--muted-foreground, #64748b)">➔ 穩穩達成每日 +4–6 mEq/L 直至 Na ≥125 再停 DDAVP！（注意：原發狂喝水</text>
    <text x="16" y="140" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">   精神疾患無法配合限水者禁用 DDAVP Clamp，以免偷喝水致急性腦疝！）</text>
  </g>
  <g transform="translate(456,38)">
    <rect width="428" height="182" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="2"/>
    <text x="12" y="20" font-size="11.5" font-weight="800" fill="var(--error, #dc2626)">② 半夜突爆稀釋尿 (&gt;150 mL/h) 或 24h 已升 &gt;8 mEq/L 緊急反轉救援！</text>
    <rect x="12" y="30" width="404" height="138" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.09" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="18" y="50" font-size="10.5" font-weight="800" fill="var(--foreground, #0f172a)">Step 1：立即停掉所有含鈉輸液與點滴 KCl（記住 1 mEq K⁺ ＝ 1 mEq Na⁺！）</text>
    <text x="18" y="74" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">Step 2：立即施打 DDAVP 2 mcg IV/SC q6–8h（15 分鐘內瞬間鎖死稀釋尿！）</text>
    <text x="18" y="98" font-size="10.5" font-weight="800" fill="var(--success, #16a34a)">Step 3：主動靜脈回輸 D5W 3 mL/kg over 1h（每滴完 1 次重驗 Na⁺，</text>
    <text x="26" y="116" font-size="10" font-weight="700" fill="var(--success, #16a34a)">重複輸注直到把血鈉「壓回 24h 升幅 ≤ 8 (高危 ≤ 6) mEq/L 安全線以下」！</text>
    <text x="18" y="138" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">*動物與臨床實證：超速後及早「主動回降 Re-lowering」可成功逆轉膠質細胞損傷防 ODS！</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表

### 表 5A｜低血鈉處置五大維度與防 `ODS` 紅線比較表

| 藥名／策略與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測 (Cons & Monitoring) | 絕對／相對禁忌與紅線 (Contraindications & Cut-offs) |
| :--- | :--- | :--- | :--- | :--- |
| **`3% NaCl` 高張鹽水**<br>急症：`100–150 mL` (`2 mL/kg`) IV over `10–20 min`；慢滴配 Clamp `15–30 mL/h` | **嚴重／中重度神經症狀**（抽搐、昏迷、嘔吐）或高危配 `DDAVP Clamp` | **`SALSA` (*JAMA Intern Med* 2021)**：RIB 推注較慢滴達標更快、**超速救援需求顯著更低 (`41.4% vs 57.1%`)**；1h 急降 ICP `50%` | 過度矯正致 `ODS`、靜脈炎（急症可用大條周邊靜脈短滴免等 CVC！）、肺水腫；每 `2–4h` 抽 `Na+`＋盯每小時尿量 | 慢性無症狀者不單獨快速推注；24h 升幅硬守 **`≤ 8` (`SHALK ≤ 6`)**；達 `+4–6` 且症狀停即刻停止 |
| **限水 (`Fluid Restriction`)**<br>日限 `500–1,000 mL`（低於尿量 `500 mL`） | 輕中度無症狀 **`SIADH`** 且 **`Furst Ratio < 0.5`**、`UOsm < 500` | 零藥費、零超速風險；`Garrahy` RCT 3d 升血鈉 `+3 mEq/L` 優於無介入 | 依從性差、起效慢（`2–4 天`）；**`Furst Ratio > 1.0` 幾乎 100% 失敗** | **低血容積、腦耗鹽 (`CSW`)、SAH 血管痙攣期絕對禁用限水**（會引發腦缺血中風！）；服 `Tolvaptan` 首日禁限水 |
| **口服尿素 (`Oral Urea`)**<br>`15–60 g/day` 分 1–2 次泡果汁服 | **`SIADH` 限水失敗首選二線**（尤 `Furst > 1.0` / `UOsm > 500`） | 歐洲指引首選！增加滲透負荷排自由水、極少超速，且**尿素可進腦保護膠質細胞防 `ODS`** | 口感微苦（混柳橙汁/氣泡水改善）、輕度 `BUN` 升高（非腎衰）；每日追 `Na+ / BUN` | **低血容積低血鈉**、嚴重肝性腦病變（腸菌將尿素轉氨風險）、急性胃腸出血 |
| **`Furosemide` ＋ 口服鹽錠**<br>`Furosemide 20 mg BID` ＋ `NaCl 1–2 g TID` | `SIADH` 限水失敗（`UOsm > 500`）且無 Urea 可用時 | Loop 將濃縮尿壓成等滲 (`~300`)，配鹽錠補溶質即可淨排自由水；便宜易得 | 低血鉀、低血容積、高血壓惡化；每 `2–3d` 追 `Na+ / K+ / Cr` 並適度補鉀 | **低血容積低血鈉**、未控高血壓或心衰水腫（鹽錠禁給高容積者！） |
| **`SGLT2i` (`Empagliflozin`)**<br>`25 mg PO QD` | 住院或門診 **`SIADH`** 限水反應不佳（含無 DM 者！） | **`SANDx / EMPAG-SIADH` (*JASN* 2020/2023)**：近端糖尿溫和滲透利尿，4 天較限水多升 **`+3–4 mEq/L`**，耐受極佳 | 泌尿生殖道感染、輕度低容積；停藥於禁食／大手術防 `euDKA`；監測 `Na+ / Ketone` | **Type 1 DM、禁食/急性重病（`euDKA` 風險）**、`eGFR < 20`（降糖尿排純水效應顯著減弱） |
| **`Tolvaptan` (V2 拮抗劑)**<br>住院起始 **`15 mg PO QD`**（最大 `60 mg`） | 頑固 **`SIADH`** 或心衰高容積低血鈉（必於住院啟用！） | **`SALT-1/2` (*NEJM* 2006)**：直接阻集尿管 `V2` 排純水 (`Aquaresis`)，4 天升鈉 **`+4–5 mEq/L`** | **極易超速矯正 (`5–10%`)**、口渴多尿、嚴重肝毒性；啟用首 `24h` 每 **`6–8h`** 追 `Na+` | 🚨 **三大黑框紅線**：① **服藥首日嚴禁限水**（必開放自由喝水防暴衝！）；② **任何肝硬化／肝病絕禁（FDA 限用 `≤ 30d`，ADPKD 除外）**；③ 禁併強效 **`CYP3A4` 抑制劑**；無尿／低容積絕禁 |
| **`DDAVP (Desmopressin)`**<br>`1–2 mcg IV/SC q6–8h`（防超速 Clamp 或救援） | ① 高危 `Na ≤ 110–115` 預防性 Clamp；② 半夜突爆稀釋尿 (`> 150 mL/h`) 緊急煞車 | `15 min` 內鎖死 `AQP2` 停止失控水利尿；搭配 `D5W 3 mL/kg` 可成功逆轉超速防 `ODS` | 若未限水喝入純水會引發急性血鈉再暴跌與腦水腫；每 `4h` 追 `Na+` 與尿量 | 🚨 **原發性多渴症 (`Primary Polydipsia`) 無法配合限水者絕對禁用**；高容積心衰水腫慎用 |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜低血鈉依滲透壓／容積與 `UNa / UOsm` 鑑別（含 `SIADH` vs `CSW` 精準對照）

| 分型路徑 | 滲透壓與 `UOsm` | `ECF` 容積與 `UNa` | 核心疾病與關鍵鑑別指標 | 第一線處置方向 |
| :--- | :--- | :--- | :--- | :--- |
| **假性 / 高張性** | `Posm 275–295` 或 `> 295` | 依原病 | 假性＝高 TG/骨髓瘤/IVIG（**`Direct ISE` 正常**）；高張＝高血糖（`Katz 1.6 / Hillier 2.4`）、`TURP Glycine`（高 `OG`＋高血氨） | 假性免治鈉；高血糖給胰島素＋等張液；`TURP` 症狀給 `3% NaCl` ± `IHD` |
| **低張・ADH 關閉** | `Posm < 275` ＋ **`UOsm < 100`** | 正常容積、`UNa` 變異 | **原發多渴症**、**`Beer Potomania` / `Tea-and-Toast`**（低溶質日上限 3L）、`Reset Osmostat` | 原發多飲限水；`Beer Potomania` 恢復飲食／慢補溶質（**🚨 極易暴衝，早用 `DDAVP Clamp`！**） |
| **低張・低血容積** | `Posm < 275` ＋ `UOsm ≥ 100` | 乾癟低壓<br>• `UNa < 20`（腎外）<br>• `UNa > 30`（腎失） | 腎外：腹瀉、燒燙傷、嘔吐（看 **`UCl < 20`**）<br>腎失：**`Thiazide`**、`Addison's`（高鉀低壓）、**腦耗鹽 (`CSW`)** | 補 **`0.9% NaCl`** 恢復容積（⚠️ 一補飽 ADH 驟關易爆稀釋尿超速，緊盯尿量備 `DDAVP`！） |
| **低張・高血容積** | `Posm < 275` ＋ `UOsm ≥ 100` | 水腫／腹水／JVD<br>• `UNa < 20`（心/肝/腎病）<br>• `UNa > 20`（ESKD） | 失代償心衰、肝硬化腹水、重度腎病症候群（低鈉反映重度交感/ADH 預後極差）；晚期 AKI/CKD | 限水限鹽＋**`IV Loop`** 脫水＋治原病；心衰可短期 `Tolvaptan`（**肝硬化絕禁 `Tolvaptan`！**） |
| **🔥 `SIADH` vs `CSW` 精準對照** | 兩者皆 `Posm < 275`、`UOsm > 100`、`UNa > 30`、低血尿酸 (`< 4`) | • **`SIADH`**：**正常容積**（無脫水、CVP/BUN 正常偏低）<br>• **`CSW`**：**低血容積**（多尿、脫水、高 Hct、姿勢低壓、SAH 術後常見） | • **`SIADH`**：必先排 **`Cortisol`（次發腎上腺不全）與 `TSH`**；**血鈉正常後 `FEUrate` 恢復 `< 11%`**<br>• **`CSW`**：中樞利鈉肽致狂排鈉尿；**血鈉正常後 `FEUrate` 仍持續 `> 11%`！** | • **`SIADH`**：**嚴禁滴 `0.9% NaCl`（脫鹽！）**；限水（看 Furst）→ `Urea / Loop+鹽 / Empagliflozin / Tolvaptan`<br>• **`CSW`**：**嚴禁限水（致腦血管痙攣中風！）**；補 **`0.9%` 或 `3% NaCl`** ± `Fludrocortisone` |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：高尿滲 `SIADH` (`UOsm 620`) 住院先開 `0.9% NaCl` 100 mL/h 試滴「慢慢補鈉」。**
   - `✅ 正解`：觸發**脫鹽現象 (`Desalination`)**！`1 L 0.9% NaCl` (`308 mOsm`) 僅需 `0.5 L` 濃縮尿即排光鹽分，淨留 `0.5 L` 純水讓血鈉越滴越低！`SIADH` 應限水或上 `Urea / Loop+鹽 / Empagliflozin / Tolvaptan`，重度症狀直接打 `3% NaCl`。
2. **`🚨 陷阱`：低血鈉合併低血鉀 (`Na 110, K 2.4`) 時，點滴一面補 `3% NaCl` 一面大灌 `IV KCl`，結果 12 小時血鈉飆升 `+14 mEq/L`。**
   - `✅ 正解`：依 **`Edelman` 方程式**，**補 `1 mEq KCl` 進入細胞換出 `Na+` 的升鈉效力完全等於 `1 mEq NaCl`**！重度低血鉀病人本身亦屬 `SHALK` 極高危 `ODS` 族群，補鉀時必同步調降或暫停含鈉輸液，並預先考慮 `DDAVP Clamp`。
3. **`🚨 陷阱`：正常容積、血鉀正常的低血鈉病人直接診斷 `SIADH`，沒抽清晨 `Cortisol`。**
   - `✅ 正解`：**次發性腎上腺不全**（垂體病變／長期類固醇停藥）因醛固酮仍正常故**血鉀完全正常**，但缺乏 `Cortisol` 會直接解除下視丘 ADH 負回饋，外觀 100% 偽裝成 `SIADH`！確診 `SIADH` 前必驗 `Cortisol` 與 `TSH`（給第一針 `Hydrocortisone` 後須緊盯防突爆稀釋尿超速！）。
4. **`🚨 陷阱`：半夜發現慢性低血鈉（原 `Na 106`）10 小時已升到 `118`，想說「既然已經超速就停點滴觀察，別再動它了」。**
   - `✅ 正解`：錯誤！研究與指南明確證實，超速後早期**「主動回降 (`Re-lowering`)」**能真正挽救星狀膠質細胞防 `ODS`！立即執行三步救援：① 停鈉鉀；② 打 **`DDAVP 2 mcg IV`** 鎖尿；③ 輸 **`D5W 3 mL/kg over 1h`** 反覆把血鈉壓回 `≤ 6–8 mEq/L/24h` 安全線內！
5. **`🚨 陷阱`：開 `Tolvaptan 15 mg` 給肝硬化低血鈉病人，或給 `SIADH` 病人吃 `Tolvaptan` 首日還同時嚴格限水 `800 mL/d`。**
   - `✅ 正解`：**任何肝硬化／肝病絕對禁用 `Tolvaptan`**（FDA 黑框致死性肝衰竭警訊！）；且服 `Tolvaptan` **首日嚴禁限水**，必須開放自由口渴飲水防止血鈉暴衝 `> 12 mEq/L/24h`！
6. **`🚨 陷阱`：相信 `Adrogué-Madias` 公式算出「滴 `0.9% NaCl` 24h 只會升 `4 mEq/L`」，就把 `Beer Potomania` 或 `Thiazide` 低鈉病人放到隔天早上才複抽血鈉。**
   - `✅ 正解`：公式完全忽略腎臟在溶質恢復或 ADH 關閉後突爆的 **`200–500 mL/h` 稀釋水利尿**！此兩類病人是病房半夜暴衝致 `ODS` 的頭號地雷，必設 **每小時記尿量**（`> 150 mL/h` 立刻報值班）與 **每 `4–6h` 抽血鈉**！
7. **`🚨 陷阱`：把動脈瘤性蛛網膜下腔出血 (`SAH`) 後之低血鈉 (`Na 126`) 一律當 `SIADH` 嚴格限水。**
   - `✅ 正解`：SAH 極常發生**腦耗鹽 (`CSW`)** 或血管痙攣高危；貿然限水將直接誘發嚴重**腦血管痙攣與大範圍缺血中風**！SAH 低血鈉寧可補 `0.9%` / `3% NaCl` 維持等容積，絕不可盲目限水。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`SALSA`** (2021, *JAMA Intern Med*) | 中重度有症狀低血鈉 (`Na ≤ 125`, `n=178`) | `3% NaCl` 快速間歇推注 (`RIB`) vs 慢速連續滴注 (`SCI`) | 過度矯正率 `17.2% vs 24.2%`；**需再降鈉救援顯著更低 (`41.4% vs 57.1%`)** 且 1h 達標更快 | 確立症狀性低血鈉首選 **`3% NaCl 100–150 mL` 間歇推注** |
| **`SALT-1 / SALT-2`** (2006, *NEJM*) | 正常或高容積低血鈉 (`n=448`) | `Tolvaptan 15–60 mg/d` vs 安慰劑 | 第 4 天與第 30 天血鈉顯著升高 **`+4–5 mEq/L`**；停藥 7 天後復發 | 確立 `V2` 拮抗劑強效排純水療效（後續立下肝病黑框警訊） |
| **`SANDx` / `EMPAG-SIADH`** (2020 & 2023, *JASN*) | 住院與門診 `SIADH` 患者 | `Empagliflozin 25 mg QD`＋限水 vs 單純限水 | 4 天血鈉多升 **`+3–4 mEq/L`**（門診 4 週亦顯著升鈉），極少超速 | 確立 `SGLT2i` 為 `SIADH` 耐受極佳的新興口服二線用藥 |
| **`Proactive DDAVP Clamp`** (Perianayagam/Sterns, 2008, *CJASN*) | 重度低血鈉 (`Na < 120`) 高危超速族群 | 預先 `DDAVP q6–8h + 3% NaCl` 控速 | `24h` 血鈉平均穩升 **`5.8 mEq/L`**，**無人超過 `12 mEq/L` 且零 `ODS`** | 建立重度高危低血鈉主動接管腎臟排水之 `DDAVP Clamp` 標準協議 |
| **`Garrahy FR RCT`** (2020, *JCEM*) | 慢性 `SIADH` (`n=46`) | 限水 `1 L/d` vs 無特殊處置 | 第 3 天血鈉 **`+3 vs +1 mEq/L`**；但 **`> 30–40%` 限水無反應** | 驗證限水安全但效果溫和，確立 **`Furst > 1.0` 早換二線** |
| **`MacMillan` / `Ayus`** (2023 *NEJM Evid* / 2025 *JAMA Intern Med*) | 住院重度低血鈉大型世代 (`> 22,000` 人) | 矯正速率 `< 4` / `4–8` / `> 8 mEq/L/24h` | 真實 `ODS` 僅 **`0.05–0.2%`**（集中 `Na < 110`＋`SHALK`）；極慢 `< 4` 住院死亡偏高 | 提醒避免停滯過慢，但高危仍嚴守 **`目標 4–6、硬上限 ≤ 8 (SHALK ≤ 6)`** |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Hyponatremia-脫鹽陷阱與Furst】SIADH 病人血鈉 118、尿鈉 90、尿鉀 50、尿滲透壓 620 mOsm/kg，若值班誤開 `0.9% NaCl` 點滴會發生什麼事？其 `Furst Ratio` 為多少、單靠限水有效嗎？ :: A: 會發生「脫鹽現象 (Desalination)」使血鈉越滴越低（1L 食鹽水含 308 mOsm 溶質，腎臟僅用 0.5L 濃縮尿即排光鹽分，淨留 0.5L 純水在體內）！Furst Ratio = (90+50)/118 = 1.19 > 1.0，單靠限水 100% 失敗，必須加用口服 Urea、Loop+鹽錠、SGLT2i 或 Tolvaptan！
- Q: 【Hyponatremia-SALSA與超速救援】依 `SALSA` 試驗，嚴重有症狀低血鈉（抽搐昏迷）首選如何給 `3% NaCl`？若慢性低血鈉（起始 Na 106）治療 8 小時後突排大量稀釋尿且血鈉飆至 117 mEq/L，緊急三步救援為何？ :: A: 抽搐急症首選「快速間歇推注 (RIB)」3% NaCl 100–150 mL over 10–20 min，1 小時急拉 +4–6 mEq/L 退腦壓即踩煞車！慢性超速救援三部曲：① 立停所有含鈉輸液與 KCl（補 1 mEq K+ 等同 1 mEq Na+）；② 立打 DDAVP 2 mcg IV/SC 鎖死稀釋尿；③ 主動靜脈回輸 D5W 3 mL/kg over 1h 重複至壓回 24h 升幅 ≤6–8 mEq/L 安全線內！
- Q: 【Hyponatremia-四大偽裝與特殊題】① 確診 SIADH 前必抽哪兩項內分泌荷爾蒙（尤血鉀正常之低血鈉）？② 如何用尿酸排泄分率 (`FEUrate`) 區分 SIADH 與腦耗鹽 (`CSW`)？③ 經尿道攝護腺刮除 (`TURP`) 用 Glycine 沖洗後突發昏迷失明與 Na 108，其血清滲透壓差與血氨有何特徵？ :: A: ① 必先驗清晨 Cortisol（排除次發性腎上腺不全，缺 Cortisol 會直接刺激 ADH 且血鉀正常！）與 TSH（甲低）；② 血鈉矯正回正常後，SIADH 的 FEUrate 恢復正常 (<11%)，CSW 仍持續 >11%；③ TURP 吸收大量無電解質 Glycine 呈現「高滲透壓差 (Osmolal gap 飆高)」＋ Glycine 代謝所致「嚴重高血氨」與短暫失明！
- Q: 【Hyponatremia-Beer Potomania與Thiazide】為何「只喝啤酒不吃飯 (`Beer Potomania`)」與「吃 `Thiazide` 老婦人」是臨床上最容易發生自動超速矯正致 `ODS` 的兩大陷阱？ :: A: Beer potomania 因缺溶質無法排水（Uosm <100），一旦給食鹽水或進食補充溶質，瞬間每日可排十幾公升稀釋尿；Thiazide 停藥並補水補鉀後稀釋段恢復、ADH 瞬間關閉亦爆發大量水利尿，兩者實際血鈉升速皆遠超 Adrogué-Madias 公式預估，極易衝破上限致 ODS！

---
**關聯筆記**：[[Hypernatremia_DI]] ｜ [[Potassium_Tubulopathies_Mg_Phos]] ｜ [[AKI_Approach]] ｜ [[Adrenal_Disorders]] ｜ [[Pituitary_Disorders]] ｜ [[_Nephro_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
