---
name: keywords
description: 为陌生或专业领域构建杠杆词图谱（Leverage Words Atlas）：梳理决策分支、一手核验术语、配 360px 单概念微卡片与槽位调度指令，并编译离线交互思维导图与 Markdown 索引。
---

# Keywords：领域杠杆词图谱与工具清单

> 来源：阿祖不看 TVC · [demyth.info](https://demyth.info) · `Lawyif@163.com`。保留 Skill 的来源识别；最终交付图谱与网页默认不带作者署名。

将陌生或专业领域的概念体系，沉淀为一份直观、可检索、开箱即用的**杠杆词图谱（Leverage Words Atlas）**。

**杠杆词（Leverage Word）**是能直接改变决策与 AI 输出质量的权威锚点词；一条可调用的调度指令由**核心杠杆词（Anchor）+ 2–3 个具体属性约束（Slots）**组成，并配以肉眼可见特征、易混边界与可观察示例。

---

## 一、先定路由

不是所有术语提问都需要建图谱。先三选一再行动：

| 路由 | 适用情况 | 行动 |
|---|---|---|
| **建图谱（主路）** | 需要长期复用的领域导航、快速看懂并即刻调用、交付可浏览的交互资产 | 执行下方五步流程，产出 `atlas.json`、`index.md`、`media/` 与 `viewer.html` |
| **直接解释** | 只问单个概念或一组术语的含义（如「什么是视觉层级」） | 直接解释并给一个具体例子，不建图谱、不启前置流程；已有图谱时直接引用 |
| **转执行** | 用户要求直接按某概念动手改东西（如「把这个页面改成 Bento 风格」） | 交给对应执行能力，本 Skill 只给词与判据；仅当用户同时存在知识缺口时补建小型图谱 |

**范围守则**：始终以用户当前的具体问题与目标决策为根节点；新词不再改变目标决策、调度指令或可观察区分时即停止扩展，不做百科全书式铺盘。

---

## 二、建图谱工作流程

> **外部前置（工具可换、步骤不跳）**：环境已安装 `wayfinder` / `research` 时按顺序调用；未安装时直接按 Step 1–2 执行等价的领域建图与一手取证，保持核验完整。

1. **Step 1 · 领域建图（分支定骨架）**
   - 环境已安装 `wayfinder` 时先调用 `/wayfinder`，否则直接执行等价领域建图。
   - 摸清目标问题的决策边界、主要流派与核心分歧，收敛为 **3–5 个清晰、互斥且支撑目标决策的主分支（Branches）**。
   - **完成判据**：根节点锚定当前问题，每个分支对应真实决策维度而非泛学科分类。
2. **Step 2 · 一手取证与术语外部锚定**
   - 环境已安装 `research` 时紧接着调用 `/research`，否则直接执行等价的一手文献与规范调研。
   - 沿主分支挖掘一手文献、经典著作、权威规范或标杆工程，核实候选词的定义、出处、可观察特征与反例。
   - **外部锚定守则**：图谱中的每个专业名词须逐一取证——须以该名称、该含义出现在权威一手来源中（仅搜到字面不算），中英文名成对出自同一来源，不把自造中英名互相作证；查无权威出处的词仅两条出路：显式标注为**自造**，或直接描述动作。
   - **完成判据**：每个纳入术语均有可核查的一手出处与真实特征，无凭空臆造词。
3. **Step 3 · 筛选杠杆词与编写调度指令**
   - 按 [references/leverage-words.md](references/leverage-words.md) 的晋升测试筛选术语（仅把能改变决策或 AI 指令的词晋升为 `keyword`，其余作支撑节点），按 [references/knowledge-graph.md](references/knowledge-graph.md) 组织节点角色与层级（Viewer 仅按 `branch`/`parent` 渲染层级树，跨分支关系记入 `index.md`）。
   - 按 [references/atlas-schema.md](references/atlas-schema.md) 规划每个 `keyword` 的本质、特征、区分、槽位指令与示例媒体；若某节点暂无本地素材，省略 `examples` 项并将缺口写入 `index.md` 与节点 `why`（不写空 `src`）。
   - **完成判据**：全部 `keyword` 均通过可观察示例、相邻区分与槽位指令检查。
4. **Step 4 · 装配单节点微卡片（360px 基准视口）**
   - 为每个概念单独制作静态 SVG 或图片**单节点微卡片（Single Concept Micro-Card）**存入 `media/`（Viewer 内置动效沙盒仅覆盖 20 个既有动效样例 `id`，新图谱统一通过 `examples[0].src` 的静态 SVG/图片呈现；介质与字阶细节见 [references/presentation.md](references/presentation.md)）：
     - **横向对比 / 帧序列 / 双向对照**：`16:9`（`viewBox="0 0 360 200"`）
     - **架构拓扑 / 网格系统 / 卡片组件**：`1:1` 或 `4:3`（`viewBox="0 0 360 360"` 或 `360 270`）
     - **移动端界面 / 垂直阅读动线 / 状态流**：`9:16` 或纵向自适应（基准宽 `360px`，高度自然撑开）
     - **底层代码与参数规范**：高对比度代码微卡片，高亮关键属性槽位
   - **完成判据**：每张微卡片在 360px–440px 抽屉宽度下清晰可读、无文字缩微或裁切，且均落盘在 `media/`。
5. **Step 5 · 编写真源、校验并编译双视图**
   - 按 [references/atlas-schema.md](references/atlas-schema.md) 编写结构化真源 `atlas.json` 与同步的纯文本索引 `index.md`（两者为可编辑真源且保持语义同步；`viewer.html` 为编译产物，后续改动只改真源再重编）。
   - 运行 `validate_atlas.py` 校验必填字段、引用完整性、本地 `examples[].src` 与同目录 `index.md`，再调用 `build_viewer.py` 编译离线单文件 `viewer.html`。
   - **完成判据**：`validate_atlas.py` 退出码 `0` 且输出 `OK`，`viewer.html` 编译成功且 `index.md` 与 `atlas.json` 语义同步。

---

## 三、按需参考

| 当前场景 | 参考文档 |
|---|---|
| 查看交付目录结构、`atlas.json` 完整 Schema、硬校验项与 Viewer 渲染边界 | [references/atlas-schema.md](references/atlas-schema.md) |
| 评估候选词是否晋升为杠杆词、编写指令脚手架与排查失效模式 | [references/leverage-words.md](references/leverage-words.md) |
| 设计问题根节点、节点角色（`decision`/`dimension`/`concept`/`keyword`）与停止扩展边界 | [references/knowledge-graph.md](references/knowledge-graph.md) |
| 按概念形态匹配可视化介质、360px 微卡片字阶与 Viewer 实际交互行为 | [references/presentation.md](references/presentation.md) |
| 核对模块职责边界、研究包与图谱分离、真源与编译视图分离 | [references/architecture.md](references/architecture.md) |

---

## 四、内置工具（Tools）

| 命令 | 用途与输入 | 调用时机（Seam） | 结果消费 |
|---|---|---|---|
| `python3 scripts/validate_atlas.py <path/to/atlas.json>` | 校验 `atlas.json` 必填字段、`branch`/`parent` 引用、本地 `examples[].src` 文件与同目录 `index.md` | Step 5 写完真源后、编译前 | 退出码 `0` 输出 `OK` 才进入编译；非零时按 stderr 逐项修复 |
| `python3 scripts/build_viewer.py <path/to/atlas.json> --output <path/to/viewer.html>` | 将 `atlas.json` 注入思维导图与 Inspector 模板，生成离线单文件 `viewer.html` | `validate_atlas.py` 通过后 | 确认写出目标 `viewer.html` 并打开给用户浏览 |
