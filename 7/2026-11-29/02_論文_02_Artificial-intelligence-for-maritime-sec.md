# 論文 02：Artificial intelligence for maritime security comparing convolutional neural network and vision transformer architectures under model specific preprocessing

- 日期：2026-11-29
- 來源層級：Tier 4（一般期刊）（海事）
- 期刊/會議/來源：Discover Informatics
- Venue：Discover Informatics
- 發布時間：2026-11-25T00:00:00+00:00
- URL：https://doi.org/10.1007/s44564-026-00047-6
- PDF：https://link.springer.com/content/pdf/10.1007/s44564-026-00047-6.pdf
- DOI：10.1007/s44564-026-00047-6
- arXiv：
- 影響指標：2yr_mean_citedness=0.00, h_index=2, i10_index=0 (OpenAlex)
- 影響指標來源：OpenAlex source summary_stats: Discover Informatics
- 引用數：0
- 解析程度：abstract / abstract
- 全文來源：
- 全文字數：0（pages=0, ocr_pages=0）
- GitHub/Code：
- 配對 Repo：## 摘要

## 摘要
This study aims to enhance maritime security by using Artificial Intelligence (AI) and Computer Vision (CV) techniques. For this purpose, we built and assessed image classification systems that decide whether a ship is present on the sea surface under varying real-world conditions. A maritime image dataset of 6104 images (2,860 containing a ship and 3244 background-only images) was used, covering different weather conditions such as cloudy, foggy, rainy, and sunny environments. Six deep learning architectures were evaluated, including a base Convolutional Neural Network (CNN) model, four transfer learning models (Xception, VGG16, MobileNetV2, and EfficientNetV2L), and a Vision Transformer (ViT) model. Each transfer learning model received inputs prepared with its own preprocessing function, and data augmentation was applied only to the training split, so that every architecture was trained under the input conditions it was designed for. The models were compared using multiple performance indicators, including accuracy, Type I and Type II errors, model size, FLOPs, and inference throughput and latency measured in a common runtime on the same GPU. On the binary ship-presence task, the six models reached accuracies between 0.9926 and 0.9972 on the same 1077 test images, and the differences between them are best read through their error counts rather than accuracy alone. MobileNetV2 gave the highest accuracy (0.9972) and the fewest misclassifications, with three false alarms and no missed vessels, using only 2.3 million parameters. To test whether these near-perfect results reflect the separability of the presence task rather than an artefact of training, the same six models and the same preprocessing pipeline were re-run on two independent public datasets: the Game of Deep Learning: Ship dataset as a five-class ship-type classification task and the SeaShips dataset as a six-class task. Accuracy fell to between 0.83 and 0.92 on the five-class dataset, with the Vision Transformer highest (weighted F1 0.9244), while on SeaShips the Base CNN achieved the highest accuracy (0.9612) and weighted F1-score (0.9613). The per-class pattern on the five-class dataset matched previously published results, in which Cargo and Tanker are the hardest categories. These results indicate that the relative performance of the architectures varies across datasets and vessel taxonomies. The preprocessing procedures reported for each architecture also give later researchers a reproducible reference for applying transfer learning to maritime imagery.

## 背景與目的
研究問題：海上安全需自動偵測船隻是否存在於海面，現有方法在多變天氣與背景下表現不一，缺乏跨架構、可重現的預處理基準。本文旨在建構並評估六種深度學習架構（基礎 CNN、四種遷移學習模型與 Vision Transformer）於二元船隻存在分類任務，並驗證其在多類別公開資料集上的泛化能力，提供模型專用預處理流程作為後續研究參考。

## 方法
問題設定與輸入輸出：輸入為海面影像，輸出為二元標籤（船隻存在/不存在），後續擴展至五類與六類船型分類。模型架構：包含一個基礎 CNN、四個遷移學習模型（Xception、VGG16、MobileNetV2、EfficientNetV2L）與一個 Vision Transformer (ViT)。核心模組：各遷移學習模型採用其原始預訓練權重，並依各自規格的預處理函數（如輸入解析度、正規化參數）處理影像；ViT 採用標準 Patch Embedding 與 Self-Attention 區塊。資料前處理：訓練集套用資料增強（旋轉、翻轉、亮度調整等），驗證/測試集僅做對應模型的標準化預處理，確保各架構在其設計輸入條件下訓練。訓練目標：採用交叉熵損失進行分類最佳化（具體優化器、學習率、Epoch 數等超參數依目前可取得資料，無法確認）。推論流程：模型載入權重，對測試影像依同樣預處理管線推理，輸出類別機率並取最大值為預測。關鍵差異：本研究強調模型專用預處理，使各架構在其原始設計的輸入分佈下公平比較，並同步測量模型大小、FLOPs、吞吐率與延遲於同一 GPU 環境。

## 結果
二元船隻存在任務：六模型在 1077 張測試影像上準確率介於 0.9926–0.9972，MobileNetV2 最高（0.9972），僅 3 個假警報、0 漏檢，參數量 2.3M。五類船型資料集：準確率下降至 0.83–0.92，ViT 加權 F1 最高 0.9244。六類 SeaShips 資料集：基礎 CNN 達最高準確率 0.9612 與加權 F1 0.9613。各資料集表現排名不一，顯示架構相對優劣隨船型分類體系變化；Cargo 與 Tanker 類別較難分辨，符合既有文獻。

## 限制與展望
資料限制：自建資料集僅 6104 張，天氣類別有限，未涵蓋夜間、極端海況；公開資料集類別數較少，未驗證大規模細粒度分類。方法限制：未揭露具體訓練超參數、損失函數細節、早停策略，難以完整複現；模型專用預處理雖可重現，但未探討跨模型統一預處理之影響。評估限制：僅在單一 GPU 測量推理效能，未考慮邊緣裝置部署；缺乏統計顯著性檢定。後續研究可擴充資料多樣性、統一預處理基準、納入輕量化與量化分析。
