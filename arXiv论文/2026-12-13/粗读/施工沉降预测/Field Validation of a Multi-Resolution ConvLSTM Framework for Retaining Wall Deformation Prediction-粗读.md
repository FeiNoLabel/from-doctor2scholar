---
type: 论文粗读
status: 已读
相关性: 高
tags:
  - 研究方向/施工沉降预测
---

# Field Validation of a Multi-Resolution ConvLSTM Framework for Retaining Wall Deformation Prediction

- 作者与年份：Kim, Jihoon；Kim, Saeyon；Youn, Heejung（2026）
- DOI 或 Zotero 条目：[10.48550/arXiv.2606.05556](https://doi.org/10.48550/arXiv.2606.05556)
- arXiv 首次提交：2026-06-04
- 归档批次：2026-12-13
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？数值训练的模型能否跨实际基坑预测围护墙变形？
- 原文：[arXiv](https://arxiv.org/abs/2606.05556) · [arXiv 原版 PDF](https://arxiv.org/pdf/2606.05556)
- Zotero：[文献条目](zotero://select/library/items/WCD5KFDD) · [PDF](zotero://open-pdf/library/items/Z6TMHQ57)
- 对应精读：[精读笔记](../../精读/Field%20Validation%20of%20a%20Multi-Resolution%20ConvLSTM%20Framework%20for%20Retaining%20Wall%20Deformation%20Prediction-%E7%B2%BE%E8%AF%BB.md)

## 1. 快速扫一遍

- **研究问题**：数值训练的模型能否跨实际基坑预测围护墙变形？
- **方法**：用噪声增强的数值模拟训练多时间分辨率 ConvLSTM，再以韩国11处开挖现场34支测斜仪验证。
- **结果**：最多追加开挖5 m的预测情景下，各工地平均MAE为1.4 mm，R²为0.93；图15展示预测不确定性。
- **疑点**：按场地和开挖阶段分别报告误差尾部，另测邻近营业线列车荷载及地层差异。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的施工沉降预测方法比较，适用性需要按原文验证范围复核。
- **研发项目**：按场地和开挖阶段分别报告误差尾部，另测邻近营业线列车荷载及地层差异。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：精读
- 决定依据：可据此设计对照试验或建立反演基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
