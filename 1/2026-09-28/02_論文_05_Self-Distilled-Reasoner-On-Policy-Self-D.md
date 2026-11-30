# 論文 05：Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models

- 日期：2026-09-28
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：International Conference on Machine Learning
- Venue：International Conference on Machine Learning
- 發布時間：2026-09-29T00:00:00+00:00
- URL：https://proceedings.mlr.press/v306/zhao26be.html
- PDF：https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhao26be/zhao26be.pdf
- DOI：10.48550/arxiv.2601.18734
- arXiv：2601.18734
- 影響指標：N/A
- 影響指標來源：
- 引用數：754
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1380（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/siyan-zhao/OPSD
- 配對 Repo：siyan-zhao/OPSD

## 摘要
Knowledge distillation improves large language model (LLM) reasoning by compressing the knowledge of a teacher LLM to train smaller LLMs. On-policy distillation advances this approach by having the student sample its own trajectories while a teacher LLM provides dense token-level supervision, addressing the distribution mismatch between training and inference in off-policy distillation methods. However, on-policy distillation typically requires a separate, often larger, teacher LLM and does not explicitly leverage ground-truth solutions available in reasoning datasets. Inspired by the intuition that a sufficiently capable LLM can rationalize external privileged reasoning traces and teach its weaker self, we introduce On-Policy Self-Distillation (OPSD), a learning algorithm where a single LLM acts as both teacher and student with different contexts. The teacher policy conditions on privileged information (e.g., verified reasoning traces) while the student policy sees only the question; training minimizes the per-token divergence between these distributions over the student's own rollouts. We demonstrate the efficacy of our method on multiple mathematical reasoning benchmarks, achieving superior token efficiency compared to reinforcement learning methods and better performance over off-policy distillation methods. Code repo: https://github.com/siyan-zhao/OPSD.

## 背景與目的
本研究主題為「Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models」。Knowledge distillation improves large language model (LLM) reasoning by compressing the knowledge of a teacher LLM to train smaller LLMs. On-policy distillation advances this approach by having the student sample its own trajectories while a teacher LLM provides dense token-level supervision, addressing the distribution mismatch between training and inference in off-policy distillation methods. However, on-policy distillation typically requires a separate, often larger, teacher LLM and does not explicitly leverage 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
