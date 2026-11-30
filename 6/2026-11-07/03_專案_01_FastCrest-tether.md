# GitHub 專案 01：FastCrest/tether

- 日期：2026-11-07
- URL：https://github.com/FastCrest/tether
- 描述：FastCrest Tether: the OSS edge-to-cloud AI deploy CLI. Optimize, verify, deploy across Jetson, RTX, Apple Silicon, AMD. Hybrid edge-cloud inference with parity certs.
- Stars：0  |  Forks：20  |  Language：Python
- License：NOASSERTION
- Topics：cli, deployment, edge-ai, edge-cloud, fastcrest, groot, inference, jetson, onnx, pi0, python, robot-learning, robotics, smolvla, tensorrt, tether, vision-language-action, vla
- 更新時間：2026-11-01T01:06:22+00:00
- 論文層級：未對應論文
- 配對論文：- 品質分數：8/10 [implementation_signals]
- 品質分數：0/10 [implementation_signals]

## 在做什麼
FastCrest Tether 是一個開源的邊緣‑到‑雲端 AI 部署命令列工具，專注於視覺‑語言‑動作（VLA）機器人政策的驗證與推論。它提供跨 Jetson、RTX、Apple Silicon 與 AMD 平台的一致 ONNX 匯出、混合邊緣‑雲端推論以及 parity 證書，讓使用者能確認政策在實際硬體上是否安全前進。

## 技術
Tether 以 Python 3.10+ 為基礎，使用 ONNX 作為模型中介格式，並依賴 ONNX Runtime 包含 CUDAExecutionProvider 與 TensorRTExecutionProvider（透過 fastcrest‑tensor[serve,gpu] extra），可選擇 Triton fast kernels（[fast‑kernels] extra）或 ZMQ 傳輸（[serve] extra）進行低延遲機器人通訊。模型匯出階段支援 monolithic ONNX、外部權重資料（.onnx + .onnx_data）、safetensors 直接載入以及動態快取相容的 transformers 5.x。CLI 包含 install、serve、connect、go、chat 等子命令，並透過 Doctor 進行硬體與庫路徑偵測。

## 架構
Tether 的架構圍繞 CLI 入口與模型匯出、驗證、服務三層。首先，使用者透過 `tether install` 依硬體自動選擇對應的 extra（onnx、gpu、serve 等）完成環境與依賴安裝。接著，`tether go`（或 `tether serve`）呼叫對應的 VLA 匯出器（pi0、smolvla、gr00t）將 PyTorch policy 轉換為 monolithic ONNX，必要時附加外部權重資料並執行 parity 檢查（cos = 1.000000、max_abs 殘差）。匯出後，模型可經由 `tether serve` 以 HTTP 或 ZMQ 方式啟動推論服務，後端使用 ONNX Runtime，依 extra 選擇 CUDA、TensorRT 或 Triton 執行提供者；`tether connect` 提供狀態查詢與證書產生，`tether chat` 則封裝 CLI 為互動式對話。整個流程中，Doctor 模組負責偵測庫路徑、執行提供者載入與版本相容性，確保部署前的硬體適配與效能基準。

## README 摘錄（節選）
```text
# Tether
> by FastCrest (https://fastcrest.com) — deployment infrastructure for vision-language-action models.
(https://pypi.org/project/fastcrest-tether/)
(https://pypi.org/project/fastcrest-tether/)
(https://github.com/FastCrest/tether/blob/main/LICENSE)
(https://pypi.org/project/fastcrest-tether/)
** Deployment confidence for VLA robot policies** — Tether answers one production question: can this policy safely move forward?
** Verified parity across ALL four major open VLAs.** Tether's monolithic ONNX export matches the reference PyTorch policy to **cos = +1.000000** end-to-end on SmolVLA, pi0, pi0.5 (canonical 10-step flow-matching unrolled) and GR00T N1.6 (canonical 4-step DDIM loop external to the ONNX). Per-model first-action max_abs: SmolVLA 5.96e-07, pi0 2.09e-07, pi0.5 2.38e-07, GR00T 8.34e-07 — all at machine precision, shared seeded inputs. Full claim ledger in reflex_context/measured_numbers.md (reflex_context/measured_numbers.md).
The public workflow is intentionally small:
[code block omitted]
Everything else in the CLI feeds evidence into that answer.
```
