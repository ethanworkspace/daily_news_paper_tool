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
- 影響指標：2yr_mean_citedness=3.77, h_index=134, i10_index=1488 (OpenAlex)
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
研究問題：海嘯傳播與淹沒模擬需兼顧非靜水壓效應與計算效率；現有方法多依賴固定均勻網格或傳統 Monge–Ampère (MA) 網格移動，前者難以解析複雜海岸地形與動態波浪特徵，後者雖穩健但計算成本高。本文目標：將通用網格移動網路 (UM2N) 整合至不連續 Galerkin 有限元素 (DG-FE) 求解器 Thetis，針對深度積分非靜水壓淺水方程，實現首個基於 AI 的 r-自適應網格移動，以在機率性海岸災害評估中平衡精度與效率。貢獻：驗證 UM2N 於基準測試與實驗驗證中解析關鍵非靜水壓動力學，並量化誤差降低與加速效果。

## 方法
問題設定：求解單層非靜水壓自由表面模型，控制方程包含質量守恆 (Eq.9) 與深度平均動量方程 (Eq.11)，含非靜水壓壓力項 q。輸入為初始網格、監測函數 (如解場梯度)；輸出為移動後的網格節點座標。整體架構：DG-FE 求解器 (Thetis/Firedrake) 負責 PDE 離散與時間推進；UM2N 作為網格移動代理模型，接收當前網格與監測函數，預測節點新位置，保持拓撲不變。核心模組：UM2N 採用 Graph Transformer 編碼器提取網格幾何與場特徵，GAT 解碼器輸出節點位移；訓練損失採用單元體積損失而非座標損失，以增強物理合理性與魯棒性。資料表示：網格以圖結構編碼，節點特徵包含座標、水深、監測函數值；邊特徵為幾何關係。訓練目標：最小化單元體積與目標監測函數的差異，透過監督學習離線訓練，推論時直接前向傳播。推論流程：每個時間步或自適應間隔，計算監測函數 → UM2N 預測節點新位置 → 更新網格幾何 → 繼續 PDE 求解。關鍵差異：傳統 MA 需求解非線性 Monge–Ampère 方程，迭代成本高；UM2N 以神經網路替代，實現 ~2× 網格移動步驟加速，並改善長時積分與強非線性條件下的穩健性。

## 結果
作者在三個基準測試驗證：圓錐沙洲波浪折射、圓錐島帶濕乾交替的爬升、Monai Valley 海嘯淹沒實驗。Monai Valley 案例中，UM2N 使近岸測站波峰誤差較粗固定網格降低 ~91%，優於 MA 的 ~74%。計算效能上，UM2N 總執行時間減少 ~32%，網格移動步驟在 GPU 上達 ~2× 加速。定性上，UM2N 驅動的網格能解析波浪折射、爬升與淹沒過程，數值解與精細網格參考解及實測數據高度一致，且在長時程與強非線性條件下表現更穩健。

## 限制與展望
依目前可取得資料，無法確認 UM2N 在更大尺度真實海岸場景、多層非靜水壓模型或波浪破碎/翻轉現象下的泛化能力。方法限於單層深度積分非靜水壓模型，無法捕捉垂直加速度細節；r-自適應固定節點數限制解析度上限；訓練資料生成成本、超參數敏感度、離線訓練與線上推論的領域適應性未詳細說明；僅在實驗室規模基準驗證，現場尺度與不確定性量化尚待探索；GPU 加速依賴特定硬體，部署可移植性需進一步評估。後續研究可擴展至 hr-自適應、多物理場耦合、不確定性量化與現場數據同化。
