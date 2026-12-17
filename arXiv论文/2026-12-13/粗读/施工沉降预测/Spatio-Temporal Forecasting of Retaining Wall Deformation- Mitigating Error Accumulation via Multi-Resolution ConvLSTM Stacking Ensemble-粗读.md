---
type: 论文粗读
status: 已读
相关性: 高
tags:
  - 研究方向/施工沉降预测
---

# Spatio-Temporal Forecasting of Retaining Wall Deformation: Mitigating Error Accumulation via Multi-Resolution ConvLSTM Stacking Ensemble

- 作者与年份：Kim, Jihoon；Youn, Heejung（2026）
- DOI 或 Zotero 条目：[10.48550/arXiv.2603.10453](https://doi.org/10.48550/arXiv.2603.10453)
- arXiv 首次提交：2026-03-11
- 归档批次：2026-12-13
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？分步开挖多步预测时如何减缓误差积累？
- 原文：[arXiv](https://arxiv.org/abs/2603.10453) · [arXiv 原版 PDF](https://arxiv.org/pdf/2603.10453)
- Zotero：[文献条目](zotero://select/library/items/3RNXLY6Q) · [PDF](zotero://open-pdf/library/items/RRU7SPFL)
- 对应精读：[精读笔记](../../精读/Spatio-Temporal%20Forecasting%20of%20Retaining%20Wall%20Deformation-%20Mitigating%20Error%20Accumulation%20via%20Multi-Resolution%20ConvLSTM%20Stacking%20Ensemble-%E7%B2%BE%E8%AF%BB.md)

## 1. 快速扫一遍

- **研究问题**：分步开挖多步预测时如何减缓误差积累？
- **方法**：用PLAXIS 2D产生2000组时序挠曲剖面，堆叠不同时间分辨率的ConvLSTM并以实测数据检查。
- **结果**：作者报告集成相对单模型在多步预测时降低误差传播；图17分解偏差和方差。
- **疑点**：与同团队后续跨场地验证对读，核实两篇现场样本是否重叠。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的施工沉降预测方法比较，适用性需要按原文验证范围复核。
- **研发项目**：与同团队后续跨场地验证对读，核实两篇现场样本是否重叠。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：精读
- 决定依据：可据此设计对照试验或建立反演基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
