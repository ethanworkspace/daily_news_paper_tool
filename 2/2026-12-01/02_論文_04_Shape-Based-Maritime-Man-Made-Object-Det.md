# 論文 04：Shape-Based Maritime Man-Made Object Detection Using Deep Learning Fusion-Based Neural Network and Region-Based Methods

- 日期：2026-12-01
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Machines
- Venue：Machines
- 發布時間：2026-11-04T00:00:00+00:00
- URL：https://doi.org/10.3390/machines14111300
- PDF：https://www.preprints.org/frontend/manuscript/20ca56502e9555ad86731f56b6ff5559/download_pub
- DOI：10.3390/machines14111300
- arXiv：
- 影響指標：2yr_mean_citedness=4.70, h_index=79, i10_index=2144 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Machines
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2078（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Maritime search-and-rescue (SAR) operations typically involve scanning vast sea areas for sparse targets with often unknown appearances, making the process highly labour- and capital-intensive. Automating this task using reconnaissance drones and computer vision offers a significant operational advantage. This study investigates the detection of man-made objects in marine backgrounds without prior knowledge of their specific appearance, relying instead on characteristic visual patterns and shape primitives. To achieve this, two distinct algorithms were developed: a deep learning fusion-based neural network (integrating a convolutional edge filter, an autoencoder, and an artificial neural network) and a classical region-based detector utilizing Canny edge detection and geometric trimming. Both methods were trained and evaluated for binary object presence detection (patch-level classification) using six-fold grouped cross-validation on a custom, balanced dataset of 37,032, 128 × 128 image patches featuring ships, offshore platforms, and wind turbines. Performance was assessed using standard confusion matrix metrics. The fusion-based neural network achieved an exceptional mean F1 score of 0.985 (minimum 0.973 across folds), outperforming baseline networks lacking edge and autoencoder layers. Conversely, while the classical region-based method yielded a lower mean F1 score of 0.686, it demonstrated an outstanding real-time processing speed of 143 frames per second (FPS). To leverage the complementary speed and accuracy of both detectors for future drone-based SAR missions, a conceptual hybrid integration framework combining both methods is outlined. The findings demonstrate that emphasizing shape primitives significantly enhances classification robustness against wave textures and solar reflections for large maritime structures and their structural segments, while highlighting the need for future multi-scale extensions to address small SAR targets and noting that generalization to independent external datasets has not yet been empirically tested.

## 背景與目的
本研究主題為「Shape-Based Maritime Man-Made Object Detection Using Deep Learning Fusion-Based Neural Network and Region-Based Methods」。Maritime search-and-rescue (SAR) operations typically involve scanning vast sea areas for sparse targets with often unknown appearances, making the process highly labour- and capital-intensive. Automating this task using reconnaissance drones and computer vision offers a significant operational advantage. This study investigates the detection of man-made objects in marine backgrounds without prior knowledge of their specific appearance, relying instead on characteristic visual patterns and shape primitives. To achieve this, two distinct algorithms were developed: a deep learning fusion-based neural network (integrating a convolutional edge filter, an autoencoder, and an artificial neural net 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
