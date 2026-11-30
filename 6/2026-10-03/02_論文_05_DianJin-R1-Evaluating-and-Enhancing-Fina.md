# 論文 05：DianJin-R1: Evaluating and Enhancing Financial Reasoning in Large Language Models

- 日期：2026-10-03
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Conference proceedings/Conference proceedings - IEEE International Conference on Systems, Man, and Cybernetics
- Venue：Conference proceedings/Conference proceedings - IEEE International Conference on Systems, Man, and Cybernetics
- 發布時間：2026-10-01T00:00:00+00:00
- URL：https://doi.org/10.1109/smc63593.2026.11788661
- PDF：https://arxiv.org/pdf/2504.15716
- DOI：10.1109/smc63593.2026.11788661
- arXiv：2504.15716
- 影響指標：N/A
- 影響指標來源：
- 引用數：52
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1260（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/aliyun/qwen-dianjin
- 配對 Repo：aliyun/qwen-dianjin

## 摘要
Reasoning remains a major challenge for large language models (LLMs) in finance, where tasks demand domain-specific knowledge, precise calculation, and compliance adherence. We present DianJin-R1, a reasoning-enhanced framework that addresses these needs via reasoning-augmented supervision and reinforcement learning. We construct DianJinR1-Data, a dataset integrating CFLUE, FinQA, and a proprietary compliance corpus (CCC), covering diverse financial reasoning scenarios. Our models, DianJin-R1, are fine-tuned from Qwen2.5-Instruct series with structured outputs comprising reasoning steps and answers. To further boost reasoning quality, we apply Group Relative Policy Optimization (GRPO), using dual reward signals for structured output and correctness. Evaluations on five benchmarks—including three financial and two general reasoning datasets—show DianJin-R1 consistently outperforms baseline models, particularly in complex financial reasoning. Notably, on the real-world CCC set, our single-call models achieve or surpass multi-agent systems at lower computation cost. These results demonstrate DianJin-R1’s effectiveness and scalability for financial reasoning. Code and dataset will be publicly available at https://github.com/aliyun/qwen-dianjin.

## 背景與目的
本研究主題為「DianJin-R1: Evaluating and Enhancing Financial Reasoning in Large Language Models」。Reasoning remains a major challenge for large language models (LLMs) in finance, where tasks demand domain-specific knowledge, precise calculation, and compliance adherence. We present DianJin-R1, a reasoning-enhanced framework that addresses these needs via reasoning-augmented supervision and reinforcement learning. We construct DianJinR1-Data, a dataset integrating CFLUE, FinQA, and a proprietary compliance corpus (CCC), covering diverse financial reasoning scenarios. Our models, DianJin-R1, are fine-tuned from Q 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 DianJin-R1: Evaluating and Enhancing Financial Reasoning in Large Language Models 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
