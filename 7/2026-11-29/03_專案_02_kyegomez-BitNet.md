# GitHub 專案 02：kyegomez/BitNet

- 日期：2026-11-29
- URL：https://github.com/kyegomez/BitNet
- 描述：Implementation of "BitNet: Scaling 1-bit Transformers for Large Language Models" in pytorch
- Stars：1952  |  Forks：175  |  Language：Python
- License：MIT
- Topics：artificial-intelligence, deep-neural-networks, deeplearning, gpt4, machine-learning, multimodal, multimodal-deep-learning
- 更新時間：2026-11-28T16:31:25+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2310.11453
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
BitNet 是一個以 PyTorch 實作的 1-bit Transformer 函式庫，旨在將傳統的 nn.Linear 替換為 BitLinear，以極低精度（1.58 bits）訓練和推理大型語言模型。該專案提供完整的 Transformer 架構（BitNetTransformer）、多組查詢注意力（BitMGQA/BitAttention）、前饋網路（BitFeedForward）以及擴展模組如 BitLora、BitMamba、BitMoE 和 1-bit 視覺 Transformer，適用於研究低位元模型的訓練、微調與推理，目標使用者為深度學習研究者與模型壓縮工程師。

## 技術
主要使用 Python 與 PyTorch 實作，核心是 BitLinear 層，其流程為 LayerNorm → 二值化 → 絕對值最大量化 → 反量化，取代標準線性投影。專案實作了 BitAttention（採用 Multi‑Grouped Query Attention 以加速解碼與長上下文處理）、BitFeedForward（Linear‑GELU‑Linear 結構）以及 BitNetTransformer 完整 Transformer。此外提供 BitLora、BitMamba、BitMoE 等適配器，支援 CUDA Kernel 優化（python setup.py build_ext --inplace），並可透過 HuggingFace 載入與推理。

## 架構
架構上，BitNetTransformer 由堆疊的 BitAttention 與 BitFeedForward 段組成，每段皆殘差連接與 LayerNorm。BitAttention 內部使用 BitLinear 進行查詢、鍵、值的投影，並採用 Multi‑Grouped Query Attention 減少計算量。BitFeedForward 則是兩次 BitLinear 中間夾 GELU activation。資料流程為：輸入 token embedding → Positional Encoding → 重複的 (BitAttention → Add & Norm → BitFeedForward → Add & Norm) → 最終 LayerNorm → LM head。訓練時必須從頭開始或在已訓練模型上微調，因為直接替換線性層無法保持權重分布。推理時可載入已訓練權重，使用標準的前向傳播，亦支援 CUDA 加速的 BitLinear 內核。若 README 未明確說明某些細節（例如具體的量化反量化實作），則標示為推斷依據不足。

## README 摘錄（節選）
```text
(https://discord.gg/qUtxnK2NMf)
# BitNet
PyTorch Implementation of the linear methods and model from the paper "BitNet: Scaling 1-bit Transformers for Large Language Models"
Paper link: (https://arxiv.org/pdf/2310.11453.pdf)
BitLinear = tensor -> layernorm -> Binarize -> abs max quantization -> dequant
"The implementation of the BitNet architecture is quite simple, requiring only the replacement of linear projections (i.e., nn.Linear in PyTorch) in the Transformer. " -- BitNet is really easy to implement just swap out the linears with the BitLinear modules!
## **NEWS**
- **New Iteration** 🔥 There is an all-new iteration from the paper "The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits (https://arxiv.org/abs/2402.17764)", we're implementing it now. Join the Agora discord and contribute! Join Here (https://discord.gg/hFzevCjG8c)
- **New Optimizations** The first `BitLinear` has been optimized and we now have a Bit Attention `BitMGQA` That implements BitLinear into the attention mechanism. Multi Grouped Query Attention is also widely recognized as the best attention for its fast decoding and long context handling, thanks to Frank for his easy to use implementation!
- **BitLinear 1.5 Launch 🔥**: The new BitLinear 1.5 is still in progress 🔥 [Here is the file]() There are still some bugs like with the dequantization algorithm and we still need to replace the multiplication with elementwisw addition, if you could help with this, this would be amazing.
- **NOTICE**: A model obviously needs to be finetuned from scratch to use BitLinear, just changing the linear methods in an already trained model isn't going to work. Finetune or train from scratch.
## Appreciation
- Dimitry, Nullonix for analysis and code review and revision
- Vyom, for providing 4080 to train!
## Installation
[code block omitted]
## Usage
We have a vast selection of example scripts here and in the examples folder: (/examples/), let me know if you want assistance with a use-case in the discord!
### `BitLinear`
- Example of the BitLinear layer which is the main innovation of the paper!
[code block omitted]
### BitLinearNew
[code block omitted]
---- 
### `BitNetTransformer`
- Fully implemented Transformer as described in the diagram with MHA, and BitFeedforwards
- Can be utilized not just for text but for images and maybe even video or audio processing
- Complete with residuals and skip connections for gradient flow
[code block omitted]
### `BitAttention`
This Attention has been modified to use BitLinear instead of the default linear projection. It's also using Multi-Grouped Query Attention instead of regular multi-head attention for faster decoding and longer context handling.
[code block omitted]
### `BitFeedForward`
- Feedforward as shown in the diagram with BitLinear and a GELU:
- Linear -> GELU -> Linear
- You can add dropouts, or layernorms, or other layers for a better ffn
[code block omitted]
## Inference
[code block omitted]
## Huggingface Usage
[code block omitted]
## Drop in Replacement for Pytorch Models
[code block omitted]
### Optimized Cuda Kernel
`python setup.py build_ext --inplace`
[code block omitted]
## `BitLora`
Implementation of BitLora!
[code block omitted]
## BitMamba
[code block omitted]
## `BitMoE`
[code block omitted]
### 1 Bit Vision Transformers
This idea came to me out of nowhere but it seems to be pretty fun, as you can leverage bitlinear for vision tasks for ultra-compression. It would be nice to train this on imagenet if you could make a script, we'll provide the compute. Then the next stage would be to train a join vision language model gpt-4o
[code block omitted]
# License
MIT
# Citation
[code block omitted]
# Todo
- [x] Double check BitLinear implementation and make sure it works exactly as in paper
- [x] Implement training script for `BitNetTransformer`
- [x] Train on Enwiki8, copy and past code and data from Lucidrains repos
- [x] Benchmark performance
- [x] Look into Straight Through Estimator for non-differentiable
```
