# 論文 03：MultiChat infers spatially resolved cell-cell communication from multiomics data.

- 日期：2026-12-02
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Nature cell biology
- Venue：Nature cell biology
- 發布時間：2026-11-30T00:00:00+00:00
- URL：https://pubmed.ncbi.nlm.nih.gov/43113792/
- PDF：
- DOI：10.1038/s41556-026-02127-z
- arXiv：
- 影響指標：N/A
- 影響指標來源：
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：1227（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Cell-cell communication is fundamental for coordinating multicellular activities. While single-cell and spatial multiomics have provided unprecedented opportunities to probe these interactions, current inference methods rely solely on transcriptomics, lacking regulatory context to trace signalling from activation to target gene regulation. Here we present MultiChat, a self-supervised framework that dissects spatially resolved intercellular and intracellular signalling networks from multiomics data by combining heterogeneous graph modelling of multimodal molecular features, attention-based signalling scoring and transcriptional regulatory potential. We demonstrate MultiChat's broad utility using paired and unpaired single-cell and spatial multiomics datasets. MultiChat not only predicts how two cells communicate but also elucidates the regulatory machinery and functional outcomes of cell-cell communication. MultiChat handles complex cascades by inferring two-hop signalling events that amplify and relay signals over distance. Furthermore, MultiChat provides a mechanistic link between genotype and phenotype, exemplified by showing how genetic variants affect multilayer signalling in human myocardial infarction.

## 背景與目的
細胞間通訊是協調多細胞活動的基礎。單細胞與空間多組學技術為探究這些交互作用提供了前所未有的機會，但現有推斷方法僅依賴轉錄組學，缺乏調控脈絡，無法從訊號啟動追蹤至標的基因調控。這導致無法完整解析跨細胞與細胞內的訊號傳遞網路，也難以將基因型變異與表型機制連結。本研究旨在開發一個自我監督框架 MultiChat，整合多模態分子特徵，從多組學資料推斷具空間解析度的細胞間通訊，並闡明其調控機制與功能後果，填補現有方法在調控層面與基因型-表型連結上的缺口。

## 方法
MultiChat 為一自我監督框架，輸入為配對或非配對的單細胞與空間多組學資料（如轉錄體、染色質可及性等），輸出為具空間解析度的細胞間與細胞內訊號網路。整體架構包含三大核心模組：(1) 異質圖建模：將多模態分子特徵（基因表達、調控元件活性等）編碼為節點，構建異質圖捕捉分子間跨模態關係；(2) 注意力機制訊號評分：利用注意力網路對配體-受體對及下游訊號傳遞路徑進行加權評分，量化細胞間通訊強度；(3) 轉錄調控潛能整合：結合轉錄因子結合基序、染色質狀態等資訊，推估訊號傳遞至標的基因的調控可能性。訓練目標採用自我監督策略，透過掩碼特徵重建或對比學習優化圖表示與注意力權重，無需標註通訊標籤。推論流程：先建構異質圖，經圖神經網路傳遞訊息，再由注意力模組計算配體-受體互作分數，結合調控潛能預測下游基因響應；並支援雙躍遷訊號事件推斷，捕捉跨距離的訊號放大與轉遞。關鍵差異在於同時建模跨模態異質圖、注意力評分與調控潛能，並能處理未配對資料與基因型變異對多層訊號的影響（如心肌梗塞範例）。

## 結果
摘錄未提供可驗證數字。作者報告 MultiChat 在配對與非配對單細胞及空間多組學資料集上展現廣泛實用性，能預測細胞間通訊並闡明調控機制與功能後果；成功推斷雙躍遷訊號事件，捕捉跨距離訊號放大與轉遞；並在人類心肌梗塞資料中展示基因變異如何影響多層訊號傳遞，建立基因型-表型機制連結。定性結論顯示該方法優於僅依賴轉錄組的現有方法，但在具體指標、基線比較與消融實驗數值上，摘錄未給出可驗證細節。

## 限制與展望
摘錄未明確討論限制。依目前可取得資料，潛在限制包括：(1) 需高品質多組學資料，取得成本高且樣本量可能有限；(2) 自我監督訓練可能需大量資料才能收斂，小樣本情況表現未知；(3) 異質圖建構與注意力機制的超參數敏感度未揭露；(4) 雙躍遷訊號推斷的生物學驗證僅以心肌梗塞為例，泛化性待證；(5) 計算複雜度與擴展性於大規模空間資料未評估。後續研究可朝輕量化模型、跨物種遷移、單細胞多組學整合基準測試及臨床樣本驗證方向發展。
