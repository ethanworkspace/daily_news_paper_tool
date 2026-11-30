# 論文 02：Global seamount detection using machine learning

- 日期：2026-09-30
- 來源層級：Tier 1（頂級期刊）（海事）
- 期刊/會議/來源：Earth and Planetary Science Letters
- Venue：Earth and Planetary Science Letters
- 發布時間：2026-10-01T00:00:00+00:00
- URL：https://doi.org/10.1016/j.epsl.2026.120368
- PDF：
- DOI：10.1016/j.epsl.2026.120368
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1451（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Volcanic in origin, seamounts are widely scattered throughout the world’s ocean basins. Research ships with single beam and multibeam echo-sounders have discovered many small seamounts and some large ones while satellite altimetry has found many large seamounts and some small ones. The exact number of seamounts in the world’s ocean basins is, however, unknown. Here we use machine learning in an attempt to locate all seamounts, to estimate their height, area and volume, and to speculate on their origin. We use the seamounts that have already found along ship track from single beam. echo-sounder data and from the satellite-derived vertical gravity gradient as a ‘ground truth’ data set and a GEBCO 2025 grid which combines shipboard single beam and multibeam (swath) bathymetry data with predicted bathymetry from satellite altimeter data in regions of sparse ship tracks as an ‘input’ data set. The two data sets are used to determine the 6 main attributes (channels) of seamounts, 4 of which refer to their directional slopes, and then are used to train the model. Finally, we use the model together with morphological based post-processing algorithms to update the global seamount census and assess their precision, recall and F1-score. Results show that machine learning predicts up to factors of 1.8–2.7 more seamounts than previous ground truth studies, 28,434 of which rise 1 km and higher above the surrounding depths of the ocean floor.

## 背景與目的
本研究主題為「Global seamount detection using machine learning」。Volcanic in origin, seamounts are widely scattered throughout the world’s ocean basins. Research ships with single beam and multibeam echo-sounders have discovered many small seamounts and some large ones while satellite altimetry has found many large seamounts and some small ones. The exact number of seamounts in the world’s ocean basins is, however, unknown. Here we use machine learning in an attempt to locate all seamounts, to estimate their height, area and volume, and to speculate on their origin. We use the s 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Global seamount detection using machine learning 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
