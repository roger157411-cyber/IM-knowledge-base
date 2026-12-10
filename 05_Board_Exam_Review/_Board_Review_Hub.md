---
type: moc
subspecialty: BoardReview
tags:
  - moc
  - board/review
---

# 🎯 內專考試複習中樞 (Board Exam Review Hub)

> **核心策略**：考古題（近 5–10 年台灣內專筆試）× 臨床病例雙向回饋。**不要只背題庫選項**，把每道錯題連結回 `02_Subspecialties/` 疾病筆記並轉成 Anki 閃卡，才能同時應對筆試與口試！

---

## 📚 核心資源
- [[High_Yield_Guideline_Updates|近年內科重要 Guideline 變動總覽（考題命題熱區！）]]
- [[Mistake_Log_Example|錯題本範例（示範如何將錯題轉化為長期記憶）]]
- 新增錯題請套用模板：[[TPL_Exam_Question_Mistake]]

---

## 🗺️ 台灣內專複習配比與三階段計畫

| 階段 | 建議時間 | 執行重點 |
| :--- | :--- | :--- |
| **Phase 1：骨架建立＋平時累積** | R1–R2（臨床日常） | 輪訓到哪一科就補齊該科 MOC 筆記；值班查完立即補 2 條高頻閃卡 |
| **Phase 2：系統化刷題＋補洞** | 考前 4–6 個月 | 依九大次專科做近 5–8 年考古題，錯題一律建立錯題筆記並標註 `error_type` |
| **Phase 3：高頻衝刺＋口試模擬** | 考前 1–2 個月 | 專攻「近年指引變動」、「高頻錯題閃卡」與「臨床處置口試邏輯（先穩 ABC → 必做檢查 → 一線治療 → 併發症）」 |

---

## 📊 內專複習進度追蹤（Dataview）

### 1. 各次專科疾病筆記掌握度
```dataview
TABLE
  length(rows) AS "總筆記數",
  length(filter(rows, (r) => r.review_status = "mastered")) AS "已精熟",
  length(filter(rows, (r) => r.review_status = "learning")) AS "複習中"
FROM "02_Subspecialties"
WHERE type = "disease"
GROUP BY subspecialty
```

### 2. 所有待複習錯題本清單
```dataview
TABLE subspecialty AS "次專科", exam_year AS "年份", error_type AS "錯因", next_review AS "下次複習"
FROM "05_Board_Exam_Review"
WHERE type = "mistake"
SORT next_review ASC
```

---

## 🃏 Anki 間隔重複工作流
在終端機執行：
```bash
python3 99_Tools/export_anki.py
```
- 自動掃描整個 Vault 中的 `- Q: ... :: A: ...` 閃卡。
- 輸出 `99_Tools/anki_export.tsv`，依 `subspecialty` 與 `tags` 自動加上 Anki 階層標籤（例如 `IM::CV`、`board::high-yield`）。
- 支援僅匯出特定次專科：
  ```bash
  python3 99_Tools/export_anki.py --subspecialty CV
  ```
