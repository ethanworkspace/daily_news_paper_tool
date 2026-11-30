# 論文 03：XGBoost: Machine Learning Algorithm for SAR One-Dimensional Wave Spectrum Retrieval in the Arctic Ocean

- 日期：2026-09-23
- 來源層級：Tier 3（海事頂刊）（海事）
- 期刊/會議/來源：IEEE Journal of Oceanic Engineering
- Venue：IEEE Journal of Oceanic Engineering
- 發布時間：2026-08-27T00:00:00+00:00
- URL：https://doi.org/10.1109/joe.2026.3708588
- PDF：
- DOI：10.1109/joe.2026.3708588
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1737（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Leveraging machine learning, our work proposes a method for retrieving 1-D wave spectra from synthetic aperture radar (SAR) images in the Arctic Ocean. Over 4000 interferometric wide mode Sentinel-1 (S-1) images in horizontal–horizontal (HH)-polarization are collected in 2020–2025. A third-generation numeric wave model and the Massachusetts Institute of Technology General Circulation Model are used to hindcast waves, sea ice concentration, and sea ice thickness, which are collocated with SAR measurements. Four machine learning methods, i.e., gradient boosting decision tree, adaptive boosting, extreme-gradient boosting (XGBoost) and light gradient boosting machine, are trained from samples from 3000 images by using 1-D SAR intensity spectrum, three model transfer functions in HH-polarization. The remaining SAR images were validated against Haiyang-2 (HY-2) altimeter and surface waves investigation and monitoring measurements, confirming the superior performance of XGBoost in Arctic wave spectrum inversion with the lowest root mean squared error and highest correlation. The error analysis of XGBoost reveals that performance decreases as the significant wave height increases. In addition, the model achieves robust performance in sea ice-covered waters, where wave-damping effects lead to reduced error dispersion. The analysis of mean SAR-derived wave spectra demonstrates that wave damping intensifies with higher sea ice concentration and thickness, resulting in diminished spectral energy and a lower peak wavenumber. These findings demonstrate XGBoost's effectiveness in 1-D wave spectra retrieval, particularly in ice-influenced conditions, while emphasizing the influence of sea ice on wave spectra energy damping.

## 背景與目的
本研究主題為「XGBoost: Machine Learning Algorithm for SAR One-Dimensional Wave Spectrum Retrieval in the Arctic Ocean」。Leveraging machine learning, our work proposes a method for retrieving 1-D wave spectra from synthetic aperture radar (SAR) images in the Arctic Ocean. Over 4000 interferometric wide mode Sentinel-1 (S-1) images in horizontal–horizontal (HH)-polarization are collected in 2020–2025. A third-generation numeric wave model and the Massachusetts Institute of Technology General Circulation Model are used to hindcast waves, sea ice concentration, and sea ice thickness, which are collocated with SAR measurements. Four mach 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 XGBoost: Machine Learning Algorithm for SAR One-Dimensional Wave Spectrum Retrieval in the Arctic Ocean 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
