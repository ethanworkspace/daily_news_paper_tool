# 論文 03：Feasibility and Acceptability of AI-Generated Formative Assessments for Patient Immunomonitoring Training: Mixed Methods Implementation Study.

- 日期：2026-11-27
- 來源層級：Tier 2（頂級國際會議）
- 期刊/會議/來源：JMIR formative research
- Venue：JMIR formative research
- 發布時間：2026-11-25T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43096326/
- PDF：https://pmc.ncbi.nlm.nih.gov/articles/PMC13806333/
- DOI：10.2196/86309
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
BACKGROUND: Traditional formative assessment development in specialized medical education is time-intensive and often poorly aligned with learning outcomes, particularly in highly technical domains such as patient immunomonitoring. Evidence on the feasibility and quality of AI-generated assessments in such specialized biomedical training remains limited. OBJECTIVE: This study aimed to evaluate the feasibility, implementation efficiency, expert review outcomes, and learner perceptions of a Claude 3.5 Sonnet-based approach for generating formative self-assessment questions from video-recorded lectures, contextualizing efficiency against lecturers' retrospective estimates of conventional manual question-writing time. METHODS: Using backward design and A-SMART (action-oriented, specific, measurable, achievable, relevant, and time-based) criteria, we processed 63 segments from 8 video-recorded lectures on cytokine profiling, flow cytometry, and immune-cell phenotyping. Claude 3.5 Sonnet (Anthropic), guided by specialized educational prompts, generated assessment questions from transcribed lecture content. Each question was independently reviewed by subject-matter experts for accuracy, relevance, cognitive-level appropriateness, and alignment with learning outcomes, and was then accepted without revision, revised with minor edits, or deleted. We tracked processing and review times and surveyed 12 course participants (70.6% response rate) on their perceptions. RESULTS: The large language model generated 439 assessment questions (7.0 per segment); 342 (77.9%) were accepted without edits, 37 (8.4%) after minor revision, and 60 (13.7%) were deleted, for an overall acceptance rate of 86.3% (n=379; 95% CI 82.8%-89.2%). Processing averaged 37 seconds per segment vs an estimated 4956 seconds for conventional manual question development, based on lecturers' retrospective estimates, corresponding to 99.3% time savings for generation alone and 84.4% when expert validation was included. Most questions were medium (n=251, 57.2%) or hard (n=165, 37.6%) difficulty, with medium-difficulty items showing the highest acceptance rate (228/251, 90.8%). Students rated helpfulness in understanding content and knowledge-gap identification (4.1/5 each); 83.3% (10/12) found the questions helpful for understanding content, and 75.0% (9/12) reported they helped identify knowledge gaps. CONCLUSIONS: AI-assisted assessment generation from video lectures was feasible, was associated with substantial implementation-efficiency gains relative to lecturers' retrospective estimates, achieved high question retention following expert review, and was positively perceived by participating learners in a specialized medical education context. Future studies should determine whether this approach also improves learning outcomes, knowledge retention, or summative performance. This workflow offers a potentially transferable implementation model for formative assessment design, with relevance to health professional education across resource settings, pending evaluation in other disciplines and institutions.

## 背景與目的
傳統醫學專業教育中的形成性評量開發耗時且常與學習目標脫節，尤其在免疫監測等高技術領域。現有關於 AI 自動生成評量題目的可行性與品質證據尚缺。本研究旨在評估以 Claude 3.5 Sonnet 為核心、結合 backward design 與 A‑SMART 標準，從錄影課程逐段產生自我評量題目之可行性、實作效率、專家審查結果與學習者感知，並以教師回顧估算之人工撰寫時間為基準進行效率比較。

## 方法
研究將 8 堂涉及細胞因子分析、流式細胞術與免疫細胞表型分析的錄影課程切分為 63 個片段，先以語音辨識轉錄為文字。輸入為逐段逐字稿，輸出為符合 A‑SMART（行動導向、具體、可衡量、可達成、相關、時限）與 backward design 原則的形成性自我評量題目。核心流程：(1) 以專用教育提示詞引導 Claude 3.5 Sonnet（Anthropic）依片段內容生成題目；(2) 每題由領域專家獨立審查，依準確性、相關性、認知層級適切性及與學習目標一致性判定為「無需修改接受」、「小幅修訂後接受」或「刪除」；(3) 記錄模型生成耗時與專家審查耗時。無傳統訓練階段，採零樣本提示工程，損失函數不適用。推論時逐段送入提示詞並收集生成結果。與既有方法差異在於：結合教學設計框架於提示詞中、採專家多維度審查機制、並量化生成與驗證總耗時以對照人工估算。

## 結果
模型共產出 439 題（平均每段 7.0 題），經專家審查 342 題（77.9%）無需修改、37 題（8.4%）小幅修訂、60 題（13.7%）刪除，整體保留率 86.3%（95% CI 82.8%–89.2%）。生成平均耗時 37 秒/段，教師回顧估算人工撰寫 4956 秒/段，單純生成節省 99.3%，含專家驗證仍節省 84.4%。題目難度以中等（251 題，57.2%）與困難（165 題，37.6%）為主，中等題保留率最高（90.8%）。12 位學員問卷回覆率 70.6%，理解內容與發現知識缺口皆獲 4.1/5 分，83.3% 認為有助理解，75% 認為有助找出缺口。

## 限制與展望
樣本僅 8 堂課、63 片段與 12 位學員，且教師人工時間為事後估算而非實測，可能高估效率增益；單一 LLM（Claude 3.5 Sonnet）與單一機構限制泛化性；未測量實際學習成效、知識保留或總結性考試表現；專家審查標準雖多維度但仍屬主觀；後續需跨學科、多機構驗證並納入學習結果指標。
