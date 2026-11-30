# 論文 02：Hierarchical YOLO26 with Axis-Wise Context Block and Poincaré Supervision for Fine-Grained Ship Detection in Remote Sensing

- 日期：2026-10-16
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Sensors
- Venue：Sensors
- 發布時間：2026-10-16T00:00:00+00:00
- URL：https://doi.org/10.3390/s26206584
- PDF：https://pmc.ncbi.nlm.nih.gov/articles/PMC13709215/pdf/sensors-26-06584.pdf
- DOI：10.3390/s26206584
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：840（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Fine-grained oriented ship detection remains challenging because visually similar vessel categories may exhibit substantial variations in scale, aspect ratio, and orientation. To address these challenges, this study proposes YOLO26-OBB-HMS (Hierarchical Multi-Label Supervision), a hierarchy-aware extension of YOLO26-OBB that integrates a pre-pyramid Axis-wise Context Block, local-window Feature Guidance, assignment-aligned parent-level supervision, and training-time Poincaré path learning while preserving the detector's native oriented-box formulation and leaf-level inference scoring. Under the common class-wise AP50 evaluation protocol, the proposed n- and s-scale variants achieved 77.5% and 82.7% on the filtered HRSC2016 test partition and 75.4% and 80.6% on the prepared ShipRSImageNet final-evaluation partition, respectively.

## 背景與目的
本研究主題為「Hierarchical YOLO26 with Axis-Wise Context Block and Poincaré Supervision for Fine-Grained Ship Detection in Remote Sensing」。Fine-grained oriented ship detection remains challenging because visually similar vessel categories may exhibit substantial variations in scale, aspect ratio, and orientation. To address these challenges, this study proposes YOLO26-OBB-HMS (Hierarchical Multi-Label Supervision), a hierarchy-aware extension of YOLO26-OBB that integrates a pre-pyramid Axis-wise Context Block, local-window Feature Guidance, assignment-aligned parent-level supervision, and training-time Poincaré path learning while preserving the detec 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Hierarchical YOLO26 with Axis-Wise Context Block and Poincaré Supervision for Fine-Grained Ship Detection in Remote Sensing 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
