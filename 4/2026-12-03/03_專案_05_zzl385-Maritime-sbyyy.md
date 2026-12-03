# GitHub 專案 05：zzl385/Maritime-sbyyy

- 日期：2026-12-03
- URL：https://github.com/zzl385/Maritime-sbyyy
- 描述：Joint Computation Offloading and Resource Allocation for Maritime MEC via UAV-Vessel Cooperation using HASAC Algorithm
- Stars：10  |  Forks：0  |  Language：unknown
- License：
- Topics：
- 更新時間：2026-11-30T13:45:03+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：3/10 [no_language]

## 在做什麼
本專案實作 HASAC（Heterogeneous-Agent Soft Actor‑Critic）演算法，針對海上移動邊緣計算（Maritime MEC）環境中的計算卸載與資源分配問題進行研究。目標使用者為從事海洋物聯網（MIoT）應用、無人機與船舶協同邊緣運算的研究者與工程師。核心問題在於如何在具有不確定通道條件、計算資源受限的自主飛行載具（AAV）與具備強大計算能力的船舶之間，協調任務卸載決策、頻寬與計算資源分配，以最小化任務延遲同時保證隊列穩定。

## 技術
專案主要使用 Python 實作，基於 HARL（Hierarchical Agent Reinforcement Learning）框架進行多智能體強化學習。核心演算法為 HASAC，屬於離策略的異智能體 Soft Actor‑Critic，能處理 AAV 船舶兩種異質智能體的協調。此外，結合 Lyapunov 優化進行隊列管理，引入基於海事通訊標準的路徑損耗模型來估算傳輸速率，並採用 Drift‑Plus‑Penalty 獎勵函數來同時最小化任務延遲與隊列穩定懲罰。實作過程中會使用常見的深度學習庫（如 PyTorch）來訓練策略網路與價值網路，但具體庫版本未在 README 中說明。

## 架構
由於 README 未提供詳細的程式碼目錄或模組劃分，架構描述僅基於文件中所述的元件與資料流。系統由三類實體組成：產生計算任務的 MIoT 裝置、作為邊緣伺服器的 AAV（具備有限運算能力）以及作為強大計算節點的船舶。AAV 船舶作為異質智能體，透過 HASAC 演算法觀察狀態（包括任務隊列長度、通道狀態、資源占用）並產生離線的動作（卸載決策、頻寬分配、計算資源分配）。Lyapunov 優化模塊負責更新虛擬隊列以確保穩定性，而通道模型則根據 maritime 路徑損耗計算即時傳輸速率。獎勵函數結合 Drift‑Plus‑Penalty 原則，將延遲最小化與隊列懲罰結合，驅動智能體學習最佳政策。訓練流程採用離線經驗回放，經驗由環境互動產生，存放於回放緩衝區後供 SAC 更新使用。由於原始碼結構未在 README 中列出，以上描述屬於對文件所述功能的合理推斷，但細部模組（如網路結構、訓練迴圈具體實作）無法從 README 直接確認。

## README 摘錄（節選）
```text
# Maritime MEC via HASAC
** Joint Computation Offloading and Resource Allocation for Uncertain Maritime MEC via Cooperation of AAVs and Vessels**
This repository implements the HASAC (Heterogeneous-Agent Soft Actor-Critic) algorithm for maritime mobile edge computing, based on the HARL framework.
## Overview
This project addresses computation offloading and resource allocation in maritime MEC environments with:
- **MIoT Devices**: Maritime IoT devices generating computation tasks
- **AAVs**: Autonomous Aerial Vehicles as edge servers with limited computing power
- **Vessels**: Ships with powerful computing capabilities
The system uses heterogeneous-agent reinforcement learning where AAVs and Vessels are decision-making agents.
## Key Features
- **HASAC Algorithm**: Off-policy heterogeneous-agent SAC for multi-agent coordination
- **Lyapunov Optimization**: Queue management with stability guarantees
- **Realistic Channel Model**: Path loss and transmission rate based on maritime communication standards
- **Drift-Plus-Penalty Reward**: Balances task delay minimization and queue stability
## Installation
[code block omitted]
## Quick Start
[code block omitted]
## Citation
If you find this code useful, please cite our paper:
[code block omitted]
## Acknowledgments
Based on the HARL (https://github.com/PKU-MARL/HARL) framework.
## License
MIT License
```
