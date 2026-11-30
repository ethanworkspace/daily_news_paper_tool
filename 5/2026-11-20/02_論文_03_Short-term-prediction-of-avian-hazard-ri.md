# 論文 03：Short-term prediction of avian hazard risk across airfields using machine learning and weather data

- 日期：2026-11-20
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Transportation Research Interdisciplinary Perspectives
- Venue：Transportation Research Interdisciplinary Perspectives
- 發布時間：2026-11-21T00:00:00+00:00
- URL：https://doi.org/10.1016/j.trip.2026.102375
- PDF：https://www.sciencedirect.com/science/article/pii/S2590198226005403/pdf
- DOI：10.1016/j.trip.2026.102375
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：11
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1611（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
This study employed three machine learning algorithms to address limitations in Next Generation Weather Radar (NEXRAD)-based bird activity risk forecasting by modeling eight weather features from the National Oceanic and Atmospheric Administration (NOAA) to predict Aircraft Hazard Advisory System (AHAS) risk categories up to three hours in advance. The prediction target was the AHAS NEXRAD-derived risk score provided by the Department of the Air Force Safety Center, which characterizes bird activity within radar sectors rather than observed bird-strike events. Long short-term memory recurrent neural network (LSTM-RNN), XGBoost, and Bayesian multinomial logistic regression (BMLR) models were evaluated across four US airfields. An ensemble of LSTM-RNN and XGBoost achieved the highest predictive accuracy, ranging from approximately 80% to 93% across the four airfields, with F1 scores of approximately 0.80. McNemar tests indicated statistically significant differences in classification performance among the evaluated models. The results demonstrate the feasibility of using weather-informed machine learning to extend AHAS risk prediction beyond contemporaneous NEXRAD observations and support multi-hour aviation risk assessment across geographically distinct airfields. Such forecasts could supplement existing bird-activity information during preflight planning and operational risk management. The full Python scripts, imputed datasets, and original AHAS risk data used in the analysis are archived in Zenodo (DOIs: 10.5281/zenodo.15760325, 10.5281/zenodo.22310818, and 10.5281/zenodo.22310839).

## 背景與目的
本研究主題為「Short-term prediction of avian hazard risk across airfields using machine learning and weather data」。This study employed three machine learning algorithms to address limitations in Next Generation Weather Radar (NEXRAD)-based bird activity risk forecasting by modeling eight weather features from the National Oceanic and Atmospheric Administration (NOAA) to predict Aircraft Hazard Advisory System (AHAS) risk categories up to three hours in advance. The prediction target was the AHAS NEXRAD-derived risk score provided by the Department of the Air Force Safety Center, which characterizes bird activity within radar se 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Short-term prediction of avian hazard risk across airfields using machine learning and weather data 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
