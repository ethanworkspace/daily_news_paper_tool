# GitHub 專案 05：DeepAlchemy/DCIC22_SAR_ship_detection

- 日期：2026-11-26
- URL：https://github.com/DeepAlchemy/DCIC22_SAR_ship_detection
- 描述：👁  2022年数字中国创新大赛 (DCIC 2022)  卫星应用赛题——海上船舶智能检测第三名解决方案
- Stars：62  |  Forks：10  |  Language：Python
- License：Apache-2.0
- Topics：computer-vision, convnext, deep-learning, docker, python3, swint, wbf, yolox
- 更新時間：2026-10-14T03:33:21+00:00
- 論文層級：未對應論文（海事）
- 配對論文：
- 品質分數：7/10 [implementation_signals, stale_backfill]

## 在做什麼
👁  2022年数字中国创新大赛 (DCIC 2022)  卫星应用赛题——海上船舶智能检测第三名解决方案
# DCIC 2022 海上船舶智能检测第三名解决方案 — 深度炼丹
团队：深度炼丹
## 一. 算法解决方案
### 1.1 解决方案
- 预处理
- 形态学闭操作处理图片：增强小目标船只
- 数据增强
- Mosaic，MixUp （只在YOLOX中work）
- GridMask，Flip，Translate
- 模型架构
- ConvNext
- Swin-T
- YoloX
- 模型融合
- WBF融合多次结果
### 1.2 创新性
- anchor适应赛题数据
- 根据训练集给出的目标label，统计目标长短边比例，目标大小
- 根据统计数据更改anchor ratio 和 anchor scale以适应小目标与船只目标大小
- cascade iou阈值适应赛题map要求
- cascade 每个head的预测bbox结果在其对应iou阈值的AP上效果最好
- 根据比赛0.5的iou要求, 将cas三个head的iou阈值调整为0.3, 0.4, 0.5
- 加入背景类
- 由于SAR图像背景多样性，船只靠岸时，船只离岸在海面时，船只目标容易与背景混淆，因此引入背景类
- 在目标的周围生成与目标相同大小的背景类，将此类作为新类别加入到模型训练中，使得模型不仅学习到船只特征，对于背景场景也有一定的先验知识。在测试阶段，我们只需要关注船只类别的识别结果即可
- ConvNext双阶段训练
- 模型集成
- 使用WBF对三个模型的检测结果ensemble
- 模型权重采用逐级递增策略，Yolox，Swin-T，ConvNext从1开始递增 weights = [1,

主要語言：Python；Topics：computer-vision, convnext, deep-learning, docker, python3, swint, wbf, yolox；Stars：62；License：Apache-2.0

## 技術
- 使用WBF对三个模型的检测结果ensemble
使用WBF对三个模型的检测结果ensemble

## 架構
README 主要結構：DCIC 2022 海上船舶智能检测第三名解决方案 — 深度炼丹 → 一. 算法解决方案 → 1.1 解决方案 → 1.2 创新性 → 1.3 其他尝试 → 二. 启动docker容器 → 2.1 镜像说明 → 2.2 运行指令 → 2.3 data目录层级结构 → 三. 代码环境及依赖 → 四. 依赖安装及编译 → openmmlab环境：

## README 摘錄（節選）
```text
# DCIC 2022 海上船舶智能检测第三名解决方案 — 深度炼丹
团队：深度炼丹
## 一. 算法解决方案
### 1.1 解决方案
- 预处理
- 形态学闭操作处理图片：增强小目标船只
- 数据增强
- Mosaic，MixUp （只在YOLOX中work）
- GridMask，Flip，Translate
- 模型架构
- ConvNext
- Swin-T
- YoloX
- 模型融合
- WBF融合多次结果
### 1.2 创新性
- anchor适应赛题数据
- 根据训练集给出的目标label，统计目标长短边比例，目标大小
- 根据统计数据更改anchor ratio 和 anchor scale以适应小目标与船只目标大小
- cascade iou阈值适应赛题map要求
- cascade 每个head的预测bbox结果在其对应iou阈值的AP上效果最好
- 根据比赛0.5的iou要求, 将cas三个head的iou阈值调整为0.3, 0.4, 0.5
- 加入背景类
- 由于SAR图像背景多样性，船只靠岸时，船只离岸在海面时，船只目标容易与背景混淆，因此引入背景类
- 在目标的周围生成与目标相同大小的背景类，将此类作为新类别加入到模型训练中，使得模型不仅学习到船只特征，对于背景场景也有一定的先验知识。在测试阶段，我们只需要关注船只类别的识别结果即可
- ConvNext双阶段训练
- 模型集成
- 使用WBF对三个模型的检测结果ensemble
- 模型权重采用逐级递增策略，Yolox，Swin-T，ConvNext从1开始递增 weights = [1, 2, 3, 4 ...]
- WBF选取max模式，iou_thred = 0.5
### 1.3 其他尝试
其他尝试，但不work：
- anchor设置为8尺寸
- focal loss + GIoU
- mixup+mosaic （只有YoloX中work）
- box head的回归loss替换为giou loss, 替换为iou loss
- SWA
- global context block
- 多尺度训练（只有YoloX中work）
- Grid Mask
## 二. 启动docker容器
为达到主办方复线要求，我们把运行环境打包成镜像方便主办方运行
### 2.1 镜像说明
** 该镜像内只包含运行环境**
1. 克隆仓库：`git clone https://gitee.com/PHP_Go_c51e/DCIC2022_ShipDetection-DeepAlchemy.git `
1. 下载数据：从该链接百度云:3xtp (https://pan.baidu.com/s/1sc9DPg-N6y3Uv7iQoMy_9w)内的数据文件夹内下载数据，解压后放置到`/data/user_data`文件路径下，此时`/data/user_data`应该包含数据文件：`dcic_coco_dataset/dcic_coco_2cls_dataset/ dcic_denoise_2cls_dataset/dcic_full_coco_2cls_dataset/dcic_full_coco_dataset` ，具体数据说明请查看下文 《**5.2 数据说明**》
注意：`/data/user_data`中已存在这些空文件夹直接覆盖即可
2. 下载预训练模型：按照下文《**六. 预训练模型下载**》中的链接，下载预训练模型。下载后分别放置到指定文件夹下，**ConvNeXt和Swin-Transformer预训练模型放置在`/data/code/mmdet/pretrained/`文件夹下，YOLOX预训练模型放置在`/data/code/yolox/pretrained/`文件夹下**
### 2.2 运行指令
进入git仓库代码所在目录*/DCIC2022_ShipDetection-DeepAlchemy下(该目录下包含Dockerfile)
[code block omitted]
Tips : 请指明共享内存--shm-size=8G
### 2.3 data目录层级结构
[code block omitted]
## 三. 代码环境及依赖
- OS：CentOS Linux release 7.8.2003 (Core)
- 内核版本：Linux version 3.10.0-1127.19.1.el7.x86_64 (mockbuild@kbuilder.bsys.centos.org) (gcc version 4.8.5 20150623 (Red Hat 4.8.5-39) (GCC) )
- GPU：Tesla V100-SXM2 32GB * 8
- Python：python3.7
- Nvidia依赖：
- cuda：10.2 / 11.3
- cudnn：7.6.5 / 8.2.0
- DL框架：
- torch 1.10.2
- torchvision: 0.11.3
- Detection框架：
- Openmmlab - mmdetection
- mmvc-full：1.4.0
- mmdet：2.11.0
- 混合精度训练框架:
- apex: 0.1
- Docker:
- Cuda: 11.3
- Cudnn: 8.2.0
- Torch: 1.10
- python: 3.7
- mmcv_full: 1.4.0
** 详细requirements请查看`openmmlab_ens.yaml` 和 `yolox_ens.yaml`**
## 四. 依赖安装及编译
如不需要docker运行，则可以手动安装和编译运行环境，具体操作如下：
### openmmlab环境：
1. 创建虚拟环境： `conda create -n openmmlab python=3.7` 并激活`conda activate openmmlab`
2. 安装pytorch：`conda install pytorch torchvision torchaudio cudatoolkit=10.2 -c pytorch`
3. 安装其他依赖：`pip install -r openmmlab_ens.txt`
4. 安装 `mmcv-full(1.4.0)` ：按照mmdetection官方说明安装(需要对应cuda及torch版本)
https://github.com/open-mmlab/mmdetection/blob/731a28ee7b73452a859d507c99185d1c0d238cb8/docs/get_started.md
5. 编译`mmdetection`：
[code block omitted]
### yolox环境：
1. 创建虚拟环境： `conda create -n yolox python=3.7` 并激活`conda activate yolox`
2. 安装pytorch：`conda install pytorch torchvision torchaudio cudatoolkit=11.3 -c pytorch`
3. 安装其他依赖：`pip install -r yolox_ens.txt`
4. 编译`yolox`：
[code block omitted]
## 五.数据准备
### 5.1 COCO格式
1. `training_dataset`分割成训练集与验证集：取`training_dataset`中`39223.jpg` 到最后`39612.jpg`，一共220张图片和labels当作验证集，剩余21284张图片和labels当作训练集
2. 制作COCO格式数据集
1. 新建train，val和test文件夹，并将分割好的训练集放到train文件夹中，验证集放到val文件夹中，测试集放到test文件夹中。
2. 通过**xx中**的`path_replacer.py`生成train.txt, val.txt和test.txt：
1. train.txt:
[code block omitted]
2. val.txt与test.txt生成方式与上述相同
3. 通过`main.py`生成COCO格式的annotations：
1. 生成`train.json`:
[code block omitted]
2. 生成`val.json`和`test.json`：与上述相同
4. `train.json`,`val.json`和`test.json`放置到annotations文件中
3. 数据层级结构：
[code block omitted]
4. **可直接下载制作好的COCO数据集** 地址：百度云code:3xtp (https://pan.baidu.com/s/1sc9DPg-N6y3Uv7iQoMy_9w)
### 5.2 数据说明
1. dcic_coco_dataset：原始数据集转换成COCO格式，并取最后训练集220张作为验证集
2. dcic_full_coco_dataset：原始数据集换成COCO格式，全量训练集用于训练
3. dcic_coco_2cls_dataset：原始数据集加入背景类转换成COCO格式，并取最后训练集220张作为验证集
4. dcic_denoise_2cls_dataset：原始数据集经过形态学闭操作预处理后加入背景类转换成COC
```
