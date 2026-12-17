---
type: 论文粗读
status: 待读
相关性: 高
tags:
  - 研究方向/结构异常检测
---

# Online structural health monitoring by model order reduction and deep learning algorithms

- 作者与年份：Luca Rosafalco；Matteo Torzoni；Andrea Manzoni；Stefano Mariani；Alberto Corigliano（2021）
- DOI 或 Zotero 条目：[10.48550/arXiv.2103.14328](https://doi.org/10.48550/arXiv.2103.14328)
- arXiv 首次提交：2021-03-26
- 粗读日期：2026-12-14
- 我想用这篇论文回答什么问题？离线生成的损伤样本能否用于快速在线定位？
- 原文：[arXiv](https://arxiv.org/abs/2103.14328) · [arXiv 原版 PDF](https://arxiv.org/pdf/2103.14328)
- Zotero：[文献条目](zotero://select/library/items/NMNVA6HA) · [PDF](zotero://open-pdf/library/items/N6UHZT7I)

## 1. 快速扫一遍

- **研究问题**：离线生成的损伤样本能否用于快速在线定位？
- **方法**：降阶模型生成框架和铁路桥算例数据，训练全卷积分类器。
- **结果**：作者报告两算例分类准确率均超85%，铁路桥不同传感器配置见图27至31。
- **疑点**：分施工阶段留出测试，确认模拟损伤分类性能能否迁移到噪声实测。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的结构异常检测方法比较，适用性需要按原文验证范围复核。
- **研发项目**：分施工阶段留出测试，确认模拟损伤分类性能能否迁移到噪声实测。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：精读
- 决定依据：可据此设计对照试验或建立反演基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
