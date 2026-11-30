# 論文 05：A Survey on Inference Engines for Large Language Models: Perspectives on Optimization and Efficiency

- 日期：2026-11-01
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：ACM Transactions on Intelligent Systems and Technology
- Venue：ACM Transactions on Intelligent Systems and Technology
- 發布時間：2026-10-29T00:00:00+00:00
- URL：https://doi.org/10.1145/3803798
- PDF：https://arxiv.org/pdf/2505.01658
- DOI：10.1145/3803798
- arXiv：2505.01658
- 影響指標：N/A
- 影響指標來源：
- 引用數：55
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1614（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/sihyeong/Awesome-LLM-Inference-Engine
- 配對 Repo：sihyeong/Awesome-LLM-Inference-Engine

## 摘要
Large Language Models (LLMs) are widely applied in chatbots, code generators, and search engines. Workload such as chain-of-thought, complex reasoning, and agent services significantly increase inference cost by invoking the model repeatedly. Optimization methods such as parallelism, compression, and caching have been adopted to reduce costs, but the diverse service requirements make it hard to select the right method. Recently, specialized LLM inference engines have emerged as a key component for integrating the optimization methods into service-oriented infrastructures. However, a systematic study on inference engines is still lacking. This article provides a comprehensive evaluation of 25 open source and commercial inference engines. We analyze each inference engine in terms of ease-of-use, ease-of-deployment, general-purpose support, scalability, and suitability for throughput- and latency-aware computation. Furthermore, we explore the design goals of each inference engine by investigating the optimization techniques it supports. In addition, we assess the ecosystem maturity of open source inference engines and handle the performance and cost policy of commercial solutions. We outline future research directions that include support for complex LLM-based services, support of various hardware, and enhanced security, offering practical guidance to researchers and developers in selecting and designing optimized LLM inference engines. We also provide a public repository to continually track developments in this fast-evolving field: https://github.com/sihyeong/Awesome-LLM-Inference-Engine.

## 背景與目的
本研究主題為「A Survey on Inference Engines for Large Language Models: Perspectives on Optimization and Efficiency」。Large Language Models (LLMs) are widely applied in chatbots, code generators, and search engines. Workload such as chain-of-thought, complex reasoning, and agent services significantly increase inference cost by invoking the model repeatedly. Optimization methods such as parallelism, compression, and caching have been adopted to reduce costs, but the diverse service requirements make it hard to select the right method. Recently, specialized LLM inference engines have emerged as a key component for integrating the o 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 A Survey on Inference Engines for Large Language Models: Perspectives on Optimization and Efficiency 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
