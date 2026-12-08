# Keywords Architecture

## Purpose and panorama

`keywords` turns a concrete AI-assisted domain question into a small, evidence-backed vocabulary system. It maps the question into decision branches, gathers primary sources and observable examples, promotes useful terms into leverage words, authors `atlas.json` alongside a synchronized `index.md`, and compiles a reusable standalone HTML Viewer (`viewer.html`).

## Modules

| Module | Unique owner | Interface | Does not do |
|---|---|---|---|
| Question scope | `SKILL.md` | user problem -> target decisions and boundaries | does not define the whole field |
| Domain mapping | `wayfinder` (or equivalent step) | open domain fog -> 3–5 mutually exclusive decision branches | does not store source evidence |
| Primary-source research | `research` (or equivalent step) | branch questions -> verified terms, provenance, media, counterexamples | does not decide the final keyword taxonomy |
| Leverage test | `references/leverage-words.md` | candidate term -> observable, contrastive, command-ready term | does not promote by popularity |
| Atlas source | `atlas.json` + synchronized `index.md` | question -> branches, nodes, cues, distinctions, prompts, examples, sources | does not hide semantic content only in HTML |
| Viewer tool | `assets/keywords-viewer.html` + `scripts/build_viewer.py` | `atlas.json` -> standalone `viewer.html` | does not author semantic content |
| Validation | `scripts/validate_atlas.py` | `atlas.json` -> mechanical errors/warnings | does not prove teaching quality |

## Seams

- Domain mapping hands over sharp branch questions; primary-source research hands back verified sources, terms, and observable media.
- Research hands over evidence and media; the leverage test turns them into promoted keywords, distinctions, and parameterized prompts.
- `atlas.json` is the structured source of truth for validation and Viewer compilation; `index.md` is the synchronized Markdown index for human reading and agent grep retrieval.
- `viewer.html` is the compiled interactive interface for humans; `atlas.json` and `index.md` remain the editable, model-readable sources.
- A production Skill may consume a compact pointer to `index.md` or `atlas.json`, while `keywords` itself does not take over production.

## Two truths that must stay separate

1. **Research material vs atlas:** research material records what was found and how it can be verified; the atlas organizes only the concepts needed to change decisions for the current question.
2. **Source files (`atlas.json` + `index.md`) vs generated presentation (`viewer.html`):** edit `atlas.json` (and keep `index.md` in sync), then re-run `scripts/build_viewer.py`; never hand-edit semantic content inside the generated HTML page.

## Retirement rule

If a file, field, or script has no consumer in the workflow, Viewer, or validator, remove it. Keep the atlas focused on actionable terminology rather than expanding it into a general discipline encyclopedia.
