---
type: 论文精读
status: 已读
---

# PDE-constrained optimization for virtual sensing in structural dynamics: Full-field displacement and force recovery from sparse sensors

- 作者与年份：Minjae Kim；Jaehwan Jeong；Seulki Lee；Jaemin Kim（2026）
- 期刊／会议：arXiv 版本，正式出版信息未核实
- DOI 或原文链接：[arXiv](https://arxiv.org/abs/2606.29349)
- Zotero 条目：[文献条目](zotero://select/library/items/XH7BUQER) · [PDF](zotero://open-pdf/library/items/LASXAED7)
- 精读日期：2026-12-15
- 我为什么读这篇：稀疏加速度能否同时约束荷载和非测点位移？
- 对应粗读：[粗读笔记](<../粗读/稀疏测点反演/PDE-constrained optimization for virtual sensing in structural dynamics- Full-field displacement and force recovery from sparse sensors-粗读.md>)

## 1. 研究问题

稀疏加速度能否同时约束荷载和非测点位移？ 本文将该问题落实到下列观测、方法和验证条件。

## 2. 方法原理

- **输入、步骤、输出**：稀疏加速度→用降阶解初始化→在动力学方程约束下优化力参数→恢复全场位移。比较模态方法，数值对象为板、管和压力容器。
- **复现重点**：先按原文重建所列对照及指标计算，再引入基坑工况。方法和验证入口见 表2、图12、§7。

## 3. 实验验证与测量精度

- **试验对象、独立参照及结果**：表2使用30次噪声实现取中位数，3%加速度噪声下非测点相对位移误差为1.18%、2.39%、2.72%，模态基线分别为87.59%、19.55%、5.77%。
- **P95**：以上数值未采用 P95 作为误差指标。
- **关键证据**：表2、图12、§7。

## 4. 证据与结论边界

| 作者的结论或发现 | 直接证据 | 能支持的范围和未验证条件 |
| --- | --- | --- |
| 表2使用30次噪声实现取中位数，3%加速度噪声下非测点相对位移误差为1.18%、2.39%、2.72%，模态基线分别为87.59%、19.55%、5.77%。 | 表2、图12、§7 | 相同模型、频率和阻尼条件下的合成试验；作者指出集中荷载会被估计成分布荷载。无现场毫米误差证据。 |

## 5. 我的应用

- **博士研究**：可把上述对照作为设计依据，写作引用应注明原文的验证对象和证据位置（表2、图12、§7）。
- **研发和下一步验证**：改用分步开挖准静态模型，分别扰动观测误差、场地参数和边界条件，统一在留出位置报告重建误差。
