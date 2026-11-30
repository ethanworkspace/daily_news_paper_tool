# 論文 05：Deep learning–based computer vision for rapid and accurate quantitative field assessment of powdery mildew severity: model comparison, validation, and agreement with human raters

- 日期：2026-10-18
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Tropical Plant Pathology
- Venue：Tropical Plant Pathology
- 發布時間：2026-10-09T00:00:00+00:00
- URL：https://doi.org/10.1007/s40858-026-00845-1
- PDF：https://link.springer.com/content/pdf/10.1007/s40858-026-00845-1.pdf
- DOI：10.1007/s40858-026-00845-1
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1984（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Quantifying foliar disease severity accurately and reproducibly remains a fundamental challenge in plant pathology, as traditional visual assessment is inherently subjective and prone to rater variability. Although computer vision has enabled automated disease detection, validated end-to-end frameworks that integrate reference generation, model training, and field-deployable percent severity estimation are lacking. Here, we developed and validated a computer vision pipeline for quantifying powdery mildew (Oidium spp.) severity in pea (Pisum sativum) using smartphone-acquired images under field conditions, with tomato (Solanum lycopersicum) powdery mildew serving as a cross-species validation system. A semi-automated multichannel segmentation approach generated continuous percent severity estimates as reproducible training references. Among evaluated deep learning architectures, a YOLO-based model was selected for its superior balance of predictive accuracy, computational efficiency, and deployment flexibility and was integrated into PowderyComputerVision, a purpose-built web application enabling real-time inference. Under field conditions, the automated system showed substantially higher agreement with reference severity values than trained human raters (concordance correlation coefficient (CCC), 0.952 vs. 0.513). A linear mixed-effects model revealed that human evaluators produced absolute estimation errors 280.96 times greater than the automated system (p < 0.0001; 95% CI 120.34–655.91). Performance remained robust across variable lighting conditions, imaging angles, and plant structures, supporting applicability beyond controlled settings. The proposed four-stage pipeline comprising image capture, host and disease classification via YOLOv11m-cls, leaf localization via YOLOv11n-seg, and lesion quantification via multichannel segmentation offers a scalable, objective, and reproducible framework for continuous field-based disease severity estimation.

## 背景與目的
本研究主題為「Deep learning–based computer vision for rapid and accurate quantitative field assessment of powdery mildew severity: model comparison, validation, and agreement with human raters」。Quantifying foliar disease severity accurately and reproducibly remains a fundamental challenge in plant pathology, as traditional visual assessment is inherently subjective and prone to rater variability. Although computer vision has enabled automated disease detection, validated end-to-end frameworks that integrate reference generation, model training, and field-deployable percent severity estimation are lacking. Here, we developed and validated a computer vision pipeline for quantifying powdery mildew (Oidium sp 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Deep learning–based computer vision for rapid and accurate quantitative field assessment of powdery mildew severity: model comparison, validation, and agreement with human raters 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
