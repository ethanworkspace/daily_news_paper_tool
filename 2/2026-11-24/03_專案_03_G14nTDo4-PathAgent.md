# GitHub 專案 03：G14nTDo4/PathAgent

- 日期：2026-11-24
- URL：https://github.com/G14nTDo4/PathAgent
- 描述：[ECCV 2026] Official code implementation for paper "PathAgent: Toward Interpretable Analysis of Whole-slide Pathology Images via Large Language Model-based Agentic Reasoning"
- Stars：58  |  Forks：7  |  Language：Python
- License：Apache-2.0
- Topics：
- 更新時間：2026-11-23T11:09:49+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2511.17052
- 品質分數：9/10 [paper_paired, implementation_signals]

## 在做什麼
[ECCV 2026] Official code implementation for paper "PathAgent: Toward Interpretable Analysis of Whole-slide Pathology Images via Large Language Model-based Agentic Reasoning"
PathAgent is the first training-free interactive agent specifically designed for whole-slide pathology image (WSI) analysis. By coordinating off-the-shelf pathology models through an agent, it yields traceable decisions and competitive accuracy, suggesting a pragmatic route of computational pathology.
The contributions of PathAgent can be summarized in three aspects:
1. Dynamic analytic Logic: We replace single-step reasoning with Multi-Step Reasoning in the Executor. This mechanism can construct analytic logic and dynamically provide guidelines to retrieve task-relevant information.
2. Adaptive Magnification: PathAgent can adaptively select an appropriate scale based on the analytic state, generating more refined visual evidence.
3. Enhanced Evidence Retrieval: We improve the accuracy of evidence capture by simplifying the query strategy of the Navigator.
Figure. Illustration of PathAge

主要語言：Python；Stars：58；License：Apache-2.0

## 技術
(https://github.com/G14nTDo4/PathAgent)
(https://arxiv.org/abs/2511.17052)
(https://arxiv.org/pdf/2511.17052.pdf)
Official code implementation for paper "PathAgent: Toward Interpretable Analysis of Whole-slide Pathology Images via Large Language Model-based Agentic Reasoning"
> Jingyun Chen, Linghan Cai, Zhikang Wang, Yi Huang, Songhan Jiang, Shenjin Huang, Hongpeng Wang, Yongbing Zhang
★ Quick start pathology agent: https://github.com/G14nTDo4/Awesome-Pathology-Agents (https://github.com/G14nTDo4/Awesome-Pathology-Agents)

## 架構
PathAgent is the first training-free interactive agent specifically designed for whole-slide pathology image (WSI) analysis. By coordinating off-the-shelf pathology models through an agent, it yields traceable decisions and competitive accuracy, suggesting a pragmatic route of computational pathology.
The above command will segment every slide in DATA_DIRECTORY and generate the following folder structure at the specified RESULTS_DIRECTORY:
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/patches_output:
Before generating the description, we first need to modify the Quilt-LLaVA system prompt, replacing quilt-llava/llava/conversation.py with data_preparation_script/conversation_pathology_v0.py. Please note that the final file name is still conversation.py. The different name is only to distinguish the file from the file in the Quilt-LLaVA (https://github.com/aldraus/quilt-llava) project.
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/split_name:
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/desc:
The above command will generate the fo

相關論文/文件：https://arxiv.org/abs/2511.17052

## README 摘錄（節選）
```text
# [ECCV 2026] PathAgent: Toward Interpretable Analysis of Whole-slide Pathology Images via Large Language Model-based Agentic Reasoning
(https://github.com/G14nTDo4/PathAgent)
(https://arxiv.org/abs/2511.17052)
(https://arxiv.org/pdf/2511.17052.pdf)
Official code implementation for paper "PathAgent: Toward Interpretable Analysis of Whole-slide Pathology Images via Large Language Model-based Agentic Reasoning"
> Jingyun Chen, Linghan Cai, Zhikang Wang, Yi Huang, Songhan Jiang, Shenjin Huang, Hongpeng Wang, Yongbing Zhang
★ Quick start pathology agent: https://github.com/G14nTDo4/Awesome-Pathology-Agents (https://github.com/G14nTDo4/Awesome-Pathology-Agents)
## Overview
PathAgent is the first training-free interactive agent specifically designed for whole-slide pathology image (WSI) analysis. By coordinating off-the-shelf pathology models through an agent, it yields traceable decisions and competitive accuracy, suggesting a pragmatic route of computational pathology.
The contributions of PathAgent can be summarized in three aspects:
1. Dynamic analytic Logic: We replace single-step reasoning with Multi-Step Reasoning in the Executor. This mechanism can construct analytic logic and dynamically provide guidelines to retrieve task-relevant information.
2. Adaptive Magnification: PathAgent can adaptively select an appropriate scale based on the analytic state, generating more refined visual evidence.
3. Enhanced Evidence Retrieval: We improve the accuracy of evidence capture by simplifying the query strategy of the Navigator.
Figure. Illustration of PathAgent's inference procedure.
## 1. Installation
[code block omitted]
## 2. Data Preparation
The following steps take the WSI-VQA dataset as an example.
### 2.1 Patch Generation
Copy data_preparation_script/coordinate_generation.py to the CLAM (https://github.com/mahmoodlab/CLAM) project directory, and use the following code to generate the patches.
[code block omitted]
The DATA_DIRECTORY is the storage directory for svs files.
[code block omitted]
The above command will segment every slide in DATA_DIRECTORY and generate the following folder structure at the specified RESULTS_DIRECTORY:
[code block omitted]
Using the h5 file in RESULTS_DIRECTORY, we can extract the patch from WSI.
[code block omitted]
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/patches_output:
[code block omitted]
### 2.2 Description Generation
Before generating the description, we first need to modify the Quilt-LLaVA system prompt, replacing quilt-llava/llava/conversation.py with data_preparation_script/conversation_pathology_v0.py. Please note that the final file name is still conversation.py. The different name is only to distinguish the file from the file in the Quilt-LLaVA (https://github.com/aldraus/quilt-llava) project.
Multiple processes can be executed simultaneously to speed up the description generation process, which is also very user-friendly for users with limited VRAM. Only the description files for each block need to be concatenated at the end. Here, we divide all WSIs in the test set into four equal parts. Readers can adjust the number of parts as needed.
[code block omitted]
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/split_name:
[code block omitted]
Copy data_preparation_script/description_generation.py and data_preparation_script/multi_description_generation.sh to the Quilt-LLaVA project directory, and use the following code to generate the description.
[code block omitted]
The above command will generate the following folder structure at the specified RESULTS_DIRECTORY/desc:
[code block omitted]
The following command is used to merge all JSON files in the desc folder into a single JSON file.
[code block omitted]
### 2.3 Patch Embeddings Generation
Copy data_preparation_script/img_emb_generation.py and data_preparation_script/multi_emb_generation.sh to the PLIP (https://github.com/PathologyFo
```
