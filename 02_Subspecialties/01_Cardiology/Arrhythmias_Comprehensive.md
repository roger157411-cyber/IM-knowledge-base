---
type: disease
subspecialty: CV
board_yield: high
review_status: gold
style_version: "pocket-im-v2-gold"
guideline_version: "2024 ESC AF, 2022 ESC VA & SCD, 2023 HRS/APHRS/LAHRS Cardiac Physiologic Pacing (CSP), 2019 ESC SVT, 2018 ACC/AHA/HRS Bradycardia"
tags:
  - CV
  - arrhythmia
  - SVT
  - VT
  - channelopathy
  - antiarrhythmics
  - ICD
  - board-high-yield
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2027-06-08
---

# 心律不整全解析：窄／寬 QRS 系統診斷、Vaughan Williams 抗心律不整藥全比較、緩脈起搏 (CSP)、遺傳性離子通道病與 ICD 適應症

> **本篇定位與串聯**：本篇為心律不整「全景總論與系統鑑別」，整合 **窄 QRS SVT（RP 間期決策樹）、緩脈與傳導阻滯（含 LBBAP 生理性起搏）、心室心律不整與五大遺傳性離子通道病、完整 Vaughan Williams Class I–IV 用藥比較、以及 ICD 一／二級預防指徵**；心房顫動抗凝細節見 [[Atrial_Fibrillation]]，CCU 暫時節律器實操與 VT 風暴急救見 [[CCU_Pacemaker_Arrhythmia]]。

## §1. 核心定義與高頻記憶點

> [!tldr] 查房／內專 30 秒核心記憶點
> 1. **任何心搏過速第 0 步永遠是先問「血流動力學穩不穩？」**：低血壓休克、意識改變、急性肺水腫、缺血胸痛 → **不管窄或寬，立即同步電擊 (`Synchronized Cardioversion`)**（無脈 VT / VF / 無法同步的多形性 VT → 立即**非同步去顫 `Defibrillation`**！）。
> 2. **規則窄 QRS 心搏過速 (`QRS < 120 ms`) 必看 `RP 間期`**：**短 RP (`RP < PR`)** 佔 90% ＝ 典型 **`AVNRT`**（最常見，假 `r'` in V1 / 假 `s` in II,III,aVF，P 波藏在 QRS 裡或極緊貼 `< 70 ms`） vs **`Orthodromic AVRT`**（RP `> 70 ms`）；**長 RP (`RP > PR`)** ＝ 局灶性心房頻脈 (`AT`)、非典型 AVNRT、`PJRT`。首選 **改良 Valsalva (`REVERT`)** → **`IV Adenosine 6 → 12 → 12 mg`**（🚨 **預激 `AF + WPW` 寬窄不規則絕對禁用 Adenosine / BB / CCB / Digoxin！**）。
> 3. **規則寬 QRS 心搏過速 (`QRS ≥ 120 ms`)**：在證實非 VT 之前**「一律當作 `VT` 治療」**（合併結構性心臟病／曾 MI 者 **> 95% 就是 `VT`**！）；**`AV 分離`、`融合波 (Fusion)`、`奪獲波 (Capture)`、`aVR 起始 R 波`、`胸前同向 (Concordance)`** 皆直指 `VT`。🚨 **穩定寬 QRS 絕對禁試打 `Verapamil / Diltiazem`**（誤把 VT 當 SVT 打 CCB 會直接誘發 VF/休克猝死！）。
> 4. **抗心律不整藥物 (`AAD`) 兩大死罪**：① **`Class IC (Flecainide / Propafenone)` 絕對禁用於任何冠心病、MI 疤痕或結構性心臟病 (`CAST Trial` 死亡率倍增！)**，且單用治心房撲動必配 AV 節阻斷劑防 **`1:1 房室傳導`**；② **`Class IA / III` (`Sotalol` / `Dofetilide` / `Procainamide` / `Ibutilide`)** 強烈延長 QT（**`QTc > 500 ms` 或較基線增 `> 60 ms` 必減量/停藥防 `TdP`！**），唯獨 **`Amiodarone`** 雖拉長 QT 但極少引發 TdP（< 1%），為 `HFrEF` / 缺血性心臟病最安全首選（但器官毒性多！）。
> 5. **五大猝死遺傳性通道病＆心肌病秒殺指紋**：**`LQTS`**（LQT1 游泳運動、LQT2 鬧鐘驚嚇、LQT3 睡眠 → 首選 **`Nadolol / Propranolol`**）、**`Brugada`**（V1–V2 穹頂狀 `Coved ST↑ ≥ 2mm` → **退燒必極積極、禁 Class IC/Na 阻斷劑、電風暴用 `Quinidine / Isoproterenol`**）、**`CPVT`**（運動誘發**雙向性 `Bidirectional VT`** → 首選 `Nadolol + Flecainide`）、**`ARVC`**（右室纖維脂肪取代、**V1–V3 `Epsilon 波`**＋T 倒置 → 嚴禁劇烈耐力運動！）、**`ICD 一級預防`**（GDMT 滿 3 個月後 **`LVEF ≤ 35%` 併 NYHA II–III**，或 MI 後 ≥ 40 天 `LVEF ≤ 30%`）。

---

## §2. 病理生理與分型（含臨床視覺圖解）

- **心律不整三大電生理機轉**：
  1. **折返 (`Reentry` — 臨床最常見！)**：需雙路徑（慢徑＋快徑）、單向阻滯與慢傳導 → 代表：`AVNRT`、`AVRT (WPW)`、典型心房撲動 (`CTI-dependent`)、心肌梗塞疤痕 **`Monomorphic VT`**。特徵：突發突止、可被電擊或起搏終止 (`Overdrive pacing`)！
  2. **自律性異常增強 (`Enhanced Automaticity`)**：心肌缺血、低血鉀、交感風暴、洋地黃過量使局部起搏電位變陡 → 代表：竇性頻脈、`MAT`（COPD 常見）、加速型心室自主節律 (`AIVR` — STEMI 再灌流良性指標！)。特徵：有暖機/冷卻現象 (`Warm-up / Cool-down`)，電擊易復發！
  3. **觸發活性 (`Triggered Activity`)**：
     - **早期後去極化 (`EAD` — Phase 2/3)**：動作電位延長（緩脈、低鉀、低鎂、Class IA/III 藥）→ **`Torsades de Pointes (TdP)`**！
     - **延遲後去極化 (`DAD` — Phase 4 鈣超載)**：交感過強或洋地黃中毒 → **`CPVT`、`RVOT 特發性 VT`、洋地黃雙向性 VT**！

<figure class="diagram-card">
<svg viewBox="0 0 900 420" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="心律不整全解析：窄QRS短長RP決策樹與四大遺傳性猝死心電圖指紋圖解">
  <rect x="0" y="0" width="900" height="420" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">⚡ 心律不整全景視覺化：窄 QRS (Short vs Long RP) 決策樹 × 四大遺傳性猝死心電圖指紋</text>
  <!-- Top Half: Narrow vs Wide QRS Fast Decision Tree -->
  <g transform="translate(16,38)">
    <rect width="868" height="172" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.5"/>
    <text x="12" y="19" font-size="11.5" font-weight="800" fill="var(--primary, #2563eb)">① 急診心搏過速「3 步驟秒判決策樹」（先穩不穩 → 再窄或寬 → 再規則與 RP 間期）</text>
    <!-- Step 0 -->
    <rect x="12" y="30" width="136" height="130" rx="6" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
    <text x="80" y="48" text-anchor="middle" font-size="10.2" font-weight="800" fill="var(--error, #dc2626)">STEP 0: 穩不穩？</text>
    <text x="20" y="68" font-size="8.7" font-weight="700" fill="var(--foreground, #0f172a)">• 低血壓 / 休克</text>
    <text x="20" y="83" font-size="8.7" font-weight="700" fill="var(--foreground, #0f172a)">• 意識改變 / 胸痛</text>
    <text x="20" y="98" font-size="8.7" font-weight="700" fill="var(--foreground, #0f172a)">• 急性肺水腫</text>
    <rect x="18" y="108" width="124" height="44" rx="4" fill="var(--error, #dc2626)"/>
    <text x="80" y="125" text-anchor="middle" font-size="9.2" font-weight="800" fill="#ffffff">不穩 → 立即同步電擊!</text>
    <text x="80" y="141" text-anchor="middle" font-size="8.2" fill="#ffffff">(無脈/多形VT → 去顫)</text>
    <!-- Arrow to Narrow & Wide -->
    <line x1="148" y1="68" x2="174" y2="68" stroke="var(--primary, #2563eb)" stroke-width="2"/>
    <polygon points="178,68 170,64 170,72" fill="var(--primary, #2563eb)"/>
    <line x1="148" y1="132" x2="174" y2="132" stroke="var(--warning, #d97706)" stroke-width="2"/>
    <polygon points="178,132 170,128 170,136" fill="var(--warning, #d97706)"/>
    <!-- Narrow QRS Track -->
    <rect x="180" y="30" width="336" height="66" rx="6" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.5"/>
    <text x="188" y="45" font-size="9.8" font-weight="800" fill="var(--primary, #2563eb)">窄 QRS (&lt;120ms) 規則 → 看 RP 間期 (先 Valsalva → Adenosine)</text>
    <text x="188" y="61" font-size="8.8" font-weight="700" fill="var(--foreground, #0f172a)">• 短 RP (RP&lt;PR)：RP&lt;70ms = 典型 AVNRT (V1 假 r') ｜ RP&gt;70ms = AVRT</text>
    <text x="188" y="76" font-size="8.8" font-weight="700" fill="var(--foreground, #0f172a)">• 長 RP (RP&gt;PR)：心房頻脈 AT / 非典型 AVNRT / PJRT / 竇性頻脈</text>
    <text x="188" y="90" font-size="8.4" fill="var(--muted-foreground, #64748b)">*不規則窄 QRS：AF (無P) vs MAT (≥3種P, COPD!) vs 變異傳導心房撲動 (300/2=150)</text>
    <!-- Wide QRS Track -->
    <rect x="180" y="104" width="336" height="58" rx="6" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.5"/>
    <text x="188" y="119" font-size="9.8" font-weight="800" fill="var(--warning, #d97706)">寬 QRS (≥120ms) → 證實非 VT 前「一律視同 VT！」</text>
    <text x="188" y="135" font-size="8.8" font-weight="700" fill="var(--error, #dc2626)">• 規則寬 QRS：單形 VT (結構病&gt;95%!) → IV Procainamide / Amiodarone</text>
    <text x="188" y="150" font-size="8.8" font-weight="700" fill="var(--error, #dc2626)">• 不規則寬 QRS：AF+WPW (禁AV阻斷! 用 Procainamide/電擊) vs TdP (MgSO4!)</text>
    <!-- Right Box: Adenosine Diagnostic Response -->
    <rect x="528" y="30" width="328" height="132" rx="6" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.5"/>
    <text x="538" y="47" font-size="10" font-weight="800" fill="var(--success, #16a34a)">💉 IV Adenosine (6→12→12mg 快速沖洗) 四大診斷意義</text>
    <text x="538" y="66" font-size="8.8" font-weight="700" fill="var(--foreground, #0f172a)">1. 瞬間終止轉竇律：AVNRT、AVRT、部分 cAMP 相關 AT/RVOT VT</text>
    <text x="538" y="83" font-size="8.8" font-weight="700" fill="var(--primary, #2563eb)">2. 心室減慢但心房照跳 (揭露底層波)：心房撲動鋸齒波 / 多數 AT！</text>
    <text x="538" y="100" font-size="8.8" font-weight="700" fill="var(--muted-foreground, #64748b)">3. 短暫漸慢又回升：竇性心搏過速 (Sinus Tach)</text>
    <text x="538" y="117" font-size="8.8" font-weight="800" fill="var(--error, #dc2626)">4. 🚨 絕對禁區：AF+WPW (誘發 VF!)、嚴重氣喘、移植心 (減半至 3mg!)</text>
    <text x="538" y="135" font-size="8.4" fill="var(--muted-foreground, #64748b)">*必記錄連續 12 導程紙帶！併用 Dipyridamole 減半；茶鹼/咖啡會拮抗</text>
    <text x="538" y="151" font-size="8.4" font-weight="700" fill="var(--warning, #d97706)">*寬 QRS 僅於「規則單形且高度懷疑 SVT」才可謹慎試用 (絕不用於不規則!)</text>
  </g>
  <!-- Bottom Half: 4 Inherited Sudden Death ECG Fingerprints -->
  <g transform="translate(16,222)">
    <rect width="868" height="184" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)" stroke-width="1.5"/>
    <text x="12" y="19" font-size="11.5" font-weight="800" fill="var(--error, #dc2626)">② 四大猝死高危心電圖指紋（年輕昏厥／家族猝死必逐一排查！）</text>
    <!-- Card 1: Brugada Type 1 -->
    <g transform="translate(12,28)">
      <rect width="204" height="146" rx="6" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="1.6"/>
      <text x="8" y="16" font-size="9.8" font-weight="800" fill="var(--error, #dc2626)">1. Brugada Type 1 (V1–V2)</text>
      <line x1="10" y1="66" x2="194" y2="66" stroke="var(--muted-foreground, #64748b)" stroke-dasharray="3 3" stroke-width="0.9"/>
      <path d="M 12 66 L 34 66 Q 42 58 50 66 L 62 66 L 72 28 L 80 40 L 90 36 L 122 68 Q 134 86 146 66 L 190 66" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      <text x="86" y="30" font-size="8.3" font-weight="800" fill="var(--error, #dc2626)">穹頂 Coved ST↑≥2mm</text>
      <text x="122" y="92" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">＋ 倒置 T 波</text>
      <text x="8" y="112" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">• SCN5A 鈉通道失能；發燒必誘發!</text>
      <text x="8" y="126" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">• 禁 Class IC / 積極退燒!</text>
      <text x="8" y="140" font-size="8.2" fill="var(--primary, #2563eb)">• 風暴：Isoproterenol + Quinidine</text>
    </g>
    <!-- Card 2: WPW Pre-excitation -->
    <g transform="translate(226,28)">
      <rect width="204" height="146" rx="6" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="1.6"/>
      <text x="8" y="16" font-size="9.8" font-weight="800" fill="var(--primary, #2563eb)">2. WPW 預激症候群</text>
      <line x1="10" y1="66" x2="194" y2="66" stroke="var(--muted-foreground, #64748b)" stroke-dasharray="3 3" stroke-width="0.9"/>
      <path d="M 12 66 L 38 66 Q 46 56 54 66 L 58 66 L 76 48 L 84 24 L 94 78 L 106 66 Q 126 48 144 66 L 190 66" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="67" cy="57" r="3" fill="var(--warning, #d97706)"/>
      <text x="18" y="88" font-size="8.3" font-weight="800" fill="var(--warning, #d97706)">短 PR (&lt;120ms) ＋ Delta 波!</text>
      <text x="8" y="112" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">• 旁路繞過 AV 節直接激發心室</text>
      <text x="8" y="126" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">• 併 AF 禁 ABCD (Aden/BB/CCB/Dig)</text>
      <text x="8" y="140" font-size="8.2" fill="var(--primary, #2563eb)">• 根治首選：導管電燒旁路 (Class I)</text>
    </g>
    <!-- Card 3: Long QT / TdP -->
    <g transform="translate(440,28)">
      <rect width="204" height="146" rx="6" fill="var(--card, #ffffff)" stroke="var(--warning, #d97706)" stroke-width="1.6"/>
      <text x="8" y="16" font-size="9.8" font-weight="800" fill="var(--warning, #d97706)">3. 長 QT (LQTS) ＆ TdP</text>
      <line x1="10" y1="66" x2="194" y2="66" stroke="var(--muted-foreground, #64748b)" stroke-dasharray="3 3" stroke-width="0.9"/>
      <path d="M 12 66 L 28 66 Q 35 58 42 66 L 52 66 L 60 28 L 68 74 L 74 66 L 122 66 Q 142 36 162 66 L 190 66" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      <line x1="56" y1="86" x2="162" y2="86" stroke="var(--error, #dc2626)" stroke-width="1.8"/>
      <text x="109" y="98" text-anchor="middle" font-size="8.3" font-weight="800" fill="var(--error, #dc2626)">QTc ≥ 480–500 ms (極長!)</text>
      <text x="8" y="112" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">• LQT1(游泳) / LQT2(鬧鐘) / LQT3(睡眠)</text>
      <text x="8" y="126" font-size="8.2" font-weight="800" fill="var(--success, #16a34a)">• 首選 Nadolol (LQT3 可加 Mexiletine)</text>
      <text x="8" y="140" font-size="8.2" fill="var(--error, #dc2626)">• TdP 急救：IV MgSO4 2g + 加速心跳!</text>
    </g>
    <!-- Card 4: ARVC Epsilon Wave -->
    <g transform="translate(654,28)">
      <rect width="202" height="146" rx="6" fill="var(--card, #ffffff)" stroke="var(--success, #16a34a)" stroke-width="1.6"/>
      <text x="8" y="16" font-size="9.8" font-weight="800" fill="var(--success, #16a34a)">4. ARVC (V1–V3 Epsilon 波)</text>
      <line x1="10" y1="66" x2="192" y2="66" stroke="var(--muted-foreground, #64748b)" stroke-dasharray="3 3" stroke-width="0.9"/>
      <path d="M 12 66 L 34 66 Q 42 58 50 66 L 62 66 L 70 30 L 80 78 L 86 64 L 93 56 L 99 68 L 116 66 Q 134 90 152 66 L 190 66" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="93" cy="57" r="3" fill="var(--error, #dc2626)"/>
      <text x="90" y="47" font-size="8.3" font-weight="800" fill="var(--error, #dc2626)">Epsilon 波!</text>
      <text x="112" y="96" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">V1–V3 T 倒置</text>
      <text x="8" y="112" font-size="8.2" font-weight="700" fill="var(--foreground, #0f172a)">• 橋粒蛋白突變 (PKP2) 右室脂肪纖維化</text>
      <text x="8" y="126" font-size="8.2" font-weight="800" fill="var(--error, #dc2626)">• 絕對禁止劇烈競技運動！</text>
      <text x="8" y="140" font-size="8.2" fill="var(--primary, #2563eb)">• 確診靠 Cardiac MRI ＋ 評估 ICD</text>
    </g>
  </g>
</svg>
</figure>

---

## §3. 診斷標準、具體 Cut-off 與 Workup 優先順序

- **Step 1（0–10 分鐘：發作當下必抓 12-lead ECG ＆ 抽關鍵電解質）**：
  - 發作當下務必搶錄 **完整 12-lead ECG**（單靠 1 導程監視器極易誤判 VT 與 SVT！）並存留給藥／電擊前後之連續紙帶。
  - 必抽檢驗：**`K+`**（目標 `> 4.0–4.5 mEq/L`）、**`Mg2+`**（目標 `> 2.0 mg/dL`）、**`Ca2+`**、`hs-cTn`（排查缺血誘因）、`TSH`、`Digoxin` 濃度（若有服用）、毒物與動脈血氣。
  - **可逆性誘因掃描**：心肌缺血、QT 延長藥物（Macrolide、Fluoroquinolone、Haloperidol、Ondansetron、Methadone）、甲亢、敗血症、COPD 低血氧（`MAT`）。
- **Step 2（24 小時內：結構性心臟病排查 ＆ 心律監測工具選擇）**：
  - **所有新發持續性心室心律不整、高負擔 PVC (`> 10%`) 或不明昏厥必做 `TTE`**（量 `LVEF`、瓣膜、RV 大小）。
  - **門診心律監測依症狀頻率精準選擇**：
    - 每天發作 → **24–48h Holter**；
    - 每週／每月發作 → **7–14 天貼片監測 (`Zio Patch`) 或 Event Monitor**；
    - 數月一次高危不明昏厥 → **植入式迴路記錄器 (`ILR`)**。
- **Step 3（進階影像、激發試驗與基因檢測）**：
  - 懷疑缺血性 scar VT → **冠脈攝影**；懷疑非缺血疤痕 / 心肌炎 / 結節病 / ARVC → **Cardiac MRI (`LGE`)**（心肌疤痕是預測猝死最強指標！）。
  - 懷疑隱匿型 Brugada（未見自發 Type 1）→ 高位導程（V1–V2 移至第 2/3 肋間）或鈉通道阻斷劑激發試驗 (`Ajmaline / Flecainide`)；懷疑 CPVT → 運動心電圖抓運動誘發雙向性 VT；遺傳性通道病 → 基因面板與一等親篩檢。

---

## §4. 風險分層與急性處置決策樹

> [!on-call] 四大臨床場景快速處置決策
> 1. **規則窄 QRS SVT（穩定）**：① **改良 Valsalva**（吹氣 15 秒後瞬間躺平抬雙腿 — `REVERT Trial` 轉復率 **43%** 完勝傳統 17%！）→ ② **IV `Adenosine` `6 → 12 → 12 mg`** 快速推注＋生理食鹽水沖洗 → ③ 失敗改 IV `Diltiazem / Verapamil` 或 `Metoprolol/Esmolol` → ④ 反覆發作安排 **導管電燒（`AVNRT / AVRT / 典型撲動` 根治率 `> 95%`, `Class I`！）**。
> 2. **PVC 與特發性 VT 處置切點**：無結構心臟病、無症狀且 24h **PVC 負擔 `< 10%`** → 安心衛教減咖啡因壓力；**PVC 負擔 `> 10–15%`** 易誘發可逆性 **PVC-induced Cardiomyopathy**（尤其 `> 20%`）→ 首選 **導管電燒 (`Class I` 優於藥物)** 或 β-blocker / Flecainide（限無結構病！）。
> 3. **永久心律調節器 (`PPM`) 與生理性起搏 (`CSP / LBBAP` — 2023 HRS 新制)**：
>    - **絕對裝機 (`Class I`)**：有症狀竇房結失能 (`SSS` / 快慢症候群)、**Mobitz Type II 二度 AVB**、**高度 (≥2:1 結下) 與三度完全性 AVB**（排除可逆原因如藥物/高鉀/萊姆病/下壁 MI 暫時性阻滯！）、交替性束支傳導阻滯。
>    - **2023 HRS 生理性起搏革新**：預期心室起搏比例 **`> 20–40%`** 且 `LVEF 36–50%` 者，優先選 **左束支區域起搏 (`LBBAP`) / 希氏束起搏 (`HBP`)** 或 `CRT`，取代傳統右心室心尖起搏（防起搏誘發心衰竭 `PICM`！）。
> 4. **ICD 植入一級 vs 二級預防黃金切點**：
>    - **二級預防 (`Class I`)**：無可逆原因之心跳驟停 (VF/無脈 VT) 倖存者、或結構性心臟病併持續性 VT（預期壽命 `> 1 年`）。
>    - **一級預防 (`Class I`)**：缺血性心肌病變（MI 後 **`≥ 40 天`** 且再灌流後 **`≥ 90 天`**）經最佳 GDMT 仍 **`LVEF ≤ 35%` (NYHA II–III)** 或 **`LVEF ≤ 30%` (NYHA I)**；非缺血性心肌病變經最佳 GDMT 滿 3 個月仍 `LVEF ≤ 35%`（`DANISH` 提示高齡 >70 歲效益降，需個別化結合 **CMR `LGE` 疤痕**與基因如 **`LMNA / FLNC / PLN`** 高危突變提早裝機！）。

---

## §5. 核心用藥比較表

### 5.1 表 5A：Vaughan Williams Class I–IV ＋ 非分類抗心律不整藥物五大維度全比較表

| 分類＆代表藥物 | 通道機轉與 ECG 變化 | 臨床首選使用時機 | 關鍵優勢與實證 | 缺點、器官毒性與監測切點 | 絕對禁忌症與腎／肝切點 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Class IA**<br>**`Procainamide`** / **`Quinidine`** | 阻 `Na+`（中度）＋ 阻 `K+`<br>延長 **QRS ＋ QT** | • **IV `Procainamide`**：穩定單形 VT（`PROCAMIO` 勝 Amiodarone！）＆ **預激 `AF + WPW` 首選！**<br>• **`Quinidine`**：**Brugada 電風暴**、短 QT 症候群 (阻 `Ito`) | • 轉復單形 VT 與阻斷 WPW 旁路傳導效力最強且快 | • 低血壓、**`TdP`（QTc > 500 必停）**、Procainamide 致藥物性狼瘡 (`Anti-histone+`)；Quinidine 致腹瀉/金雞納中毒/血小板低下 | • **嚴重 `HFrEF`、長 QT、Brugada (禁 Procainamide!)**、重症肌無力<br>• Procainamide 活性代謝物 **`NAPA` 經腎排泄（`CrCl < 30` 減量防蓄積 TdP！）** |
| **Class IB**<br>**`Lidocaine`** / **`Mexiletine`** | 阻 `Na+`（弱，專結合缺血/去極化心肌）<br>**略縮短 QT** | • **IV `Lidocaine`**：**急性心肌缺血／MI 併發之 VT / VF** 輔助用藥<br>• **口服 `Mexiletine`**：**`LQT3`** 精準縮短 QT、頑固疤痕 VT 疊加 Amiodarone | • 對缺血心肌選擇性高、**完全不延長 QT**、少壓抑收縮力 | • **中樞神經毒性**（口周麻木、耳鳴、構音障礙、譫妄、癲癇） | • 高度 AVB 無起搏器、重度竇房結失能<br>• **純肝代謝（心衰低灌流／肝硬化須減半滴速防癲癇！）** |
| **Class IC**<br>**`Flecainide`** / **`Propafenone`** | 強阻 `Na+`（減慢傳導）<br>**顯著展寬 QRS**（不延 QT） | • **完全無結構性心臟病**之陣發性 AF/SVT（含 **`Pill-in-the-Pocket`**）<br>• **`CPVT`**（Flecainide 疊加 BB 阻 `RyR2` 鈣漏！）<br>• 特發性無疤痕高負擔 PVC | • 口服轉復與維持竇律效力強、極少器官毒性 | • 🚨 **單用治心房撲動可能誘發 `1:1 AV 傳導`（HR 250–300）→ 必配 AV 阻斷劑！**<br>• 監測 **QRS 展寬 `> 25%`** 須減停（防致心律不整） | • 🚨 **任何冠心病 (CAD)、MI 疤痕、LVEF 低下、嚴重 LVH (`≥ 1.5 cm`)、Brugada 絕對禁用 (`CAST Trial` 死亡率倍增!)**<br>• Flecainide `CrCl < 35` 減半；Propafenone 經肝 `CYP2D6` |
| **Class II**<br>**`β-Blockers`**<br>*(Metoprolol / Nadolol / Propranolol / Esmolol)* | 阻 `β1`（及 `β2`）降交感、慢 SA/AV 節<br>延長 **PR** | • **所有心搏過速基礎控率**、MI 後/心衰抗猝死、**VT 風暴 (`Propranolol` 勝 Metoprolol!)**<br>• **`LQTS` ＆ `CPVT` 第一線首選 `Nadolol / Propranolol`** | • 唯一具明確**降低猝死與全因死亡率**之抗心律不整基石 | • 緩脈、低血壓、疲倦、支氣管痙攣、掩蓋低血糖症狀 | • 心因性休克、急性失代償肺水腫、高度 AVB、**`AF + WPW` 禁用**、嚴重氣喘禁非選擇性 BB |
| **Class III (多通道)**<br>**`Amiodarone`** | 阻 `K+` (`IKr`) ＋ 兼 Class I/II/IV<br>延長 **PR / QRS / QT** | • **HFrEF、冠心病、嚴重 LVH、VT 風暴／頑固 VF/VT 最安全廣效首選！** | • 維持竇律效力最強；**雖拉長 QT 但 `TdP < 1%`**；幾乎無負性肌力（休克/心衰最穩） | • **五大器官毒性必定期追蹤**：**甲狀腺 (TSH q6m — 低/亢皆可)**、**肺纖維化 (PFT/CXR — 最致命!)**、**肝毒 (AST/ALT q6m)**、角膜沉著/視神經、藍灰皮膚光敏感<br>• 強抑 `CYP2C9 / P-gp`（**Warfarin 與 Digoxin 必減量 30–50%!**） | • 嚴重竇緩/高度 AVB 無起搏器、碘過敏（相對）、重度間質性肺病<br>• **腎衰／洗腎完全免調量！**（半衰期長達 **40–60 天**） |
| **Class III (純 K 阻斷)**<br>**`Sotalol`** / **`Dofetilide`** / **`Ibutilide`** | 純阻 `IKr` 延長復極<br>顯著延長 **QT** | • `Sotalol`：無嚴重心衰之 CAD 併 AF/VT<br>• `Dofetilide`：HFrEF 無法用 Amiodarone 之 AF<br>• `IV Ibutilide`：急性心房撲動化學轉復（效率 ~60–70%！） | • 無 Amiodarone 之肺/甲狀腺/肝系統性毒性 | • 🚨 **高度 `TdP` 風險 (2–4%)！** `Dofetilide / Sotalol` 起始須**住院心電圖監測 3 天**，追 **`QTc < 500 ms`**（或增 `< 15%`）＋補滿 `K+/Mg2+` | • 🚨 **基線 `QTc > 440–450 ms`、低血鉀/低血鎂禁用！**<br>• 🚨 **高度依賴腎排泄**：`Sotalol` **`CrCl < 40` 禁用**；`Dofetilide` **`CrCl < 20` 禁用**！ |
| **Class IV**<br>**`Diltiazem`** / **`Verapamil`** | 阻 `L-type Ca2+` 慢 SA/AV 節<br>延長 **PR** | • 保留 LVEF 之 **AF / 撲動控率**、Adenosine 失敗之 **SVT**、**`MAT`**、**特發性左後分支型 VT (`Belhassen VT` — Verapamil 專效!)** | • 氣喘/COPD 病人最佳控率替代 BB（不誘發支氣管痙攣！） | • 低血壓、緩脈、下肢水腫、便秘 (`Verapamil`)、肝代謝交互作用 (CYP3A4) | • 🚨 **`HFrEF (LVEF ≤ 40%)` 絕對禁用**（惡化心衰增死亡！）<br>• 🚨 **寬 QRS 未知 VT 與 `AF + WPW` 絕對禁用！** |
| **非分類急救藥**<br>**`Adenosine`** / **`MgSO4`** / **`Digoxin`** | `Adenosine` 開 `K+` 瞬間阻斷 AV 節；`MgSO4` 穩心肌膜抑 EAD | • `Adenosine`：規則窄 QRS SVT 一線<br>• **`IV MgSO4 2g`**：**`TdP` 第一線首選（即使血鎂正常亦必打！）**<br>• `Digoxin`：低血壓/HFrEF 併 AF 輔助控率 | • `Adenosine` 半衰期 `< 10 秒`；`MgSO4` 瞬間平息 TdP | • `Adenosine` 短暫瀕死感/胸悶潮紅（必先告知病人！）<br>• `Digoxin` 治療窗極窄（**`0.5–0.9 ng/mL`**），低鉀/腎衰易中毒爆雙向性 VT！ | • `Adenosine` 禁嚴重氣喘與 `AF+WPW`<br>• `Digoxin` 禁 `AF+WPW`、腎衰減量；`MgSO4` 重度腎衰減慢滴注追 DTR |

---

## §6. 診斷／表型鑑別比較表

### 6.1 表 6A：規則窄 QRS 心搏過速（`SVT`）依 `RP 間期` 精準鑑別表

| 心律型態 | 機轉與頻率 | `RP` 關係與 12 導程 P 波特徵 | `Adenosine` 反應 | 根治首選 |
| :--- | :--- | :--- | :--- | :--- |
| **典型 `AVNRT`** *(最常見 SVT, ~60%)* | AV 節內慢進快出折返 (`150–220 bpm`) | **極短 RP (`< 70 ms`)**：P 波埋在 QRS 內或貼在末端 → **V1 出現假 `r'` 波、II/III/aVF 出現假 `s` 波**（與竇律比較！） | **瞬間終止！** | 慢路徑電燒 (`>95%` 治癒，AVB 風險 <1%) |
| **順向 `Orthodromic AVRT` (`WPW`)** | AV 節下傳、旁路逆傳 (`150–250 bpm`) | **短 RP (`> 70 ms`, 但 `RP < PR`)**：逆行 P 波清晰落在 ST 段上，常伴 **ST 段壓低或 QRS 電位交替** | **瞬間終止！** *(注意：若為不規則 `AF+WPW` 則絕對禁用!)* | 旁路電燒 (`>95%` 治癒，`Class I`) |
| **典型心房撲動 (`Atrial Flutter`)** | 右房峽部 (`CTI`) 大折返（心房 **`~300 bpm`**，2:1 傳導＝**`150 bpm`**！） | 經典下壁 `II, III, aVF` **負向鋸齒波 (`Sawtooth F waves`)**、V1 正向；🚨 **凡 HR 死鎖在 `150 bpm` 必懷疑 2:1 撲動！** | 短暫拉開 AV 阻滯，**清晰揭露鋸齒波**（不終止！） | CTI 線性電燒 (`>95%`) ＋ **同 AF 規則抗凝 (`CHA2DS2-VA`)！** |
| **局灶性心房頻脈 (`AT`)** | 心房單一病灶異常自律/觸發 (`120–220 bpm`) | **長 RP (`RP > PR`)**：P 波型態異於竇性 P 波，具暖機現象 | 短暫 AV 阻滯揭露異位 P 波（部分可被終止） | β-blocker / CCB 或導管電燒 |
| **多灶性心房頻脈 (`MAT`)** | 多病灶自律性（**重度 COPD / 肺高壓 / 茶鹼過量** 經典！） | **不規則窄 QRS** ＋ 同一導程可見 **`≥ 3 種不同型態 P 波`** ＋ 等電位線 | 無效 | **優先治原發肺病/矯低血氧低血鉀低血鎂** → 次選 `Verapamil / Metoprolol`（電擊無效！） |

### 6.2 表 6B：五大遺傳性心律不整／猝死症候群（`Channelopathies & ARVC`）對照表

| 症候群（常見基因） | 靜止 ECG 關鍵指紋 | 典型猝死誘發因子 | 一線藥物與生活紅線 | ICD 植入與進階治療 |
| :--- | :--- | :--- | :--- | :--- |
| **`Long QT Syndrome`**<br>*(`LQT1` KCNQ1 · `LQT2` KCNH2 · `LQT3` SCN5A)* | **`QTc ≥ 480 ms`**（伴昏厥 `≥ 460`）；LQT1 寬大 T、LQT2 低平雙峰 T、LQT3 長 ST 段晚起 T | • `LQT1`：**運動／游泳**<br>• `LQT2`：**突發巨響／鬧鐘／產後**<br>• `LQT3`：**睡眠休息緩脈** | • 全員首選 **`Nadolol` 或 `Propranolol`**（`Metoprolol` 保護力較差！）<br>• `LQT3` 加 **`Mexiletine`**<br>• 嚴禁 QT 延長藥 (`CredibleMeds`)、補鉀 | 曾驟停或服藥下仍昏厥／TdP → **ICD** ± 左心交感神經切除術 (`LCSD`) |
| **`Brugada Syndrome`**<br>*(`SCN5A`, 東亞男性高盛行!)* | **僅自發 `Type 1` 可診斷**：V1–V2（或高位第 2/3 肋間）**穹頂狀 `Coved ST↑ ≥ 2 mm` 接倒置 T 波** | • **發燒（頭號誘因！）**<br>• 夜間睡眠（高迷走張力）、暴食飲酒、**Class IC 鈉通道阻斷劑** | • 🚨 **任何發燒立即積極退燒 (`Acetaminophen`)！**<br>• 嚴禁 `BrugadaDrugs.org` 清單（Flecainide、Propafenone、Procainamide、TCA） | 曾驟停或心因性昏厥 → **ICD**；電風暴用 **`IV Isoproterenol` ＋ 口服 `Quinidine`** ± RVOT 心外膜電燒 |
| **`CPVT`**<br>*(`RYR2` 鈣釋放通道)* | 靜止 ECG **完全正常**！運動測試誘發多形性 PVC → 經典 **`雙向性 VT (Bidirectional VT)`** | 劇烈運動、極度情緒壓力（兒童／青少年游泳昏厥） | • 首選高劑量 **`Nadolol`** ＋ 疊加 **`Flecainide`**（直接阻斷 RyR2 鈣漏！）<br>• 嚴禁競技運動 | 藥物下仍驟停／持續 VT → **ICD ＋ `LCSD`**（🚨 ICD 電擊痛會引發交感風暴反覆電擊，必嚴格控交感！） |
| **`ARVC`**<br>*(`PKP2 / DSP` 橋粒蛋白)* | **V1–V3 T 波倒置**（>14 歲）＋ **`Epsilon 波`**（QRS 終點小尖波）＋ LBBB 型 VT（源自右室！） | **耐力型劇烈運動**（直接加速右室擴張與猝死！） | • 🚨 **絕對禁止劇烈競技運動！**<br>• β-blocker / Sotalol / Amiodarone | 依 **ARVC 5 年風險計算機**＋CMR 右室異常評估早裝 **ICD**；頑固 VT 做心內＋心外膜電燒 |
| **`WPW 症候群`**<br>*(先天房室旁路)* | **短 PR (`< 120 ms`) ＋ `Delta 波` ＋ 寬 QRS** | 合併快速心房顫動 (`Pre-excited AF`) 經短不應期旁路 (`SPERRI ≤ 250 ms`) 下傳誘發 VF | • 併發 `AF+WPW`：**不穩即電擊；穩定用 `IV Procainamide / Ibutilide`**<br>• 🚨 **絕禁 Adenosine / BB / CCB / Digoxin / Amiodarone!** | 有症狀或無症狀高危電生理特徵 (`SPERRI ≤ 250 ms` / 多旁路 / 飛行員等職業) → **導管電燒根治 (`Class I`)** |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **🚨 陷阱**：急診來一個不規則寬 QRS 心搏過速（`HR 210–260 bpm`，QRS 忽寬忽窄），以為是「AF 併束支阻滯」，直接推 `IV Diltiazem`、`Amiodarone` 或 `Adenosine`，病人 30 秒內瞬間變成 VF！
   **✅ 正解**：這是經典的 **預激性心房顫動 (`Pre-excited AF / AF + WPW`)**！凡阻斷 AV 節的藥物（**`ABCD`: Adenosine、β-blocker、CCB、Digoxin**，以及靜脈 **Amiodarone**）都會迫使全部心房電衝動改衝向沒有減速保護的旁路，瞬間觸發 VF 猝死！正確做法：**不穩立刻同步電擊；穩定首選 `IV Procainamide` 或 `IV Ibutilide`**！
2. **🚨 陷阱**：心率整齊鎖死在 **`150 bpm`** 的規則窄 QRS 心搏過速，急診當作「竇性心搏過速」一直補水退燒卻怎麼也降不下來。
   **✅ 正解**：**「規則窄 QRS `HR ≈ 150 bpm`」永遠要第一個懷疑 `2:1 傳導心房撲動 (Atrial Flutter)`**（心房率 300 ÷ 2 = 150）！細看下壁 `II, III, aVF` 或做 Valsalva / 給一針 `Adenosine` 暫時拉開 AV 傳導，鋸齒波立刻現形！且心房撲動血栓風險等同 AF，務必依 `CHA2DS2-VA` 評估抗凝！
3. **🚨 陷阱**：68 歲陳舊性前壁 MI 病人，陣發性 AF 門診醫師開 `Flecainide` 想維持竇律；或無結構病心房撲動單吃 `Flecainide` 沒配 β-blocker。
   **✅ 正解**：兩大 `Class IC` 致命禁區：① **`CAST Trial` 鐵律**：凡具冠心病、陳舊性 MI 疤痕或 LVEF 低下，**`Flecainide / Propafenone` 絕對禁用 (`Class III: Harm`)**，會顯著拉高猝死率！② 單用 Class IC 會減慢心房撲動頻率（300 → 220），反而讓 AV 節能 **`1:1` 全部下傳**導致 HR 220 休克，必同步併用 AV 阻斷劑！
4. **🚨 陷阱**：病人發生多形性 VT（`TdP`），抽血回報血清鎂 `2.1 mg/dL`（在正常範圍內），住院醫師因此跳過不打 `MgSO4` 而改打 `Amiodarone`！
   **✅ 正解**：**`TdP`（長 QT 相關多形性 VT）第一線永遠是 `IV MgSO4 2g`（1–2 分鐘緩推），「不管血清鎂是否正常」都必須打！**（鎂離子直接阻斷 L-type Ca2+ 內流壓制 EAD！）且 **嚴禁對長 QT 型 TdP 給 `Amiodarone / Procainamide / Sotalol`**（會把 QT 拉更長越打越爆！）；反覆發作必補 `K+ > 4.5` 並用 **`Isoproterenol` 或暫時起搏器把心跳加速到 `90–110 bpm`** 縮短 QT！
5. **🚨 陷阱**：COPD 急性惡化喘到不行、心跳 `145 bpm` 不規則窄 QRS，細看每個 P 波都長得不一樣（`MAT`），急診直接安排「同步電擊轉復」並加開高劑量非選擇性 β-blocker！
   **✅ 正解**：**多灶性心房頻脈 (`MAT`)** 是異常自律性機轉（非折返！），**同步電擊完全無效**且徒增風險！首要治療是**修正低血氧、高碳酸血症、低血鉀、低血鎂與停掉過量茶鹼/支氣管擴張劑**；若仍過快首選 **`Verapamil / Diltiazem`**（或高選擇性 `Metoprolol`），絕不使用非選擇性 β-blocker 引爆氣喘痙攣！
6. **🚨 陷阱**：年輕男性發燒 `39.2°C` 來急診暈厥，ECG V1–V2 出現明顯 `Coved ST↑ ≥ 2 mm`（Brugada Type 1），誤以為是前間壁 STEMI 直接吃雙抗推去導管室，卻沒給退燒藥！
   **✅ 正解**：**發燒會讓突變鈉通道加速失活，直接把隱匿型 Brugada 逼出 Type 1 並爆發夜間 VF 猝死！** 辨識重點：侷限於 V1–V2 呈下斜穹頂狀接倒置 T 波、無其他導程鏡像 ST↓、無胸痛且常伴發燒！第一動是**積極退燒 (`Acetaminophen` + 物理降溫)**、留觀心電監測、嚴禁鈉通道阻斷劑，並評估心因性昏厥之 ICD 指徵。
7. **🚨 陷阱**：病人長期吃 `Amiodarone` 兩年，原服 `Warfarin` 與 `Digoxin` 未減量，結果 INR 飆到 `7.8` 大出血併發黃視噁心；或是出現漸進乾咳低血氧卻一直當肺炎換抗生素。
   **✅ 正解**：啟用 **`Amiodarone` 必須立刻將併服之 `Warfarin` 與 `Digoxin` 預減量 `30–50%`** 並密集追蹤 INR/濃度！此外，服 `Amiodarone` 者新發漸進呼吸困難、雙側間質浸潤且抗生素無效，必高度警覺最致命副作用 **`Amiodarone 肺毒性 (AIPT)`**（需即停藥並給全身類固醇，並留意其超長半衰期 40–60 天！）。
8. **🚨 陷阱**：75 歲病人高度 AV Block 需高比例（>80%）心室起搏，且基線 `LVEF 42%`，仍盲目裝傳統單純右心室心尖雙腔起搏器 (`RV Apical DDD`)，半年後進展成嚴重 HFrEF 反覆住院！
   **✅ 正解**：右心室心尖起搏會造成人工 LBBB 樣左右心室不同步，引發 **起搏誘發心肌病變 (`PICM`)**！依 **2023 HRS 生理性起搏指引**，預期心室起搏 **`> 20–40%`** 且 `LVEF ≤ 50%` 者，應優先選擇 **左束支區域起搏 (`LBBAP`) / 希氏束起搏 (`HBP`) 或 `CRT`**，大幅降低心衰住院與死亡率！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份／期刊） | 收案族群與對照組 | 關鍵數據與臨床定錘結論 |
| :--- | :--- | :--- |
| **`CAST`** *(NEJM 1989)* | MI 後伴無症狀心室期外收縮 (PVC)：`Class IC (Encainide / Flecainide)` vs 安慰劑 | **提早終止！** 雖然壓掉 PVC，但 Class IC 組**心律不整死亡暴增 3.6 倍、全因死亡增 2.5 倍** → 奠定 **結構性心臟病／CAD 絕對禁用 Class IC** 鐵律！ |
| **`REVERT`** *(Lancet 2015)* | 急診規則窄 QRS SVT：改良 Valsalva（吹氣後躺平抬腿 45°）vs 標準坐姿 Valsalva | 1 分鐘內成功轉復竇律 **43% vs 17%**（NNT = 4，完全免打藥！）→ 成為 SVT 第一步標準動作 |
| **`PROCAMIO`** *(Eur Heart J 2017)* | 血流動力學穩定之單形性寬 QRS VT：`IV Procainamide` vs `IV Amiodarone` | Procainamide 40 分鐘內終止率顯著勝出 (**67% vs 38%**) 且重大心臟不良事件更少 (**9% vs 41%**) → 穩定單形 VT（無重度心衰）首選 `IV Procainamide`！ |
| **`MADIT-II` / `SCD-HeFT`** *(NEJM 2002 / 2005)* | MI 後 `LVEF ≤ 30%` (`MADIT-II`)；缺血＋非缺血 `LVEF ≤ 35%` (`SCD-HeFT`)：ICD vs Amiodarone vs 安慰劑 | ICD 降全因死亡 **23–31%**；`Amiodarone` 在 SCD-HeFT 與安慰劑比**無生存獲益** → 確立 **ICD 一級預防 `Class I A`** 基石！ |
| **`DANISH`** *(NEJM 2016)* | 非缺血性 HFrEF (`LVEF ≤ 35%`, 多已裝 CRT)：一級預防 ICD vs 標準治療 | 猝死減半 (HR 0.50) 但全因死亡無整體顯著差；次組分析顯示 **`≤ 70 歲` 顯著降死亡**，高齡 >70 歲多死於非心因 → 非缺血 ICD 須個別化年齡＋CMR 疤痕評估 |
| **`VANISH` / `VANISH2`** *(NEJM 2016 / 2024)* | 缺血性心肌病變合併單形 VT：導管電燒 vs 抗心律不整藥 (`Amiodarone / Sotalol`) | **VANISH2 (`NEJM 2024`)** 證實**一線即做導管電燒**顯著優於先吃藥（死亡/VT 風暴/ICD 電擊降 25%, HR 0.75）！ |
| **`RAFF2`** *(Lancet 2020)* | 急診急性 AF：先打 `IV Procainamide` 再視需要電擊 vs 直接電擊 | 藥電整合組高達 **96%** 成功轉竇律且逾半數免麻醉直接靠 Procainamide 轉復，安全省鎮靜風險 |
| **`BLOCK-HF`** *(NEJM 2013)* | 高度 AVB 需高比例心室起搏且 `LVEF ≤ 50%`：`CRT`（雙室起搏）vs 傳統右心室起搏 | 顯著降低全因死亡、心衰急診與 LV 收縮容積惡化 (HR 0.74) → 催生 2023 HRS 生理性起搏 (`LBBAP / CRT`) 指引革新！ |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【CV-心律不整】規則窄 QRS 心搏過速如何用 `RP 間期` 區分典型 AVNRT、Orthodromic AVRT 與心房頻脈 (AT)？第一步非藥物處置 (REVERT) 為何？ :: A: 短 RP (RP < PR)：RP < 70ms（P 波藏於 QRS 內或 V1 見假 r'、下壁假 s）＝ 典型 AVNRT；RP > 70ms ＝ Orthodromic AVRT。長 RP (RP > PR) ＝ 心房頻脈 (AT) 或非典型 AVNRT。第一步為改良 Valsalva（吹氣 15 秒後瞬間躺平抬高雙腿 45°，REVERT 轉復率 43%！）。
- Q: 【CV-心律不整】不規則寬 QRS 心搏過速（疑似 `AF + WPW`）絕對禁用哪些藥物？穩定與不穩定時首選處置各為何？ :: A: 絕對禁用所有阻斷 AV 節之藥物：ABCD（Adenosine、β-blocker、CCB [Diltiazem/Verapamil]、Digoxin）以及靜脈 Amiodarone（會迫使電衝動全衝旁路瞬間誘發 VF！）。不穩定立即同步電擊；穩定首選 IV Procainamide 或 IV Ibutilide。
- Q: 【CV-心律不整】哪一類抗心律不整藥在冠心病／MI 疤痕／結構性心臟病絕對禁用（指標試驗為何）？單用治療心房撲動會造成什麼致命風險？ :: A: Class IC (Flecainide / Propafenone) 依 CAST Trial 顯著拉高死亡率，絕對禁用於任何 CAD、MI 疤痕或結構性心臟病！且單用治心房撲動會減慢心房率反而誘發危險的「1:1 房室傳導」(HR 220–300)，必合併 AV 阻斷劑。
- Q: 【CV-心律不整】心率整齊鎖死在 150 bpm 的規則窄 QRS 心搏過速最先懷疑什麼？多灶性心房頻脈 (MAT) 的 ECG 診斷標準與為何「電擊無效」？ :: A: HR 鎖在 150 bpm 首要懷疑「2:1 傳導心房撲動」(300÷2)，給 Adenosine 可揭露下壁鋸齒波（抗凝規則同 AF）。MAT 診斷為不規則窄 QRS ＋ 單一導程 ≥ 3 種不同型態 P 波（好發重度 COPD），機轉為自律性異常故電擊無效，應先矯低血氧/電解質再選 Verapamil/Metoprolol。
- Q: 【CV-心律不整】長 QT 相關多形性 VT (`TdP`) 第一線急救藥物為何（若血鎂正常還要打嗎）？反覆發作如何靠調整心跳中止？為何嚴禁打 Amiodarone？ :: A: 第一線永遠是 IV MgSO4 2g（即使血清鎂正常亦必打，直接壓制 EAD！）。反覆發作應補 K+ > 4.5 並用 Isoproterenol 或暫時起搏器將心率加速至 90–110 bpm 以縮短 QT；嚴禁對長 QT 型 TdP 打 Amiodarone / Procainamide / Sotalol（會再延長 QT 越打越爆）。
- Q: 【CV-心律不整】比較三大先天長 QT 亞型 (LQT1 / LQT2 / LQT3) 的經典誘發因子與第一線藥物？ :: A: LQT1 (KCNQ1)：運動／游泳；LQT2 (KCNH2)：突發巨響／鬧鐘／產後；LQT3 (SCN5A)：睡眠休息緩脈。全員首選非選擇性 β-blocker「Nadolol 或 Propranolol」（保護力優於 Metoprolol），LQT3 可疊加 Class IB「Mexiletine」精準縮短 QT。
- Q: 【CV-心律不整】Brugada Syndrome 唯一可確診的 ECG 型態、頭號誘發因子、絕對禁藥與電風暴急救藥為何？ :: A: 唯一確診型態為自發 Type 1：V1–V2 (或第 2/3 肋間) 穹頂狀 Coved ST↑ ≥ 2 mm 接倒置 T 波。頭號誘發因子為「發燒」（務必極積極退燒！）；絕對禁用 Class IC/鈉通道阻斷劑；電風暴急救首選「IV Isoproterenol ＋ 口服 Quinidine」。
- Q: 【CV-心律不整】CPVT 與 ARVC 的經典 ECG 特徵與絕對生活禁忌分別為何？ :: A: CPVT (RYR2)：靜止 ECG 正常，運動誘發「雙向性 VT (Bidirectional VT)」，首選 Nadolol + Flecainide，禁競技運動；ARVC (橋粒蛋白)：V1–V3 T 倒置 ＋ QRS 終點「Epsilon 波」＋ LBBB 型 VT，絕對禁止劇烈耐力運動（加速右室擴張猝死）並依 CMR/風險評分裝 ICD。
- Q: 【CV-心律不整】Amiodarone 最致命器官毒性、常規追蹤項目與兩大必預減量 30–50% 的併服藥物為何？與 Sotalol / Dofetilide 相比誰腎衰免調量？ :: A: 最致命為「肺纖維化／間質肺毒性 (AIPT)」，需定期追 TSH、AST/ALT、CXR/PFT；啟用 Amiodarone 必須將併服之「Warfarin」與「Digoxin」立刻減量 30–50%！Amiodarone 腎衰/洗腎完全免調量且 TdP <1%；反之 Sotalol (CrCl<40 禁) 與 Dofetilide (CrCl<20 禁) 高度經腎排泄且具高 TdP 風險。
- Q: 【CV-心律不整】ICD 一級預防的黃金 LVEF 與等待時間切點？2023 HRS 生理性起搏 (CSP / LBBAP) 對需高比例心室起搏病人的建議？ :: A: 一級預防：缺血性須於 MI 後 ≥ 40 天（再灌流後 ≥ 90 天）經最佳 GDMT 仍 LVEF ≤ 35% (NYHA II–III) 或 ≤ 30% (NYHA I)；非缺血須 GDMT 滿 3 個月仍 LVEF ≤ 35% (結合年齡 ≤70 與 CMR 疤痕/高危基因評估)。預期心室起搏 > 20–40% 且 LVEF ≤ 50% 者，2023 HRS 優先推薦 LBBAP / HBP 或 CRT 以預防起搏誘發心肌病變 (PICM)。
