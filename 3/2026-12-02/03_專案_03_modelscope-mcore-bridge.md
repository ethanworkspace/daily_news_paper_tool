# GitHub 專案 03：modelscope/mcore-bridge

- 日期：2026-12-02
- URL：https://github.com/modelscope/mcore-bridge
- 描述：MCore-Bridge: Providing Megatron-Core model definitions for state-of-the-art large models and making Megatron training as simple as Transformers — with support for 300+ large language models (Qwen3-Next, GLM-5.3, Deepseek-V4, MiniMax-2.7, ...) and 200+ multimodal large models (Qwen3.8, Qwen3-Omni, Gemma4, ...).
- Stars：108  |  Forks：58  |  Language：Python
- License：Apache-2.0
- Topics：deepseek-r1, deepseek-v4, gemma4, glm-5, gpt-oss, llama4, llm, lora, megatron, minimax, ms-swift, peft, qwen3-5, qwen3-omni, qwen3-vl, transformers
- 更新時間：2026-11-27T09:32:06+00:00
- 論文層級：未對應論文
- 配對論文：
- 品質分數：9/10 [implementation_signals]

## 在做什麼
MCore-Bridge 是一個建置在 Megatron-Core 生態系統上的大語言模型與多模態大模型定義庫，由 ModelScope 社群開發。它提供超過 300 種純文字大語言模型與超過 200 種多模態大模型的 Megatron-Core 實作，涵蓋 Qwen3‑Next、GLM‑5.x、DeepSeek‑V4、MiniMax‑2.7 等熱門模型，並支援全參數訓練與 LoRA（PEFT）訓練，目標使用者為需要在分散式環境中訓練或微調大型模型的研究員與工程師，讓他們能以類似 Transformers 的簡易方式使用 Megatron-Core 進行大規模訓練。

## 技術
技術上採用 Python 3.10+，依賴 Megatron‑Core (≥0.18，對應版本 4.33‑5.8.1)、PyTorch (≥2.0)、Transformer‑Engine (≥2.3)、APEX（選擇性）與 ModelScope、PEFT 等庫。支援多種平行策略：張量平行、管線平行、序列平行、上下文平行、專家平行與虛擬管線平行，並提供 FP8 多模態訓練、MTP、序列填充‑free 與 packing 功能。模型權重可直接載入/儲存為 safetensors，並可與 Transformers、vLLM、SGLang 等主流推理框架無縫對接。硬體方面相容 NVIDIA A10/A100/H100/B200、RTX 系列以及國產 Ascend NPU。

## 架構
架構方面，MCore‑Bridge 主要提供模型定義模組，使用者透過腳本（如 test.py）先建立模型實例，然後載入對應的 safetensors 權重（全參數或 LoRA 增量），接著利用 torchrun 啟動多進程訓練，在訓練過程中 Megatron‑Core 內部的平行策略（張量、管線、序列等）自動切分計算與通訊；若使用 PEFT，則會增量更新 LoRA 參數並將增量權重另行儲存。訓練完成後，模型可直接匯出為 safetensors，供 Transformers、vLLM 或 SGLang 進行推理。資料流程大致為：資料預處理 → 模型前向傳播 → 損失計算 → 反向傳播（含平行減散） → 優化器更新 → 權重同步/儲存。若 README 未詳細說明某些內部細節，則標示為推斷依據不足。

## README 摘錄（節選）
```text
# MCore-Bridge: Making Megatron training as simple as Transformers
--> 
Providing Megatron-Core model definitions for state-of-the-art large models
ModelScope
中文 &nbsp ｜ &nbsp English &nbsp
--> 
English Documentation &nbsp ｜ &nbsp 中文文档 &nbsp
--> 
## 📖 Table of Contents
- Groups (#-Groups)
- News (#-news)
- Installation (#%EF%B8%8F-installation)
- Model List (#-Model-List)
- Quick Start (#-quick-Start)
- License (#-License)
## ☎ Groups
You can contact us and communicate with us by adding our group:
| WeChat Group |
|:-------------------------:|
| |
## 📝 Introduction
** mcore-bridge** is a large language model and multimodal large model definition library built on the Megatron-Core ecosystem, developed by the ModelScope community. It currently supports 300+ text-only models and 200+ multimodal models, including large language models such as Qwen3-Next, GLM-5.1, DeepSeek-V4, Minimax-2.7, Kimi-K2.5, and GPT-OSS, as well as multimodal large models such as Qwen3.5, Qwen3-Omni, Gemma4, GLM4.6-V, InternVL3.5, and Ovis2.5.
------ 
** Why Choose mcore-bridge?**
- **Model Coverage**: Supports 300+ text-only large language models and 200+ multimodal large models, with Day 0 support for popular models.
- **Hardware Support**: Compatible with a wide range of hardware platforms, including A10/A100/H100/B200, RTX series, and domestic hardware such as Ascend NPU.
- **Training Methods**: Supports both full-parameter training and LoRA training, with compatibility with the PEFT ecosystem.
- **Parallelism Techniques**: Supports multiple parallelism strategies provided by Megatron-Core, including tensor parallelism, pipeline parallelism, sequence parallelism, context parallelism, expert parallelism, and virtual pipeline parallelism.
- **Multimodal Capabilities**: Supports multimodal FP8 training, MTP, sequence padding-free, and packing features.
- **Task Types**: Supports a variety of task types, including Causal LM, sequence classification, Embedding, and Reranker.
- **Ecosystem Compatibility**: Supports direct loading and saving of LoRA/full-parameter safetensors weights, with compatibility with mainstream inference frameworks such as Transformers, vLLM, and SGLang.
------ 
** Related Documentation:**
- Integrating Mcore-Bridge with ms-swift (https://swift.readthedocs.io/en/latest/Megatron-SWIFT/Mcore-Bridge.html)
- Supported Models List (https://swift.readthedocs.io/en/latest/Instruction/Supported-models-and-datasets.html)
- Custom Megatron Models (https://swift.readthedocs.io/en/latest/Megatron-SWIFT/Custom-Model.html)
- Qwen3.5 Training Best Practices (https://swift.readthedocs.io/en/latest/BestPractices/Qwen3_5-Best-Practice.html)
## 🎉 News
- 🎉 2026.03.30: MCore-Bridge is released! Providing Megatron-Core model definitions for state-of-the-art large models and making Megatron training as simple as Transformers.
## 🛠️ Installation
To install using pip:
[code block omitted]
To install from source:
[code block omitted]
Recommended Runtime Environment:
| | Range | Recommended | Notes |
|--------------|--------------|-------------|--------------------|
| python | >=3.10 | 3.12 | |
| cuda | | cuda12.8/13.0 | |
| torch | >=2.0 | 2.8.0/2.11.0 | |
| transformer-engine | >=2.3 | 2.14.1 | |
| apex | | 0.1 | Optional |
| megatron-core | >=0.18, =4.33 | 4.57.6/5.8.1 | |
| modelscope | >=1.23 | | |
| peft | >=0.11, qwen3, qwen3_moe, qwen3_next |
| DeepSeek | deepseek_v3, deepseek_v32, deepseek_v4 |
| GLM | glm4, glm4_moe, glm4_moe_lite glm_moe_dsa |
| MiniMax | minimax_m2 |
| Kimi | kimi_k2 |
| Bailing | bailing_moe, bailing_hybrid |
| InternLM | internlm3 |
| Llama | llama |
| GPT-OSS | gpt_oss |
| Hunyuan | hy_v3 |
| ERNIE | ernie4_5, ernie4_5_moe |
| MiMo | mimo |
| Dots | dots1 |
| OLMoE | olmoe |
** multimodal large models:**
| Series | model_type |
| -------- | ------------------------------------------------------------ |
| Qwen | qwen2_vl, qwen2_5_vl, qwen2_5_omni qwen3_vl, qwen3_vl_moe, qwen3_omni_moe, qwen3_asr qwen3_5, qwen3_5_moe |
| Gemma | ge
```
