# 論文 02：A temporal-evolving adaptive learning framework with integrated explainable AI dynamic behavioral pattern recognition.

- 日期：2026-11-24
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Frontiers in artificial intelligence
- Venue：Frontiers in artificial intelligence
- 發布時間：2026-01-01T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43011061/
- PDF：https://pmc.ncbi.nlm.nih.gov/articles/PMC13748219/
- DOI：10.3389/frai.2026.1929687
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2444（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Concept drift, data distributions shifting over time, degrades static machine-learning classifiers built on the independent and identically distributed (i.i.d.) assumption, raising false-negative rates across network intrusion detection, financial fraud analytics, and health monitoring. Adaptive methods exist to counter drift, but nearly all sacrifice interpretability, ruling them out for regulated deployments. Temporal Evolving Adaptive Learning with Explainable Artificial Intelligence (TEAL-XAI), a Temporal Evolving Adaptive Learning framework introduced here, maintains drift robustness, interpretability, and computational efficiency simultaneously rather than trading one for the others. It rests on three components: exponential temporal decay weighting [w t = exp(-λ (T - t)), with an empirically validated optimal λ of 0.05]; adaptive sliding-window retraining that recalibrates its decision threshold at every window; and a closed-loop SHapley Additive exPlanations (SHAP) module whose feature attributions steer feature selection each retraining cycle, rather than only explaining results afterward. Tested against four baselines, including a four-layer Deep Neural Network (DNN), on Knowledge Discovery and Data Mining Cup 1999 (KDD Cup 1999), the Network Security Laboratory Knowledge Discovery in Databases (NSL-KDD), and the newer University of New South Wales-Network Benchmark 15 (UNSW-NB15) benchmark, TEAL-XAI reaches 99.73% accuracy, 99.71% F1-score, and 0.9998 area under the curve-receiver operating characteristic curve (AUC-ROC) on the first benchmark, with paired t-tests, Wilcoxon signed-rank tests, and McNemar's tests confirming significance (p < 0 0.05 for all three tests; p < 0.005 for the t-test and McNemar's test). Under sudden concept drift, it is it is 9.9 and 10.5 times more resilient than Random Forest and the DNN baseline, respectively, losing 0.61 percentage points against their 6.04 and 6.41. On UNSW-NB15, it ties for the best F1-score (94.27%) among the five models. Still, it does not carry over the cross-validation and drift-resilience edge seen on the older benchmarks, a mixed result reported honestly rather than smoothed over. A six-configuration ablation study attributes gains to each component, temporal SHAP tracking shows that the explanations adapt rather than remain static, and cross-dataset transfer confirms that the framework generalizes beyond memorizing a single benchmark.

## 背景與目的
本研究主題為「A temporal-evolving adaptive learning framework with integrated explainable AI dynamic behavioral pattern recognition.」。Concept drift, data distributions shifting over time, degrades static machine-learning classifiers built on the independent and identically distributed (i.i.d.) assumption, raising false-negative rates across network intrusion detection, financial fraud analytics, and health monitoring. Adaptive methods exist to counter drift, but nearly all sacrifice interpretability, ruling them out for regulated deployments. Temporal Evolving Adaptive Learning with Explainable Artificial Intelligence (TEAL-XAI), a Temporal Evolving Adaptive Learning framework introduced here, maintains drift robustness, interpretability, and computational efficiency simultaneously rather than trading one for the others. I 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
