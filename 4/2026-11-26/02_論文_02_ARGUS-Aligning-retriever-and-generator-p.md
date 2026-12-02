# 論文 02：ARGUS: Aligning retriever and generator preferences in RAG via unified signals.

- 日期：2026-11-26
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Neural networks : the official journal of the International Neural Network Society
- Venue：Neural networks : the official journal of the International Neural Network Society
- 發布時間：2026-11-26T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43118723/
- PDF：
- DOI：10.1016/j.neunet.2026.109962
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1143（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/biu0904/ARGUS
- 配對 Repo：biu0904/ARGUS

## 摘要
Retrieval-Augmented Generation (RAG) incorporates external knowledge to mitigate hallucinations in Large Language Models (LLMs) and improve performance on knowledge-intensive tasks. However, differences in model architectures, training objectives and task formulations between retrievers and generators may lead to a preference gap that limits RAG performance. To address this challenge, we propose a framework for aligning retriever and generator preferences via unified signals (ARGUS). Specifically, we develop a passage utility modeling approach that integrates three complementary signals. The initial retrieval score measures query-passage relevance, while contrastive perplexity uses LLM generation probabilities to quantify a passage's contribution to answer generation. The reasoning-aware signal uses passage-rationale embedding similarity as a proxy for reasoning support. We combine these signals into a target distribution for fine-tuning a lightweight reranker with limited training data. Experiments on six benchmark datasets demonstrate the effectiveness of ARGUS (Source code is available at https://github.com/biu0904/ARGUS).

## 背景與目的
本研究主題為「ARGUS: Aligning retriever and generator preferences in RAG via unified signals.」。Retrieval-Augmented Generation (RAG) incorporates external knowledge to mitigate hallucinations in Large Language Models (LLMs) and improve performance on knowledge-intensive tasks. However, differences in model architectures, training objectives and task formulations between retrievers and generators may lead to a preference gap that limits RAG performance. To address this challenge, we propose a framework for aligning retriever and generator preferences via unified signals (ARGUS). Specifically, we develop a passage utility modeling approach that integrates three complementary signals. The initial retrieval score measures query-passage relevance, while contrastive perplexity uses LLM gener 依目前可取得資料，仍需查閱原文以完整確認研究問題、既有缺口與具體貢獻。

## 方法
依目前可取得資料，無法可靠還原完整方法細節。需查閱原文確認問題設定與輸入輸出、整體架構、核心模組機制、資料處理或特徵表示、訓練目標與最佳化流程，以及推論或部署流程；目前不宜臆測未經證實的技術細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，無法確認具體實驗指標、資料集規模、基線比較或消融結果；如需結論，應以原文結果章節與附錄為準。

## 限制與展望
依目前可取得資料，無法完整確認限制與展望。後續應查閱原文說明資料代表性、泛化能力、計算成本、評估公平性與實際部署風險，並以保守方式評估其適用範圍。
