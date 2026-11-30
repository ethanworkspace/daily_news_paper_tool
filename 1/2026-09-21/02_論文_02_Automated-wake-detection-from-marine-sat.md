# 論文 02：Automated wake detection from marine satellite imagery: lessons learned, methods, and perspectives from the UEIKAP project

- 日期：2026-09-21
- 來源層級：Tier 3（海事頂刊）（海事）
- 期刊/會議/來源：Applied Ocean Research
- Venue：Applied Ocean Research
- 發布時間：2026-09-07T00:00:00+00:00
- URL：https://doi.org/10.1016/j.apor.2026.105245
- PDF：https://www.sciencedirect.com/science/article/pii/S0141118726003287/pdf
- DOI：10.1016/j.apor.2026.105245
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2046（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Monitoring non-cooperative or poorly surveyed maritime traffic remains challenging when Earth Observation (EO) systems rely mainly on direct hull detection, especially for small vessels and cluttered marine scenes. This paper presents the main lessons learned from the Unveil and Explore the In-depth Knowledge of Earth Observation Data for Maritime Applications (UEIKAP) project, which investigated ship wakes as alternative, information-rich observables for vessel detection and characterization in satellite imagery. The proposed framework combines Sentinel-1 Synthetic Aperture Radar (SAR) and Sentinel-2 multispectral imagery, Automatic Identification System (AIS) data for supervision and validation, meteo-marine contextual information, and synthetic wake simulations generated through numerical modeling. Deep learning (DL) segmentation models are used to detect wakes and, in SAR imagery, ship hulls. A dedicated post-processing chain then extracts wake geometry and derives pseudo-AIS variables, including course-related quantities and speed estimates from azimuth-shift effects. The results show that wake-based monitoring is technically feasible and can extend satellite-based maritime awareness beyond target localization alone. A central lesson of the project is that optical imagery currently provides the most reliable wake delineation under favorable visibility conditions, whereas SAR offers unique potential for kinematic inference but is much more sensitive to environmental forcing and acquisition geometry. The validation campaigns further show that wake detectability is strongly conditioned by meteo-marine context and vessel characteristics, making environmental awareness a key requirement for operational use. Overall, this paper presents the UEIKAP multimodal framework together with open-source Sentinel-1 and Sentinel-2 wake datasets, and defines the main methodological steps required to improve the robustness and operational applicability of wake-based monitoring for maritime surveillance and sea-use monitoring.

## 背景與目的
本研究主題為「Automated wake detection from marine satellite imagery: lessons learned, methods, and perspectives from the UEIKAP project」。Monitoring non-cooperative or poorly surveyed maritime traffic remains challenging when Earth Observation (EO) systems rely mainly on direct hull detection, especially for small vessels and cluttered marine scenes. This paper presents the main lessons learned from the Unveil and Explore the In-depth Knowledge of Earth Observation Data for Maritime Applications (UEIKAP) project, which investigated ship wakes as alternative, information-rich observables for vessel detection and characterization in satellite imagery. 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Automated wake detection from marine satellite imagery: lessons learned, methods, and perspectives from the UEIKAP project 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
