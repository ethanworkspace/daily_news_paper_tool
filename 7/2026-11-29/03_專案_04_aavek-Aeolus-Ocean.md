# GitHub 專案 04：aavek/Aeolus-Ocean

- 日期：2026-11-29
- URL：https://github.com/aavek/Aeolus-Ocean
- 描述：An all-weather, day-and-night, collision avoidance simulator that can be implemented as a digital twin for the autonomous COLREG-compliant navigation of maritime vessels.
- Stars：68  |  Forks：5  |  Language：unknown
- License：BSD-3-Clause
- Topics：autonomous, autonomous-navigation, autonomous-vehicles, boat, collision-avoidance, colreg, computer-vision, graphics, jonswap, machine-learning, marine-robotics, ocean, reinforcement-learning, robotics, simulation, unity, unity3d, vessel, waves
- 更新時間：2026-11-27T06:39:42+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://arxiv.org/abs/2307.06688
- 品質分數：5/10 [no_language, paper_paired]

## 在做什麼
Aeolus-Ocean 提供全天候、日夜皆可的碰撞避障模擬器，可作為數位雙胞胎，支援無人船舶在遵守 COLREG 航行規則下自主導航至航點。目標使用者為海事機器人研究者與自導航系統開發者，核心問題在於如何結合深度強化學習與船舶目標偵測，在複雜海況、能見度低及多船互動環境中實現安全、合規的自主航行。

## 技術
專案基於 Unity 引擎與 ML-Agents 工具箱，使用近端策略優化（PPO）進行深度強化學習，並結合模仿學習訓練智能體。視覺偵測採用 YOLO-X 進行船舶辨識，資料再融合自模擬雷達與簡化聲納（陸地偵測）資訊。海洋環境包含 Beaufort 1-11 海流、波譜（Pierson‑Moskowitz、JONSWAP、TMA）以及船體‑水互動與推進物理模型。

## 架構
系統由以下模組組成：(1) 海洋與環境模擬器，產生波浪、海流、風雨及程序化島嶼（Perlin 噪聲）；(2) 船艦物理與推進模組，處理船體‑水互動、舵機與推進器輸出；(3) 感測器套件，包括搭載 YOLO-X 的相機、模擬雷達與簡化聲納，提供周圍船舶與陸地位置；(4) 智能體代理（ML-Agents PPO），根據感測輸出與航點資訊產生舵機與油門指令；(5) 航點管理與導航規則檢查（COLREG）模組；(6) 渲染與使用者介面，顯示航點標誌、天氣切換及手動控制切換。訓練時可啟用多環境並行（Number of Environments × Agents Per Environment ≤ 32）以加速學習。由於目前僅提供二進位發行版，架構描述依據 README 中可見的模組與資料流推斷。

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
