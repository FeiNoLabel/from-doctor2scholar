---
type: 论文粗读
status: 待读
相关性: 高
tags:
  - 研究方向/结构状态评价
---

# Calibration of Elastoplastic Constitutive Model Parameters from Full-field Data with Automatic Differentiation-based Sensitivities

- 作者与年份：Seidl, Daniel Thomas；Granzow, Brian Neal（2020）
- DOI 或 Zotero 条目：[10.48550/arXiv.2010.03649](https://doi.org/10.48550/arXiv.2010.03649)
- arXiv 首次提交：2020-10-07
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？如何把 DIC 全场数据用于弹塑性材料参数标定？
- 原文：[arXiv](https://arxiv.org/abs/2010.03649) · [arXiv 原版 PDF](https://arxiv.org/pdf/2010.03649)
- Zotero：[文献条目](zotero://select/library/items/3UBAQQCC) · [PDF](zotero://open-pdf/library/items/IPMEEESF)

## 1. 快速扫一遍

- **研究问题**：如何把 DIC 全场数据用于弹塑性材料参数标定？
- **方法**：有限元 PDE 约束优化，以自动微分求正向和伴随灵敏度，含十字形试件。
- **结果**：表3比较十字试件反演结果，第29页总结基于 DIC 的模型标定。
- **疑点**：检验相机共同漂移或部分观测缺失对土参数可辨识性的影响。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的结构状态评价方法比较，适用性需要按原文验证范围复核。
- **研发项目**：检验相机共同漂移或部分观测缺失对土参数可辨识性的影响。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：精读
- 决定依据：可据此设计对照试验或建立反演基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
