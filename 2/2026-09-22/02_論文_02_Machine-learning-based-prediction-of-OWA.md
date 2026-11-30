# 論文 02：Machine learning-based prediction of OWA parameters for communication-aware coordination in marine multi-robot systems

- 日期：2026-09-22
- 來源層級：Tier 3（海事頂刊）（海事）
- 期刊/會議/來源：Ocean Engineering
- Venue：Ocean Engineering
- 發布時間：2026-08-29T00:00:00+00:00
- URL：https://doi.org/10.1016/j.oceaneng.2026.127732
- PDF：https://www.sciencedirect.com/science/article/pii/S0029801826035663/pdf
- DOI：10.1016/j.oceaneng.2026.127732
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2538（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Marine Multi-Robot Systems (MMRS) composed of Autonomous Underwater Vehicles (AUVs) and Autonomous Surface Vehicles (ASVs) are increasingly used in underwater exploration missions, where acoustic communication constraints hinder efficient coordination and data transmission. Communication-aware coordination frameworks often rely on Ordered Weighted Averaging (OWA) operators to aggregate multiple decision criteria, but the weighting vector on which their behaviour depends is usually fixed heuristically or through simulation campaigns repeated for every new mission configuration. This paper presents a communication-aware ASV–AUV coordination architecture whose decision criteria are driven by an acoustic characterization obtained from sea trials with the same modem hardware, and which is evaluated in a real-time ROS-based environment including vehicle dynamics rather than in an abstract network simulator. Every combination of exploration area, fleet size and weighting vector is simulated over eight independent placements of the objects of interest, so that differences between configurations are assessed against the variability of the environment that produces them. The results quantify the operating regime in which the aggregation repays its cost. With six AUVs competing for a single surface vehicle, OWA improves mission utility by 27.1% over round-robin scheduling (Wilcoxon signed-rank blocked by object placement, p < 0.001 ), and a balanced weighting vector improves 14.5% over maximalist ones ( p < 0.001 ). With three AUVs both effects are smaller than the dispersion of the measurements, there being little contention to arbitrate. Object placement dominates throughout, explaining between 40% and 81% of the utility variance within a mission configuration against between 3% and 15% for the weighting vector. Consistent with this, the differences between weighting vectors within the studied grid fall inside the dispersion that target placement induces, so a lightweight estimator over the two descriptors is sufficient in operation and the exhaustive per-mission search can be dispensed with. Of five supervised regression families compared under leave-one-out cross-validation, Random Forest Regression is adopted as the most consistent across error criteria and fleet sizes. The contribution is the coordination system, together with a quantified account of the operating regime in which its aggregation mechanism pays off and of how far its parameters can be anticipated from high-level mission descriptors.

## 背景與目的
本研究主題為「Machine learning-based prediction of OWA parameters for communication-aware coordination in marine multi-robot systems」。Marine Multi-Robot Systems (MMRS) composed of Autonomous Underwater Vehicles (AUVs) and Autonomous Surface Vehicles (ASVs) are increasingly used in underwater exploration missions, where acoustic communication constraints hinder efficient coordination and data transmission. Communication-aware coordination frameworks often rely on Ordered Weighted Averaging (OWA) operators to aggregate multiple decision criteria, but the weighting vector on which their behaviour depends is usually fixed heuristically or through sim 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Machine learning-based prediction of OWA parameters for communication-aware coordination in marine multi-robot systems 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
