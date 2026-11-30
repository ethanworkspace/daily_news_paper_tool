# 論文 03：A multimodal foundation model for molecular and morphologic data in oncology.

- 日期：2026-11-23
- 來源層級：Tier 1
- 期刊/會議/來源：Nature cancer
- Venue：Nature cancer
- 發布時間：2026-11-01T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43064800/
- PDF：
- DOI：10.1038/s43018-026-01252-w
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1265（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Foundation models are advancing computational pathology by transferring knowledge from large datasets to diagnostic, prognostic and treatment response tasks. Most existing models, however, either operate at the patch level or learn slide-level representations using image-based objectives, coarse tissue labels or pathology reports that vary across institutions and reflect the subjectivity inherent in narrative reporting. Here we introduce THREADS, which instead learns general-purpose whole-slide representations by aligning tissue morphology with genomic or transcriptomic profiles. THREADS was pretrained on over 47,000 hematoxylin-and-eosin-stained tissue sections and evaluated across 107 oncology tasks spanning cancer subtyping and grading, tumor microenvironment characterization, treatment response prediction and survival analysis. THREADS consistently outperformed leading whole-slide foundation models and supervised baselines while demonstrating strong transfer across external cohorts and high label efficiency. These findings establish molecularly guided pretraining as an effective strategy for learning general-purpose whole-slide representations and motivate future extensions incorporating additional molecular, spatial and clinical modalities.

## 背景與目的
現有計算病理基礎模型多在切片層級運作，或以影像目標、粗略組織標籤、病理報告學習切片級表示，但這些標籤因機構差異與敘述主觀性而不一致。本文提出 THREADS，透過將組織形態與基因組或轉錄組特徵對齊，學習通用全切片表示。模型在超過 47,000 張 H&E 染色切片上預訓練，並在涵蓋癌症亞型分級、腫瘤微環境特徵化、治療反應預測與生存分析的 107 項腫瘤學任務上評估，旨在確立分子導向預訓練為學習通用全切片表示的有效策略，並激勵未來整合更多模態。

## 方法
問題設定：輸入為 H&E 全切片影像與對應的基因組/轉錄組剖面，輸出為通用全切片向量表示。核心機制為跨模態對齊：將形態學特徵與分子特徵映射至共同潛在空間，使形態表示蘊含分子資訊。預訓練資料集包含超過 47,000 張 H&E 切片及其配對分子數據。模型架構細節（如視覺編碼器類型、分子編碼器設計、對齊損失函數形式、優化策略）在摘錄中未揭露。推論階段僅需影像輸入即可獲得切片級嵌入，支援下游分類、迴歸與生存分析任務。與現有方法關鍵差異在於：不依賴影像級自監督目標或主觀病理標籤，而是以分子剖面作為監督信號，實現形態與分子的語義對齊，從而獲得更具生物學意義的全切片表示。摘錄未提供具體模組架構、損失函數公式、訓練超參數或推論流程細節。

## 結果
摘錄未提供可驗證數字。定性結論指出：THREADS 在 107 項腫瘤學任務上持續優於領先的全切片基礎模型與監督式基線；展現出強大的外部隊列遷移能力；具備高標籤效率，即在少量標註資料下仍能維持性能。這些結果支持分子導向預訓練能有效學習通用全切片表示。

## 限制與展望
資料限制：預訓練依賴配對形態-分子數據，獲取成本高且可能有選擇偏誤；評估僅涵蓋 107 任務，未說明癌症類型廣度與樣本分布。方法限制：摘錄未揭露架構、對齊機制與訓練細節，難以評估計算效率與擴展性；跨模態對齊可能受分子數據噪聲與異質性影響。部署風險：臨床應用需驗證不同掃描儀、染色批次與族群的穩健性。後續方向：作者建議整合更多種分子、空間與臨床模態，擴展至更廣泛任務。依目前可取得資料，無法確認具體失效模式、公平性指標或監管合規性評估。
