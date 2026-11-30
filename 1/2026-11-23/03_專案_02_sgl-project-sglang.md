# GitHub 專案 02：sgl-project/sglang

- 日期：2026-11-23
- URL：https://github.com/sgl-project/sglang
- 描述：SGLang is a high-performance serving framework for large language models and multimodal models.
- Stars：0  |  Forks：10761  |  Language：Python
- License：Apache-2.0
- Topics：attention, blackwell, cuda, deepseek, diffusion, glm, gpt-oss, inference, llama, llm, minimax, moe, qwen, qwen-image, reinforcement-learning, transformer, vlm, wan
- 更新時間：2026-11-22T23:33:06+00:00
- 論文層級：未對應論文
- 配對論文：- 品質分數：10/10 [implementation_signals]
- 品質分數：0/10 [implementation_signals]

## 在做什麼
SGLang 是一個高效能的大型語言模型與多模態模型推理服務框架，專為代理工作負載、大規模線上服務以及強化學習的 rollout 生成而設計。它支援多種硬體平台（NVIDIA、AMD、TPU、CPU、Apple Silicon 等），並內建擴散、音訊、推測解碼與 RL 後訓練等生態系統，讓開發者能快速部署與擴展 LLM、VLM、擴散模型等服務。

## 技術
SGLang 以 Python 為主要實作語言，核心推理引擎結合了 CUDA Kernel、FlashInfer attention 操作以及來自 vLLM、Guidance、LightLLM 等專案的優化技術。框架支援 Blackwell 架構、Tensor Parallelism、Expert Parallelism 與多模態擴散（圖像、影像、音訊、動作）生成，並透過 uv 或 Docker 提供便利的安裝與開發環境。

## 架構
SGLang 的架構分為請求調度器、批次管理器、核心推理核心（包含注意力、前饋與擴散模組）以及各種外掛生態系統。請求先進入調度器進行切片與批次，接着由批次管理器將 Token 或多模態資料送入對應的 Kernel（如 FlashInfer attention、CUDA GEMM、擴散 UNet），執行完成後產出結果經過後處理（如 Token 解碼、圖像後處理）返回給客戶端。此外，框架提供與 RBG、llm-d、Ray Serve、NVIDIA Dynamo 等編排工具的整合，以實現服務的路由、負載平衡與多節點擴展。RL 與後訓練框架則透過 Miles、slime、AReaL 等專案呼叫 SGLang 產生 rollout。

## README 摘錄（節選）
```text
# SGLang: Fast inference for LLMs and multimodal models
Docs |
Cookbook |
Website |
Blog |
Slack
SGLang is an open-source inference framework for large language, vision-language, and diffusion models, optimized for agentic workloads, large-scale serving, and RL rollouts. SGLang Diffusion (https://docs.sglang.io/docs/sglang-diffusion) is its built-in engine for image, video, audio, and action generation, included in this repository and the `sglang` Python package.
👋 Get started below, or meet the community at SGLang Events (https://www.sglang.io/events), including meetups, developer meetings, workshops, and office hours.
> **SGLang Summit 2026: Meet the builders of open AI (https://www.sglang.io/summit)**
> **Our flagship annual gathering · November 12–13 · San Francisco**
> 
> Go deep on inference, training, and AI hardware through technical talks, live demos, and hands-on workshops. Bring your deployment challenges and meet the engineers and researchers building the stack.
```
