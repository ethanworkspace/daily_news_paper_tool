# GitHub 專案 01：prov-gigapath/prov-gigapath

- 日期：2026-11-27
- URL：https://github.com/prov-gigapath/prov-gigapath
- 描述：Prov-GigaPath: A whole-slide foundation model for digital pathology from real-world data
- Stars：0  |  Forks：114  |  Language：Python
- License：Apache-2.0
- Topics：- 更新時間：2026-11-25T16:38:42+00:00
- 更新時間：2026-11-25T16:38:42+00:00
- 論文層級：未對應論文
- 配對論文：https://doi.org/10.1038/s43018-026-01252-w
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
Prov-GigaPath 是一個基於真實世界數據的全切片基礎模型，專門用於數位病理圖像的表示學習。其目標使用者包括病理學研究者、AI 研究員以及需要進行切片層級特徵提取與下游任務（如癌症分級、組織分類）的開發者。透過預訓練的瓦片編碼器與切片編碼器，提供可直接用於特徵提取或微調的通用表示，解決病理圖像資料規模大、標註稀疏且缺乏通用特徵提取器的問題。

## 技術
專案主要使用 Python 實作，依賴 HuggingFace Hub 取得預訓練權重。瓦片編碼器採用 DINOv2‑small (ViT‑S/16) 產出 384 維特徵；切片編碼器則基於 LongNet，具 12 層、隱藏維度 384，接受瓦片特徵及其座標作為序列輸入。程式碼利用 PyTorch、timm (≥1.0.3) 以及 CUDA 工具鏈進行推論與微調，並提供 GigaPath‑Flash 等輕量變體以減少記憶體與計算需求。

## 架構
模型架構分為兩段：首先，將整張 WSI 切割成 N 個重疊或非重疊的圖塊，並記錄每個圖塊的左上角座標；其次，使用預訓練的瓦片編碼器（DINOv2‑small）對每個圖塊產出 384 維特徵向量；最後，將所有瓦片特徵及其座標組成序列，輸入切片編碼器（LongNet）進行自注意力運算，輸出切片層級的表示向量。此流程支援瓦片級與切片級兩種推論模式，微調時可直接對提取的特徵進行線性探針或在切片級資料上進行端到端微調。若 README 未提供更細部的資料流程圖，以上說明乃基於文中所述的瓦片‑切片編碼器結構與推論步驟所做的合理推斷。

## README 摘錄（節選）
```text
# Prov-GigaPath
```
