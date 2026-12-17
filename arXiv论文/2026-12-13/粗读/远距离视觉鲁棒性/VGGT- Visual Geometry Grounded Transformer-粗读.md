---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/远距离视觉鲁棒性
---

# VGGT: Visual Geometry Grounded Transformer

- 作者与年份：Wang, Jianyuan；Chen, Minghao；Karaev, Nikita；Vedaldi, Andrea；Rupprecht, Christian；Novotny, David（2025）
- DOI 或 Zotero 条目：[10.48550/arXiv.2503.11651](https://doi.org/10.48550/arXiv.2503.11651)
- arXiv 首次提交：2025-03-14
- 归档批次：2026-12-13
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？能否用共享特征同时恢复相机、深度和点轨迹？
- 原文：[arXiv](https://arxiv.org/abs/2503.11651) · [arXiv 原版 PDF](https://arxiv.org/pdf/2503.11651)
- Zotero：[文献条目](zotero://select/library/items/KBR27PGG) · [PDF](zotero://open-pdf/library/items/6HJT5WIX)

## 1. 快速扫一遍

- **研究问题**：能否用共享特征同时恢复相机、深度和点轨迹？
- **方法**：用前馈Transformer从一幅或多幅图像联合预测多种三维属性。
- **结果**：表8报告TAP-Vid动态点跟踪，图7给出单视图点图示例。
- **疑点**：将跟踪基准补充为同焦段和跨焦段的毫米级误差、失测率。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的远距离视觉鲁棒性方法比较，适用性需要按原文验证范围复核。
- **研发项目**：将跟踪基准补充为同焦段和跨焦段的毫米级误差、失测率。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
