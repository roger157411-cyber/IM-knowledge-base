---
type: disease
subspecialty: Endo
aliases:
  - Thyroid Storm
  - Myxedema Coma
  - Burch-Wartofsky
  - Thyroiditis
  - Amiodarone Thyroid
  - AIT
  - 甲狀腺風暴
  - 黏液水腫昏迷
  - 甲狀腺炎
tags:
  - board/high-yield
  - on-call
  - Endo
  - ICU
  - senior-im
guideline_version: "ATA Hyperthyroidism / Hypothyroidism Guidelines, JTA Thyroid Storm Guideline & ETA Amiodarone Thyroid (AIT) Guideline"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：MMI vs PTU（一般／懷孕三孕期）與甲狀腺風暴五步急救用藥五大維度比較表"
  - "表 5B：黏液水腫昏迷急救四步核心用藥五大維度比較表"
  - "表 6A：甲狀腺毒症病因（Graves / 毒性結節 / 亞急性甲狀腺炎 / 無痛產後 / Amiodarone AIT Type 1 vs 2）核醫攝取率與治療鑑別表"
  - "表 6B：甲狀腺風暴 vs 黏液水腫昏迷急症特徵與救命順序對照表"
---

# 甲狀腺亢進、風暴與黏液水腫昏迷全解析

> **一頁總綱**：甲狀腺風暴死亡率高達 `10–30%`，**必須靠臨床評分 (`Burch-Wartofsky ≥ 45 分`) 立刻搶救，絕不可等 Free T4 數字！** 給藥順序顛倒必致死（**先給 `PTU` 阻斷合成 → 等滿 `1 小時` 後再給無機碘 `Lugol's / SSKI` 阻斷釋放 → 退燒絕對禁用 `Aspirin`**）；黏液水腫昏迷死亡率達 `20–40%`，**給 `IV Levothyroxine` 前必先推 `IV Hydrocortisone 100 mg` 防引爆腎上腺危象，且嚴禁劇烈主動加熱致血管擴張休克**；服用 `Amiodarone` 致甲亢靠**彩色都卜勒血流**秒分 `AIT Type 1 (高量 MMI)` vs `Type 2 (Prednisone)`！

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 甲狀腺功能分級與兩大急症診斷門檻
1. **顯性 vs 亞臨床異常**：
   - **顯性甲亢 (`Overt Hyperthyroidism`)**：`TSH < 0.1–0.4 mIU/L`（常 `< 0.01`）＋ `Free T4` 及／或 `Total/Free T3` 升高（僅 T3 升高稱 **`T3 Toxicosis`**，常見於早期 Graves 或毒性腺瘤）。
   - **亞臨床甲亢 (`Subclinical`)**：`TSH < 0.4` 但 `Free T4 / T3` 正常 → 若 **`TSH < 0.1 mIU/L`** 且年齡 **`≥ 65 歲`**、停經後骨鬆或併心臟病／AF，強烈建議治療！
   - **顯性原發甲低 (`Overt Hypothyroidism`)**：`TSH > 4.5–10 mIU/L` ＋ `Free T4` 偏低（⚠️ **中樞性甲低 `TSH` 常「假性正常或偏低」，必看 `Free T4`！**）。
2. **甲狀腺風暴 (`Thyroid Storm`) — `Burch-Wartofsky Point Scale (BWPS)` 臨床評分（滿分 140）**：
   - **體溫**：`37.2–37.7°C` (5) → 每升 `~0.5°C` 加 5 分 → **`≥ 40.0°C` (30 分)**。
   - **中樞神經**：躁動 (10)、譫妄／精神病／極度嗜睡 (20)、**癲癇／昏迷 (30 分)**。
   - **腸胃／肝臟**：腹瀉／噁心／腹痛 (10)、**不明原因黃疸 (20 分)**。
   - **心血管**：心跳 `99–109` (5) → `≥ 140 bpm` (25)；心衰輕度水腫 (5) → 肺水腫 (15)；**心房顫動 `AF` (+10 分)**。
   - **誘因史**：明確誘因 **(+10 分)**。
   - **切點判讀**：**`≥ 45 分` ＝ 高度診斷甲狀腺風暴（立即 ICU 五步搶救！）**；`25–44 分` ＝ 風暴前兆 (`Impending storm`)；`< 25 分` ＝ 不太可能。*(⚠️ `Free T4 / T3` 數值高低**無法**區分單純甲亢與風暴！)*
3. **黏液水腫昏迷 (`Myxedema Coma`) — `Popoveniuc` 診斷評分（`≥ 60 分` 高度診斷、`25–59` 高危）**：
   - **核心四聯徵**：嚴重甲低（高 `TSH`、極低 `Free T4`）＋ **意識改變／木僵昏迷** ＋ **低體溫 (`< 35.0°C`)** ＋ **高碳酸血症低通氣 (`PaCO2 > 45–50 mmHg`)** ＋ 低血鈉 (`SIADH` / 稀釋性) / 緩脈 / 低血糖 / 心包積液。
4. ⚠️ **甲狀腺檢驗假陽／假陰干擾因子（必背！）**：
   - **`Biotin`（維生素 B7 保健品，每日 `≥ 5–10 mg`）**：干擾 Streptavidin-Biotin 免疫分析，**製造「假性 Graves 病」（假低 `TSH` ＋ 假高 `Free T4/T3` ＋ 假陽性 `TRAb`！）** → 停 `Biotin` 至少 **`48 小時`** 再重驗！
   - **非甲狀腺疾病症候群 (`NTIS / Euthyroid Sick Syndrome`)**：重症住院病人周邊去碘酶受抑 → **`Free T3 ↓`、`rT3 ↑`、隨後 `TSH ↓` 與 `Free T4 ↓`**；除非高度懷疑黏液水腫昏迷或風暴，**切忌對無特異病史的重症 ICU 病人亂抽甲狀腺功能並亂開 `LT4`！**
   - **妊娠與雌激素**：高雌激素拉高 `TBG` 使 `Total T4/T3` 假高（必看 `Free T4`）；第 1 孕期高 `β-hCG` 交叉刺激 TSH 受體致生理性低 TSH（`妊娠暫時性甲亢`）。

---

## §2. 病因、誘因與病生理分型

1. **甲狀腺風暴常見急性誘因**：**擅停抗甲狀腺藥 (`ATD`)**、**急性感染（最常見！）**、急診手術／創傷、生產、DKA、急性心梗／中風、**含碘顯影劑或 `Amiodarone` 暴露 (`Jod-Basedow` 效應)**、近期放射性碘 (`RAI`) 治療後破壞釋放。
2. **甲狀腺毒症兩大病生理分型（決定能否開 `MMI / PTU`！）**：
   - **真正合成過多（高 `RAIU` 核醫攝取率 — `ATD` 有效！）**：`Graves' disease`（`TRAb` 刺激 TSHR，佔 `60–80%`）、毒性多結節性甲狀腺腫 (`TMNG`)、毒性單一腺瘤 (`Plummer's`)、`AIT Type 1`、滋養層腫瘤 (`β-hCG`)、垂體 `TSH` 瘤。
   - **濾泡破壞釋放舊荷爾蒙或外源攝入（極低 `RAIU < 5%` — 🚨 `MMI / PTU` 完全無效！）**：亞急性肉芽腫甲狀腺炎 (`de Quervain`)、無痛／產後甲狀腺炎、`AIT Type 2`、偷吃甲狀腺素 (`Factitious` — **`Thyroglobulin` 被壓到測不到！**)、卵巢畸胎瘤 (`Struma ovarii`)。
3. **黏液水腫昏迷常見誘因**：冬季受寒、**未發燒之隱匿性感染（肺炎／UTI）**、中風／心衰／GI 出血、**鎮靜安眠藥／鴉片類／麻醉藥**（代謝極慢易致呼吸抑制）、停吃 `LT4`、`Amiodarone` 或 `Lithium`。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估與急症觸發（0–15 min）
1. **疑甲狀腺風暴**：立刻計算 **`BWPS` 分數**；量核心體溫、心電監測抓快 AF／高輸出心衰、評估意識躁動／譫妄與黃疸、觸診甲狀腺腫與雜音 (`Bruit`)、查 Graves 突眼／脛前黏液水腫 → **`BWPS ≥ 45` 立刻啟動 ICU 五步急救，不等 `Free T4`！**
2. **疑黏液水腫昏迷**：測核心低體溫（普通耳溫槍常漏讀 `< 35°C`！）、即測 **ABG（查 `CO2` 滯留低通氣呼吸衰竭！）**、床邊血糖、12-lead ECG（緩脈、低電壓、長 `QTc`、`Osborn J wave`）、POCUS 排大量心包積液 → 高度懷疑**即抽 `TSH / Free T4 / Random Cortisol / ACTH` 後直接給 `IV Hydrocortisone` ＋ `IV LT4`！**

### Step 2｜核心實驗室與一線影像（15 min – 24 h）
1. **甲狀腺功能與安全基線**：`TSH`、`Free T4`、`Total/Free T3`；**開立 `MMI / PTU` 前必抽基準 `CBC/DC (ANC)` 與 `LFT (AST/ALT/Bili)`**（作為追蹤無顆粒白血球症與肝毒基準！）。
2. **病因定型抽血**：懷疑 Graves 驗 **`TRAb` (`TSI`)**（敏感特異度 `> 95%`）；甲狀腺劇痛抽 **`ESR` (`> 50 mm/h`) ＋ `CRP`**；懷疑偷吃甲狀腺素抽 **`Serum Thyroglobulin`**（唯一低到測不到者！）。
3. **一線影像**：**甲狀腺彩色都卜勒超音波 (`Color Doppler US`)** — 孕婦、哺乳、或剛打含碘顯影劑不能照核醫時的最佳工具（`Graves` 見「甲狀腺地獄火 `Thyroid Inferno`」瀰漫狂流；`AIT Type 1` 血流 `↑↑` vs `AIT Type 2` 幾乎無血流 `↓↓`！）。

### Step 3｜進階核醫與專科定型（> 24 h — 🚨 嚴守順序紅線！）
1. **核醫放射性碘攝取率 (`RAIU` + `99mTc` Scan)**：當臨床無 Graves 突眼且 `TRAb` 陰性或不明時執行（**孕婦與哺乳絕對禁忌！**）：瀰漫高攝取 ＝ `Graves`；多發／單一熱點 ＝ `TMNG / 毒性腺瘤`；極低 `< 5%` ＝ 甲狀腺炎／外源攝入。
2. **🚨 `Graves 突眼 (TED)` 與 `RAI` 禁忌紅線**：中重度活動性突眼（或重度吸菸者）**禁用 `RAI` 放射碘**（會讓 `TRAb` 飆升惡化突眼失明！若輕度突眼必做 RAI 須並給短期類固醇保護）；**中重度活動性突眼**現代標靶新藥為抗 IGF-1R 單株抗體 **`Teprotumumab`**。
3. **甲亢併發無痛低血鉀癱瘓 (`TPP`)**：東亞年輕男性高碳水大餐／運動後突發下肢軟癱＋極低血鉀 (`K+ 1.5–2.5`) → 屬**胞內鉀轉移**非真缺鉀，**小量補鉀 (`≤ 10 mEq/h`, 總量常 `< 60–90 mEq`) 防致命反彈高血鉀，並立即給 `Propranolol` 逆轉 `Na/K-ATPase` 過度活化！**

---

## §4. 風險分層與處置決策樹

### 4.1 甲狀腺風暴 (`BWPS ≥ 45`) 五步絕對給藥時鐘（ICU 必收！）
> [!on-call] 甲狀腺風暴五步黃金順序（反了會害死病人！）
> - **Step 1（0 min）｜阻斷周邊交感與 `T4→T3`**：首選 **`Propranolol 60–80 mg PO q4–6h`**（或 `IV 0.5–1 mg` 緩推）；若合併**心因性休克、嚴重 HFrEF 或氣喘** → 改超短效可調 **`IV Esmolol 50–100 mcg/kg/min`**！
> - **Step 2（0–15 min）｜阻斷新荷爾蒙合成**：首選 **`PTU Loading 500–1,000 mg PO/NG → 250 mg q4h`**（同時額外抑制周邊 `T4→T3`！；若嚴重肝病改 `MMI 20 mg q4–6h`，無口服途徑可配直腸灌腸）。
> - **Step 3（🚨 必等 Step 2 滿 `≥ 1 小時` 後！）｜阻斷已合成荷爾蒙釋放 (`Wolff-Chaikoff`)**：**`SSKI 5 滴 (250 mg) q6h`** 或 **`Lugol's solution 10 滴 q8h`**。*（先給碘會變成合成原料引爆 `Jod-Basedow` 大惡化！）*
> - **Step 4（0–30 min）｜抑 `T4→T3` ＋ 護腎上腺**：**`IV Hydrocortisone 100 mg q8h`**（`300 mg loading → 100 mg q8h`）。
> - **Step 5（同步支持與清除）**：降溫用 **`Acetaminophen` ＋ 冰毯（🚨 絕對禁用 `Aspirin / Salicylate` — 會把 T4 從 TBG 擠出來致 Free T4 暴衝！）**；加 **`Cholestyramine 4 g q6h`** 阻腸肝循環；24–48h 頑固無效啟動**血漿置換 (`Therapeutic Plasma Exchange, TPE`)** 或急切甲狀腺！

### 4.2 黏液水腫昏迷四步急救順序（ICU 必收！）
1. **Step 1｜氣道通氣與被動回溫**：低門檻插管處理 `CO2` 滯留；**僅用毛毯被動回溫**（🚨 **絕對禁止電毯劇烈主動加熱**，防周邊血管突然擴張致休克崩盤！）。
2. **Step 2（🚨 必在 `LT4` 之前！）｜壓力劑量類固醇**：抽完 Random Cortisol 立即給 **`IV Hydrocortisone 100 mg q8h`**（防單補 T4 加速皮質醇清除引爆腎上腺危象！）。
3. **Step 3｜靜脈甲狀腺素回補**：**`IV Levothyroxine (T4) Loading 200–400 mcg`**（高齡／冠心病／心律不整從低端 **`200 mcg`** 起！）→ 續 **`50–100 mcg IV QD`**（若無 IV 劑型，NG 口服劑量為 IV 的 `~1.3×`）；極重症可審慎併用小量 **`IV Liothyronine (T3) 5–20 mcg → 2.5–10 mcg q8h`**（嚴防 MI / VT）。
4. **Step 4｜找隱匿誘因與溫和校鈉**：低門檻經驗性廣效抗生素（黏液水腫感染常不發燒！）；低血鈉溫和限水／小量 `3% NaCl`（`≤ 6–8 mEq/L/24h` 防 ODS）。

<figure class="diagram-card">
<svg viewBox="0 0 900 245" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="甲狀腺風暴五步絕對給藥順序與黏液水腫昏迷及Amiodarone甲狀腺毒症AIT對照圖解">
  <rect x="0" y="0" width="900" height="245" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 甲狀腺雙急症給藥時鐘（甲狀腺風暴 PTU→隔1h碘液 vs 黏液水腫昏迷）＆ Amiodarone AIT 圖解</text>
  <g transform="translate(16,38)">
    <rect width="450" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--error, #dc2626)">① 甲狀腺風暴 (BWPS ≥45) 絕對給藥順序（反了必惡化！）</text>
    <text x="12" y="43" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">Step 1：Propranolol 60–80mg q4–6h（控交感＋抑 T4→T3；休克改超短效 Esmolol!）</text>
    <text x="12" y="64" font-size="10" font-weight="800" fill="var(--foreground, #0f172a)">Step 2：PTU Loading 500–1000mg ➔ 250mg q4h（阻斷新合成＋抑 T4→T3！）</text>
    <rect x="12" y="74" width="426" height="44" rx="5" fill="var(--error, #dc2626)" fill-opacity="0.12"/>
    <text x="18" y="92" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">🚨 Step 3：吃完 PTU「滿 1 小時後」才能給 Lugol's 碘液 / SSKI 擋釋放！</text>
    <text x="18" y="109" font-size="9.5" fill="var(--foreground, #0f172a)">（若先給碘會變成合成原料引爆 Jod-Basedow 風暴！）</text>
    <text x="12" y="138" font-size="10" font-weight="700" fill="var(--success, #16a34a)">Step 4：IV Hydrocortisone 100mg q8h（抑 T4→T3 ＋ 防相對腎上腺不全）</text>
    <text x="12" y="158" font-size="10" font-weight="800" fill="var(--error, #dc2626)">Step 5：退燒絕對禁用 Aspirin（會把 T4 從結合蛋白擠出來使游離 T4 暴衝！）</text>
    <text x="12" y="178" font-size="9.5" fill="var(--muted-foreground, #64748b)">*ATD (PTU/Methimazole) 服藥中若喉嚨痛發燒：立刻停藥驗 WBC 抓無顆粒白血球症！</text>
  </g>
  <g transform="translate(480,38)">
    <rect width="404" height="192" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="1.8"/>
    <text x="12" y="20" font-size="12" font-weight="800" fill="var(--primary, #2563eb)">② 黏液水腫昏迷順序 ＆ Amiodarone AIT 一眼分型</text>
    <rect x="12" y="30" width="380" height="62" rx="5" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.5"/>
    <text x="18" y="48" font-size="10.5" font-weight="800" fill="var(--error, #dc2626)">❄️ 黏液水腫昏迷（低體溫＋CO2 滯留＋低鈉緩脈）：</text>
    <text x="18" y="66" font-size="9.5" font-weight="700" fill="var(--foreground, #0f172a)">必「先打 IV Hydrocortisone 100mg q8h」，再給 IV Levothyroxine！</text>
    <text x="18" y="82" font-size="9.5" fill="var(--muted-foreground, #64748b)">（被動毛毯回溫，禁電毯劇烈主動加熱致血管擴張休克！）</text>
    <line x1="12" y1="102" x2="392" y2="102" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="122" font-size="10.5" font-weight="800" fill="var(--primary, #2563eb)">⚡ Amiodarone 甲狀腺毒症（看彩色都卜勒超音波血流！）：</text>
    <text x="14" y="143" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">• AIT Type 1（潛在結節/Graves ＋ 血流↑↑）＝ 碘合成過多 ➔ 高量 Methimazole</text>
    <text x="14" y="163" font-size="10" font-weight="700" fill="var(--success, #16a34a)">• AIT Type 2（正常腺體 ＋ 無血流↓↓）＝ 藥物毒殺濾泡炎 ➔ Prednisone！</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表

### 表 5A｜`MMI` vs `PTU`（一般／懷孕三孕期）與甲狀腺風暴五步急救用藥五大維度比較表
| 藥物與精確劑量 | 使用時機與最適表型<br>（When to Start） | 核心優勢與實證終點<br>（Pros & Evidence） | 缺點、副作用與監測<br>（Cons & Monitoring） | 絕對／相對禁忌與孕期／肝／腎紅線<br>（Contraindications & Cut-offs） |
| :--- | :--- | :--- | :--- | :--- |
| **`Methimazole (MMI)`**<br>• 一般：`10–30 mg QD`<br>• 風暴替代：`20 mg q4–6h`<br>• `AIT Type 1`：`40–60 mg/d` | • **幾乎所有非懷孕第一孕期 Graves 病首選一線**（含**懷孕第 2、3 孕期**轉回 MMI！）<br>• `AIT Type 1` 主力 | • 每日僅 `1 次` 順從性佳、達標快<br>• **嚴重肝毒性顯著低於 PTU**（多為膽汁鬱積型，可逆） | • **無顆粒白血球症 (`ANC < 500`, `0.2–0.5%`)**：發燒喉痛立刻停藥驗 CBC！<br>• 膽汁鬱積黃疸、皮疹關節痛、胰臟炎<br>• **致畸胎：`Aplasia cutis`（頭皮缺損）／食道後鼻孔閉鎖** | • 🚨 **懷孕第 1 孕期 (`≤ 16 週`) 絕對避用（改 PTU！）**<br>• 曾因任一 ATD 發生無顆粒白血球症 → **兩藥均終身禁用（交叉反應！）**<br>• 腎衰免調量 |
| **`Propylthiouracil (PTU)`**<br>• 風暴：`500–1,000 mg LD → 250 mg q4h`<br>• 孕 1st Tri：`50–150 mg TID` | • **僅三大適應症**：① **甲狀腺風暴首選**；② **懷孕第 1 孕期 (`≤ 16 週`)**；③ MMI 輕微過敏且拒手術/RAI 者 | • **同時阻斷甲狀腺過氧化酶 (`TPO`) ＋ 抑制周邊 `5'-deiodinase` (`T4 → T3` 轉換)**，風暴降 T3 更快！<br>• 孕第 1 孕期致畸風險顯著低於 MMI | • 🚨 **FDA 黑框警語：暴發性肝細胞壞死致肝衰竭／換肝！**（風暴穩定後必速轉回 MMI！）<br>• **ANCA 相關血管炎**、無顆粒白血球症 (`0.2–0.5%`)<br>• 須 TID–q4h 服藥順從性差 | • 🚨 **兒童與一般門診非孕成人不作一線；既有嚴重肝細胞損傷禁用！**<br>• 懷孕滿 `16 週`（進第 2 孕期）即轉回 `MMI` 保母體肝臟！<br>• 腎衰免調量 |
| **`Propranolol` vs `Esmolol`**<br>• `Propranolol 60–80 mg PO q4–6h`（或 `IV 0.5–1 mg`）<br>• `Esmolol 50–100 mcg/kg/min IV` | • **甲狀腺風暴 Step 1（第 0 分鐘）**與甲狀腺炎症狀控制<br>• **休克／重度 HFrEF／氣喘改 `Esmolol`** | • 立即阻斷腎上腺素風暴降心跳震顫<br>• 高劑量 `Propranolol (> 160 mg/d)` **額外抑周邊 `T4→T3`**；`Esmolol` 半衰期僅 `9 min` 可秒關！ | • 誘發低心輸出休克（尤甲亢心肌病變 `Thyrotoxic cardiomyopathy`）、支氣管痙攣、遮蔽低血糖 | • 🚨 **嚴重失代償低輸出心因休克禁給長效非選擇性 `Propranolol`**（改短效 `Esmolol` 滴定或 `IV Diltiazem` 控率）；嚴重氣喘禁非選擇性 BB |
| **無機碘 (`SSKI` / `Lugol's`)**<br>`SSKI 5 滴 q6h` 或 `Lugol's 10 滴 q8h` | • **甲狀腺風暴 Step 3**：🚨 **必在給完 `PTU / MMI` 滿 `≥ 1 小時` 後始可給！**<br>• Graves 術前 10 天減血管血流 | • **`Wolff-Chaikoff` 效應**：數小時內瞬間鎖死甲狀腺釋放既存荷爾蒙（起效比 ATD 快數天！） | • 金屬味、唾液腺炎；連用 `> 10–14 天` 會產生 **Wolff-Chaikoff 逃逸 (`Escape`)** 致反彈亢進 | • 🚨 **絕不可在 `ATD` 之前或未滿 `1 小時` 給予**（反成原料引爆 `Jod-Basedow` 風暴！）<br>• 計畫短期內做 `RAI` 者禁用 |
| **`IV Hydrocortisone`**<br>`300 mg LD → 100 mg IV q8h` *(或 `Dexamethasone 2 mg q6h`)* | • **甲狀腺風暴 Step 4**（所有風暴一律給！）<br>• 黏液水腫昏迷給 `LT4` 前必給 | • 強力抑制周邊 **`T4→T3`** 轉換、降低休克死亡率（日本 JTA 指引支持）、並覆蓋潛在相對腎上腺不全 | • 高血糖、高鈉水腫、GI 出血、感染遮蔽；風暴穩定後逐步減停 | • 無絕對急救禁忌；合併嚴重糖尿病需配胰島素控糖 |
| **`Cholestyramine`**<br>`4 g PO q6h` | • 輔助甲狀腺風暴（尤頑固或肝毒無法用高量 ATD 者） | • 腸道結合甲狀腺素**阻斷腸肝循環**，加速血中 T4/T3 廓清 | • 便祕腹脹；**會吸附其他口服藥**（`PTU/Propranolol` 必錯開 `1–4 小時`！） | • 完全膽道阻塞禁用；腎衰免調量 |

### 表 5B｜黏液水腫昏迷急救四步核心用藥五大維度比較表
| 藥物與精確劑量 | 使用時機與最適表型 | 核心優勢與實證 | 缺點、副作用與監測 | 絕對禁忌與特殊族群紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **1. `IV Hydrocortisone`**<br>`100 mg IV q8h` | • **給 `LT4` 之前第一步必推！**（先抽一管 `Cortisol + ACTH` 後立刻打，不等結果！） | • 覆蓋並存之原發（Schmidt 多腺體症候群）或中樞（垂體低下）腎上腺不全，免引爆致死腎上腺危象 | • 高血糖、低血鉀、感染遮蔽；若後續證實腎上腺軸正常即停藥 | • 急救無禁忌 |
| **2. `IV Levothyroxine (T4)`**<br>Loading **`200–400 mcg IV`** → **`50–100 mcg IV QD`** | • 推完類固醇後立即給予；**所有黏液水腫昏迷一線荷爾蒙主力** | • 體內穩健轉換為 T3，血中濃度平穩、**心肌缺血與致命心律不整風險遠低於單給大劑量 T3** | • 過高劑量誘發急性 MI、AF / VT；每 `24–48 h` 追 `Free T4`（TSH 降極慢免追！） | • 🚨 **高齡 `> 65 歲`、冠心病、心律不整、低體重必從低端 `200 mcg` 起！**（若只有口服劑型，NG 劑量乘 `1.3×`） |
| **3. `IV Liothyronine (T3)`**<br>Loading `5–20 mcg IV` → `2.5–10 mcg q8h` | • 僅限**極重度昏迷、深低體溫、休克**且非高齡冠心病者，作為 T4 之短期輔助 | • 繞過重症時受抑之 `T4→T3` 轉換，數小時即快速提升組織代謝與意識 | • 🚨 **血中濃度劇烈波動，顯著增加急性心肌梗塞與致命心律不整死亡率！** | • 🚨 **冠心病、心衰、心律不整、高齡者避用或極低量 (`2.5 mcg q8h`)**；勿單獨高劑量使用 |
| **4. 經驗性抗生素 ＋ 溫和補鈉** | • 幾乎所有黏液水腫昏迷常規覆蓋感染；重度低鈉 (`< 120` 伴抽搐) 小量 `3% NaCl` | • 嚴重甲低遮蔽發燒與白血球反應，經驗性抗生素顯著降低敗血症死亡 | • 低鈉校正切忌 **`> 6–8 mEq/L / 24 h`**（防滲透性脫髓鞘 `ODS`）；液體過量易致心包／肺水腫 | • 依 `CrCl` 調抗生素劑量；🚨 **禁電毯劇烈主動加熱** |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜甲狀腺毒症病因核醫攝取率 (`RAIU`)、彩色都卜勒與治療鑑別表
| 病因分類 | 臨床徵象與發炎指標 | 核醫 `RAIU` 攝取率 | 彩色都卜勒血流 | 核心機轉與一線治療 |
| :--- | :--- | :---: | :---: | :--- |
| **`Graves' Disease`** | 無痛、瀰漫腫大±雜音、突眼、脛前黏液水腫、**`TRAb (+)`** | **`↑↑` 瀰漫高攝取** | **`↑↑↑` 瀰漫狂流 (`Inferno`)** | 自體抗體刺激合成過多 → **`MMI`**（孕 1st Tri 用 `PTU`）、`RAI`（重度突眼禁用！）或手術 |
| **毒性結節 (`TMNG` / 腺瘤)** | 老年為主、頸部結節壓迫、無突眼、`TRAb (−)` | **正常或 `↑`（單/多發熱結節）** | 結節內血流增 | 自主分泌結節（ATD 無法根治！）→ **`RAI` 放射碘** 或 **手術切除** |
| **亞急性甲狀腺炎 (`de Quervain`)** | 病毒感染後**甲狀腺劇痛放射耳部**、發燒、**`ESR > 50`** | **`↓↓` 極低 (`< 5%`)** | **`↓` 血流減少** | 破壞濾泡釋放舊荷爾蒙（`ATD` 無效！）→ **`NSAIDs`（重度劇痛給 `Prednisone 40 mg`）＋ `β-blocker`**（三階段：亢進→低下→恢復） |
| **無痛／產後甲狀腺炎** | **完全無痛**、產後 1 年內高發、**`Anti-TPO (+)`**、`ESR` 正常 | **`↓↓` 極低 (`< 5%`)** | **`↓` 血流減少** | 自體免疫破壞釋放（`ATD` 無效！）→ **僅給 `β-blocker` 控心跳**，後續追蹤防永久甲低 |
| **`AIT Type 1` (`Amiodarone`)** | **原有潛在結節或 Graves'**、服藥早期發生 | 正常或偏高 *(受碘干擾常不準!)* | **`↑↑` 血流明顯增加** | 含碘量極高 (`37%`) 致合成過多 (`Jod-Basedow`) → **高劑量 `MMI 40–60 mg/d`** (± `Potassium perchlorate`) |
| **`AIT Type 2` (`Amiodarone`)** | **原本健康正常甲狀腺**、服藥數月至數年後發生 | **`↓↓` 極低 (`< 1%`)** | **`↓↓` 無血流（決定性！）** | 藥物直接毒殺破壞濾泡 → **`Prednisone 30–40 mg/d` 慢減 `2–3 月`**（臨床難分混合型常先雙藥齊下！） |
| **外源偷吃甲狀腺素 (`Factitious`)** | 無甲狀腺腫大、**`Serum Thyroglobulin` 極低測不到！** | **`↓↓` 極低 (`< 5%`)** | 正常或降 | 外源攝入壓抑內源 → 停藥＋`β-blocker`＋心理評估 |

### 表 6B｜甲狀腺風暴 vs 黏液水腫昏迷急症速判對照表
| 對照項目 | **甲狀腺風暴 (`Thyroid Storm`)** | **黏液水腫昏迷 (`Myxedema Coma`)** |
| :--- | :--- | :--- |
| **體溫 ／ 呼吸** | **高燒 (`> 38.5–40°C`)**、呼吸急促 | **低體溫 (`< 35.0°C`)**、**低通氣 `CO2` 滯留 (`PaCO2 ↑↑`)** |
| **心血管 ／ ECG** | **極速心跳 (`≥ 140`)、快 `AF`、高輸出心衰** | **緩脈、低血壓、低電壓、長 `QTc`、心包積液** |
| **中樞 ／ 代謝** | 躁動、譫妄、癲癇、昏迷、**黃疸**、高鈣 | 嗜睡、木僵、昏迷、**低血鈉 (`SIADH`)、低血糖** |
| **救命順序鐵律** | **`β-blocker` → `PTU` → (等 `1 h`!) → `Lugol's 碘` ＋ `Hydrocortisone`** | **氣道／被動回溫 → 先 `IV Hydrocortisone` → 再 `IV LT4`** |
| **絕對致命禁忌** | 🚨 **先給碘液、用 `Aspirin` 退燒** | 🚨 **未給類固醇先補 `LT4`、劇烈電毯主動加熱** |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：甲狀腺風暴急診一來為了「趕快壓低甲狀腺素」，同時開立 `PTU` 與 `Lugol's 碘液` 讓護理師一起灌下去。**
   - `✅ 正解`：**`Lugol's / SSKI` 絕對必須在 `PTU / MMI` 給藥「滿 `1 小時` 之後」才能給！** 若在合成通道尚未被阻斷前先給高濃度碘，甲狀腺會把碘當原料狂造更多新荷爾蒙（`Jod-Basedow` 效應），讓風暴瞬間失控致死！
2. **`🚨 陷阱`：甲狀腺風暴高燒 `40.2°C`，急診開立 `Aspirin` 或含水楊酸針劑退燒。**
   - `✅ 正解`：**`Aspirin / Salicylate` 絕對禁用！** 它會強效競爭搶走血漿結合蛋白 (`TBG / TTR`) 上的結合位，把大量結合型 T4 擠成具活性的 **`Free T4`** 使風暴雪上加霜！退燒必選 **`Acetaminophen` ＋ 物理降溫**。
3. **`🚨 陷阱`：黏液水腫昏迷病人體溫 `33.2°C`、`TSH 110`、`Free T4 0.1`，急診立刻推 `IV Levothyroxine 400 mcg` 並拉電熱毯強力加溫。**
   - `✅ 正解`：**連踩兩條死線！** ① 給 `LT4` 前**必先推 `IV Hydrocortisone 100 mg`**（單補 T4 加速皮質醇清除必引爆腎上腺危象休克！）；② **嚴禁電毯劇烈主動加熱**，否則原本代償收縮的周邊血管突然擴張引發致命休克，只能用毛毯溫和被動回溫！
4. **`🚨 陷阱`：吃 `Methimazole` 第 3 週的 Graves 病人主訴發燒 `38.8°C` 與喉嚨痛，門診誤當普通感冒開退燒藥讓他繼續吃 `MMI`。**
   - `✅ 正解`：ATD 誘發之**無顆粒白血球症 (`Agranulocytosis, ANC < 500`)** 多發於用藥前 `3 個月` 內！凡服 `MMI / PTU` 出現發燒喉痛，**必須當天立刻停藥並急驗 `CBC/DC`**；一旦確診 `ANC < 500`，**終身禁用 `MMI` 與 `PTU` 兩藥**並給廣效抗生素 ± `G-CSF`！
5. **`🚨 陷阱`：亞急性甲狀腺炎（頸劇痛、`ESR 82`、`RAIU 1%`）或 `AIT Type 2`（超音波無血流）見 `Free T4 4.2` 就開立 `Methimazole 30 mg`。**
   - `✅ 正解`：這兩者皆為「**濾泡破壞釋出庫存荷爾蒙**」而非合成過多，**抗甲狀腺藥完全無效且徒增肝毒／白血球低下風險！** 亞急性給 `NSAIDs / Prednisone + BB`、`AIT Type 2` 給 **`Prednisone 30–40 mg/d`**。
6. **`🚨 陷阱`：病人吃高劑量養髮保健品 `Biotin 10 mg/d`，抽血見 `TSH < 0.01`、`Free T4 3.8`、`TRAb 陽性` 但全無心悸手抖症狀，被誤診 Graves 病開吃 `MMI`。**
   - `✅ 正解`：**`Biotin` 干擾鏈黴親和素免疫分析會造出完美「假性 Graves 檢驗組」**！凡檢驗與臨床完全不符時必問保健品史，**停 `Biotin ≥ 48 小時` 重驗**即真相大白！
7. **`🚨 陷阱`：懷孕 8 週（第 1 孕期）Graves 孕婦繼續吃 `Methimazole`，或撐到懷孕 20 週（第 2 孕期）仍一直吃高量 `PTU`。**
   - `✅ 正解`：**孕期三孕期轉換鐵律**：**第 1 孕期 (`≤ 16 週`) 換用 `PTU`**（避 `MMI` 致畸胎 `Aplasia cutis`），**滿 `16 週` 進入第 2–3 孕期立刻轉回 `MMI`**（避 `PTU` 母體暴發性肝衰竭）！

---

## §8. 關鍵實證試驗速查表

| 試驗／研究（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`Akamizu / JTA Nationwide Survey`** (2012 & 2016, *Thyroid*) | 356 例日本全國確診甲狀腺風暴 | 多重預後分析（CNS、休克、類固醇、處置） | 整體死亡率 **`10.7%`**；休克、DIC、多器官衰竭為獨立死因；早用類固醇與多模式處置顯著改善存活 | 確立 **`JTA` 診斷標準**與早期積極多模式（含類固醇/TPE）ICU 照護 |
| **`Andersen` Danish Pregnancy Cohort** (2013, *JCEM* / 2019 *Thyroid*) | `> 817,000` 例丹麥活產孕婦 | 第 1 孕期暴露 `MMI` vs `PTU` vs 未暴露 | `MMI` 畸形率 **`9.1%`**（頭皮缺損/閉鎖）顯著高於未暴露 (`5.7%`)；`PTU` 畸形較輕微但肝毒高 | 確立 **孕第 1 孕期選 `PTU` → 第 2 孕期轉回 `MMI`** 全球指引 |
| **`OPTIC` (`Teprotumumab`)** (2020, *NEJM*) | 83 例活動性中重度 Graves 突眼 (`TED`) | 抗 IGF-1R `Teprotumumab` vs 安慰劑 | 第 24 週眼球突出回縮 `≥ 2 mm`：**`83% vs 10%`** (`p < 0.001`)、複視改善 `68% vs 29%` | 開創中重度活動性甲狀腺眼病變標靶內科逆轉新紀元 |
| **`Bogazzi` AIT Type 1 vs 2 Studies** (2003–2018, *JCEM / ETA*) | Amiodarone 誘發甲狀腺毒症 (`AIT`) 患者 | 彩色都卜勒分型＋`MMI` vs `Prednisone` | Type 2 單用 `Prednisone` 達標遠快於過氯酸鹽／MMI；心衰 LVEF `< 30%` 延誤控毒死亡率破 **`30–50%`** | 確立 **彩色都卜勒分型 AIT**，重症或難分型**不延誤先雙藥合併**並早評急切甲狀腺 |
| **`Popoveniuc` Myxedema Score** (2014, *Endocr Pract*) | 21 例黏液水腫昏迷 vs 非昏迷重症 | 建立量化臨床評分模型（體溫/CNS/GI/CV/代謝） | **`≥ 60 分`** 診斷敏感度 **`100%`**、特異度 **`85.7%`** | 提供臨床量化啟動黏液水腫昏迷 ICU 搶救之工具 |
| **`Rodriguez` Myxedema IV T4 RCT** (2004, *Thyroid*) | 11 例嚴重黏液水腫昏迷 | 高劑量 `IV T4 500 mcg LD` vs 低劑量 `100 mcg` | 死亡率 `16.7% vs 60%`（提示足夠 Loading 重要，但高齡冠心病需防缺血折衷 `200–400 mcg`） | 支持現代指引 **`IV LT4 200–400 mcg` Loading（高齡冠心取低端）** |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Endo】甲狀腺風暴為何必須先給 PTU 等 1 小時後再給 Lugol's 碘液？退燒為何絕對禁用 Aspirin？ :: A: 先用 PTU 阻斷合成，1 小時後再給碘液才發揮 Wolff-Chaikoff 阻斷釋放（先給碘會反成原料引發 Jod-Basedow 惡化風暴！）。Aspirin 會與 T4 競爭結合 TBG，使游離 Free T4 瞬間暴升！
- Q: 【Endo】黏液水腫昏迷 (Myxedema coma) 給予 IV Levothyroxine 前，必須先給哪一種荷爾蒙？為何不可劇烈主動回溫？ :: A: 必先給 IV Hydrocortisone (100 mg q8h) 預防誘發致命腎上腺危象！不可劇烈主動回溫是避免周邊血管快速擴張導致休克崩盤。
- Q: 【Endo】服用 Amiodarone 發生甲狀腺亢進 (AIT)，如何利用甲狀腺彩色都卜勒超音波區分 Type 1 與 Type 2？治療藥物有何完全不同？ :: A: Type 1 (碘誘發合成過多) 都卜勒見「血流增加」→ 給高劑量 Methimazole；Type 2 (藥物破壞性甲狀腺炎) 見「血流減少/缺如」→ 給 Prednisone！

---
**關聯筆記**：[[Adrenal_Disorders]] ｜ [[Pituitary_Disorders]] ｜ [[Atrial_Fibrillation]] ｜ [[Hypernatremia_DI]] ｜ [[_Endo_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
