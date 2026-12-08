# Presentation

## Match the medium to the concept

Use the least elaborate representation that makes the intended difference obvious:

| Need | Preferred view |
|---|---|
| See the whole and current position | problem-rooted tree with detail panel |
| Compare neighboring terms | paired examples with the decisive difference marked |
| Understand image style | real local image, crop, caption, and source |
| Understand motion (new atlases) | annotated frame strip, before/after SVG, or GIF/WebP micro-card |
| Understand invisible structure | annotated SVG diagram or before/after overlay |
| Understand instruction leverage | plain sentence, professional command, observable effect |

## Viewer behavior & micro-card contract

- The atlas renders as an interactive, zoomable, draggable SVG mindmap tree (zero-dependency layout) driven solely by `branches` and each node's `branch` / optional `parent` (`edges` are not rendered in the Viewer).
- `scripts/build_viewer.py` compiles a standalone offline HTML page with dark/light mode support that runs both standalone and inside the DSH review sidebar.
- Clicking a node opens the right-hand Inspector slide-over drawer (keyboard navigation with Arrow keys, `J`/`K` keyword stepper, `Esc` to close):
  - The Inspector stage is calibrated to a **360px base width** (expanding naturally up to ~380px max height).
  - Author each concept visual as an independent micro-card sized for this 360px width (SVGs declare `viewBox="0 0 360 [height]"` in 16:9, 1:1, 4:3, or 9:16 ratios; title `12px–14px`, body/labels `10px–12px`, strokes `1px–2px`), never a composite multi-concept poster.
  - **Built-in motion sandbox scope:** the Viewer's interactive HTML/CSS replay demos are hardcoded for 20 pre-bundled motion-concept node IDs (`progressive-reveal`, `callout`, `kinetic-typography`, `mask-reveal`, `parallax`, `data-draw-in`, `shared-element-continuity`, `timing`, `easing`, `anticipation`, `overshoot-settle`, `stagger`, `choreography`, `hold`, `beat-sync`, `motion-brief`, `reduced-motion`, `motion-budget`, `knowledge-explainer`, `commercial-story`). Any other node ID—including all new atlases—uses the static image/SVG path below.
  - **Media rendering (`examples[0].src`):** for non-pre-bundled nodes, the stage renders only `examples[0].src` inside an `<img>` element (static SVG, PNG, WebP, or animated GIF/SVG); `examples[1+]` and `examples[0].caption` are not rendered in the stage.
  - Every `keyword` node displays its `prompt` in a one-click copy box, with `[slot]` tokens highlighted automatically.
- **Missing local media:** when local media is not yet available, omit the `examples` entry rather than writing an empty or missing `src` (the Viewer ignores `examples[0]` without a truthy `src` and falls back to `node.label` + `node.summary`, and `validate_atlas.py` rejects empty/missing `src`). Record the missing-media gap explicitly in `index.md` and the node's `why` field (or top-level `unresolved`).

The Viewer is a shared tool. Feed validated `atlas.json` data into `build_viewer.py` rather than hand-editing generated HTML.
