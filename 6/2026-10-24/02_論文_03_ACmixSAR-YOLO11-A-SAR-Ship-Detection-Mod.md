# 論文 03：ACmixSAR-YOLO11: A SAR Ship Detection Model Based on YOLO11

- 日期：2026-10-24
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Sensors
- Venue：Sensors
- 發布時間：2026-10-25T00:00:00+00:00
- URL：https://doi.org/10.3390/s26216749
- PDF：https://pmc.ncbi.nlm.nih.gov/articles/PMC13765817/pdf/
- DOI：10.3390/s26216749
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2472（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Hybrid deep learning frameworks integrating convolutional neural networks (CNNs) and Transformer-based attention mechanisms have recently achieved promising results in synthetic aperture radar (SAR) ship detection. However, they still suffer from inherent limitations, including missed detections of small-scale ships under large variations in target scales, multiplicative speckle noise, and complex sea clutter interference. To address these issues, this paper proposes ACmixSAR-YOLO11, a SAR ship detection framework built upon YOLO11. The proposed model incorporates three complementary improvements to enhance feature representation and multi-scale detection capability. First, an ACmixSAR module is designed by integrating convolutional operations with self-attention mechanisms. This design strengthens feature discriminability. Second, a SARNoiseGate gating mechanism is embedded into the ACmixSAR module, which is designed to suppress low signal-to-noise ratio (SNR) feature responses while preserving discriminative ship features. Third, we develop a scale-weighted complete intersection over union (SW-CIoU) loss function, which assigns adaptive regression weights based on target sizes to rebalance the optimization across small, medium, and large ships. All improvements below are reported as relative percentage changes. Experimental results on the SSDD dataset demonstrate that the proposed ACmixSAR-YOLO11 outperforms the original YOLO11 Baseline, achieving a 1.50% increase in precision, a 0.15% growth in recall, a 1.47% enhancement in mAP@0.5, and a 4.26% promotion in mAP@0.5:0.95. Significance testing was applied to mAP@0.5 only (paired one-sided t-test, p = 0.0058 < 0.01); the other three metrics are reported as three-seed means and spreads. As supplementary evidence, experiments on HRSID show improved recall, mAP@0.5 and mAP@0.5:0.95 under conventional patch-level splitting at the cost of slightly reduced precision. However, this patch-level performance gain is partially inflated by scene overlap between training and test patches. Further validation on a strictly leakage-free scene-level split of HRSID shows that the overall mAP@0.5 gain diminishes to within random seed fluctuation, while improvements in mAP@0.5:0.95 and precision remain observable. These results demonstrate that the proposed framework effectively enhances detection accuracy with a moderate parameter increase (9.69 M → 11.75 M) while maintaining real-time inference.

## 背景與目的
本研究主題為「ACmixSAR-YOLO11: A SAR Ship Detection Model Based on YOLO11」。Hybrid deep learning frameworks integrating convolutional neural networks (CNNs) and Transformer-based attention mechanisms have recently achieved promising results in synthetic aperture radar (SAR) ship detection. However, they still suffer from inherent limitations, including missed detections of small-scale ships under large variations in target scales, multiplicative speckle noise, and complex sea clutter interference. To address these issues, this paper proposes ACmixSAR-YOLO11, a SAR ship detection framework 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 ACmixSAR-YOLO11: A SAR Ship Detection Model Based on YOLO11 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
