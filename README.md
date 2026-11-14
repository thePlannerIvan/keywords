# Keywords · 领域杠杆词图谱

[![License: AGPL-3.0](https://img.shields.io/badge/license-AGPL--3.0-2563eb)](LICENSE)
[![Python](https://img.shields.io/badge/python-%3E%3D3.9-3776ab)](https://www.python.org)

**踏入陌生创作或专业领域前，帮你生成一份「一眼看懂核心术语 + 自带微缩示意图 + 一键可调用 AI 指令」的可交互领域地图网页，从此不用拿大白话跟 AI 瞎碰撞。**

> 作者：阿祖不看 TVC（小红书同名）· [demyth.info](https://demyth.info) · [Lawyif@163.com](mailto:Lawyif@163.com)

---

## 一句话看懂：它帮你做什么

跟 AI 聊一个陌生领域时，外行只能打一长段模糊口水话（结果收获平庸的均值结果），懂行的人只抛一个真词加几个属性约束就能一步到位：

> **日常大白话（效果看运气）**：
> “帮我做一个酷炫的网页，有很多圆角小方块，边框清晰，每块大小错开，看起来像高端科技产品官网……”
>
> **用上杠杆词（稳定出彩）**：
> **`Bento Grid`** + 槽位约束：不对称跨列网格（1:1 / 2:1 / 2:2 视觉重心比例）+ 严格统一 12px 槽距 + 单卡只载一个核心指标。

**Keywords** 会先把陌生领域摸透、对照经典一手资料筛出真正管用的 **“杠杆词”**，再编译成一份**带 SVG/动效微卡片的单文件交互网页（`viewer.html`）** 和供你自己检索的纯文本索引（`index.md`）。

---

## 不是什么词都建网站：先按你的真实需要分流

每次提问都会先选最省力、最合算的路线，不把简单问题复杂化：

| 你的问题类型 | 本 Skill 怎么处理 | 拿到什么结果 |
| --- | --- | --- |
| **建图谱（主路）**：“我想系统吃透网页动效 / 排版 / 某学科的话语体系并反复调用” | 先摸清分支骨架 → 查一手经典文献实锤术语（严禁自造词）→ 画 360px 独立小卡片 → 编译交付 | 可交互思维导图网页 `viewer.html` + `media/` 卡片库 + `index.md` |
| **直接解释**：“‘视觉层级’和‘对比度’到底什么区别？” | **直接当场讲透**，不建整套图谱也不绕弯 | 一段清晰的人话对比与可观察特征 |
| **转执行**：“用刚才说的 Bento Grid 把我这个页面改了” | 只输出核心词判据和关键属性约束槽位，把话筒交还执行工具 | 可直接喂给前端 / 设计 Skill 的精准参数清单 |

---

## 核心特色：为什么生成出来的图谱真正好用

- **中英出处双实锤，不许 AI 瞎造黑话**：每个纳入图谱的词必须同时在一手经典文献或权威工程规范里找到实证来源，凑不出可靠出处就老实标记「自造/动作描述」，决不用假学术词唬人。
- **按 360px 卡片精做微图示，不再生成缩小到 3px 的乱海报**：每个概念配有专属比例（16:9 横向动效、1:1 网格架构、9:16 竖屏界面）的单节点卡片，哪怕放进 370px 的编辑器侧边栏也字迹清晰。
- **右侧自带“抄作业”属性抽屉**：在 `viewer.html` 里点中任意概念，直接看到「肉眼怎么辨别它、它和易混词不是啥、附带参数槽位的一键 Prompt」并一点复制。

---

## 快速开始与安装

### 1. Codex / Claude Code 用户（独立克隆即可用，零公共依赖）

```bash
npx skills add https://github.com/thePlannerIvan/keywords --skill keywords
```

或克隆到本地 Skill 目录：

```bash
git clone https://github.com/thePlannerIvan/keywords.git ~/.claude/skills/keywords
# 或
git clone https://github.com/thePlannerIvan/keywords.git ~/.codex/skills/keywords
```

### 2. 直接这样开始（示例指令）

```text
使用 $keywords 帮我系统建立一份「网页动效与微交互（Micro-interactions）」的杠杆词图谱：
梳理清楚核心流派、给出每个词肉眼可见的辨别特征和易混对比，带参数槽位 Prompt，并编译一份 viewer.html 给我逛。
```

### 运行时依赖与可选搭档

- **本机环境**：只需要 **Python 3.9+ 标准库**，不装第三方 Python 包、也不用 API Key。
- **独立运行无额外依赖**：构建网页所需的 DSH 视觉令牌（MIT）已自带镜像在 `assets/dsh-tokens.css`，**不依赖安装 `planners-review-core`**；但生成的单文件网页本身保留了 `{{REVIEW_BRIDGE}}` 注入点，在 DSH 侧栏和普通浏览器里都能流畅打开。
- **配合探索前置 Skill（可选）**：当环境里装有 Matt Pocock 开源的 [`wayfinder` 与 `research`](https://github.com/mattpocock/skills)（MIT）时会自动协同先定域骨架、再挖一手出处；缺少它们时会自动用等价的多步取证流程替代，不跳过一手验证。

---

<details>
<summary>开发者与方法论细节：底层原理、交付目录契约、验证命令与 DSH 令牌同步（普通用户可忽略）</summary>

### 为什么叫“杠杆词”？（理论背景）

大语言模型在高维语义空间中采样：日常口水话会让注意力弥散，收敛回全网平均水平（AI Slop）；来自领域权威文献与经典专著的术语加上 2～3 个属性槽位（$\text{专业调度指令} = \text{核心杠杆词} + \text{属性槽位约束}$），则充当高信噪比的“方向舵”，在降低人类记忆负荷（Herbert Simon 组块理论）的同时精准对齐专业语料流形。

### 标准交付产物结构

```text
<atlas-folder>/
├── index.md              # 纯文本总览索引，方便人浏览或 Agent grep 快速检索
├── media/                # 以 360px 为基准视口的单节点独立微卡片（SVG / 动效）
├── atlas.json            # 结构化数据源（branches, nodes, cues, distinctions, prompt, sources）
└── viewer.html           # 离线单文件交互式思维导图（含 Inspector 属性抽屉）
```

### 校验与编译 CLI

```bash
# 1. 数据契约校验（ID 唯一性、必填字段等）
python3 scripts/validate_atlas.py evals/fixtures/bento-atlas.json

# 2. 编译离线单文件交互式图谱页
python3 scripts/build_viewer.py evals/fixtures/bento-atlas.json --output /tmp/bento-viewer.html
```

*(Monorepo 维护提示：`assets/dsh-tokens.css` 源自 `00-system/planners-review-core/assets/dsh-tokens.css`；当上游重跑 `vendor_dsh_tokens.py` 时，`build_viewer.py` 检测到与上游不一致会告警提示同步，可用 `cp 00-system/planners-review-core/assets/dsh-tokens.{css,LICENSE.txt} 06-agent-productivity/keywords/assets/` 更新。)*

### 仓库结构

```text
keywords/
├── SKILL.md                   三路分流、360px 单节点契约与 atlas schema
├── assets/                    viewer 骨架与 DSH 令牌镜像（MIT）
├── references/                杠杆词晋升规则、图谱结构与架构边界
├── scripts/                   validate_atlas.py 与 build_viewer.py
├── evals/                     评测集与 bento-atlas 样例
└── GOTCHAS.md
```

</details>

---

## 第三方许可、品牌边界与商业合作

- **许可协议**：本项目以 [AGPL-3.0-only](LICENSE) 发布，可商业使用，修改版或网络服务须公开源码。随附的 DSH 设计令牌（`assets/dsh-tokens.css`）遵循 MIT 许可，完整说明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) 与 [assets/dsh-tokens.LICENSE.txt](assets/dsh-tokens.LICENSE.txt)。
- **署名边界**：作者归属保留在 [NOTICE](NOTICE) 与流程文档中，生成给你的图谱与 `viewer.html` 默认不带作者署名；品牌与二开要求见 [TRADEMARK.md](TRADEMARK.md)。
- **商业支持**：行业专有杠杆词资产库构建、企业设计/研发系统接入或闭源授权，请联系 `Lawyif@163.com` 或访问 [demyth.info](https://demyth.info)，详见 [COMMERCIAL.md](COMMERCIAL.md)。
