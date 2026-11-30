# 論文 03：Multimodal cell foundation models require synergistic integration beyond alignment

- 日期：2026-11-30
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Nature Machine Intelligence
- Venue：Nature Machine Intelligence
- 發布時間：2026-11-09T00:00:00+00:00
- URL：https://doi.org/10.1038/s42256-026-01328-3
- PDF：https://www.nature.com/articles/s42256-026-01328-3.pdf
- DOI：10.1038/s42256-026-01328-3
- arXiv：
- 影響指標：2yr_mean_citedness=36.13, h_index=187, i10_index=957 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Nature Machine Intelligence
- 引用數：3
- 解析程度：fulltext / pdf+ocr
- 全文來源：https://www.nature.com/articles/s42256-026-01328-3.pdf
- 全文字數：127763（pages=30, ocr_pages=3）
- GitHub/Code：https://github.com/microsoft/cell_synergy
- 配對 Repo：microsoft/cell_synergy

## 摘要
Integrating measurements across modalities and scales into unified quantitative frameworks of cellular function is a central goal in computational biology. Although powerful unimodal foundation models exist, the scarcity of large-scale paired data limits joint multimodal training. This constraint favours compositional foundation models, which fuse frozen unimodal experts through a learned interface. However, it remains unclear when such fusion provides task-relevant information beyond the strongest unimodal representation rather than merely aggregating redundant signal. Here we introduce Synergistic Information Score, a metric grounded in partial information decomposition that quantifies information gain arising only from cross-modal interactions. Extending theory from self-supervised learning, we show that standard alignment-based objectives with frozen encoders collapse to detect linear redundancies, which constrains their ability to capture nonlinear synergistic states. This distinction is especially important for tasks that connect tissue morphology with gene expression. Benchmarking ten fusion methods on spatial transcriptomics datasets, we demonstrate that tasks dominated by linear redundancies are well served by unimodal baselines, whereas complex niche definitions benefit from synergy-aware integration. Finally, we perform a scaling analysis and show that fine-tuning a dominant unimodal expert is the most sample-efficient strategy for standard tasks. Together, these results suggest that progress in multimodal modelling of cellular state requires shifting from alignment-based objectives to synergy-driven integration that exploits complementary cross-modal signal.

## 背景與目的
計算生物學的核心目標是將多模態、多尺度測量整合為統一的細胞功能定量框架。雖然已有強大的單模態基礎模型，但大規模配對資料稀缺，限制了端到端多模態訓練，導致以凍結單模態專家為核心的組合式基礎模型（CFM）成為主流。然而，現有融合介面多採用對齊目標，難以判斷融合是否真正提供互補資訊，抑或僅疊加冗餘訊號。本文旨在解決此缺口，提出基於部分資訊分解的協同資訊分數（SIS）作為診斷指標，並從理論與實驗兩面證明對齊目標在凍結編碼器下會陷入線性冗餘的「譜上限」，進而主張需轉向協同驅動的整合策略。

## 方法
研究設定為：輸入為空間匹配的組織切片影像（組織病理）與空間轉錄體基因表達（GEX）patch；使用最先進的凍結基礎模型編碼器——UNI-25 處理病理影像、Nicheformer 處理空間轉錄體，分別產生潛在嵌入 Z1、Z2。融合介面 g 僅訓練輕量級模組，輸出融合表示 Z3 = [g1(Z1); g2(Z2)]，下游以線性探針評估。 基準涵蓋十種融合策略：簡單聚合（Concatenation）、光譜類（CCA、VICReg）與非光譜類（CoMM 等）。下游任務五類：利基分類、細胞類型組成回歸、空間鄰居預測、空間一致性、利基一致性，分別探測局部表型、空間組織與表示一致性。 核心指標 SIS 定義為：在固定線性探針下，融合表示對目標 Y 的互資訊增益相對於最強單模態基線的比例，正值代表可存取的協同資訊。理論上，將自監督學習的譜理論擴展至凍結編碼器多模態情境，證明多種對齊目標收斂至相同光譜解，僅能回復線性冗餘，無法捕捉非線性協同狀態。 實驗資料集包含肺纖維化肺組織、人類胸腺發育、乳癌三類空間轉錄體資料集，涵蓋從模態高度對應到顯著解析度不匹配的多種情境。另進行微調尺度分析，比較凍結融合與微調主導單模態專家在不同樣本量下的樣本效率。

## 結果
摘錄未提供可驗證數字。定性結論顯示：由線性冗餘主導的任務（如利基分類、細胞類型組成回歸）單模態基線已足夠，融合增益有限；涉及複雜利基定義與空間理解的任務（空間鄰居預測、空間/利基一致性）則顯著受益於協同感知融合（如 CoMM）。對齊基礎方法在跨模態依賴情境下表現飽和於單模態水平，而協同目標能突破譜上限。微調尺度分析指出，對標準任務而言，微調主導單模態專家為最樣本高效策略；僅在跨模態依賴任務且配對資料充足時，多模態整合才展現額外預測訊號。

## 限制與展望
研究受限於三個空間轉錄體資料集，泛化性待驗證；SIS 以線性探針估算互資訊，可能低估非線性下游模型可獲取的協同資訊；凍結編碼器假設忽略了端到端微調可能帶來的表示重塑；模態不平衡下 SIS 偏保守，可能掩蓋弱模態獨特貢獻；配對資料稀缺限制了融合介面訓練規模；未探討計算成本與部署可行性。後續研究可擴展至更多模態、更大規模配對資料、非線性探針與端到端協同訓練。
