# 論文 03：A Novel Fusion of Computer Vision Capabilities and Deep Learning Techniques for OCT Retinal Disease Diagnosis

- 日期：2026-10-30
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Pertanika journal of science & technology
- Venue：Pertanika journal of science & technology
- 發布時間：2026-10-30T00:00:00+00:00
- URL：https://doi.org/10.47836/pjst.34.5.19
- PDF：
- DOI：10.47836/pjst.34.5.19
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1397（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
The main objective is to address the classification limitations of traditional models for diagnosing retinal macular diseases, including neovascularisation (CNV), diabetic macular oedema (DME), and age-related macular degeneration (AMD) associated with drusen. An Optical Coherence Tomography (OCT)- based computer vision framework has been proposed to classify these diseases. The models achieved this by addressing the inability of traditional models to learn spatial dependencies and the need for an inductive bias to learn fine retinal texture patterns in Vision Transformer (ViT) models. A dual-model HR50_ViTB/16 was proposed, comprising a full-depth ViTB/16 model for capturing spatial information, a pre-trained ResNet50 model for extracting local, multiscale hierarchical information to further improve performance, and a learnable merging layer to integrate local and global information extracted from both branches. The proposed framework outperformed all traditional models, achieving an overall accuracy of 96.14% and an F1 score of 0.952 for the DRUSEN class, which is the most difficult and has very limited data for classification. Its significance lies in the fact that these results demonstrate the quality of the local and global capabilities of ResNet50 networks and ViTB/16 transformers, respectively, which can complement each other to overcome the limitations of each model.

## 背景與目的
本研究主題為「A Novel Fusion of Computer Vision Capabilities and Deep Learning Techniques for OCT Retinal Disease Diagnosis」。The main objective is to address the classification limitations of traditional models for diagnosing retinal macular diseases, including neovascularisation (CNV), diabetic macular oedema (DME), and age-related macular degeneration (AMD) associated with drusen. An Optical Coherence Tomography (OCT)- based computer vision framework has been proposed to classify these diseases. The models achieved this by addressing the inability of traditional models to learn spatial dependencies and the need for an inductive bias to 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 A Novel Fusion of Computer Vision Capabilities and Deep Learning Techniques for OCT Retinal Disease Diagnosis 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
