# 論文 05：A statistical framework for evaluating the repeatability and reproducibility of large language models

- 日期：2026-11-05
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：Journal of the American Medical Informatics Association
- Venue：Journal of the American Medical Informatics Association
- 發布時間：2026-11-05T00:00:00+00:00
- URL：https://doi.org/10.1093/jamia/ocag186
- PDF：https://academic.oup.com/jamia/advance-article-pdf/doi/10.1093/jamia/ocag186/73136033/ocag186.pdf
- DOI：10.1093/jamia/ocag186
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：48
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1933（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
OBJECTIVES: Systematic evaluation of variability in large language model (LLM)-generated outputs is critical for assessing their reliability. We developed a general statistical framework and Python package (llmReproScore) for quantifying the repeatability and reproducibility of LLM outputs. MATERIALS AND METHODS: Following US Food and Drug Administration terminology, our framework establishes four metrics for quantifying LLM repeatability and reproducibility along two dimensions: semantic and internal. Semantic metrics quantify variability in the meaning of LLM-generated outputs, whereas internal metrics quantify variability in token-generation certainty. We validated these metrics, and as an illustrative use case, applied them to diagnostic reasoning outputs generated across LLMs and prompting strategies using US Medical Licensing Examination questions and 90 real-world rare disease cases from the Undiagnosed Diseases Network. RESULTS: Validation results showed that semantic scores aligned with human ratings (Spearman ρ = 0.88 for repeatability and 0.66 for reproducibility) and confirmed that internal metrics capture variability in token-generation certainty. In the illustrative use case, LLM repeatability was generally not associated with accuracy, suggesting that LLM output variability and accuracy capture distinct dimensions of model performance. DISCUSSION: The proposed metrics can be used to characterize LLM output variability and systematically compare models, prompts, and generation settings. These comparisons can inform more rigorous selection of LLM configurations based on repeatability and reproducibility. CONCLUSION: We developed and validated generalizable metrics for quantifying LLM output variability. The proposed metrics can complement accuracy-based evaluation to inform experimental design and support more rigorous comparison and selection of models, prompts, and generation settings.

## 背景與目的
本研究主題為「A statistical framework for evaluating the repeatability and reproducibility of large language models」。OBJECTIVES: Systematic evaluation of variability in large language model (LLM)-generated outputs is critical for assessing their reliability. We developed a general statistical framework and Python package (llmReproScore) for quantifying the repeatability and reproducibility of LLM outputs. MATERIALS AND METHODS: Following US Food and Drug Administration terminology, our framework establishes four metrics for quantifying LLM repeatability and reproducibility along two dimensions: semantic and internal. Semantic met 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 A statistical framework for evaluating the repeatability and reproducibility of large language models 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
