# <img src="assets/planners-desk.svg" width="32" height="32" alt="" /> Keywords · 领域杠杆词图谱

[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-2563eb)](LICENSE)
[![Python](https://img.shields.io/badge/python-%3E%3D3.9-3776ab)](https://www.python.org)

**踏入陌生创作或专业领域前，帮你生成一份「一眼看懂核心术语 + 自带微缩示意图 + 一键可调用 AI 指令」的可交互领域地图网页，从此不用拿大白话跟 AI 瞎碰撞。**

> [Planner’s Desk](https://demyth.info/skills/) · 作者：阿祖不看 TVC（小红书同名）· [demyth.info](https://demyth.info) · [Lawyif@163.com](mailto:Lawyif@163.com)

---

<p align="center">
  <a href="https://demyth.info/skills/#keywords" title="在 Planner's Desk 展厅查看完整说明与安装">
    <img src="https://demyth.info/skills/media/keywords-preview-v1.webp" alt="Keywords 产品交互演示：陌生领域，一张杠杆词图谱" width="100%" />
  </a>
</p>

<p align="center">
  <em>陌生领域，一张杠杆词图谱：一手核验术语与 360px 概念微卡片 · <a href="https://demyth.info/skills/#keywords">在 Planner's Desk 展厅查看完整说明与安装 ↗</a></em>
</p>

<p align="center">
  <img src="assets/showcase/keywords-viewer.png" alt="Keywords 领域杠杆词交互图谱：左侧思维导图与右侧一键调度指令抽屉" width="100%" />
</p>

<p align="center">
  <em>左侧结构化思维导图 + 右侧肉眼辨别线索、混淆区分与一键调度指令抽屉</em>
</p>

## 一句话看懂：它帮你做什么

跟 AI 聊一个陌生领域时，外行只能打一长段模糊口水话（结果收获平庸的均值结果），懂行的人只抛一个真词加几个属性约束就能一步到位：

> **日常大白话（效果看运气）**：
> “帮我做一个酷炫的网页，有很多圆角小方块，边框清晰，每块大小错开，看起来像高端科技产品官网……”
>
> **用上杠杆词（稳定出彩）**：
> **`Bento Grid`** + 约束参数：不对称跨列网格（1:1 / 2:1 / 2:2 视觉重心比例）+ 严格统一 12px 槽距 + 单卡只载一个核心指标。

**Keywords** 会先帮你摸清一个领域的真实骨架、查一手经典文献实锤术语，再编译成一份**带精雕微卡片的单文件交互网页**和纯文本索引：

```text
你想吃透的创作或专业领域（如网页动效 / 版式设计 / 某学科方法体系）
  → 1. 判别真实诉求：问单一概念直接当场讲透；要改图直接转执行；要长期调用才建完整图谱
  → 2. 梳理主分支骨架 + 一手经典文献核验（严禁自造黑话，中英术语必须同源实锤）
  → 3. 为每个概念定制专属微图示卡片（16:9 / 1:1 / 9:16 独立清晰可读）
  → 4. 编译交付：离线单文件交互导图网页（含一键复制参数指令的抽屉）+ 纯文本索引
```

---

## 什么时候选我 vs 选别的 Skill

| 你的当下需求 | 用哪个 Skill | 分工 |
| --- | --- | --- |
| 想系统吃透一个陌生创作/专业领域的话语体系，拿到可逛的术语地图与一键 Prompt | **本 Skill (`keywords`)** | 负责三路分流、一手出处核验、单概念微卡片与交互导图编译 |
| 只想做单点业务难题的高摩擦碰撞推导，不需要建领域词库 | [`sparkling`](https://github.com/thePlannerIvan/sparkling) | 专攻具体业务反常与卡点的多轮认知碰撞 |
| 已经知道自己要画什么图，想直接制作可编辑商业架构图或 PPT | [`planners-board`](https://github.com/thePlannerIvan/planners-board) | 负责商业视觉画布编排与 PPTX / PDF 交付 |
| 想把一门方法或流程直接沉淀成可复用的 Agent Skill | [`planning-before-create-skill`](https://github.com/thePlannerIvan/planning-before-create-skill) | 负责 Skill 工程化设计与静态检查 |

---

## 30 秒上手与安装

### 方式一：通用 Agent 平台（Claude Code / Codex / Antigravity / Cursor，零插件即用）

**安装提示词（直接发给你的 Agent）**：

```text
请帮我安装 keywords Skill：使用 npx skills add 安装 https://github.com/thePlannerIvan/keywords。
```

或自己手动在终端运行（仅需 **Python 3.9+ 标准库**，零第三方包与额外公共依赖）：

```bash
npx skills add https://github.com/thePlannerIvan/keywords --skill keywords -y
```

### 方式二：DSH（DeepSeek Harness 桌面端）用户

如果你使用 DeepSeek Harness（DSH），可以通过一键安装器 [Planners Form](https://github.com/thePlannerIvan/planners-form) 在设置页勾选安装 `keywords`；生成的单文件交互导图网页会自动兼容 DSH 侧栏与普通本地浏览器，无需额外安装插件。

### 装完怎么对 AI 开口？（直接复制）

```text
用 $keywords 帮我系统建立一份「网页动效与微交互（Micro-interactions）」的杠杆词图谱：
梳理清楚核心流派、给出每个词肉眼可见的辨别特征和易混对比，带参数槽位 Prompt，并编译一份交互网页给我逛。
```

---

<details>
<summary>开发者说明：交付结构、CLI、外部前置与方法论细节（普通用户可忽略）</summary>

### 为什么叫“杠杆词”与 360px 微视口契约

- **杠杆词结构**：核心杠杆词（Anchor）+ 2–3 个具体属性约束（Slots），把模糊描述收束成可稳定复现的专业指令。
- **360px 基准微卡片**：每个概念独立绘制一张专属比例（`16:9` / `1:1` / `9:16`）微卡片，塞进 370px 侧栏抽屉依然清晰可读。
- **外部前置 Skill（工具可换、步骤不跳）**：建图谱前必须完成「领域建图 → 一手取证」两步。若环境已安装 Matt Pocock 开源的 [`wayfinder` 与 `research`](https://github.com/mattpocock/skills)（MIT，不随本仓库分发），会直接调用两者协同完成；未安装时使用等价的领域建图与一手取证流程替代，绝不跳过核验。

### 标准交付产物结构

```text
<atlas-folder>/
├── index.md              # 与 atlas.json 同步的纯文本总览索引，方便人浏览或 Agent grep 检索
├── media/                # 以 360px 为基准视口的单节点独立微卡片（SVG / 动效）
├── atlas.json            # 结构化真源（校验与编译输入：branches, nodes, cues, distinctions, prompt, sources）
└── viewer.html           # 由 atlas.json 编译生成的离线单文件交互式思维导图（含 Inspector 属性抽屉）
```

### 校验与编译 CLI

```bash
# 1. 数据契约校验（ID 唯一性、必填字段等）
python3 scripts/validate_atlas.py evals/fixtures/bento-atlas.json

# 2. 编译离线单文件交互式图谱页
python3 scripts/build_viewer.py evals/fixtures/bento-atlas.json --output /tmp/bento-viewer.html
```

### 目录结构

```text
keywords/
├── SKILL.md                   # 三路分流、五步流程、360px 单节点契约与 atlas schema
├── assets/                    # viewer 骨架与自包含 DSH 令牌（MIT）
├── references/                # 杠杆词晋升测试、图谱结构、可视化规范与架构边界
├── scripts/                   # validate_atlas.py 与 build_viewer.py
└── evals/                     # 评测集与 bento-atlas 样例
```

</details>

---

## 品牌边界、开源协议与商业合作

- **许可协议**：本项目以 [AGPL-3.0-only](LICENSE) 发布，可商业使用，修改版或网络服务须公开源码。随附的 DSH 设计令牌（`assets/dsh-tokens.css`）遵循 MIT 许可，完整说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 与 [assets/dsh-tokens.LICENSE.txt](assets/dsh-tokens.LICENSE.txt)。
- **署名边界**：作者归属保留在 [NOTICE](NOTICE) 与流程文档中，生成给你的图谱与交互网页默认不带作者署名；品牌与二开要求见 [TRADEMARK.md](TRADEMARK.md)。
- **商业支持**：行业专有杠杆词资产库构建、企业设计/研发系统接入或闭源授权，请联系 `Lawyif@163.com` 或访问 [demyth.info](https://demyth.info)，详见 [COMMERCIAL.md](COMMERCIAL.md)。

## 相关项目

- [Sparkling](https://github.com/thePlannerIvan/sparkling) —— 高认知摩擦力业务研讨对手
- [Planners Board](https://github.com/thePlannerIvan/planners-board) —— 商业视觉画布与 PPTX/PDF 导出工作台
- [Planning Before Create Skill](https://github.com/thePlannerIvan/planning-before-create-skill) —— Skill 工程设计与静态体检工具

## English Summary

Keywords builds interactive "Leverage Words Atlases" for unfamiliar creative or technical domains. Instead of feeding vague prompts to AI, users get a single-file interactive mind map (`viewer.html`) with verified primary-source terminology, crisp 360px concept micro-cards, visual distinction cues, and copy-ready parameterized prompts.
