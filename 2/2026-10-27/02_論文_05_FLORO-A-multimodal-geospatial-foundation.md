# 論文 05：FLORO: A multimodal geospatial foundation model for ecological remote sensing across sensors and scales

- 日期：2026-10-27
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：ISPRS Journal of Photogrammetry and Remote Sensing
- Venue：ISPRS Journal of Photogrammetry and Remote Sensing
- 發布時間：2026-10-28T00:00:00+00:00
- URL：https://doi.org/10.1016/j.isprsjprs.2026.10.008
- PDF：https://www.sciencedirect.com/science/article/pii/S0924271626005058/pdf
- DOI：10.1016/j.isprsjprs.2026.10.008
- arXiv：2605.28174
- 影響指標：N/A
- 影響指標來源：
- 引用數：2
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2612（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/jorlrodriguezg/floro
- 配對 Repo：jorlrodriguezg/floro

## 摘要
The proliferation of remote sensing platforms has generated an unprecedented diversity of Earth observation data, creating both the opportunity and the challenge of extracting transferable knowledge across sensors, scales, and environments. Foundation models have emerged as a promising framework for this challenge, leveraging large datasets to learn representations that generalize across tasks and sensing conditions in real-world Earth observation. However, many current approaches rely on very large pretraining datasets and remain constrained by fixed sensor configurations, limited observation-type flexibility, or narrow evaluation settings. These limitations are particularly relevant for ecological and environmental applications, where data are often heterogeneous across platforms, resolutions, and data sources. We introduce FLORO, a multimodal geospatial foundation model designed to learn transferable representations from a comparatively small, heterogeneous remote-sensing pretraining dataset. FLORO is pretrained using masked autoencoding on a heterogeneous combination of Sentinel-1, Sentinel-2, SkySAT imagery, terrain data, and UAV-derived products. To accommodate real-world sensor variability, FLORO incorporates availability-aware inputs that indicate which spectral bands and auxiliary observations are present in each sample, enabling a unified input space across heterogeneous sensor configurations. We evaluated FLORO on the PANGAEA benchmark under a frozen-encoder protocol across scene classification, segmentation, and regression tasks. Despite being pretrained on a smaller dataset than competing foundation models, FLORO achieved strong and stable transfer across optical, optical-SAR, and optical-elevation benchmarks spanning medium-resolution satellite, airborne, and ultra-high-resolution UAV imagery. FLORO obtained the second-best average segmentation performance across six PANGAEA benchmarks, the third-best average rank across three scene-classification benchmarks, and excelled in regression tasks, while qualitative results showed improved preservation of spatial structure in flood, urban, biomass, and canopy-height prediction settings. Overall, these results position FLORO as a practical framework for ecological and environmental monitoring under heterogeneous sensing conditions. To support benchmarking and reproducibility, the source code and PANGAEA evaluation integration, including access to the benchmark datasets, are available at https://github.com/jorlrodriguezg/floro , with pretrained model checkpoints at https://huggingface.co/jorlrodriguezg/floro .

## 背景與目的
本研究主題為「FLORO: A multimodal geospatial foundation model for ecological remote sensing across sensors and scales」。The proliferation of remote sensing platforms has generated an unprecedented diversity of Earth observation data, creating both the opportunity and the challenge of extracting transferable knowledge across sensors, scales, and environments. Foundation models have emerged as a promising framework for this challenge, leveraging large datasets to learn representations that generalize across tasks and sensing conditions in real-world Earth observation. However, many current approaches rely on very large pretraining dat 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 FLORO: A multimodal geospatial foundation model for ecological remote sensing across sensors and scales 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
