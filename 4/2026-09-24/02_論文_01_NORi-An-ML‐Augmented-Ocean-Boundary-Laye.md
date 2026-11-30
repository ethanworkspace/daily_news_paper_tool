# 論文 01：NORi: An ML‐Augmented Ocean Boundary Layer Parameterization

- 日期：2026-09-24
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Journal of Advances in Modeling Earth Systems
- Venue：Journal of Advances in Modeling Earth Systems
- 發布時間：2026-09-01T00:00:00+00:00
- URL：https://doi.org/10.1029/2025ms005667
- PDF：https://arxiv.org/pdf/2512.04452
- DOI：10.1029/2025ms005667
- arXiv：2512.04452
- 影響指標：N/A
- 影響指標來源：
- 引用數：3
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1756（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
NORi is a machine learning (ML) parameterization of ocean boundary layer (BL) turbulence that is physics‐based and augmented with neural networks. NORi stands for neural ordinary differential equations Richardson number (Ri) closure. The physical parameterization is controlled by a Richardson number‐dependent diffusivity and viscosity. The neural ODEs are trained to capture the entrainment through the base of the BL, which cannot be represented with a local diffusive closure. The parameterization is trained using large‐eddy simulations in an a posteriori fashion, where parameters are calibrated with a loss function that explicitly depends on the actual time‐integrated variables of interest rather than the instantaneous subgrid fluxes, which are inherently noisy. NORi conserves tracers by design, uses realistic nonlinear thermodynamics, and demonstrates excellent prediction and generalization capabilities in capturing entrainment dynamics under different convective strengths, background stratifications, rotation, and wind forcings. NORi is shown to simulate the seasonal evolution of the BL at Ocean Weather Station Papa with similar performance to the state‐of‐the‐art two‐equation closure. When implemented in a double‐gyre simulation, it is numerically stable for at least 100 years, despite only being trained on 2‐day horizons, and can be run with time steps as long as 1 hr. Combining highly expressive neural networks with a physically grounded base closure proves to be a robust paradigm for designing parameterizations for climate models: data required and training cost are drastically reduced, inference performance can be directly optimized as a primary objective, and numerical stability is implicitly promoted through training.

## 背景與目的
本研究主題為「NORi: An ML‐Augmented Ocean Boundary Layer Parameterization」。NORi is a machine learning (ML) parameterization of ocean boundary layer (BL) turbulence that is physics‐based and augmented with neural networks. NORi stands for neural ordinary differential equations Richardson number (Ri) closure. The physical parameterization is controlled by a Richardson number‐dependent diffusivity and viscosity. The neural ODEs are trained to capture the entrainment through the base of the BL, which cannot be represented with a local diffusive closure. The parameterization is trained using l 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 NORi: An ML‐Augmented Ocean Boundary Layer Parameterization 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
