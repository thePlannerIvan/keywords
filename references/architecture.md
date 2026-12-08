# Keywords Architecture

## Purpose and panorama

`keywords` turns a concrete AI-assisted domain question into a small, evidence-backed vocabulary system. It maps the question into decision branches, gathers primary sources and observable examples, promotes useful terms into leverage words, authors `atlas.json` alongside a synchronized `index.md`, and compiles a reusable standalone HTML Viewer (`viewer.html`).

## Modules

| Module | Unique owner | Interface |
|---|---|---|
| Question scope | `SKILL.md` | user problem -> target decisions and scope boundary |
| Domain mapping | `wayfinder` (or Step 1 equivalent) | open domain fog -> 3–5 mutually exclusive decision branches |
| Primary-source research | `research` (or Step 2 equivalent) | branch questions -> verified terms, provenance, media, counterexamples |
| Leverage test | `references/leverage-words.md` | candidate term -> observable, contrastive, command-ready leverage word |
| Atlas contract | `references/atlas-schema.md` | `atlas.json` + synchronized `index.md` -> branches, nodes, cues, distinctions, prompts, media, sources |
| Viewer compiler | `assets/keywords-viewer.html` + `scripts/build_viewer.py` | validated `atlas.json` -> standalone `viewer.html` |
| Validation gate | `scripts/validate_atlas.py` | `atlas.json` + local `examples[].src` + sibling `index.md` -> contract pass (`OK`) or stderr errors |

## Seams

- Domain mapping hands over sharp branch questions; primary-source research hands back verified sources, terms, and observable media.
- Research hands over evidence and media; the leverage test turns them into promoted keywords, distinctions, and parameterized prompts.
- `atlas.json` is the structured source of truth for validation and Viewer compilation; `index.md` is the synchronized Markdown index for human reading and agent grep retrieval.
- `viewer.html` is the compiled interactive interface for humans; `atlas.json` and `index.md` remain the editable, model-readable sources.
- A production Skill may consume a compact pointer to `index.md` or `atlas.json`, while `keywords` itself hands off execution to production tools.

## Two truths that must stay separate

1. **Research material vs atlas:** research material records what was found and how it can be verified; the atlas organizes only the concepts needed to change decisions for the current question.
2. **Source files (`atlas.json` + `index.md`) vs generated presentation (`viewer.html`):** edit `atlas.json` (and keep `index.md` in sync), re-run `scripts/validate_atlas.py` and `scripts/build_viewer.py`; keep semantic edits in source files rather than the compiled HTML.

## Retirement rule

If a file, field, or script has no consumer in the workflow, Viewer, or validator, remove it. Keep the atlas focused on actionable terminology rather than expanding it into a general discipline encyclopedia.
