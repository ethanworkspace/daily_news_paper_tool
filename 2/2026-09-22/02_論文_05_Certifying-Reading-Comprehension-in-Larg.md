# 論文 05：Certifying Reading Comprehension in Large Language Models

- 日期：2026-09-22
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：International Conference on Artificial Intelligence and Statistics
- Venue：International Conference on Artificial Intelligence and Statistics
- 發布時間：2026-08-30T00:00:00+00:00
- URL：https://proceedings.mlr.press/v300/chaudhary26a.html
- PDF：https://raw.githubusercontent.com/mlresearch/v300/main/assets/chaudhary26a/chaudhary26a.pdf
- DOI：
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1687（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Large Language Models (LLMs) are increasingly deployed in safety-critical systems that rely heavily on reading comprehension—extracting and reasoning over exten- sive in-context information. However, existing evaluations of LLMs on reading comprehension are typically over limited test sets containing only a tiny fraction of the vast number of possible prompts. Empirical evaluations on these test sets have questionable reliability and generalizability. We propose a fundamentally different approach: rather than evaluating LLMs with fixed datasets, we introduce the first framework for certifying LLMs based on large probability distributions over realistic reading comprehension prompts. To create these distributions, we use knowledge graphs (KGs) as structured representations of real-world knowledge and define the distributions’ sample spaces with prompts based on directed acyclic subgraphs of the KGs. We also incorporate realistic noise designed to mimic real-world complexity, such as distractor texts and synonyms. Our prompt distributions have i.i.d. samplers represented as probabilistic programs. Our framework generates novel, formal probabilistic quantitative certificates that provide high-confidence, tight bounds on the probability that an LLM correctly answers any prompt drawn from these distributions. We enable formal certification for SOTA LLMs by using an input-output example-driven approach. We apply our framework to certify SOTA LLMs in precision medicine and general question-answering domains. Our results uncover previously unknown vulnerabilities caused by natural prompt noise and establish the first formal performance hierarchies among these models.

## 背景與目的
本研究主題為「Certifying Reading Comprehension in Large Language Models」。Large Language Models (LLMs) are increasingly deployed in safety-critical systems that rely heavily on reading comprehension—extracting and reasoning over exten- sive in-context information. However, existing evaluations of LLMs on reading comprehension are typically over limited test sets containing only a tiny fraction of the vast number of possible prompts. Empirical evaluations on these test sets have questionable reliability and generalizability. We propose a fundamentally different approach: rather than evalu 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Certifying Reading Comprehension in Large Language Models 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
