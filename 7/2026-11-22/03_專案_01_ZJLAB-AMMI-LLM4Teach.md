# GitHub 專案 01：ZJLAB-AMMI/LLM4Teach

- 日期：2026-11-22
- URL：https://github.com/ZJLAB-AMMI/LLM4Teach
- 描述：Python code to implement LLM4Teach, a policy distillation approach for teaching reinforcement learning agents with Large Language Model
- Stars：57  |  Forks：19  |  Language：Python
- License：MIT
- Topics：agents, decison-making, distillation, embodied-agent, llm, minigrid, reinforcement-learning
- 更新時間：2026-10-20T14:26:16+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2311.13373
- 品質分數：9/10 [paper_paired, implementation_signals, stale_backfill]

## 在做什麼
Python code to implement LLM4Teach, a policy distillation approach for teaching reinforcement learning agents with Large Language Model
# Large Language Model as a Policy Teacher for Training Reinforcement Learning Agents (https://arxiv.org/abs/2311.13373)
## Abstract
Recent studies have uncovered the potential of Large Language Models (LLMs) in addressing complex sequential decision-making tasks through the provision of high-level instructions. However, LLM-based agents lack specialization in tackling specific target problems, particularly in real-time dynamic environments. Additionally, deploying an LLM-based agent in practical scenarios can be both costly and time-consuming. On the other hand, reinforcement learning (RL) approaches train agents that specialize in the target task but often suffer from low sampling efficien

主要語言：Python；Topics：agents, decison-making, distillation, embodied-agent, llm, minigrid, reinforcement-learning；Stars：57；License：MIT

## 技術
# Large Language Model as a Policy Teacher for Training Reinforcement Learning Agents (https://arxiv.org/abs/2311.13373)
Recent studies have uncovered the potential of Large Language Models (LLMs) in addressing complex sequential decision-making tasks through the provision of high-level instructions. However, LLM-based agents lack specialization in tackling specific target problems, particularly in real-time dynamic environments. Additionally, deploying an LLM-based agent in practical scenarios can be both costly and time-consuming. On the other hand, reinforcement learning (RL) approaches train agents that specialize in the target task but often suffer from low sampling efficiency and high exploration costs. In this paper, we introduce a novel framework that addresses these challenges by training a smaller, specialized student RL agent using instructions from an LLM-based teacher agent. By incorporating the guidance from the teacher agent, the student agent can distill the prior knowledge of the LLM into its own model. Consequently, the student agent can be trained with significantly less data. Moreover, through further training with environment feedback, the student agent surpass

## 架構
Recent studies have uncovered the potential of Large Language Models (LLMs) in addressing complex sequential decision-making tasks through the provision of high-level instructions. However, LLM-based agents lack specialization in tackling specific target problems, particularly in real-time dynamic environments. Additionally, deploying an LLM-based agent in practical scenarios can be both costly and time-consuming. On the other hand, reinforcement learning (RL) approaches train agents that specialize in the target task but often suffer from low sampling efficiency and high exploration costs. In this paper, we introduce a novel framework that addresses these challenges by training a smaller, specialized student RL agent using instructions from an LLM-based teacher agent. By incorporating the guidance from the teacher agent, the student agent can distill the prior knowledge of the LLM into its own model. Consequently, the student agent can be trained with significantly less data. Moreover, through further training with environment feedback, the student agent surpasses the capabilities of its teacher for completing the target task. We conducted experiments on challenging MiniGrid and H

相關論文/文件：https://arxiv.org/abs/2311.13373

## README 摘錄（節選）
```text
# Large Language Model as a Policy Teacher for Training Reinforcement Learning Agents (https://arxiv.org/abs/2311.13373)
## Abstract
Recent studies have uncovered the potential of Large Language Models (LLMs) in addressing complex sequential decision-making tasks through the provision of high-level instructions. However, LLM-based agents lack specialization in tackling specific target problems, particularly in real-time dynamic environments. Additionally, deploying an LLM-based agent in practical scenarios can be both costly and time-consuming. On the other hand, reinforcement learning (RL) approaches train agents that specialize in the target task but often suffer from low sampling efficiency and high exploration costs. In this paper, we introduce a novel framework that addresses these challenges by training a smaller, specialized student RL agent using instructions from an LLM-based teacher agent. By incorporating the guidance from the teacher agent, the student agent can distill the prior knowledge of the LLM into its own model. Consequently, the student agent can be trained with significantly less data. Moreover, through further training with environment feedback, the student agent surpasses the capabilities of its teacher for completing the target task. We conducted experiments on challenging MiniGrid and Habitat environments, specifically designed for embodied AI research, to evaluate the effectiveness of our framework. The results clearly demonstrate that our approach achieves superior performance compared to strong baseline methods. Our code is available at https://github.com/ZJLAB-AMMI/LLM4Teach.
## Purpose
This repo is intended to serve as a foundation with which you can reproduce the results of the experiments detailed in our paper, Large Language Model as a Policy Teacher for Training Reinforcement Learning Agents (https://arxiv.org/abs/2311.13373).
## Running experiments
### Setup the LLMs
1. For ChatGLM models, please use your own api_key and run the following code to launch the API
[code block omitted]
2. For Vicuna models, please follow the instruction from FastChat (https://github.com/lm-sys/FastChat) to install Vicuna model on local sever. Here are the commands to launch the API in terminal:
[code block omitted]
### Train and evaluate the models
Any algorithm can be run from the main.py entry point.
To train on a SimpleDoorKey environment,
[code block omitted]
To evaluate the trained model,
[code block omitted]
To evaluate the LLM-based teacher baseline,
[code block omitted]
## Logging details
Tensorboard logging is enabled by default for all algorithms. The logger expects that you supply an argument named
[code block omitted]
, containing the root directory you want to store your logfiles
The resulting directory tree would look something like this:
[code block omitted]
Using tensorboard makes it easy to compare experiments and resume training later on.
To see live training progress
Run
[code block omitted]
then navigate to
[code block omitted]
in your browser
## Citation
If you find our work (https://arxiv.org/abs/2311.13373) useful, please kindly cite:
[code block omitted]
## Acknowledgements
This work is supported by Exploratory Research Project (No.2022RC0AN02) of Zhejiang Lab.
```
