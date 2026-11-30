# 論文 04：Climate Knowledge in Large Language Models

- 日期：2026-09-28
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Artificial Intelligence for the Earth Systems
- Venue：Artificial Intelligence for the Earth Systems
- 發布時間：2026-09-29T00:00:00+00:00
- URL：https://doi.org/10.1175/aies-d-26-0017.1
- PDF：https://arxiv.org/pdf/2510.08043
- DOI：10.1175/aies-d-26-0017.1
- arXiv：2510.08043
- 影響指標：N/A
- 影響指標來源：
- 引用數：1
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：2695（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Large language models (LLMs) are increasingly deployed for climate-related applications, where understanding internal climatological knowledge is important for assessing their reliability. Despite growing adoption, the capacity of LLMs to recall climate normals from parametric knowledge (information stored in the model’s weights, without external retrieval) remains largely uncharacterized. We investigate this capacity focusing on a prototypical query: July mean 2-m air temperature, 1991–2020, at specified locations. We construct a global grid of queries at 1° resolution land points, providing coordinates and location descriptors, and validate responses against ERA5 reanalysis. We further extend the evaluation to the 12 monthly normals for 4 of our best-performing LLMs on a subset of the grid. Results show that LLMs reproduce broad geographic regularities in climatological temperature fields, capturing latitudinal and topographic patterns, with July root-mean-square errors of 3°–6°C and biases of ±1°C; errors are comparable across the annual cycle. However, spatially coherent errors remain: Performance degrades sharply above 1500 m, where root-mean-square error (RMSE) reaches 5°–13°C compared to 2°–4°C at lower elevations. Including geographic context (country, city, region) reduces errors by 27% on average. While models capture the global mean magnitude of observed warming between 1950–74 and 2000–24, they fail to reproduce spatial patterns of temperature change. This limitation highlights that while LLMs may capture present-day climate distributions, they struggle to represent the regional and local expression of long-term shifts in temperature essential for understanding climate dynamics. Our evaluation framework provides a reproducible benchmark for quantifying parametric climate knowledge in LLMs. Significance Statement People increasingly ask artificial intelligence chatbots about climate and weather at specific places. We tested whether these systems can recall basic climate facts, specifically average July temperatures worldwide, from what they absorbed during training, without access to any external databases. Chatbots capture broad temperature patterns (warm tropics, cool poles) with typical errors of 3°–6°C but struggle in mountainous areas where errors can exceed 10°C. Providing place names alongside coordinates reduced errors by about 27%, and accuracy was similar across all 12 months. Critically, while chatbots approximate the overall magnitude of recent global warming, they cannot reproduce its spatial structure. These findings highlight that chatbot-generated climate information should be verified against authoritative data sources.

## 背景與目的
本研究主題為「Climate Knowledge in Large Language Models」。Large language models (LLMs) are increasingly deployed for climate-related applications, where understanding internal climatological knowledge is important for assessing their reliability. Despite growing adoption, the capacity of LLMs to recall climate normals from parametric knowledge (information stored in the model’s weights, without external retrieval) remains largely uncharacterized. We investigate this capacity focusing on a prototypical query: July mean 2-m air temperature, 1991–2020, at specified locations 依目前可取得資料，本文的具體問題設定與貢獻細節仍需查閱原文引言與方法章節進一步確認。

## 方法
依目前可取得的摘要/全文摘錄，尚不足以完整還原方法細節。從可見資訊可初步判斷此研究與 Climate Knowledge in Large Language Models 相關，但模型架構、輸入輸出定義、核心模組機制、訓練目標與損失函數、最佳化流程、推論步驟及關鍵超參數等關鍵技術內容，仍需查閱原文方法章節、架構圖與實驗設定後才能可靠補齊；目前不宜臆測具體實作細節。

## 結果
摘錄未提供可驗證數字。依目前可取得資料，只能確認作者提出了相關方法方向與初步結論，但缺乏可核對的實驗指標、資料集規模、基線比較與消融結果，因此無法可靠總結量化成效。

## 限制與展望
依目前可取得資料，無法完整評估此研究的外部效度與部署成本。潛在限制可能包括資料代表性、基線比較公平性、計算資源需求、泛化能力與實際應用風險；後續需查閱原文實驗、附錄與限制說明確認。
