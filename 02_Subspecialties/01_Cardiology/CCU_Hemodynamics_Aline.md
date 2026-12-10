---
type: disease
subspecialty: CV
aliases:
  - A-line
  - Arterial Line
  - Square Wave Test
  - Fast Flush Test
  - Overdamping
  - Underdamping
  - PPV
  - CVP
  - Swan-Ganz
  - PAC
  - CPO
  - PAPi
  - 動脈導管判讀
  - 血流動力學監測
  - 中心靜脈壓波形
tags:
  - board/high-yield
  - on-call
  - CV
  - CCU
  - senior-im
  - gold-standard
guideline_version: "2025 ACC Cardiogenic Shock Consensus, DOREMI, SOAP II, OptimaCC & ICU Hemodynamics Standards"
style_version: "pocket-im-v2-gold"
review_status: gold
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：CCU 升壓劑與強心劑（NE / Vasopressin / Dobutamine / Milrinone / Epinephrine / Phenylephrine）比較表"
  - "表 6A：A-line 方波阻尼測試 ＆ 六大病理脈搏波形鑑別表"
  - "表 6B：CVP 五大病理波形 ＆ 四大休克 PAC 血流動力學指紋表"
---

# CCU 核心：A-line 波形判讀、CVP、Swan-Ganz PAC 與休克血流動力學

> **一頁總綱**：看 CCU 血壓前先做 **方波測試 (`Square Wave Test`)**——無論 Overdamped 或 Underdamped，**`MAP` 始終最準**；換能器每低 `10 cm` 假性高估 **`+7.4 mmHg`**；高劑量升壓劑警覺**橈動脈假性低血壓 (`Radial-to-Femoral Gradient 10–30 mmHg`)**。動態輸液指標 **`PPV ≥ 12–13%`** 必同時滿足五大嚴格前提（AF 與右心衰完全失效！）；CVP 秒分 **Tamponade（深 x、y 消失）vs Constrictive（陡 x+y W 型）**；PAC 必算 **`CPO < 0.6 W`** 與 **`PAPi < 0.9`**；心因性休克第一線升壓劑為 **`Norepinephrine`**！

---

## §1. 定義、分類與具體診斷 Cut-off

- **A-line 歸零與誤差切點**：
  - 靜水壓基準點 (`Phlebostatic axis`)：**第 4 肋間 × 腋中線（右心房水平）**。
  - **系統誤差公式**：換能器每低 `10 cm` → 讀數**假性高估 `+7.4 mmHg`**；每高 `10 cm` → **假性低估 `−7.4 mmHg`**。
- **動態輸液反應切點**：`PPV = (PPmax − PPmin) / PPmean × 100%` **`≥ 12–13%`**（或 `SVV ≥ 12–13%`）＝ Fluid Responsive；低潮氣容積 (`6 mL/kg`) 時做 **Tidal Volume Challenge**（暫調 `8 mL/kg` 1 分鐘，PPV 絕對上升 **`≥ 3.5%`** ＝ 陽性）。
- **Swan-Ganz PAC 正常值與心因性休克危急切點（2025 ACC 共識）**：
  - `CVP / RAP`：`2–6 mmHg`（`> 12–15` 腎靜脈充血壓垮 GFR）｜ `PCWP`：`6–12 mmHg`（`> 15–18` 肺充血）｜ `CI`：`2.5–4.0 L/min/m²`（`< 2.2` 低心輸出）｜ `SVR`：`800–1,200 dyn·s/cm⁵` ｜ `PVR`：`< 2 Wood Units` ｜ `SvO2`：`65–75%`（`< 60%` 組織氧攝取過度）。
  - **三大進階必算公式**：
    1. **`CPO (Watts)`** $= \frac{\text{MAP} \times \text{CO}}{451}$（正常 `~1.0 W`；**`< 0.6 W` 為心因性休克院內死亡最強預測指標 → 立即評估 tMCS！**）。
    2. **`PAPi`** $= \frac{\text{PASP} - \text{PADP}}{\text{RAP}}$（**`< 0.9`** [下壁 MI] 或 **`< 1.85`** [LVAD 術前] 預測**重度右心衰竭**！）。
    3. **Fick 心輸出量**：$\text{CO} = \frac{\text{VO}_2}{1.34 \times \text{Hb} \times (\text{SaO}_2 - \text{SvO}_2) \times 10}$；$\text{SVR} = \frac{(\text{MAP}-\text{CVP}) \times 80}{\text{CO}}$；$\text{PVR} = \frac{\text{mPAP}-\text{PCWP}}{\text{CO}}$。

---

## §2. 病因、干擾因子與病生理分型

- **周邊放大效應與反轉 (`Radial-to-Femoral Gradient`)**：正常時因血管反射波，橈動脈 `SBP` 高於主動脈但 `MAP` 幾乎相等；但在**高劑量 `Norepinephrine / Vasopressin`** 或體外循環剛下機時，周邊極度收縮反轉此現象，使**橈動脈 `MAP` 比股動脈假性低 `10–30 mmHg`**！
- **PPV / SVV 五大必備前提（缺一即完全不可信！）**：
  1. 完全控制正壓通氣（**無自主吸氣觸發** — 自吸致假陽性）；
  2. **竇性心律**（AF / 頻繁 VPC 致完全失效）；
  3. **`VT ≥ 8 mL/kg PBW`**（ARDS `6 mL/kg` 致偽陰性 → 改 Tidal Volume Challenge）；
  4. **無嚴重右心衰竭**（正壓增加 RV 後負荷致**嚴重偽陽性**，灌水反致休克崩盤！）；
  5. 無開胸、極低肺順應性 (`< 30 mL/cmH2O`) 或高腹內壓 (`IAP ↑`)。
  - *替代方案*：AF 或自主呼吸一律改用 **被動抬腿測試 (`PLR`, 抬腿 45° 看 CO/VTI 升 `≥ 10%`)**！
- **PCWP 判讀三大病生理干擾**：① 一律於**吐氣末期 (`End-expiration`)** 判讀（`PEEP > 10` 須減 `1/3–1/2 PEEP`）；② **重度 MR** 見 `Giant V wave`（看 V 波前 `a` 波／基線，勿把 V 峰當平均壓）；③ **急性重度 AR** 因二尖瓣提早關閉致 **`LVEDP` 遠高於 `PCWP`**。

---

## §3. 臨床表現與分步 Workup 順序（床邊判讀 3 步驟）

### Step 1｜看數字前先做校正與方波測試（0–5 min）
1. 確認感測器對齊 **Phlebostatic axis**（第 4 肋間 × 腋中線）並歸零，確認壓力袋充氣滿 **`300 mmHg`**。
2. 拉動快速沖水閥 1 秒放開行 **Square Wave Test**（`1.5–2` 次震盪＝最佳、`0` 震盪＝Overdamped、`≥ 3` 震盪＝Underdamped）。

### Step 2｜波形形態與動態輸液評估（5–30 min）
1. 掃描 A-line 病理脈波（`Parvus et Tardus` / `Bisferiens` / `Alternans` / `Paradoxus` / `PP < 10`）＋ 對齊 ECG 判讀 **CVP `a-c-x-v-y` 五波**。
2. 評估輸液反應前先過篩 **PPV 五大前提**（不符即改做 **PLR ＋ 床邊心超 `LVOT VTI` 變化**）。

### Step 3｜難治休克之進階侵襲性監測（> 30 min）
1. 高劑量升壓劑但灌流佳、非侵入壓與橈動脈落差大 → **加置股動脈 (`Femoral`) A-line** 核對真實中心 `MAP`。
2. SCAI Stage C/D 頑固心因性休克或混合休克 → **早期置放 Swan-Ganz PAC**，直接算 **`CPO`、`PAPi`、`RAP/PCWP (> 0.8 = 右心衰)`、`SVR`、`SvO2`** 精準選藥與啟動 MCS。

---

## §4. 風險分層與處置決策樹（附雙全景波形圖解）

<figure class="diagram-card">
<svg viewBox="0 0 900 350" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A-line 方波測試與病理動脈脈波圖解">
  <rect x="0" y="0" width="900" height="350" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 A-line 方波測試 (Square Wave Test) 三種阻尼 ＆ 經典病理動脈波形對照圖</text>
  <g transform="translate(16,38)">
    <rect width="276" height="142" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--success, #16a34a)">① 最佳阻尼 Optimal (1.5–2 次震盪)</text>
    <path d="M 14 102 L 42 102 L 42 32 L 82 32 L 82 118 L 90 92 L 97 104 L 104 102 L 128 102 L 146 44 L 160 72 L 166 64 L 194 102 L 214 102 L 232 44 L 246 72 L 252 64 L 266 102" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.4" stroke-linejoin="round"/>
    <text x="150" y="58" font-size="10" font-weight="700" fill="var(--foreground, #0f172a)">重搏切跡清晰</text>
    <text x="10" y="132" font-size="11" fill="var(--foreground, #0f172a)">✅ SBP / DBP / MAP 均精準可靠</text>
  </g>
  <g transform="translate(312,38)">
    <rect width="276" height="142" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--warning, #d97706)">② 過度阻尼 Overdamped (0 震盪/鈍化)</text>
    <path d="M 14 102 L 42 102 L 42 32 L 82 32 Q 96 102 116 102 L 136 102 Q 162 64 192 98 L 212 98 Q 238 64 264 98" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.5" stroke-linejoin="round"/>
    <text x="128" y="60" font-size="10" font-weight="700" fill="var(--warning, #d97706)">無切跡、假性低 SBP/高 DBP</text>
    <text x="10" y="132" font-size="11" fill="var(--foreground, #0f172a)">氣泡/血塊/管折 → 排氣沖管（MAP 仍準！）</text>
  </g>
  <g transform="translate(608,38)">
    <rect width="276" height="142" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--error, #dc2626)">③ 阻尼不足 Underdamped (≥3 震盪/Whip)</text>
    <path d="M 14 102 L 40 102 L 40 30 L 76 30 L 76 124 L 83 72 L 90 116 L 97 86 L 104 108 L 111 98 L 128 102 L 142 24 L 150 78 L 157 62 L 184 106 L 208 106 L 222 24 L 230 78 L 237 62 L 262 106" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.3" stroke-linejoin="round"/>
    <text x="132" y="37" font-size="10" font-weight="700" fill="var(--error, #dc2626)">假性高 SBP (+20–40!)</text>
    <text x="10" y="132" font-size="11" fill="var(--foreground, #0f172a)">管路過長/多三通 → 縮短硬管、看 MAP！</text>
  </g>
  <g transform="translate(16,194)">
    <rect width="276" height="140" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">④ Parvus et Tardus（遲小脈）</text>
    <path d="M 18 104 L 44 104 Q 82 62 106 62 Q 130 62 152 104 L 172 104 Q 210 62 234 62 Q 252 62 266 104" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5"/>
    <text x="58" y="54" font-size="10" font-weight="700" fill="var(--primary, #2563eb)">上升極緩、振幅低平</text>
    <text x="10" y="130" font-size="11" fill="var(--foreground, #0f172a)">👉 重度主動脈瓣狹窄 (Severe AS)</text>
  </g>
  <g transform="translate(312,194)">
    <rect width="276" height="140" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--primary, #2563eb)">⑤ Pulsus Bisferiens（收縮雙峰脈）</text>
    <path d="M 18 104 L 40 104 L 56 42 L 70 68 L 86 46 L 106 82 L 112 75 L 136 104 L 160 104 L 176 42 L 190 68 L 206 46 L 226 82 L 232 75 L 258 104" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.5" stroke-linejoin="round"/>
    <text x="48" y="36" font-size="10" font-weight="700" fill="var(--error, #dc2626)">收縮期雙峰 (切跡前)</text>
    <text x="10" y="130" font-size="11" fill="var(--foreground, #0f172a)">👉 重度 AR 或 HOCM (Spike-and-dome)</text>
  </g>
  <g transform="translate(608,194)">
    <rect width="276" height="140" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="12" font-weight="700" fill="var(--error, #dc2626)">⑥ Pulsus Alternans（交替脈 — 節律規則！）</text>
    <path d="M 16 104 L 32 104 L 46 34 L 58 68 L 63 62 L 82 104 L 100 104 L 114 66 L 126 84 L 131 79 L 150 104 L 168 104 L 182 34 L 194 68 L 199 62 L 218 104 L 236 104 L 250 66 L 264 104" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.5" stroke-linejoin="round"/>
    <text x="38" y="30" font-size="10" font-weight="700" fill="var(--error, #dc2626)">強</text>
    <text x="108" y="60" font-size="10" font-weight="700" fill="var(--muted-foreground, #64748b)">弱</text>
    <text x="175" y="30" font-size="10" font-weight="700" fill="var(--error, #dc2626)">強</text>
    <text x="244" y="60" font-size="10" font-weight="700" fill="var(--muted-foreground, #64748b)">弱</text>
    <text x="10" y="130" font-size="11" fill="var(--foreground, #0f172a)">🚨 末期重度左心室收縮衰竭（極差預後）</text>
  </g>
</svg>
</figure>

---

## §5. 核心用藥比較表：CCU 升壓劑與強心劑精準選藥

### 表 5A｜六大升壓／強心藥物受體、使用時機、優缺點與禁忌症比較表

| 藥物與標準劑量 | 受體機轉與血動效應 | 最適使用時機（When to Start） | 核心優勢與實證（Pros） | 缺點、副作用與禁忌紅線（Cons & Contraindications） |
| :--- | :--- | :--- | :--- | :--- |
| **`Norepinephrine (NE)`**<br>`0.01–0.5+ mcg/kg/min` | `α1 (強) > β1 (中)`：`MAP ↑↑`、`SVR ↑↑`、微升 CO | **2025 ACC 共識：心因性休克與敗血性休克第一線升壓劑！** | `SOAP II` 證實心律不整與心因性休克死亡均顯著優於 Dopamine | 高劑量致末梢／腸系膜缺血與 **橈動脈假性低血壓**（核對股動脈 A-line！）；外滲組織壞死 |
| **`Vasopressin`**<br>`0.03 U/min` *(固定劑量)* | **`V1` 受體**：強縮全身動脈，**幾乎不收縮肺動脈！** | • **右心衰竭／肺高壓併低血壓黃金升壓劑！**<br>• 敗血性休克 NE `≥ 0.25` 時二線疊加 | 提升 MAP 保右冠脈灌流卻**不升 PVR**；完全不誘發心搏過速／心律不整 | 過高劑量 (`> 0.04 U/min`) 致腸缺血、指端壞死、低血鈉；無正性強心作用 |
| **`Dobutamine`**<br>`2–20 mcg/kg/min` | `β1 (強) > β2 (微擴張)`：`CO ↑↑`、輕降 `SVR` | **Cold & Wet 心因性休克**（併 NE 守 `MAP ≥ 65`）且未吃高量 BB | 半衰期極短 (`~2 min`) 好調控，**腎衰／洗腎免調量** | 長期吃高量 BB 者效果差；增心肌耗氧、易誘 **VT / 快 AF**、72h 易耐受性 |
| **`Milrinone`**<br>`0.125–0.75 mcg/kg/min` *(低壓禁 LD!)* | **`PDE-3` 抑制劑**（繞過 β 受體）：`CO ↑↑`、**`SVR ↓↓`, `PVR ↓↓`** | • **肺高壓／右心衰竭 (`PAPi < 0.9`)**<br>• **慢性服用 `β-blocker` 者** | `DOREMI` 與 Dobutamine 主要終點完全等效；強力降 PVR 救右心 | 🚨 **腎排泄（`CrCl < 50` 劑量減半！）**、半衰期長 (`2–4 h`)、擴血管低血壓強（低血壓嚴禁 Loading） |
| **`Epinephrine`**<br>`0.01–0.5 mcg/kg/min` | `β1/β2` (低量) ＋ `α1` (高量) | **過敏性休克一線**、心臟術後低輸出、心跳停止 ACLS | 同時強效強心＋升壓 | 🚨 **`OptimaCC`**：AMI-CS 較 NE **頑固休克 37% vs 7%** 並致高乳酸與心律不整 → **勿作心因休克一線！** |
| **`Phenylephrine`**<br>`0.5–5 mcg/kg/min` | **純 `α1`**：`SVR ↑↑`、反射性降 HR | • **重度 `AS` 或 `HOCM` 併低血壓首選！**<br>• 麻醉相關血管擴張 | 不增心率、不增左室流出道阻塞 (`LVOTO`) | 🚨 心因性休克一般避用（大幅升高 LV 後負荷反壓低 `CO`！） |

---

## §6. 診斷／波形鑑別比較表

### 表 6A｜A-line 方波測試三種阻尼 ＆ 六大病理脈搏波形對照表

| 異常狀態／波形 | 視覺特徵 | 對血壓／診斷意義與床邊處置 |
| :--- | :--- | :--- |
| **過度阻尼 (`Overdamped`)** | 方波 **0 震盪**、平時圓鈍無切跡 | 假性低 `SBP`、高 `DBP`（**看 MAP！**）→ 排氣泡/血塊、查壓力袋 `300 mmHg`、調手腕 |
| **阻尼不足 (`Underdamped`)** | 方波 **`≥ 3` 次震盪**、尖銳高聳 | 假性高 `SBP (+20–40 mmHg!)`、低 `DBP`（**看 MAP！**）→ 拔多餘三通延長管 |
| **`Pulsus Parvus et Tardus`** | 上升極緩、低平圓鈍 | **重度主動脈瓣狹窄 (`Severe AS`)** |
| **`Pulsus Bisferiens`** | 收縮期內（切跡前）**雙峰** | **重度 `AR`** 或 **阻塞性 `HOCM` (Spike-and-dome)** |
| **`Pulsus Alternans`** | 心律**完全規則**，收縮峰一強一弱交替 | **末期嚴重左心室收縮衰竭**（極差預後！） |
| **`Pulsus Paradoxus`** | 吸氣 `SBP` 較吐氣下降 **`> 10 mmHg`** | **心包填塞 (`Tamponade`)**、重度氣喘/COPD、大面積 PE |
| **`Dicrotic Pulse` / 平線 (`PP < 10`)** | 舒張期異常第二峰 / 無搏動 | 低 CO 高 SVR / **VA-ECMO 主動脈瓣不開 (`LV Distension`!)** |

<figure class="diagram-card">
<svg viewBox="0 0 900 340" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="CVP 中心靜脈壓五大波與病理波形圖解">
  <rect x="0" y="0" width="900" height="340" rx="10" fill="var(--card, #ffffff)" stroke="var(--border, #cbd5e1)"/>
  <text x="18" y="25" font-size="14" font-weight="700" fill="var(--foreground, #0f172a)">📊 CVP 中心靜脈壓五大波 (a–c–x–v–y) 對齊 ECG ＆ 四大必考病理波形對照圖</text>
  <g transform="translate(16,38)">
    <rect width="424" height="286" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="12" y="22" font-size="12.5" font-weight="700" fill="var(--primary, #2563eb)">正常 CVP 波形（對齊上方 ECG 時相）</text>
    <text x="14" y="54" font-size="11" font-weight="700" fill="var(--muted-foreground, #64748b)">ECG</text>
    <path d="M 52 68 L 86 68 Q 100 50 114 68 L 138 68 L 146 74 L 155 34 L 164 82 L 174 68 L 222 68 Q 246 46 270 68 L 398 68" fill="none" stroke="var(--muted-foreground, #64748b)" stroke-width="2"/>
    <text x="97" y="46" font-size="11" font-weight="700" fill="var(--foreground, #0f172a)">P</text>
    <text x="145" y="30" font-size="11" font-weight="700" fill="var(--foreground, #0f172a)">QRS</text>
    <text x="242" y="42" font-size="11" font-weight="700" fill="var(--foreground, #0f172a)">T</text>
    <line x1="118" y1="74" x2="118" y2="195" stroke="var(--border, #cbd5e1)" stroke-dasharray="3 3"/>
    <line x1="166" y1="80" x2="166" y2="195" stroke="var(--border, #cbd5e1)" stroke-dasharray="3 3"/>
    <line x1="274" y1="74" x2="274" y2="195" stroke="var(--border, #cbd5e1)" stroke-dasharray="3 3"/>
    <text x="14" y="160" font-size="11" font-weight="700" fill="var(--primary, #2563eb)">CVP</text>
    <path d="M 52 178 L 92 178 Q 118 122 142 158 Q 164 142 180 162 Q 208 208 232 192 Q 262 138 286 146 Q 318 202 346 180 L 398 178" fill="none" stroke="var(--primary, #2563eb)" stroke-width="2.8" stroke-linecap="round"/>
    <text x="112" y="124" font-size="13" font-weight="800" fill="var(--primary, #2563eb)">a</text>
    <text x="162" y="142" font-size="13" font-weight="800" fill="var(--primary, #2563eb)">c</text>
    <text x="206" y="218" font-size="13" font-weight="800" fill="var(--error, #dc2626)">x</text>
    <text x="272" y="134" font-size="13" font-weight="800" fill="var(--primary, #2563eb)">v</text>
    <text x="320" y="212" font-size="13" font-weight="800" fill="var(--success, #16a34a)">y</text>
    <text x="14" y="244" font-size="11" fill="var(--foreground, #0f172a)">• a：右房收縮（AF 時消失！） ｜ c：三尖瓣關閉凸起</text>
    <text x="14" y="263" font-size="11" fill="var(--foreground, #0f172a)">• x：心房舒張＋三尖瓣環下移 ｜ v：靜脈回流 ｜ y：三尖瓣開充血</text>
  </g>
  <g transform="translate(454,38)">
    <rect width="208" height="136" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">① Cannon a wave（巨砲 a 波）</text>
    <path d="M 14 96 L 44 96 L 62 28 L 80 98 L 106 86 L 128 98 L 154 84 L 194 96" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.5" stroke-linejoin="round"/>
    <text x="72" y="42" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">頂著關閉 TV 收縮</text>
    <text x="10" y="124" font-size="10.5" fill="var(--foreground, #0f172a)">👉 3° AVB / VT 房室分離</text>
  </g>
  <g transform="translate(676,38)">
    <rect width="208" height="136" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--warning, #d97706)">② Giant c-v wave（x 消失）</text>
    <path d="M 14 98 L 36 90 Q 82 28 118 32 Q 148 98 168 98 L 196 98" fill="none" stroke="var(--warning, #d97706)" stroke-width="2.6"/>
    <text x="58" y="28" font-size="10.5" font-weight="700" fill="var(--warning, #d97706)">寬大融合 c-v 巨波</text>
    <text x="10" y="124" font-size="10.5" fill="var(--foreground, #0f172a)">👉 重度三尖瓣逆流 (Severe TR)</text>
  </g>
  <g transform="translate(454,188)">
    <rect width="208" height="136" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--error, #dc2626)">③ 心包填塞 Tamponade</text>
    <path d="M 14 58 Q 36 42 54 58 Q 76 104 98 58 L 146 56 L 194 58" fill="none" stroke="var(--error, #dc2626)" stroke-width="2.6"/>
    <text x="64" y="114" font-size="10.5" font-weight="700" fill="var(--primary, #2563eb)">深 x</text>
    <text x="114" y="48" font-size="10.5" font-weight="700" fill="var(--error, #dc2626)">y 變平／消失！</text>
    <text x="10" y="128" font-size="10.5" fill="var(--foreground, #0f172a)">👉 舒張全程受壓無法快速充血</text>
  </g>
  <g transform="translate(676,188)">
    <rect width="208" height="136" rx="8" fill="var(--secondary, #f8fafc)" stroke="var(--border, #cbd5e1)"/>
    <text x="10" y="19" font-size="11.5" font-weight="700" fill="var(--success, #16a34a)">④ 縮窄心包炎 Constrictive</text>
    <path d="M 14 52 L 38 42 L 62 104 L 94 44 L 120 106 L 154 48 L 194 48" fill="none" stroke="var(--success, #16a34a)" stroke-width="2.6" stroke-linejoin="round"/>
    <text x="48" y="116" font-size="10.5" font-weight="700" fill="var(--success, #16a34a)">陡 x + 陡 y (W 型)</text>
    <text x="10" y="128" font-size="10.5" fill="var(--foreground, #0f172a)">👉 Kussmaul (+) + 平方根徵</text>
  </g>
</svg>
</figure>

### 表 6B｜四大休克 PAC 血流動力學指紋表 ＆ CVP 病理判讀速查

| 休克類型 | `CVP / RAP` | `PCWP` | `CO / CI` | `SVR` | `SvO2` (正常 65–75%) | 關鍵特徵 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **心因性休克 (`Cardiogenic`)** | ↑ | **`↑ (> 15–18)`** | **`↓ (< 2.2)`** | **`↑ (> 1,200)`** | **`↓ (< 60%)`** | `CPO < 0.6 W`；首選 `NE` ± `Dobut/Milrinone` |
| **低血容積 (`Hypovolemic`)** | **↓** | **↓** | **↓** | **↑** | **↓** | `PPV ≥ 12–13%` 補液反應極佳 |
| **分布性 (`Sepsis`)** | ↓ 或正常 | ↓ 或正常 | **↑ (早期)** | **`↓↓ (< 800)`** | **正常或 `↑ (> 75%)`** | 末梢暖、高心輸出；首選 `NE + Vasopressin` |
| **阻塞性 (`Tamponade / PE`)** | **`↑↑`** | Tamponade ↑ (壓力等化)<br>PE 正常/↓ | **↓** | **↑** | **↓** | Tamponade 見 CVP **深 x、y 消失**；PE 升 PVR |
| **右心梗塞／孤立右心衰** | **`↑↑ (RAP/PCWP > 0.8)`** | **正常或 ↓** | **↓** | **↑** | **↓** | **`PAPi < 0.9`**；升壓用 `Vasopressin`、降 PVR |

*(CVP 病理口訣：`a` 消失＝**AF**；規則巨 `a`＝**TS / PH / RVH**；不規則巨砲 **`Cannon a`**＝**3° AVB / VT**；**`Giant c-v`** [`x` 消失]＝**重度 TR**；**深 `x`＋`y` 消失**＝**Tamponade**；**陡 `x`＋陡 `y` W 型**＋Kussmaul (+)＝**縮窄性心包膜炎**。)*

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：見到 A-line 寫 `185/55 mmHg` 就猛打靜脈降壓藥，卻沒先做方波測試。**
   - `✅ 正解`：管路過長／多三通造成的 **Underdamped (Whip)** 可將 `SBP` **假性高估 `20–40 mmHg`**！永遠先做方波測試，阻尼失真時一律以 **`MAP`** 下決策！
2. **`🚨 陷阱`：病床搖高但感測器沒跟著調高（落低 `20 cm`），看血壓 `105/65` 以為不用升壓劑。**
   - `✅ 正解`：每低 `10 cm` 假性高估 `+7.4 mmHg`，低 `20 cm` 假性高估 **`+14.8 mmHg`**（真實血壓已瀕休克！）。每次調整床高必重對 **Phlebostatic axis**。
3. **`🚨 陷阱`：高劑量 `NE` 休克病人橈動脈 `MAP 54` 越調越高，卻沒核對股動脈血壓。**
   - `✅ 正解`：高升壓劑周邊極度收縮致 **Radial-to-Femoral Gradient (`10–30 mmHg`)**，若尿量佳灌流好應核對**股動脈 A-line**，避免過度升壓致腸／指端壞死！
4. **`🚨 陷阱`：右心衰竭或 AF 病人看到 `PPV 22%` 就大量灌生理食鹽水 `1,000 mL`。**
   - `✅ 正解`：**AF 使 PPV 完全無效**；**重度右心衰更是最致命的 PPV 偽陽性**——灌水會把右室撐爆、室中隔左偏瞬間引發休克死亡！一律改做 **PLR ＋ 床邊心超**！
5. **`🚨 陷阱`：心因性休克優先掛 `Dopamine` 或 `Epinephrine` 升壓。**
   - `✅ 正解`：**`SOAP II`** 證實 Dopamine 增加心因性休克死亡與心律不整；**`OptimaCC`** 證實 Epinephrine 致頑固休克 `37% vs 7%`！心因性休克一線升壓劑唯一首選 **`Norepinephrine`**。
6. **`🚨 陷阱`：吃高劑量 `β-blocker` 或合併嚴重肺高壓右心衰的病人，給 `Dobutamine` 沒效又亂給 `Milrinone Loading dose`。**
   - `✅ 正解`：吃 BB 或右心衰首選 **`Milrinone`**（繞過 β 受體並降 PVR），但因強擴血管與半衰期長，**低血壓絕對禁給 Loading**，且 `CrCl < 50` 必減半量！

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`SOAP II`** (NEJM 2010) | 各類休克 (`n=1,679`) | `Dopamine` vs `Norepinephrine` | 心律不整 **24.1% vs 12.4%**；心因性休克次族群 `Dopamine` 死亡顯著高 | `Norepinephrine` 全面取代 Dopamine 成一線 |
| **`OptimaCC`** (JACC 2018) | AMI 心因性休克 | `Epinephrine` vs `Norepinephrine` | 頑固性休克 **`37% vs 7%`**（提早終止！）、顯著高乳酸／心搏過速 | 確立 **Epinephrine 勿作 AMI-CS 一線** |
| **`DOREMI`** (NEJM 2021) | 心因性休克 (`n=192`) | `Milrinone` vs `Dobutamine` | 複合主要終點 **49% vs 54%**（無差異） | 兩者等效，改依表型（腎衰選 Dobut；BB/肺高壓選 Milrinone） |
| **`VASST`** (NEJM 2008) | 敗血性休克 | `NE + Vasopressin 0.03 U/m` vs `NE` | 降 NE 總量與心律不整；右心衰不升 PVR | 確立 Vasopressin 為低心律不整、保肺血管二線升壓劑 |
| **`PAC-Man` / `CSWG`** | 心因性休克 PAC 登錄 | 早期完整 PAC（算 CPO/PAPi）vs 未用 | 現代心因性休克早置 PAC 精準分型關聯較低院內死亡 | **2025 ACC 共識支持 SCAI C/D 早置 PAC 算 `CPO/PAPi`** |
| **`Myatra TV Challenge`** (2017) | ARDS 低 `VT 6 mL/kg` | 暫調 `VT 8 mL/kg` 1 分鐘測 `ΔPPV` | **`ΔPPV ≥ 3.5%`** 預測輸液反應 AUROC **0.99** | 破解低潮氣容積下 PPV 偽陰性 |

---

## 🃏 內專與 CCU 實戰閃卡 (Anki Export Ready)
- Q: 【CCU-A-line】A-line 感測器 (Transducer) 放得比靜水壓基準點 (Phlebostatic axis) 低 10 cm 時，讀數會怎麼偏差？過度阻尼 (Overdamped) 與阻尼不足 (Underdamped) 分別如何扭曲 SBP/DBP，哪個數值最可靠？ :: A: 放低 10 cm 會假性「高估」7.4 mmHg。過度阻尼 (氣泡/血塊) 會假性低估 SBP、高估 DBP；阻尼不足 (長管/三通/高動力) 會假性高估 SBP (可差 20–40 mmHg)、低估 DBP；無論何種阻尼失真，「MAP」始終最準確可靠！
- Q: 【CCU-A-line】休克病人使用高劑量 Norepinephrine 時，為何有時橈動脈 A-line 測得 MAP 比實際中心血壓低 20 mmHg？該如何驗證與處理？ :: A: 周邊血管極度收縮反轉正常放大效應，產生「Radial-to-Femoral Gradient（橈動脈假性低血壓）」；應改置或核對「股動脈 (Femoral) A-line」，避免過度調升升壓劑導致缺血毒性。
- Q: 【CCU-PPV】動態輸液指標 PPV ≥ 12–13% 預測輸液反應必須同時滿足哪五大前提？若病人正在用 ARDS 低潮氣容積 (6 mL/kg) 或合併 AF 該怎麼辦？ :: A: 五大前提：1. 完全控制通氣（無自主吸氣）；2. 竇性心律（AF 完全無效）；3. VT ≥ 8 mL/kg PBW；4. 無嚴重右心衰竭（右心衰致偽陽性！）；5. 無開胸/高腹內壓。低 VT 可做 Tidal Volume Challenge（短暫調至 8 mL/kg 若 PPV 增 ≥ 3.5%）；AF 或自主呼吸改做被動抬腿測試 (PLR)。
- Q: 【CCU-CVP】如何單從 CVP 波形的 `x` 與 `y` 下降支區分「心包填塞 (Tamponade)」與「縮窄性心包膜炎 (Constrictive Pericarditis)」？什麼病會出現「Giant c-v wave」與「Cannon a wave」？ :: A: Tamponade 是「深 x、y 變平或消失」；Constrictive 是「深 x 加陡峭深 y (M/W 型) ＋ Kussmaul sign」。Giant c-v wave (x 消失) = 重度三尖瓣逆流 (Severe TR)；Cannon a wave = 房室不同步（完全房室阻斷 CHB、VT）。
- Q: 【CCU-PAC】寫出心因性休克兩大進階預測公式 CPO 與 PAPi 的算式及高風險切點？ :: A: CPO = (MAP × CO) / 451，< 0.6 Watts 強烈預測心因性休克死亡（啟動 tMCS 指標）；PAPi = (PASP − PADP) / RAP，< 0.9（急性下壁 MI）高度預測重度右心衰竭！
- Q: 【CCU-選藥】依據 2025 ACC 共識、SOAP II、OptimaCC 與 DOREMI 試驗，心因性休克第一線升壓劑為何？哪兩種升壓劑應避作一線？何時優先選 Milrinone 或 Vasopressin？ :: A: 第一線升壓劑為 Norepinephrine；避用 Dopamine (SOAP II 增心律不整與死亡) 與 Epinephrine (OptimaCC 增頑固休克與高乳酸)。Milrinone (DOREMI 與 Dobutamine 等效) 優先用於合併肺高壓/右心衰或吃 β-blocker 者；Vasopressin 不收縮肺動脈，最宜用於右心衰併血管麻痺低血壓。
- Q: 【CCU-波形】看到規則心律但 A-line 收縮峰一高一低交替 (Pulsus alternans)、以及收縮期雙峰 (Pulsus bisferiens) 分別代表什麼疾病？ :: A: Pulsus alternans 代表「嚴重左心室收縮衰竭」（極差預後）；Pulsus bisferiens 代表「重度主動脈瓣逆流 (Severe AR)」或「阻塞性肥厚型心肌病變 (HOCM)」。

---
**關聯筆記**：[[CCU_ECMO_MCS]] ｜ [[Heart_Failure_HFrEF]] ｜ [[ACS_STEMI_NSTEMI]] ｜ [[Valvular_Heart_Disease]] ｜ [[Sepsis_Septic_Shock]] ｜ [[_CV_MOC]] ｜ [[TOC]] ｜ [[STYLE_GUIDE]]
