# 論文 02：From Memory to World Models: Building Stateful AI Agents for Penetration Testing

- 日期：2026-10-04
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：OpenAlex
- Venue：OpenAlex
- 發布時間：2026-10-01T00:00:00+00:00
- URL：https://doi.org/10.1109/gaiss66401.2026.11779667
- PDF：
- DOI：10.1109/gaiss66401.2026.11779667
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1896（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Autonomous penetration-testing frameworks increasingly ship a persistent memory component — a relational store, a vector index, a knowledge graph, or a state dashboard — and treat its presence as evidence that the agent retains and reuses what it discovers. This paper argues that persistence does not imply participation. We distinguish a world view, a persistent record of what an agent has observed, from an operational world model, in which changes to that record re-enter subsequent reasoning. Based on a comparative evaluation of open-source AI-driven autonomous penetration-testing frameworks, we selected PentAGI as the reference framework due to its mature multi-agent orchestration, extensible architecture, and suitability as a foundation for stateful autonomous security agents. Qualitative analysis of its agent executions identified a state-participation gap: environmental knowledge is durably stored while subsequent turns reason from conversational context, producing redundant discovery, credential amnesia, and finding rediscovery. We present World State, an engine-agnostic state-intelligence layer that combines a persistent structured representation of the target environment with an event-driven control loop. We report the implementation, an evaluation design separating system-level correctness from effects on agent behavior, and an account of which parts of the loop are live. The results demonstrate that the state-participation loop is operational and provide preliminary evidence for evaluating its behavioral and cost effects, without establishing causal performance improvement. Finally, we derive architectural principles for future autonomous penetration-testing systems, and argue for treating world models as first-class operational components that participate in agent reasoning and execution rather than serving solely as persistence or visualization layers.

## 背景與目的
本研究主題為「From Memory to World Models: Building Stateful AI Agents for Penetration Testing」。Autonomous penetration-testing frameworks increasingly ship a persistent memory component — a relational store, a vector index, a knowledge graph, or a state dashboard — and treat its presence as evidence that the agent retains and reuses what it discovers. This paper argues that persistence does not imply participation. We distinguish a world view, a persistent record of what an agent has observed, from an operational world model, in which changes to that record re-enter subsequent reasoning. Based on a comparativ 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 From Memory to World Models: Building Stateful AI Agents for Penetration Testing 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
