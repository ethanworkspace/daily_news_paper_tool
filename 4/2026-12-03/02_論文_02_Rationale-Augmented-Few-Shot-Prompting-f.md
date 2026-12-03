# 論文 02：Rationale-Augmented Few-Shot Prompting for LLM-Based Structured Information Extraction From Free-Text Radiology Reports in Perihilar Cholangiocarcinoma: A Multicenter Study.

- 日期：2026-12-03
- 來源層級：Tier 4（一般期刊）
- 期刊/會議/來源：AJR. American journal of roentgenology
- Venue：AJR. American journal of roentgenology
- 發布時間：2026-12-02T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43123118/
- PDF：
- DOI：10.2214/ajr.26.35895
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2749（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Background: Extracting structured information from free-text radiology reports of perihilar cholangiocarcinoma requires detailed anatomic knowledge and clinical reasoning. Objective: To assess the effect of in-context prompting strategies, particularly rationale-augmented few-shot prompting, on the accuracy of large language models (LLMs) in extracting structured information from free-text radiology reports in patients with perihilar cholangiocarcinoma. Methods: This retrospective study included 447 patients diagnosed with perihilar cholangiocarcinoma from January 2010 to December 2022, comprising an internal cohort of 259 patients (median age, 69 years; 179 male, 80 female) from one institution and an external cohort of 188 patients (median age, 73.5 years; 116 male, 72 female) from three other institutions. A gastrointestinal radiologist reviewed reports of each patient's baseline imaging (varying combinations of CT, MRI, and PET) to establish the reference standard for bile duct invasion, Bismuth classification, tumor-vessel contact, and regional lymph node metastasis. Two LLMs, GPT-5.2 and Gemini-3-flash-preview, each at low and high reasoning configurations, were evaluated for those four fields using zero-shot, one-shot, few-shot, and rationale-augmented few-shot prompting. Example reports in the prompts were obtained from the internal cohort's institution. Extraction accuracy was evaluated. Results: For all eight combinations of cohort, model, and configuration, accuracy for bile duct invasion was significantly greater for rationale-augmented few-shot prompting than for zero-shot prompting; across models and configurations, accuracy for zero-shot and rationale-augmented few-shot prompting ranged in the internal cohort from 74.5-89.8% and 89.6-93.7%, respectively, and in the external cohort from 73.0-87.8% and 83.3-90.2%, respectively. Accuracy for bile duct invasion showed overall stepwise increases across the four prompting strategies (from zero-shot to one-shot, few-shot, and rationale-augmented few-shot prompting). Across eight combinations of cohorts, models, and configurations, rationale-augmented few-shot prompting yielded significantly greater accuracy than zero-shot prompting for one combination for Bismuth classification, one combination for tumor-vessel contact, and two combinations for regional lymph node metastasis. Conclusion: Rationale-augmented few-shot prompting improved the accuracy of information extraction for bile duct invasion but did not consistently improve accuracy for other extracted fields. Clinical Impact: The impact of prompt engineering strategies on LLM performance depends on task characteristics (e.g., the degree of reasoning required and nature of analyzed text).

## 背景與目的
本研究針對門靜脈膽管癌（perihilar cholangiocarcinoma）的自由文字放射科報告，探討如何利用大型語言模型（LLM）萃取結構化資訊（膽管侵犯、Bismuth 分類、腫瘤-血管接觸、區域淋巴結轉移）。現有方法多依賴零樣本或少樣本提示，缺乏臨床推理輔助，導致準確度不穩。本文旨在評估「理由增強少樣本提示」（rationale-augmented few-shot prompting）對 LLM 萃取準確度的影響，並比較不同模型與推理配置下的表現，以釐清提示工程策略在需解剖知識與臨床推理任務上的效用。

## 方法
研究設定為從自由文字放射科報告（CT、MRI、PET 組合）中萃取四項結構化標籤：膽管侵犯、Bismuth 分類、腫瘤-血管接觸、區域淋巴結轉移。輸入為完整報告文本，輸出為四個欄位的離散類別。系統架構採用純提示工程，無微調：使用兩個商用 LLM（GPT-5.2、Gemini-3-flash-preview），各自在低推理與高推理兩種配置下運行。提示策略包含四級：零樣本、單樣本、少樣本、理由增強少樣本。少樣本範例取自內部隊列機構，理由增強版在範例中額外提供臨床推理步驟（如解剖判斷依據）。資料前處理僅將報告文本直接餵入提示，無特徵工程。訓練目標不存在，僅以上下文學習進行推論；推論流程為將目標報告與提示模板拼接，經 LLM 生成結構化輸出，再與放射科醫師建立的參考標準比對準確度。關鍵差異在於理由增強少樣本引入顯式推理鏈，試圖模擬醫師決策過程，而非單純示範輸入輸出對應。

## 結果
在膽管侵犯任務上，理由增強少樣本提示在所有八種隊列-模型-配置組合中均顯著優於零樣本；內部隊列零樣本準確度 74.5-89.8%，理由增強少樣本 89.6-93.7%；外部隊列零樣本 73.0-87.8%，理由增強少樣本 83.3-90.2%。四種提示策略呈現階梯式提升趨勢。對於 Bismuth 分類、腫瘤-血管接觸、區域淋巴結轉移，摘錄未提供可驗證數字，僅指出理由增強少樣本在極少數組合達顯著優勢，整體未持續改善。結論為理由增強對需高度推理的膽管侵犯有效，但對其他欄位效果不一。

## 限制與展望
本研究為回顧性多中心設計，範例僅來自單一機構，可能限制泛化性；僅測試兩個商用 LLM 及四種提示策略，未涵蓋開源模型、微調或更多推理配置；評估指標僅有準確度，缺乏召回率、F1、校準度等綜合指標；未分析錯誤類型、推理鏈品質或計算成本；外部驗證隊列較小（188 例），且僅針對門靜脈膽管癌，其他癌別或報告風格的表現依目前可取得資料，無法確認。後續研究可擴展任務、模型與評估維度。
