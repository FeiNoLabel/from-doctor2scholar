---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/结构状态评价
---

# A DeepONet multi-fidelity approach for residual learning in reduced order modeling

- 作者与年份：Nicola Demo；Marco Tezzele；Gianluigi Rozza（2023）
- DOI 或 Zotero 条目：[10.48550/arXiv.2302.12682](https://doi.org/10.48550/arXiv.2302.12682)
- arXiv 首次提交：2023-02-24
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？能否用少量高保真模拟修补快速模型的系统误差？
- 原文：[arXiv](https://arxiv.org/abs/2302.12682) · [arXiv 原版 PDF](https://arxiv.org/pdf/2302.12682)
- Zotero：[文献条目](zotero://select/library/items/5CPZVZIS) · [PDF](zotero://open-pdf/library/items/4N3BD52Y)

## 1. 快速扫一遍

- **研究问题**：能否用少量高保真模拟修补快速模型的系统误差？
- **方法**：以 DeepONet 学习降阶模型与高保真输出的残差并比较算例。
- **结果**：图14、15比较 POD、DeepONet 等方案的预测。
- **疑点**：用于基坑时要单独留出未见荷载和支撑配置，且按阶段量化误差。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的结构状态评价方法比较，适用性需要按原文验证范围复核。
- **研发项目**：用于基坑时要单独留出未见荷载和支撑配置，且按阶段量化误差。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
