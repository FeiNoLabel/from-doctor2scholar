---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/稀疏测点反演
---

# Hyper-Reduced Autoencoders for Efficient and Accurate Nonlinear Model Reductions

- 作者与年份：Jorio Cocola；John Tencer；Francesco Rizzi；Eric Parish；Patrick Blonigan（2023）
- DOI 或 Zotero 条目：[10.48550/arXiv.2303.09630](https://doi.org/10.48550/arXiv.2303.09630)
- arXiv 首次提交：2023-03-16
- 归档批次：2026-12-13
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？高维非线性场能否用观测子集快速近似？
- 原文：[arXiv](https://arxiv.org/abs/2303.09630) · [arXiv 原版 PDF](https://arxiv.org/pdf/2303.09630)
- Zotero：[文献条目](zotero://select/library/items/WLH7HZ53) · [PDF](zotero://open-pdf/library/items/CF894VVY)

## 1. 快速扫一遍

- **研究问题**：高维非线性场能否用观测子集快速近似？
- **方法**：对自编码器进行超降阶，用离散指标比较外推与Gappy POD。
- **结果**：图5报告时间外推误差，图6比较超降阶解码器与Gappy POD重建。
- **疑点**：在开挖阶段突变时检验最大误差，保留线性降阶作为基准。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的稀疏测点反演方法比较，适用性需要按原文验证范围复核。
- **研发项目**：在开挖阶段突变时检验最大误差，保留线性降阶作为基准。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
