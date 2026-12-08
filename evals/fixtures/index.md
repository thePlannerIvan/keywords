# Bento 风格：产品介绍页

> 核心问题：如何让 AI 做出模块化但仍然有主叙事的产品介绍页？

## 分支与术语

### 布局结构 (`layout`)

- **模块化布局** (`layout`, `concept`)：把复杂内容拆成可独立扫描的内容单元。
  - **Bento 风格** (`bento`, `keyword`, parent: `layout`)：用不同尺寸的模块组织信息，但保持整体秩序。
    - 为什么有用：帮助 AI 同时理解模块化结构、扫描效率和页面节奏。
    - 可观察特征：模块尺寸有变化；每个模块有明确内容边界；留白和对齐维持整体秩序。
    - 区分（不是卡片堆叠）：模块之间仍然服务于同一个主叙事，不是把每个信息都做成独立卡片。
    - 调度指令：`使用 Bento 式模块化布局组织产品信息，但保留单一主叙事、清晰视觉层级和克制的模块数量。`
    - 素材状态：待补充真实 Bento 页面截图或 360px 结构微卡片。

### 信息层级 (`hierarchy`)

- **视觉层级** (`hierarchy`, `concept`)：让用户知道先看什么、再看什么。

## 跨分支关系（仅文字记录）

- `layout` includes `bento`
- `bento` depends on `hierarchy`

## 权威出处

- [Example source placeholder](https://example.com)
