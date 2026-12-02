# GitHub 專案 05：flyingshan/Learning-Polar-Encodings-For-Arbitrary-Oriented-Ship-Detection-In-SAR-Images

- 日期：2026-12-01
- URL：https://github.com/flyingshan/Learning-Polar-Encodings-For-Arbitrary-Oriented-Ship-Detection-In-SAR-Images
- 描述：Code for paper "Learning-Polar-Encodings-For-Arbitrary-Oriented-Ship-Detection-In-SAR-Images"
- Stars：31  |  Forks：7  |  Language：Python
- License：MIT
- Topics：
- 更新時間：2026-03-10T01:48:06+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：7/10 [implementation_signals, stale_backfill]

## 在做什麼
Code for paper "Learning-Polar-Encodings-For-Arbitrary-Oriented-Ship-Detection-In-SAR-Images"
Common horizontal bounding box (HBB)-based methods are not capable of accurately locating slender ship targets with arbitrary orientations in synthetic aperture radar (SAR) images. Therefore, in recent years, methods based on oriented bounding box (OBB) have gradually received attention from researchers. However, most of the recently proposed deep learning-based methods for OBB detection encounter the boundary discontinuity problem in angle or key point regression. In order to alleviate this problem, researchers propose to introduce some manually set parameters or extra network branches for distinguishing the boundary cases, which make training more difficult and lead to performance degradation. In this paper, in order to solve the boundary discontinuity problem in OBB regression, we propose to detect SAR ships by learning polar encodings. The encoding scheme uses a group of vectors poin

主要語言：Python；Stars：31；License：MIT

## 技術
[code block omitted]

## 架構
README 主要結構：Polar-Encodings → Introduction → Dependencies → How to start → DOTA-devkit → Place data → Train the model → Evaluate the model → Draw results → RSSDD Annotation → Reference

## README 摘錄（節選）
```text
# Polar-Encodings
Learning Polar Encodings for Arbitrary-Oriented Ship Detection in SAR Images
Paper Link (https://ieeexplore.ieee.org/document/9385869)
# Introduction
Common horizontal bounding box (HBB)-based methods are not capable of accurately locating slender ship targets with arbitrary orientations in synthetic aperture radar (SAR) images. Therefore, in recent years, methods based on oriented bounding box (OBB) have gradually received attention from researchers. However, most of the recently proposed deep learning-based methods for OBB detection encounter the boundary discontinuity problem in angle or key point regression. In order to alleviate this problem, researchers propose to introduce some manually set parameters or extra network branches for distinguishing the boundary cases, which make training more difficult and lead to performance degradation. In this paper, in order to solve the boundary discontinuity problem in OBB regression, we propose to detect SAR ships by learning polar encodings. The encoding scheme uses a group of vectors pointing from the center of the ship target to the boundary points to represent an OBB. The boundary discontinuity problem is avoided by training and inference directly according to the polar encodings. In addition, we propose an Intersect over Union (IOU) -weighted regression loss, which further guides the training of polar encodings through the IOU metric and improves the detection performance. Experiments on the Rotating SAR Ship Detection Dataset (RSSDD) show that the proposed method can achieve better detection performance over other comparison algorithms and other OBB encoding schemes, demonstrating the effectiveness of our method.
# Dependencies
Ubuntu 18.04, Python 3.6.10, PyTorch 1.6.0, OpenCV-Python 4.3.0.36
# How to start
## DOTA-devkit
Download and install the DOTA development kit DOTA_devkit (https://github.com/CAPTAIN-WHU/DOTA_devkit) and put it under datasets folder. Please uncomment the nn.BatchNorm2d(head_conv) in ctrbox_net.py to avoid NAN loss when training with a smaller batch size. Note that the current version of ctrbox_net.py matches the uploaded weights.
## Place data
The ssdd dataset can be placed and organized as:
[code block omitted]
## Train the model
[code block omitted]
## Evaluate the model
You may adjust the conf_thresh to get a better mAP
[code block omitted]
## Draw results
[code block omitted]
## RSSDD Annotation
Link：BaiDuYun Disk (https://pan.baidu.com/s/18sCZ7-0hOzbc2N9aul9uBg )
Code：45r4
# Reference
1. CenterNet (https://github.com/xingyizhou/CenterNet)
2. BBAVectors (https://github.com/yijingru/BBAVectors-Oriented-Object-Detection)
3. R-CenterNet (https://github.com/ZeroE04/R-CenterNet)
4. MBB (https://bitbucket.org/william_rusnack/minimumboundingbox/src/master/)
```
