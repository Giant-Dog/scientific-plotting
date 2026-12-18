---
name: scientific-plotting
description: 按个人科研风格制作、修订、审查可复现的论文插图与三线表。适用于实验数据绘图、时序判决、多条件对照、时频图、技术路线图、论文缩印检查及个人绘图规范迭代。
---

# 科研绘图

1. 先查数据、已有代码和目标版面。说清读者要比较什么、各轴单位、统计分母、采样和缺失规则。关键歧义先核实。
2. 选基础图型，再决定是否复合。仅读[通用规范](references/common/paper.md)和下表相关页。路径均相对于本 Skill。
3. 打开相应案例图，先看最终版，设计调整时再看历史。标记“偏好”“案例实证”“建议”的证据级别。遵循本次明确要求。
4. 选择能保留科学含义和可编辑性的工具。按数据改写代码，在任务目录输出，勿就地运行历史项目脚本或覆盖基准图库。
5. **实际运行并查看渲染图。** 对照分类检查项，复核数据、语义、层级、版面与黑白效果。发现问题后改代码、重新渲染和查看。插入文档后另查最终尺寸、分页和图注。无法渲染或查看时说明未验收。
6. 交付图、代码、参数及复现命令。注明模拟、实测、引用或候选，列出剩余限制。外部视觉复核可选，未经允许不外发材料。

| 目的 | 按需读取 | 公开样例 |
|---|---|---|
| 连续量变化、门限交点 | [曲线，暂定](references/plot-types/continuous.md) | 仅文献线索 |
| 离散忙闲、错判区间 | [阶梯图](references/plot-types/states.md) | gallery/states.png |
| 比较方法、指标或窗长 | [统计图](references/plot-types/bars.md) | gallery/final.png |
| 系统架构、研究流程 | [路线图](references/plot-types/route.md) | gallery/route.png |
| 多条件时频对比 | [标量场](references/plot-types/fields.md) | gallery/fields.png |
| 局部与整体、并排对照 | 叠加[复合组织](references/plot-types/layout.md) | 上述对应图 |
| 论文三线表 | [表格](references/plot-types/table.md) | gallery/table.png |

历史回顾、新图型、更新和发布才读[演进记录](references/common/evolution.md)。未经本人确认，不把临时方案写入既定规范，不发布、不替用户选许可证。
