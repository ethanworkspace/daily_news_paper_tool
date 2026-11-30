# 論文 02：Route-aware detection of ship collision avoidance manoeuvres via change point analysis with intention inference

- 日期：2026-09-26
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Transportation Research Part E Logistics and Transportation Review
- Venue：Transportation Research Part E Logistics and Transportation Review
- 發布時間：2026-09-22T00:00:00+00:00
- URL：https://doi.org/10.1016/j.tre.2026.105261
- PDF：https://researchonline.ljmu.ac.uk/id/eprint/29532/1/Route-aware%20detection%20of%20ship%20collision%20avoidance%20manoeuvres%20via%20change%20point%20analysis%20with%20intention%20inference.pdf
- DOI：10.1016/j.tre.2026.105261
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2241（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Reliable and human-consistent collision avoidance is essential for Maritime Autonomous Surface Ships (MASS) operating in mixed traffic environments. A key challenge is the extraction of representative critical encounter scenarios from real-world data without relying on predefined risk thresholds or expert-driven rules. This study proposes a data-driven, route-aware framework for detecting ship collision avoidance behaviours and extracting the critical encounter scenarios in which such behaviours occur. The framework comprises three components. First, ship motion patterns are analysed to characterise normal route-following behaviour, enabling collision avoidance behaviour to be distinguished from routine navigation. Second, a unified cost function is formulated to jointly evaluate multiple kinematic features while explicitly incorporating planned route information, enabling separation of route-following course changes from potential avoidance actions. Change Point Detection (CPD) method is then applied to identify behavioural transitions and segment ship trajectories into candidate collision avoidance manoeuvres. Third, an intention-informed encounter identification approach is introduced, where avoidance intent is inferred by comparing observed trajectories with virtual route-following trajectories. This enables confirmation of true collision avoidance behaviour and extraction of the associated critical encounter scenarios. The proposed method is validated using Automatic Identification System (AIS) data from the high-traffic Øresund region, including the Helsingør-Helsingborg ferry corridor. Results on a labelled dataset show strong performance, achieving an F1-score of 0.8203 and 0.7443 in behaviour identification and encounter extraction, respectively. The findings demonstrate that the framework can robustly identify avoidance manoeuvres and capture critical encounters. Moreover, the proposed behaviour identification method is further applied in various navigational environments to verify its generalisation. The proposed critical encounter extraction framework provides empirically grounded insights into MASS development and testing, maritime situational awareness enhancement, and traffic management.

## 背景與目的
本研究主題為「Route-aware detection of ship collision avoidance manoeuvres via change point analysis with intention inference」。Reliable and human-consistent collision avoidance is essential for Maritime Autonomous Surface Ships (MASS) operating in mixed traffic environments. A key challenge is the extraction of representative critical encounter scenarios from real-world data without relying on predefined risk thresholds or expert-driven rules. This study proposes a data-driven, route-aware framework for detecting ship collision avoidance behaviours and extracting the critical encounter scenarios in which such behaviours occur. The framewor 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Route-aware detection of ship collision avoidance manoeuvres via change point analysis with intention inference 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
