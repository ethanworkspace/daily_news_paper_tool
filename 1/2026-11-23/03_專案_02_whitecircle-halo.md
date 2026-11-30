# GitHub 專案 02：whitecircle/halo

- 日期：2026-11-23
- URL：https://github.com/whitecircle/halo
- 描述：Halo is an open-source framework built by White Circle for training large language and multimodal models
- Stars：869  |  Forks：50  |  Language：Python
- License：NOASSERTION
- Topics：agent, async-rl, distributed-training, fine-tuning, grpo, large-language-models, llm, lora, model-parallelism, moe, multimodal, peft, post-training, pytorch, qlora, quantization, reinforcement-learning, rlhf, transformers, vllm
- 更新時間：2026-11-22T08:10:11+00:00
- 配對論文：https://arxiv.org/abs/2606.04036
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
Halo 是由 White Circle 開源的訓練框架，專門用於大型語言與多模態模型的預訓練、監督微調、偏好優化以及完全非同步多輪強化學習。它支援單卡到多節點的縮放，並內建專家平行、上下文平行、張量平行、等張量平行、管線平行與 FSDP2 等多種平行策略，使研究者與工程師能在不改動模型定義的情況下，直接在 Hugging Face 模型上進行高效分散式訓練，解決分散式實作複雜且重複開發的問題。

## 技術
Halo 以 Python 為主要實作語言，基於 PyTorch 構建分散式訓練堆疊，使用 FSDP2、DTensor 與 DeviceMesh 作為基礎原語，並透過 DeepEP V2 處理 Expert Parallelism 的 all-to-all 通訊。框架整合 FlashAttention‑4、Liger、Grouped GEMM、樹打包與 AdamWBF16 優化器，支援專家平行（EP）、上下文平行（CP）、張量平行（TP）、等張量平行（ETP）與管線平行（PP），且可自由組合。訓練流程直接操作 Hugging Face 模型，檢查點仍可經 from_pretrained 載入，並提供 halo launch CLI 與 Docker 映像（Blackwell/Hopper）來啟動單機或多節點作業。

## 架構
Halo 的程式碼結構分為核心庫 halo/（包含訓練器、平行ism 封裝（EP/CP/TP/ETP/PP）、優化器、自適應內核、資料整理器與回調），腳本層 scripts/ 提供訓練入口、推論、資料準備與檢查點工具，examples/ 提供依訓練方法與模型分組的可直接運行 YAML 配置，launcher‑configs/ 則存放 Accelerate、SkyPilot 與 Nomad 的啟動設定。使用者先在 Docker 映像中選取 examples/ 的配置，執行 halo launch <config>（或直接呼叫 scripts/training/.py），框架會依據配置選擇 torchrun、accelerate launch 或純 python 啟動，載入 Hugging Face 模型，在模型上套用對應的平行ism 包裝層，然後進行前向、損失計算、反向傳播，梯度透過 NCCL 進行跨設備同步；在強化學習情境中，訓練端透過原生 NCCL 將權重推送至 Ray 執行的 vLLM/SGLang 伺服器，伺服器負責產生多輪環境 rollout，將樣本送回訓練端完成梯度更新。整個流程在單機或多節點上均可透過相同代碼路徑執行。

## README 摘錄（節選）
```text
Halo
Frontier-Lab Training for Everyone
Blog post ·
Docs ·
Examples ·
Benchmarks
## What is Halo
Halo is an open-source framework built by White Circle (https://whitecircle.com) for training large language and multimodal models. It supports pre-training, SFT, preference optimization, fully asynchronous multi-turn RL, and much more.
The same codebase runs on one GPU or across multiple nodes, with EP, CP, TP, ETP, PP, FSDP2, fused kernels, BF16 training, and distributed rollouts.
Halo trains Hugging Face models directly. Checkpoints still load with `from_pretrained`, and the EP layer a MoE family adds is under 90 lines for every family but GPT-OSS, at 168 (Model Integration Cost (human-docs/model-integration-cost.md)).
On 8× B300, Halo 1.2.0 trains Qwen3.6-35B-A3B on packed 64k and 128k rows at 1.10–1.12× Megatron Bridge, 1.47× TRL 1.17.1 and 1.9–2.0× NeMo AutoModel 0.7.0, and Qwen3.5-122B-A10B at 1.50× TRL and 1.7–1.9× NeMo; it trails a tuned Megatron by 11.5% on dense Qwen3.5-9B at 64k (Benchmarks (#benchmarks)). It runs 1.11–2.07× as fast as Halo 1.1.0 on the twelve shapes benchmarked against it.
`Pre- & Post-Training` · `EP / CP / TP / ETP / PP` ·
`Multi-Node` · `Verifiable & Multi-Turn RL` · `FA4 + Liger + Grouped GEMM` · `Full BF16`
## Why Halo
- **Halo trains Hugging Face models directly.** Trainers subclass Hugging Face or TRL trainers, checkpoints remain standard SafeTensors, and `from_pretrained` continues to work.
- **Parallelism is added to the existing model.** EP wraps MoE blocks, CP wraps attention, and TP/ETP shard weights in place. There is no separate distributed implementation of the model.
- **The distributed stack is built on PyTorch.** FSDP2, DTensor, and DeviceMesh provide the primitives, and DeepEP handles the all-to-all communication for Expert Parallelism.
- **Each parallelism axis has its own setting.** EP, CP, TP, ETP, and PP are configured separately. EP combines with CP, TP, or ETP, PP combines with EP or ETP, and other pairings are rejected at config time.
- **Training methods share the same infrastructure.** Pre-training, SFT, preference optimization, distillation, and RL use the same parallelism and checkpointing code, so a new method doesn't need its own distributed implementation.
- **SFT can train a release's MTP head.** The multi-token-prediction head that ships for speculative decoding trains beside a fine-tune or over a frozen trunk (MTP heads (agent-docs/optimization/mtp-heads.md)).
- **Performance optimizations are integrated.** Halo includes DeepEP V2, FlashAttention 4, Liger, Grouped GEMM, padding-free and tree packing, AdamWBF16, and kernels for GLM-5 Next, with fallbacks for Blackwell, Hopper, and older GPUs.
- **RL is asynchronous, with a clean Transformers ↔ vLLM/SGLang split.** Multi-turn environment rollouts run as Ray actors against vLLM or SGLang servers, and the trainer pushes updated weights to them over native NCCL. The training side stays plain Transformers, with no Megatron backend or veRL dependency. See Async GRPO with Environments (human-docs/training-methods/async-grpo-environments.md).
## Latest updates
- **2026-11-07 — Halo 1.3.0rc1.** A release candidate for faster RL at scale. On synchronous GRPO with
Qwen3.5-35B-A3B on two 8× B300 nodes, a step takes 0.137 s per 1k response tokens against Miles v0.1.3's 0.176
(GRPO against Miles (agent-docs/optimization/throughput-benchmarks.md#grpo-against-miles)).
- **Faster GRPO:** rows pack into token-budget micro-batches, importance weights can come from the loss forward,
and weight sync can run one group across servers.
- **New in RL:** score centering on SGLang, FP8-weight rollouts for Qwen3.5/3.6 MoE, adapter-only sync to
SGLang, and GLM-5.3-Flash under GRPO.
- **Scale:** gathered EP saves striped over several writers, adapter merges with no model load, and startup
checks for setups that used to fail hours into a run.
- **2026-11-04 — Halo 1.2.0.** Training steps are faster than in 1.1.0 on all twelve shapes benchmarked
aga
```
