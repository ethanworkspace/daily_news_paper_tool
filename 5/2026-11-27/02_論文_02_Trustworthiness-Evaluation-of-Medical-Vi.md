# 論文 02：Trustworthiness Evaluation of Medical Vision-Language Models: Scoping Review and Proposed Minimum Evaluation Checklist.

- 日期：2026-11-27
- 來源層級：Tier 2（頂級國際會議）
- 期刊/會議/來源：JMIR AI
- Venue：JMIR AI
- 發布時間：2026-11-25T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43096762/
- PDF：
- DOI：10.2196/102330
- arXiv：
- 影響指標：N/A
- 影響指標來源：- 引用數：0
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：0（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：## 摘要

## 摘要
BACKGROUND: Medical vision-language models combine images and text to answer questions, generate reports, and support image interpretation. Task accuracy alone does not establish whether their outputs depend on relevant visual evidence or remain reliable under changes in the input. OBJECTIVE: This study aimed to describe how trustworthiness is evaluated in medical vision-language models, identify gaps in evaluation and reporting, and develop a preliminary minimum evaluation checklist. METHODS: We conducted a scoping review using the PRISMA-ScR (Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews). We searched PubMed/MEDLINE, Embase, Scopus, Web of Science Core Collection, and IEEE Xplore for English-language publications from January 1, 2022, to March 25, 2026. Eligible reports were peer-reviewed full papers that evaluated an image-and-language model in a medical imaging context and reported a measured result on at least 1 of 8 trustworthiness dimensions. One reviewer charted the studies, and a second verified the extraction. We summarized evaluation practices descriptively and applied the proposed 8-item MiTEC (Minimum Trustworthiness Evaluation Checklist) retrospectively. We did not perform a risk-of-bias appraisal. RESULTS: We identified 516 records, screened 506 database records based on the title and abstract, and assessed 72 unique reports after merging duplicate full-text entries. The revised synthesis includes 29 studies: 11 journal articles and 18 conference papers. Robustness was evaluated in 37.9% (11/29), hallucination in 24.1% (7/29), distribution shift in 20.7% (6/29), and visual grounding in 17.2% (5/29). Interpretability and fairness were each evaluated in 13.8% (4/29), uncertainty or confidence reliability in 6.9% (2/29), and safety in 3.4% (1/29). Two studies used a text-only baseline, and 4 used at least 1 image-reliance control. No included study was confirmed to report a formal calibration metric or a selective-prediction curve. Retrospective MiTEC scoring identified 41 (17.7%) reported items among 232 study-item pairs. CONCLUSIONS: Evaluation practices varied across the included studies. Image-reliance controls, formal calibration measures, and subgroup analyses were uncommon. MiTEC is an author-proposed item set that requires independent testing and stakeholder consensus. The findings describe the included sample; incomplete linkage of preprints to published versions limits claims about the wider literature.

## 背景與目的
本研究旨在探討醫學視覺-語言模型的可信度評估現況，指出僅以任務準確度不足以保證模型輸出依賴相關視覺證據或在輸入變動下保持可靠。現有文獻缺乏系統性評估框架，導致評估實踐碎片化。因此，作者進行範圍式回顧，依 PRISMA-ScR 指引檢索五大資料庫（2022/01/01–2026/03/25），篩選同儕審查全文，提取至少涵蓋八大可信度維度之一的研究，並提出最小可信度評估清單（MiTEC）以利後續標準化。

## 方法
問題設定為：在醫學影像情境下，評估影像-語言模型於八大可信度維度（穩健性、幻覺、分布偏移、視覺定位、可解釋性、公平性、不確定性/信心可靠性、安全性）的報告情形。輸入為同儕審查全文，輸出為各研究對各維度的評估有無與 MiTEC 項目達成度。整體流程：1) 依 PRISMA-ScR 於 PubMed/MEDLINE、Embase、Scopus、Web of Science Core Collection、IEEE Xplore 檢索英文文獻（2022/01/01–2026/03/25）。2) 以標題/摘要篩選 506 筆，取得 72 篇不重複全文，再依納入標準（醫學影像情境、影像-語言模型、至少一項可信度維度有量化結果）保留 29 篇（11 期刊、18 會議）。3) 由一位審閱者擷取資料，第二位驗證。4) 描述性統計各維度評估比例、文字基線與影像依賴控制使用情形、校準指標與選擇性預測曲線報告情形。5) 事後套用作者自訂 8 項 MiTEC 清單，計算 29 研究 × 8 項 = 232 組研究-項目配對中實際回報項目數。未執行偏倚風險評估。

## 結果
納入 29 篇研究中，穩健性被評估於 37.9%（11/29）、幻覺 24.1%（7/29）、分布偏移 20.7%（6/29）、視覺定位 17.2%（5/29）、可解釋性與公平性各 13.8%（4/29）、不確定性/信心可靠性 6.9%（2/29）、安全性 3.4%（1/29）。僅 2 篇採用純文字基線，4 篇含至少一項影像依賴控制。無研究回報正式校準指標或選擇性預測曲線。事後 MiTEC 評分顯示 232 組配對中僅 41 項（17.7%）被回報，顯示評估報告極為稀疏。

## 限制與展望
本文為範圍式回顧，未進行偏倚風險鑑定，無法判斷個別研究品質；檢索限英文且截止 2026/03/25，可能遺漏非英文或更新文獻；預印本與正式出版版本連結不完整，影響對整體文獻的推論；MiTEC 為作者自提清單，尚未經獨立驗證與利益相關者共識，實用性與完整性仍待後續研究確認。
