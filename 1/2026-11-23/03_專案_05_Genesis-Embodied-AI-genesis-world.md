# GitHub 專案 05：Genesis-Embodied-AI/genesis-world

- 日期：2026-11-23
- URL：https://github.com/Genesis-Embodied-AI/genesis-world
- 描述：Simulation platform for general-purpose robotics & embodied AI learning.
- Stars：30289  |  Forks：2930  |  Language：Python
- License：Apache-2.0
- Topics：
- 更新時間：2026-11-22T14:33:30+00:00
- 配對論文：
- 品質分數：9/10 [implementation_signals]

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
## Table of Contents
1. What is Genesis World? (#what-is-genesis-world)
2. Catalogue (#catalogue)
3. Quick Installation (#quick-installation)
4. Contribution (#contributing-to-genesis)
5. Support (#support)
6. License and Acknowledgments (#license-and-acknowledgments)
7. Citation (#citation)
## What is Genesis World?
Genesis World occupies the four layers inside the dashed box. Above sits whatever you build (robotics environments, ML pipelines, data generation, agentic simulation); below sits whatever compute backend you have.
- **Simulation Interface** — the user-facing API: asset parsing (URDF, MJCF, OBJ, GLB, USD, …), entity accessors, controllers, sensors, parallel and heterogeneous environments, and a built-in GUI.
- **Physics** — a unified multi-physics engine integrating Rigid, FEM, MPM, Particle (PBD / SPH), uipc (https://github.com/spiriMirror/libuipc), an explicit coupler, and SAP, all sharing one scene and one state.
- **Render** — three rendering paths plug in as camera sensors: **Nyx (https://github.com/Genesis-Embodied-AI/genesis-nyx)** (our in-house renderer designed for robotics), Luisa (DSL ray tracer), and Pyrender (rasterizer).
- **Compiler** — **Quadrants (https://github.com/Genesis-Embodied-AI/quadrants)** lowers Python kernel code to CUDA, AMD ROCm, Apple Metal, Vulkan, x86, and ARM64. It carries Genesis's autodiff, GPU graphs, and fastcache machinery.
** Eden (https://github.com/embodied-ai-nexus/Eden)** is one example of the application layer: a robot-learning framework built on Genesis World.
### Documentation
- Genesis World (https://genesis-world.readthedocs.io/en/latest/)
- Quadrants (https://genesis-embodied-ai.github.io/quadrants/index.html)
- Nyx (https://genesis-embodied-ai.github.io/genesis-nyx/latest/)
## Catalogue
Three sections, mirroring the Genesis layers that ship runnable demos: **Physics** (solvers and multi-solver coupling), **Rendering** (in-repo camera setups plus the Nyx walkthroughs hosted in genesis-nyx (https://github.com/Genesis-Embodied-AI/genesis-nyx)), and **Simulation Interface** (sensors, GUI, controllers, parallel/heterogeneous envs, and tutorials). Most scripts run end-to-end after `pip install -e ".[dev]"`; demos that depend on optional backends (e.g. the IPC and Nyx examples) need the extras listed in Optional extras (#optional-extras).
### Physics
| | | |
|---|---|---|
| Rigid: franka cube (./examples/rigid/franka_cube.py) | Rigid: collision tower (./examples/collision/tower.py) | Rigid: contype (./examples/collision/contype.py) |
| | | |
| FEM: hard & soft constraint (./examples/deformable/fem_hard_and_soft_constraint.py) | MPM: tutorial (./examples/tutorials/mpm.py) | MPM: sand wheel (./examples/coupling/sand_wheel.py) |
| | | |
| SPH: rigid (./examples/coupling/sph_rigid.py) | SPH: + MPM (./examples/coupling/sph_mpm.py) | PBD: liquid (./examples/deformable/pbd_liquid.py) |
| | |
```
