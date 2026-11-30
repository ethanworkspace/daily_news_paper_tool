# 論文 01：A multimodal foundation model for molecular and morphologic data in oncology

- 日期：2026-11-30
- 來源層級：Tier 1（頂級期刊）
- 期刊/會議/來源：Nature Cancer
- Venue：Nature Cancer
- 發布時間：2026-11-20T00:00:00+00:00
- URL：https://doi.org/10.1038/s43018-026-01252-w
- PDF：https://arxiv.org/pdf/2501.16652
- DOI：10.1038/s43018-026-01252-w
- arXiv：2501.16652
- 影響指標：2yr_mean_citedness=16.76, h_index=147, i10_index=656 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Nature Cancer
- 引用數：135
- 解析程度：fulltext / html
- 全文來源：https://arxiv.org/html/2501.16652
- 全文字數：173337（pages=0, ocr_pages=0）
- GitHub/Code：https://github.com/prov-gigapath/prov-gigapath
- 配對 Repo：prov-gigapath/prov-gigapath

## 摘要
（無摘要）

## 背景與目的
現有病理基礎模型多為 patch encoder，僅能編碼小區域，處理 gigapixel 全切片影像 (WSI) 需額外訓練，且缺乏多模態分子數據指導。本研究提出 Threads，一個投影片級基礎模型，利用 47,171 張 H&E 染色切片與配對的基因體/轉錄體資料 (MBTG-47k) 進行多模態對比學習預訓練，旨在學習通用的 WSI 表徵，捕捉組織潛在分子組成，支援臨床亞型分級、突變預測、IHC 狀態判讀、治療反應與生存預測等 54 項腫瘤學任務，解決資料稀疏與輸入規模龐大的雙重挑戰。

## 方法
Threads 架構包含兩大組件：(1) ROI 編碼器採用 CONCHv1.5 (ViT-Large)，於數百萬影像塊經多模態圖文對齊預訓練；(2) 投影片編碼器以注意力機制聚合 tile embeddings 產生單一 WSI 向量。預訓練採用跨模態對比學習：將 WSI 表徵與對應分子嵌入對齊。分子資料分兩類：大量 RNA-seq 轉錄體資料 (MGH、TCGA、GTEx) 經單細胞基礎模型 (570 萬細胞預訓練) 編碼；標靶基因面板的 SNV、indels、CNV 基因體資料 (BWH) 經多層感知機編碼。訓練資料集 MBTG-47k 來自四來源：MGH (6,899)、BWH (20,556)、TCGA (10,209)、GTEx (9,507)。下游評估採線性探針：固定正則化參數的邏輯回歸分類 slide embeddings，指標含 AUC (二分類)、二次 Cohen's kappa (分級)、平衡準確率 (多類別)、c-index (生存)。基線模型包括 Prism (Virchow patch encoder + Perceiver)、GigaPath (ViT-Giant + LongNet)、Chief (CTransPath + ABMIL)。另進行外部隊列遷移性驗證、標籤效率分析 (小樣本治療反應任務) 及微調實驗。

## 結果
線性探針實驗顯示 Threads 顯著優於三基線：較 Prism、GigaPath、Chief 絕對增益分別 6.3%、9.9%、6.7% (P<<0.001)。各任務族群提升：臨床亞型分級 +2.1%、突變預測 +6.1%、IHC 狀態 +4.6%、預後預測 +8.9%。單任務層面 Threads 勝過 Prism 44/54、Chief 49/54、GigaPath 54/54。乳癌亞型 AUC 98.3%、肺癌亞型 AUC 98.2%、大腸癌分級 kappa 91.9%，接近專用 ABMIL 模型。外部遷移 9 項任務中 8 項優於基線，乳癌/肺癌亞型外部 AUC 維持 96.5%/98.4%。小樣本治療反應任務 (36-183 例) 亦展現優異標籤效率。微調進一步超越從頭訓練 (P<<0.001)。

## 限制與展望
依目前可取得資料，無法確認模型對極罕見癌種、不同種族族群、非 H&E 染色切片的泛化能力。預訓練依賴配對分子數據，可能受限於機構採集偏差 (MBTG-47k 以美東醫院為主)。計算資源需求大 (ViT-L + 注意力聚合)，部署門檻較高。評估僅含線性探針與微調，未探討端到端微調或提示學習。潛在風險包括分子嵌入噪聲傳播至形態表徵、臨床決策支援需進一步前瞻驗證。後續研究可擴展多模態融合策略、針對公平性與可解釋性進行系統性分析。
