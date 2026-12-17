---
type: 论文精读
status: 已读
---

# Calibration of Elastoplastic Constitutive Model Parameters from Full-field Data with Automatic Differentiation-based Sensitivities

- 作者与年份：Seidl, Daniel Thomas；Granzow, Brian Neal（2020）
- 期刊／会议：arXiv 版本，正式出版信息未核实
- DOI 或原文链接：[arXiv](https://arxiv.org/abs/2010.03649)
- Zotero 条目：[文献条目](zotero://select/library/items/3UBAQQCC) · [PDF](zotero://open-pdf/library/items/IPMEEESF)
- 精读日期：2026-12-15
- 我为什么读这篇：全场位移数据能否约束高维弹塑性本构参数？
- 对应粗读：[粗读笔记](<../粗读/结构状态评价/Calibration of Elastoplastic Constitutive Model Parameters from Full-field Data with Automatic Differentiation-based Sensitivities-粗读.md>)

## 1. 研究问题

全场位移数据能否约束高维弹塑性本构参数？ 本文将该问题落实到下列观测、方法和验证条件。

## 2. 方法原理

- **输入、步骤、输出**：位移场和边界条件→有限元PDE约束目标→自动微分计算正向或伴随灵敏度→优化材料参数。
- **复现重点**：先按原文重建所列对照及指标计算，再引入基坑工况。方法和验证入口见 表3、§5讨论、§6结论。

## 3. 实验验证与测量精度

- **试验对象、独立参照及结果**：表3的十字试件含两档合成噪声，各向异性系数Rij误差均在0.1%以内；各反演方法表中精度内一致。真值是合成参数而非仪器对照。
- **P95**：以上数值未采用 P95 作为误差指标。
- **关键证据**：表3、§5讨论、§6结论。

## 4. 证据与结论边界

| 作者的结论或发现 | 直接证据 | 能支持的范围和未验证条件 |
| --- | --- | --- |
| 表3的十字试件含两档合成噪声，各向异性系数Rij误差均在0.1%以内；各反演方法表中精度内一致。真值是合成参数而非仪器对照。 | 表3、§5讨论、§6结论 | 假设位移噪声独立同分布、高度理想化的边界且加载步与DIC帧同步。作者提出应补入力匹配及位移和荷载观测不确定权重。 |

## 5. 我的应用

- **博士研究**：可把上述对照作为设计依据，写作引用应注明原文的验证对象和证据位置（表3、§5讨论、§6结论）。
- **研发和下一步验证**：对同一开挖阶段引入相关漂移、偏差边界和缺测三种失配，比较仅位移、位移加反力两种目标的参数偏差。
