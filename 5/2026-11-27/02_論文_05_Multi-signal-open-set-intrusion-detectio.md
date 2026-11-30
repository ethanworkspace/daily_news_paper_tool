# 論文 05：Multi-signal open-set intrusion detection and incremental learning for smart grid cybersecurity

- 日期：2026-11-27
- 來源層級：Tier 2
- 期刊/會議/來源：Scientific Reports
- Venue：Scientific Reports
- 發布時間：2026-11-24T00:00:00+00:00
- URL：https://doi.org/10.1038/s41598-026-72478-y
- PDF：https://www.nature.com/articles/s41598-026-72478-y_reference.pdf
- DOI：10.1038/s41598-026-72478-y
- arXiv：
- 影響指標：2yr_mean_citedness=6.60, h_index=490, i10_index=191208 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Scientific Reports
- 引用數：0
- 解析程度：fulltext / pdf
- 全文來源：https://www.nature.com/articles/s41598-026-72478-y_reference.pdf
- 全文字數：62084（pages=19, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：

## 摘要
Smart grids depend on communication networks. This exposes them to attacks that were never seen during training. Most learning-based intrusion detection systems (IDSs) assume a closed set of attack classes and cannot adapt without full retraining. We present OSI-AE-CNN-GRU, a framework that couples autoencoder latent features and a CNN–GRU classifier with a seven-signal open-set score and prototype-guided incremental learning. Unknown traffic is ranked for analyst review and, once verified, folded into the model. On CICIDS2017, holding out Bot, PortScan, FTP-Patator and SSH-Patator in turn, the framework reaches open-set AUROC of 0.875, 0.885, 0.813 and 0.910 (mean 0.871), with area-under-precision–recall lifts of 3.7–6.2 times over chance. We also report a new diagnostic finding. Minimum distance to the nearest class prototype is anti-correlated with novelty in this latent space (validation AUROC 0.06 in all four rounds). Correcting its sign raises mean AUROC from 0.810 to 0.871. We show which novelty signals can be calibrated from a proxy class and which cannot. Single-stage adaptation reaches new-class F1 of 0.967–0.991 with forgetting of 0.070–0.090; after four sequential additions the model retains 92% of the joint-retraining bound. Ranking quality degrades gracefully under Gaussian noise and inference costs 0.09–0.11 ms per flow. At realistic prevalence (0.06–0.27%) the absolute recall at deployable alert budgets is low, which we quantify and state as the main limitation.

## 背景與目的
智慧電網依賴通訊網路，使其暴露於訓練階段未見的攻擊。現有基於學習的入侵偵測系統（IDS）多假設封閉類別集合，無法在不完全重新訓練的情況下適應新攻擊。本文提出 OSI-AE-CNN-GRU 框架，結合自編碼器潛在特徵、CNN–GRU 分類器、七信號開放集評分與原型引導增量學習，使未知流量可被排序供分析師審核，驗證後納入模型。研究旨在解決開放集識別、持續適應與雜訊魯棒性的整合問題，並在 CICIDS2017 與 UNSW-NB15 上驗證，提供無洩漏評估協定與校準分析，誠實揭示實際部署時的召回率限制。

## 方法
問題設定：輸入為標準化後的 77 維網路流向量，輸出為已知攻擊類別機率與開放集新穎度分數。整體架構包含五階段：(i) 前處理與標準化，移除重複、非有限值與樣本數<50 的類別，分層抽樣 70/15/15 切分，僅用訓練集統計量標準化；(ii) 自編碼器潛在特徵學習：編碼器兩層全連結（96、64 寬度）含 BatchNorm 與 Dropout 0.10，解碼器鏡像結構，採去噪變體（訓練加入 σ=0.015 高斯雜訊），最小化 MSE 重建損失，訓練後凍結編碼器輸出 32 維潛在向量 z；(iii) CNN–GRU 分類器：兩層 1D 卷積（48、72 濾波器，核大小 3）含 BatchNorm 與最大池化，接 48 單元 GRU 建模潛在向量內部序列相依性，再經 64 寬度全連結、Dropout 0.25 與 Softmax 輸出類別機率，以類別加權交叉熵加標籤平滑 0.01 訓練；(iv) 七信號開放集評分：重建誤差、預測熵、最近原型距離、逆信心、邊界等七種新穎度信號，分別計算後融合為開放集分數，原型由訓練集各類別潛在向量均值得出；(v) 原型引導增量學習：開放集模組標記未知流量，經人工驗證後，利用原型與重播記憶體進行單階段或多階段適應，無需完整重訓。關鍵差異在於單一潛在空間同時服務分類、新穎度信號與原型/重播記憶體，並發現最近原型距離與新穎度呈負相關（驗證 AUROC 0.06），透過驗證集翻轉符號修正，使平均開放集 AUROC 從 0.810 提升至 0.871；另將新穎度信號歸類為隸屬、後驗、幾何三族，證明隸屬信號無法從代理類別校準。評估採無洩漏協定，含 Bootstrap 信賴區間、DeLong 檢定、單信號與融合消融、真實流行率下操作點分析、單/四階段增量學習、高斯雜訊魯棒性與跨資料集驗證。

## 結果
於 CICIDS2017 四輪留一類別實驗中，開放集 AUROC 分別為 Bot 0.875、PortScan 0.885、FTP-Patator 0.813、SSH-Patator 0.910（平均 0.871），AUPR 較隨機基線提升 3.7–6.2 倍。診斷發現：最近原型距離在該潛在空間與新穎度負相關（驗證 AUROC 0.06），修正符號後平均 AUROC 從 0.810 升至 0.871。增量學習方面，單階段適應新類別 F1 達 0.967–0.991，遺忘率 0.070–0.090；四階段循序新增後保持聯同訓練上界 92%。雜訊魯棒性測試顯示排序品質在高斯雜訊下優雅退化，推理延遲 0.09–0.11 ms/流。在真實流行率（0.06–0.27%）下，可部署警報預算內的絕對召回率偏低，作者將其列為主要限制。

## 限制與展望
主要限制在於真實低流行率下絕對召回率不足，可能影響實際部署效用。隸屬族新穎度信號無法從訓練內代理類別有效校準，巢狀留一類別校準僅部分緩解。雜訊魯棒性僅以高斯雜訊驗證，未涵蓋對抗性擾動或封包遺失等真實干擾。跨資料集驗證僅於 UNSW-NB15，泛化能力仍待更多異構數據確認。增量學習雖保持 92% 聯同訓練上界，但遺忘率仍存，長期持續適應穩定性未知。開放集檢測對未見攻擊類型的泛化性未充分探索。框架未解決聯邦學習隱私需求與可解釋性，屬互補未來工作。評估協定雖嚴謹，但僅針對四種留出攻擊類別，其他新型攻擊表現不確定。
