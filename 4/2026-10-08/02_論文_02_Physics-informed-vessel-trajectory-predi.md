# 論文 02：Physics-informed vessel trajectory prediction via finite difference kinematic losses

- 日期：2026-10-08
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：GeoInformatica
- Venue：GeoInformatica
- 發布時間：2026-10-07T00:00:00+00:00
- URL：https://doi.org/10.1007/s10707-026-00593-z
- PDF：https://www.researchsquare.com/article/rs-8291452/latest.pdf
- DOI：10.1007/s10707-026-00593-z
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1552（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Accurate and physically consistent vessel trajectory prediction is crucial for navigational safety, route optimization, traffic management, and autonomous navigation. Traditional data-driven models lack real-world physical constraints, leading to forecasts that violate vessel motion dynamics, particularly in scenarios with limited, sparse, or noisy data, or when sudden course changes or speed variations occur due to environmental factors. To address this limitation, we propose a Physics-Informed Neural Network (PINN) framework for trajectory prediction that integrates a streamlined kinematic model of vessel motion directly into the neural network training process via first- and second-order, physics-based finite-difference loss functions. These loss functions, discretized using the first-order forward Euler method, Heun's second-order approximation, and refined with a midpoint approximation based on Taylor series expansion, enforce fidelity to fundamental physical principles by penalizing deviations from expected kinematic behavior. We evaluated the PINN framework using real-world AIS datasets that cover diverse maritime conditions and compared it with state-of-the-art deep learning models. Our results demonstrate that the proposed method reduces average displacement errors by up to 32% across models and datasets while successfully maintaining physical consistency. These findings enhance model reliability and adherence to mission-critical maritime activities, where precision translates into better situational awareness at sea.

## 背景與目的
本研究主題為「Physics-informed vessel trajectory prediction via finite difference kinematic losses」。Accurate and physically consistent vessel trajectory prediction is crucial for navigational safety, route optimization, traffic management, and autonomous navigation. Traditional data-driven models lack real-world physical constraints, leading to forecasts that violate vessel motion dynamics, particularly in scenarios with limited, sparse, or noisy data, or when sudden course changes or speed variations occur due to environmental factors. To address this limitation, we propose a Physics-Informed Neural Network (PIN 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Physics-informed vessel trajectory prediction via finite difference kinematic losses 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
