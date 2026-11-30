# 論文 02：Mamba-enhanced RT-DETR for ship detection in optical remote sensing images

- 日期：2026-10-20
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Scientific Reports
- Venue：Scientific Reports
- 發布時間：2026-10-21T00:00:00+00:00
- URL：https://doi.org/10.1038/s41598-026-64122-6
- PDF：https://www.nature.com/articles/s41598-026-64122-6.pdf
- DOI：10.1038/s41598-026-64122-6
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1478（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Ship detection from optical remote sensing images remains challenging due to cluttered sea–land backgrounds, large scale variations, low-contrast small targets, and dense ship occlusion. Existing detectors struggle to balance global modeling capability, detection precision, and computational efficiency. This paper proposes a Mamba-enhanced Real-Time Detection Transformer (RT-DETR) framework for high-precision ship detection and identification. First, a Mamba-based Deformable Spatial Attention (Mamba-DSA) backbone is proposed to integrate linear-time state-space feature modeling and deformable spatial attention, which strengthens ship-specific feature representation and suppresses background interference. Second, a Context-Guided Spatial Feature Reconstruction Feature Pyramid Network (CGRFPN) is designed to enhance multi-scale context awareness and rectangular region calibration, effectively reducing missed detections in dense ship scenes. Third, a Spatial-to-Depth Depthwise Convolution (SPD-DWConv) module is developed to enhance small-target features without introducing excessive computation overhead. Experiments on HRSC2016, NWPU VHR-10, and DOTA-v1.5 datasets show that the proposed method outperforms the baseline RT-DETR by 9.0% in precision, 16.5% in recall, 19.0% in mAP@50, and 14.1% in mAP@50:95. The proposed method achieves strong robustness and efficiency, showing high practical value for maritime monitoring, port security, and emergency response.

## 背景與目的
本研究主題為「Mamba-enhanced RT-DETR for ship detection in optical remote sensing images」。Ship detection from optical remote sensing images remains challenging due to cluttered sea–land backgrounds, large scale variations, low-contrast small targets, and dense ship occlusion. Existing detectors struggle to balance global modeling capability, detection precision, and computational efficiency. This paper proposes a Mamba-enhanced Real-Time Detection Transformer (RT-DETR) framework for high-precision ship detection and identification. First, a Mamba-based Deformable Spatial Attention (Mamba-DSA) backbone i 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Mamba-enhanced RT-DETR for ship detection in optical remote sensing images 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
