# GitHub 專案 05：gy65896/DeepSORVF

- 日期：2026-11-29
- URL：https://github.com/gy65896/DeepSORVF
- 描述：[TITS 2023] Method-Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways
- Stars：65  |  Forks：13  |  Language：Jupyter Notebook
- License：CC0-1.0
- Topics：ais, data-fusion, detection, multi-model, pytorch, tracking, video
- 更新時間：2026-11-23T08:43:19+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：7/10 [implementation_signals]

## 在做什麼
DeepSORVF 是一種基於深度學習的簡易線上即時船舶資料融合方法，目標是將 AIS 與影像偵測得到的船舶軌跡進行非同步匹配，進而融合兩種來源的資訊，以提升內陸水域船舶交通監控的準確度與穩定性。適用於從事海上監測、船舶追蹤與資料融合研究的學者、工程師與開發人員，主要解決 AIS 與視訊資料時間不對稱、遮蔽導致的追蹤失效問題。

## 技術
專案使用 Python 3.7 實作，依賴 easydict、geopy、pyproj、fastdtw、pandas、numpy 等套件；深度學習框架採用 PyTorch 1.13.1 與 CUDA 11.7 進行模型訓練與推論。視訊端採用 YOLOX 進行船舶偵測，並以 DeepSORT 進行多目標追蹤以取得影像基礎軌跡；AIS 端則經過時間同步與軌跡提取得到 AIS 基礎軌跡。核心融合步驟為一個深度學習驅動的非同步軌跡匹配網路（DeepSORVF），此外結合先驅知識的抗遮蔽方法來提升遮蔽環境下的追蹤穩健性。

## 架構
系統主要分為四個模組：(1) AIS 軌跡提取模組，讀取 AIS 日誌並產生時間序列的船舶位置；(2) 視訊偵測與追蹤模組，使用 YOLOX 對每幀進行船舶偵測，再由 DeepSORT 連結同一船舶跨幀偵測結果，得到視訊軌跡；(3) 特徵與匹配模組，分別從 AIS 與視訊軌跡中提取移動特徵（速度、方向等），輸入至深度學習非同步軌跡匹配網路，進行跨模態軌跡對應與資訊融合；(4) 抗遮蔽後處理模組，利用先驅知識（如船舶運動一致性、地理約束）對被遮蔽的目標進行軌跡補正與追蹤恢復。資料流程為：輸入影像序列與 AIS 日誌 → 視訊偵測→追蹤 → 視訊軌跡；AIS 日誌 → 軌跡提取 → AIS 軌跡；兩條軌跡進入匹配網路 → 融合軌跡 → 抗遮蔽修正 → 最終輸出船舶軌跡與狀態。

## README 摘錄（節選）
```text
# [TITS 2023] DeepSORVF: Deep Learning-based Simple Online and Real-Time Vessel Data Fusion Method
(https://ieeexplore.ieee.org/abstract/document/10159572)
(https://gy65896.github.io/projects/TITS2023_DeepSORVF/index.html)
(https://github.com/gy65896/FVessel)
(README_zh-CN.md)
(https://www.python.org/)
(https://pytorch.org/)
--- 
>** Asynchronous Trajectory Matching-Based Multimodal Maritime Data Fusion for Vessel Traffic Surveillance in Inland Waterways**
> Yu Guo (https://scholar.google.com/citations?user=klYz-acAAAAJ&hl=zh-CN), Ryan Wen Liu (http://mipc.whut.edu.cn/index.html) * , Jingxiang Qu (https://scholar.google.com/citations?user=9zK-zGoAAAAJ&hl=zh-CN), Yuxu Lu (https://scholar.google.com/citations?user=XXge2_0AAAAJ&hl=zh-CN), Fenghua Zhu * , Yisheng Lv
> (* Corresponding Author)
> IEEE Transactions on Intelligent Transportation Systems
> **Introduction:** *In this work, we first extract the AIS- and video-based vessel trajectories, and then propose a deep learning-enabled asynchronous trajectory matching method (named DeepSORVF) to fuse the AIS-based vessel information with the corresponding visual targets. In addition, by combining the AIS- and video-based movement features, we also present a prior knowledge-driven anti-occlusion method to yield accurate and robust vessel tracking results under occlusion conditions.*
## Flowchart
The architecture of the proposed deep learning-based simple online and real-time vessel data fusion method.
The flowchart of anti-occlusion tracking method for video-based vessel trajectory extraction.
## Environment
* Python3.7
* easydict 1.11
* geopy 2.4.1
* pyproj 3.2.1
* fastdtw 0.3.4
* pytorch 1.13.1
* cuda 11.7
* pandas 1.3.5
* numpy 1.21.6
## Running
* Save ckpt.t7 (https://drive.google.com/file/d/1QdIP5TEDALJnnpqwjXwvL1J_GoseTK9D/view?usp=share_link) to `DeepSORVF/deep_sort/deep_sort/deep/checkpoint/` folder.
* Save YOLOX-final.pth (https://drive.google.com/file/d/1mhah7ZzP8oAUuSMR96Or9UvqkXe-AMuS/view?usp=share_link) to `DeepSORVF/detection_yolox/model_data/` folder.
* Set data dir by `parser.add_argument("--data_path", type=str, default = './clip-01/', help='data path')`.
* Run `main.py`.
#### `draw_org.py` is used to simultaneously visualize the ais-based trajectory (blue line), target detection box (red box), and fusion results (black text). It can be enabled by modifying `import draw` in `main.py` to `import draw_org`.
#### Test Data: clip-01 (https://drive.google.com/file/d/1Bns1jAW1ImL-FeCQBvIUcrO0hjYLIB5K/view?usp=share_link)
## FVessel: Benchmark Dataset for Vessel Detection, Tracking, and Data Fusion
The FVessel (https://github.com/gy65896/FVessel) benchmark dataset is used to evaluate the reliability of AIS and video data fusion algorithms, which mainly contains 26 videos and the corresponding AIS data captured by the HIKVISION DS-2DC4423IW-D dome camera and Saiyang AIS9000-08 Class-B AIS receiver on the Wuhan Segment of the Yangtze River. To protect privacy, the MMSI for each vessel has been replaced with a random number in our dataset. As shown in Figure 1, these videos were captured under many locations (e.g., bridge region and riverside) and various weather conditions (e.g., sunny, cloudy, and low-light).
Some samples of the FVessel dataset, which contains massive images and videos captured on the bridge region and riverside under sunny, cloudy, and low-light conditions.
## Performance on FVessel_V1.0 (https://github.com/gy65896/FVessel)
|Name|MOFA (%)|IDP (%)|IDR (%)|IDF (%)
| :-: | :-: | :-: | :-: | :-: |
video-01 (https://github.com/gy65896/DeepSORVF/assets/48637474/a3d4a688-e97b-4fdf-b0be-ecc536e41134)|79.94|89.35|90.76|90.05
video-02 (https://github.com/gy65896/DeepSORVF/assets/48637474/d52b4388-aa8f-4293-9898-2a7913d600df)|73.19|83.27|91.60|87.23
video-03 (https://github.com/gy65896/DeepSORVF/assets/48637474/182ae077-dc8f-4773-bb04-499aa0eee90e)|96.45|99.23|97.20|98.20
video-04 (https://github.com/gy65896/DeepSORVF/assets/48637474/1509e058-fa36-4cfd-8cd5-c00d12a
```
