# 論文 01：A Fast and Efficient Ship Detector Via HDR-CoT Module

- 日期：2026-10-02
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Journal of Applied Informatics and Computing
- Venue：Journal of Applied Informatics and Computing
- 發布時間：2026-10-03T00:00:00+00:00
- URL：https://doi.org/10.30871/jaic.v10i5.13947
- PDF：https://jurnal.polibatam.ac.id/index.php/JAIC/article/download/13947/3938
- DOI：10.30871/jaic.v10i5.13947
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1374（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Reliable vessel surveillance requires robust computer vision for accurate ship detection. Although YOLO-FAST is computationally efficient, its lightweight architecture has limited capability to extract discriminative features from small objects. To address this limitation, this study proposes an enhanced ship detection framework by integrating a novel Hadamard-Dilated Residual Contextual Transformer (HDR-CoT) module into the YOLO-FAST architecture. The proposed HDR-CoT module integrates Hadamard multiplication with parallel dilated depthwise convolutions. In addition, residual connections enhance feature representation while maintaining low computational overhead. Experimental results demonstrate the effectiveness of the proposed model. It achieves an mAP50 of 0.952 and an mAP50:95 of 0.689 while requiring only 1.73 million parameters and 6.3 GFLOPs. The proposed network achieves a favorable balance between detection performance and efficiency, improving mAP50:95 by 2.99% while reducing the parameters by 24.93%. It also achieves competitive performance compared with other lightweight architectures. CPU-based evaluation further shows that the model operates at 20.54 FPS. This configuration achieves an optimal trade-off between near-real-time inference speed and detection reliability compared with YOLO-FAST for resource-constrained maritime applications.

## 背景與目的
本研究主題為「A Fast and Efficient Ship Detector Via HDR-CoT Module」。Reliable vessel surveillance requires robust computer vision for accurate ship detection. Although YOLO-FAST is computationally efficient, its lightweight architecture has limited capability to extract discriminative features from small objects. To address this limitation, this study proposes an enhanced ship detection framework by integrating a novel Hadamard-Dilated Residual Contextual Transformer (HDR-CoT) module into the YOLO-FAST architecture. The proposed HDR-CoT module integrates Hadamard multiplication with 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 A Fast and Efficient Ship Detector Via HDR-CoT Module 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
