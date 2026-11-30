# 論文 02：Predicting oceanic significant wave height using physics-augmented machine learning

- 日期：2026-11-16
- 來源層級：Tier 3（海事頂刊）（海事）
- 期刊/會議/來源：Ocean Engineering
- Venue：Ocean Engineering
- 發布時間：2026-11-17T00:00:00+00:00
- URL：https://doi.org/10.1016/j.oceaneng.2026.129426
- PDF：https://www.sciencedirect.com/science/article/pii/S0029801826052601/pdf
- DOI：10.1016/j.oceaneng.2026.129426
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1364（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Significant wave height is a key statistic for marine operations. Physical constraints must be considered for data-driven machine learning models to ensure consistency with the underlying wave dynamics. We develop a residual neural network to predict significant wave height in the waters surrounding Japan. The predictors are significant wave height, mean wave period, mean wave direction, model bathymetry, 10 metre wind speed, and 10 metre wind direction. We enhance the model with two physics-informed considerations. Firstly, swells propagating into the region of interest result in unobserved external wave information which can degrade prediction accuracy. To combat this, we use the mean group speed to construct a border that insulates against boundary-condition uncertainty from incoming swells, reducing the mean-squared testing error near domain boundaries by up to 9.5%. Secondly, we adapt the size of the spatial convolutional kernels to account for wave speed. We estimate mean group speeds from the data to define two physics-based spatial kernel sizes. The adaptation of the convolutional kernels further reduces the mean-squared testing error by 6.5%. Finally, a Shapley value analysis indicates that model directional data are unnecessary as wave and wind directionality are implicitly learned by the model via spatiotemporal trends in the data.

## 背景與目的
本研究主題為「Predicting oceanic significant wave height using physics-augmented machine learning」。Significant wave height is a key statistic for marine operations. Physical constraints must be considered for data-driven machine learning models to ensure consistency with the underlying wave dynamics. We develop a residual neural network to predict significant wave height in the waters surrounding Japan. The predictors are significant wave height, mean wave period, mean wave direction, model bathymetry, 10 metre wind speed, and 10 metre wind direction. We enhance the model with two physics-informed considerations 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Predicting oceanic significant wave height using physics-augmented machine learning 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
