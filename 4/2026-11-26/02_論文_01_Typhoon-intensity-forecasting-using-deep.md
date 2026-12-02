# 論文 01：Typhoon intensity forecasting using deep learning and physics-guided SHIPS-based predictors

- 日期：2026-11-26
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Communications Earth & Environment
- Venue：Communications Earth & Environment
- 發布時間：2026-11-26T00:00:00+00:00
- URL：https://doi.org/10.1038/s43247-026-04229-w
- PDF：https://www.nature.com/articles/s43247-026-04229-w_reference.pdf
- DOI：10.1038/s43247-026-04229-w
- arXiv：
- 影響指標：2yr_mean_citedness=11.89, h_index=121, i10_index=2192 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Communications Earth & Environment
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://www.nature.com/articles/s43247-026-04229-w_reference.pdf
- 全文字數：81776（pages=16, ocr_pages=0）
- GitHub/Code：https://github.com/GenericMappingTools/gshhg-gmt
- 配對 Repo：GenericMappingTools/gshhg-gmt

## 摘要
Current tropical cyclone intensity forecasting faces a dilemma: deep learning often dilutes explicit physical features by ingesting raw data, while traditional statistical models lose critical spatial structures by compressing screened predictors into 1-Dimentional scalars. To address this, we propose an attention-based deep learning framework that ingests physically screened predictors reconstructed into explicit 2-Dimentional spatial fields. Quantitatively, the proposed model achieves a highly competitive 24-hour mean absolute error of 3.85 m·s⁻¹, outperforming most advanced deep learning baselines. Notably, it demonstrates superior predictive skill over official operational forecasts at 24–48 hour, and maintains robust accuracy comparable to leading official agencies during 72–120 hour. Beyond yielding steady 48–120 hour predictions, our spatial attention analysis reveals that the network intrinsically recognizes the distinct thermodynamic roles of different oceanic variables. Autonomously, the model focuses on the inner-core Sea Surface Temperature for immediate intensity potential, while progressively shifting its attention toward broader Ocean Heat Content to capture long-term environmental interactions. These findings emphasize that the inherent physical meaning of input variables is paramount in meteorological deep learning training. Integrating domain-knowledge-guided feature screening compels black-box models to capture genuine thermodynamic mechanisms, ensuring predictions are physically sound rather than merely statistically driven.

## 背景與目的
本研究主題為「Typhoon intensity forecasting using deep learning and physics-guided SHIPS-based predictors」。Current tropical cyclone intensity forecasting faces a dilemma: deep learning often dilutes explicit physical features by ingesting raw data, while traditional statistical models lose critical spatial structures by compressing screened predictors into 1-Dimentional scalars. To address this, we propose an attention-based deep learning framework that ingests physically screened predictors reconstructed into explicit 2-Dimentional spatial fields. Quantitatively, the proposed model achieves a highly competitive 24-hour mean absolute error of 3.85 m·s⁻¹, outperforming most advanced deep learning baselines. Notably, it demonstrates superior predictive skill over official operational forecasts at 2 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
