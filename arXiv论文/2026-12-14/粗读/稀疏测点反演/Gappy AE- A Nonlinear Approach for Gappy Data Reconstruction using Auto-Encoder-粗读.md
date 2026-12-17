---
type: 论文粗读
status: 待读
相关性: 高
tags:
  - 研究方向/稀疏测点反演
---

# Gappy AE: A Nonlinear Approach for Gappy Data Reconstruction using Auto-Encoder

- 作者与年份：Youngkyu Kim；Youngsoo Choi；Byounghyun Yoo（2023）
- DOI 或 Zotero 条目：[10.48550/arXiv.2312.07902](https://doi.org/10.48550/arXiv.2312.07902)
- arXiv 首次提交：2023-12-13
- 粗读日期：2026-12-14
- 我想用这篇论文回答什么问题？非线性隐变量能否比线性 POD 更好地补全未知位置？
- 原文：[arXiv](https://arxiv.org/abs/2312.07902) · [arXiv 原版 PDF](https://arxiv.org/pdf/2312.07902)
- Zotero：[文献条目](zotero://select/library/items/VEMVC7RB) · [PDF](zotero://open-pdf/library/items/ZTMYQZFQ)

## 1. 快速扫一遍

- **研究问题**：非线性隐变量能否比线性 POD 更好地补全未知位置？
- **方法**：用 Gappy AE 对比 Gappy POD，在参数化流动和波动算例中更换采样规则。
- **结果**：表1及第4节显示测试设置下 Gappy AE 误差总体更小。
- **疑点**：用同样测点预算对比均匀、经验和优化布点，并报告留出工况误差。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的稀疏测点反演方法比较，适用性需要按原文验证范围复核。
- **研发项目**：用同样测点预算对比均匀、经验和优化布点，并报告留出工况误差。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：精读
- 决定依据：可据此设计对照试验或建立反演基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
