# 論文 05：EXTREPSO: An Energy Estimator Based on Machine Learning with PSO Optimization for UASNs

- 日期：2026-11-24
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Eng—Advances in Engineering
- Venue：Eng—Advances in Engineering
- 發布時間：2026-11-13T00:00:00+00:00
- URL：https://doi.org/10.3390/eng7110645
- PDF：https://riuma.uma.es/bitstreams/76f6b1fd-ee56-4a4a-90b4-028b56250eef/download
- DOI：10.3390/eng7110645
- arXiv：
- 影響指標：2yr_mean_citedness=5.87, h_index=42, i10_index=292 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Eng—Advances in Engineering
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1663（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Underwater acoustic sensor networks (UASNs) are severely affected by propagation delay, limited bandwidth, and constrained node energy. This work presents EXTREPSO, a machine learning framework that combines an Extra Trees Regressor with Particle Swarm Optimization (PSO) for offline hyperparameter tuning of a hop-level energy-efficiency predictor. The target is derived from Aqua-Sim NG trace fields using the payload size, the simulator Tx_power field, and observed hop delay. Aqua-Sim NG defines PT as transmitted signal power in watts, so the target has dimensional units of bit/J; however, because the observed hop delay includes propagation and protocol-related waiting, it is treated as an operational trace-derived metric rather than a state-resolved modem-energy measurement. In the original 80:20 benchmark, Extra Trees was the strongest baseline among seven classical ML and three DL models. A leakage-resistant sender-grouped outer five-fold evaluation with inner grouped validation was subsequently used to compare baseline Extra Trees, PSO-tuned Extra Trees, and an interpretable inverse-power baseline on untouched test folds. PSO tuning produced a modest average improvement over baseline Extra Trees (mean RMSE 2107.31 versus 2230.58), but the improvement was not consistent across folds; the inverse-power baseline achieved the lowest mean RMSE (1765.88). A separate five-run equal-budget PSO/GWO sensitivity check also found no meaningful superiority of PSO over GWO. These results support the trace-driven prediction and hyperparameter-tuning workflow while limiting claims of universal optimizer benefit or direct network-energy improvement.

## 背景與目的
本研究主題為「EXTREPSO: An Energy Estimator Based on Machine Learning with PSO Optimization for UASNs」。Underwater acoustic sensor networks (UASNs) are severely affected by propagation delay, limited bandwidth, and constrained node energy. This work presents EXTREPSO, a machine learning framework that combines an Extra Trees Regressor with Particle Swarm Optimization (PSO) for offline hyperparameter tuning of a hop-level energy-efficiency predictor. The target is derived from Aqua-Sim NG trace fields using the payload size, the simulator Tx_power field, and observed hop delay. Aqua-Sim NG defines PT as transmitted signal power in watts, so the target has dimensional units of bit/J; however, because the observed hop delay includes propagation and protocol-related waiting, it is treated as an op 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
