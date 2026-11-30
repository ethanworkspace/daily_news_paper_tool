# GitHub 專案 05：sgl-project/sglang

- 日期：2026-11-27
- URL：https://github.com/sgl-project/sglang
- 描述：SGLang is a high-performance serving framework for large language models and multimodal models.
- Stars：39104  |  Forks：10891  |  Language：Python
- License：Apache-2.0
- Topics：attention, blackwell, cuda, deepseek, diffusion, glm, gpt-oss, inference, llama, llm, minimax, moe, qwen, qwen-image, reinforcement-learning, transformer, vlm, wan
- 更新時間：2026-11-27T00:26:12+00:00
- 配對論文：
- 品質分數：10/10 [implementation_signals]

## 在做什麼
SGLang 是一個高效能的大型語言模型與多模態模型推理服務框架，專為代理工作負載、大規模線上服務以及強化學習的 rollout 生成而設計。它內建支援圖像、影像、音訊與動作生成的擴散模型引擎（SGLang Diffusion），並提供與多種硬體平台（NVIDIA GPU、AMD GPU、Google TPU、Intel XPU/CPU、Apple Silicon、Huawei Ascend 等）的相容性，透過 Python 包與 Docker 镜像快速部署。目標使用者包括需要低延遲推理的 AI 研究者、雲端服務提供者、企業應用開發者以及進行強化學習與後訓練的團隊。

## 技術
SGLang 以 Python 為主要實作語言，核心推理核心使用 CUDA kernels 與 FlashInfer、Triton 等高效注意力實現，支援 Tensor Parallel、Expert Parallel 與 Pipeline Parallel 等多種模型切分策略。框架內建支援 Llama、Qwen、GLM、GPT‑OSS、DeepSeek、MoE、Vision‑Language、Diffusion 等模型，並提供 Speculative Decoding（SpecForge）與 KV 快取管理。此外，它透過 uv 或 Docker 安裝，可在單機或多節點環境下以 HTTP/gRPC API 提供服務，並與 Ray Serve、llm‑d、RBG、NVIDIA Dynamo 等編排工具整合。

## 架構
SGLang 的架構分為四層：(1) API 層，負責接收 HTTP/gRPC 請求並轉換為內部請求物件；(2) 調度與排程層，管理請求隊列、批次構成以及跨節點的張量與專家並行；(3) 模型執行層，包含模型載入、權重切分、KV 快取、注意力計算（使用 FlashInfer/Triton kernels）以及擴散模型的去噪步驟；(4) 數據與資源管理層，負責記憶體池、GPU 記憶體分配、多進程/多線程同步以及與外部儲存或檢查點的互通。擴散、音訊與後訓練生態（如 SpecForge、Miles、slime、AReaL、Tunix、verl）透過插件或側車方式接入調度層。若無更細節的原始碼說明，以上結構乃根據 README 中的模組描述與生態圖推斷。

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
## Get Started
Pull the Docker image, which includes SGLang and its dependencies:
[code block omitted]
Alternatively, install SGLang in an activated Python environment with uv:
[code block omitted]
Next, launch your model:
- Quickstart (https://docs.sglang.io/docs/get-started/quickstart): Run your first model and send a request.
- Cookbook (https://cookbook.sglang.io/): Choose your model and hardware to get a ready-to-run launch command.
## Supported Hardware
SGLang supports a wide range of GPUs, TPUs, NPUs, CPUs, and Apple Silicon platforms.
| Platform | Representative hardware |
| --- | --- |
| NVIDIA (https://docs.sglang.io/docs/hardware-platforms/nvidia-gpus) | B200/B300/GB200/GB300; H100/H200/H800/H20; A100; RTX 30/40/50 series, RTX 6000 Ada / PRO 6000; DGX Spark, Jetson Orin |
| AMD (https://docs.sglang.io/docs/hardware-platforms/amd_gpu) | Instinct MI300X, MI325X, MI350X, MI355X |
| Google TPU (https://docs.sglang.io/docs/hardware-platforms/tpu) | v6e, v7; SGLang-TorchTPU (https://github.com/sgl-project/sglang-torchtpu) / SGL-JAX (https://github.com/sgl-project/sglang-jax) |
| Intel (GPU (https://docs.sglang.io/docs/hardware-platforms/xpu) / CPU (https://docs.sglang.io/docs/hardware-platforms/cpu_server)) | Arc / Arc Pro B-Series GPUs, Xeon CPUs |
| Apple Silicon (https://docs.sglang.io/docs/hardware-platforms/apple_metal) | Macs via Metal / MLX |
| Huawei Ascend (https://docs.sglang.io/docs/hardware-platforms/ascend-npus/getting-started/installation) | A2, A3, 950PR/DT NPUs |
| Moore Threads (https://docs.sglang.io/docs/hardware-platforms/mthreads_gpu) | MTT S5000 GPUs |
Integrations in progress: AWS Trainium, Alibaba T-Head PPU (https://github.com/sgl-project/sglang/issues/37519), Cambricon MLU (https://github.com/sgl-project/sglang/pull/26898), Qualcomm QAIC, MetaX, Hygon HCU/DCU, Iluvatar CoreX, and more.
SGLang-TorchTPU brings the SGLang serving engine to Google TPUs through PyTorch, torch_tpu, and Pallas kernels. It supports LLM and vision-language serving on TPU7x (Ironwood), including tensor and expert parallelism across hosts. SGL-JAX provides the JAX-based TPU serving path.
See the Cookbook (https://cookbook.sglang.io/) and platform guides for model compatibility and setup.
## SGL Ecosystem
| Area | Projects | Purpose |
| --- | --- | --- |
| Diffusion | SGLang Diffusion (https://docs.sglang.io/docs/sglang-diffusion/installation) | Built into SGLang for image, video, audio, and action generation. |
| Audio | SGLang Omni (https://github.com/sgl-project/sglang-omni) | Audio model serving for text-to-speech (TTS) and automatic speech recognition (ASR). |
| Speculative Decoding | SpecForge (https://github.com/sgl-project/SpecForge) | Train draft models for speculative decoding and deploy them with SGLang. |
| RL and Post-Training | Miles (https://github.com/radixark/miles), slime (https://github.com/THUDM/slime), AReaL (https://github.com/inclusionAI/AReaL), Tunix (https://github.com/google/tunix), verl (https://github.com/volcengine/verl) | Tra
```
