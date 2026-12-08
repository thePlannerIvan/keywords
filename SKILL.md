---
name: keywords
description: 为具体创作与专业领域构建好用的「杠杆词图谱 / 工具清单」。用直观的思维导图、针对性的最佳可视化呈现（UI动效、真实图片、结构图）和一键指令，帮助人快速看懂、即刻调用该领域的关键术语。
---

# Keywords：领域杠杆词图谱与工具清单

> 来源识别：Keywords 由阿祖不看 TVC 创建与维护；小红书同名账号，https://demyth.info，Lawyif@163.com。署名用于确认来源与开源归属，可出现在仓库文档与工作过程页面，默认不写入最终交付物。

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

> **外部前置依赖（工具可换、步骤不跳）**：`wayfinder` 与 `research` 是来自 [Matt Pocock 开源 Skill 集 (`mattpocock/skills`)](https://github.com/mattpocock/skills)（MIT，Copyright (c) 2026 Matt Pocock）的外部 Skill，不随本仓库分发。环境已安装时顺序调用 `/wayfinder` 与 `/research`；未安装时直接按 Step 1–2 执行等价的领域建图与一手取证，绝不跳过核验。

1. **Step 1 · 领域建图（分支定骨架）**
   - 环境已安装 `wayfinder` 时先调用 `/wayfinder`，否则直接执行等价领域建图。
   - 摸清目标问题的决策边界、主要流派与核心分歧，收敛为 **3–5 个清晰、互斥且支撑目标决策的主分支（Branches）**。
   - **完成判据**：根节点锚定当前问题，每个分支对应真实决策维度而非泛学科分类。
2. **Step 2 · 一手取证与术语外部锚定**
   - 环境已安装 `research` 时紧接着调用 `/research`，否则直接执行等价的一手文献与规范调研。
   - 沿主分支挖掘一手文献、经典著作、权威规范或标杆工程，核实候选词的定义、出处、可观察特征与反例。
   - **外部锚定守则**：图谱中的每个专业名词都须逐一取证——须以该名称、该含义出现在权威一手来源中（仅搜到字面不算），中英文名成对出自同一来源，不把自造中英名互相作证；查无权威出处的词仅两条出路：显式标注为**自造**，或放弃造词、直接描述动作。
   - **完成判据**：每个纳入术语均有可核查的一手出处与真实特征，无凭空臆造词。
3. **Step 3 · 筛选杠杆词与编写调度指令**
   - 按 [references/leverage-words.md](references/leverage-words.md) 的晋升测试筛选术语（仅把能改变决策或 AI 指令的词晋升为 `keyword`，其余作支撑节点），按 [references/knowledge-graph.md](references/knowledge-graph.md) 组织节点角色与层级。
   - 按下方 `atlas.json` 契约补齐每个 `keyword` 的本质、特征、区分、槽位指令与可观察示例（缺素材时的显式声明规则见 [references/leverage-words.md](references/leverage-words.md)）。
   - **完成判据**：全部 `keyword` 均通过可观察示例、相邻区分与槽位指令检查。
4. **Step 4 · 装配单节点微卡片（360px 基准视口）**
   - 为每个概念单独制作**单节点微型卡片（Single Concept Micro-Card）**存入 `media/`，按概念物理形态选画幅比（介质选择与 Viewer 细节见 [references/presentation.md](references/presentation.md)）：
     - **横向对比 / 动效 / 双向对照**：`16:9`（基准 `viewBox="0 0 360 200"`）
     - **架构拓扑 / 网格系统 / 卡片组件**：`1:1` 或 `4:3`（`viewBox="0 0 360 360"` 或 `360 270`）
     - **移动端界面 / 垂直阅读动线 / 状态流**：`9:16` 或纵向自适应（基准宽 `360px`，高度自然撑开）
     - **底层代码与参数规范**：高对比度代码微卡片，高亮关键属性槽位（如 `clip-path`、`stagger`、`spring`）
   - **基准视口与字阶契约**：遵循 [references/presentation.md](references/presentation.md) 的 360px 基准宽度单概念微卡规范（标题 `12px–14px`、正文/注释 `10px–12px`、线条 `1px–2px`）。
   - **完成判据**：每张微卡片在 360px–440px 抽屉宽度下清晰可读、无文字缩微或裁切。
5. **Step 5 · 编写真源、校验并编译双视图**
   - 编写结构化真源 `atlas.json` 与同步的纯文本索引 `index.md`（`atlas.json` 与 `index.md` 为可编辑真源且保持语义同步；`viewer.html` 为编译产物，后续改动只改真源再重编，不手改生成的 HTML）。
   - 运行 `validate_atlas.py` 校验数据结构，再调用 `build_viewer.py` 编译单文件交互图谱 `viewer.html`。
   - **完成判据**：`validate_atlas.py` 返回 `OK`，`viewer.html` 编译成功且 `index.md` 与 `atlas.json` 内容一致。

---

## 三、按需参考

| 当前场景 | 参考文档 |
|---|---|
| 评估候选词是否晋升为杠杆词、编写指令脚手架与排查失效模式 | [references/leverage-words.md](references/leverage-words.md) |
| 设计问题根节点、节点角色（`decision`/`dimension`/`concept`/`keyword`）、关系边与停止扩展边界 | [references/knowledge-graph.md](references/knowledge-graph.md) |
| 按概念形态匹配最佳可视化介质、Viewer 交互机制与缺失素材兜底 | [references/presentation.md](references/presentation.md) |
| 核对模块职责边界、研究包与图谱分离、真源与编译视图分离 | [references/architecture.md](references/architecture.md) |

---

## 四、交付结构与 `atlas.json` 契约

### 1. 交付目录结构

```text
<atlas-folder>/
├── index.md              # 与 atlas.json 同步的知识图谱总览索引（供人浏览与 Agent grep）
├── media/                # 单节点独立可视化微卡片库（以 360px 宽为基准自适应）
│   ├── cue-concept-a.svg # 概念 A 单体演示（如 16:9 360x200）
│   └── cue-concept-b.svg # 概念 B 单体演示（如 9:16 360x380）
├── atlas.json            # 结构化真源（校验与编译输入）
└── viewer.html           # 由 atlas.json 编译生成的单文件交互式思维导图
```

### 2. `atlas.json` 完整数据契约（Schema 规范）

```json
{
  "title": "图谱标题 (string, 必填)",
  "question": "本图谱解决的核心业务/创作问题 (string, 必填)",
  "branches": [
    {
      "id": "branch-id (string, 必填, kebab-case)",
      "label": "分支分类名称 (string, 必填)"
    }
  ],
  "nodes": [
    {
      "id": "node-id (string, 必填, 全局唯一 kebab-case)",
      "label": "中英文标题 / 概念名 (string, 必填)",
      "kind": "keyword | decision | dimension | concept (string, 必填)",
      "branch": "所属 branch-id (string, 必填)",
      "parent": "父级 node-id (string, 选填, 用于形成多级层级树)",
      "summary": "一句话核心本质解释 (string, 必填)",
      "why": "为什么成立 / 解决什么核心痛点 (string, 选填)",
      "cues": [
        "真实成品中可肉眼观察到的客观特征 1 (string)",
        "客观特征 2 (string)"
      ],
      "distinctions": [
        {
          "label": "不是...",
          "text": "与最容易混淆的相邻概念的关键区别"
        }
      ],
      "prompt": "可直接调用的 AI 指令模板，带参数槽位约束 (string, keyword 角色必填)",
      "examples": [
        {
          "title": "单节点演示标题 (string)",
          "caption": "一句话视觉解读说明 (string)",
          "src": "media/node-specific-cue.svg (string, 建议 360x200 画幅单节点素材)",
          "type": "image",
          "alt": "无障碍说明 (string)"
        }
      ]
    }
  ],
  "sources": [
    {
      "label": "权威出处名称 / 作者 / 文献 / 专著 (string, 必填)",
      "url": "出处链接或文献书号 (string, 必填)"
    }
  ]
}
```

---

## 五、内置工具命令

无需手写前端代码，直接使用内置工具完成校验与编译：

1. **轻量数据自检**：
   ```bash
   python3 scripts/validate_atlas.py <path/to/atlas.json>
   ```
   *检查 JSON 结构完整性、节点 ID 唯一性与基本字段。*

2. **一键编译可视化看板**：
   ```bash
   python3 scripts/build_viewer.py <path/to/atlas.json> --output <path/to/viewer.html>
   ```
   *将 `atlas.json` 注入思维导图与右侧 Inspector 抽屉模板，生成离线单文件 `viewer.html`。*
