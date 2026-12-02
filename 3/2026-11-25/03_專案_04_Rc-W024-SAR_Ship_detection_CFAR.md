# GitHub 專案 04：Rc-W024/SAR_Ship_detection_CFAR

- 日期：2026-11-25
- URL：https://github.com/Rc-W024/SAR_Ship_detection_CFAR
- 描述：🔥🔥 🛰️ Official repository of thesis/paper on improved two-parameter CFAR algorithm based on Rayleigh distribution and Mathematical Morphology for SAR ship detection. 🔥🔥
- Stars：118  |  Forks：12  |  Language：MATLAB
- License：MIT
- Topics：cfar, image-processing, ship-detection, signal-processing, target-detection
- 更新時間：2026-10-29T10:27:28+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://doi.org/10.20944/preprints202112.0280.v1
- 品質分數：7/10 [paper_paired]

## 在做什麼
🔥🔥 🛰️ Official repository of thesis/paper on improved two-parameter CFAR algorithm based on Rayleigh distribution and Mathematical Morphology for SAR ship detection. 🔥🔥
Folder `Raw images` --- Some slices of SAR images are provided to perform ship detection. It also contains target information, which is in the *XLM* file.
`CFAR_ship_detection` (https://github.com/Rc-W024/SAR_Ship_detection_CFAR/blob/main/CAFR_ship_detection.m) --- Algorithm code, which has a detailed explanation.
`Rayleigh_distribution` (https://github.com/Rc-W024/SAR_Ship_detection_CFAR/blob/main/Rayleigh_distribution.m) --- Plot the probability density of the Rayleigh distribution.
`Target_mark` (https://github.com/Rc-W024/SAR_Ship_detection_CFAR/blob/main/Target_mark.m) --- A simple target box code that can be used to study marking the target.

主要語言：MATLAB；Topics：cfar, image-processing, ship-detection, signal-processing, target-detection；Stars：118；License：MIT

## 技術
CFAR is a pixel-level target detection algorithm. For targets such as vehicles, ships, and aircrafts, they are generally required to have a strong contrast to the background clutter. Target detection is achieved by judging whether the gray value of each pixel exceeds a certain preset value. In this case, the detection threshold is generally related to the false alarm rate, the statistical model of the background clutter around the target and the CFAR detector.
MM is a technique for the analysis and treatment of geometric structures, based on set theory, lattice theory, topology and random functions. It not only applies to digital images, but can be used for graphics, polygon meshes, solids, and many other spatial structures.

## 架構
MM is a technique for the analysis and treatment of geometric structures, based on set theory, lattice theory, topology and random functions. It not only applies to digital images, but can be used for graphics, polygon meshes, solids, and many other spatial structures.

相關論文/文件：https://doi.org/10.20944/preprints202112.0280.v1

## README 摘錄（節選）
```text
# SAR Ship detection based on CFAR
English | 中文 (README_CN.md) | Español (README_ES.md)
** Detección y reconocimiento de blancos basados en imágenes SAR** (http://hdl.handle.net/10251/166986)
** Two-Parameter CFAR Ship Detection Algorithm Based on Rayleigh Distribution in SAR Images** (https://doi.org/10.20944/preprints202112.0280.v1)
* It is available on paperswithcode.com (https://paperswithcode.com/paper/two-parameter-cfar-ship-detection-algorithm).*
SAR image targets detection is one of the main needs of radar image interpretation applications. In this project, an improved two-parameter CFAR algorithm based on Rayleigh distribution and morphological processing is proposed to perform ship detection and recognition in high resolution SAR images. In this project, I will provide a few simple template codes to help beginners understand and learn related theories and algorithms. They are not only suitable for simple experiments, but also suitable for later expansion.
> [!WARNING]\
> This repository is a modular code based on constant false alarm rate (CFAR) and mathematical morphology (MM) algorithm, which is **NOT** a complete fully automated detection program.
> [!NOTE]\
The main code can be run directly, but the parameters must be adjusted according to the input SAR image to implement the detection correctly. The code is mainly used to study the basic theory and logic of the algorithms. In particular, you are encouraged to optimize and develop it based on it, or incorporate it into the AI to achieve automated target detection.
Hope it helps you! ¡Ahora vamos!
## Constant False Alarm Rate
CFAR is a pixel-level target detection algorithm. For targets such as vehicles, ships, and aircrafts, they are generally required to have a strong contrast to the background clutter. Target detection is achieved by judging whether the gray value of each pixel exceeds a certain preset value. In this case, the detection threshold is generally related to the false alarm rate, the statistical model of the background clutter around the target and the CFAR detector.
In general, the CFAR detection algorithm consists of importing a SAR image and discerning each pixel in the entire image. Determine the background distribution of the clutter based on the SAR image and then estimate the distribution parameters of the clutter pixels in the sliding window. In the case of a given false alarm probability, the CFAR threshold is resolved and compared with the corresponding pixel value to obtain the pixel detection result. This process will work with all the pixels in the input SAR image, eventually traversing the entire image to get the detection result.
## Mathematical Morphology
MM is a technique for the analysis and treatment of geometric structures, based on set theory, lattice theory, topology and random functions. It not only applies to digital images, but can be used for graphics, polygon meshes, solids, and many other spatial structures.
For the filtered SAR image, a simple erosion operation can remove small nonsensical objects and speckle noises with independent high brightness that is erroneously judged as the target pixel in the image. And the dilation operation can fill the black hole caused by the low value speckle noises in the target area, and it can also fill in the missing target pixels and connect the adjacent unconnected target area pixels.
## Available Dataset
China Center for Resources Satellite Data and Application, Copernicus Open Access Hub - Gaofen-3 & Sentinel-1
GitHub Repo: `CAESAR-Radi/SAR-Ship-Dataset` (https://github.com/CAESAR-Radi/SAR-Ship-Dataset)
## Introduction for Files
Folder `Raw images` --- Some slices of SAR images are provided to perform ship detection. It also contains target information, which is in the *XLM* file.
`CFAR_ship_detection` (https://github.com/Rc-W024/SAR_Ship_detection_CFAR/blob/main/CAFR_ship_detection.m) --- Algorithm code, which has a detailed explanation.
`Rayleigh_distribution` (https://github.com/
```
