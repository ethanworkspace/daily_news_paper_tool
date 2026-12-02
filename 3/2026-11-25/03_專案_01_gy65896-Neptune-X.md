# GitHub 專案 01：gy65896/Neptune-X

- 日期：2026-11-25
- URL：https://github.com/gy65896/Neptune-X
- 描述：[NeurIPS 2025 Spotlight] Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection
- Stars：44  |  Forks：4  |  Language：Python
- License：
- Topics：active-learning, diffusion-models, generative-ai, image-generation, maritime, neurips, neurips2025, nips, object-detection
- 更新時間：2026-11-04T14:38:50+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://arxiv.org/abs/2509.20745
- 品質分數：9/10 [paper_paired, implementation_signals]

## 在做什麼
[NeurIPS 2025 Spotlight] Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection
## [NeurIPS 2025] Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection
(https://arxiv.org/abs/2509.20745)
(https://openreview.net/pdf/f889110bdee12ecb7d80620038ffe4bbac443310.pdf)
(https://gy65896.github.io/projects/NeurIPS2025_Neptune-X/index.html)
(https://gy65896.github.io/papers/NeurIPS2025_Neptune-X/Neptune-X_poster.jpg)
(https://www.youtube.com/watch?v=96a0EGoaixk)
--- 
>** Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection** Yu Guo (https://scholar.google.com/citations?view_op=list_works&hl=zh-CN&user=5qAe9ZMAAAAJ), Shengfeng He (http://www.shengfenghe.com/), Yuxu Lu (https://scholar.google.com.hk/citations?user=XXge2_0AAAA

主要語言：Python；Topics：active-learning, diffusion-models, generative-ai, image-generation, maritime, neurips, neurips2025, nips；Stars：44

## 技術
Please download our pre-trained models (https://huggingface.co/gy65896/Neptune-X) and put them in `./ckpts`.
[code block omitted]

## 架構
> Annual Conference on Neural Information Processing Systems
> **Abstract:** *Maritime object detection is essential for navigation safety, surveillance, and autonomous operations, yet constrained by two key challenges: the scarcity of annotated maritime data and poor generalization across various maritime attributes (e.g., object category, viewpoint, location, and imaging environment). To address these challenges, we propose Neptune-X, a data-centric generative-selection framework that enhances training effectiveness by leveraging synthetic data generation with task-aware sample selection. From the generation perspective, we develop X-to-Maritime, a multi-modality-conditioned generative model that synthesizes diverse and realistic maritime scenes. A key component is the Bidirectional Object-Water Attention module, which captures boundary interactions between objects and their aquatic surroundings to improve visual fidelity. To further improve downstream tasking performance, we propose Attribute-correlated Active Sampling, which dynamically selects synthetic samples based on their task relevance. To support robust benchmarking, we construct the Maritime Generation Dataset, the firs

相關論文/文件：https://arxiv.org/abs/2509.20745

## README 摘錄（節選）
```text
## [NeurIPS 2025] Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection
(https://arxiv.org/abs/2509.20745)
(https://openreview.net/pdf/f889110bdee12ecb7d80620038ffe4bbac443310.pdf)
(https://gy65896.github.io/projects/NeurIPS2025_Neptune-X/index.html)
(https://gy65896.github.io/papers/NeurIPS2025_Neptune-X/Neptune-X_poster.jpg)
(https://www.youtube.com/watch?v=96a0EGoaixk)
--- 
>** Neptune-X: Active X-to-Maritime Generation for Universal Maritime Object Detection** Yu Guo (https://scholar.google.com/citations?view_op=list_works&hl=zh-CN&user=5qAe9ZMAAAAJ), Shengfeng He (http://www.shengfenghe.com/), Yuxu Lu (https://scholar.google.com.hk/citations?user=XXge2_0AAAAJ&hl=zh-CN), Haonan An (https://scholar.google.com/citations?user=YlRk19IAAAAJ&hl=zh-CN&authuser=1), Yihang Tao (https://scholar.google.com/citations?user=YopoapwAAAAJ&hl=zh-CN), Huilin Zhu (https://scholar.google.com.hk/citations?hl=zh-CN&user=fluPrxcAAAAJ), Jingxian Liu (https://scholar.google.com/citations?user=wIpZ_PoAAAAJ&hl=zh-CN), Yuguang Fang (https://scholar.google.com/citations?user=cs45mqMAAAAJ&hl=zh-CN)
> Annual Conference on Neural Information Processing Systems
>** Spotlight Presentation, Acceptance Rate: 3.2% (688/21575)**
> **Abstract:** *Maritime object detection is essential for navigation safety, surveillance, and autonomous operations, yet constrained by two key challenges: the scarcity of annotated maritime data and poor generalization across various maritime attributes (e.g., object category, viewpoint, location, and imaging environment). To address these challenges, we propose Neptune-X, a data-centric generative-selection framework that enhances training effectiveness by leveraging synthetic data generation with task-aware sample selection. From the generation perspective, we develop X-to-Maritime, a multi-modality-conditioned generative model that synthesizes diverse and realistic maritime scenes. A key component is the Bidirectional Object-Water Attention module, which captures boundary interactions between objects and their aquatic surroundings to improve visual fidelity. To further improve downstream tasking performance, we propose Attribute-correlated Active Sampling, which dynamically selects synthetic samples based on their task relevance. To support robust benchmarking, we construct the Maritime Generation Dataset, the first dataset tailored for generative maritime learning, encompassing a wide range of semantic conditions. Extensive experiments demonstrate that our approach sets a new benchmark in maritime scene synthesis, significantly improving detection accuracy, particularly in challenging and previously underrepresented settings.*
--- 
## News 🚀
* **2026.01.15**: Gradio Version is released.
* **2025.10.01**: Dataset (https://huggingface.co/datasets/gy65896/MGD) and checkpoint (https://huggingface.co/gy65896/Neptune-X) are released.
* **2025.09.27**: Code is released.
* **2025.09.19**: Neptune-X is accepted by NeurIPS2025 (https://neurips.cc/).
## Generation Architecture
## Selection Strategy
## MGD Dataset Construction
## Quick Start
### Install
- python 3.8.20
- cuda 11.7
[code block omitted]
### Pretrained Models
Please download our pre-trained models (https://huggingface.co/gy65896/Neptune-X) and put them in `./ckpts`.
[code block omitted]
### Inference
We provide two samples in `./sample` for the quick inference:
[code block omitted]
### Inference with Gradio
[code block omitted]
1. First, download (](https://huggingface.co/gy65896/Neptune-X)) and click "Load Model".
2. Then, select a pre-built sample or customize various conditions and click "Load Sample" or "Load JSON File".
3. Next, set the parameters (default settings are recommended).
4. Finally, click "Start Generation".
### Train
Please download our MGD dataset (https://huggingface.co/datasets/gy65896/MGD):
[code block omitted]
Modify the dataset path in `./configs/X2Mari.yaml` and execute the following command:
[code block omitted]
### Test
```
