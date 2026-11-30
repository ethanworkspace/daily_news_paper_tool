# 論文 02：Machine learning framework for scour detection across multiple offshore wind farms

- 日期：2026-11-10
- 來源層級：Tier 1（頂級期刊）（海事）
- 期刊/會議/來源：Wind energy science
- Venue：Wind energy science
- 發布時間：2026-11-11T00:00:00+00:00
- URL：https://doi.org/10.5194/wes-11-4205-2026
- PDF：https://wes.copernicus.org/articles/11/4205/2026/wes-11-4205-2026.pdf
- DOI：10.5194/wes-11-4205-2026
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2059（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
This paper proposes a global scour detection framework for monopile foundations across offshore wind farms (OWFs) using vibration data acquired from a single accelerometer mounted on the turbine tower. The proposed framework is designed to address the real-world complexity and heterogeneity of offshore wind systems operating under diverse environmental, geotechnical, and structural conditions across multiple sites. To validate the framework, numerically generated acceleration data are obtained for various offshore wind turbines (OWTs) distributed across multiple OWFs using an integrated OpenFAST-bespoke soil–structure interaction (SSI) model. The generated dataset accounts for a wide array of operating conditions, including varying sea states, soil properties, turbine structural characteristics, and site-specific scour scenarios. For each OWT, acceleration responses are simulated using foundation stiffness values derived from the SSI model, reflecting the dynamic behaviour variations corresponding to site conditions, turbine characteristics and scour state. A multi-source-domain generalization (DG) strategy is then employed, in which a model is trained using a combined dataset containing one representative turbine per farm (referred to as source turbines) and subsequently evaluated on the remaining previously unseen turbines (referred to as target turbines) across geographically disparate wind farms. The results demonstrate that the proposed framework accurately identifies scour states across multiple target turbines without target-domain data during training, outperforming single-source and non-DG approaches. Model performance is strongly influenced by source-turbine selection, while increasing the number of source turbines improves prediction accuracy, particularly for early-stage scour. Furthermore, vibration measurements collected near the tower base substantially improve scour detection performance. The DG methods maintain high accuracy for intermediate and deep scour depths but struggle to detect shallow scour of 1 m.

## 背景與目的
本研究主題為「Machine learning framework for scour detection across multiple offshore wind farms」。This paper proposes a global scour detection framework for monopile foundations across offshore wind farms (OWFs) using vibration data acquired from a single accelerometer mounted on the turbine tower. The proposed framework is designed to address the real-world complexity and heterogeneity of offshore wind systems operating under diverse environmental, geotechnical, and structural conditions across multiple sites. To validate the framework, numerically generated acceleration data are obtained for various offshore 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Machine learning framework for scour detection across multiple offshore wind farms 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
