# 論文 04：Machine learning based mesh movement for non-hydrostatic tsunami simulation

- 日期：2026-12-02
- 來源層級：Tier 3（海事頂刊）（海事）
- 期刊/會議/來源：Ocean Modelling
- Venue：Ocean Modelling
- 發布時間：2026-11-18T00:00:00+00:00
- URL：https://doi.org/10.1016/j.ocemod.2026.102866
- PDF：https://arxiv.org/pdf/2603.06152
- DOI：10.1016/j.ocemod.2026.102866
- arXiv：2603.06152
- 影響指標：2yr_mean_citedness=3.77, h_index=134, i10_index=1489 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Ocean Modelling
- 引用數：1
- 解析程度：fulltext / html
- 全文來源：https://arxiv.org/html/2603.06152
- 全文字數：93065（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
This study investigates the use of machine learning based mesh movement method, specifically the Universal Mesh Movement Network (UM2N), with depth integrated non-hydrostatic shallow water models. Motivation for this comes from the need for models which balance efficiency and accuracy for use in probabilistic coastal hazard assessment. Implementations are built on the discontinuous Galerkin finite-element (DG-FE) based software, Thetis, which leverages the partial differential equation (PDE) framework Firedrake for automated code generation. Verification on benchmark test cases and validation against laboratory measurements of coastal hazards, focusing on tsunami propagation, run-up, and inundation is performed. In these tests, the UM2N-driven meshes help resolve key non-hydrostatic dynamics including wave refraction over a conical shoal, run-up with wetting-drying on a conical island, and tsunami inundation in the Monai Valley laboratory benchmark, and yield numerical solutions in close agreement with reference fine-mesh computations and measured data. Notably, in the Monai Valley case, UM2N achieves a ∼ 91 % reduction in wave-peak error at the nearshore gauge compared with ∼ 74 % for the conventional Monge–Ampère (MA) mesh movement, both relative to the coarse fixed mesh. The UM2N surrogate based approach accelerates the conventional mesh movement step, achieving a ∼ 32 % reduction in total runtime and ∼ 2 × speed-up in mesh movement step time over the MA solver on GPU, while offering a significant improvement in robustness over long integration periods and under strongly nonlinear wave conditions.

## 背景與目的
本研究主題為「Machine learning based mesh movement for non-hydrostatic tsunami simulation」。This study investigates the use of machine learning based mesh movement method, specifically the Universal Mesh Movement Network (UM2N), with depth integrated non-hydrostatic shallow water models. Motivation for this comes from the need for models which balance efficiency and accuracy for use in probabilistic coastal hazard assessment. Implementations are built on the discontinuous Galerkin finite-element (DG-FE) based software, Thetis, which leverages the partial differential equation (PDE) framework Firedrake for automated code generation. Verification on benchmark test cases and validation against laboratory measurements of coastal hazards, focusing on tsunami propagation, run-up, and inu 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
