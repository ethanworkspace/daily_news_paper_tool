# GitHub 專案 03：Genesis-Embodied-AI/genesis-world

- 日期：2026-11-23
- URL：https://github.com/Genesis-Embodied-AI/genesis-world
- 描述：Simulation platform for general-purpose robotics & embodied AI learning.
- Stars：0  |  Forks：2930  |  Language：Python
- License：Apache-2.0
- Topics：- 更新時間：2026-11-22T14:33:30+00:00
- 更新時間：2026-11-22T14:33:30+00:00
- 論文層級：未對應論文
- 配對論文：- 品質分數：9/10 [implementation_signals]
- 品質分數：0/10 [implementation_signals]

## 在做什麼
Genesis World 是一個通用機器人與具身 AI 學習的模擬平台，旨在為研究人員與開發者提供統一的多物理引擎、照片級渲染器與跨平台編譯器，透過 Pythonic 介面實現從單機 GPU 到資料中心規模的可擴展仿真，解決 Embodied AI 實驗中對真實感物理互動、高效渲染與硬體移植性的需求。

## 技術
技術重點包括以 Python 為主要介面語言，內建統一多物理引擎支援 Rigid、FEM、MPM、Particle（PBD/SPH）、uipc 及 SAP 求解器；提供三種渲染路徑：自研 Nyx 渲染器、DSL 雷射追蹤器 Luisa 與 Pyrender 光柵化器；跨平台編譯器 Quadrants 可將 Python 內核降級至 CUDA、AMD ROCm、Apple Metal、Vulkan、x86 與 ARM64，並具備自動微分、GPU 圖形與快取機制。依賴 PyTorch，可選擇安裝 pyuipc（IPC）與 gs-nyx（Nyx）等外掛。

## 架構
架構分為四層：最上層為 Simulation Interface，提供資產解析（URDF、MJCF、OBJ、GLB、USD 等）、實體存取、控制器、感測器、平行/異質環境及內建 GUI；其次是 Physics 層，統一多物理求解器共享同一場景與狀態；第三層為 Render 層，將 Nyx、Luisa、Pyrender 作為相機感測器提供畫面輸出；最底層為 Compiler 層，Quadrants 負責將 Python 內核編譯至目標硬體後端，執行時資料流為：使用者透過 API 建立場景 → Physics 計算狀態變化 → Renderer 產生影像 → 若啟用編譯則由 Quadrants 加速核心運算。此設計使得同一程式可在筆電 GPU 或資料中心 GPU 上運行，且易於閱讀、擴充與嵌入研究代碼。

## README 摘錄（節選）
```text
# Genesis World
(https://pypi.org/project/genesis-world/)
(https://pepy.tech/projects/genesis-world)
(https://genesis-world.readthedocs.io/en/latest/)
(https://github.com/Genesis-Embodied-AI/genesis-world/issues)
(https://github.com/Genesis-Embodied-AI/genesis-world/discussions)
** Genesis World** is a simulation platform for physical AI developments. It combines a unified multi-physics engine, a photo-realistic renderer (Nyx (https://github.com/Genesis-Embodied-AI/genesis-nyx)), and a cross-platform compiler (Quadrants (https://github.com/Genesis-Embodied-AI/quadrants)) behind a Pythonic simulation interface. Genesis World is designed to scale from a single laptop kernel to datacenter-grade GPUs, while remaining easy to read, extend, and embed in research code.
It was previously named **Genesis** and started as an academic project since Dec 2024, and its development is now officially supported by Genesis AI (https://www.genesis.ai/).
For more technical details, refer to our blog post (https://genesis.ai/blog/the-role-of-simulation-in-scalable-robotics-genesis-world-10-and-the-path-forward).
```
