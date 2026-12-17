---
type: 论文粗读
status: 待读
相关性: 中
tags:
  - 研究方向/结构安全评价
---

# JAX-FEM-ANISO: Differentiable GPU-Accelerated Finite Element Framework for Inverse Identification of Finite-Strain Anisotropic Plasticity

- 作者与年份：Deepak Sharma；Itzel Salgado；Lu Huang；Hui-Ping Wang；Jian Cao（2026）
- DOI 或 Zotero 条目：[10.48550/arXiv.2606.17390](https://doi.org/10.48550/arXiv.2606.17390)
- arXiv 首次提交：2026-06-16
- 粗读日期：2026-12-14
- 我想用这篇论文回答什么问题？可微有限元能否支持较高维的各向异性弹塑参数识别？
- 原文：[arXiv](https://arxiv.org/abs/2606.17390) · [arXiv 原版 PDF](https://arxiv.org/pdf/2606.17390)
- Zotero：[文献条目](zotero://select/library/items/GAJHUAF9) · [PDF](zotero://open-pdf/library/items/G7W7AKUL)

## 1. 快速扫一遍

- **研究问题**：可微有限元能否支持较高维的各向异性弹塑参数识别？
- **方法**：通过 GPU 有限元与自动微分驱动反演，含 Barlat 材料算例。
- **结果**：图27至28比较参考响应、拟合结果和反演历程。
- **疑点**：软土施工卸载的参数约束和实测噪声仍需另设。

## 2. 判断与我的关系

- **博士研究**：可用于邻近营业线基坑研究中的结构安全评价方法比较，适用性需要按原文验证范围复核。
- **研发项目**：软土施工卸载的参数约束和实测噪声仍需另设。
- **视觉监测论文扫一眼**：本文的主要验证不以相机量测为对象。

## 3. 决定下一步

- 处理决定：留作背景
- 决定依据：试验对象、观测条件或评价指标与邻近营业线基坑仍有差异。
- 如果要精读，优先读哪一节、哪张图？想核实什么？先复核结果所列的证据，再检查疑点中的条件。
- 关联主题笔记：

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
