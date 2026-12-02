# GitHub 專案 04：jasonmanesis/Ship-Detection-on-Remote-Sensing-Synthetic-Aperture-Radar-Data

- 日期：2026-12-02
- URL：https://github.com/jasonmanesis/Ship-Detection-on-Remote-Sensing-Synthetic-Aperture-Radar-Data
- 描述：Maritime vessel detection from remote sensing SAR data, based on the architectures of the Faster-RCNN and YOLOv5 networks.
- Stars：149  |  Forks：16  |  Language：Jupyter Notebook
- License：MIT
- Topics：computer-vision, deep-learning, detectron2, faster-rcnn, hrsid, rotated-bounding-boxes, satellite-data, ship-detection, synthetic-aperture-radar, yolov5
- 更新時間：2026-11-28T13:05:20+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：6/10 

## 在做什麼
本專案利用深度學習的 Faster‑RCNN 與 YOLOv5 架構，針對合成孔徑雷達（SAR）衛星影像進行船舶偵測。目標使用者為遙感研究人員、海上監控單位與資料科學家，核心問題在於克服 SAR 影像的斑點噪聲、船體方向變化與背景雜訊，以提高偵測精度與定位可靠性。

## 技術
專案以 Jupyter Notebook 為開發環境，使用 Python 實作，深度學習框架為 PyTorch 1.7.1+cu110 與 torchvision 0.8.2+cu110。Faster‑RCNN 基於 Detectron2 0.5，採用 ResNet backbone 與 Feature Pyramid Network（FPN）構建 P2‑P6 特徵層，並使用 Region Proposal Network 與 Fast‑RCNN head 進行物件提議與分類回歸。YOLOv5 則採用其官方實作，採用 C3 模組與 SPPF 進行特徵提取，經 PANet 融合多尺度特徵後輸出偵測頭。資料處理方面使用 OpenCV 4.1.2 讀取灰階 JPEG 影像，並以 Weights & Biases（wandb）記錄實驗。

## 架構
資料流程始於 HRSID 資料集的 800×800 單通道 SAR 影像（.jpeg），經讀取與正規化後送入兩種偵測模型。在 Faster‑RCNN 路徑中，影像先進入 ResNet‑FPN backbone 產生多尺度特徵圖 P2‑P6，隨後被 Region Proposal Network (RPN) 產生物件提議框，經 NMS 與信心度篩選後保留 k 個 ROI，最後由 ROI (Box) Head 從特徵圖中裁取對應區域、進行池化、全連接層分類與邊界框回歸（可選一般或旋轉邊界框）。在 YOLOv5 路徑中，影像經由 backbone（C3 + SPPF）提取特徵，進入 PANet 生成 P3‑P5 三尺度特徵圖，每個空間位置附帶三個錨點，經頭部網路進行分類與回歸，最後經信心度閾值與 NMS 產出最終的 bounding box（class_id, x1, y1, x2, y2, confidence_score）。兩種模型皆在 HRSID 上以 COCO 格式的 .json 標註進行訓練與評估，推論時直接輸出船舶的位置與類別。若需更細部的訓練循環或超參數設定，則需參考原始程式碼，此處僅根據 README 可見的架構描述進行說明。

## README 摘錄（節選）
```text
# Ship Detection on Remote Sensing Synthetic Aperture Radar Data.
The present project was conducted as part of my diploma thesis which focuses on the investigation of methods for the effective detection of ships in synthetic aperture radar satellite imagery utilizing deep learning techniques. These methods use the Faster-RCNN and YOLOv5 network architectures to create three different detectors. More specifically, the first two models created are based on the Faster-RCNN network architecture and utilize a set of normal and rotated bounding boxes for the detection process. The one-stage detection network is based on the architecture of the YOLOv5 model and uses regular bounding boxes to delimit the estimated targets. The produced models are trained and evaluated on the HRSID dataset. The greatest accuracy is found in models that use regular bounding boxes to derive estimates. While, the model with rotated bounding boxes, shows the largest localization errors and is characterized by an increased number of false negative detections.
## HRSID Properties.
* The High-Resolution SAR Images Dataset contains 116 co-polarized and 20 cross-polarized SAR imageries.
* The original imageries for constructing HRSID are 99 Sentinel-1B imageries, 36 TerraSAR-X and 1 TanDEM-X images.
* The above 136 panoramic SAR imageries cropped to 5604 high-resolution SAR images.
* These 5604 images have dimensions of 800 × 800 pixels, resolution of 96 dpi, and there are in .jpeg format.
* The colour depth of the images is 8 bits (one channel).
* The extracted 5604 high-resolution SAR images contain 16951 ship instances.
* The spatial resolutions of SAR images are 0.5, 1 and 3 meters per pixel.
* The annotations of each instance are the corresponding bounding box and the ship’s outline.
* The annotations of each SAR image constitute a .json file in MS COCO dataset format.
* Paper Link: https://ieeexplore.ieee.org/abstract/document/9127939
* Dataset Link: https://github.com/chaozhong2010/HRSID
## Proposed architectures of Faster-RCNN.
Faster-RCNN is a two stage detection architecture and contains 3 different submodules: a) Backbone Network, b) Region Proposal Network and c) Fast-RCNN. At the proposed model, Feature Pyramid Network with ResNet backbone was used for the creation of **P2-P6** spatial levels. Region Proposal Network receives serially the **P2-P6** feature maps and for every **Pi** level creates a hidden representation, which is shared between the regression and classification layers, and produces two output tensors with predicted objectness logits and anchor deltas for every anchor in the **Pi**. Next, predicted anchor deltas are applied to the corresponding anchors and the above boxes are sorted by the predicted objectness scores at each **Pi** level. Then, after the application of a confidence threshold and the NMS algorithm, RPN retains a subset of the anchor boxes from which **k** ROIs were extracted. Finally, ROI (Box) Head takes the outputs from the FPN and RPN networks, which are the multiscale feature maps and the ROIs respectively, and uses the latter to crop the regions of interest from the feature maps. The cropped regions are then pooled (transformed into the same dimensions) and fed as flattened feature vectors into a pair of fully connected layers that extract the class probabilities and the corresponding coordinates for a predefined number of boxes.
* Image source: https://medium.com/@hirotoschwert/digging-into-detectron-2-part-4-3d1436f91266*
## Proposed architecture of YOLOv5.
YOLOv5 is a one shot detector which contains 2 different networks: a) Feature Extraction Network (Backbone Network) and b) PANet. Backbone network is used for feature extraction and It uses the main modules of **C3** (VGP+FLOPS↓) and **SPPF** (multiscale feature fusion). The PANet network creates a set of feature maps in 3 different spatial scales (**P3-P5**) which have 3 different anchors at every spatial location. The above tensors (**P3-P5**) are then fed
```
