# `atlas.json` 契约与交付目录

在编写 `atlas.json`、同步 `index.md` 或排查 `validate_atlas.py` 报错时读取。

## 交付目录结构

```text
<atlas-folder>/
├── index.md              # 与 atlas.json 同步的纯文本总览索引（必填，供人浏览与 Agent grep）
├── media/                # 单节点独立可视化微卡片（以 360px 宽为基准自适应）
│   ├── cue-concept-a.svg # 概念 A 单体微卡（如 16:9 360x200）
│   └── cue-concept-b.svg # 概念 B 单体微卡（如 9:16 360x380）
├── atlas.json            # 结构化真源（校验与编译输入）
└── viewer.html           # 由 build_viewer.py 编译生成的离线单文件交互图谱
```

## `atlas.json` 数据契约

```json
{
  "title": "图谱标题 (string, 必填)",
  "question": "本图谱解决的核心业务/创作问题 (string, 必填)",
  "branches": [
    {
      "id": "branch-id (string, 必填, 分支内唯一 kebab-case)",
      "label": "分支名称，支持「中文 (English)」双行卡片 (string, 必填)"
    }
  ],
  "nodes": [
    {
      "id": "node-id (string, 必填, 全局唯一 kebab-case)",
      "label": "中英文标题 / 概念名 (string, 必填)",
      "kind": "keyword | decision | dimension | concept (string, 必填)",
      "branch": "所属 branch-id，须存在于 branches[] (string, 必填)",
      "parent": "父级 node-id，须存在于 nodes[] 且非自身 (string, 选填)",
      "summary": "一句话核心本质解释 (string, 必填)",
      "why": "为什么成立 / 解决什么核心痛点；缺图时可在此补充素材缺口说明 (string, 选填)",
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
      "prompt": "可直接调用的 AI 指令模板，方括号 [槽位] 会自动高亮 (string, kind=keyword 必填)",
      "examples": [
        {
          "title": "单节点演示标题 (string, 选填)",
          "caption": "文字解读说明，供 index.md / 真源留档 (string, 选填)",
          "src": "media/node-specific-cue.svg (string, 有 examples 项时必填且本地文件须存在)",
          "type": "image",
          "alt": "无障碍说明 (string, 选填)"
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

## `validate_atlas.py` 硬校验项

- 顶层必填：`title`、`question` 非空字符串；`branches`、`nodes`、`sources` 均为非空数组（每个 `branch` 含唯一 `id` 与 `label`，每个 `source` 含 `label` 与 `url`）。
- 节点必填：每个节点含全局唯一 `id`、`label`、`kind`（限定 `keyword` / `decision` / `dimension` / `concept`）、有效 `branch` 引用、`summary`；`kind: "keyword"` 必填非空 `prompt`；存在 `parent` 时须指向已存在且非自身的节点 `id`。
- 媒体与索引：`examples` 数组中的每一项须含非空 `src`，本地相对路径对应文件必须存在；`atlas.json` 同目录下必须存在非空 `index.md`。

## Viewer 实际渲染边界（诚实口径）

- **树层级渲染**：`keywords-viewer.html` 只根据 `branches`、节点 `branch` 与可选 `parent` 渲染层级树，**当前不渲染 `edges`**（跨分支关系记入 `index.md`，可选保留在 `atlas.json` 供文本检索）。
- **演示暗舱（Stage）**：内置 CSS 动效沙盒仅匹配 20 个既有动效概念 `id`（如 `progressive-reveal`、`callout`、`easing`、`stagger` 等）；所有新图谱节点均通过 `<img>` 渲染 `examples[0].src`（支持静态 SVG 或 PNG/WebP/GIF 图片，且仅渲染第 1 条 `examples[0]`，不显示 `caption`）。
- **缺失素材处理**：Viewer 强依赖 `examples[0].src`——若某项无 `src` 或为空，Viewer 会忽略该 `examples` 项并回退为 `label` + `summary`，且 `validate_atlas.py` 会判错。因此暂无本地素材时，**省略 `examples` 项**，把缺图说明明确写入 `index.md` 与该节点的 `why`（或顶层 `unresolved`）。
