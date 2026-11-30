# 論文 01：A multimodal foundation model for molecular and morphologic data in oncology

- 日期：2026-11-27
- 來源層級：Tier 1
- 期刊/會議/來源：Nature Cancer
- Venue：Nature Cancer
- 發布時間：2026-11-20T00:00:00+00:00
- URL：https://doi.org/10.1038/s43018-026-01252-w
- PDF：https://arxiv.org/pdf/2501.16652
- DOI：10.1038/s43018-026-01252-w
- arXiv：2501.16652
- 影響指標：2yr_mean_citedness=16.75, h_index=147, i10_index=656 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Nature Cancer
- 引用數：134
- 解析程度：fulltext / html
- 全文來源：https://arxiv.org/html/2501.16652
- 全文字數：173337（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/prov-gigapath/prov-gigapath
- 配對 Repo：prov-gigapath/prov-gigapath

## 摘要
（無摘要）

## 背景與目的
現有病理基礎模型多為區塊編碼器，僅能處理極小區域，需額外訓練才能編碼完整千億像素全切片影像（WSI），且缺乏多模態資料整合。本研究針對腫瘤病理中資料稀少、WSI 檔案龐大、下游標籤效率低等問題，提出 Threads：一個可對任意尺寸 WSI 產生通用表示的切片級基礎模型。Threads 在 47,171 個配對 H&E 染色切片與基因組/轉錄組資料（MBTG-47k）上，透過跨模態對比學習預訓練，旨在捕捉組織潛在分子組成，實現廣泛下游任務的標籤高效泛化。

## 方法
Threads 包含兩大組件：(1) ROI 編碼器採用 CONCHv1.5（ViT-Large），於數百萬影像區塊經區塊-文本多模態學習預訓練；(2) 切片編碼器利用注意力機制聚合區塊嵌入為切片表示。預訓練使用跨模態對比學習，將切片表示與分子嵌入對齊。分子資料包含兩類：大量 RNA 定序轉錄組（MGH、TCGA、GTEx）經單細胞基礎模型（570 萬細胞預訓練）編碼；標靶基因面板的 SNV、indels、CNV 基因組資料（BWH）經多層感知機編碼。資料集 MBTG-47k 來自 MGH (6,899)、BWH (20,556)、TCGA (10,209)、GTEx (9,507)。下游評估採線性探針，涵蓋 54 項任務（臨床亞型分級 8、基因突變預測 21、IHC 狀態 12、治療反應與生存預測 13），跨 23 群隊、17 來源。基線模型為 Prism (Virchow+Perceiver)、GigaPath (ViT-Giant+LongNet)、Chief (CTransPath+ABMIL)。指標採 AUC、二次 Cohen's kappa、平衡準確率、c-index。另進行外部群隊遷移性驗證（9 任務）及標籤效率實驗（小樣本治療反應預測）。

## 結果
線性探針下 Threads 顯著優於所有基線：較 Prism、GigaPath、Chief 絕對增益分別 6.3%、9.9%、6.7%（P<<0.001）。各任務族群：臨床亞型分級 +2.1%（勝 Prism）、突變預測 +6.1%（勝 Chief）、IHC 狀態 +4.6%（勝 Prism）、預後 +8.9%（勝 Prism）。單一任務層面 Threads 勝 Prism 44/54、勝 Chief 49/54、勝 GigaPath 54/54。具體指標：乳癌亞型 AUC 98.3%、肺癌亞型 AUC 98.2%、大腸癌分級二次 kappa 91.9%。外部遷移 9 任務中 8 任務勝出，肺癌亞型 98.4%、乳癌亞型 96.5%、ER/PR 狀態 88.5%/79.4%。小樣本治療反應任務（36-183 病人）亦表現優異。微調初始化亦顯著優於從頭訓練。

## 限制與展望
論文摘錄未明確討論限制。依目前可取得資料，潛在限制包括：(1) 預訓練資料以美國機構為主（MGH、BWH、TCGA、GTEx），族群與機構代表性有待驗證；(2) 轉錄組與基因組資料異質性可能引入模態對齊偏差；(3) 線性探針評估未充分發揮模型非線性潛力；(4) 外部驗證僅 9 任務，泛化範圍有限；(5) 大規模預訓練計算資源需求高，部署門檻較高；(6) 缺乏前瞻性臨床驗證。後續研究可擴展多族群資料、探索端到端微調、進行前瞻性試驗。
