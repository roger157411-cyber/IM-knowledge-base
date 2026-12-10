---
type: disease
subspecialty: CV
aliases:
  - ECMO
  - VA-ECMO
  - VV-ECMO
  - IABP
  - Impella
  - ECPELLA
  - MCS
  - Cardiogenic Shock
  - SCAI Shock
  - Harlequin Syndrome
  - 葉克膜
  - 主動脈氣球幫浦
  - 心因性休克
tags:
  - board/high-yield
  - on-call
  - CV
  - CCU
  - senior-im
  - gold-standard
guideline_version: "2025 ACC/AHA ACS, 2025 ACC Cardiogenic Shock Consensus, ELSO Guidelines, DanGer Shock & ECLS-SHOCK"
style_version: "pocket-im-v2-gold"
review_status: gold
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：短期機械循環輔助（Impella CP vs VA-ECMO vs IABP vs VV-ECMO）血動效應、實證與禁忌比較表"
  - "表 5B：周圍型 VA-ECMO 三大致命生理併發症與管路急症 30 秒排錯表"
  - "表 6A：SCAI 心因性休克 A–E 分期與 IABP 四大 Timing Error 鑑別表"
---

# CCU 核心：ECMO、IABP、Impella 與心因性休克全解析 (MCS / SCAI Shock)

> **一頁總綱**：**2025 ACC/AHA ACS 與 2025 ACC 心因性休克共識**引爆 MCS 大洗牌——精選非昏迷 STEMI 心因性休克 **`Impella CP` 升格 Class IIa (`DanGer Shock` 降 180d 死亡 12.7%、10 年 HR 0.70)**，而**常規早期 `VA-ECMO` (`ECLS-SHOCK`) 與 `IABP` (`IABP-SHOCK II`) 均降為 Class III (No Benefit)**！周圍型 VA-ECMO 每日查房必盯三大致命併發症：**南北症候群（必裝右手 A-line＋SpO2!）、LV 過度擴張（脈壓 `< 10–15` → Unloading/ECPELLA）、下肢缺血（常規接 DPC 6–8 Fr）**！

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 SCAI 心因性休克 A–E 分期（CCU 每日交班共通語言）
| SCAI 分期 | 精確 Cut-off 與血流動力學特徵 | CCU 核心行動 |
| :--- | :--- | :--- |
| **Stage A (At risk)** | 尚無休克徵象，但高危（大片前壁 STEMI、慢性失代償心衰） | 密監測、避免過量 BB 或過度降壓 |
| **Stage B (Beginning)** | 低血壓（`SBP < 90` / `MAP < 60`）或心搏過速，**尚無組織低灌流**（`Lactate` 正常） | 找病因、備 A-line 與床邊 TTE |
| **Stage C (Classic)** | **出現組織低灌流**（`Lactate > 2.0`、少尿 `< 30 mL/h`、四肢濕冷、意識變差；**`CI < 2.2`, `PCWP > 15`, `CPO < 0.6 W`**），需單一升壓／強心劑 | **首選 `Norepinephrine`**、早置 PAC 評估雙心室表型、啟動 **Shock Team** |
| **Stage D (Deteriorating)** | 初始治療無反應或惡化，需疊加多種升壓劑或升級機械支持 | **黃金 tMCS 介入評估期**（勿等到不可逆多重器官衰竭！） |
| **Stage E (Extremis)** | 頑固休克、嚴重酸中毒（`pH < 7.2`, `Lactate > 5–8`）、持續 CPR / 瀕死 | 評估 **`VA-ECMO / ECPR`**（限可逆病因＋高品質 CPR）或安寧討論 |

### 1.2 VV-ECMO 啟動 (`EOLIA`) ＆ VA-ECMO 脫離 (`Weaning Trial`) 精確切點
- **VV-ECMO 啟動門檻 (`EOLIA` — 最佳肺保護＋俯臥後符合任一)**：① `P/F < 50 mmHg` `> 3h`；② `P/F < 80 mmHg` `> 6h`；③ `pH < 7.25` 併 `PaCO2 ≥ 60 mmHg` `> 6h`。
- **VA-ECMO 脫離心超黃金五指標（流速緩降至 `1.0–1.5 L/min` 觀察 15–30 分鐘；勿長期 `< 1 L/min` 防結栓！）**：
  1. **`LVEF ≥ 20–25%`** 且主動脈瓣每下穩定開啟；
  2. **`LVOT VTI ≥ 10–12 cm`**（最核心前向心搏出指標！）；
  3. **二尖瓣外側環 `TDI S' ≥ 6 cm/s`**；
  4. **右心功能足夠**：**`TAPSE ≥ 19 mm`**（或 `RVEF ≥ 25%`）、RV 無擴大；
  5. 低量升壓劑下 **`MAP ≥ 60–65 mmHg`**、CVP 未暴升、Mixing point 退至降主動脈。

---

## §2. 病因、誘因與病生理分型（ECMO 參數調控與逆行血流）

- **ECMO 兩大調控口訣（絕不可搞混！）**：
  - **氧合 (`PaO2 / SaO2`)** → 主要由 **ECMO 血流速 (`Blood Flow L/min`, 調 `RPM`)** 與氧合器 `FiO2 (1.0)` 決定。
  - **二氧化碳清除 (`PaCO2 / pH`)** → 主要由 **吹氣流速 (`Sweep Gas Flow L/min`)** 決定（🚨 **慢性高碳酸血症剛上機禁一次拉高 Sweep 讓 `PaCO2` 崩跌** → 腦血管劇烈收縮誘發 **ICH 顱內出血**！）。
- **VV-ECMO 低血氧頭號陷阱：再循環 (`Recirculation`)**：回輸管含氧血被直接吸回引流管 → **引流管血色變鮮紅**、**`Pre-oxygenator SpO2 > 75%` 且逼近 `SaO2`**、調高 RPM 反而血氧更差！解法：拉開兩管尖端距離（`≥ 10–15 cm`）、暫降過高 RPM。
- **周圍型 VA-ECMO 逆行血流兩大生理代價**：① 股動脈逆行血與自體左心缺氧血於主動脈弓形成 **Mixing Point (Watershed)** → **南北症候群 (`Harlequin`)**；② 逆行高壓大幅拉升 **LV Afterload** → 衰弱左室推不開主動脈瓣 → **LV 過度擴張、肺水腫與左室血栓**！

---

## §3. 臨床表現與分步 Workup 順序（Shock Team ＆ 每日 ECMO 巡房）

### Step 1｜立即床邊評估（0–15 min）
1. **SCAI 分期＋A-line / 乳酸 / 床邊 TTE**：確認休克表型（左心 / 右心 / 雙心室 / 機械併發症）、立即排除 **中重度 AR 與主動脈剝離**（IABP 與 VA-ECMO 共同絕對禁忌！）。
2. **VA-ECMO 每日必查四件組**：① **右手橈動脈 A-line ＋ 右手 `SpO2`**（抓 Harlequin！）；② A-line **脈壓差 (`PP < 10–15` = LV Distension 紅旗！)**；③ **雙下肢 `NIRS (rSO2 < 50%` 或雙側差 `> 15–20%`) ＋ 每小時 Doppler 足背脈搏**；④ 管路是否抖動 (`Chattering`) 與跨膜壓差 `ΔP`。

### Step 2｜核心實驗室與管路監測（1–24 h）
1. **抗凝與溶血監測**：`aPTT`（目標 `1.5–2×`）或 **`Anti-Xa 0.3–0.7 IU/mL`**（較不受發炎/肝病干擾）；尿變茶色立即查 **`Plasma free Hb`、`LDH (> 1,000)`、`Haptoglobin ↓`、`K+`**。
2. **氧合器效能**：當跨膜壓差 `ΔP = P_pre − P_post` 攀升或血氧掉 → 抽 **`Post-oxygenator ABG`**（正常 `PaO2 > 300–400 mmHg`；若 **`< 150–200 mmHg`**＋D-dimer 升/PLT 掉＝**氧合膜血栓，立即換迴路！**）。

### Step 3｜進階血流動力學與 Unloading 評估（> 24 h）
1. **早置 PAC（2025 ACC 共識）**：算 **`CPO < 0.6 W`** 與 **`PAPi < 0.9`** 精準區分孤立 LV 衰（首選 `Impella CP`）vs 雙心室／嚴重低血氧（首選 `VA-ECMO`）vs 孤立 RV 衰（降 PVR / `Impella RP` / `ProtekDuo`）。
2. **LV 擴張階梯卸載**：降至最低維持流速＋降 `MAP 60–70`＋低量 Inotrope＋利尿 → 無效加 `IABP` → 重度升級 **`ECPELLA` (`VA-ECMO + Impella`)** 或經中隔 LA Vent。

---

## §4. 風險分層與處置決策樹（附雙全景視覺圖解）

<figure class="diagram-card">
<svg viewBox="0 0 900 310" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="周圍型 VA-ECMO 南北症候群與 ECPELLA 左心室卸載機轉圖解">
  <rect x="0" y="0" width="900" height="310" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 周圍型 VA-ECMO 逆行血流、南北症候群 (Harlequin) ＆ ECPELLA 左室減壓圖解</text>
  <g transform="translate(16,38)">
    <rect width="426" height="256" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="21" font-size="12.5" font-weight="700" fill="var(--error, #dc2626)">① 南北症候群 (Harlequin / Differential Hypoxemia)</text>
    <path d="M 122 152 C 122 68, 246 68, 246 142 L 246 232" fill="none" stroke="var(--muted-foreground, #64748b)" stroke-width="18" stroke-linecap="round"/>
    <path d="M 122 152 C 122 82, 198 78, 224 102" fill="none" stroke="var(--primary, #2563eb)" stroke-width="10" stroke-linecap="round"/>
    <path d="M 246 232 L 246 132 C 246 116, 238 108, 228 104" fill="none" stroke="var(--error, #dc2626)" stroke-width="10" stroke-linecap="round"/>
    <line x1="154" y1="84" x2="136" y2="44" stroke="var(--primary, #2563eb)" stroke-width="6" stroke-linecap="round"/>
    <line x1="184" y1="80" x2="184" y2="42" stroke="var(--primary, #2563eb)" stroke-width="5" stroke-linecap="round"/>
    <line x1="212" y1="86" x2="226" y2="46" stroke="var(--warning, #d97706)" stroke-width="5" stroke-linecap="round"/>
    <ellipse cx="116" cy="182" rx="34" ry="26" fill="var(--card, #ffffff)" stroke="var(--primary, #2563eb)" stroke-width="3"/>
    <text x="90" y="186" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">LV 缺氧血</text>
    <circle cx="230" cy="108" r="11" fill="var(--warning, #d97706)" fill-opacity="0.85"/>
    <text x="248" y="108" font-size="11" font-weight="700" fill="var(--warning, #d97706)">Mixing Point (交界)</text>
    <text x="16" y="42" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">🚨 右手 SpO2 80%（代表腦＆冠脈缺氧！）</text>
    <text x="262" y="188" font-size="11" font-weight="700" fill="var(--error, #dc2626)">⬆ 股動脈逆行高氧血</text>
    <text x="262" y="206" font-size="11" fill="var(--foreground, #0f172a)">下肢 SpO2 100%（假安全！）</text>
    <text x="14" y="242" font-size="11" fill="var(--foreground, #0f172a)">對策：優化呼吸器/利尿 → 頑固改 V-AV ECMO 回輸右房！</text>
  </g>
  <g transform="translate(458,38)">
    <rect width="426" height="256" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="21" font-size="12.5" font-weight="700" fill="var(--primary, #2563eb)">② LV 過度擴張危機 (脈壓 &lt;10 mmHg) ＆ ECPELLA 卸載</text>
    <ellipse cx="132" cy="146" rx="58" ry="48" fill="var(--card, #ffffff)" stroke="var(--error, #dc2626)" stroke-width="3"/>
    <text x="86" y="142" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">脹大 LV (高 LVEDP)</text>
    <text x="86" y="160" font-size="10.5" fill="var(--muted-foreground, #64748b)">AV 打不開 → 血栓/肺水腫</text>
    <path d="M 148 134 C 186 96, 236 96, 276 124" fill="none" stroke="var(--success, #16a34a)" stroke-width="6" stroke-linecap="round"/>
    <text x="176" y="86" font-size="11.5" font-weight="800" fill="var(--success, #16a34a)">Impella 跨瓣抽血卸載 (ECPELLA)</text>
    <text x="208" y="156" font-size="11" font-weight="700" fill="var(--error, #dc2626)">⬅ VA-ECMO 高後負荷頂住 AV</text>
    <text x="208" y="182" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">➕ 股動脈必接 DPC (6–8Fr) 保下肢</text>
    <text x="14" y="222" font-size="11" fill="var(--foreground, #0f172a)">• 紅旗：A-line 成平線 (PP &lt;10–15)、PCWP 飆高、LV Smoke</text>
    <text x="14" y="242" font-size="11" fill="var(--foreground, #0f172a)">• 卸載階梯：降流速 + Inotrope → IABP → Impella / LA Vent</text>
  </g>
</svg>
</figure>

---

## §5. 核心裝置與抗凝／排錯比較表（使用時機・優缺點・禁忌症全展開）

### 表 5A｜四大短期機械循環輔助 (`tMCS`) 比較表（2025 ACC/AHA 最新指引）

| 裝置與流量支持 | 血流動力學效應（前／後負荷） | 最適臨床時機（When to Start） | 核心優勢與實證（Pros） | 缺點、併發症與絕對禁忌（Cons & Contraindications） |
| :--- | :--- | :--- | :--- | :--- |
| **`Impella CP / 5.5`**<br>*(3.5–5.5 L/min)* | 主動抽 LV 血打入升主動脈 → **直接卸載 LV (`↓ LVEDP`, `↓ MVO2`)** | • **精選非昏迷 STEMI-CS (Class IIa)**<br>• 孤立 LV 衰竭、**`ECPELLA` 卸載** | **`DanGer Shock` (NEJM 2024 & ESC 2025 10y)**：降 180d 死亡 **12.7% (`NNT ≈ 8`)**、10 年 `HR 0.70`！ | • 高大出血、肢體缺血、溶血、洗腎率<br>• 🚨 **絕對禁忌：機械主動脈瓣、LV 血栓、中重度 AR、重度 AS、VSR！** |
| **`VA-ECMO`**<br>*(4–6 L/min)* | 全心肺雙心室支持＋完整氣體交換；⚠️ **股動脈逆行血流大幅 `↑ LV Afterload`！** | • **雙心室衰竭**、心肺雙衰（併重度低血氧）、頑固 VT/VF 風暴、**`ECPR`** | 唯一能同時救雙心室＋重度低血氧的終極床邊平台；可快速股動靜脈置管 | • **`ECLS-SHOCK`**：AMI-CS **常規早期置放 Class III (No Benefit)**！<br>• 南北症候群、LV 擴張、下肢缺血（必接 DPC）、AvWS 出血<br>• 🚨 **絕對禁忌：主動脈剝離、中重度 AR！** |
| **`IABP`**<br>*(僅增 CO ~0.5 L/min)* | 舒張充氣 `↑ 冠脈灌流`；收縮前放氣微 `↓ Afterload` | • **AMI 機械併發症（急性重度 MR、VSR）**<br>• 高危 PCI、VA-ECMO 輕度 Unloading | 管徑小 (7.5–8 Fr)、置放快、併發症最少 | • **`IABP-SHOCK II`**：AMI-CS 常規使用 **Class III (No Benefit)**<br>• 🚨 **絕對禁忌：中重度 AR、主動脈剝離！** |
| **`VV-ECMO`**<br>*(3–6 L/min — **無心輸出支持!**)* | 純氣體交換（氧合＋清 CO2），讓肺走 **Ultra-protective Lung Rest** (`VT 2–4 mL/kg`, `DP < 15`) | • 重度 ARDS 達 **`EOLIA`** 門檻且心臟功能完整 | 顯著降低呼吸器相關肺損傷 (`VILI`)；嚴重出血時高流速 (`> 3.5 L/min`) 可短期無抗凝運行 | • 不提供任何血壓／心輸出量支持<br>• 陷阱：**再循環 (`Recirculation`)**、快速洗掉 CO2 致 **ICH**！ |

### 表 5B｜ECMO 抗凝選藥 ＆ 值班管路急症 30 秒排錯表

| 急症／情境 | 背後真正原因與監測指標 | CCU 立即處置順序（防誤操作！） |
| :--- | :--- | :--- |
| **管路劇烈抖動 (`Chattering / Suck-down`) ＋流速驟降** | 引流管負壓過大吸扁靜脈壁：① 低血容積/出血；② **心包填塞**；③ **張力性氣胸**；④ 腹壓高/管移位 | **① 立刻調降 `RPM` 止抖**（防劇烈溶血！）；**② 給 `250–500 mL` 輸液試驗**；**③ 床邊 POCUS 排 Tamponade / 氣胸**＋照 CXR 看管尖 |
| **南北症候群 (`Harlequin`)**：右手 `SpO2 80%`、腳 `100%` | 自體心臟恢復但肺水腫 → 缺氧血直灌冠脈與大腦 | ① 優化呼吸器（升 `FiO2/PEEP`、抽痰、利尿）；② 暫升流速推高 Mixing point；③ 頑固改 **`V-AV ECMO`** 或腋動脈/中心插管 |
| **跨膜壓差 `ΔP` 攀升＋血氧變差** | **氧合膜血栓阻塞**（`Post-oxy PaO2 < 150–200`、D-dimer 升、PLT 掉） | 立即備妥新迴路**更換氧合膜** |
| **ECMO 抗凝選藥：`UFH` vs `Bivalirudin`** | 接觸活化凝血 ＋ 高剪力消耗大分子 vWF (**Acquired vWS** 致出血) | 常規 **`UFH`**（追 `Anti-Xa 0.3–0.7` 勝 aPTT）；疑 **HIT** 或 Heparin 阻抗改直接凝血酶抑制劑 **`Bivalirudin`**（無需 AT-III！） |

---

## §6. 診斷／波形鑑別比較表：IABP 四大 Timing Error（附 1:2 標準波形圖解）

- **理想時序（看 A-line 波形，非只看 ECG！）**：**充氣**精準落在 **Dicrotic notch** 成尖 V → 舒張增壓高於未輔助收縮壓；**放氣**在下次收縮前瞬間 → **`AEDP` 低於 `UEDP 5–15 mmHg`**。

| 四大 Timing Error | A-line 波形特徵 | 血流動力學危害（內專＆CCU 必考！） |
| :--- | :--- | :--- |
| **1. 過早充氣 (`Early Inflation`)** 🚨*最危險!* | 充氣點在 Dicrotic notch **之前**，直接疊在收縮峰上 | 強迫主動脈瓣早關 → **後負荷劇增、心肌耗氧暴升、SV 驟降、惡化 AR/肺水腫！** |
| **2. 過晚充氣 (`Late Inflation`)** | 充氣點明顯晚於 Dicrotic notch，中間呈寬 U 型谷 | 舒張增壓不足 → 冠脈灌流增益大打折扣 |
| **3. 過早放氣 (`Early Deflation`)** | 放氣過早急墜後又回彈，AEDP 未低於 UEDP | 誘發**冠脈逆向竊血 (`Retrograde flow`)** 致心絞痛，且喪失降後負荷效益 |
| **4. 過晚放氣 (`Late Deflation`)** 🚨*最危險!* | 收縮開閥時氣球尚未放完；**`AEDP ≥ UEDP`**，下次收縮峰上升緩慢變矮 | 左心頂著膨脹氣球射血 → **後負荷與耗氧劇增、心輸出量暴跌！** |

<figure class="diagram-card">
<svg viewBox="0 0 900 280" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="IABP 1:2 反搏標準波形與致命時序錯誤圖解">
  <rect x="0" y="0" width="900" height="280" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 IABP 1:2 主動脈氣球反搏標準 A-line 波形 ＆ 兩大致命時序錯誤對照圖</text>
  <g transform="translate(16,38)">
    <rect width="464" height="226" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="21" font-size="12.5" font-weight="700" fill="var(--success, #16a34a)">✅ 理想 1:2 反搏波形（重搏切跡充氣 V 點 ＋ AEDP 下降）</text>
    <path d="M 24 166 L 56 64 L 78 106 L 86 98 L 122 166 L 154 64 L 172 102 L 198 34 L 246 192 L 276 82 L 298 116 L 306 108 L 352 166 L 384 64 L 402 102 L 426 34 L 448 166" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.7" stroke-linejoin="round"/>
    <circle cx="172" cy="102" r="4" fill="var(--error, #dc2626)"/>
    <circle cx="246" cy="192" r="4" fill="var(--success, #16a34a)"/>
    <text x="26" y="56" font-size="10.5" font-weight="700" fill="var(--muted-foreground, #64748b)">未輔助收縮峰</text>
    <text x="148" y="28" font-size="11" font-weight="800" fill="var(--error, #dc2626)">舒張增壓峰 (↑冠脈灌流!)</text>
    <text x="118" y="122" font-size="10" font-weight="700" fill="var(--error, #dc2626)">切跡 V 點充氣</text>
    <text x="254" y="76" font-size="10.5" font-weight="700" fill="var(--success, #16a34a)">輔助後收縮壓↓</text>
    <text x="192" y="212" font-size="10.5" font-weight="800" fill="var(--success, #16a34a)">AEDP 顯著低於 UEDP (↓後負荷!)</text>
  </g>
  <g transform="translate(494,38)">
    <rect width="390" height="106" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">🚨 致命錯誤 ① 過早充氣 Early Inflation</text>
    <path d="M 18 84 L 46 44 L 64 62 L 88 26 L 136 90 L 164 52 L 204 84" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.5" stroke-linejoin="round"/>
    <circle cx="56" cy="54" r="4" fill="var(--error, #dc2626)"/>
    <text x="146" y="44" font-size="11" font-weight="700" fill="var(--error, #dc2626)">切跡「前」充氣 → 強迫 AV 早關！</text>
    <text x="146" y="64" font-size="10.5" fill="var(--foreground, #0f172a)">後負荷與耗氧暴增、SV 驟降、惡化 AR/肺水腫</text>
    <text x="146" y="84" font-size="10.5" font-weight="700" fill="var(--muted-foreground, #64748b)">禁忌：中重度 AR、主動脈剝離絕對禁放 IABP！</text>
  </g>
  <g transform="translate(494,158)">
    <rect width="390" height="106" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">🚨 致命錯誤 ② 過晚放氣 Late Deflation</text>
    <path d="M 18 82 L 46 42 L 62 60 L 86 28 L 126 70 L 162 56 L 204 84" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.6" stroke-linejoin="round"/>
    <circle cx="126" cy="70" r="4" fill="var(--error, #dc2626)"/>
    <text x="144" y="44" font-size="11" font-weight="700" fill="var(--error, #dc2626)">AEDP ≥ UEDP（收縮時氣球未放完！）</text>
    <text x="144" y="64" font-size="10.5" fill="var(--foreground, #0f172a)">左心頂著膨脹氣球射血 → 後負荷與耗氧劇增！</text>
    <text x="144" y="84" font-size="10.5" fill="var(--muted-foreground, #64748b)">（註：過早放氣則產生冠脈逆向竊血心絞痛）</text>
  </g>
</svg>
</figure>

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：周圍型 VA-ECMO 把 A-line 與血氧夾裝在左手或腳上，看到 `SpO2 100%` 以為病人很安全。**
   - `✅ 正解`：下肢與左手常灌的是股動脈逆行高氧血！**必裝「右手橈動脈 A-line ＋ 右手 `SpO2`」**，才能第一時間抓到讓冠脈與大腦缺氧致死的**南北症候群 (`Harlequin`)**。
2. **`🚨 陷阱`：ECMO 管路劇烈抖動 (`Chattering`) 流速往下掉，直覺把 `RPM` 越轉越高想把流速救回來。**
   - `✅ 正解`：拉高 RPM 只會讓負壓爆表、靜脈壁吸得更死並引爆致命溶血！正確第一步是**立刻降 `RPM` 止抖** → 給液試驗 → 立刻 POCUS 排除 Tamponade 與氣胸！
3. **`🚨 陷阱`：重度高碳酸血症 ARDS (`PaCO2 90 mmHg`) 剛上 VV-ECMO，把 `Sweep Gas` 一次開高瞬間把 `PaCO2` 洗到 `40`。**
   - `✅ 正解`：`PaCO2` 劇降會引發腦血管強烈收縮與缺血再灌流致**致命性顱內出血 (`ICH`)**！起始低 Sweep 緩慢修正（首 24h 降幅 `< 50%`）。
4. **`🚨 陷阱`：VA-ECMO 上機後見 A-line 變平線 (`PP < 10 mmHg`)，覺得「機器有在跑 MAP 70 很穩」不處理。**
   - `✅ 正解`：平線代表**主動脈瓣完全打不開**！左室血液淤積將引發**猛爆肺水腫與左室巨大血栓**，必立刻降流速／降 MAP／加 Inotrope，無效立即加 **IABP 或 `Impella` (`ECPELLA`) 卸載**！
5. **`🚨 陷阱`：AMI-CS 病人沒先做床邊 TTE 排除中重度 AR 或 LV 血栓，就急送裝 `Impella` 或 `IABP`。**
   - `✅ 正解`：中重度 AR 禁用 IABP/VA-ECMO/Impella；LV 血栓與機械主動脈瓣絕對禁用 Impella（會絞碎血栓致大中風或卡死瓣膜！）。
6. **`🚨 陷阱`：VV-ECMO 血氧掉到 82%，看到引流管血是鮮紅色還一直調高 `RPM`。**
   - `✅ 正解`：引流管變鮮紅且 `Pre-oxy SpO2 > 75%` 是**再循環 (`Recirculation`)**鐵證！調高 RPM 只會讓再循環更嚴重，應照 CXR 拉開兩管距離（`≥ 10–15 cm`）並暫降過高 RPM。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`DanGer Shock`** (NEJM 2024 / ESC 2025) | 非昏迷 STEMI 心因性休克 | `Impella CP` vs 常規 | 180d 死亡 **`45.8% vs 58.5%` (`NNT ≈ 8`)**；10 年 **`HR 0.70`** | **2025 ACC/AHA 將 Impella CP 升格 Class IIa！** |
| **`ECLS-SHOCK`** (NEJM 2023) | AMI 心因性休克 | 常規早期 `VA-ECMO` vs 藥物 | 30d 死亡 **`47.8% vs 49.0%`（無差）**，大出血/肢缺血倍增 | **2025 ACC/AHA 將常規 VA-ECMO 降為 Class III** |
| **`IABP-SHOCK II`** (2012) | AMI 心因性休克 | 常規 `IABP` vs 藥物 | 30d 死亡 **39.7% vs 41.3%**（無差） | IABP 退出常規 AMI-CS，保留給機械併發症 (MR/VSR) |
| **`CULPRIT-SHOCK`** (2017) | 多支血管 AMI-CS | 只通罪犯血管 vs 立即多支 PCI | 30d 死亡/洗腎 **`45.9% vs 55.4%`** | 休克當下**嚴禁通非罪犯血管 (Class III: Harm)** |
| **`EOLIA`** (NEJM 2018) | 極重度 ARDS | 早期 `VV-ECMO` vs 肺保護通氣 | 60d 死亡 **35% vs 46%**（對照組 28% 跨組救援） | 確立全球 `VV-ECMO` 三大標準啟動切點 |
| **`ARREST` / `INCEPTION`** | 院外頑固 VF 心跳停止 | 高度整合 `ECPR` vs 標準 ACLS | `ARREST` 存活出院 **43% vs 7%**（取決於低血流時間 `< 60m`！） | ECPR 僅在高度專精體系與可逆病因具明確獲益 |

---

## 🃏 內專與 CCU 實戰閃卡 (Anki Export Ready)
- Q: 【CCU-2025新制】依據 2025 ACC/AHA ACS 指引與 DanGer Shock / ECLS-SHOCK 試驗，對急性心肌梗塞併心因性休克 (AMI-CS)，Impella CP 與常規 VA-ECMO / IABP 的建議等級有何截然不同？ :: A: Impella CP 於精選非昏迷 STEMI-CS 升格為 Class IIa（DanGer Shock 降 180d 死亡 12.7%，10 年追蹤 HR 0.70）；常規使用 VA-ECMO (ECLS-SHOCK) 與常規 IABP (IABP-SHOCK II) 均降為 Class III (No Benefit)，IABP 保留於急性 MR/VSR 機械併發症，VA-ECMO 保留於雙心室衰竭、頑固低血氧或 ECPR。
- Q: 【CCU-ECMO】周圍型 VA-ECMO 病人為何必須把 A-line 與 SpO2 裝在「右手 (Right radial)」？當右手 SpO2 掉到 82%、右腳 100% 時是什麼現象？如何處理？ :: A: 監測「南北症候群 (Harlequin / Differential Hypoxemia)」——自體左心恢復跳動但肺部病變致缺氧血直灌冠脈與右側頭臂動脈 (大腦)。處置：先優化呼吸器/PEEP/利尿去肺水腫、暫升流速將 Mixing point 上推；頑固者升級為 V-AV ECMO 或中心插管。
- Q: 【CCU-ECMO】周圍型 VA-ECMO 病人出現 A-line 脈壓差 < 10 mmHg 成一直線、PCWP 升至 24、粉紅泡沫痰與心超見主動脈瓣不開，最關鍵病生理與處置為何？ :: A: 逆行血流大幅增加 LV afterload 導致「左心室過度擴張 (LV Distension)」與肺水腫/左室血栓風險！處置：降至最低維持流速、降 MAP 至 60–70、加低劑量 Inotrope 與利尿，無效時立即啟動機械 LV Unloading（加 IABP 或升級 ECPELLA [VA-ECMO + Impella]）。
- Q: 【CCU-ECMO】VA-ECMO 的「血流速 (Blood Flow)」與「吹氣流速 (Sweep Gas)」分別主要控制 ABG 的哪個數值？管路劇烈抖動 (Chattering) 時第一步該做什麼？ :: A: 血流速主要控制氧合 (PaO2) 與器官灌流；吹氣流速 (Sweep) 主要控制 CO2 清除 (PaCO2)。管路抖動代表引流負壓過大（低血容積/Tamponade/氣胸/管移位），第一步立即調降 RPM 止抖、給液試驗並立刻做床邊 POCUS 找原因。
- Q: 【CCU-ECMO】VA-ECMO 進行脫離試驗（Weaning trial 降至 1.0–1.5 L/min）時，心超預測可成功拔管的三大左心關鍵數據切點為何？ :: A: 1. LVEF ≥ 20–25%（且主動脈瓣穩定開啟）；2. LVOT VTI ≥ 10–12 cm；3. 二尖瓣外側環 TDI S' ≥ 6 cm/s（同時需確認右心功能足夠如 TAPSE ≥ 19 mm）。
- Q: 【CCU-IABP】IABP 四大時序錯誤中，哪兩種最危險會直接導致左心後負荷暴增與心肌耗氧大增？IABP 與 VA-ECMO 共同的兩大絕對禁忌症為何？ :: A: 「過早充氣 (Early Inflation，在 Dicrotic notch 前充氣)」與「過晚放氣 (Late Deflation，收縮期開始時氣球未放氣，AEDP ≥ Unassisted EDP)」最危險！共同絕對禁忌症為「中重度主動脈瓣逆流 (AR)」與「主動脈剝離 (Aortic dissection)」。

---
**關聯筆記**：[[CCU_Hemodynamics_Aline]] ｜ [[ACS_STEMI_NSTEMI]] ｜ [[Heart_Failure_HFrEF]] ｜ [[Valvular_Heart_Disease]] ｜ [[_CV_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
