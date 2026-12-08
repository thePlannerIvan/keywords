# Knowledge Graph

## Root it in a question

The root is the user's current question, not the entire discipline. The first layer below it contains decisions the user must make. Later layers name the concepts that improve those decisions.

```text
question -> decision -> dimension -> concept -> contrast -> example -> command
```

Use a tree when the main relationship is general-to-specific. Add typed edges only when they explain something a tree cannot:

- includes;
- depends on;
- contrasts with;
- responds to;
- is an example of;
- is evidenced by.

Every edge must answer a reader's question. Decorative connections make a graph look intelligent while reducing its teaching value.

> **Viewer rendering note:** `keywords-viewer.html` currently renders **only** the `root -> branches -> nodes` (`branch`/`parent`) tree and does **not** render `edges`. Record cross-branch relationships explicitly in `index.md` (and optionally in `atlas.json`'s `edges` for text/grep metadata).

## Node roles

- **Decision:** what the user must choose or judge.
- **Dimension:** the variable that changes that decision.
- **Concept:** a named professional idea.
- **Keyword:** a concept strong enough to change an instruction.
- **Example:** an observable artifact, excerpt, image, clip, or diagram.
- **Source:** where the meaning or example can be checked.

The HTML Viewer can combine these roles visually, while `atlas.json` (via `kind`, `examples`, and `sources`) and `index.md` must name them explicitly so both the Viewer and grep-based retrieval stay aligned.

## Scale

Stop expanding a branch when new terms no longer change the target decision, command, or observable distinction. A narrow atlas is better than a complete-looking field map that the user cannot navigate.
