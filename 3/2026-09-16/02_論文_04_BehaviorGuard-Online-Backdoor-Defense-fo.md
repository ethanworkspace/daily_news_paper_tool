# 論文 04：BehaviorGuard: Online Backdoor Defense for Deep Reinforcement Learning

- 日期：2026-09-16
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：International Joint Conference on Artificial Intelligence
- Venue：International Joint Conference on Artificial Intelligence
- 發布時間：2026-09-01T00:00:00+00:00
- URL：https://doi.org/10.24963/ijcai.2026/584
- PDF：https://www.ijcai.org/proceedings/2026/0584.pdf
- DOI：10.24963/ijcai.2026/584
- arXiv：2605.05977
- 影響指標：N/A
- 影響指標來源：
- 引用數：2
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1194（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Backdoor attacks pose a serious threat to deep reinforcement learning (DRL). Current defenses typically rely on reward anomalies to reverse-engineer triggers and model finetuning to remove backdoors. However, complex trigger patterns undermine their robustness, and fine-tuning entails high costs, limiting practical utility. To this end, we shift defense concerns to trigger-agnostic backdoor output behaviors and propose BehaviorGuard, an online behavior-based backdoor detection and mitigation framework for DRL. Specifically, we find that regardless of attacks, backdoored policies induce consistent shifts in action distributions to ensure reliable activation, leaving detectable traces in high-quantile regions and distribution tails, even in the absence of triggers. Based on this, we design a novel metric that captures behavioral drift in action distributions to identify and suppress backdoor actions at runtime. To our knowledge, this is the first online backdoor defense that counters attacks both in single- and multi-agent DRL. Evaluated across diverse benchmarks with different backdoor attacks, BehaviorGuard consistently surpasses prior methods in both efficacy and efficiency.

## 背景與目的
本研究主題為「BehaviorGuard: Online Backdoor Defense for Deep Reinforcement Learning」。Backdoor attacks pose a serious threat to deep reinforcement learning (DRL). Current defenses typically rely on reward anomalies to reverse-engineer triggers and model finetuning to remove backdoors. However, complex trigger patterns undermine their robustness, and fine-tuning entails high costs, limiting practical utility. To this end, we shift defense concerns to trigger-agnostic backdoor output behaviors and propose BehaviorGuard, an online behavior-based backdoor detection and mitigation framework for DRL. Spec 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 BehaviorGuard: Online Backdoor Defense for Deep Reinforcement Learning 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
