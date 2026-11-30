# 論文 05：Performance of the RETFound Foundation Model in Detecting Diabetes: A Multimodal Fusion Analysis of the AI-READI Dataset

- 日期：2026-09-30
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Ophthalmology Science
- Venue：Ophthalmology Science
- 發布時間：2026-10-01T00:00:00+00:00
- URL：https://doi.org/10.1016/j.xops.2026.101446
- PDF：
- DOI：10.1016/j.xops.2026.101446
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2233（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Purpose To determine whether a retinal foundation model detects diabetes status from a single color fundus photograph (CFP) or optical coherence tomography (OCT) B-scan, whether combining them improves on either alone, and how a retina-pretrained transformer and its adaptation perform compared to an ImageNet-pretrained convolutional network. Design Retrospective cross-sectional study. Participants 2,280 AI-READI participants: 776 healthy controls, 560 with prediabetes, 686 with oral medication-controlled and 258 with insulin-dependent type 2 diabetes; 2,258 had a fundus photograph and 2,190 a macula-centered OCT B-scan. Methods RETFound CFP and OCT encoders were adapted with Low-Rank Adaptation (LoRA) and evaluated on four binary tasks of increasing severity under patient-level five-fold nested cross-validation with field-masked fundus photographs. Comparators on identical folds were a linear probe on frozen RETFound features and an ImageNet-pretrained ResNet-50. Decision-level and cross-attention fusion were compared against the better unimodal model; a clinical model was fitted on non-imaging variables. Main Outcome Measures Pooled out-of-fold area under the receiver operating characteristic curve (AUC) with DeLong 95% confidence intervals. Results AUC increased with severity, from 0.552 to 0.561 for prediabetes to 0.672 (CFP) and 0.770 (OCT) for insulin-dependent diabetes; OCT exceeded CFP significantly only for the latter. RETFound with LoRA exceeded the ResNet-50 in 8 of 8 comparisons (significantly in 7), as did the linear probe (significantly in 8); the two did not differ in any. No fusion rule significantly exceeded the better unimodal model; cross-attention fusion was below the OCT model in 12 of 12 comparisons. The clinical model matched or exceeded imaging; adding the image probability increased its AUC in 8 of 8 combinations, significantly in 4. Conclusions RETFound detects diabetes status from single routine retinal images at higher severity but near chance for prediabetes. A retina-pretrained transformer outperformed an ImageNet-pretrained convolutional network, even as a linear probe; LoRA added nothing beyond the probe, and fusion added at most a small non-significant increment.

## 背景與目的
本研究主題為「Performance of the RETFound Foundation Model in Detecting Diabetes: A Multimodal Fusion Analysis of the AI-READI Dataset」。Purpose To determine whether a retinal foundation model detects diabetes status from a single color fundus photograph (CFP) or optical coherence tomography (OCT) B-scan, whether combining them improves on either alone, and how a retina-pretrained transformer and its adaptation perform compared to an ImageNet-pretrained convolutional network. Design Retrospective cross-sectional study. Participants 2,280 AI-READI participants: 776 healthy controls, 560 with prediabetes, 686 with oral medication-controlled and 258 wi 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Performance of the RETFound Foundation Model in Detecting Diabetes: A Multimodal Fusion Analysis of the AI-READI Dataset 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
