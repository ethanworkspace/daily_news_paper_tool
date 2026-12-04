# GitHub 專案 05：kavindagehan/asv-autonomous-docking-and-path-tracking

- 日期：2026-12-04
- URL：https://github.com/kavindagehan/asv-autonomous-docking-and-path-tracking
- 描述：A complete Guidance, Navigation, and Control (GNC) framework for WAM-V Autonomous Surface Vessels using MATLAB/Simulink, ROS 2, and Gazebo (VRX) for adaptive path tracking and autonomous docking.
- Stars：27  |  Forks：3  |  Language：MATLAB
- License：MIT
- Topics：asv, autonomous-docking, autonomous-surface-vessel, control-systems, gazebo, gnc, marine-robotics, matlab, path-tracking, ros2-jazzy, simulink, usv, vrx, wam-v
- 更新時間：2026-10-29T14:17:11+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：6/10 [implementation_signals, stale_backfill]

## 在做什麼
A complete Guidance, Navigation, and Control (GNC) framework for WAM-V Autonomous Surface Vessels using MATLAB/Simulink, ROS 2, and Gazebo (VRX) for adaptive path tracking and autonomous docking.
# 🚤 Autonomous ASV Docking and Path Tracking
### MATLAB / Simulink + ROS 2 + Gazebo (VRX)
(https://docs.ros.org/en/jazzy/)
(https://www.mathworks.com/products/matlab.html)
(https://www.mathworks.com/products/simulink.html)
(https://gazebosim.org/)
(https://ubuntu.com/)
(https://github.com/osrf/vrx)
A complete **Guidance, Navigation, and Control (GNC)** framework for a **WAM‑V Catamaran Autonomous Surface Vessel (ASV)** validated in the **VRX (Virtual RobotX)** high‑fidelity simulation environment.
This project integrates:
- 3‑DOF vessel dynamics modeling
- Adaptive Circular Line‑of‑Sight (LOS) guidance
- PD‑based heading control
- Surge velocity regulation
- Differential thrust mixing (twin

主要語言：MATLAB；Topics：asv, autonomous-docking, autonomous-surface-vessel, control-systems, gazebo, gnc, marine-robotics, matlab；Stars：27；License：MIT

## 技術
- **Adaptive Circular LOS Guidance**
Continuous path progression without waypoint switching spikes.
- **Smooth Differential Thrust Profile**
Eliminates saw‑tooth RPM oscillations caused by discrete waypoint jumps.
- **Distance‑Based Docking Deceleration**
Square‑root velocity shaping for precise, zero‑overshoot stopping.
- **Turn‑Then‑Go Strategy**
Reduces surge speed during large heading errors for safe maneuvering.
- **Real‑Time Simulink ↔ ROS 2 Integration**
Live GPS and IMU feedback from Gazebo with real‑time thrust publishing.
---

## 架構
[code block omitted]

## README 摘錄（節選）
```text
# 🚤 Autonomous ASV Docking and Path Tracking
### MATLAB / Simulink + ROS 2 + Gazebo (VRX)
(https://docs.ros.org/en/jazzy/)
(https://www.mathworks.com/products/matlab.html)
(https://www.mathworks.com/products/simulink.html)
(https://gazebosim.org/)
(https://ubuntu.com/)
(https://github.com/osrf/vrx)
A complete **Guidance, Navigation, and Control (GNC)** framework for a **WAM‑V Catamaran Autonomous Surface Vessel (ASV)** validated in the **VRX (Virtual RobotX)** high‑fidelity simulation environment.
This project integrates:
- 3‑DOF vessel dynamics modeling
- Adaptive Circular Line‑of‑Sight (LOS) guidance
- PD‑based heading control
- Surge velocity regulation
- Differential thrust mixing (twin thrusters)
- Real‑time ROS 2 communication
- Precision autonomous docking strategy
✅ Smooth path tracking and **zero‑overshoot docking** without RPM discontinuities.
--- 
## 🎥 Simulation Demonstration (2 min)
This demonstration showcases:
- Adaptive Circular LOS path tracking
- Smooth differential thrust control
- Turn-then-go heading stabilization
- Precision zero-overshoot docking
(https://youtu.be/4Yd8zjS9JaY)
▶ Click the image above to watch the full VRX simulation on YouTube.
--- 
## 📌 Table of Contents
- Key Features (#-key-features)
- System Architecture (#-system-architecture)
- Performance Improvements (#-performance-improvements)
- System Requirements (#-system-requirements)
- Repository Layout (#-repository-layout)
- Installation & Setup (#-installation--setup)
- Execution Order (#-execution-order)
- ROS Interface (#-ros-interface)
- Notes (#-notes)
- Author (#-author)
- License (#-license)
--- 
## ✨ Key Features
- **Adaptive Circular LOS Guidance**
Continuous path progression without waypoint switching spikes.
- **Smooth Differential Thrust Profile**
Eliminates saw‑tooth RPM oscillations caused by discrete waypoint jumps.
- **Distance‑Based Docking Deceleration**
Square‑root velocity shaping for precise, zero‑overshoot stopping.
- **Turn‑Then‑Go Strategy**
Reduces surge speed during large heading errors for safe maneuvering.
- **Real‑Time Simulink ↔ ROS 2 Integration**
Live GPS and IMU feedback from Gazebo with real‑time thrust publishing.
--- 
## 🧠 System Architecture
[code block omitted]
### Control Design Highlights
- Continuous spline‑based path tracking
- Adaptive lookahead radius near docking zone
- Heading latch for final approach stability
- Differential thrust control for twin‑hull propulsion
--- 
## 🛠 System Requirements
### 🖥 Operating System
- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Gazebo Harmonic
- VRX Simulator (`vrx_gz`)
https://github.com/osrf/vrx
--- 
## 📦 MATLAB / Simulink Requirements
This project was developed and validated using:
- **MATLAB R2025b Update 3**
- **Simulink (R2025b)**
#### 🔧 Required Toolboxes
All toolboxes below are **actively used within the Simulink model** and required for full functionality:
- Aerospace Blockset
- Aerospace Toolbox
- Automated Driving Toolbox
- Computer Vision Toolbox
- Control System Toolbox
- Image Processing Toolbox
- ROS Toolbox (ROS 2 interface)
- Simulink Control Design
> ⚠️ Missing toolboxes may cause unresolved block errors or simulation failures.
#### 🔍 Verify Installed Toolboxes
Run inside MATLAB:
[code block omitted]
Ensure all required toolboxes appear before running the model.
--- 
## 📂 Repository Layout
Your modified VRX world file is version‑controlled inside this repository at:
[code block omitted]
Recommended structure:
[code block omitted]
--- 
## 🚀 Installation & Setup
### 1️⃣ Install VRX (Mandatory)
Follow official instructions:
https://github.com/osrf/vrx
--- 
### 2️⃣ Clone This Repository
[code block omitted]
--- 
### 3️⃣ Source ROS 2 (and VRX workspace if applicable)
[code block omitted]
If VRX was built in a workspace:
[code block omitted]
--- 
### 4️⃣ Replace VRX `sydney_regatta.sdf` (REQUIRED — do this BEFORE MATLAB)
This project depends on a modified `sydney_regatta.sdf` that contains the marker tags:
[code block omitted]
These tags are required for **
```
