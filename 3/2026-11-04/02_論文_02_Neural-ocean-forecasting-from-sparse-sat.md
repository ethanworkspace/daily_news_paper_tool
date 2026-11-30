# 論文 02：Neural ocean forecasting from sparse satellite-derived observations: A case study for SSH dynamics and altimetry data

- 日期：2026-11-04
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Environmental Data Science
- Venue：Environmental Data Science
- 發布時間：2026-11-05T00:00:00+00:00
- URL：https://doi.org/10.1017/eds.2026.10063
- PDF：https://www.cambridge.org/core/services/aop-cambridge-core/content/view/14DAB7B17C8D524086F2AE14345DF3BB/S2634460226100636a.pdf/div-class-title-neural-ocean-forecasting-from-sparse-satellite-derived-observations-a-case-study-for-ssh-dynamics-and-altimetry-data-div.pdf
- DOI：10.1017/eds.2026.10063
- arXiv：2512.22152
- 影響指標：N/A
- 影響指標來源：
- 引用數：4
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1578（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
We present an end-to-end deep learning framework for short-term forecasting of global sea surface dynamics based on sparse satellite altimetry data. Building on two state-of-the-art architectures: U-Net and 4DVarNet, originally developed for image segmentation and spatiotemporal interpolation, respectively, we adapt the models to forecast the sea level anomaly (SLA) and sea surface currents over a seven-day horizon using sequences of sparse nadir altimeters observations. The model is trained on data from the GLORYS12 operational ocean reanalysis, with synthetic nadir sampling patterns applied to simulate realistic observational coverage. The forecasting task is formulated as a sequence-to-sequence mapping, with the input comprising partial SLA snapshots and the target being the corresponding future full-field SLA maps. We evaluate model performance using (i) normalized root mean squared error (nRMSE), (ii) averaged effective resolution, (iii) percentage of correctly predicted velocities, magnitudes and angles, and benchmark results against the operational Mercator Ocean forecast product. Results show that end-to-end neural forecasts outperform the baseline across all lead times, with particularly notable improvements in high variability regions. Our framework is developed within the OceanBench benchmarking initiative, promoting reproducibility and standardized evaluation in ocean machine learning. These results demonstrate the feasibility and potential of end-to-end neural forecasting models for operational oceanography, even in data-sparse conditions.

## 背景與目的
本研究主題為「Neural ocean forecasting from sparse satellite-derived observations: A case study for SSH dynamics and altimetry data」。We present an end-to-end deep learning framework for short-term forecasting of global sea surface dynamics based on sparse satellite altimetry data. Building on two state-of-the-art architectures: U-Net and 4DVarNet, originally developed for image segmentation and spatiotemporal interpolation, respectively, we adapt the models to forecast the sea level anomaly (SLA) and sea surface currents over a seven-day horizon using sequences of sparse nadir altimeters observations. The model is trained on data from the GLORYS 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Neural ocean forecasting from sparse satellite-derived observations: A case study for SSH dynamics and altimetry data 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
