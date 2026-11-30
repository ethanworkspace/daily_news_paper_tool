# GitHub 專案 04：aavek/Aeolus-Ocean

- 日期：2026-11-30
- URL：https://github.com/aavek/Aeolus-Ocean
- 描述：An all-weather, day-and-night, collision avoidance simulator that can be implemented as a digital twin for the autonomous COLREG-compliant navigation of maritime vessels.
- Stars：69  |  Forks：5  |  Language：unknown
- License：BSD-3-Clause
- Topics：autonomous, autonomous-navigation, autonomous-vehicles, boat, collision-avoidance, colreg, computer-vision, graphics, jonswap, machine-learning, marine-robotics, ocean, reinforcement-learning, robotics, simulation, unity, unity3d, vessel, waves
- 更新時間：2026-11-29T20:54:54+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://arxiv.org/abs/2307.06688
- 品質分數：5/10 [no_language, paper_paired]

## 在做什麼
本專案提供一個全天候、日夜皆可的海上碰撞避障模擬器，作為無人船舶（USV）自主航行的數位雙胞胎，讓船隻在遵守海上碰撞規則（COLREGs）的前提下，以強化學習與物件偵測自動規劃航向、避開其他船艦、障礙物與陸地，並到達預設航點。目標使用者為海事機器人研究者、自導航演算法開發者以及需要驗證COLREG合規性的系統整合者，核心問題在於如何在複雜海況下實現可靠、法規遵從的自主避障。

## 技術
專案基於 Unity 引擎與 C# 實裝，使用 Unity ML-Agents 工具箱進行深度強化學習（PPO）與模仿學習訓練智慧代理；視覺偵測採用 YOLO-X 進行船艦偵測，並與模擬雷達資料融合；陸地透過簡化的聲納系統偵測；海況採用 Pierson‑Moskowitz、JONSWAP 或 TMA 波譜搭配 Hasselmann 方向性擴散函式；船體‑水互動與推進由自訂物理演算法處理；島嶼透過 Perlin 噪聲程序生成；整體資料流程為感測器 → 感知融合 → 代理決策 → 船體動力學 → 環境回饋。

## 架構
系統架構包含多個平行訓練環境（Environment Manager），每個環境內可容納多艘代理船隻（Agents Per Environment）；每艘船具備船體動力學模組、推進系統與航點生成器；感測層包括船載相機（YOLO-X）、模擬雷達與類聲納，分別輸出視覺與距離資料，經過資料融合後送至 ML-Agents 的觀察向量；代理根據觀測輸出舵機與油門控制，推進船體在海況（波譜、海流、風雨）下移動；環境回饋包含航點達標獎勵、碰撞與規則違反懲罰；使用者可透過主選單切換自主或手動控制，並調整天氣、光照與波譜參數；若啟用程序島嶼則在每個環境中心生成 Perlin 噪聲地形。由於僅有發行版二進位檔，原始碼細節未公開，上述架構推斷依據為 README 中描述的模組與參數。

## README 摘錄（節選）
```text
# Aeolus-Ocean
Aeolus Ocean - A simulation environment for the autonomous COLREG-compliant navigation of Unmanned Surface Vehicles using Deep Reinforcement Learning and Maritime Object Detection (http://arxiv.org/abs/2307.06688)
## Description
An all-weather, day-and-night, simulator that can be implemented as a digital twin for the autonomous navigation of maritime vessels as they attempt to reach waypoints while avoiding collisions with other vessels while respecting maritime collision regulations (COLREGs), obstacles and land.
The project consists of an ocean system (Beaufort 1-11) as well as physics algorithms that handle vessel-water interactions and propulsion. Each vessel has its own target acquisition systems. For Object Detection, cameras make use of YOLO-X (https://github.com/Megvii-BaseDetection/YOLOX) to visually locate other vessels on-screen and this data is fused with information extracted from a simulated radar system to detect all other vessels positional data in its environment. Land is detected with a simplified sonar-like system. The navigational guidance of each vessel is controlled by an intelligent Agent that has been trained (as single-agents in the proximity of other single-agents in multiple environments) over a range of different scenarios using Deep Reinforcement Learning (PPO) and Imitation Learning with Unity's Machine Learning Agents Toolkit (ML-Agents (https://github.com/Unity-Technologies/ml-agents)).
Currently, the project is available in binary form. It can be downloaded as a release (https://github.com/aavek/Aeolus-Ocean/releases/tag/v1.11). If there is enough interest in the current work, the source code may become available in the future.
## How to Run
Once you download the release (https://github.com/aavek/Aeolus-Ocean/releases/tag/v1.11), you can safely run the program with
[code block omitted]
. The binary is created directly from Unity's build settings, and Windows might ask you to trust it as it may come from an 'unknown publisher'.
By clicking on the "Simulation" tab in the main-menu you should be presented with the following setup menu.
### Simulation Setup
Each of the controllable setup parameters (default values shown) for the simulation are now described:
| **Environment Parameters** | Description |
| :---: | --- |
| Number of Environments | Number of environments agents will reach waypoints on. In the source code, this is used to train agents in parallel. |
| Agents Per Environment | Each environment will have this many agents in it. NOTE: (Number of Environments) x (Agents Per Environment) must not exceed 32. |
| Environment Spacing | Spacing in meters between consecutive environments. Environments are arranged so they fill, at maximum, a 4x4 grid. |
| Environment Enclosures | Whether to use walls that restrict travel between environments. In the source code, this can speed up training. |
| Ocean Current Factor | Slider that controls how strong ocean currents are in causing the vessel to drift off course. |
| Wave Spectrum | Choose a non-directional wave spectrum (Pierson-Moskowitz, JONSWAP or JONSWAP with Texel MARSEN ARSLOE (TMA) correction). In each case, we use the Hasselmann Directional Spreading function. |
| **Waypoint Parameters** | Description |
| :---: | --- |
| Waypoint Change Distance | Distance in meters to a waypoint that, when reached, causes a new waypoint to be spawned for the current Agent. |
| Show Waypoint Markers | Whether to show graphics for waypoint markers and navigational arrows. |
| Minimum Waypoint Spawn | Minimum distance beyond which a waypoint will spawn from the Environment center as a percentage of the Environment Spacing. This can exceed 1 if you want waypoints to extend beyond the current environment. |
| Maximum Waypoint Spawn | Maximum distance up to which a waypoint will spawn from the Environment center as a percentage of the Environment Spacing. This can exceed 1 for waypoints beyond the current environment. Must be larger than the minimu
```
