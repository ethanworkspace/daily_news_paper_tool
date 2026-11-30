# 論文 05：Artificial Intelligence in Logistics Service Quality: A Bibliometric Analysis of Research Trends, Intellectual Structure, and Future Directions

- 日期：2026-11-23
- 來源層級：Tier 1
- 期刊/會議/來源：Journal of Logistics Informatics and Service Science
- Venue：Journal of Logistics Informatics and Service Science
- 發布時間：2026-11-01T00:00:00+00:00
- URL：https://doi.org/10.33168/jliss.2026.1112
- PDF：https://doi.org/10.33168/jliss.2026.1112
- DOI：10.33168/jliss.2026.1112
- arXiv：
- 影響指標：2yr_mean_citedness=2.22, h_index=24, i10_index=101 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Journal of Logistics Informatics and Service Science
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://doi.org/10.33168/jliss.2026.1112
- 全文字數：75125（pages=24, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
This study aims to analyse the existing literature and identify major research trends in artificial intelligence in logistics service quality research.Data were retrieved from the Scopus database, comprising 281 journal articles and review papers published between 2002 and 2026, after applying predefined inclusion and exclusion criteria to an initial dataset of 533 records.A bibliometric analysis was conducted using R Studio (Bibliometrix/Biblioshiny) and VOSviewer to examine publication trends, citation patterns, influential sources, country productivity, highly cited documents, keyword co-occurrence networks, and thematic structures within the research domain.The findings indicate a rapidly expanding body of research linking artificial intelligence and digital technologies with logistics service quality, customer satisfaction, e-commerce logistics, last-mile delivery, route optimization, and digital supply chain management.The field has experienced particularly strong growth after 2020, reaching its highest publication output in 2025.Customer satisfaction emerges as the most central keyword, suggesting that the literature remains strongly grounded in a service-quality and customer-experience perspective, even as advanced technologies such as artificial intelligence, machine learning, big data analytics, the Internet of Things, blockchain, automation, and optimization techniques become increasingly integrated into logistics service systems.Keyword co-occurrence analysis and thematic mapping are used as two complementary techniques.The keyword co-occurrence analysis identifies four major clusters representing distinct research streams, while thematic mapping reveals five thematic areas, reflecting different analytical logics underlying network-based clustering and centralitydensity-based classification.The study contributes to a clearer understanding of the intellectual structure of AI-driven logistics service quality research and provides future research directions related to customer experience, sustainable last-mile delivery, responsible AI adoption, and intelligent logistics service systems.

## 背景與目的
本研究旨在透過文獻計量分析，系統性梳理人工智慧在物流服務品質研究領域的發展脈絡。現有研究雖探討 AI 技術（機器學習、物聯網、區塊鏈等）在物流優化、路徑規劃、需求預測等面向的應用，但文獻分散於物流服務品質、顧客滿意度、電子商務物流、最後一哩配送等多條研究脈絡，缺乏整體智識結構的宏觀視角。此缺口使得難以識別核心研究主題、演化趨勢與新興議題，進而影響學者與實務工作者把握 AI 驅動物流服務品質的全貌。本文目標為建立該領域的出版趨勢、引用模式、關鍵字共現網絡與主題結構，並提出未來研究方向，以理論貢獻釐清智識基礎，實務貢獻輔助管理決策。

## 方法
問題設定：以 Scopus 資料庫為來源，檢索 2002–2026 年期間之期刊論文與綜述論文，經預設納入/排除標準篩選，自初始 533 筆記錄獲得 281 篇文獻作為分析樣本。輸入為文獻書目資料（標題、摘要、關鍵字、作者、發表年份、引用次數等），輸出為出版趨勢、引用模式、核心期刊/國家/文獻、關鍵字共現網絡與主題地圖。整體架構採雙軌文獻計量流程：(1) 使用 R Studio 搭配 Bibliometrix/Biblioshiny 套件進行基礎統計、引用分析、三田圖與歷史引用網絡；(2) 使用 VOSviewer 建構關鍵字共現網絡並執行網絡聚類，識別四大研究叢集；(3) 採用主題映射，依關鍵字中心度與密度進行二維分類，揭示五大主題區域。核心模組包括：資料前處理（去重、標準化關鍵字、同義詞合併）、共現矩陣建構、模塊度優化聚類演算法（VOSviewer 預設）、主題映射的中心度-密度矩陣劃分。訓練目標與損失函數不適用，屬非監督式結構探勘；最佳化策略為網絡佈局的吸引-排斥力平衡與模塊度最大化。推論流程：資料匯入 → 清洗 → 統計描述 → 共現網絡構建 → 聚類 → 主題映射 → 視覺化解讀。關鍵差異在於同時採用「網絡基礎聚類」與「中心度-密度主題分類」兩種互補邏輯，前者捕捉關鍵字共現的拓撲社群，後者依學術影響力與發展程度區分主題成熟度，提供雙重驗證視角。

## 結果
主要結果顯示：AI 與物流服務品質研究自 2020 年後快速增長，2025 年出版產出達峰值；「顧客滿意度」為最核心關鍵字，顯示文獻仍以服務品質與顧客體驗為核心導向。關鍵字共現分析識別出四大研究叢集，主題映射則揭示五大主題區域，反映不同分析邏輯下的結構差異。研究進一步提出四大未來方向：顧客體驗深化、永續最後一哩配送、負責任 AI 採納、智慧物流服務系統。摘錄未提供可驗證數字（如具體引用次數、叢集大小、模塊度指標），僅能觀察到定性結論：領域呈現跨學科融合趨勢，技術導向與服務導向並重。

## 限制與展望
研究限制包括：(1) 僅採 Scopus 單一資料庫且限期刊論文與綜述，可能遺漏會議論文、書章與非英語文獻；(2) 關鍵字共現與主題映射依賴作者提供關鍵字，無法完全捕捉語義細微差異；(3) 文獻計量屬靜態快照，難以即時反映 2026 年後最新發展；(4) 未實證驗證 AI 技術對服務品質的實際因果效果。潛在風險為過度依賴文獻計量指標而忽略質性內容深度。後續研究建議結合系統性文獻回顧、質性編碼與實證驗證，並擴展至多資料庫與多語言範圍。
