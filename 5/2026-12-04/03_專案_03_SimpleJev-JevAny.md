# GitHub 專案 03：SimpleJev/JevAny

- 日期：2026-12-04
- URL：https://github.com/SimpleJev/JevAny
- 描述：Open infrastructure for training, evaluating, and deploying System 1 decision models across language and multimodal backbones.
- Stars：162  |  Forks：15  |  Language：Python
- License：Apache-2.0
- Topics：decision-making, decision-model, jev, jev-ai, jev-model, lora, multimodal, reinforcement-learning, system-1
- 更新時間：2026-12-04T06:06:46+00:00
- 論文層級：未對應論文
- 配對論文：
- 品質分數：8/10 [implementation_signals]

## 在做什麼
Open infrastructure for training, evaluating, and deploying System 1 decision models across language and multimodal backbones.
Overview (https://simplejev.org/JevAny/assets/media/docs/jev-agent-harness.mp4) · All demos (https://simplejev.org/JevAny/docs/agent-harness.html)

主要語言：Python；Topics：decision-making, decision-model, jev, jev-ai, jev-model, lora, multimodal, reinforcement-learning；Stars：162；License：Apache-2.0

## 技術
Use Python 3.12 or newer. Clone the repository and install the lightweight package:
[code block omitted]
Keep this environment active and work from the repository root. Start with a
local demo, then train on your own data (#training) or use the API (#deployment).

## 架構
** JevAny is open infra for System 1 decision model training and deployment**,
Train your own System 1 model on the same `state` and `questions` you send at
The technical report (https://simplejev.org/JevAny/files/reports/JevAny_Tech_Report.pdf) describes model design,
Code and starter data are Apache-2.0. Some components are adapted from
We're building open infrastructure for System 1 decision models, and we'd

## README 摘錄（節選）
```text
🇺🇸 English | 🇨🇳 简体中文
🎮 Results &amp; Demos |
⚡ Quickstart |
💻 Run locally |
🤗 Models |
📊 Benchmarks |
📚 Docs
** JevAny is open infra for System 1 decision model training and deployment**,
covering data preparation, model adaptation and evaluation. Use a released
model or train on your own data to route support tickets, select tools, or
choose a robot's next action. One API takes the state, question and candidate
options, then directly returns a choice and its probabilities.
## 🎮 Results and Demos
(https://simplejev.org/JevAny/index.html#benchmarks)
Interactive benchmark results (https://simplejev.org/JevAny/index.html#benchmarks).
The following 30 examples are archived replays from an earlier compatible
JevAny checkpoint. The current default release is
JevAny-Qwen3.8-27B (https://huggingface.co/SimpleJev/JevAny-Qwen3.8-27B-LoRA).
Explore the cases (https://simplejev.org/JevAny/index.html#case-library), or run a model locally (#run-locally) to
try your own inputs and see its choices and probabilities.
(https://simplejev.org/JevAny/index.html#case-library)
### ⚡ Jev inside LLM agent loops
The LLM plans, recovers and finishes the task; Jev picks the next action
wherever the loop offers a bounded set of candidates. Each animation replays
one recorded pair, LLM only on the left and LLM + Jev on the right, with the
measured totals on the clocks and schematic step artwork.
** 1. WebShop (https://simplejev.org/JevAny/files/docs/demos/jev-agent-harness-traces.json).**
Jev picks the requested color and size from menus the LLM generated, and the
LLM buys the product.
** 2. FrozenLake (https://simplejev.org/JevAny/files/docs/demos/jev-agent-harness-traces.json).**
One LLM plan, then Jev compares the four moves at each new state.
** 3. Terminal-Bench (https://simplejev.org/JevAny/docs/reports-JevAny_Tech_Report_Agent_Harness_Appendix.html#h1-sqlite-recovery-a-meaningful-three-way-decision).**
On `sqlite-db-truncate`, Jev picks raw-page inspection out of three probes, and
the LLM recovers and verifies ten rows.
Overview (https://simplejev.org/JevAny/assets/media/docs/jev-agent-harness.mp4) · All demos (https://simplejev.org/JevAny/docs/agent-harness.html)
Full results (https://simplejev.org/JevAny/docs/reports-JevAny_Tech_Report_Agent_Harness_Appendix.html),
delegation protocol (https://simplejev.org/JevAny/docs/experiments-AGENT_HARNESS_FRONTIER_PROTOCOL.html)
and technical report (https://simplejev.org/JevAny/files/reports/JevAny_Tech_Report.pdf).
## 📑 Table of Contents
- 🎮 Results and Demos (#results-and-demos)
- ⚡ 1. Quickstart (#quickstart)
- 💻 1.1 Run locally (#run-locally)
- 🛠️ 1.2 JevAny Training (#training)
- 🚀 1.3 JevAny Deployment (#deployment)
- 🤗 2. Pretrained Models (#pretrained-models)
- Training-free choice-token readout (#choice-readout)
- 📊 3. Benchmark Results (#evaluation)
- ⏱️ 3.1 Inference efficiency (#efficiency)
- 🕹️ 4. Examples & Test Environments (#examples--test-environments)
- 🧩 5. Supported Model Families (#supported-model-families)
- 📚 6. Documentation and Contributing (#documentation-and-contributing)
- 🤝 Contributing (#contributing)
## ⚡ 1. Quickstart
Use Python 3.12 or newer. Clone the repository and install the lightweight package:
[code block omitted]
Keep this environment active and work from the repository root. Start with a
local demo, then train on your own data (#training) or use the API (#deployment).
### 💻 1.1 Run locally
Choose a model that fits your computer:
| Model | Hardware | Start here |
|---|---|---|
| Qwen 0.8B starter | CPU · 16 GB RAM recommended | Train the small adapter (https://simplejev.org/JevAny/docs/TRAINING.html#start-with-a-small-backbone) on the bundled tickets |
| JevAny-Qwen 4B | CUDA · ~8 GB for BF16 base weights, plus runtime memory | Load the released model (#deployment) |
| JevAny-Qwen 27B | CUDA · ~54 GB for BF16 base weights, plus runtime memory | Choose the larger checkpoint (https://simplejev.org/JevAny/docs/PLAYGROUND.html#choose-and-load-a-model) |
The local model gu
```
