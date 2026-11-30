# 論文 01：A New Amphibious Earthquake Catalog for the Alaska Peninsula: Training, Testing, and Applying Machine Learning Earthquake Picking in Offshore and Amphibious Environments

- 日期：2026-10-27
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Earth and Space Science
- Venue：Earth and Space Science
- 發布時間：2026-10-28T00:00:00+00:00
- URL：https://doi.org/10.1029/2026ea005230
- PDF：https://onlinelibrary.wiley.com/doi/pdfdirect/10.1029/2026EA005230
- DOI：10.1029/2026ea005230
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1792（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
The dual seismological developments of large‐scale offshore observational networks and high‐quality machine‐learning earthquake detection and picking allow unprecedented seismicity detection in high hazard subduction zones. We develop a high resolution machine learning enhanced seismicity catalog for the Alaska Peninsula stretch of the Alaska‐Aleutian Subduction Zone, which was instrumented with both land and ocean bottom seismometers during the Alaska Amphibious Community Seismic Experiment (AACSE) in 2018–2019. We first use an analyst‐checked AACSE catalog to develop new local land and ocean‐bottom earthquake waveform training data sets, which we then use to fine‐tune the EQTransformer machine learning picking model. In the process, we test multiple training strategies for best picking performance on ocean‐bottom waveform data. We evaluate the effect of choice of pre‐trained starting model, addition of waveform bandpass filtering, and choice of random metadata split. We find no training strategy to be substantially better than the others. Instead, simply having a local waveform data set to fine‐tune the picking model substantially improves performance on both the ocean‐bottom and land seismic data from AACSE. We finally apply the separately trained land and ocean‐bottom models to continuous seismic data for AACSE and use an iterative catalog refinement method to detect new small‐magnitude seismicity. The machine learning enhanced catalog has roughly 3x more earthquakes than the analyst‐checked catalog, and the magnitude of completeness is regionally variable but decreases 0.1–0.4 magnitude units. With more small seismicity detected, seismicity patterns mirror prior observations in the region. Detection is especially improved far offshore and in the outer rise.

## 背景與目的
本研究主題為「A New Amphibious Earthquake Catalog for the Alaska Peninsula: Training, Testing, and Applying Machine Learning Earthquake Picking in Offshore and Amphibious Environments」。The dual seismological developments of large‐scale offshore observational networks and high‐quality machine‐learning earthquake detection and picking allow unprecedented seismicity detection in high hazard subduction zones. We develop a high resolution machine learning enhanced seismicity catalog for the Alaska Peninsula stretch of the Alaska‐Aleutian Subduction Zone, which was instrumented with both land and ocean bottom seismometers during the Alaska Amphibious Community Seismic Experiment (AACSE) in 2018–2019. W 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 A New Amphibious Earthquake Catalog for the Alaska Peninsula: Training, Testing, and Applying Machine Learning Earthquake Picking in Offshore and Amphibious Environments 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
