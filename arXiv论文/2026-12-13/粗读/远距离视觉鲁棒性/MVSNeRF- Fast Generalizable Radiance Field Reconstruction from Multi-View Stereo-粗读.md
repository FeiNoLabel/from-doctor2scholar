---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/远距离视觉鲁棒性
---

# MVSNeRF: Fast Generalizable Radiance Field Reconstruction from Multi-View Stereo

- 作者与年份：Anpei Chen；Zexiang Xu；Fuqiang Zhao；Xiaoshuai Zhang；Fanbo Xiang；Jingyi Yu；Hao Su（2021）
- DOI 或 Zotero 条目：[10.48550/arXiv.2103.15595](https://doi.org/10.48550/arXiv.2103.15595)
- arXiv 首次提交：2021-03-29
- 归档批次：2026-12-13
- 粗读日期：2026-12-15
- 我想用这篇论文回答什么问题？少视角重建能否跨场景减少训练负担？
- 原文：[arXiv](https://arxiv.org/abs/2103.15595) · [arXiv 原版 PDF](https://arxiv.org/pdf/2103.15595)
- Zotero：[文献条目](zotero://select/library/items/Z932JPR5) · [PDF](zotero://open-pdf/library/items/B9CGZEFD)

## 1. 快速扫一遍

- **研究问题**：少视角重建能否跨场景减少训练负担？
- **方法**：把多视立体特征与辐射场结合，比较合成及前向视角数据。
- **结果**：表5和6对照新视图合成质量。
- **疑点**：应用于基坑时应检查视角覆盖与尺度漂移，渲染质量不等于位移精度。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的远距离视觉鲁棒性方法比较，适用性需要按原文验证范围复核。
- **研发项目**：应用于基坑时应检查视角覆盖与尺度漂移，渲染质量不等于位移精度。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
