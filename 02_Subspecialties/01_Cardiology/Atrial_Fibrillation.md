---
type: disease
subspecialty: CV
aliases:
  - 心房顫動
  - Afib
  - AF
  - NOAC
  - DOAC
  - PAUSE Protocol
  - AUGUSTUS
  - AF-CARE
  - OPTION Trial
  - Pulsed Field Ablation
tags:
  - board/high-yield
  - on-call
  - CV
  - CCU
  - senior-im
  - gold-standard
guideline_version: "ACC/AHA 2023, ESC 2024 (AF-CARE & CHA2DS2-VA) & 2024 Trials (OPTION, ARTESIA, ANNEXA-I, EPIC-CAD, ADVENT)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：四大 NOAC 精準減量條件、優缺點、禁忌與 PAUSE 圍術期停藥比較表"
  - "表 5B：依心臟結構狀態之抗心律不整藥 (AAD) 選藥與絕對禁忌表"
  - "表 5C：急性 AF w/ RVR 靜脈控率藥與抗凝逆轉劑比較表"
  - "表 6A：AF 合併 ACS / PCI 降階時序 ＆ 四大特殊 AF 情境處置對照表"
---

# 心房顫動全解析 (Atrial Fibrillation: AF-CARE / AAD / NOAC / PFA / LAAO)

> **一頁總綱**：**ESC 2024** 改採去性別之 **`CHA2DS2-VA`**（`≥ 2` 分 Class I 抗凝、`1` 分 Class IIa）與 **`AF-CARE`** 框架；**`EAST-AFNET 4`** 確立新診斷 `≤ 1 年` 早期節律控制降死亡/中風（`HR 0.79`），**`PVI` / 脈衝場電燒 (`PFA`, `ADVENT`)** 升格一線；**電擊整流轉竇律後全員必續抗凝 `≥ 4 週`（防 Atrial stunning）**；**`AUGUSTUS` / `EPIC-CAD`** 確立 AF+PCI 三聯 `≤ 1 週` → 雙聯至 `6–12 月` → 單用 DOAC；**`HCM` / `ATTR-CM` 併 AF 即使 `0` 分也必終身抗凝**！

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 確診標準與分型／分期
- **ECG 診斷切點**：12-lead ECG（或單導程條帶 **`≥ 30 秒`**）見**完全不規則 R–R 間距 (`Irregularly irregular`)**、**無明確 P 波**、伴不規則 `f` 波（`350–600/min`）。
  - ⚠️ **常見偽陽性／混淆陷阱**：多灶性心房頻脈（`MAT`：見 `≥ 3` 種不同形態 P 波，常見 COPD）、規則不整之 `2:1–4:1` 心房撲動（鋸齒 F 波 `~300/min`）、極快 `AF + WPW` 易誤認多形性 VT。
- **時間分型**：`Paroxysmal`（`≤ 7 天` 自停或介入終止）｜ `Persistent`（`> 7 天`）｜ `Long-standing persistent`（`> 12 個月` 仍擬節律控制）｜ `Permanent`（醫病共決放棄節律控制，專注控率＋抗凝）。
- **ACC/AHA 2023 四階段**：Stage 1 (At risk) → Stage 2 (Pre-AF：LA 擴大、頻繁 PAC/短陣 AT) → Stage 3 (Clinical AF：3A 陣發 / 3B 持續 / 3C 長期持續 / 3D 成功電燒) → Stage 4 (Permanent)。
- **ESC 2024 `AF-CARE`**：**C**omorbidities（控 BP `< 130/80`、**減重 `≥ 10%`**、戒酒、治 OSA 顯著降復發）· **A**void stroke (`CHA2DS2-VA`) · **R**educe symptoms (Rate/Rhythm) · **E**valuation 動態重評。

### 1.2 中風風險 (`CHA2DS2-VA`) 與 48 小時電擊分界切點
| 評估工具／門檻 | 精確計分與 Cut-off | 臨床行動紅線 |
| :--- | :--- | :--- |
| **`CHA2DS2-VA` (ESC 2024)** *(移除女性 1 分!)* | **C**HF (1) · **H**TN (1) · **A₂**ge `≥ 75` (**2**) · **D**M (1) · **S₂**troke/TIA/TE (**2**) · **V**ascular (1) · **A**ge `65–74` (1) | **`≥ 2` 分**：Class I 終身抗凝；**`1` 分**：Class IIa 考慮抗凝；**`0` 分**：免抗凝 *(🚨 `HCM` / `ATTR-CM` 除外！)* |
| **亞臨床 AF (`AHRE` / 裝置偵測)** | 裝置偵測 `6 分鐘–24 小時` 之無症狀 AF (`ARTESIA 2024`) | `Apixaban` 降中風 (`HR 0.63`) 但增大出血 (`HR 1.80`) → 淨獲益集中在 **`CHA2DS2-VASc > 4`** |
| **慢性控率目標 (`RACE II`)** | 無症狀寬鬆控率：**靜息 `HR < 110 bpm`** | 僅持續症狀或疑心搏過速心肌病變時採嚴格控率 (**`< 80 bpm`**) |

---

## §2. 病因、觸發誘因與病生理分型

- **急性次發性 AF 誘因（口訣 `PIRATES` — 先治原發病，勿在休克中盲壓心跳！）**：**P**E / Pneumonia、**I**schemia (ACS)、**R**heumatic / Valvular (MS/MR)、**A**nemia / **A**lcohol ("Holiday Heart")、**T**hyrotoxicosis（必抽 `TSH`!）、**E**lectrolytes (`K+`/`Mg2+` 低)、**S**epsis / Surgery (`POAF` 術後 2–4 天高峰) / Sleep apnea。
- **電氣與結構重塑 ("AF Begets AF")**：
  1. **觸發灶**：**`> 90%` 陣發性 AF 源自肺靜脈 (`PV`) 入口心肌袖套** → 成為 **肺靜脈隔離電燒 (`PVI`)** 與 **脈衝場電燒 (`PFA`)** 的核心靶點。
  2. **電氣重塑（數小時–數天）**：Ca²⁺ 過載 → L-type Ca²⁺ 通道下調 → `APD` 與 `ERP` 縮短 → 波長縮短促多重微折返。
  3. **結構重塑（數週–數月）**：左房擴大纖維化 → **`> 90%` 非瓣膜 AF 血栓長在左心耳 (`LAA`)**（Virchow's triad）。
  4. **血流動力學傷害**：喪失 **Atrial kick（佔心室充盈 `20–30%`）** → 對僵硬左室（`HFpEF`、重度 `AS`、`HCM`）引爆急性肺水腫休克；長期 RVR 誘發可逆性 **Tachycardia-induced CM**。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **血流動力學穩定度判斷**：若見休克 (`SBP < 90`)、急性肺水腫、持續缺血胸痛或意識改變 → **直接同步雙相電擊 (`Synchronized DCCV 120–200 J`)**，絕不延誤！
2. **立即 12-lead ECG**：區分窄 QRS vs **寬 QRS（🚨 立刻排 `AF + WPW` 預激症候群：極快 `HR > 200`、寬窄不一！）**、查 `QTc` 基線（開 AAD 前必測！）與缺血變化。

### Step 2｜核心實驗室與一線影像（1–24 h）
1. **血液檢驗**：CBC、BMP（`K+`, `Mg2+`, `Cr`, **計算 `Cockcroft-Gault CrCl`** — 所有 NOAC 調量唯一標準公式！）、LFT（排肝硬化影響 DOAC）、**`TSH`**（所有新診斷 AF 必抽！）、疑 ACS 抽 `hs-cTn`。
2. **經胸心臟超音波 (TTE — 所有新診斷 AF 必做)**：必看 **`LVEF`**（決定能否用 `Diltiazem/Verapamil`、`Class Ic` 或 `Dronedarone`）、**`LVH ≥ 1.5 cm`**、**`LAVI`（`> 48 mL/m²` 預測節律控制易復發）**、以及**排除中重度風濕性 `MS`（DOAC 絕對禁忌！）**。

### Step 3｜電擊前 TEE 與進階節律評估（> 24 h — 🚨 嚴守 48 小時安全順序！）
1. **發作 `< 48 小時`**（具高風險因子者 2023/2024 指引趨嚴建議 `< 12–24 h`）：給 UFH/LMWH/DOAC 後可電擊，術後依風險抗凝。
2. **發作 `≥ 48 小時` 或時間不明**：二選一——① **先有效抗凝連續滿 `3 週`** 再電擊；或 ② 做 **TEE 排除 `LAA` 血栓**（同步檢視 `SEC Smoke` 與 `LAA 排空流速 < 20 cm/s`）→ 給抗凝後立即電擊。
3. 🚨 **絕對紅線**：不論 TEE 有無血栓，**成功轉回竇律後全員必續抗凝至少 `4 週`**（防數週之 **`Atrial stunning` 心房頓抑**致延遲中風！）。

---

## §4. 風險分層與處置決策樹

- **早期節律控制 (`EAST-AFNET 4`)**：新診斷 **`≤ 1 年`** 併心血管危險因子者，早期積極節律控制（AAD 或 PVI）顯著降 CV 死亡／中風／心衰住院 (`HR 0.79`)！
- **導管電燒 (`PVI` / `PFA`) 升格一線 Class I**：有症狀陣發性 AF 不必先吃失敗 AAD 即可直接選 PVI；**HFrEF 併 AF 優先 PVI 電燒降全因死亡 (`CASTLE-AF` / `CASTLE-HTx`)**；**脈衝場電燒 (`PFA`, `ADVENT`)** 以非熱能心肌選擇性電穿孔幾乎消除**左房-食道瘻管、肺靜脈狹窄與永久膈神經麻痺**！
- **左心耳封堵術 (`LAAO` — `OPTION` NEJM 2024)**：傳統用於長期抗凝禁忌者；**`OPTION` 2024** 證實中高風險 AF 電燒後置放 `Watchman FLX`，36 個月死亡／中風／栓塞非劣於 DOAC，且**顯著降低非手術大出血**！

<figure class="diagram-card">
<svg viewBox="0 0 900 220" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="AF 合併 PCI 抗血栓降階時間軸與 PVI/LAAO 圖解">
  <rect x="0" y="0" width="900" height="220" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="24" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 AF 合併 ACS / PCI 抗血栓標準降階時間軸（AUGUSTUS ＋ EPIC-CAD 2024）</text>
  <g transform="translate(18,40)">
    <rect width="256" height="122" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--error, #dc2626)" stroke-width="2"/>
    <text x="12" y="22" font-size="12.5" font-weight="800" fill="var(--error, #dc2626)">① 住院～≤ 1 週（極高支架風險 ≤1月）</text>
    <text x="12" y="48" font-size="12" font-weight="700" fill="var(--foreground, #0f172a)">短期三聯 (TAT)：</text>
    <text x="12" y="70" font-size="11.5" fill="var(--foreground, #0f172a)">DOAC ＋ Clopidogrel ＋ Aspirin</text>
    <text x="12" y="98" font-size="10.5" fill="var(--muted-foreground, #64748b)">⚠️ 避免用 Prasugrel/Ticagrelor 作三聯</text>
  </g>
  <text x="284" y="106" font-size="22" font-weight="800" fill="var(--primary, #2563eb)">➔</text>
  <g transform="translate(314,40)">
    <rect width="272" height="122" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--primary, #2563eb)" stroke-width="2"/>
    <text x="12" y="22" font-size="12.5" font-weight="800" fill="var(--primary, #2563eb)">② 第 1 週後～6 個月 (CCS) / 12 個月 (ACS)</text>
    <text x="12" y="48" font-size="12" font-weight="700" fill="var(--foreground, #0f172a)">標準雙聯 (DAT — AUGUSTUS)：</text>
    <text x="12" y="70" font-size="11.5" font-weight="700" fill="var(--primary, #2563eb)">DOAC ＋ Clopidogrel（停掉 Aspirin！）</text>
    <text x="12" y="98" font-size="10.5" fill="var(--success, #16a34a)">✅ 大出血減半且不增支架血栓！</text>
  </g>
  <text x="596" y="106" font-size="22" font-weight="800" fill="var(--success, #16a34a)">➔</text>
  <g transform="translate(626,40)">
    <rect width="256" height="122" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--success, #16a34a)" stroke-width="2"/>
    <text x="12" y="22" font-size="12.5" font-weight="800" fill="var(--success, #16a34a)">③ 滿 12 個月後（穩定冠心症）</text>
    <text x="12" y="48" font-size="12" font-weight="700" fill="var(--foreground, #0f172a)">單藥維持 (EPIC-CAD / AFIRE)：</text>
    <text x="12" y="70" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">單用標準劑量 DOAC（停 P2Y12i！）</text>
    <text x="12" y="98" font-size="10.5" fill="var(--foreground, #0f172a)">淨不良事件 6.8% vs 雙聯 16.2%！</text>
  </g>
  <text x="18" y="194" font-size="11.5" fill="var(--foreground, #0f172a)">💡 解剖核心：&gt;90% 陣發 AF 觸發點在「肺靜脈入口」（PVI / PFA 脈衝場電燒靶點）；&gt;90% 非瓣膜 AF 血栓在「左心耳 LAA」（Watchman FLX 封堵靶點）！</text>
</svg>
</figure>

---

## §5. 核心用藥比較表（使用時機・優缺點・禁忌症全展開）

### 表 5A｜四大 NOAC 精準減量條件、優缺點、禁忌與 `PAUSE` 圍術期停藥比較表
*(🚨 所有 DOAC 絕對禁用於：**機械瓣膜、中重度風濕性二尖瓣狹窄、三陽性 APS、懷孕** → 改用 `Warfarin` 或孕期 `LMWH`；DOAC 圍術期**絕不需 Heparin Bridging**！)*

| NOAC 藥名與標準劑量 | 精準減量條件（⭐ 用 `CG-CrCl`！） | 最適表型與核心優勢（Pros） | 缺點、副作用與 PAUSE 圍術期停藥（Cons） | 絕對禁忌與致命紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **`Apixaban`**<br>`5 mg BID` | **`2.5 mg BID`**（須符合 **`≥ 2/3` 項 ABC**：`Age ≥ 80`、`BW ≤ 60 kg`、`Cr ≥ 1.5`） | • **腎排最低 (`~27%`)**，高齡、CKD、高 GI 出血風險首選；`ARISTOTLE` 降中風且大出血最低<br>• 美國 FDA/AHA IIb 可用於洗腎 ESRD | • 一日兩次 (`BID`)<br>• **PAUSE 停藥**：低中出血停 **`1 天`**（術後 24h 續）；高出血停 **`2 天`**（術後 48–72h 續） | • 🚨 **只中 1 項 ABC 絕對禁止減量！**（擅自減量致缺血中風暴增）<br>• Child C 肝硬化禁用 |
| **`Rivaroxaban`**<br>`20 mg QD` *(台/日亦用 `15 mg`)* | **`15 mg QD`**（台/日 `10 mg`）：`CrCl 15–49 mL/min` | • **一日一次 (`QD`)** 服藥順從性高；`ROCKET-AF` 證實不劣於 Warfarin | • GI 出血率略高於 Apixaban<br>• **PAUSE 停藥**：低中出血停 **`1 天`**；高出血停 **`2 天`** | • 🚨 **15/20 mg 必須隨餐服用**（空腹吸收暴跌 `> 30%` 致中風！）<br>• `CrCl < 15`、Child B/C 禁用 |
| **`Edoxaban`**<br>`60 mg QD` | **`30 mg QD`**（符合**任 `1` 項**：`CrCl 15–50`、`BW ≤ 60 kg`、併用強 P-gp 抑制劑） | • **一日一次 (`QD`)**、無須隨餐、`ENGAGE AF` 出血風險低且藥物交互作用少 | • 需監測高腎濾過率<br>• **PAUSE 停藥**：低中出血停 **`1 天`**；高出血停 **`2 天`** | • 🚨 **`CrCl > 95 mL/min` 避用於 NVAF！**（清除過快致缺血中風率上升）<br>• `CrCl < 15`、Child C 禁用 |
| **`Dabigatran`**<br>`150 mg BID` | **`110 mg BID`**（`Age ≥ 80`、併 `Verapamil`、高出血風險或 `CrCl 30–50`） | • 唯一直接凝血酶抑制劑；`150 mg BID` 降缺血性中風優於 Warfarin；有專屬快速逆轉劑 **`Idarucizumab 5g IV`** | • **腎排最高 (`~80%`)**、消化不良/GI 出血較高<br>• **PAUSE 停藥**：`CrCl ≥ 50` 停 `1/2 天`；**`CrCl 30–49` 停 `2 天`（低中）/ `4 天`（高出血）！** | • 🚨 **`CrCl < 30` 絕對禁用！**<br>• 🚨 **絕對禁止剝開膠囊管灌**（生體可用率暴衝 `75%` 致大出血！） |

### 表 5B｜依心臟結構狀態之抗心律不整藥 (`AAD`) 選藥與絕對禁忌比較表

| 心臟結構狀態 | 首選／可用 AAD 與目標劑量 | 核心優勢與使用時機（Pros） | 缺點、毒性與監測（Cons） | 絕對禁忌與實證紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **無結構性心臟病** | **`Flecainide` (`50–150 BID`) / `Propafenone` (`150–300 TID`)** (`Class Ic`)、`Dronedarone`、`Sotalol`、或一線 **`PVI` 電燒** | • `Class Ic` 轉復與維持陣發 AF 極有效，可作門診 **"Pill-in-the-pocket"** 急救（無臟器毒性） | • 促心室傳導變慢（追 QRS 勿增 `> 25%`）<br>• 需確認無缺血性心臟病（壓力測試/CTCA） | 🚨 **`Class Ic` 必併用 `AVN blocker (BB/CCB)`**，防將 AF 轉成 **`1:1` 傳導 Atrial Flutter (`HR 250–300`)**！ |
| **冠心症 (`CAD`) 無心衰** | **`Sotalol`** (`80–160 BID`)、**`Dofetilide`**、**`Dronedarone`**、`Amiodarone` | • `Sotalol` 兼 β 阻斷與 Class III；`Dronedarone` 免甲狀腺／肺纖維化毒性 | • `Sotalol/Dofetilide` 顯著延長 `QTc` 致 **TdP**（啟動期住院監測 `QTc < 500 ms` 並依 `CrCl` 調量！） | 🚨 **絕對禁用 `Class Ic`（`CAST Trial` 顯著增加心因性猝死！）**；`Sotalol` 禁 `CrCl < 40` |
| **明顯左室肥厚 (`LVH ≥ 1.5 cm`)** | **`Amiodarone`**、**`Dronedarone`** | • 肥厚心肌對延長動作電位致 TdP 極敏感，Amiodarone TdP 風險最低 | • `Amiodarone` 系統毒性（見下欄） | 🚨 避用 `Sotalol / Dofetilide / Class Ic`（高 TdP 與致心律不整風險） |
| **`HFrEF` (`LVEF < 50%`)** | **僅 `Amiodarone`** (`200 mg QD` 維持) 或 **`Dofetilide`**；**優先 `PVI` 電燒 (`CASTLE-AF`)！** | • `Amiodarone` 維持竇律效力最強且幾乎不降壓、不致 TdP，洗腎安全 | • 必定期追 **PFT/CXR（肺纖維化）、TSH q6m（甲亢/甲低）、LFT q6m、眼科角膜、皮膚藍灰**；強抑制 CYP/P-gp（`Warfarin`/`Digoxin` 減半！） | 🚨 **絕對禁用 `Class Ic` 與 `Dronedarone`**（`ANDROMEDA / PALLAS` 顯著增加死亡與中風！） |

### 表 5C｜急性 `AF w/ RVR` 靜脈控率藥 ＆ 抗凝血逆轉劑比較表

| 藥物與標準劑量 | 最適臨床情境（When to Start） | 優勢（Pros） | 缺點與禁忌紅線（Cons & Contraindications） |
| :--- | :--- | :--- | :--- |
| **`IV Metoprolol`** `2.5–5 mg q5m × 3` 或 **`Esmolol`** | **`LVEF ≥ 50%`**、高交感（術後／甲亢／缺血）首選 | 起效快、兼控缺血與甲亢交感風暴 | 支氣管痙攣氣喘、失代償濕冷休克、AV block 禁用 |
| **`IV Diltiazem`** `0.25 mg/kg → 5–15 mg/h` | **`LVEF ≥ 50%`** 且合併 COPD/氣喘無法用 BB | 降心室率極快且對氣道安全 | 🚨 **`HFrEF` / 失代償心衰絕對禁用**（負性肌力引爆休克！）；禁 `AF + WPW` |
| **`IV Amiodarone`** `150 mg/10m → 1 mg/m ×6h → 0.5 mg/m` | **`HFrEF` 併急性充血**或不穩定 RVR 首選 | 負性肌力最輕微，兼控率與轉律 | ⚠️ **警覺意外轉回竇律誘發未抗凝中風！** 🚨 禁 `AF + WPW`；靜脈易靜脈炎 |
| **`IV Digoxin`** `0.25–0.5 mg → 0.25 q6h`（上限 1–1.5 mg） | 低血壓或 `HFrEF` 輔助控率 | **完全不降血壓**、微增收縮力 | 起效慢 (`> 1–2h`)、高交感期效差、腎衰易中毒；禁 `WPW` / `ATTR-CM` |
| **逆轉劑：`Idarucizumab` / `4F-PCC` / `Andexanet`** | 大出血或急開刀：`Dabi` 用 `Idarucizumab 5g IV`；Xa 用 `4F-PCC` 或 `Andexanet` | `Idarucizumab` 數分鐘內完全逆轉無促栓；`Andexanet` (`ANNEXA-I`) ICH 止血率 **67% vs 53%** | 🚨 `Andexanet alfa` 血栓率高達 **10.3% vs 5.6%**（含缺血中風）且昂貴；一般醫院常用 `4F-PCC` |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜四大高頻特殊 AF 臨床情境處置對照表

| 特殊臨床情境 | 核心病生理與診斷關鍵 | 正確處置方案 | 絕對禁止紅線 |
| :--- | :--- | :--- | :--- |
| **1. `HCM` 或 `ATTR-CM` 合併 AF** | 嚴重心房心肌病變與血流淤滯，血栓風險極高 | **不論 `CHA2DS2-VA` 幾分（即使 `0` 分！）一律終身抗凝！** | 🚨 切勿因 0 分不抗凝；`ATTR-CM` 禁用 `Digoxin / CCB` |
| **2. `WPW` 併 Pre-excited AF** | 極快不規則**寬 QRS (`HR > 200`, 寬窄不一)**，電脈衝走副傳導路 | 不穩→**立即同步電擊**；穩定→**`IV Procainamide`**（或 `Ibutilide`） | 🚨 **絕對禁用 `ABCD + Amiodarone`**（Adenosine / BB / CCB / Digoxin / Amiodarone → 瞬間進 VF！） |
| **3. 術後新發 AF (`POAF`)** | 心胸／大手術後 `2–4 天` 高峰，非良性一過事件 | 控率＋校正電解質；**出院後追蹤心律並依風險評估長期抗凝**（2024 AHA 圍術期指引） | 切勿當作純一過性忽略出院追蹤 |
| **4. 懷孕期 AF** | 高凝狀態且需兼顧胎兒安全 | 抗凝選 **`LMWH`**；控率選 **`Metoprolol / Propranolol / Digoxin`**；不穩可直接電擊 | 🚨 **禁用所有 DOAC、第一孕期 `Warfarin`、`Atenolol`（胎兒生長遲滯）、`Amiodarone`（胎兒甲低）！** |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：電擊整流前做了 TEE 確認左心耳無血栓，電回竇律後覺得病好了就停掉抗凝藥。**
   - `✅ 正解`：電擊／藥物轉復竇律後，左心耳會出現數週**「心房頓抑 (`Atrial stunning`)」**——電氣正常但機械還沒跳，仍會長血栓！**全員轉復後必連續抗凝至少 `4 週`**。
2. **`🚨 陷阱`：82 歲體重 68 kg、Cr 1.1 的病人吃 `Apixaban` 怕出血直接開減量 `2.5 mg BID`。**
   - `✅ 正解`：`Apixaban` 減量須**同時符合 `≥ 2/3` 項 ABC**（`Age ≥ 80`、`BW ≤ 60`、`Cr ≥ 1.5`），只中 1 項亂減量會讓缺血性中風暴增卻未顯著降大出血！
3. **`🚨 陷阱`：使用 `Rivaroxaban 20 mg` 空腹睡前吃，或把 `Dabigatran` 膠囊剝開配溫水從鼻胃管灌食。**
   - `✅ 正解`：`Rivaroxaban 15/20 mg` **必隨餐**（否則吸收少 `> 30%`）；`Dabigatran` **絕對禁剝開膠囊**（吸收暴增 `75%` 引爆大出血！管灌改 `Apixaban` 磨粉）。
4. **`🚨 陷阱`：吃 `DOAC` 的 AF 病人要開刀，術前停藥期間幫忙打 `Enoxaparin` 肝素橋接。**
   - `✅ 正解`：DOAC 起效停效皆快，**`PAUSE` 試驗明定 DOAC 圍術期絕不需 Heparin bridging**（白白增加大出血風險！低中出血停 `1 天`、高出血停 `2 天` 即可）；連一般 `Warfarin` NVAF 依 `BRIDGE` 也不橋接。
5. **`🚨 陷阱`：吃 `Class Ic`（`Flecainide` / `Propafenone`）沒合併吃 β-blocker，或幫有 CAD 支架病史的病人開 `Flecainide`。**
   - `✅ 正解`：`Class Ic` 單用易誘發 **`1:1` 傳導 Atrial Flutter (`HR 250–300`)**；CAD / 結構性心臟病用 `Class Ic` 顯著增加猝死 (`CAST Trial`)，屬絕對禁忌。
6. **`🚨 陷阱`：敗血性休克或急性失代償 HFrEF 出現 `AF w/ RVR (HR 140)`，直接靜推 `IV Diltiazem` 壓心跳。**
   - `✅ 正解`：休克快 AF 常是代償性高交感，應先治原發病因；**HFrEF 嚴禁 Non-DHP CCB (`Diltiazem/Verapamil`)**，負性肌力會瞬間致心因性休克！
7. **`🚨 陷阱`：AF 合併 ACS 裝完支架後，給病人吃 `DOAC + Aspirin + Ticagrelor` 三聯一整年。**
   - `✅ 正解`：三聯絕對避用強效 `Ticagrelor / Prasugrel`！依 **`AUGUSTUS` / `EPIC-CAD`**：`DOAC + Clopidogrel + Aspirin` **僅用 `≤ 1 週`**（極高危至多 `1 月`）→ 停 Aspirin 轉雙聯至 `6–12 月` → 滿 `12 月` 轉單用 `DOAC`。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`RACE II`** (2010) | 永久性 AF | 寬鬆控率 (`< 110`) vs 嚴格 (`< 80`) | 複合終點 **12.9% vs 14.9%**（非劣且易達標） | 無症狀 AF 靜息目標改 **`< 110 bpm`** |
| **`EAST-AFNET 4`** (2020) | 新診斷 `≤ 1 年` 早期 AF | 早期節律控制 vs 常規控率 | CV 死亡/中風/心衰住院 **`HR 0.79`** | 顛覆舊 AFFIRM，推動**早期積極節律控制** |
| **`CASTLE-AF` / `HTx`** | HFrEF 合併 AF | `PVI` 導管電燒 vs 藥物 | 全因死亡／心衰住院 **`HR 0.62`** | HFrEF 合併 AF 將 **PVI 升格 Class I** |
| **`ADVENT`** (2023) | 陣發性 AF | **脈衝場電燒 `PFA`** vs 傳統熱能電燒 | 1 年療效非劣，幾乎零食道瘻管／膈神經麻痺 | 開啟非熱能心肌選擇性電燒新時代 |
| **`AUGUSTUS`** (2019) | AF 合併 ACS / PCI | `Apixaban` vs `VKA`；`ASA` vs 安慰劑 | 雙聯 (`DOAC+Clop`) 大出血減半 (**`HR 0.53`**) 不增血栓 | 確立 AF+PCI **極短三聯 (`≤1w`) → 雙聯** |
| **`EPIC-CAD`** (2024) | AF 合併穩定高危 CAD (`>12m`) | 單用 `Edoxaban` vs 雙聯 (`Edox+抗血小板`) | 12 月淨不良事件 **`6.8% vs 16.2%` (`HR 0.44`)** | 滿 `12 月` 後停抗血小板改 **單用 DOAC** |
| **`OPTION`** (NEJM 2024) | 中高危 AF 接受電燒後 | **Watchman FLX (`LAAO`)** vs `DOAC` | 36 月中風/死亡非劣，非手術大出血 **`8.5% vs 18.1%`** | 擴大 LAAO 至電燒後 AF 族群 |
| **`PAUSE` / `BRIDGE`** | 圍術期停抗凝 AF | 標準停 `1–2d` 免橋接 vs 橋接 | `BRIDGE` 橋接大出血增 **2.5 倍** 且未降血栓 | DOAC 與多數 Warfarin NVAF **圍術期免橋接** |
| **`ANNEXA-I`** (2024) | Factor Xa 抑制劑腦出血 | `Andexanet alfa` vs 常規 (`4F-PCC`) | 止血率 **67% vs 53%**，但血栓 **10.3% vs 5.6%** | 權衡止血優勢與高血栓風險 |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【CV-AF】為何電擊整流前即使 TEE 確認左心耳無血栓，成功轉回竇性心律後所有病人仍須連續抗凝至少 4 週？ :: A: 因電擊或藥物轉復竇律後，左心房與左心耳會經歷數週的「心房頓抑 (Atrial stunning)」，電氣雖已恢復竇律但機械收縮力尚未恢復，仍極易形成新血栓導致延遲性中風。
- Q: 【CV-AF】為何使用 Class Ic 抗心律不整藥 (Flecainide / Propafenone) 治 AF 時必須併用 AV node blocker？且為何絕對禁用於 CAD 病人？ :: A: Class Ic 會減慢心房速率誘發 1:1 傳導之 Atrial Flutter (HR 250–300 bpm)，故須併用 BB/CCB；CAST 試驗證實 CAD/心肌疤痕使用 Class Ic 顯著增加猝死率。
- Q: 【CV-AF】EAST-AFNET 4 試驗如何改變早期 AF 的治療典範？新型脈衝場電燒 (PFA — ADVENT) 相較傳統熱能電燒的最大安全優勢為何？ :: A: EAST-AFNET 4 證實新診斷 ≤ 1 年之 AF 採「早期節律控制」顯著降低心血管死亡與中風 (HR 0.79)；PFA 採非熱能心肌選擇性電穿孔，幾乎消除左房-食道瘻管、肺靜脈狹窄與永久膈神經麻痺等熱損傷併發症。
- Q: 【CV-AF】AF 合併 ACS PCI 後，依 AUGUSTUS 與 EPIC-CAD (2024)，三聯、雙聯與單藥的標準轉換時間軸為何？ :: A: 三聯 (DOAC+ASA+Clopidogrel) ≤ 1 週（極高風險至多 1 月）→ 雙聯 (DOAC+Clopidogrel) 至 12 個月（穩定 PCI 6 個月）→ 12 個月後改 DOAC 單藥。
- Q: 【CV-AF】2024 年 OPTION 試驗 (NEJM) 針對 AF 電燒後接受左心耳封堵術 (LAAO) 與持續口服抗凝劑 (DOAC) 的核心結論為何？ :: A: 針對中高風險 AF 電燒病人，LAAO (Watchman FLX) 在 36 個月死亡/中風/栓塞複合終點非劣於 DOAC，且顯著降低非手術大出血與臨床相關出血。
- Q: 【CV-AF】依 PAUSE 試驗，使用 Apixaban 的 AF 病人接受脊椎麻醉手術術前應停藥幾天？需要 LMWH 橋接嗎？ :: A: 術前停 2 天（跳過 48h），術後止血 48–72h 恢復；DOAC 絕不需 Heparin bridging！
- Q: 【CV-AF】哪兩種心肌病變一旦合併 AF，不論 CHA2DS2-VA 分數幾分（即使 0 分！）都必須一律給予抗凝血劑？ :: A: 肥厚性心肌病變 (HCM) 與心臟類澱粉沉積症 (Cardiac Amyloidosis, ATTR-CM/AL)。
- Q: 【CV-AF】2024 年 ANNEXA-I 試驗比較 Andexanet alfa 與常規治療於 Factor Xa 抑制劑 ICH 的核心利弊為何？ :: A: 顯著提升止血率 (67% vs 53%)，但伴隨較高血栓栓塞事件 (10.3% vs 5.6%，含缺血中風)。

---
**關聯筆記**：[[Heart_Failure_HFrEF]] ｜ [[ACS_STEMI_NSTEMI]] ｜ [[Valvular_Heart_Disease]] ｜ [[Stroke_PreOp_Delirium]] ｜ [[_CV_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
