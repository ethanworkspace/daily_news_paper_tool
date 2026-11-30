# GitHub 專案 03：LeiBAI/AGCRN

- 日期：2026-11-30
- URL：https://github.com/LeiBAI/AGCRN
- 描述：Adaptive Graph Convolutional Recurrent Network
- Stars：445  |  Forks：97  |  Language：Python
- License：MIT
- Topics：
- 更新時間：2026-11-12T01:54:11+00:00
- 論文層級：Tier 1（頂級期刊）
- 配對論文：https://doi.org/10.1038/s41467-026-79078-4
- 品質分數：7/10 [paper_paired]

## 在做什麼
該專案實作 Adaptive Graph Convolutional Recurrent Network (AGCRN)，用於交通流量的時空預測。目標使用者為研究交通預測的學術研究者與需將模型套用於自有感測器資料的工程師。核心問題在於捕捉道路網路中節點間的動態空間依賴與時間序列的長短期依賴，以提升短期交通流量預測的準確度。

## 技術
專案以 Python 3.6.5 為基礎，深度學習框架採用 PyTorch 1.1.0，輔助 Numpy 1.16.3 進行數值運算。模型核心包含自適應圖卷積 (AVWGCN) 與門控循環單元 (GRU-like) 的結合，透過 lib 中的資料載入、前處理、正規化與評估指標 (MAE、RMSE、MAPE) 實作。訓練與推論透過 argparse 與 configparser 進行參數配置，可直接在 model 資料夾中執行腳本以複製 PEMSD4 與 PEMSD8 的實驗結果。

## 架構
專案結構分為三個主要資料夾：data 放置 PEMSD4/PEMSD8 原始資料；lib 包含 load_dataset、資料前處理、正規化與評估指標等自定義模組；model 放置 AGCRN 的實作。資料流程為：先經 lib.load_dataset 讀取並切分訓練/驗證/測試集，進行標準化正規化；接著將時間序列輸送至 model 中的 AVWGCN 層，該層會學習一個自適應鄰接矩陣以進行圖卷積；卷積結果再經過類似 GRU 的時間遷移門控單元處理捕捉時間依賴；最後經過全連接層產出未來時間步的流量預測。訓練迴圈在 model 資料夾的腳本中實現，梯度裁剪可用於穩定訓練。若使用自有資料，需修改 lib.load_dataset 以適應新資料格式，並依據梯度範圍調整學習率。

## README 摘錄（節選）
```text
# Adaptive Graph Convolutional Recurrent Network for Traffic Forecasting
This folder concludes the code and data of our AGCRN model: Adaptive Graph Convolutional Recurrent Network for Traffic Forecasting (https://arxiv.org/pdf/2007.02842.pdf), which has been accepted to NeurIPS 2020.
## Structure:
* data: including PEMSD4 and PEMSD8 dataset used in our experiments, which are released by and available at ASTGCN (https://github.com/Davidham3/ASTGCN/tree/master/data).
* lib: contains self-defined modules for our work, such as data loading, data pre-process, normalization, and evaluate metrics.
* model: implementation of our AGCRN model
## Requirements
Python 3.6.5, Pytorch 1.1.0, Numpy 1.16.3, argparse and configparser
To replicate the results in PEMSD4 and PEMSD8 datasets, you can run the the codes in the "model" folder directly. If you want to use the model for your own datasets, please load your dataset by revising "load_dataset" in the "lib" folder and remember tuning the learning rate (gradient norm can be used to facilitate the training).
Please cite our work if you find useful.
```
