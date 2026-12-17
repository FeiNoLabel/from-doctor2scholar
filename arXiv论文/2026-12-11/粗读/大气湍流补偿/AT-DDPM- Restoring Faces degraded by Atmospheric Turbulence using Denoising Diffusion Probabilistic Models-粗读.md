---
type: 论文粗读
status: 待读
相关性:
tags:
  - 研究方向/大气湍流补偿
---

# AT-DDPM: Restoring Faces degraded by Atmospheric Turbulence using Denoising Diffusion Probabilistic Models

- 作者与年份：Nithin Gopalakrishnan Nair 等，2022
- arXiv 提交日期：2022-08-24
- DOI 或 Zotero 条目：[10.48550/arXiv.2208.11284](https://doi.org/10.48550/arXiv.2208.11284)
- 粗读日期：2026-12-11
- 我想用这篇论文回答什么问题？只借鉴恢复流程，工程纹理和点位不能依赖生成细节。
- 原文：[arXiv](https://arxiv.org/abs/2208.11284) · [原版 PDF](https://arxiv.org/pdf/2208.11284)
- Zotero：[文献条目](zotero://select/library/items/KTRRC7XD) · [PDF](zotero://open-pdf/library/items/4QNEAHYF)

## 1. 快速扫一遍

- **研究问题**：AT-DDPM 扩散式湍流恢复涉及哪些可量测或可反演的信息？
- **方法**：以扩散模型恢复受大气湍流影响的人脸图像。
- **结果**：在人脸图像上验证湍流恢复，工程靶标及真实位移未在该任务中验证。（PDF 第 8 页可定位结论。）
- **疑点**：只借鉴恢复流程，工程纹理和点位不能依赖生成细节。

## 2. 判断与我的关系

- **博士研究**：只借鉴恢复流程，工程纹理和点位不能依赖生成细节。
- **研发项目**：用同工况基准与候选方法作对照，按研究对象记录位移偏差或状态误警。
- **视觉监测论文扫一眼**：实际距离、光照、遮挡、长期相机漂移和独立量测对照尚未完整核实。

## 3. 决定下一步

- 处理决定：留作背景。
- 决定依据：只借鉴恢复流程，工程纹理和点位不能依赖生成细节。
- 如果要精读：优先核查实验工况、对照仪器和误差口径。
- 关联主题笔记：暂无已确认的技术专题链接。

需要进一步核查时，使用 [论文精读模板](../../../../templates/论文精读模板.md)。

粗读步骤与筛选判断参见 [论文粗读方法](../../../../wiki/topics/论文粗读方法.md)。
