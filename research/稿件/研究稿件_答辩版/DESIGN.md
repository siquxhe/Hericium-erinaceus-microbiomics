# DESIGN.md — 猴头菇组织特异性多组学图谱（学术答辩版）

## 全局视觉约定

### ① 画布与安全区
- 画布 1280×720，padding 左右 48、上下 48；内容区约 1184×624（y 48–672）
- 页眉 A3：y 48–92 主色顶条 + 标题区 y 104–148；C 区 y 156–660；页脚 y 668–700

### ② 配色（学术深绿，全篇锁定一套）
- 主色 `#1F6E4E`（顶条/编号/结论条）；深色 `#124B36`
- 辅色 `#4C9C7A`；强调色 `#D9534F`（警示/证伪，单页≤1处）
- 数据黄 `#FFC107`（核心数字，单页≤3%）
- 底色 `#FFFFFF`/`#F7FAF8`；浅色 `#E9F3EE`/`#F0F7F3`；分隔 `#D6E0DB`
- 文本 `#1A2420`/`#4A5A54`/`#8B9C96`

### ③ 字体系统
- 中文标题：腾讯体 W7；中文正文：腾讯体 W3；西文：Arial
- 封面主标 60px；页面主标 34px；卡片小标 25px；正文 22px；注解 15px；KPI 巨数 76px

### ④ 视觉母题
- 主标题下 1px 贯通细线（仅主标题一处）；页脚左下"猴头菇组织特异性多组学"灰字、右下页码

### ⑤ 配图清单（P0 材料图，五张已发表/已计算科研图，全篇视觉类型统一=科研图表）
| 文件 | 用途 | 页面 |
|---|---|---|
| assets/fig1_logic.png | 研究逻辑流程图 | P5 |
| assets/fig2_chemotype.png | 组织化学表型图谱 | P6 |
| assets/fig3_expression.png | 组织特异表达图谱 | P7 |
| assets/fig4_network.png | 调控网络与排序 | P8 |
| assets/fig5_mechanism.png | 可证伪机制图 | P9 |

## 逐页设计（共 10 页）

**P1 封面** — cover / hero / peak。中英标题 + 副标 + 汇报人/时间占位（用户未给，写"课题组"与日期）。L1 无（学术封面克制）。anti_pattern：禁红金、禁装饰图。

**P2 目录** — catalog / supporting / valley。5 个条目（缘起与问题 / 组织分工 / 表达梯度 / 调控与机制 / 结论与展望），编号+标题+一句摘要。anti_pattern：禁圆球编号。

**P3 缘起：从科普叙事到科学问题** — content / supporting / valley。左：科普文六类偏差（对照缺失、洗脱期、菌属方向、相关→因果、替代终点、样本量）；右：转化链六步。底部结论条：问题从"有没有用"改为"防御如何分配"。≥220字。anti_pattern：禁等宽双卡无连接。

**P4 研究设计：双线与因果链** — content / supporting / valley。上轨计算主线（Fig1-5），下轨湿实验 MPU，三接口。用流程节点串。底部：因果链表型→梯度→网络→机制。anti_pattern：禁散碎卡片堆。

**P5 Fig1 研究逻辑与数据景观** — content / supporting / valley。L1 图占右 62%，左文字：问题转化/双线/因果链三要点 + 17 条已核实数据源。图注承载于图下。anti_pattern：禁图缩到角落。

**P6 Fig2 组织化学表型分工** — content / supporting / valley。L1 图占右 62%，左侧：底物分工、代谢物家族分布、ODT 2×2 三要点；强调"GNPS 数据不可得→已发表结果重呈现"的诚实降级。anti_pattern：禁把降级说成完成重分析。

**P7 Fig3 组织特异表达梯度** — content / supporting / valley。L1 图占右 62%，左侧三数字锚点：MK-DK r=0.917、MK-FB r=0.565、PKS Her1A2028 log2=-2.60；底部：组织轴成立、核相伪变量。anti_pattern：禁只摆数字无判断。

**P8 Fig4 调控网络与跨组学排序** — content / hero / peak。L1 图占右 62%，左侧 KPI：M1 r=+0.967 / M2 r=-0.980 / 60 DE / 4 三重收敛基因；强调"独立复现原文结论"。anti_pattern：禁把简化 WGCNA 说成标准 WGCNA。

**P9 Fig5 可证伪机制** — content / hero / peak。L1 图占右 62%，左侧：置换 p=0.0058、观察vs预测严格区分、四条 REFUTE-if 判别实验；强调色仅用于"NOT measured"警示。anti_pattern：禁把外推预测讲成结论。

**P10 结论与展望** — ending / hero / peak。三条结论（组织轴有效/差异是量的/碳通量重分配）+ 一句话边界（多糖高产≠防御强）+ 下一步（T1-T4 判别实验 + MPU）。anti_pattern：禁烟花金装饰。
