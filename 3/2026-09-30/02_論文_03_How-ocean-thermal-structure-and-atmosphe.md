# 論文 03：How ocean thermal structure and atmospheric steering govern typhoon evolution: evidence from interpretable machine learning

- 日期：2026-09-30
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Environmental Research Communications
- Venue：Environmental Research Communications
- 發布時間：2026-10-01T00:00:00+00:00
- URL：https://doi.org/10.1088/2515-7620/aeabf0
- PDF：https://iopscience.iop.org/article/10.1088/2515-7620/aeabf0/pdf
- DOI：10.1088/2515-7620/aeabf0
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2085（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Reliable typhoon forecasting demands both predictive accuracy and physical transparency. This study develops a tree-based framework for simultaneous multi-step prediction of typhoon trajectory and intensity in Western North Pacific (WNP), and applies SHapley additive explanations (SHAP) to quantify the contribution of individual environmental drivers to each forecast. The framework integrates Japan Meteorological Agency Best Track data (1977–2024) with ERA5 and ORAS5 reanalyses, incorporating mean potential temperature over 0–100 m (T 100), a predictor largely overlooked in favour of sea surface temperature, together with upper ocean heat content (OHC) and thermocline depth, within a 780-dimensional 72 h lagged feature space. Among three tree-based architectures evaluated under identical conditions, XGBoost performs best across all targets and horizons: at + 24 h on the independent 2020–2024 test set it attains RMSE of 1.90 ∘ and 2.92 ∘ for latitude and longitude and 11.9 hPa and 16.2 kt for central pressure (CP) and maximum wind speed (MW). This has effect of reducing RMSE by about 45% (track) and 24%–25% (intensity) relative to persistence, with bootstrap 95% confidence intervals excluding zero in every case, and by 9% and 13% relative to random forest for CP and MW. elbow-based feature selection shows trajectory converges on a compact predictor subset whereas intensity demands a richer feature space. SHAP analysis reveals a physically coherent horizon-dependent shift: at + 6 h kinematic persistence governs both track and intensity, while at + 24 h large-scale steering flow dominates track displacement and ocean–atmosphere thermodynamic forcing progressively takes over intensity. T 100 exhibits a sharp nonlinear threshold near 26 ∘ C that is robust across the test period and encodes upper OHC dynamics without explicit parameterisation. By coupling statistically significant forecast skill with transparent, physics-consistent attribution, the framework offers a physically interpretable complement to black-box systems for typhoon guidance in the WNP.

## 背景與目的
本研究主題為「How ocean thermal structure and atmospheric steering govern typhoon evolution: evidence from interpretable machine learning」。Reliable typhoon forecasting demands both predictive accuracy and physical transparency. This study develops a tree-based framework for simultaneous multi-step prediction of typhoon trajectory and intensity in Western North Pacific (WNP), and applies SHapley additive explanations (SHAP) to quantify the contribution of individual environmental drivers to each forecast. The framework integrates Japan Meteorological Agency Best Track data (1977–2024) with ERA5 and ORAS5 reanalyses, incorporating mean potential tempera 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 How ocean thermal structure and atmospheric steering govern typhoon evolution: evidence from interpretable machine learning 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
