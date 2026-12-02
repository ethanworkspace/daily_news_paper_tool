# GitHub 專案 02：qingqing-zijin/LEAD-YOLO

- 日期：2026-11-25
- URL：https://github.com/qingqing-zijin/LEAD-YOLO
- 描述：LEAD-YOLO: A lightweight, efficient YOLOv5 adaptation for SAR ship detection, optimized for edge devices with FasterNet, RFCBAMConv, and C3_CA modules. Achieves high accuracy on SSDD, HRSID, and SAR-ship datasets with reduced complexity. Deployment-ready for platforms like Cambricon MLU220.
- Stars：26  |  Forks：3  |  Language：Python
- License：GPL-3.0
- Topics：
- 更新時間：2026-07-27T08:08:24+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://arxiv.org/abs/2303.03667
- 品質分數：9/10 [paper_paired, implementation_signals, stale_backfill]

## 在做什麼
LEAD-YOLO: A lightweight, efficient YOLOv5 adaptation for SAR ship detection, optimized for edge devices with FasterNet, RFCBAMConv, and C3_CA modules. Achieves high accuracy on SSDD, HRSID, and SAR-ship datasets with reduced complexity. Deployment-ready for platforms like Cambricon MLU220.
This project is based on YOLOv5 by Glenn Jocher and the Ultralytics team. The following modifications have been made to adapt the model for Synthetic Aperture Radar (SAR) ship detection, optimizing it for resource-constrained edge devices:
1. **FasterNet Backbone**:
- Replaced the original backbone with FasterNet to reduce model complexity while maintaining performance.
- For more details, refer to:
- Chen, J.; Kao, S.; He, H.; Zhuo, W.; Wen, S.; Lee, C.-H.; Chan, S.-H.G. 2023. *“Run, Don’t Walk: Chasing Higher FLOPS for Faster Neural Networks.”* arXiv preprint arXiv:2303.03667. Link (https://arxiv.org/abs/2303.03667).
2. **RFCBAMConv Module**:
- Integrated a Receptive Field-aware Channel and Spatial Attention (RFCBAM) module to enhance feature representation, improving the model's ability to detect ships in SAR imagery.
- For more details, refer to:
- Zhang, X.; Liu, C.; Yang, D.; Song,

主要語言：Python；Stars：26；License：GPL-3.0

## 技術
[code block omitted]

## 架構
2. **RFCBAMConv Module**:
- Integrated a Receptive Field-aware Channel and Spatial Attention (RFCBAM) module to enhance feature representation, improving the model's ability to detect ships in SAR imagery.
3. **C3 CA Module**:
- Incorporated the Coordinate Attention (CA) mechanism into the C3 module to better encode spatial features relevant to SAR ship detection.
- Hou, Q.; Zhou, D.; Feng, J. 2021. *“Coordinate Attention for Efficient Mobile Network Design.”* arXiv preprint arXiv:2103.02907. Link (https://doi.org/10.48550/arXiv.2103.02907).
Ensure your system meets the following requirements:

相關論文/文件：https://arxiv.org/abs/2303.03667
https://arxiv.org/abs/2304.03198
https://arxiv.org/abs/2103.02907
https://doi.org/10.48550/arxiv.2103.02907
https://doi.org/10.3390/rs13183690

## README 摘錄（節選）
```text
# LEAD-YOLO
------ 
## Introduction
This project is based on YOLOv5 by Glenn Jocher and the Ultralytics team. The following modifications have been made to adapt the model for Synthetic Aperture Radar (SAR) ship detection, optimizing it for resource-constrained edge devices:
1. **FasterNet Backbone**:
- Replaced the original backbone with FasterNet to reduce model complexity while maintaining performance.
- For more details, refer to:
- Chen, J.; Kao, S.; He, H.; Zhuo, W.; Wen, S.; Lee, C.-H.; Chan, S.-H.G. 2023. *“Run, Don’t Walk: Chasing Higher FLOPS for Faster Neural Networks.”* arXiv preprint arXiv:2303.03667. Link (https://arxiv.org/abs/2303.03667).
2. **RFCBAMConv Module**:
- Integrated a Receptive Field-aware Channel and Spatial Attention (RFCBAM) module to enhance feature representation, improving the model's ability to detect ships in SAR imagery.
- For more details, refer to:
- Zhang, X.; Liu, C.; Yang, D.; Song, T.; Ye, Y.; Li, K.; Song, Y. 2023. *“RFAConv: Innovating Spatial Attention and Standard Convolutional Operation.”* arXiv preprint arXiv:2304.03198. Link (http://arxiv.org/abs/2304.03198).
3. **C3 CA Module**:
- Incorporated the Coordinate Attention (CA) mechanism into the C3 module to better encode spatial features relevant to SAR ship detection.
- For more details, refer to:
- Hou, Q.; Zhou, D.; Feng, J. 2021. *“Coordinate Attention for Efficient Mobile Network Design.”* arXiv preprint arXiv:2103.02907. Link (https://doi.org/10.48550/arXiv.2103.02907).
These enhancements aim to strike a balance between detection accuracy and computational efficiency, making the model suitable for edge device deployment.
For more details, please see the original project at Ultralytics YOLOv5 repository (https://github.com/ultralytics/yolov5).
## Datasets
LEAD-YOLO has been evaluated on three publicly available datasets:
1. **SSDD**: Synthetic Aperture Radar Ship Detection Dataset
- **Description**: Provides SAR images of ships for detection tasks, collected from Sentinel-1, TerraSAR, and RadarSat-2.
- **Source**: Zhang, T. et al., "SAR Ship Detection Dataset (SSDD): Official Release and Comprehensive Data Analysis," Remote Sensing, vol. 13, no. 18, p. 3690, September 2021.
DOI: 10.3390/rs13183690 (https://doi.org/10.3390/rs13183690)
- **GitHub**: https://github.com/TianwenZhang0825/Official-SSDD (https://github.com/TianwenZhang0825/Official-SSDD)
2. **HRSID**: High-Resolution SAR Images Dataset
- **Description**: Focuses on high-resolution SAR images for ship detection and segmentation.
- **Source**: Wei, S. et al., "HRSID: A High-Resolution SAR Images Dataset for Ship Detection and Instance Segmentation," IEEE Access, vol. 8, pp. 120234-120254, 2020.
DOI: 10.1109/ACCESS.2020.3005861 (https://doi.org/10.1109/ACCESS.2020.3005861)
- **GitHub**: https://github.com/chaozhong2010/HRSID (https://github.com/chaozhong2010/HRSID)
3. **SAR-ship**: Annotated SAR Ship Imagery
- **Description**: Includes a large number of annotated SAR images for ship detection under complex backgrounds.
- **Source**: Wang, Y. et al., "A SAR Dataset of Ship Detection for Deep Learning under Complex Backgrounds," Remote Sensing, vol. 11, no. 765, 2019.
DOI: 10.3390/rs11070765 (https://doi.org/10.3390/rs11070765)
- **GitHub**: https://github.com/CAESAR-Radi/SAR-Ship-Dataset (https://github.com/CAESAR-Radi/SAR-Ship-Dataset)
------ 
## Quick Start Guide
### 1. Install Dependencies
Ensure your system meets the following requirements:
- Python >= 3.8
- PyTorch >= 1.10
- CUDA >= 11.3 (for GPU support)
### 2. Clone the Repository
[code block omitted]
### 3. Train the Model
[code block omitted]
### 4. Evaluate the Model
[code block omitted]
### 5. Inference
Run inference on a single image or batch:
[code block omitted]
The results for training, evaluation, and inference will be saved in the `runs/` directory under the project folder. Specifically, training outputs (e.g., logs, weights, and plots) are stored in `runs/train/`, evaluation metrics and related files i
```
