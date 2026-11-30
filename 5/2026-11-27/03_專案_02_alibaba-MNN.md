# GitHub 專案 02：alibaba/MNN

- 日期：2026-11-27
- URL：https://github.com/alibaba/MNN
- 描述：MNN: A blazing-fast, lightweight inference engine battle-tested by Alibaba, powering high-performance on-device LLMs and Edge AI.
- Stars：16628  |  Forks：2551  |  Language：C++
- License：Apache-2.0
- Topics：arm, convolution, deep-learning, embedded-devices, llm, machine-learning, ml, mnn, transformer, vulkan, winograd-algorithm
- 更新時間：2026-11-26T23:27:01+00:00
- 配對論文：https://arxiv.org/abs/2611.12311
- 品質分數：10/10 [paper_paired, implementation_signals]

## 在做什麼
MNN 是由阿里巴巴開發的輕量級深度學習推理引擎，專注於在手機、嵌入式裝置及 IoT 上運行高效能的神經網路模型，特別是大型語言模型與擴散模型。其目標使用者為行動應用開發者、邊緣 AI 工程師以及研究人員，解決的核心問題是如何在受限的計算資源與記憶體預算下，獲得接近桌面級的推理速度與模型支援度。

## 技術
MNN 以 C++ 實作，提供跨平台的 CPU、GPU 與 DSP 後端，支援 ARMv7/v8/v9、x86/x64 (SSE4.1/AVX2/AVX512)、RISC-V、Qualcomm Hexagon 等架構，並透過 Metal、OpenCL、Vulkan 與 CUDA 實現 GPU 推理。核心運算採用 Winograd、SDOT、VNNI 等優化演算法，支援 FP16、BF16、INT8/INT4 量化（含 W4A16 QAT），並提供模型轉換（MNN-Converter）、壓縮（MNN-Compress）、控制流表達（MNN-Express）、輕量級電腦視覺（MNN-CV）與訓練（MNN-Train）工具，以及 Python API 降低使用門檻。

## 架構
MNN 的架構分為前端模型轉換層、中間圖形優化層與後端執行層。使用者先透過 MNN-Converter 將 TensorFlow、Caffe、ONNX 或 TorchScript 模型轉為 MNN 的靜態圖表；接著 MNN-Compress 可進行量化或剪枝以降低模型大小。運行時，MNN 執行引擎會載入圖表，依據目標硬體選擇對應的後端（CPU、GPU、Hexagon DSP 等），進行圖形優化（如算子融合、記憶體重排），然後分配 tensor 緩衝區並呼叫經過組合語言或向量化優化的 kernel 進行計算。支援多輸入/多輸出、動態形狀與控制流，透過 MNN-Express 可在圖表中插入一般目的運算。最終結果經過後處理後返回至應用層。若需訓練，MNN-Train 提供反向傳播與優化器支援。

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
## News 🔥
- [2026/11/04] We released **MNN-Pocket-0.3B**, a **300M-parameter mobile-app-native language model** for Chinese/English instruction following. The MNN team co-designed its architecture, training methods, and inference engine around smartphone apps' task requirements and resource budgets. It supports **32K context**; the INT4 (W4A16) QAT MNN build occupies only **173 MB** and achieves **350 tok/s** decode throughput in tests on iPhone 18 Pro. Released under **Apache 2.0**.
ModelScope (https://modelscope.cn/collections/MNN/MNN-Pocket-03B) | Hugging Face (https://huggingface.co/collections/taobao-mnn/mnn-pocket-03b) | Technical report (https://arxiv.org/pdf/2611.12311)
History News
- [2026/07/22] MNN 3.6.1 is released with a new 🚀 Hexagon backend, enabling accelerated model inference on Qualcomm Hexagon DSPs. Learn more (./source/backend/hexagon/README.md).
- [2026/03/05] Support Qwen3.5 Series.
- [2026/02/13] MNN-Sana-Edit-V2 is now available at apps (./apps/sana/README.md), offering cartoon-style photo editing based on Sana.
- [2025/10/16] Support Qwen3-VL Series.
- [2025/06/11] New App MNN TaoAvatar released, you can talk with 3DAvatar offline with LLM, ASR, TTS, A2BS and NNR models all run local on your device!! MNN TaoAvatar (./apps/Android/Mnn3dAvatar/README.md)
- [2025/05/12] android app support qwen2.5 omni 3b and 7b MNN Chat App (./apps/Android/MnnLlmChat/README.md#releases).
- [2025/04/30] android app support qwen3 and dark mode MNN Chat App (./apps/Android/MnnLlmChat/README.md#releases).
- [2025/02/18] iOS multimodal LLM App is released MNN LLM iOS (./apps/iOS/MNNLLMChat/README.md).
- [2025/02/11] android app support for deepseek r1 1.5b (./apps/Android/MnnLlmChat/README.md#releases).
- [2025/01/23] We released our full multimodal LLM Android App:MNN-LLM-Android (./apps/Android/MnnLlmChat/README.md). including text-to-text, image-to-text, audio-to-text, and text-to-image generation.
## Intro
MNN is a highly efficient and lightweight deep learning framework. It supports inference and training of deep learning models and has industry-leading performance for inference and training on-device. At present, MNN has been integrated into more than 30 apps of Alibaba Inc, such as Taobao, Tmall, Youku, DingTalk, Xianyu, etc., covering more than 70 usage scenarios such as live broadcast, short video capture, search recommendation, product searching by image, interactive marketing, equity distribution, security risk control. In addition, MNN is also used on embedded devices, such as IoT.
MNN-LLM (./transformers/README.md) is a large language model runtime solution developed based on the MNN engine. The mission of this project is to deploy LLM models locally on everyone's platforms(Mobile Phone/PC/IOT). It supports popular large language models such as Qianwen, Baichuan, Zhipu, LLAMA, and others. MNN-LLM User guide (https://mnn-docs.readthedocs.io/en/latest/transformers/llm.html)
MNN-Diffusion (https://github.com/alibaba/MNN/tree/master/transformers/diffusion) is a stable diffusion model runtime solution developed based on the MNN engine. The mission of this project is to deploy stable diffusion models locally on everyone's platforms. MNN-Diffusion User guide (https://mnn-docs.readthedocs.io/en/latest/transformers/diffusion.html)
Inside Alibaba, MNN (https://mp.weixin.qq.com/s/5I1ISpx8lQqvCS8tGd6EJw) works as the basic module of the compute container in the Walle (https://mp.weixin.qq.com/s/qpeCETty0BqqNJV9CMJafA) System, the first end-to-end, general-purpose, and large-scale production system for device-cloud collaborative machine learning, which has been published in the top system conference OSDI’22. The key design principles of MNN and the extensive benchmark
```
