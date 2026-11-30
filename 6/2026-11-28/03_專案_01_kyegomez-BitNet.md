# GitHub 專案 01：kyegomez/BitNet

- 日期：2026-11-28
- URL：https://github.com/kyegomez/BitNet
- 描述：Implementation of "BitNet: Scaling 1-bit Transformers for Large Language Models" in pytorch
- Stars：0  |  Forks：175  |  Language：Python
- License：MIT
- Topics：artificial-intelligence, deep-neural-networks, deeplearning, gpt4, machine-learning, multimodal, multimodal-deep-learning
- 更新時間：2026-11-23T18:23:14+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2310.11453
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
本專案實現了論文《BitNet: Scaling 1-bit Transformers for Large Language Models》提出的 1-bit 線性層（BitLinear），以 PyTorch 為基礎，提供可直接替換 nn.Linear 的模組，使研究者能在 Transformer 中使用極低精度權重進行訓練或微調，目標使用者為深度學習研究者與模型壓縮工程師，核心問題在於如何在不重新訓練大型模型的情況下，將權重壓縮至 1-bit 以顯著降低記憶體與計算成本，同時保持語言建模能力。

## 技術
該專案主要使用 Python 與 PyTorch 實作，核心為 BitLinear 模組，其流程為 layer normalisation → 二值化 → 絕對最大值量化 → 反量化；此外提供 BitAttention（採用 BitLinear 並結合 Multi‑Grouped Query Attention 以加速解碼與長上下文處理）、BitFeedForward、BitLora、BitMoE、BitMamba 等變體，並針對 BitLinear 提供經過 CUDA 優化的核心（python setup.py build_ext --inplace），支援 HuggingFace 模型載入與 drop‑in 替換現有 PyTorch 模型，訓練必須從頭或微調，無法直接套用於已訓練好的全精度模型。

## 架構
架構上，BitNetTransformer 由多個相同的 Transformer 區塊堆疊構成，每個區塊先經過層正規化，然後將輸入送入 BitAttention：BitAttention 內部的 query、key、value 投影皆使用 BitLinear（層正規化 → 二值化 → 絕對最大值量化 → 反量化），經過 Multi‑Grouped Query Attention 計算注意力分數後，再透過另一個 BitLinear 進行輸出投影，殘差相加後進入 BitFeedForward：BitFeedForward 由兩個 BitLinear 與 GELU 活化函數組成（Linear → GELU → Linear），同樣殘差相加並加上層正規化。所有區塊的輸出最終通過最後的層正規化與線性投影（亦可為 BitLinear）產生語言模型的 logits。若用於視覺或多模態任務，則將圖像 patch 嵌入作為序列輸入，其餘流程相同。由於 README 未提供完整圖示，以上說明基於文中對 BitLinear、BitAttention、BitFeedForward 的文字描述進行合理推斷。

## README 摘錄（節選）
```text
(https://discord.gg/qUtxnK2NMf)
# BitNet
PyTorch Implementation of the linear methods and model from the paper "BitNet: Scaling 1-bit Transformers for Large Language Models"
Paper link: (https://arxiv.org/pdf/2310.11453.pdf)
BitLinear = tensor -> layernorm -> Binarize -> abs max quantization -> dequant
"The implementation of the BitNet architecture is quite simple, requiring only the replacement of linear projections (i.e., nn.Linear in PyTorch) in the Transformer. " -- BitNet is really easy to implement just swap out the linears with the BitLinear modules!
```
