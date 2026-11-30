# 論文 01：UNIQAT: An open‐source toolkit for reproducible image quality assessment in marine surveys

- 日期：2026-10-11
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Methods in Ecology and Evolution
- Venue：Methods in Ecology and Evolution
- 發布時間：2026-10-12T00:00:00+00:00
- URL：https://doi.org/10.1111/2041-210x.70431
- PDF：https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/2041-210x.70431
- DOI：10.1111/2041-210x.70431
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2307（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Modern marine surveys generate tens of thousands of underwater images per expedition, yet many are unusable due to image quality deterioration. Manual quality screening is labour‐intensive, subjective and inconsistent across observers and teams, hindering reproducible science, creating large backlogs of unprocessed imagery, and limiting real‐time algorithmic and robotic applications. We present UNIQAT (UNderwater Image Quality Assessment Toolkit), an open‐source Python toolkit for automated underwater image quality assessment. The toolkit computes reference‐free quality metrics across nine categories of image characteristics relevant to underwater images, such as colour cast, turbidity and contrast loss. Metrics can be combined with user‐defined weights into task‐specific quality scores tailored to different ecological applications. High‐performance computing (HPC)‐aware multiprocessing and optional deep learning architectures for metric approximation support processing at scales matching modern survey data collection. We evaluated UNIQAT on 130,845 images from nine coral reef surveys conducted by the Australian Institute of Marine Science; every result reported in the main text was produced by the traditional metrics pipeline, with no deep learning model involved, and a separate training demonstration is reported in the . The traditional metrics pipeline, run as 48 CPU workers on a 64‐core cluster node, processed 7.9 4K‐images/s, with processing time scaling linearly with image count (r 2 = 0.98). The resulting quality scores captured expected patterns of image modulation based on the environmental context of the imaged scenes: All nine surveys showed negative depth–quality correlations (r = −0.16 to −0.89), consistent with the depth‐dependent deterioration of image quality in underwater environments. Cross‐survey metric profiles were highly consistent (mean Spearman ρ = 0.99 across all 36 pairwise comparisons, minimum 0.96), confirming measurement stability across different dates, locations, camera systems and environmental conditions. Synthesis. UNIQAT can help deliver objective and tunable image quality metrics in a versatile toolkit that enables transparent reporting and supports unsupervised quality assessment for applications in marine monitoring and robotics.

## 背景與目的
本研究主題為「UNIQAT: An open‐source toolkit for reproducible image quality assessment in marine surveys」。Modern marine surveys generate tens of thousands of underwater images per expedition, yet many are unusable due to image quality deterioration. Manual quality screening is labour‐intensive, subjective and inconsistent across observers and teams, hindering reproducible science, creating large backlogs of unprocessed imagery, and limiting real‐time algorithmic and robotic applications. We present UNIQAT (UNderwater Image Quality Assessment Toolkit), an open‐source Python toolkit for automated underwater image quality 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 UNIQAT: An open‐source toolkit for reproducible image quality assessment in marine surveys 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
