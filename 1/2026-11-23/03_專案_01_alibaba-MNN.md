# GitHub 專案 01：alibaba/MNN

- 日期：2026-11-23
- URL：https://github.com/alibaba/MNN
- 描述：MNN: A blazing-fast, lightweight inference engine battle-tested by Alibaba, powering high-performance on-device LLMs and Edge AI.
- Stars：0  |  Forks：2546  |  Language：C++
- License：Apache-2.0
- Topics：arm, convolution, deep-learning, embedded-devices, llm, machine-learning, ml, mnn, transformer, vulkan, winograd-algorithm
- 更新時間：2026-11-23T00:12:41+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2611.12311
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
MNN 是由阿里巴巴開發的輕量級、高效能的深度學習推理引擎，專為行動裝置與嵌入式平台設計，支援多種模型格式（TensorFlow、Caffe、ONNX、Torchscript）與常見網路結構（CNN、RNN、Transformer、GAN），提供本地化 LLM 與擴散模型推理，降低依賴與功耗，適用於智慧手機、物聯網與邊緣運算場景。

## 技術
MNN 以 C++ 實作，提供 CPU（ARMv7/ARMv8/ARMv9、x86/x64 SIMD）、GPU（Metal、OpenCL、Vulkan、CUDA）、DSP（Qualcomm Hexagon）及 NPU（CoreML、NNAPI 等）後端，支援 FP16、BF16、INT8/INT4 量化，採用 Winograd 及其他卷積優化算法，並附帶 MNN‑Converter、MNN‑Compress、MNN‑Express、MNN‑CV、MNN‑Train 工具以及 Python API，方便模型轉換、壓縮、控制流運算與圖像處理。

## 架構
MNN 的核心為圖執行引擎，載入模型後經過 MNN‑Converter 進行格式轉換與圖優化（如節點合併、算子融合），然後依據後端選擇（CPU、GPU、DSP、NPU）分配適當的內核（assembly、Metal/OpenCL/Vulkan/CUDA、Hexagon DSP 等），執行時張量在記憶體間流動，支援多輸入/多輸出、動態形狀與控制流（透過 MNN‑Express），亦可進行混合異構運算（例如 CPU 前處理＋GPU 計算＋NPU 後處理），最終輸出結果給上層應用。

## README 摘錄（節選）
```text
--- 
(LICENSE.txt)
(https://mnn-docs.readthedocs.io/en/latest/)
(README_CN.md)
(README_TW.md)
(README_JP.md)
(http://www.mnn.zone)
(https://zread.ai/alibaba/MNN)
(./apps/Android/MnnLlmChat/README.md)
(./apps/Android/Mnn3dAvatar/README.md)
(./apps/sana/README.md)
```
