# GitHub 專案 04：sgl-project/sglang

- 日期：2026-11-23
- URL：https://github.com/sgl-project/sglang
- 描述：SGLang is a high-performance serving framework for large language models and multimodal models.
- Stars：38940  |  Forks：10761  |  Language：Python
- License：Apache-2.0
- Topics：attention, blackwell, cuda, deepseek, diffusion, glm, gpt-oss, inference, llama, llm, minimax, moe, qwen, qwen-image, reinforcement-learning, transformer, vlm, wan
- 更新時間：2026-11-22T23:33:06+00:00
- 配對論文：
- 品質分數：10/10 [implementation_signals]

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
