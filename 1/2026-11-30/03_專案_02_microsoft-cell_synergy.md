# GitHub 專案 02：microsoft/cell_synergy

- 日期：2026-11-30
- URL：https://github.com/microsoft/cell_synergy
- 描述：The repository has code to study synergistic information in multimodal cell foundation models
- Stars：6  |  Forks：3  |  Language：Python
- License：MIT
- Topics：
- 更新時間：2026-11-24T10:17:39+00:00
- 論文層級：Tier 1（頂級期刊）
- 配對論文：https://doi.org/10.1038/s42256-026-01328-3
- 品質分數：9/10 [paper_paired, implementation_signals]

## 在做什麼
本專案研究多模態細胞基礎模型中的協同資訊，提出 Synergistic Information Score (SIS) 來量化跨模態非線性互動超過簡單冗餘的部分。透過凍結的 UNI2 影像編碼器與 Nicheformer 基因表達編碼器，僅訓練對齊介面，評估十種對齊方法（光譜與非光譜）在三個空間轉錄組資料集上的表現，旨在幫助計算生物學家與機器學習研究者判斷何時多模態融合能帶來任務相關的新資訊。

## 技術
專案以 Python 3.10 為基礎，建議使用具 CUDA 的 GPU 與 SLURM 工作管理器，透過 conda 建立環境。使用的預訓練編碼器包括 HuggingFace 的 MahmoodLab/UNI2-h（影像）與 theislab/nicheformer（基因表達）。對齊方法實作於 src/cell_synergy/models/，涵蓋光譜類 CCA、DCCA 與非光譜類 CoMM、SimCLR、BYOL、SimSiam、Barlow Twins、VICReg、DIM 與 Concat 基線。SIS 由 sis.py 計算，透過下游任務的 F1 Macro 或 R² 近似互資訊。資料處理腳本位於 scripts/data_processing/，範例程式在 examples/ 目錄中示範 SIS 計算、微調、對齊訓練與下游評估。

## 架構
資料流程始於三個空間轉錄組資料集（肺、乳腺、胸腺），經過 scripts/data_processing/ 的預處理後，分別送入凍結的 UNI2 與 Nicheformer 編碼器，得到影像表示 Z₁ 與基因表達表示 Z₂。接著，選擇的對齊模型（例如 CoMM）僅訓練介面，產生多模態表示 Z₃。SIS 模組 sis.py 計算 Z₁、Z₂、Z₃ 之間的協同資訊分數，其中互資訊 I(Y;Z) 透過下游任務的 F1 或 R² 近似。評估腳本（example_evaluate_f1_r2.py、example_spatial_neighbors.py 等）依據分類或回歸任務產生效能指標，進而反饋給 SIS 計算。所有模型與實驗設定皆透過 configs/ 中的 YAML 檔案指定，執行透過 examples/ 中的腳本或 SLURM 批次作業啟動。

## README 摘錄（節選）
```text
# Cell Synergy: Multimodal Self-Supervised Learning for Biological Data
(LICENSE)
(https://www.python.org/downloads/)
(https://www.biorxiv.org/content/10.64898/2026.02.23.707420v3)
(https://doi.org/10.5281/zenodo.22731602)
This repository contains the code and data processing pipelines for **"Beyond alignment: synergistic integration is required for multimodal cell foundation models"**.
## Overview
This work investigates how multimodal self-supervised learning (SSL) methods align gene expression (GEX) and histopathology image (IMG) representations in spatial transcriptomics data. We use frozen pretrained encoders (UNI2 for images, Nicheformer for gene expression) and train only the alignment interface. We introduce the **Synergistic Information Score (SIS)** to quantify how well alignment methods capture nonlinear interactions between modalities, beyond simple redundancy.
### Key Contributions
1. **Theoretical Framework**: Extends spectral theory to cross-covariance matrices, revealing a "spectral ceiling" that limits linear alignment methods
2. **SIS Metric**: Novel metric to measure synergistic information capture, distinguishing methods that extract nonlinear interactions from those that only capture redundancy
3. **Comprehensive Benchmarking**: Evaluation of 10 alignment methods (spectral: CCA, DCCA; non-spectral: CoMM, SimCLR, BYOL, SimSiam, Barlow Twins, VICReg, DIM, Concat) across three datasets (lung, breast, thymus)
4. **Data Scaling Analysis**: Systematic study of how data scale affects multimodal alignment performance
5. **Spatial Evaluation**: Task-specific evaluation ranging from local redundancy (cell type classification) to long-range spatial organization (neighborhood prediction)
## Paper Abstract
> The vision of a "virtual cell"---a computational model that simulates biological function across modalities and scales---has become a defining goal in computational biology. While powerful unimodal foundation models exist, the lack of large-scale paired data prohibits the joint training of multimodal approaches. This scarcity favors compositional foundation models (CFMs): architectures that fuse frozen unimodal experts via a learned interface. However, it remains unclear when this multimodal fusion adds task-relevant information beyond the strongest unimodal representation and when it merely aggregates redundant signal. Here, we introduce the Synergistic Information Score (SIS), a metric grounded in partial information decomposition (PID), that quantifies the information gain achievable only through cross-modal interactions. Extending theoretical results from self-supervised learning, we show that standard alignment-based fusion objectives on frozen encoders inherently collapse to detecting linear redundancies, limiting their ability to capture nonlinear synergistic states. This distinction is directly relevant for tasks aiming to link tissue morphology and gene expression. Benchmarking ten fusion methods on spatial transcriptomics datasets, we use SIS to demonstrate that tasks dominated by linear redundancies are sufficiently served by unimodal baselines, whereas complex niche definitions benefit from synergy-aware integration objectives that enable cross-modal interactions beyond linear alignment. Finally, we perform a scaling analysis which highlights that fine-tuning a dominant unimodal expert is the most sample-efficient path for standard tasks, suggesting that the benefits of multimodal frameworks only emerge when tasks depend on information distributed across modalities. Together, these results establish that building towards a virtual cell will require a fundamental shift from alignment objectives that emphasize shared structure to synergy-maximizing integration that preserves and exploits complementary cross-modal signal.
## Repository Structure
[code block omitted]
## Installation
### Prerequisites
- Python 3.10
- CUDA-capable GPU (recommended)
- SLURM workload manager (for running batch jobs)
### Setup
[c
```
