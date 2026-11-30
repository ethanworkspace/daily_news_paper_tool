# 論文 03：Quantifying multi-lesion detection and localization in whole-body FDG PET/CT with a multimodal foundation model

- 日期：2026-11-15
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Physics in Medicine and Biology
- Venue：Physics in Medicine and Biology
- 發布時間：2026-11-16T00:00:00+00:00
- URL：https://doi.org/10.1088/1361-6560/aebf1c
- PDF：https://iopscience.iop.org/article/10.1088/1361-6560/aebf1c/pdf
- DOI：10.1088/1361-6560/aebf1c
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2623（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Objective. To develop a three-dimensional AI framework for detecting and localizing multiple lesions in whole-body FDG PET/CT, and to evaluate whether a pretrained PET/CT multimodal foundation model can improve lesion detection performance compared with conventional training from scratch. Approach. The AutoPET cohort comprised 1014 studies divided into 700 training, 114 validation, and 200 subject-independent test studies. Lesion masks were converted into three-dimensional bounding boxes. We developed a one-stage 3D lesion detector using a PlainConvUNet backbone to extract multi-scale encoder-decoder features for lesion classification and box regression. To leverage foundation-model representations, the PlainConvUNet backbone was initialized with weights from our previously developed multi-center PET/CT multimodal foundation model, pretrained using masked autoencoding, and subsequently fine-tuned for lesion detection. Four configurations were compared: PET+CT trained from scratch, PET only, CT only, and PET+CT initialized from the pretrained PET/CT foundation model. Detection performance was evaluated using free-response receiver operating characteristic (FROC) and alternative FROC (AFROC) analyses, sensitivity at fixed false-positive (FP) rates, qualitative analysis, and lesion-size-stratified operating curves. Main results. Multimodal PET+CT consistently outperformed either modality alone across task-based detection metrics, demonstrating the complementary contributions of metabolic and anatomical information. Importantly, initialization from the pretrained PET/CT multimodal foundation model further enhanced lesion detection performance compared with training the same PET+CT detector from scratch, increasing absolute FROC sensitivity by 0.034-0.041 across the evaluated 1-4 FP-per-scan operating range and improving AFROC AUC by 0.028. Detection performance increased with lesion size, with small lesions remaining the most challenging. The separation between the pretrained and randomly initialized PET+CT configurations was more evident in the smaller-lesion strata, whereas their operating curves increasingly overlapped for larger lesions. Significance. This study provides a detection-centered, task-based characterization of multi-lesion analysis in whole-body PET/CT. Multimodal PET+CT improves lesion detection compared with either modality alone, lesion size is a major determinant of detection performance, and initialization from a pretrained PET/CT multimodal foundation model provides an additional performance improvement without modifying the downstream detector architecture.

## 背景與目的
本研究主題為「Quantifying multi-lesion detection and localization in whole-body FDG PET/CT with a multimodal foundation model」。Objective. To develop a three-dimensional AI framework for detecting and localizing multiple lesions in whole-body FDG PET/CT, and to evaluate whether a pretrained PET/CT multimodal foundation model can improve lesion detection performance compared with conventional training from scratch. Approach. The AutoPET cohort comprised 1014 studies divided into 700 training, 114 validation, and 200 subject-independent test studies. Lesion masks were converted into three-dimensional bounding boxes. We developed a one-stage 3 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Quantifying multi-lesion detection and localization in whole-body FDG PET/CT with a multimodal foundation model 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
