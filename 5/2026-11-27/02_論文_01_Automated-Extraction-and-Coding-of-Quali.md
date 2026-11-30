# 論文 01：Automated Extraction and Coding of Qualitative Data Within Physician-Patient Communication in Cancer Care Using Natural Language Processing: Development and Validation Study.

- 日期：2026-11-27
- 來源層級：Tier 2（頂級國際會議）
- 期刊/會議/來源：JMIR formative research
- Venue：JMIR formative research
- 發布時間：2026-11-26T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43097417/
- PDF：
- DOI：10.2196/88404
- arXiv：
- 影響指標：N/A
- 影響指標來源：- 引用數：0
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：0（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：## 摘要

## 摘要
BACKGROUND: Large-scale analysis of qualitative clinical communication data typically requires substantial manual coding. Natural language processing (NLP) may reduce this burden by converting unstructured physician-patient communication transcripts into structured qualitative data. OBJECTIVE: This study aimed to develop, test, and validate an NLP application for identifying quality-of-life factors in cancer care communication. We also compared traditional machine learning (ML), rule-based, transformer-based, and out-of-the-box (OoB) large language model (LLM) approaches. METHODS: We analyzed 434 standardized patient encounter transcripts of physician-patient interactions collected from a prior study. A rule-based SpaCy model, traditional ML models, bidirectional encoder representations from transformer (BERT), Robustly Optimized BERT Pretraining Approach (RoBERTa), and the OoB Qwen3 LLM were evaluated using F1-scores. The highest-performing model was incorporated into a web-based NLP application and further assessed through manual validation. RESULTS: Transformer-based models demonstrated the strongest performance. RoBERTa achieved the highest initial F1-score of 83%, outperforming BERT at 80%, the OoB Qwen3 LLM model at 39%, and the rule-based SpaCy baseline at 34%. Manual validation of the RoBERTa model produced an F1-score of 91%. The comparatively low performance of Qwen3 indicated that OoB LLM use alone may not produce reliable results for qualitative, domain-specific clinical communication tasks. CONCLUSIONS: A fine-tuned transformer model (RoBERTa) was better suited to capturing the complexity of patient encounter transcripts than traditional ML, rule-based approaches, or an OoB LLM. The findings demonstrate the feasibility of using a manually validated, web-based NLP application trained on gold-standard annotations to transform large-scale physician-patient communication transcripts into structured qualitative data. Hybrid systems combining rule-based precision with the contextual capabilities of transformer models may further improve the identification of longer conversational sequences, including emotional expressions, question-answer exchanges, and multitopic utterances.

## 背景與目的
大規模質性臨床溝通資料的分析通常需耗費大量人工編碼，研究旨在開發、測試並驗證一個 NLP 應用，自動從醫師‑病人對話逐字稿中識別癌症照護中的生活品質因子，並比較傳統機器學習、規則ベース、Transformer 架構以及開箱即用大型語言模型（LLM）的表現，以評估不同技術路徑在領域特定質性任務上的可行性。

## 方法
問題設定為序列標註／分類任務，輸入為 434 份標準化病人就醫逐字稿，輸出為結構化的生活品質因子標記。研究依序建立並評估五類模型：(1) 規則ベース SpaCy 基線；(2) 傳統機器學習模型（具體演算法未於摘錄說明）；(3) BERT；(4) RoBERTa；(5) 開箱即用 Qwen3 LLM。所有模型均以 F1‑score 為指標進行比較。表現最佳的 RoBERTa 模型被整合至網頁型 NLP 應用中，並進一步進行人工驗證以確認預測品質。摘錄未提供資料前處理細節、特徵表示方式、損失函數、最佳化策略、微調超參數或推論流程等技術資訊，依目前可取得資料，無法確認這些實作細節。

## 結果
Transformer 模型表現最優。RoBERTa 初始 F1‑score 達 83%，優於 BERT 80%、Qwen3 39% 及規則ベース SpaCy 34%。經人工驗證後，RoBERTa F1‑score 提升至 91%。Qwen3 表現顯著較低，顯示單純使用開箱即用 LLM 在領域特定質性溝通任務上可能不可靠。傳統機器學習模型具體分數未於摘錄給出。

## 限制與展望
資料集僅含 434 份標準化逐字稿，樣本規模與多樣性可能限制模型泛化能力；評估僅採 F1‑score，缺乏精確率、召回率、類別級指標及統計顯著性檢定；未描述傳統 ML 具體模型、超參數搜尋、交叉驗證策略，難以重現；人工驗證流程、標註者一致性指標未說明；部署層面僅提及網頁應用，未涉及即時效能、隱私保護或臨床整合評估。後續研究可擴大多中心資料、引入混合規則‑Transformer 架構、探討提示工程提升 LLM 表現，並進行嚴謹的臨床效用驗證。
