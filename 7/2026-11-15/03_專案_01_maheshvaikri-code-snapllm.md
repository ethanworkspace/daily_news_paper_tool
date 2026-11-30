# GitHub 專案 01：maheshvaikri-code/snapllm

- 日期：2026-11-15
- URL：https://github.com/maheshvaikri-code/snapllm
- 描述：🔥 Alternative to Ollama — multi-model serving with sub-ms model switching · CPU-only 20B inference for Edge AI · llama.cpp + stablediffusion.cpp
- Stars：0  |  Forks：4  |  Language：C++
- License：NOASSERTION
- Topics：agentic-ai, cpu-inference, edge-ai, llm, llm-inference, llm-serving, llm-tools, local-llm, model-serving, multi-model, multimodal, ollama-alternative
- 更新時間：2026-11-15T09:35:12+00:00
- 論文層級：未對應論文
- 配對論文：https://doi.org/10.32388/7mldm5
- 品質分數：0/10 [paper_paired, implementation_signals]

## 在做什麼
SnapLLM 是一個基於 llama.cpp 與 stable-diffusion.cpp 的本地推理引擎，提供多模型同時載入與毫秒級切換的服務，作為 Ollama 的替代方案。它面向需要在邊緣設備或桌面上運行大型語言模型、視覺語言模型與擴散模型的開發者與研究者，解決單一模型常駐時頻繁重載權重導致延遲高的問題，透過常駐模型選擇與 KV cache 持續化實現低延遲推理。

## 技術
SnapLLM 使用 C++ 核心，整合 llama.cpp 進行 LLM 推理與 stable-diffusion.cpp 進行圖像生成，支援 GGUF 量化模型、Gemma 3 Vision、Qwen‑VL、LLaVA 等視覺模型以及 Stable Diffusion 1.5/SDXL/SD3/FLUX 等擴散模型。桌面端採用 React + Vite 構建 UI，Node.js 為開發依賴，透過 CMake 編譯，提供 OpenAI 相容 REST API，並實作 GPU/CPU 混合層分配、vPID 模型快取與 KV cache 持續化。

## 架構
架構分為後端服務與桌面應用兩大部分。後端以 C++ 實作的 SnapLLM Server 負責模型載入、切換與推理，採用 vPID（Virtual Processing‑In‑Disk）架構：L1 模型快取保存模型工作區與引擎管理資料，L2 內容快取持久化 KV cache 並以哈希索引進行快速查詢。記憶分層包括 HOT（GPU VRAM）、WARM（CPU RAM）與 COLD（SSD），模型依可用資源自動分派。桌面端由 React/Vite 構建的 UI 透過 WebSocket 或 REST 與後端溝通，提供模型管理、對話、圖像生成與視覺分析等功能。資料流程為：使用者透過 API 或 UI 載入模型 → 模型放入對應記憶層 → 透過 /switch 端點選擇已載入模型（無需重載權重） → 進行文字、視覺或圖像生成，同時可透過 context API 進行 KV cache 預計算與索引查詢。

## README 摘錄（節選）
```text
Local Multi-Model LLM Inference with Desktop UI, CLI & API
Preprint Paper Link (https://doi.org/10.32388/7MLDM5)
🤩 Star this repository - It helps others discover SnapLLM 🤩
Features |
Installation |
Quick Start |
API Reference |
Architecture |
Demo Videos |
Contributing |
Sponsors
Developed by Mahesh Vaikri
---
```
