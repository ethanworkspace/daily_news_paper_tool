# GitHub 專案 02：aavek/Aeolus-Ocean

- 日期：2026-11-28
- URL：https://github.com/aavek/Aeolus-Ocean
- 描述：An all-weather, day-and-night, collision avoidance simulator that can be implemented as a digital twin for the autonomous COLREG-compliant navigation of maritime vessels.
- Stars：0  |  Forks：5  |  Language：unknown
- License：BSD-3-Clause
- Topics：autonomous, autonomous-navigation, autonomous-vehicles, boat, collision-avoidance, colreg, computer-vision, graphics, jonswap, machine-learning, marine-robotics, ocean, reinforcement-learning, robotics, simulation, unity, unity3d, vessel, waves
- 更新時間：2026-11-27T06:39:42+00:00
- 論文層級：未對應論文（海事）
- 配對論文：https://arxiv.org/abs/2307.06688
- 品質分數：0/10 [no_language, paper_paired]

## 在做什麼
Aeolus-Ocean 是一個以 Unity 為基礎的海洋模擬環境，專為無人船舶（USV）在各種天候與光照條件下執行符合 COLREG 的自主航行與碰撞避讓而設計。使用深度強化學習（PPO）與模仿學習訓練智慧代理，結合 YOLO‑X 視覺偵測與模擬雷達，提供可作為數位雙胞胎的平台，讓船舶在航向航點時遵守海事規則、避開其他船艦、障礙物與陸地。

## 技術
專案使用 Unity 引擎與 C# 開發模擬環境，透過 Unity ML-Agents Toolkit 實作深度強化學習（PPO）與模仿學習訓練流程。視覺偵測採用 YOLO‑X（Megvii-BaseDetection/YOLOX）進行船舶偵測，並結合模擬雷達資料；海洋環境則以 JONSWAP、Pierson-Moskowitz 或 TMA 修正的波譜模型產生波浪，並搭配 Beaufort 1‑11 風級與海流模擬。陸地透過簡化的聲納類似系統與 Perlin Noise 生成的程序島嶼來表示。資料流程為：相機影像 → YOLO‑X 偵測 → 與雷達融合 → 代理觀測 → PPO 政策網路輸出舵機/推進指令 → Unity 物理引擎更新船體動態。

## 架構
系統主要分為四個模組：(1) 環境模擬器（Unity 場景），負責產生海浪（JONSWAP/Pierson-Moskowitz/TMA）、海流、風級、陸地（Perlin Noise 島嶼）與簡化聲納；(2) 感測器模組，包含船艦相機輸出給 YOLO‑X 進行目標偵測、模擬雷達產生方位與距離資料，以及聲納偵測陸地；(3) 代理觀測與決策模組，將視覺與雷達融合後的向量作為觀測輸入喂給 PPO 政策網路（ML-Agents），輸出舵角與推進指令；(4) 動力學與碰撞模組，利用 Unity 物理引擎計算船體受水力、推進力與環境力的作用，同時依據 COLREG 規則檢測並施加避讓行為。資料流程為：環境產生 → 感測器讀取 → 代理觀測 → 政策推論 → 指令送入船體 → 物理更新 → 回饋給環境。若使用者切換至手動模式，則鍵盤輸入直接覆寫代理指令。

## README 摘錄（節選）
```text
# Aeolus-Ocean
Aeolus Ocean - A simulation environment for the autonomous COLREG-compliant navigation of Unmanned Surface Vehicles using Deep Reinforcement Learning and Maritime Object Detection (http://arxiv.org/abs/2307.06688)
```
