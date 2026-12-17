---
type: 论文粗读
status: 待读
tags:
  - 研究方向/隧道病害检测
---

# Automatic Classification and Segmentation of Tunnel Cracks Based on Deep Learning and Visual Explanations

- 作者与年份：Feng 等，2025
- DOI 或 Zotero 条目：[10.48550/arXiv.2507.14010](https://doi.org/10.48550/arXiv.2507.14010)
- 粗读日期：2026-12-01
- 我想用这篇论文回答什么问题？先筛图再分割，能否降低巡检处理负担？
- 原文：[arXiv](https://arxiv.org/abs/2507.14010) · [本地 PDF](<../Automatic Classification and Segmentation of Tunnel Cracks Based on Deep Learning and Visual Explanations.pdf>)
- Zotero：[文献条目](zotero://select/library/items/D6ZZ53MF) · [PDF](zotero://open-pdf/library/items/BVWSFVEP)

## 1. 快速扫一遍

- **研究问题**：衬砌裂缝图像的高效识别。
- **方法**：DenseNet-169 先筛出含裂缝图像，DeepLabV3+ 再分割，使用分数加权可视化检查模型关注区域。
- **结果**：DeepLabV3+ 的 IoU 为 57.01%、F1 为 67.44%、召回率为 82.12%（表 3）。
- **疑点**：表 3 是分割模型对比，需追查首阶段漏检对全流程的影响。

## 2. 判断与我的关系

- **博士研究**：可与同库多病害分割论文比较级联筛查与直接分割的权衡。
- **研发项目**：以端到端召回和吞吐率评价巡检流程。
- **视觉监测论文扫一眼**：独立仪器对照、漂移、现场距离和遮挡适用范围未核实。

## 3. 决定下一步

- 处理决定：建议精读
- 决定依据：可补充已有隧道病害研究的两阶段检测基线。
- 如果要精读，优先读哪一节、哪张图？想核实什么？§4 和表 3，确认样本划分及首阶段漏检统计。
- 关联主题笔记：当前索引中暂无对应技术专题。

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
