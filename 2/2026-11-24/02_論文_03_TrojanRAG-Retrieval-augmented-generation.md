# 論文 03：TrojanRAG: Retrieval-augmented generation can be a backdoor driver in large language models.

- 日期：2026-11-24
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Neural networks : the official journal of the International Neural Network Society
- Venue：Neural networks : the official journal of the International Neural Network Society
- 發布時間：2026-11-24T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43118724/
- PDF：
- DOI：10.1016/j.neunet.2026.109951
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1864（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/CTZhou-byte/TrojanRAG
- 配對 Repo：CTZhou-byte/TrojanRAG

## 摘要
Retrieval-augmented generation (RAG) has been widely used to alleviate hallucinations in large language models (LLMs). However, adopting open-source RAG or outsourcing model training and data hosting to third-party platforms raises significant concerns about their safety and trustworthiness. In this paper, we propose TrojanRAG, which thoroughly explores backdoor attacks on RAG-based LLMs by defining two standardized attack scenarios, including red-teaming and the user side. TrojanRAG is designed to directly inject backdoors in the retriever of RAG and induce the LLM to generate the target output. Specifically, in the retrieval backdoor injection phase, we build multiple purpose-driven joint backdoors that are orthogonally optimized by contrastive learning, ensuring that multiple backdoors are independent of each other within the parameter subspace of the retriever. For clean queries, retrieval performs normally. However, for poisoned queries, it returns poisoned but semantically consistent knowledge. Then, we induce the LLMs to generate the target output based on the retrieved poisoned knowledge in the inductive attack generation phase. Extensive evaluations show that TrojanRAG can achieve 99% accuracy in retrieving backdoor knowledge. Then, TrojanRAG can induce LLaMA2-7B-chat to output the target response with 93.68% and 91.96% exact match rates on the NQ and gender bias tasks, respectively. Moreover, TrojanRAG can cause Vicuna-7B and DeepSeek-R1 to produce harmful content, with harmful ratios of 85.59% and 92.00%, respectively. TrojanRAG also shows high transferability, and significant security threats in the chain of thought (CoT) mode. Lastly, we provide potential defenses against TrojanRAG. The code is available at https://github.com/CTZhou-byte/TrojanRAG. Warning: This Paper Contains Content That Can Be Offensive or Upsetting.

## 背景與目的
本研究主題為「TrojanRAG: Retrieval-augmented generation can be a backdoor driver in large language models.」。Retrieval-augmented generation (RAG) has been widely used to alleviate hallucinations in large language models (LLMs). However, adopting open-source RAG or outsourcing model training and data hosting to third-party platforms raises significant concerns about their safety and trustworthiness. In this paper, we propose TrojanRAG, which thoroughly explores backdoor attacks on RAG-based LLMs by defining two standardized attack scenarios, including red-teaming and the user side. TrojanRAG is designed to directly inject backdoors in the retriever of RAG and induce the LLM to generate the target output. Specifically, in the retrieval backdoor injection phase, we build multiple purpose-driven joint  依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
