# GitHub 專案 02：loongOpen/Unity-RL-Playground

- 日期：2026-11-24
- URL：https://github.com/loongOpen/Unity-RL-Playground
- 描述：Reinforcement Learning & Robot Simulation & Embodied Intelligence
- Stars：338  |  Forks：59  |  Language：C#
- License：Apache-2.0
- Topics：
- 更新時間：2026-11-24T06:35:36+00:00
- 論文層級：未對應論文
- 配對論文：https://arxiv.org/abs/2503.05146
- 品質分數：9/10 [paper_paired, implementation_signals]

## 在做什麼
Reinforcement Learning & Robot Simulation & Embodied Intelligence
# “格物”具身智能仿真平台 (English (README_en.md) | 中文 (README.md))
# 
# 
| 格物2.0 (https://www.bilibili.com/video/BV1iJbSz9Eem/) | 具身智能小镇 (https://www.bilibili.com/video/BV1T7jBzVEZV/) |
| --- | --- |
| | |
| 机器人之舞 (https://www.bilibili.com/video/BV1WJywBWEnq/) | 机器人之家 ( https://www.bilibili.com/video/BV1o5yAB1E8R/) |
| --- | --- |
| | |
--- 
“格物”是由国家地方共建人形机器人创新中心、上海大学、清华大学联合推出的具身智能仿真训练平台。该项目基于Unity构建，旨在为研究人员和普通大众提供一个高效且友好的强化学习开发环境，适用于各类机器人。[ 格物平台微信交流群 ]
** 开放原子大赛：用格物平台实现机器人1v1踢足球 (https://competition.atomgit.com/competitionInfo?id=2722363746f99a7d49c7ca5ee280194a#heading-0-0)，火热报名中**
赛题场景在Assets/Competition目录下，提供了两套例程，TinkerPlay1、TinkerTrain1为基础版，TinkerPlay2、TinkerTrain2为升级版，参赛者需在例程基础上实现机器人自主踢球、摔倒爬起
双

主要語言：C#；Stars：338；License：Apache-2.0

## 技術
适用于Windows、Linux、MacOS等操作系统，Mac-Silicon补充说明 (macos-setup-Silicon.md)，Mac-Intelcore补充说明 (macos-setup-Intelcore.md)
注：格物平台对电脑配置无特殊要求，普通笔记本电脑均可运行，无独立显卡也可训练，训练速度主要取决于CPU

## 架構
README 主要結構：“格物”具身智能仿真平台 (English (README_en.md) | 中文 (README.md)) → # → 相关论文 → 使用说明 → 一、仿真环境安装 → 机器人总动员例程 → 复杂地形例程 → 机器人足球赛例程 → 动作重映射与模仿学习例程 → 移动操作例程 → 逆运动学例程 → 遥操作及数据采集例程

相關論文/文件：https://arxiv.org/abs/2503.05146
https://arxiv.org/abs/2309.09167

## README 摘錄（節選）
```text
# “格物”具身智能仿真平台 (English (README_en.md) | 中文 (README.md))
# 
# 
| 格物2.0 (https://www.bilibili.com/video/BV1iJbSz9Eem/) | 具身智能小镇 (https://www.bilibili.com/video/BV1T7jBzVEZV/) |
| --- | --- |
| | |
| 机器人之舞 (https://www.bilibili.com/video/BV1WJywBWEnq/) | 机器人之家 ( https://www.bilibili.com/video/BV1o5yAB1E8R/) |
| --- | --- |
| | |
--- 
“格物”是由国家地方共建人形机器人创新中心、上海大学、清华大学联合推出的具身智能仿真训练平台。该项目基于Unity构建，旨在为研究人员和普通大众提供一个高效且友好的强化学习开发环境，适用于各类机器人。[ 格物平台微信交流群 ]
** 开放原子大赛：用格物平台实现机器人1v1踢足球 (https://competition.atomgit.com/competitionInfo?id=2722363746f99a7d49c7ca5ee280194a#heading-0-0)，火热报名中**
赛题场景在Assets/Competition目录下，提供了两套例程，TinkerPlay1、TinkerTrain1为基础版，TinkerPlay2、TinkerTrain2为升级版，参赛者需在例程基础上实现机器人自主踢球、摔倒爬起
双击TinkerPlay1/2打开进入Tinker足球赛，预设为双人对战模式，一人通过键盘上的WASD键控制行走方向、左ctrl键复位机器人，另一人通过键盘上的上下左右键控制行走方向、右ctrl键复位机器人，空格键复位足球
TinkerTrain1/2为对应的强化学习训练场景，直接训练即可得到TinkerPlay1/2所使用的onnx神经网络
** 使用教程（持续更新）**
- 1. Gewu按钮使用教程 (https://www.bilibili.com/video/BV1dWkSBMEyv/)
- 2. 使用课程学习训练机器人摔倒起身和爬楼梯（开放原子大赛培训） (https://www.bilibili.com/video/BV1pmkfBCE6D/)
- 3. 通过逆运动学实现机器人插花 (https://www.bilibili.com/video/BV1em28BREE1/?share_source=copy_web&vd_source=07ead69a6b495f5d6b0708f7329d7cb6)
** 平台更新日志**
- **格物3.0（进行中）**
VR遥操作（100%）、大模型控制机器人（100%）、高保真场景生成（50%）、Mujoco引擎嵌入（30%）、 动作生成（20%）、机器人学导论&具身智能前沿教学（30%）
- **2025.8.14，格物2.0（Gewu Playground 2.0）代码发布**
采用Unity2022（兼容团结引擎），集成主界面UI，行走、导航、操作全覆盖，提供免安装版 (https://pan.baidu.com/s/1HFQvqdZcPr0HI1gCn6BGFg?pwd=adnq)体验
- **2025.7.17，添加ROS2插件及Sim2Real例程(Go2)**
- **2025.7.01，添加机器人动画例程**
- **2025.6.29，添加人形机器人通用移动操作例程**
- **2025.6.23，添加模仿学习例程，让机器人学会跳舞**
- **2025.5.28，上线机器人乐园和清明上河图**
- **2025.5.25，添加复杂地形例程**
- **2025.4.19，添加动作重映射例程、添加四轮足例程**
- **2025.4.04，格物1.0（Gewu Playground 1.0）上线，全面升级**
升级至Unity2023，依赖包预置，代码优化，新增足球赛例程
- **2025.3.20，格物0.1（Unity RL Playground）代码发布**
采用Unity2021，打包为UnityPackage，机器人总动员例程
## 相关论文
** 更多技术细节，或使用本平台进行研究请参考和引用以下论文：**
[1] Ye, Linqi, Boyang Xing, Bin Liang, Lei Jiang, Yan Peng, "Gewu Playground: An Open-Source Robot Simulation Platform for Embodied Intelligence Research." Science China: Technological Sciences, (2025). PDF (https://linqi-ye.github.io/docs/Gewu-SCTS.pdf)
[2] Ye, Linqi, Rankun Li, Xiaowen Hu, Jiayi Li, Boyang Xing, Yan Peng, and Bin Liang. "Unity RL Playground: A Versatile Reinforcement Learning Framework for Mobile Robots." arXiv preprint arXiv:2503.05146 (2025). PDF (https://arxiv.org/abs/2503.05146)
[3] Ye, Linqi, Jiayi Li, Yi Cheng, Xianhao Wang, Bin Liang, and Yan Peng. "From knowing to doing: learning diverse motor skills through instruction learning." arXiv preprint arXiv:2309.09167 (2023).PDF (https://arxiv.org/abs/2309.09167)
## 使用说明
适用于Windows、Linux、MacOS等操作系统，Mac-Silicon补充说明 (macos-setup-Silicon.md)，Mac-Intelcore补充说明 (macos-setup-Intelcore.md)
注：格物平台对电脑配置无特殊要求，普通笔记本电脑均可运行，无独立显卡也可训练，训练速度主要取决于CPU
## 一、仿真环境安装
1. 搜索安装Unity Hub，注册登录，弹出的Install Unity Editor窗口点击skip跳过，然后点击Agree and get personal edition license免费激活
2. 在打开的Unity Hub界面，在Installs菜单点击Install Editor，选择Unity Editor 2022版本（2022.3）安装（7个多G，耐心等待）
3. 下载Unity RL Playground：https://github.com/loongOpen/Unity-RL-Playground ，解压到本地
4. 在Unity Hub的Projects菜单中点击Open，选择上一步解压的Unity-RL-Playground\gewu目录，点击Open，等待项目打开（第一次打开耗时较长，耐心等待），若弹窗选择ignore或continue即可
5. 项目打开后，在Unity下方的小窗口可看到Assets目录下的GewuMenu.unity，双击打开，即显示格物主界面，点击unity上面的三角形运行，可依次点击进入8个功能模块
6. 录制视频在菜单栏Window->General->Recorder->Recorder Window，点击Add Recorder->Movie，点击红色三角形即可录制，在下方Path可找到保存路径
也可以不通过主界面打开每个例程：
| 机器人总动员 (https://www.bilibili.com/video/BV167RbYxEuG/) | 全地形行走 (https://www.bilibili.com/video/BV1ZDjGz9EJH/) | 自主导航 | 机器人动画 (https://www.bilibili.com/video/BV1maEPzQEtD/?vd_source=25bf190003ff1ebd36e7649d3641e141) |
| --- | --- | --- | --- |
| | | | |
| 功夫足球 (https://www.bilibili.com/video/BV1NuZBYeEq8/) | 模仿学习 (https://www.bilibili.com/video/BV1RmKhzVEbS/) | Sim2Real (https://b23.tv/y8wXu2N) | 移动操作 (https://www.bilibili.com/video/BV1qCaUzFEVk/) |
| --- | --- | --- | --- |
| | | | |
## 机器人总动员例程
在Assets/Playground目录下，点击进入该目录，双击Playground.unity打开，点击unity上面的三角形运行即可看到机器人预训练好的运动效果
选中某个机器人，在右边i
```
