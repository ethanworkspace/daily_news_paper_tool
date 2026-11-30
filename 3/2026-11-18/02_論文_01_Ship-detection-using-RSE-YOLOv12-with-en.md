# 論文 01：Ship detection using RSE-YOLOv12 with enhanced feature extraction and fusion

- 日期：2026-11-18
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Scientific Reports
- Venue：Scientific Reports
- 發布時間：2026-11-19T00:00:00+00:00
- URL：https://doi.org/10.1038/s41598-026-81230-5
- PDF：https://www.nature.com/articles/s41598-026-81230-5_reference.pdf
- DOI：10.1038/s41598-026-81230-5
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1251（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Ship detection in complex maritime scenes is challenged by substantial scale variation, limited details of small targets, and interference from sea surfaces and shoreline backgrounds. Preserving target features during feature extraction and fusion while maintaining inference efficiency remains important for maritime monitoring. To address these challenges, this study proposes RSE-YOLOv12, an enhanced ship detection model based on YOLOv12. Receptive field coordinate attention convolution is incorporated into C3k2 to strengthen local feature representation. A Spatial Perception Informed Feature Extraction module replaces A2C2f to combine local features with contextual information. An efficient upsampling convolution block refines upsampled features for cross-scale fusion. Experiments on SeaShips and LEVIR-Ship show that RSE-YOLOv12 achieves mAP@0.5:0.95 values of 0.805 and 0.316, respectively, exceeding the YOLOv12 baseline by 1.6 and 8.1 percentage points. Inference takes 5.2 ms and 5.4 ms per image on the respective datasets under the experimental settings. These results indicate that the proposed modifications improve ship detection accuracy while maintaining millisecond-level inference in shore-based and remote sensing scenarios.

## 背景與目的
本研究主題為「Ship detection using RSE-YOLOv12 with enhanced feature extraction and fusion」。Ship detection in complex maritime scenes is challenged by substantial scale variation, limited details of small targets, and interference from sea surfaces and shoreline backgrounds. Preserving target features during feature extraction and fusion while maintaining inference efficiency remains important for maritime monitoring. To address these challenges, this study proposes RSE-YOLOv12, an enhanced ship detection model based on YOLOv12. Receptive field coordinate attention convolution is incorporated into C3k2 to 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Ship detection using RSE-YOLOv12 with enhanced feature extraction and fusion 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
