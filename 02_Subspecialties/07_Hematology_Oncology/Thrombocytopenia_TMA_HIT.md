---
type: disease
subspecialty: HemaOnco
aliases:
  - Thrombocytopenia
  - TTP
  - HUS
  - aHUS
  - TMA
  - HIT
  - DIC
  - ITP
  - PLASMIC Score
  - 4Ts Score
  - Caplacizumab
  - Mixing Study
  - 血小板低下
  - 血栓性微血管病變
tags:
  - board/high-yield
  - on-call
  - HemaOnco
  - senior-im
  - gold-standard
guideline_version: "ISTH 2025 TTP Update, ASH HIT & ITP Guidelines, PACER (NEJM 2023)"
style_version: "pocket-im-v2-gold"
review_status: gold
last_updated: 2026-12-08
last_reviewed: 2026-12-08
next_review: 2026-12-22
tables_included:
  - "表 5A：HIT 替代非肝素抗凝藥（Argatroban / Bivalirudin / Fondaparinux / DOAC）五大維度肝腎選藥表"
  - "表 5B：免疫性 TTP / aHUS / ITP 核心標靶與免疫用藥五大維度比較表"
  - "表 6A：ITP vs HIT (4Ts) vs TTP (PLASMIC/ADAMTS13) vs aHUS vs DIC 鑑別與急處表"
  - "表 6B：凝血時間延長 Mixing Study（因子缺乏 vs 特異抑制物 vs LAC）鑑別表"
---

# 血小板低下急症全解析：TTP、HUS/aHUS、HIT、DIC、ITP 與 Mixing Study

> **一頁總綱**：血小板驟降第一步永遠看**周邊血液抹片 (PBS)**——先排 **EDTA 假性血小板低下**（改藍頭 Citrate 管），再揪 **`Schistocytes > 1%` (= TMA)**！值班三大救命紅線：**① `PLASMIC ≥ 5–6` 等不及 `ADAMTS13` 立刻啟動 PEX＋類固醇＋`Caplacizumab`＋`Rituximab`**；**② `4Ts ≥ 4` 立刻停所有 Heparin 並上非肝素抗凝，且 `PLT < 150k` 嚴禁開 `Warfarin`**；**③ TTP 與 HIT 無致命出血時嚴禁輸血小板！**

---

## §1. 定義、分類與具體診斷 Cut-off

### 1.1 血小板低下分級與出血風險切點
- **定義**：`PLT < 150,000 /μL`；輕度 `100–149k`、中度 `50–99k`、重度 `< 50k`。
- **出血風險門檻**：`≥ 50k` 通常無自發出血（手術安全）；`20–50k` 輕微瘀青；`< 20k` 黏膜出血（鼻血/口腔血泡 **Wet purpura = 腦出血紅旗！**）；`< 10k` 自發性內臟/顱內出血高危。

### 1.2 四大核心評分與診斷 Cut-off（內專必背數字！）
| 評分／診斷工具 | 精確計分項目與 Cut-off | 臨床決策與干擾陷阱 |
| :--- | :--- | :--- |
| **`PLASMIC Score` (0–7 分)**<br>*(預測 `ADAMTS13 < 10%`)* | 各 1 分：① `PLT < 30k`；② 溶血指標 (`Retic > 2.5%` 或 `Haptoglobin` 測不到 或 `Ind-Bil > 2.0`)；③ 無活性癌症；④ 無實體/骨髓移植；⑤ `MCV < 90 fL`；⑥ `INR < 1.5`；⑦ `SCr < 2.0 mg/dL` | • **`0–4` 分**：低機率 (`< 5%`)<br>• **`5` 分**：中度 (`~6–24%`，臨床高度懷疑仍啟動 PEX)<br>• **`6–7` 分**：高機率 (`72–82%`) → **立即當 iTTP 治療！**<br>⚠️ **干擾**：高齡 (`> 60y`) 敏感度略降；已輸過 FFP 會干擾 `ADAMTS13` 活性測值（必於 PEX 前抽血！） |
| **`4Ts Score` (0–8 分)**<br>*(預測 HIT)* | 各 0–2 分：① **T**hrombocytopenia（降 **`> 50%`** 且最低點 **`≥ 20k`** = 2 分）；② **T**iming（給肝素後 **`5–10 天`**，或近 `30d` 曾暴露 `< 1d` 驟降 = 2 分）；③ **T**hrombosis（新血栓/皮膚壞死/靜脈給藥後急性全身反應 = 2 分）；④ o**T**her causes（無其他原因 = 2 分） | • **`0–3` 分**：陰性預測值 **`> 99%`**，直接排除（**勿抽 Anti-PF4 ELISA** 防假陽性！）<br>• **`4–5` 分 (中)** / **`6–8` 分 (高)**：立刻停 Heparin＋開替代抗凝＋送 ELISA → 陽性 (`OD ≥ 0.4–2.0`) 送功能試驗 **`SRA`** 確診！ |
| **`ISTH Overt DIC Score` (≥ 5 確診)** | ① `PLT` (`< 100k`=1, `< 50k`=2)；② `D-dimer / FDP` (中升=2, 強升=3)；③ `PT` 延長 (`3–6s`=1, `> 6s`=2)；④ `Fibrinogen` (`< 100 mg/dL`=1) | • 須有已知誘發 DIC 之底層疾病方可使用<br>• **偽裝陷阱**：嚴重肝衰竭亦見 `PLT↓ + PT↑ + Fib↓`，但肝衰竭 **`Factor VIII` 正常或升高**（內皮製造），DIC 則 `Factor VIII` 被消耗下降！ |
| **免疫性 `ITP` (排除診斷)** | 孤立性 **`PLT < 100,000 /μL`**，其他兩系與抹片正常（僅見大型血小板），排除次發病因 | • 依病程分期：新診斷 (`< 3m`)、持續性 (`3–12m`)、慢性 (`> 12m`)<br>• **成人必驗**：`HIV`、`HCV`、*H. pylori*、免疫球蛋白；勿常規抽抗血小板抗體（敏感/特異度皆差！） |

---

## §2. 病因、誘因與病生理分型

- **血小板低下三大機轉**：① **破壞/消耗增加**（免疫性：ITP、SLE/APS、藥物 `Vancomycin/Linezolid/Piperacillin/Quinine`、HIT；非免疫微血栓消耗：TTP、aHUS、STEC-HUS、DIC、HELLP/子癇前症、惡性高血壓）；② **製造減少**（MDS、白血病、再生不良、B12/葉酸缺乏、酒精、化療、肝硬化缺 TPO）；③ **分布異常/稀釋**（門脈高壓脾亢進扣押高達 `90%`、大量輸血稀釋）。
- **核心病生理對比**：
  - **iTTP**：抗體抑制 **`ADAMTS13` (`< 10%`)** → 超大 `vWF` 多聚體無法切割 → 高剪力微血管抓黏血小板成微血栓 → 剪碎紅血球 (`MAHA`)、神經/心肌缺血（腎損傷通常輕微 `Cr < 2`）。
  - **aHUS**：補體替代路徑調控蛋白突變（`CFH / CFI / MCP`）→ `C5b-9 (MAC)` 攻擊腎絲球內皮 → **以重度 `AKI (Cr > 2)` 為主**，`ADAMTS13 > 10%`。
  - **HIT**：`IgG` 抗 **`PF4-Heparin`** 複合體透過 `FcγRIIa` 強激活血小板與單核球組織因子 → **超高血栓風暴（`50%` 併發 DVT/PE/動脈血栓）**；`UFH` 風險為 `LMWH` 的 **`5–10 倍`**。
- **必排致命偽裝者 (Mimickers)**：① **EDTA 假性血小板低下**（佔門診低血小板 `~15%`）；② **重度 `Vit B12` 缺乏**（偽 TMA：`Schistocytes`＋高 LDH＋低血小板，但 `RPI` 低且 `MCV > 100`）；③ **惡性高血壓 / 災難性 `CAPS` / `HELLP` / 移植相關 TMA**（先控血壓/終止妊娠，PEX 效果差）。

---

## §3. 臨床表現與分步 Workup 順序

### Step 1｜立即床邊評估（0–15 min）
1. **出血 vs 血栓雙線掃描**：
   - 查「濕性紫斑 (**Wet purpura**：口腔血泡、鼻血、血尿)」＝高危顱內出血；查神經學狀態（意識波動/失語/癲癇 → **TTP**）；查單肢腫痛/壞死/導管血栓/肝素注射處皮膚壞死（→ **HIT**）。
2. **檢視所有醫囑與暴露史**：盤點過去 `100 天` 內所有 **Heparin 暴露**（含管路 Flush、洗腎管鎖、肝素塗層導管、LMWH）、過去 `2 週` 新開抗生素/心律藥、近期腹瀉血便史（*E. coli* O157:H7）。

### Step 2｜核心實驗室與抹片判讀（1–24 h）
1. **第一順位必看：周邊血液抹片 (PBS)**：
   - 見 **`Platelet clumping`** → 改抽 **Sodium Citrate 藍頭管**（或 Heparin 管）重驗確認真實數值，免去一切無謂處置！
   - 見 **`Schistocytes > 1%`**（每高倍鏡 `≥ 2` 顆）＋ 溶血（`↑LDH`、`↓Haptoglobin`、`↑Ind-Bil`、`DAT 陰性`）→ 確立 **`MAHA` / TMA**！
2. **區分 TMA vs DIC 的凝血四項**：`PT/INR`、`aPTT`、`Fibrinogen`、`D-dimer`（**TTP/aHUS 凝血四項正常**；**DIC 則 PT/aPTT 延長、Fib `< 100`、D-dimer 暴升**）。
3. **凝血時間異常必加做 `1:1 Mixing Study`**（正常血漿與病人血漿 `1:1` 混合，看**立即**與 **`37°C 孵育 1–2h`** 後是否校正 → 詳見表 6B）。

### Step 3｜進階確診與順序紅線（> 24 h — 🚨 嚴守採血順序！）
1. **疑 TTP (`PLASMIC ≥ 5–6`)**：**必於開始血漿置換 (PEX) 或輸任何 FFP 之前**抽藍頭管送 **`ADAMTS13 活性＋抑制物抗體`**（輸完 FFP 再抽會得到假高結果！），但**絕不等報告，抽完立刻上 PEX！**
2. **疑 HIT (`4Ts ≥ 4`)**：先抽 **`Anti-PF4/Heparin IgG ELISA`**（`OD < 0.4` 排除；`OD ≥ 2.0` 高度確診；灰區 `0.4–1.99` 送 **`SRA` / `HIPA`** 確診），**抽完即停肝素＋開替代抗凝**；且**全員必做雙下肢靜脈都卜勒超音波 (CUS)** 篩檢無症狀 DVT！
3. **排除了 TTP (`ADAMTS13 > 10%`) 與 STEC（糞便 Shiga toxin PCR 陰性）之 TMA**：送補體基因檢測（`CFH/CFI/MCP/C3/CFB`）＋ Anti-CFH 抗體，確診 **aHUS**（不等基因結果即可啟動 C5i）。
4. **疑 ITP**：成人一律驗 `HIV`、`HCV`、*H. pylori*、定量 `IgG/A/M`；僅 `> 60 歲` 有異型表現、對一線無效、或合併其他血球低下才做骨髓切片排 MDS。

---

## §4. 風險分層與處置決策樹

### 4.1 四大血小板低下急症急救時鐘
> [!on-call] 值班 60 分鐘內救命醫囑（TTP / HIT / ITP 大出血）
> 1. **免疫性 TTP (`PLASMIC ≥ 5–6`) — ISTH 2025 四聯標準**：
>    - **① 緊急血漿置換 (`PEX`, `1–1.5×` 血漿體積/日)**（若機器需等 `> 4–6h`，先輸 `FFP 30 mL/kg` 橋接！）直至 `PLT ≥ 150k` 連續 `2 天`。
>    - **② 類固醇**：`IV Methylprednisolone 1 g/d × 3d`（或 `Prednisone 1 mg/kg/d`）。
>    - **③ `Caplacizumab`**（抗 vWF 奈米抗體）：首劑 PEX 前 `10/11 mg IV` → 每日 PEX 後 `10/11 mg SC` 續打至 PEX 結束後 `30 天`（`HERCULES` 顯著加速 PLT 恢復並降死亡/復發 `74%`！）。
>    - **④ 早期 `Rituximab`** (`375 mg/m² IV qwk × 4`，於 PEX 結束後給防被洗掉！)。
>    - *(先天性 TTP `cTTP`：ISTH 2025 建議首選 **Recombinant ADAMTS13 [`Adzynma`]**！)*
> 2. **急性 HIT (`4Ts ≥ 4`)**：
>    - 立刻**停所有 UFH / LMWH / Flush**（在病歷掛上過敏警訊！）。
>    - 立即啟動**治療劑量非肝素抗凝**（見表 5A）；雙下肢 CUS 查血栓（無血栓抗凝至少 `4 週` 且 PLT 恢復；合併血栓抗凝至少 **`3 個月`**）。
>    - **銜接 `Warfarin` 鐵律**：必待 **`PLT ≥ 150,000 /μL`** 穩定後，以低劑量（`≤ 5 mg/d`）開始並與非肝素抗凝**重疊至少 `5 天` 且 `INR ≥ 2.0`**（若急診已誤開 Warfarin，立即停用並給 **`Vit K 5–10 mg PO/IV`** 逆轉！）。
> 3. **ITP 危及生命出血（腦出血/大吐血）**：三聯急救——**`IVIG 1 g/kg/d × 1–2d` ＋ `IV Methylprednisolone 1 g/d × 3d` ＋ 緊急輸注血小板**（可加 `IV Tranexamic acid` ± `TPO-RA`）。

### 4.2 ITP 門診治療階梯與血小板輸注門檻 (`PACER` 2023 修正！)
- **ITP 一線（僅 `PLT < 30k` 或有出血才治；無出血 `≥ 30k` 觀察！）**：`Dexamethasone 40 mg PO/IV QD × 4d`（起效快、總類固醇量低）或 `Prednisone 1 mg/kg/d`（最長 `≤ 6 週` 內減完）；二線選 **`TPO-RA` (`Eltrombopag / Avatrombopag / Romiplostim`)**、`Rituximab`、`Fostamatinib`、脾切除（病程 `> 1 年`）。
- **住院血小板安全輸注門檻（含 `PACER NEJM 2023` 更新）**：
  - 穩定無發燒無出血：`< 10,000 /μL`（高燒/敗血症/凝血異常放寬至 `< 20,000`）。
  - **中心靜脈導管 (CVC) 置放**：**`≥ 20,000–50,000 /μL`**（**`PACER NEJM 2023`** 證實 `PLT 10–50k` 放 CVC **不輸血小板顯著增加導管大出血 `11.9% vs 4.8%`**，特別是鎖骨下靜脈與血液科病房！）。
  - 腰椎穿刺 (LP) / 硬膜外麻醉 / 一般大手術 / 活動性出血：**`≥ 50,000 /μL`**（DIC 併維持 `Fibrinogen ≥ 100–150 mg/dL`）。
  - 神經外科 / 顱內出血 / 眼科手術：**`≥ 100,000 /μL`**。

---

## §5. 核心用藥比較表（五大決策維度全展開）

### 表 5A｜HIT 替代非肝素抗凝藥（Argatroban / Bivalirudin / Fondaparinux / DOAC）五大維度肝腎選藥表
| 藥名／代表藥與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測切點 (Cons & Monitoring) | 絕對／相對禁忌與腎／肝調量紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **`Argatroban`** *(直接凝血酶抑制劑 IV)*<br>常規 **`2 mcg/kg/min`**；重症/心衰/肝損 **`0.5–1.0 mcg/kg/min`** | **急性 HIT 合併重度 `AKI` 或洗腎**之住院一線首選 | **完全經肝臟代謝**、半衰期短 (`40–50 min`) 易停；顯著降 HIT 新血栓/死亡 (`ARG-911 / 915`) | 追 **`aPTT 1.5–3.0×`**（每 `2h` 調量）；**會人為拉高 `INR`**（銜接 Warfarin 須換目標 `INR > 4` 或改測 Factor X！） | **腎**：各期 CKD/洗腎**免調量**；**肝 (`Child-Pugh B/C`, `Bil > 1.5`)**：起始量砍至 `0.5 mcg/kg/min`，**重度肝衰竭禁用（改 Bivalirudin！）** |
| **`Bivalirudin`** *(直接凝血酶抑制劑 IV)*<br>常規 **`0.15 mg/kg/hr`**（無需 bolus，除非 PCI） | **急性 HIT 合併肝衰竭 (`Child C`)**、心臟手術/ECMO/PCI 急需抗凝者 | `80%` 經血漿蛋白酶裂解（僅 `20%` 腎排）、半衰期極短 (`25 min`)、較少干擾 `INR` | 追 **`aPTT 1.5–2.5×`**；無專屬解毒劑 | **肝**：肝衰竭**免調量首選**！**腎**：`CrCl 30–59` 減至 `0.08–0.1 mg/kg/hr`；`CrCl < 30` 減至 `0.03–0.05` 或改 `Argatroban` |
| **`Fondaparinux`** *(間接 Xa 抑制劑 SC)*<br>`<50kg: 5 mg` / `50–100kg: 7.5 mg` / `>100kg: 10 mg SC QD` | **血流動力學穩定、無重度腎衰**之急性或亞急性 HIT（門診銜接極佳！） | **每日皮下 1 針、免抽 `aPTT` 監測**、不交叉反應 HIT 抗體；ASH 指引列為穩定 HIT 推薦首選之一 | 半衰期長 (`17–21h`)、無直接逆轉劑、不可用於緊急手術前 | **絕對禁忌：`CrCl < 30 mL/min`**（嚴重累積致大出血！）；`CrCl 30–50` 慎用；肝衰竭慎用 |
| **`DOAC` (`Apixaban` / `Rivaroxaban`)**<br>Riva `15 mg BID × 21d → 20 mg QD`；Apix `10 mg BID × 7d → 5 mg BID` | **血流動力學穩定、無致命大血栓、可口服**之急性 HIT（ASH 2018 認可！）或穩定後出院轉銜 | 口服免打針免追 `INR`、**不消耗 Protein C**（無靜脈肢體壞疽風險！）；多項世代研究血栓復發率 `< 2–3%` | 缺乏大型 RCT；急性危重/需立即手術或體內血栓負荷極高時先用 IV DTI | **腎**：Riva 避用於 `CrCl < 15–30`；Apix 可慎用至重度 CKD；**肝：`Child-Pugh C` 禁用**；機械瓣膜/三陽性 APS 禁用！ |

### 表 5B｜免疫性 TTP / aHUS / ITP 核心標靶與免疫用藥五大維度比較表
| 藥名／代表藥與精確劑量 | 使用時機與最適表型 (When to Start) | 核心優勢與實證終點 (Pros & Evidence) | 缺點、副作用與監測切點 (Cons & Monitoring) | 絕對／相對禁忌與腎／肝調量紅線 |
| :--- | :--- | :--- | :--- | :--- |
| **`Caplacizumab`** *(抗 vWF 奈米抗體)*<br>首劑 PEX 前 `10/11 mg IV` → 每日 PEX 後 `10/11 mg SC` 至 PEX 停後 `30d` | **高機率 iTTP (`PLASMIC ≥ 6`)** 與 PEX 同步一線啟動（ISTH 2025 推薦） | 阻斷 vWF-血小板結合；**`HERCULES` (`NEJM 2019`)**：死亡/復發/血栓複合終點降 **`74%` (`12% vs 49%`)**、PEX 天數大減 | 黏膜出血（鼻血/牙齦出血 `65%`）；**若 `ADAMTS13` 仍 `< 10–20%` 過早停藥會反彈**（需延長療程並以 RTX 清除抗體） | **禁忌**：活動嚴重危及生命出血、合併未控抗凝治療；腎/肝免調量 |
| **`Eculizumab` / `Ravulizumab`** *(C5i)*<br>Ecu `900 mg IV qwk × 4 → 1,200 mg q2w`；Ravu `q8w` | **確診或高度懷疑 `aHUS`**（`ADAMTS13 > 10%`＋STEC 陰性）第一線急救！ | 立即阻斷腎微血管補體攻擊，顯著逆轉重度 AKI 脫離洗腎（`Legendre NEJM 2013` 血小板正常化 `82%`） | 高額藥費、須評估長期/終身或基因分層後安全停藥；若與 PEX 併用每做完一次 PEX 須補打額外劑量 | 🚨 **必打腦膜炎雙球菌疫苗 (`MenACWY+MenB`)**＋先吃 `2 週` 預防性抗生素；腎/肝免調量 |
| **`Dexamethasone` 脈衝 vs `IVIG`**<br>Dex `40 mg PO/IV QD × 4d`；IVIG `1 g/kg/d × 1–2d` | **ITP 一線 (`PLT < 30k` 或出血)**；有黏膜/大出血或急診手術加 **`IVIG`** | `Dex` `3–5d` 起效快於 Prednisone 且類固醇總量低；**`IVIG` 最快 `24h` 拉升血小板** 救命！ | `Dex`：高血糖/失眠/情緒；`IVIG`：無菌性腦膜炎、**血栓、高滲透腎損 (避蔗糖配方)**、TACO | `IVIG` 於重度心衰/CKD 須慢速輸注；嚴重 IgA 缺乏症注意過敏 |
| **`TPO-RA` (`Eltrombopag` / `Avatrombopag` / `Romiplostim`)**<br>Eltro `50 mg QD` (東亞起 `25 mg`)；Avatro `20 mg QD`；Romi `1–10 mcg/kg SC qwk` | **類固醇無效/依賴或復發之 ITP 二線首選** | 刺激巨核細胞產血小板，有效率 **`70–85%`**；`Avatrombopag` **無飲食限制且無肝毒性**！ | • `Eltrombopag`：**肝毒性 (追 LFT)**、需與乳製品/鈣鎂鐵錯開 **`2–4h`**<br>• 全類共同風險：血栓 (`~2–6%`)、停藥反跳血小板驟降 | **肝**：`Eltrombopag` 肝損須減量或改 **`Avatrombopag`**；高血栓史慎用並控目標 `PLT 50–150k`（勿追太高！） |

---

## §6. 診斷／表型鑑別比較表

### 表 6A｜ITP vs HIT (4Ts) vs TTP (PLASMIC/ADAMTS13) vs aHUS vs DIC 鑑別與急處表
| 比較項目 | **`ITP`** | **`HIT`** | **免疫性 `TTP`** | **`aHUS` / `STEC-HUS`** | **`DIC`** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **臨床核心風險** | **出血**（極低 `< 20k` 才出血） | **極度易動靜脈血栓 (`50%`)** | **致命微血管血栓（未治死亡 `> 90%`）** | **重度 `AKI` (`Cr > 2`)**＋微血栓 | **出血與血栓並存**（消耗性凝血病） |
| **血小板最低點** | 常極低 (`< 20k`，甚 `< 5k`) | 降 `> 50%`，常 **`20–60k`（很少 `< 20k`！）** | 極低（常 **`< 30k`**） | 中至重度（常 `30–60k`） | 進行性下降（常 `< 50–100k`） |
| **抹片 `Schistocytes`** | **無**（僅大型血小板） | **無** | **大量 (`> 1%`, MAHA!)** | **大量 (`> 1%`, MAHA!)** | **常見** |
| **`PT / aPTT / Fib`** | **正常** | **正常** | **正常**（與 DIC 最大區別！） | **正常** | **`PT/aPTT` 延長、`Fib < 100`、`D-dimer` 暴升** |
| **關鍵分數與確診** | 排除診斷（必驗 `HIV/HCV/H. pylori`） | **`4Ts ≥ 4`** → `Anti-PF4 ELISA` → **`SRA`** | **`PLASMIC ≥ 6`** → **`ADAMTS13 < 10%`** | **`ADAMTS13 > 10%`**；排 STEC 毒素；補體基因 | **`ISTH Overt DIC ≥ 5`** |
| **第一時間急處** | `< 30k`：`Dex 40mg × 4d`；大出血加 `IVIG`＋輸 PLT | **停所有 Heparin** ＋ **`Argatroban/Bivalirudin`**；**禁輸 PLT** | **不等報告立刻 `PEX + 類固醇 + Caplacizumab + RTX`**；**禁輸 PLT** | • aHUS：**`Eculizumab / Ravulizumab`**<br>• STEC-HUS：支持（**禁抗生素/止瀉藥！**） | **治原發病因！** 活動出血補 PLT (`> 50k`)、Cryo (`Fib > 100–150`)、FFP |

### 表 6B｜凝血時間延長 (`PT` / `aPTT`) `1:1 Mixing Study` 鑑別表
*(先排除 Heparin 污染：加測 **`Thrombin Time (TT)`** 與 **`Reptilase Time`**——Heparin 使 `TT` 暴升但 `Reptilase` 正常！)*
| 項目 | **凝血因子缺乏 (`Factor Deficiency`)** | **特異性因子抑制物 (`Specific Inhibitor`, 如 Acquired Hemophilia A 抗 FVIII)** | **狼瘡抗凝物 (`Lupus Anticoagulant, LAC`)** |
| :--- | :--- | :--- | :--- |
| **`1:1` 混合「立即」測** | **校正回正常**（正常血漿補回 `≥ 50%` 因子即足夠！） | 常呈現**部分校正**（因抗 FVIII 為時間與溫度依賴性抗體！） | **完全無法校正**（立即即維持延長！） |
| **`37°C` 孵育 `1–2 小時` 後** | **維持正常** | **再度明顯延長！（時間/溫度依賴性 — 必考！）** | **持續無法校正**（加過量磷脂質 `dRVVT / Staclot-LA` 可中和校正！） |
| **臨床出血 vs 血栓表現** | **出血傾向**（依缺 FVIII/IX/XI 或 Vit K 缺乏而定） | **🚨 嚴重自發性深層肌肉/腹膜後大出血**（老年/產後/自體免疫突發瘀血＋孤立 aPTT 延長！） | **🚨 臨床不出血，反而高度易「動靜脈血栓 / 習慣性流產」(`APS`)！**（僅 `in vitro` 干擾磷脂質檢驗） |
| **進一步檢驗與處置** | 測單一凝血因子活性；補對應濃縮因子、`Vit K` 或 FFP | 測 **`FVIII` 活性 (`< 1–5%`) ＋ `Bethesda Titer`**；出血急救用繞道劑 **`rFVIIa` / `aPCC` / `Recombinant porcine FVIII`** ＋ 類固醇/RTX 除抗體 | 間隔 `≥ 12 週` 複驗確認 **APS**（抗心磷脂/β2-GPI/LAC）；血栓者用 **Warfarin**（高危三陽性 APS 禁用 DOAC！） |

---

## §7. 臨床陷阱、常見誤區與查房秒殺題

1. **`🚨 陷阱`：懷疑 TTP (`PLT 14k`, `Schistocytes 4%`) 為了先放血漿置換大導管而開醫囑「先輸 12 U 血小板把 PLT 拉高」。**
   - `✅ 正解`：TTP 與 HIT 皆屬**極度促血栓急症**，無危及生命出血（如腦出血）時**嚴禁預防性輸血小板**（會直接火上加油惡化微血栓與中風/MI，死亡率顯著上升！），置放導管由有經驗者在超音波導引下直接執行即可。
2. **`🚨 陷阱`：急性 HIT (`4Ts 6 分`, `PLT 45k`) 停掉 Heparin 後，當天就開 `Warfarin 5 mg QD` 準備出院抗凝。**
   - `✅ 正解`：`Warfarin` 會優先消耗半衰期極短的天然抗凝蛋白 **`Protein C` (`t1/2 ~6h`)**，在 HIT 高血栓狀態下會引爆致命性 **靜脈肢體壞疽 (`Venous limb gangrene`)**！必待 **`PLT ≥ 150,000 /μL`** 才能低劑量啟動並重疊 DTI `≥ 5 天`。
3. **`🚨 陷阱`：看到 ICU 病人 `PLT 65k` 且 `4Ts = 2 分`，想說「抽一下 Anti-PF4 安心」結果回報弱陽性 (`OD 0.55`) 就硬停肝素改高風險 Argatroban。**
   - `✅ 正解`：住院病人特別是心臟術後 Anti-PF4 ELISA **假陽性率高達 `20–50%`**！**`4Ts 0–3 分` 陰性預測值 `> 99%`，絕對不可開立 Anti-PF4 檢驗**！
4. **`🚨 陷阱`：懷疑 TTP，等了 3 天外送 `ADAMTS13` 報告出來才啟動血漿置換。**
   - `✅ 正解`：未治療的 iTTP **死亡率 `> 90%`**，且多在數日內猝死！只要 `PLASMIC ≥ 6`（或 `5` 分具高度臨床懷疑），抽完 `ADAMTS13` 檢體**不等報告立刻於數小時內啟動 PEX ＋ 類固醇 ＋ `Caplacizumab`**。
5. **`🚨 陷阱`：血便後發生溶血與 AKI (`STEC-HUS`)，急診給予 `Ciprofloxacin` 殺菌加 `Loperamide` 止瀉。**
   - `✅ 正解`：抗生素溶解 *E. coli* O157:H7 菌體會**瞬間釋放大量志賀毒素 (`Shiga toxin`)**，止瀉藥延長毒素滯留腸道，兩者皆會大幅加重 HUS 與腎衰竭，屬**絕對禁忌**！
6. **`🚨 陷阱`：病人術前常規檢驗發現孤立 `aPTT 68 秒`、`Mixing study` 無法校正（確診 `LAC+`），外科以「凝血功能太差會大出血」為由拒絕開刀或要求輸 6 袋 FFP。**
   - `✅ 正解`：**狼瘡抗凝物 (`LAC`) 只在試管內干擾磷脂質檢驗，臨床上不但不出血反而易血栓！** 確認非特異性因子抑制物後即可安全手術，完全不需輸 FFP，術後更需落實血栓預防。
7. **`🚨 陷阱`：病人 `PLT 15,000 /μL` 但全身零瘀青出血，未看抹片就直接開 `Dexamethasone 40 mg` 當 ITP 治療。**
   - `✅ 正解`：第一步必看周邊抹片排 **EDTA 依賴性假性血小板低下 (`Platelet clumping`)**！改抽 **Citrate 藍頭管** 常立刻恢復 `250,000 /μL`，免除無謂類固醇與輸血傷害。

---

## §8. 關鍵實證試驗速查表

| 試驗名稱（年份・期刊） | 納入族群 | 介入 vs 對照 | 核心結果（具體數字） | 一句話臨床決策改變 |
| :--- | :--- | :--- | :--- | :--- |
| **`HERCULES`** (2019・*NEJM*) | 急性免疫性 TTP (`iTTP`) | **`Caplacizumab`** + PEX/類固醇 vs 安慰劑 + PEX/類固醇 | TTP 死亡/復發/大血栓 **`12% vs 49%`**（相對降 **`74%`**, `p < 0.001`）；PEX 減少 `38%` | 確立 `Caplacizumab` 進入 ISTH 2025 iTTP 一線四聯療法 |
| **`Scully et al.`** (2024・*NEJM*) | 先天性 TTP (`cTTP`) 患者 | **`Recombinant ADAMTS13`** vs 標準血漿輸注 (`FFP`) | 急性 TTP 發作率 **`0 vs 1`**、血小板低下事件降 `60%`，免過敏/體液負荷 | `rADAMTS13 (Adzynma)` 成為 cTTP 預防與急救新標準 |
| **`Legendre et al.`** (2013・*NEJM*) | 補體介導 `aHUS` 併重度 AKI | **`Eculizumab`** (C5 抑制劑) 單臂前瞻 | `82%` 達血小板正常化、`80%` TMA 無事件、`53%` 顯著改善 eGFR 脫離洗腎 | 徹底取代無效之 PEX，確立 C5 抑制劑為 aHUS 一線救命藥 |
| **`PACER`** (2023・*NEJM*) | 血液科/ICU `PLT 10–50k` 置放 CVC | **不輸血小板** vs **預防性輸 `1 U` 血小板** | 導管相關 Grade 2–4 出血 **`11.9% vs 4.8%`** (`RR 2.45`)；未達非劣性！ | 修正過低輸血門檻：高風險血液科/鎖骨下 CVC 前 `PLT < 20–50k` 應輸血小板 |
| **`Wei et al.`** (2016・*Blood*) | 新診斷成人 `ITP` (`PLT < 30k`) | 高劑量 **`Dexamethasone 40 mg × 4d`** vs `Prednisone 1 mg/kg` | 初始反應 **`82.1% vs 67.4%`** (`p=0.044`)、完全反應 **`50.5% vs 26.8%`** 且起效更快 | 支持脈衝 `Dexamethasone` 作為 ITP 速效減毒一線首選 |
| **`ARG-911 / ARG-915`** (2001–03・*Circulation / Arch IM*) | 臨床確診 HIT（含合併血栓） | **`Argatroban`** vs 歷史對照 | 全因死亡/截肢/新血栓複合終點顯著下降 **`25.6% vs 38.8%`**（`HR 0.56`） | 確立靜脈直接凝血酶抑制劑 (`Argatroban`) 成為急性 HIT 基石 |
| **`Warkentin et al.`** (2017・*Blood*) | 急性 HIT 穩定病人 | **`DOAC` (`Rivaroxaban / Apixaban`)** 前瞻世代與彙整 | 新發血栓率僅 **`2.2%`**、大出血 **`0–3%`**、零靜脈肢體壞疽 | 推動 ASH 指引正式認可穩定急性 HIT 可直接選用 `DOAC` |

---

## 🃏 內專實戰閃卡 (Anki Export Ready)
- Q: 【Hema】如何用基本凝血檢驗快速區分 TTP 與 DIC？懷疑免疫性 TTP (PLASMIC ≥ 6) 在等 ADAMTS13 報告前必須立即啟動哪四聯治療（ISTH 2025）？ :: A: TTP 的 PT/aPTT/Fibrinogen「正常」，DIC 則是 PT/aPTT 延長、Fibrinogen 下降、D-dimer 暴升。四聯治療：緊急血漿置換 (PEX) ＋ 類固醇 ＋ Caplacizumab (抗 vWF) ＋ Rituximab（無致命出血禁輸血小板！）。
- Q: 【Hema】急性 HIT (4Ts ≥ 4) 為何在血小板恢復 ≥ 150,000/μL 之前「絕對禁止」提早給 Warfarin？已誤給怎麼辦？ :: A: Warfarin 會比凝血因子更早消耗抗凝蛋白 Protein C，在極度促血栓的急性 HIT 狀態下會誘發「靜脈肢體壞疽 (Venous limb gangrene)」與皮膚壞死！已誤給者立即停用並給 Vitamin K 逆轉，改用 Argatroban/Bivalirudin。
- Q: 【Hema】病人血小板 18,000/μL 且全身無瘀青出血，抽血報告血小板驟降但抹片見整團血小板聚集 (Platelet clumping)，最可能原因與正確處理？ :: A: EDTA 依賴性假性血小板低下 (Pseudothrombocytopenia)；改用 Sodium Citrate（藍頭管）或 Heparin 管重抽確認真實血小板數，切勿盲目輸血或給類固醇！
- Q: 【Hema】PACER Trial (NEJM 2023) 對於血小板 10,000–50,000/μL 接受中心靜脈導管 (CVC) 置放的輸血結論為何？ :: A: 跳過預防性血小板輸注顯著增加了導管相關大出血風險（尤其鎖骨下靜脈與血液科病人），支持高風險 CVC 前補足血小板。

---
**關聯筆記**：[[Anemia_Hemolysis_Myeloma]] ｜ [[Acute_Leukemia_MDS]] ｜ [[SLE_Lupus_Nephritis]] ｜ [[Pulmonary_Embolism]] ｜ [[_HemaOnco_MOC]]
