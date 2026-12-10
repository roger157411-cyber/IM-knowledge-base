---
type: disease
subspecialty: Nephro
aliases:
  - Acid-Base Disorders
  - Metabolic Acidosis
  - Metabolic Alkalosis
  - HAGMA
  - NAGMA
  - GOLD MARK
  - Osmolal Gap
  - Toxic Alcohols
  - Methanol
  - Ethylene Glycol
  - D-Lactic Acidosis
  - Pyroglutamic Acidosis
  - Renal Tubular Acidosis
  - RTA
  - Urine Anion Gap
  - Urine Osmolal Gap
  - Fanconi Syndrome
  - 酸鹼平衡
  - 代謝性酸中毒
  - 代謝性鹼中毒
  - 陰離子間隙
  - 腎小管酸中毒
  - 毒醇中毒
tags:
  - board/high-yield
  - on-call
  - Nephro
  - ICU
  - senior-im
guideline_version: "Pocket Medicine Acid-Base Framework, EXTRIP Toxic Alcohol & Salicylate Guidelines, BICARICU-2 (JAMA 2025), ADVOR (NEJM 2022)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：酸鹼急症、毒醇解毒與 RTA／代鹼核心用藥五大維度比較表"
  - "表 6A：四大原發酸鹼失衡代償公式（Winter's 等）與 Delta-Delta Ratio 判讀表"
  - "表 6B：HAGMA（GOLD MARK）與有毒醇類（Methanol / Ethylene Glycol / Isopropanol）Osmolar Gap 及解毒比較表"
  - "表 6C：Type 1 / Type 2 / Type 4 RTA 尿 pH、血鉀、UAG/UOG 與補鹼治療比較表"
---

# 酸鹼平衡障礙、毒醇急症與腎小管酸中毒全解析 (Acid-Base & RTA) `⭐ 小麻v2`

> **一頁總綱**：酸鹼判讀嚴守**五步無盲點公式**：定原發 → 算預期代償 (`Winter's`) → **一律算白蛋白校正陰離子間隙 (`Corrected AG`)** → `HAGMA` 必算 **`Delta-Delta`** 抓三重異常 → 依 `GOLD MARK`（毒醇雙時相 `Osmolal Gap`、`D-乳酸`、`5-Oxoproline`）或 `NAGMA`（`UAG` vs 更準之 **`UOG`**、三大 `RTA`）及代鹼 **`Spot Urine Cl` (`< 20` vs `> 20`)** 一秒定型下醫囑。

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 正常基準與動靜脈換算
- **動脈血氣 (`ABG`) 正常值**：`pH 7.35–7.45`（基準 `7.40`）、`PaCO2 35–45 mmHg`（基準 `40`）、`HCO3- 22–26 mEq/L`（基準 `24`）。
- **動靜脈換算 (`VBG` vs `ABG`)**：周邊靜脈 `VBG` 之 `pH` 低 `0.03–0.04`、`PvCO2` 高 `4–6 mmHg`、`HCO3-` 幾乎一致；⚠️ **重度低灌流休克時動靜脈落差劇增，必改抽 `ABG`**。
- **生理代償鐵律**：人體代償**「永遠不過度代償 (`Never overcompensates`)」**（極少數例外：慢性高原／肝硬化呼鹼）。只要 `pH = 7.40` 但 `PaCO2 / HCO3-` 明顯異常，**100% 存在兩種反向原發異常**。

### 1.2 白蛋白校正 `AG`、滲透壓差 (`OG`) 與尿排氨指標 (`UAG / UOG`) 精確切點
- **白蛋白校正陰離子間隙 (`Corrected AG` — 正常 `10–12 mEq/L`)**：
  $$\text{Corrected AG} = [\text{Na}^+ - (\text{Cl}^- + \text{HCO}_3^-)] + 2.5 \times (4.0 - \text{Albumin [g/dL]})$$
  - ⚠️ **干擾陷阱**：① **低白蛋白 (`1.6 g/dL`)** 可將真實 `AG 18` 偽裝成 `12`；② **低／負 `AG (< 3)`** 見於嚴重低白蛋白、**`IgG` 骨髓瘤**（帶正電拉高 `Cl-`；`IgA` 帶負電不降 AG！）、**鋰鹽 (`Li+`) / 高鈣 / 高鎂**、**溴化物 (`Bromide`) 或嚴重高血脂／水楊酸**干擾氯電極致 `Pseudohyperchloremia`。
  - 即使 `pH / HCO3-` 完全正常，只要 **`Corrected AG > 20`** 必潛藏 **`HAGMA` ＋ 代謝性鹼中毒**！
- **血清滲透壓差 (`Osmolal Gap, OG` — 正常 `< 10 mOsm/kg`)**：
  $$\text{Calc } P_{\text{osm}} = 2 \times \text{Na}^+ + \frac{\text{Glucose}}{18} + \frac{\text{BUN}}{2.8} + \frac{\text{Ethanol [mg/dL]}}{3.7 \text{ (或 4.6)}} \quad;\quad \text{OG} = \text{Measured } P_{\text{osm}} (\text{冰點法}) - \text{Calc } P_{\text{osm}}$$
  - ⚠️ **雙時相盲點**：毒醇剛飲入時 **`OG > 20–50` 但 `AG` 正常**；超過 `12–24h` 母醇轉成甲酸／草酸後 **`AG` 狂飆但 `OG` 可回落 `< 10`**！絕不可用正常 `OG` 排除晚期毒醇中毒。
- **尿陰離子間隙 (`UAG`) vs 尿滲透壓差 (`UOG`)**：
  $$\text{UAG} = U_{\text{Na}} + U_{\text{K}} - U_{\text{Cl}} \qquad;\qquad \text{UOG} = U_{\text{osm}} - \left[2(U_{\text{Na}} + U_{\text{K}}) + \frac{U_{\text{Urea}}}{2.8} + \frac{U_{\text{Glu}}}{18}\right] \quad \left(\text{尿 } \text{NH}_4^+ \approx \frac{\text{UOG}}{2}\right)$$
  - `UAG < 0`（`-20 ~ -50`）＝ 排 `NH4+` 正常（腸道流失／`0.9% NaCl`／穩態 Type 2 RTA）；`UAG > 0` ＝ 腎排氨障礙（Type 1/4 RTA）。
  - ⚠️ **`UAG` 假陽性陷阱**：**吸食強力膠／甲苯 (`Toluene` 尿排大量馬尿酸鹽 `Hippurate-`)** 或 **`DKA` 尿排酮酸根 (`β-OHB-`)** 會帶走 `Na+/K+` 使 `UAG` 變**假性正值**！改算 **`UOG > 150–400` (`NH4+ > 75`)** 證明排氨極佳，**`UOG < 100` (`NH4+ < 40`)** 才確診真性遠端 `Type 1 / 4 RTA`。

<figure class="diagram-card">
<svg viewBox="0 0 900 265" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="酸鹼五步判讀與GOLD MARK高陰離子間隙酸中毒毒醇滲透壓差及RTA/代鹼決策圖解">
  <rect x="0" y="0" width="900" height="265" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 小麻酸鹼實戰三核心：五步混合酸鹼秒判 · GOLD MARK 與毒醇滲透壓差 · NAGMA / RTA 與代鹼尿氯分流</text>
  <!-- Panel 1: 5-Step & Delta-Delta -->
  <g transform="translate(16,38)">
    <rect width="284" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--primary, #2563eb)">① 五步判讀 ＆ Delta-Delta 抓三重異常</text>
    <text x="10" y="41" font-size="9.5" fill="var(--foreground, #0f172a)">1. 定原發 ➔ 2. 算 Winter's: PaCO2 = 1.5×HCO3 + 8±2</text>
    <text x="10" y="59" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">3. 必算白蛋白校正 AG = AG + 2.5 × (4 − Alb)</text>
    <text x="10" y="77" font-size="9.5" fill="var(--foreground, #0f172a)">4. HAGMA 算校正 HCO3 = 實測 HCO3 + (cAG − 12)：</text>
    <rect x="10" y="86" width="264" height="62" rx="5" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
    <text x="16" y="103" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">• &lt; 22 (ΔAG/ΔHCO3 &lt;1) ＝ 合併 NAGMA (腹瀉/NS)</text>
    <text x="16" y="121" font-size="9.5" font-weight="700" fill="var(--success, #16a34a)">• 22–26 (比值 1–2) ＝ 單純 HAGMA</text>
    <text x="16" y="139" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">• &gt; 26 (比值 &gt;2) ＝ 合併代謝鹼 (嘔吐) 或慢性呼酸！</text>
    <text x="10" y="168" font-size="9.5" font-weight="800" fill="var(--warning, #d97706)">⚡ 經典「HAGMA + 原發呼鹼」雙重異常：</text>
    <text x="10" y="185" font-size="9.5" fill="var(--foreground, #0f172a)">水楊酸 (Aspirin) 中毒、敗血症休克、失代償肝硬化！</text>
    <text x="10" y="201" font-size="9" fill="var(--muted-foreground, #64748b)">*低 AG (&lt;3)：低白蛋白、IgG 骨髓瘤(非IgA!)、鋰鹽、溴中毒</text>
  </g>
  <!-- Panel 2: GOLD MARK & Osmolal Gap Time Trap -->
  <g transform="translate(312,38)">
    <rect width="286" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--error, #dc2626)">② GOLD MARK 與毒醇「滲透壓差雙時相」</text>
    <text x="10" y="40" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">Glycols(乙/丙二醇) · Oxoproline(慢性普拿疼) · L-lactate</text>
    <text x="10" y="57" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">D-lactate(短腸症!) · Methanol · ASA · Renal · Keto</text>
    <rect x="10" y="67" width="266" height="82" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="16" y="84" font-size="9.5" font-weight="800" fill="var(--error, #dc2626)">🚨 算血清滲透壓差 OG = 實測 Posm − 計算 Posm：</text>
    <text x="16" y="101" font-size="9" fill="var(--foreground, #0f172a)">• 早期剛喝毒醇：OG 飆高 (&gt;10–20)，但 AG 尚未升高！</text>
    <text x="16" y="117" font-size="9" font-weight="700" fill="var(--error, #dc2626)">• 晚期代謝成甲酸/草酸：AG 狂飆，但 OG 可變回正常！</text>
    <text x="16" y="135" font-size="9.5" font-weight="700" fill="var(--success, #16a34a)">➔ 解毒：立即 Fomepizole ＋ 重症高血酸急洗 IHD！</text>
    <text x="10" y="167" font-size="9.5" fill="var(--foreground, #0f172a)">• 甲醇＝視網膜水腫失明＋給葉酸 ｜ 乙二醇＝信封草酸鈣＋B6</text>
    <text x="10" y="185" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">• 異丙醇 (搓揉酒精)：僅高 OG＋酮尿，無酸中毒(不給解毒劑!)</text>
    <text x="10" y="201" font-size="9" fill="var(--muted-foreground, #64748b)">• 靜脈高劑量 Lorazepam/Diazepam 溶劑＝丙二醇乳酸中毒！</text>
  </g>
  <!-- Panel 3: NAGMA (UAG/UOG) & Metabolic Alkalosis -->
  <g transform="translate(610,38)">
    <rect width="274" height="212" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--success, #16a34a)" stroke-width="1.8"/>
    <text x="10" y="20" font-size="11.5" font-weight="800" fill="var(--success, #16a34a)">③ NAGMA / RTA ＆ 代謝性鹼中毒尿氯</text>
    <text x="10" y="40" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">● NAGMA 先算 UAG (UNa+UK−UCl) 或 UOG (測 NH4+)：</text>
    <text x="14" y="56" font-size="9" fill="var(--foreground, #0f172a)">• 腸流失 (UAG&lt;0)：腹瀉、胰膽管引流、輸尿管乙狀結腸造口</text>
    <text x="14" y="72" font-size="9" font-weight="700" fill="var(--error, #dc2626)">• Type 4 RTA (唯一高鉀, pH&lt;5.5) ｜ Type 1 (低鉀, pH&gt;5.5)</text>
    <text x="14" y="88" font-size="9" fill="var(--primary, #2563eb)">• Type 2 近端 Fanconi (骨髓瘤/TDF) ｜ 甲苯吸膠 (UOG高!)</text>
    <line x1="10" y1="98" x2="264" y2="98" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="116" font-size="9.5" font-weight="800" fill="var(--warning, #d97706)">● 代謝性鹼中毒 ➔ 一律抽單次尿氯 Urine Cl：</text>
    <text x="14" y="134" font-size="9.5" font-weight="700" fill="var(--primary, #2563eb)">1. UCl &lt; 20 (鹽水反應型)：嘔吐/NG、既往利尿劑、CF</text>
    <text x="20" y="150" font-size="9" fill="var(--foreground, #0f172a)">➔ 補 0.9% NaCl + KCl（心衰水腫禁灌鹽水，改給 Diamox!）</text>
    <text x="14" y="168" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">2. UCl &gt; 20 (鹽水阻抗型)：看血壓！</text>
    <text x="20" y="184" font-size="9" fill="var(--foreground, #0f172a)">• 高血壓：PA、Cushing、Liddle、甘草 ｜ 正常壓：Gitelman/</text>
    <text x="20" y="199" font-size="9" fill="var(--foreground, #0f172a)">  Bartter、現正作用中利尿劑、重度缺鉀 (&lt;2.0) / 缺鎂</text>
  </g>
</svg>
</figure>

---

## §2. 病因、誘因與病生理分型

- **`HAGMA` 現代八大核心 (`GOLD MARK`)**：
  - **`G`lycols**：**乙二醇 (`Ethylene glycol` 防凍劑)** 產草酸致腦神經麻痺＋草酸鈣 AKI＋血氣機 **`Lactate Gap` 假爆表**；**丙二醇 (`Propylene glycol`)** 見於 ICU 高劑量 `IV Lorazepam / Diazepam / Phenytoin / Etomidate` 溶劑蓄積。
  - **`O`xoproline (`5-Oxoproline` 焦麩胺酸)**：高齡營養不良／酗酒女性長期服**治療劑量 `Acetaminophen`**（± `Flucloxacillin`）耗竭穀胱甘肽（Lactate/Ketone/毒醇全陰！）。
  - **`L`-Lactate**：**Type A 缺氧**（休克、腸缺血、CO/氰化物 [`Nitroprusside` → 給 `Hydroxocobalamin`]）；**Type B 非缺氧**（肝衰、淋巴瘤 `Warburg` 併極端低血糖、`Metformin [MALA]`、`Linezolid`、`Propofol PRIS`、`β2-agonist`、NRTI、嚴重 `Vit B1` 缺乏）。
  - **`D`-Lactate**：**短腸症候群／空腸迴腸繞道**大餐後突發醉酒樣共濟失調、構音障礙＋`HAGMA`（醫院常規 `L-LDH` 法完全正常！）。
  - **`M`ethanol**：假酒／清潔劑 → **甲酸 (`Formic acid`)** 毒殺視神經（暴風雪視野 `Snowfield vision`、視神經盤水腫）與殼核出血壞死＋胰臟炎。
  - **`A`spirin (`Salicylates`)**：刺激延髓呼吸中樞＋解偶聯氧化磷酸化 → 經典 **「原發呼鹼 ＋ `HAGMA`」**＋耳鳴／發燒／肺水腫。
  - **`R`enal failure (`eGFR < 15–20`)**：硫酸／磷酸鹽滯留（`AG` 常 `15–25`，鮮少 `> 30`）。
  - **`K`etoacidosis**：`DKA`、**`AKA`**（90% 為 `β-OHB` 致尿酮 Nitroprusside 試紙假陰性！先打 `Thiamine` 再灌 `D5NS`）、飢餓、**`SGLT2i euDKA`**。
- **`NAGMA`（高氯酸中毒）**：① **腸道流失**（腹瀉、胰膽瘻管、輸尿管乙狀結腸吻合）；② **大量 `0.9% NaCl`**；③ **三大 `RTA`**（Type 1 遠端、Type 2 近端 `Fanconi`、Type 4 低醛固酮高血鉀）；④ 甲苯吸膠 (`Toluene`)、早期 CKD。
- **代謝性鹼中毒維持四惡性循環與「反常酸性尿」**：正常腎日排上千 mEq `HCO3-`，持續代鹼必因 ① `↓EABV`、② **缺氯**（`Pendrin` 停擺）、③ **低血鉀**（`H+` 入小管細胞狂排酸致 **`Paradoxical Aciduria`, 尿 `pH < 5.5`**）、④ 高醛固酮。分**鹽水反應型 (`UCl < 20`)** vs **鹽水阻抗型 (`UCl > 20`)**（高血壓：`PA / Cushing / Liddle / 甘草 / RAS`；正常壓：作用中利尿劑、`Bartter / Gitelman`、極低鉀 `< 2.0`／缺鎂、**`Milk-Alkali Syndrome`** [吞鈣片＋Vit D 致高血鈣＋代鹼＋AKI]）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與五步公式定位（0–15 min）
1. **氣道與意識警訊**：水楊酸中毒煩躁／耳鳴（🚨 **非必要絕勿貿然插管！**）、毒醇視力模糊或醉態無酒味、呼吸肌疲勞（`PaCO2` 高於 `Winter's` 上限 ＝ 即將呼吸停止）。
2. **立即抽 `ABG`（休克/呼吸異常必抽）＋ `BMP` ＋ `Albumin` ＋ `Lactate`**：當場依序完成 **Step 1 定原發 → Step 2 代償公式 → Step 3 算 `Corrected AG` → Step 4 若 HAGMA 算 `Delta-Delta`**。

### Step 2｜病因分流核心檢驗（1–6 h）
1. **`HAGMA` 必抽組合**：**實測 `Posm`（冰點法算 `OG`）**、**血漿 `β-hydroxybutyrate`**（非僅看尿酮試紙！）、**`Ethanol`、`Salicylate`、`Acetaminophen` 濃度**、尿液顯微鏡（查乙二醇信封草酸鈣結晶）± 伍氏燈照尿（乙二醇螢光）。
2. **`NAGMA` 必抽組合**：**單次尿液 `UNa / UK / UCl / UOsm / UUrea / UGlu / Urine pH`**（同步算 `UAG` 與 `UOG`），懷疑 `Fanconi` 加驗血/尿磷、尿酸、尿糖。
3. **代謝性鹼中毒必抽**：**先抽 `Spot Urine Cl`（禁單看 `UNa`！）** ＋ 測血壓、血鉀、血鎂、血鈣。

### Step 3｜進階確診與專一毒物／內分泌定型（> 6–24 h — 🚨 順序紅線！）
1. **疑毒醇中毒紅線**：**🚨 不可等待血中甲醇／乙二醇氣相層析報告（常需數天）！** 只要臨床高度懷疑或 `OG > 10`＋未解 `HAGMA` → **立即先給 `Fomepizole`**！
2. **不明 `HAGMA` 且 Lactate/Ketone/毒醇皆陰**：短腸症史開 **特殊 `D-lactate`**；長期吃普拿疼營養不良女性驗 **尿 `5-Oxoproline`（有機酸分析）**，同時直接先給 `NAC`。
3. **確診 `RTA` 進階排查**：Type 1 查 **`Anti-SSA/SSB (Sjögren)`**、腎超（查腎鈣質沉著／磷酸鈣結石）；成人新發 Type 2 `Fanconi` **必先驗 `SPEP/UPEP+IFE + FLC` 排除多發性骨髓瘤輕鏈**；鹽水阻抗高血壓代鹼查 **`ARR`（Aldosterone / Renin）** 與 `Cortisol`。

---

## §4. 風險分層與處置決策樹

> [!on-call] 酸鹼急症床邊處置與 `EXTRIP` 緊急透析紅線
> 1. **重度酸血症一般原則**：優先治原發因（休克復甦、DKA 胰島素）；**AKI Stage 2–3 併 `pH < 7.20`** 且無肺水腫優先打 **`4.2% IV NaHCO3` 維持 `pH ≥ 7.30`**（`BICARICU-2` 降洗腎 15.5%）；**單純乳酸中毒或 DKA `pH ≥ 7.0` 不常規打 `NaHCO3`**（增 CO2 惡化細胞內酸中毒與反彈鹼）。
> 2. **毒醇中毒（甲醇／乙二醇）三支箭**：① **立給 `Fomepizole 15 mg/kg IV`**（`EXTRIP` 首選，優於 Ethanol）；② 輔酶分流：**甲醇給 `Folinic acid / Folate 50 mg IV q4–6h`**、**乙二醇給 `Thiamine 100 mg + Pyridoxine (B6) 50 mg IV q6h`**；③ **急洗 `IHD` 指徵**：毒醇濃度 `> 50 mg/dL`、`pH < 7.15–7.25`、**甲醇任何視力異常**、或**乙二醇出現 AKI**！
> 3. **水楊酸中毒急處**：立給 **等張 `IV NaHCO3`（3 amp 入 1L D5W 滴注）** 維持 **血 `pH 7.45–7.50`**（防酸血使水楊酸入腦）＋ **尿 `pH 7.5–8.0`**（離子捕捉排毒，必同步補 `KCl` 守 `K+ ≥ 4.0`！）；**急洗 `IHD` 指徵 (`EXTRIP`)**：濃度 **`> 100 mg/dL`**（慢性 `> 60`）、意識改變／腦水腫、肺水腫、或腎衰。若迫不得已插管，**必維持插管前極高每分鐘通氣量（防 `PaCO2` 一升即心跳停止！）**。
> 4. **代謝性鹼中毒分流**：**`UCl < 20`** 真脫水 → **`0.9% NaCl + 大量 KCl`**；心衰／肝硬化水腫濃縮性代鹼 → **嚴禁灌鹽水，給 `Acetazolamide 250–500 mg IV/PO`**（`ADVOR`）± `Spironolactone`。**`UCl > 20`** → 治原發內分泌／補鉀補鎂（`K+ < 2.0` 或缺鎂不補回無法退鹼）。

<figure class="diagram-card">
<svg viewBox="0 0 900 245" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="三大腎小管酸中毒RTA腎元定位與Fanconi症候群及代謝性鹼中毒維持機轉圖解">
  <rect x="0" y="0" width="900" height="245" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 腎元解剖定位圖解：近端 Type 2 (Fanconi) vs 遠端 Type 1 vs Type 4 RTA ＆ 代謝性鹼中毒維持四惡性循環</text>
  <!-- Left: Nephron RTA Map -->
  <g transform="translate(16,38)">
    <rect width="458" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">① 三大 RTA 腎元病變位置與秒殺口訣</text>
    <rect x="12" y="30" width="434" height="48" rx="5" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.5"/>
    <text x="18" y="47" font-size="10" font-weight="800" fill="var(--warning, #d97706)">近端小管 Type 2 RTA ＋ Fanconi 症候群（血糖正常卻尿糖+、低血磷、低尿酸、胺基酸尿）</text>
    <text x="18" y="65" font-size="9.5" fill="var(--foreground, #0f172a)">成人頭號查：多發性骨髓瘤輕鏈 ＆ Tenofovir (TDF) / Topiramate / Diamox（尿 pH 可 &lt;5.5，軟骨症！）</text>
    <rect x="12" y="84" width="434" height="48" rx="5" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.5"/>
    <text x="18" y="101" font-size="10" font-weight="800" fill="var(--primary, #2563eb)">遠端集尿管 Type 1 RTA（閏細胞 H⁺ 泵壞死 ➔ 低血鉀 ＋ 尿 pH「永遠 &gt;5.5」）</text>
    <text x="18" y="119" font-size="9.5" fill="var(--foreground, #0f172a)">成人頭號查：Sjögren 修格蘭氏症、SLE、Amphotericin B ➔ 低尿檸檬酸狂長「磷酸鈣腎結石」！給 K-Citrate</text>
    <rect x="12" y="138" width="434" height="44" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.6"/>
    <text x="18" y="155" font-size="10" font-weight="800" fill="var(--error, #dc2626)">集尿管 Type 4 RTA（低腎素低醛固酮/阻抗 ➔ 唯一「高血鉀」抑制近端產氨！尿 pH &lt;5.5）</text>
    <text x="18" y="172" font-size="9.5" fill="var(--foreground, #0f172a)">成人頭號查：糖尿病腎病變 (#1)、RASi/MRA/Baktar/Heparin/Tacrolimus ➔ 降血鉀即恢復排酸！</text>
  </g>
  <!-- Right: Metabolic Alkalosis Maintenance & Treatment -->
  <g transform="translate(488,38)">
    <rect width="396" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--error, #dc2626)">② 為何正常腎臟排不掉過多 HCO3⁻？（代鹼維持四元兇）</text>
    <text x="12" y="42" font-size="10" fill="var(--foreground, #0f172a)">正常腎每日可排上千 mEq HCO3⁻；代鹼之所以持續不退，必因：</text>
    <text x="16" y="62" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">1. 有效動脈血容積縮減 (↓EABV) ＋ 2. 缺氯 (Cl⁻ 耗竭，Pendrin 停擺)</text>
    <text x="16" y="81" font-size="10" font-weight="700" fill="var(--warning, #d97706)">3. 低血鉀 (K⁺ 出細胞換 H⁺ 入小管細胞，狂分泌酸並產生「反常酸性尿」!)</text>
    <text x="16" y="100" font-size="10" font-weight="700" fill="var(--error, #dc2626)">4. 續發或原發高醛固酮 (刺激集尿管 H⁺-ATPase 持續排酸留鹼)</text>
    <rect x="12" y="112" width="372" height="68" rx="5" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.5"/>
    <text x="18" y="130" font-size="10" font-weight="800" fill="var(--success, #16a34a)">💡 精準破局處置：</text>
    <text x="18" y="148" font-size="9.5" fill="var(--foreground, #0f172a)">• 真脫水 (UCl &lt;20)：給等張 0.9% NaCl ＋ 大量補 KCl 即自動排鹼！</text>
    <text x="18" y="166" font-size="9.5" font-weight="700" fill="var(--error, #dc2626)">• 心衰/肝硬化水腫狂打 Lasix 濃縮代鹼：禁灌鹽水！給 Acetazolamide 250–500mg！</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表

### 表 5A｜酸鹼急症、毒醇解毒與 RTA／代鹼核心用藥五大維度比較表

| 藥名／代表藥與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測 (Cons & Monitoring) | 絕對／相對禁忌與腎／肝紅線 (Contraindications & Cut-offs) |
| :--- | :--- | :--- | :--- | :--- |
| **`Fomepizole`**<br>Loading `15 mg/kg IV` → `10 mg/kg q12h × 4` → `15 mg/kg q12h`；**`IHD` 中縮短為 `q4h`** | 疑似或確診**甲醇／乙二醇中毒**（免等濃度即給！） | 強效競爭抑醇脫氫酶 (`ADH`)，**免調血中乙醇濃度、不抑意識、不致低血糖**；`META` 試驗防失明與死亡 | 價格高、靜脈炎、頭痛；持續給藥至毒醇 `< 20 mg/dL` 且酸血症完全解除 | 🚨 **異丙醇 (`Isopropanol`) 中毒絕對禁用**（會延長原藥 CNS 昏迷抑制！）；無腎肝減量限制 |
| **`IV Sodium Bicarbonate`**<br>• AKI 酸血：`4.2% 125–250 mL` 至 `pH ≥ 7.30`<br>• 水楊酸：`150 mEq / 1L D5W` 調至血 `7.45–7.50` / 尿 `7.5–8.0` | ① Stage 2–3 AKI＋`pH < 7.20`；② **水楊酸中毒鹼化排毒**；③ TCA 中毒寬 QRS；④ 高鉀合併酸血症 | `BICARICU-2` 降 AKI 洗腎 **`15.5%`**；水楊酸離子捕捉使腎清除增 **10–20×** 並阻其入腦 | 高血鈉、肺水腫、降 `iCa`、低血鉀（水楊酸鹼化必同步補 KCl！）、增 CO2 產量；每 `2h` 追 `ABG/Urine pH/K+` | 嚴重肺水腫、高血鈉 (`> 150`)、未保護氣道之重度呼吸衰竭；**`Type 2 RTA` 單灌鹼不補鉀會引爆致命低血鉀！** |
| **`N-Acetylcysteine (NAC)`**<br>`150 mg/kg IV` 1h → `50 mg/kg` 4h → `100 mg/kg` 16h | **`5-Oxoproline`（焦麩胺酸）`HAGMA`** 或急性普拿疼過量 | 快速補回細胞內穀胱甘肽 (`Glutathione`) 關閉 γ-glutamyl cycle，24–48h 逆轉嚴重 HAGMA | 類過敏反應 (`Anaphylactoid` 紅疹支氣管痙攣 — 減慢滴速非停藥)；追 `AG / HCO3-` | 無絕對禁忌（嚴重過敏史預給抗組織胺）；無須依腎功能調量 |
| **`Potassium Citrate`**<br>`1–2 mEq/kg/day` PO 分 3–4 次 | **`Type 1` 遠端 RTA** 首選長期維持治療 | **一石三鳥**：肝代謝成 `HCO3-` 矯酸＋補鉀＋提高尿檸檬酸防磷酸鈣結石與腎鈣質沉著 | 腸胃不適、腹脹；每 `2–4 週` 追 `K+ / HCO3- / 24h Urine Citrate` | **高血鉀 (`K+ > 5.0`)、Type 4 RTA、重度 CKD (`eGFR < 30`) 或少尿者禁用**（改 `NaHCO3`） |
| **`Acetazolamide (Diamox)`**<br>`250–500 mg IV/PO QD × 1–3d` | **心衰／肝硬化水腫濃縮性代謝性鹼中毒 (`HCO3- > 30`)** 或慢性呼酸合併代鹼阻礙拔管 | **`ADVOR` (*NEJM* 2022)**：抑近端碳酸酐酶排 `NaHCO3`，去充血率 **`42.2% vs 30.5%`** 且速退代鹼促拔管 | 低血鉀、輕度代謝性酸中毒、感覺異常；監測 `HCO3- / K+ / Na+` | **失代償肝硬化肝性腦病變**（鹼化尿液致 `NH3` 再吸收加重腦病！）、重度低血鉀、磺胺重度過敏、`eGFR < 10` |
| **`Fludrocortisone` / `SZC / Patiromer`**<br>Fludro `0.05–0.2 mg PO QD`；SZC `10 g TID × 48h → 5–10 g QD` | **`Type 4 RTA`**（低醛固酮高血鉀）：先停升鉀藥＋Loop＋降鉀粉；真缺醛固酮給 `Fludro` | **降血鉀本身即可解除對近端製氨抑制**，自動逆轉 `Type 4 RTA` 酸血症！ | `Fludrocortisone` 致**水腫、高血壓惡化、心衰**；`SZC` 含鈉 (`400 mg/5g`) 輕度水腫 | **心衰竭、未控高血壓、嚴重水腫之糖尿病 `Type 4 RTA` 避免 `Fludrocortisone`**（首選 `Loop + SZC/Patiromer`） |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜四大原發酸鹼失衡代償公式與 `Delta-Delta` 混合酸鹼判讀表

| 原發酸鹼異常 | 精確預期代償公式（基準 `PaCO2 40` / `HCO3- 24`） | 超出範圍之臨床判讀與警訊 |
| :--- | :--- | :--- |
| **代謝性酸中毒** | **🔥 `Winter's Formula`**：`Expected PaCO2 = 1.5 × [HCO3-] + 8 ± 2`<br>*(速算：`PaCO2 ≈ pH` 小數點後兩位，如 `pH 7.25 → ~25`)* | • 實測 `PaCO2` **> 上限** ＝ **合併呼酸（呼吸肌疲勞快插管！）**<br>• 實測 `PaCO2` **< 下限** ＝ **合併原發呼鹼（水楊酸、敗血症、肝硬化！）** |
| **代謝性鹼中毒** | `Expected PaCO2 = 0.7 × ([HCO3-] − 24) + 40 ± 2`<br>*(簡記：`HCO3-` 每升 `10`，`PaCO2` 升 `7`)* | 代償極限 `PaCO2 ≤ 55 mmHg`；`> 55–60` 提示合併 COPD 或中樞鎮靜 |
| **呼吸性酸中毒** | • **急性 (`< 24h`)**：`PaCO2 ↑ 10` → `HCO3- ↑ 1` (`pH ↓ 0.08`)<br>• **慢性 (`> 3–5d`)**：`PaCO2 ↑ 10` → `HCO3- ↑ 3.5–4` (`pH ↓ 0.03`) | COPD 預期 `HCO3- = 36` 卻見 `44` → 疊加利尿劑**濃縮性代鹼**（壓抑呼吸驅力致拔管失敗！） |
| **呼吸性鹼中毒** | • **急性 (`< 24h`)**：`PaCO2 ↓ 10` → `HCO3- ↓ 2`<br>• **慢性 (`> 2–3d`)**：`PaCO2 ↓ 10` → `HCO3- ↓ 4–5` | 查敗血症早期、PE、氣喘、高氨、懷孕（黃體素）、水楊酸、過度換氣 |
| **`Delta-Delta` 判讀**<br>*(僅用於 `HAGMA`)* | $\Delta\text{AG}/\Delta\text{HCO}_3^- = (\text{cAG}-12)/(24-\text{HCO}_3^-)$<br>或 **校正 `HCO3-` = 實測 `HCO3- + (cAG − 12)`** | • **`< 1.0`** (`校正 HCO3- < 22`) ＝ **合併 `NAGMA`**（腹瀉 / 灌大量 `0.9% NaCl`）<br>• **`1.0–2.0`** (`22–26`) ＝ **單純 `HAGMA`**（乳酸平均 `~1.6`；DKA 常 `~1.0`）<br>• **`> 2.0`** (`> 26–28`) ＝ **合併代謝鹼（嘔吐）或慢性呼酸！** |

### 表 6B｜`HAGMA (GOLD MARK)` 與有毒醇類（甲醇 / 乙二醇 / 異丙醇）`Osmolar Gap` 及解毒比較表

| 毒醇／隱藏 `HAGMA` | `Osmolal Gap` (`> 10`) | `HAGMA` 酸中毒 | 專屬臨床與檢驗指紋 | 專一解毒與洗腎策略 (`EXTRIP`) |
| :--- | :---: | :---: | :--- | :--- |
| **甲醇 (`Methanol`)** | 早期極高；**晚期可正常** | **極重度**（甲酸） | 12–24h 後**暴風雪視野、視神經盤充血水腫失明**、殼核壞死、胰臟炎 | **`Fomepizole`** ＋ **`Folinic acid 50 mg IV q4–6h`** ＋ 視力異常/`pH < 7.15`/`> 50 mg/dL` **急洗 `IHD`** |
| **乙二醇 (`Ethylene Glycol`)** | 早期極高；**晚期可正常** | **極重度**（乙醇酸/草酸） | **信封/啞鈴草酸鈣結晶 AKI**、低血鈣、伍氏燈螢光、**血氣機假高 `Lactate Gap`** | **`Fomepizole`** ＋ **`Thiamine 100 mg + Vit B6 50 mg IV q6h`** ＋ AKI/`pH < 7.15`/`> 50 mg/dL` **急洗 `IHD`** |
| **異丙醇 (`Isopropanol`)** | **極高** | **❌ 完全無！** (`pH/AG` 正常) | 擦拭酒精代謝為**丙酮 (`Acetone`)** → 強陽性血/尿酮＋水果味＋深昏迷 | **僅支持療法！🚨 絕禁 `Fomepizole`**（阻代謝反而延長昏迷）；極重度休克才洗 `IHD` |
| **丙二醇 (`Propylene Glycol`)** | **升高** | **陽性**（D/L-乳酸） | ICU 連滴高量 **`IV Lorazepam / Diazepam / Phenytoin`** 溶劑蓄積＋AKI | 立即停含丙二醇靜脈劑型（改 `Midazolam/Propofol`）＋補液；重度酸血/AKI 洗 `IHD` |
| **`5-Oxoproline` / `D-Lactate`** | 正常 | **顯著 `HAGMA`** | `5-Oxo`：營養不良女性吃治療量普拿疼；`D-Lac`：短腸症大餐後共濟失調、**常規 L-lactate 正常** | `5-Oxo`：停普拿疼＋**`IV NAC`**；`D-Lac`：限碳水＋口服 **`Rifaximin / Metronidazole`** |

### 表 6C｜`Type 1` vs `Type 2` vs `Type 4 RTA` 尿 `pH`、血鉀、`UAG/UOG` 與補鹼治療比較表

| 鑑別維度 | **Type 1（遠端 `Distal RTA`）** | **Type 2（近端 `Proximal RTA`）** | **Type 4（低醛固酮 `Hyperkalemic RTA`）** |
| :--- | :--- | :--- | :--- |
| **病變位置與機轉** | 集尿管 α-閏細胞 `H+-ATPase / AE1` 缺陷，**無法排 `H+`** | 近端 `NHE3 / NBCe1` 重吸收 `HCO3-` 閾值降至 `~15`；常併 **`Fanconi`**（正常血糖尿糖、低磷、低尿酸、胺基酸尿） | **醛固酮缺乏／阻抗** → `ENaC` 降＋**高血鉀直接抑制近端製氨 (`Ammoniagenesis`)** |
| **血清鉀 (`K+`)** | **低血鉀**（常致急性軟癱麻痺） | **低血鉀**（補鹼時鈉衝遠端會讓血鉀暴跌！） | **🔥 高血鉀（唯一高鉀 RTA！）** |
| **最低尿 `pH` / `UAG` / `UOG`** | **永遠 `> 5.5`**；`UAG > 0`；`UOG < 100` | 穩態可 **`< 5.5`**（補鹼即飆 `> 7.0`、`FEHCO3 > 15%`）；穩態 `UAG < 0` | **`< 5.5`**（H+ 泵正常但缺 `NH3` 緩衝）；`UAG > 0`；`UOG < 100` |
| **腎結石與骨病變** | **極易雙側腎鈣質沉著＋「磷酸鈣結石」**（高尿鈣＋極低尿檸檬酸＋鹼尿） | **無結石**（尿檸檬酸正常），但因尿磷流失極易**軟骨症 (`Osteomalacia`)** | 無結石與軟骨症 |
| **成人高頻病因** | **`Sjögren` (#1)**、SLE、PBC、**`Amphotericin B`**、`Lithium`、`Ifosfamide` | **多發性骨髓瘤輕鏈 (#1)**、**`Tenofovir (TDF)`**、`Acetazolamide / Topiramate`、`Cisplatin` | **糖尿病腎病變 (#1 低腎素低醛固酮)**、`RASi/MRA/NSAID`、**`TMP-SMX / Pentamidine / Heparin / CNI`**、Addison's |
| **精準治療處方** | **`Potassium Citrate` `1–2 mEq/kg/d`**（矯酸＋補鉀＋防結石） | 停藥／治骨髓瘤；極大鹼量 `10–15 mEq/kg/d` **必配大量補鉀** ± 小量 Thiazide | **核心＝降血鉀恢復製氨**：限鉀＋停升鉀藥＋**`Loop + SZC/Patiromer`**；真缺醛固酮給 `Fludrocortisone 0.1 mg/d` |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：低白蛋白 (`1.6 g/dL`) 敗血病人表面 `AG = 12`、`pH = 7.40`，就判讀為「酸鹼完全正常」。**
   - `✅ 正解`：**每降 `1 g/dL` 白蛋白須加 `2.5` 校正 `AG`**！此例 `Corrected AG = 12 + 2.5 × 2.4 = 18`（隱藏 `HAGMA`），加上 `pH 7.40` 代表合併第二種鹼性異常（原發呼鹼或代鹼），絕非正常！
2. **`🚨 陷阱`：疑似喝假酒或防凍劑逾 24 小時，抽血見 `Osmolal Gap = 6 (< 10)` 就排除毒醇中毒。**
   - `✅ 正解`：毒醇呈**雙時相變化**——晚期母醇已全轉成甲酸／草酸，故 **`OG` 回落正常而 `AG` 衝破天際**！不可因 `OG < 10` 排除晚期甲醇／乙二醇中毒；反之剛喝下時可能 `OG > 30` 但 `AG` 尚未升。
3. **`🚨 陷阱`：水楊酸中毒病人因過度換氣 (`RR 36`, `PaCO2 18`) 看似喘得很累，就貿然插管並設常規呼吸器 (`RR 14`, `Vt 450`)。**
   - `✅ 正解`：此為致命醫源失誤！常規呼吸設定讓 `PaCO2` 由 `18` 驟升至 `40`，血 `pH` 瞬間酸崩，使非離子態水楊酸大量穿透血腦屏障引發**腦水腫與心跳停止**！應優先 `IV NaHCO3` 鹼化＋急洗 `IHD`，若必插管須維持高每分鐘通氣量守 `pH ≥ 7.45`。
4. **`🚨 陷阱`：吸食強力膠／甲苯 (`Toluene`) 併低血鉀 `NAGMA` 時，算 `UAG` 為正值就誤診為遠端 `Type 1 RTA`。**
   - `✅ 正解`：甲苯代謝產大量未測陰離子 **`Hippurate-`** 帶走尿 `Na+/K+` 使 **`UAG` 呈假陽性**！改算 **`UOG > 150–400` (`NH4+ > 75`)** 即可證明腎排氨正常，秒破偽裝。
5. **`🚨 陷阱`：近端 `Type 2 RTA` 病人只狂灌大量 `NaHCO3` 補鹼卻沒同步大量補鉀。**
   - `✅ 正解`：血中 `HCO3-` 一超過近端重吸收閾值，大量 `NaHCO3` 傾瀉到遠端集尿管，在醛固酮驅動下瘋狂「換進 `Na+`、排出 `K+`」，瞬間引爆**致命性低血鉀 (`K+ < 2.0`) 與呼吸肌麻痺**！
6. **`🚨 陷阱`：嘔吐代鹼看 `Spot UNa = 55 mEq/L` 以為不是低容積，或心衰水腫狂打 `Lasix` 致 `HCO3- = 38` 時灌 `0.9% NaCl` 退鹼。**
   - `✅ 正解`：劇吐代鹼因尿排 `NaHCO3` 會使 **`UNa` 假性偏高**，一律改看 **`Spot Urine Cl < 20 mEq/L`**！心衰水腫濃縮性代鹼嚴禁灌食鹽水，應給 **`Acetazolamide 250–500 mg`** 促近端排 `NaHCO3` 退鹼（`ADVOR`）。
7. **`🚨 陷阱`：異丙醇 (`Isopropanol`) 中毒見 `Osmolal Gap = 45`＋強陽性尿酮，趕緊打 `Fomepizole` 解毒。**
   - `✅ 正解`：異丙醇代謝成**丙酮 (`Acetone`)**，**完全不造成酸中毒 (`pH/AG` 正常)**！給 `Fomepizole` 反而阻斷清除、嚴重延長昏迷，僅需支持療法。

---

## §8. 關鍵實證試驗速查表

| 試驗／指引（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`BICARICU-2`** (2025, *JAMA*) | Stage 2–3 AKI 併 `pH ≤ 7.20` (`n=640`) | `4.2% IV NaHCO3` 目標 `pH ≥ 7.30` vs 對照 | 90d 死亡無差，**RRT 洗腎率大降 `15.5%` (`35% vs 50%`)** | AKI 合併重度代謝酸血症無肺水腫時優先給 `NaHCO3` |
| **`ADVOR`** (2022, *NEJM*) | 急性失代償心衰體液過載 (`n=519`) | `IV Acetazolamide 500 mg QD × 3d`＋Loop vs Loop | 3d 成功去充血 **`42.2% vs 30.5%` (`RR 1.46`)**，且顯著緩解高 `HCO3-` | 確立 `Acetazolamide` 於心衰利尿阻抗與濃縮性代鹼核心地位 |
| **`BICAR-ICU`** (2018, *Lancet*) | 重症 `pH ≤ 7.20` (`n=389`) | `4.2% NaHCO3` vs 無鹼劑 | 總死亡無差；**AKIN 2–3 亞組 28d 死亡 `46% vs 63%`**、洗腎 **`51% vs 73%`** | 奠定重症 AKI 酸血症緩衝治療實證基礎 |
| **`META` Trial** (Brent, 2001, *NEJM*) | 急性甲醇中毒 (`n=11`) | `Fomepizole` ± `IHD`（前瞻多中心） | 100% 阻斷甲酸繼續生成，**全數存活者零新發永久失明** | 確立 `Fomepizole` 取代乙醇為甲醇中毒一線解毒劑 |
| **`META-EG` Trial** (Brent, 1999, *NEJM*) | 急性乙二醇中毒 (`n=19`) | `Fomepizole` ± `IHD`（前瞻多中心） | 基準 `SCr` 正常者 **100% 免於腎損傷**，酸血症 3h 內逆轉 | 確立 `Fomepizole` 為乙二醇中毒黃金標準 |
| **`EXTRIP` Workgroup** (2015–2023, *CCM/KI*) | 水楊酸、甲醇、乙二醇中毒系統指引 | 體外清除 (`IHD`) 指徵國際共識 | 確立 `IHD` 切點：**水楊酸 `> 100` (慢性 `> 60`)**；**甲醇／乙二醇 `> 50`／`pH < 7.15`／視力或 AKI** | 提供毒物急症啟動間歇血液透析之精確操作紅線 |
| **`SMART`** (2018, *NEJM*) | ICU 成人 (`n=15,802`) | 平衡晶體液 vs `0.9% NaCl` | 減少高氯 `NAGMA` 並顯著降低 **`MAKE30` (`OR 0.90`)** | 終結大量 `0.9% NaCl` 醫源性高氯酸中毒常規 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Acid-Base-混合酸鹼秒判】敗血病患抽血見 `pH 7.42`、`PaCO2 22 mmHg`、`HCO3- 14 mEq/L`、`Na 138`、`Cl 96`、`Albumin 2.0 g/dL`，此病人同時有哪三種原發酸鹼異常？ :: A: ① 白蛋白校正 AG = [138 − (96+14)] + 2.5×(4−2) = 28 + 5 = 33（嚴重 HAGMA！）；② 依 Winter's 公式預期 PaCO2 = 1.5×14 + 8 = 29 ± 2，實測 22 遠低於下限（合併原發呼吸性鹼中毒！）；③ 校正後碳酸氫鹽 = 14 + (33−12) = 35 > 26（合併原發代謝性鹼中毒！）——共三重混合酸鹼異常！
- Q: 【Acid-Base-GOLD MARK兩大隱藏題】① 短腸症候群大餐後突發步態不穩口齒不清與 HAGMA，但常規 Lactate 與 Ketone 全正常；② 高齡營養不良女性長期吃治療劑量普拿疼突發嚴重 HAGMA（肝指數正常），各自診斷與治療為何？ :: A: ① D-乳酸中毒（常規檢驗只測 L-lactate！需限碳水化合物＋口服 Rifaximin/Metronidazole 抑腸菌）；② 5-Oxoproline（焦麩胺酸）酸中毒（穀胱甘肽耗竭所致，立即停普拿疼＋給 N-acetylcysteine 補回穀胱甘肽）！
- Q: 【Acid-Base-毒醇與異丙醇】喝下不明酒精類液體，如何區分「甲醇、乙二醇與異丙醇 (Isopropanol)」？為何喝完 24 小時後「血清滲透壓差 (Osmolal Gap) < 10」仍絕對不能排除甲醇或乙二醇中毒？ :: A: 甲醇致視神經盤水腫失明（補葉酸）；乙二醇致信封狀草酸鈣結晶 AKI 與血氣機假高 Lactate（補 B1+B6）；兩者皆需立即給 Fomepizole ± 急洗 IHD！異丙醇則代謝為丙酮，僅有高 OG＋酮尿但「完全無酸中毒」，禁給 Fomepizole！晚期（>12–24h）母醇已全代謝為甲酸／草酸，故 OG 回降正常但 AG 衝破天際！
- Q: 【Acid-Base-水楊酸中毒】水楊酸 (Aspirin) 中毒呈現哪種經典雙重酸鹼異常？給靜脈重碳酸鈉的「血與尿 pH 目標」及何時必須立刻血液透析？ :: A: 呈現「原發呼吸性鹼中毒 ＋ HAGMA」！給 IV NaHCO3 維持血 pH 7.45–7.50（防酸血使水楊酸入腦）並鹼化尿液至 pH 7.5–8.0 離子捕捉排毒（必補鉀！）；當濃度 >100 mg/dL（慢性 >60）、意識改變／腦水腫、肺水腫或腎衰竭時立即緊急血液透析 (IHD)！
- Q: 【Acid-Base-NAGMA與UOG】吸食強力膠／甲苯 (`Toluene`) 中毒引發低血鉀與 NAGMA 時，為何單算尿陰離子間隙 (`UAG`) 會誤判為遠端 RTA？應改算什麼指標證明腎臟排氨正常？ :: A: 甲苯代謝產生大量未測定陰離子「馬尿酸鹽 (Hippurate-)」帶走尿鈉與尿鉀，使 UAG 呈現「假性正值」！改算尿滲透壓差 (UOG) 會發現 >150–400 mOsm/kg（估算尿 NH4+ = UOG/2 極高），證明腎臟排氨完全正常！
- Q: 【Acid-Base-三大RTA與代鹼】三大 RTA 中哪一型「最容易長磷酸鈣腎結石」、哪一型「唯一合併高血鉀」？心衰竭肺水腫病人狂打 Furosemide 引發代謝性鹼中毒 (`HCO3- 38`) 時應給哪顆利尿劑退鹼？ :: A: Type 1 遠端 RTA（尿 pH 永遠 >5.5＋極低尿檸檬酸＋高尿鈣，常見於修格蘭氏症）最易長磷酸鈣結石，治療給 Potassium Citrate；Type 4 RTA（糖尿病最多）唯一合併高血鉀！心衰水腫濃縮性代鹼嚴禁灌食鹽水，應給碳酸酐酶抑制劑 Acetazolamide (250–500 mg) 促排 NaHCO3！

---
**關聯筆記**：[[AKI_Approach]] ｜ [[Potassium_Tubulopathies_Mg_Phos]] ｜ [[Glomerulonephritis_RTA]] ｜ [[DKA_HHS]] ｜ [[ABG_AcidBase_Interpreter]] ｜ [[_Nephro_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
