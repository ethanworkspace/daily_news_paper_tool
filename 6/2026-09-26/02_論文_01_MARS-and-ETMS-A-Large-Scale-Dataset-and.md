# 論文 01：MARS and ETMS: A Large-Scale Dataset and Ship-Size Sensitive Detection Method in Maritime Applications

- 日期：2026-09-26
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：IEEE Transactions on Intelligent Transportation Systems
- Venue：IEEE Transactions on Intelligent Transportation Systems
- 發布時間：2026-09-24T00:00:00+00:00
- URL：https://doi.org/10.1109/tits.2026.3727609
- PDF：
- DOI：10.1109/tits.2026.3727609
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1556（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Real-time and accurate detection of ships is an essential requirement to improve marine vehicle collision avoidance and security for autonomous ship navigation. In this paper, we propose a practical large-scale detection dataset for marine ships (MARS), to handle the data requirements of ship detection tasks by considering background diversity, ship categories, ship sizes, viewpoint changes, and marine waves, etc. Furthermore, a lightweight anchor-free network called the enhanced training-time-friendly network (TTFNet) for marine ships (ETMS) is proposed, which achieves excellent detection performance for medium and small sized vessels. In particular, we first reconstruct the backbone structure and then make features perform adaptive weighted fusion in the neck structure to provide more abundant feature representations with a lightweight network. Second, a coordinate alignment compensation (CAC) module is proposed to solve the misalignment problem regarding the optimal location of different branches in the head structure, and the corresponding refinement loss is set to achieve consistency optimization. Our thorough experimental findings consistently prove that ETMS surpasses other ship detection methods, achieving an impressive 82.7 AP.5:.95 on SeaShips(7000) and 69.2 AP.5:.95 on MARS. These results highlight the effectiveness of ETMS for ship detection tasks. The application of deep learning in marine surveillance is of great significance for enhancing marine transportation safety and improving port traffic management efficiency.

## 背景與目的
本研究主題為「MARS and ETMS: A Large-Scale Dataset and Ship-Size Sensitive Detection Method in Maritime Applications」。Real-time and accurate detection of ships is an essential requirement to improve marine vehicle collision avoidance and security for autonomous ship navigation. In this paper, we propose a practical large-scale detection dataset for marine ships (MARS), to handle the data requirements of ship detection tasks by considering background diversity, ship categories, ship sizes, viewpoint changes, and marine waves, etc. Furthermore, a lightweight anchor-free network called the enhanced training-time-friendly network (TTF 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 MARS and ETMS: A Large-Scale Dataset and Ship-Size Sensitive Detection Method in Maritime Applications 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
