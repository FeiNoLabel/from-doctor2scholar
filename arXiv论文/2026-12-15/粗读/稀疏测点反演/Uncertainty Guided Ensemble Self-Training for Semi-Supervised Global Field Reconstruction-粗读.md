---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/稀疏测点反演
---

# Uncertainty Guided Ensemble Self-Training for Semi-Supervised Global Field Reconstruction

- 作者与年份：Yunyang Zhang；Zhiqiang Gong；Xiaoyu Zhao；Wen Yao（2023）
- DOI 或 Zotero 条目：[10.48550/arXiv.2302.11940](https://doi.org/10.48550/arXiv.2302.11940)
- arXiv 首次提交：2023-02-23
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？少量可靠标签如何支持全场重建？
- 原文：[arXiv](https://arxiv.org/abs/2302.11940) · [arXiv 原版 PDF](https://arxiv.org/pdf/2302.11940)
- Zotero：[文献条目](zotero://select/library/items/RGEF8RZY) · [PDF](zotero://open-pdf/library/items/QMKJJGFM)

## 1. 快速扫一遍

- **研究问题**：少量可靠标签如何支持全场重建？
- **方法**：集成模型估计不确定性进而引导自训练，用有限标注重建全局空间场。
- **结果**：表5比较不同标注条件下不确定性引导效果，表4为预训练消融。
- **疑点**：迁移时避免把跨工况高置信错误作为伪标签，并做独立测点校核。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的稀疏测点反演方法比较，适用性需要按原文验证范围复核。
- **研发项目**：迁移时避免把跨工况高置信错误作为伪标签，并做独立测点校核。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
