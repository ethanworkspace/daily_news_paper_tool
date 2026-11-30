# 論文 05：Navigating the Optimization Gap: Challenges and Improvements in Deep Learning Model Deployment

- 日期：2026-11-28
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Journal of Artificial Intelligence Research
- Venue：Journal of Artificial Intelligence Research
- 發布時間：2026-11-25T00:00:00+00:00
- URL：https://doi.org/10.1613/jair.1.22113
- PDF：https://jair.org/index.php/jair/article/download/22113/27388
- DOI：10.1613/jair.1.22113
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1593（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Background: Deep learning models that excel on offline benchmarks often underdeliver under strict latency, cost, and reliability targets. We call this mismatch the optimization gap. Objectives: Inference already dominates ML infrastructure budgets, yet datacenter GPUs often sit idle between bursts of traffic, so the gap has a direct cost. We aim to unify the fragmented literature on deployment challenges into a framework that practitioners and researchers can act on. Methods: Following an explicit search protocol, we review 93 papers, most published since 2018, on model conversion, precision tuning, compiler optimization, inference serving, and operational pipelines across GPUs, TPUs, NPUs, FPGAs, CPUs, and custom cloud ASICs. We decompose the optimization gap into five analytically distinct dimensions: performance, efficiency, compatibility, observability, and operational robustness, the last of which includes security, privacy, and compliance. We then map mitigations at the model, compiler, system, and pipeline levels. Results: Case studies in vision, large language models, edge deployment, and non-Nvidia hardware ecosystems show how workload characteristics reshape which bottleneck dominates and which interventions pay off most. Conclusions: Five research directions need substantially more attention: automating optimization policies, ensuring crosshardware portability across heterogeneous accelerators, restoring observability to compiled graphs, building integrated deployment benchmarks, and treating deployment-time security and compliance as first-class concerns.

## 背景與目的
本研究主題為「Navigating the Optimization Gap: Challenges and Improvements in Deep Learning Model Deployment」。Background: Deep learning models that excel on offline benchmarks often underdeliver under strict latency, cost, and reliability targets. We call this mismatch the optimization gap. Objectives: Inference already dominates ML infrastructure budgets, yet datacenter GPUs often sit idle between bursts of traffic, so the gap has a direct cost. We aim to unify the fragmented literature on deployment challenges into a framework that practitioners and researchers can act on. Methods: Following an explicit search protocol, 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Navigating the Optimization Gap: Challenges and Improvements in Deep Learning Model Deployment 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
