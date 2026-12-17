---
type: 论文粗读
status: 待读
tags:
  - 研究方向/铁路客流预测
---

# METcross - A framework for short-term forecasting of cross-city metro passenger flow

- 作者与年份：Lu 等，2024
- DOI 或 Zotero 条目：[10.48550/arXiv.2409.01515](https://doi.org/10.48550/arXiv.2409.01515)
- 粗读日期：2026-12-01
- 我想用这篇论文回答什么问题？数据较少的新站或新城市能否借助外地数据训练客流模型？
- 原文：[arXiv](https://arxiv.org/abs/2409.01515) · [本地 PDF](<../METcross - A framework for short-term forecasting of cross-city metro passenger flow.pdf>)
- Zotero：[文献条目](zotero://select/library/items/CDSTQDIN) · [PDF](zotero://open-pdf/library/items/2JPYVTKB)

## 1. 快速扫一遍

- **研究问题**：跨城市迁移短时地铁车站客流预测。
- **方法**：在源城市预训练、目标城市微调，融合客流及经济、天气等静态和动态特征，在无锡和重庆网络验证。
- **结果**：相对单城模型，报告的最大降幅为 MAE 22.35%、RMSE 26.18%（实验结果及 §6）。
- **疑点**：两个城市的结论能否外推，及高峰短时误差是否同步改善？

## 2. 判断与我的关系

- **博士研究**：可与既有分层客流论文互补，比较跨城迁移和预测一致性。
- **研发项目**：以同等目标城市数据量对比本地模型和迁移模型。
- **视觉监测论文扫一眼**：基于客流与外部协变量，视觉检查不适用。

## 3. 决定下一步

- 处理决定：建议精读
- 决定依据：跨城实验可用于设计目标站点数据稀缺时的对照。
- 如果要精读，优先读哪一节、哪张图？想核实什么？查看实验分组和 §6，核查最大降幅对应场景及数据切分。
- 关联主题笔记：当前索引中暂无对应技术专题。

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
