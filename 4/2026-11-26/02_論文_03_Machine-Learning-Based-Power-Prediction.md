# 論文 03：Machine Learning-Based Power Prediction in Large-Scale Wave Energy Farms Using Spatial Coordinates

- 日期：2026-11-26
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Journal of Data Processing
- Venue：Journal of Data Processing
- 發布時間：2026-11-26T00:00:00+00:00
- URL：https://doi.org/10.6025/jdp/2026/16/4/212-230
- PDF：https://doi.org/10.6025/jdp/2026/16/4/212-230
- DOI：10.6025/jdp/2026/16/4/212-230
- arXiv：
- 影響指標：2yr_mean_citedness=0.00, h_index=2, i10_index=0 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Journal of Data Processing
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://doi.org/10.6025/jdp/2026/16/4/212-230
- 全文字數：58306（pages=19, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Optimizing the spatial layout of large-scale Wave Energy Converter (WEC) farms is critical for maximizing energy capture, but evaluating candidate configurations using high fidelity hydrodynamic simulations is computationally prohibitive. This study investigates the feasibility of using machine learning based surrogate models to predict the total aggregate power output of WEC farms using exclusively the spatial coordinates of individual converters. Utilizing the UCI Large-scale Wave Energy Farm dataset across four distinct scenarios (Perth and Sydney; 49 and 100 WECs), we implemented a rigorous data-preprocessing pipeline that aggregated duplicate layouts to prevent train-test data leakage. We evaluated multiple regression algorithms, including Ridge, Random Forest, Extra Trees, and Histogram based Gradient Boosting. The results Prove that nonlinear tree-based ensembles effectively capture the complex spatial dependencies of wave farm hydrodynamics. Histogram-based Gradient Boosting emerged as the optimal model for three out of four datasets, achieving a peak coefficient of determination (R 2 ) of 0.9557 and a Mean Absolute Percentage Error (MAPE) of 0.266% for the Sydney 49-WEC configuration. While predictive performance slightly decreased for the higher-dimensional 100-WEC layouts, the models consistently maintained sub-1% MAPE across all scenarios. These findings confirm that coordinate only machine learning models can serve as highly accurate, computationally efficient surrogates for hydrodynamic simulations. This approach holds significant promise for accelerating WEC farm layout optimization, enabling real time digital twin applications, and supporting the scalable integration of wave energy into renewable power systems.

## 背景與目的
本研究主題為「Machine Learning-Based Power Prediction in Large-Scale Wave Energy Farms Using Spatial Coordinates」。Optimizing the spatial layout of large-scale Wave Energy Converter (WEC) farms is critical for maximizing energy capture, but evaluating candidate configurations using high fidelity hydrodynamic simulations is computationally prohibitive. This study investigates the feasibility of using machine learning based surrogate models to predict the total aggregate power output of WEC farms using exclusively the spatial coordinates of individual converters. Utilizing the UCI Large-scale Wave Energy Farm dataset across four distinct scenarios (Perth and Sydney; 49 and 100 WECs), we implemented a rigorous data-preprocessing pipeline that aggregated duplicate layouts to prevent train-test data leakage.  依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
