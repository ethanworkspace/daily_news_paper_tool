# 論文 04：A dual-path scenario-guided framework for maritime object detection under heterogeneous sea conditions

- 日期：2026-11-22
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Frontiers in Robotics and AI
- Venue：Frontiers in Robotics and AI
- 發布時間：2026-11-17T00:00:00+00:00
- URL：https://doi.org/10.3389/frobt.2026.1865853
- PDF：https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2026.1865853/pdf
- DOI：10.3389/frobt.2026.1865853
- arXiv：
- 影響指標：2yr_mean_citedness=5.64, h_index=113, i10_index=1464 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Frontiers in Robotics and AI
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1804（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Maritime object detection is a critical component for Unmanned Surface Vehicles (USVs) yet faces dual challenges: target geometric deformation induced by complex sea states and the identification of sparse, small-scale objects in open waters. However, conventional “one-size-fits-all” optimization strategies often fail to simultaneously balance feature alignment in dynamic scenes with regression precision in static scenarios. To address this deficiency, we propose Hy-YOLO, a scenario-guided framework that offers specialized optimization paths. This framework first establishes a universal attention-aware baseline to ensure excellent scenario generalization. Building on this foundation, it introduces a dual-path optimization mechanism: (1) For complex dynamic environments, the Hy-YOLO-G (Geometric) variant integrates Deformable Conv (DCNv3) to geometrically align features of non-rigid targets; (2) For sparse small-object scenarios, the Hy-YOLO-L (Localization) variant employs a hybrid loss function combining SIoU and Focal EIoU to enforce strict geometric constraints and hard sample mining. Unlike fully autonomous black-box models, Hy-YOLO provides a deterministic engineering selection law based on maritime imaging characteristics. Extensive experiments on YOLOv8 and YOLOv13 baselines demonstrate that this scenario-guided strategy yields superior performance. Specifically, Hy-YOLO-G improves mAP@50 by 1.5 percentage points on complex datasets (WSODD), while Hy-YOLO-L achieves a 4.2 percentage point boost on small-object datasets (Flow). Furthermore, robustness tests under synthetic fog and glare conditions confirm the framework’s reliability. Ultimately, this work offers a flexible and efficient solution for the deployment of USVs under extreme and diverse maritime conditions.

## 背景與目的
本研究主題為「A dual-path scenario-guided framework for maritime object detection under heterogeneous sea conditions」。Maritime object detection is a critical component for Unmanned Surface Vehicles (USVs) yet faces dual challenges: target geometric deformation induced by complex sea states and the identification of sparse, small-scale objects in open waters. However, conventional “one-size-fits-all” optimization strategies often fail to simultaneously balance feature alignment in dynamic scenes with regression precision in static scenarios. To address this deficiency, we propose Hy-YOLO, a scenario-guided framework that offers specialized optimization paths. This framework first establishes a universal attention-aware baseline to ensure excellent scenario generalization. Building on this foundation, it intr 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
