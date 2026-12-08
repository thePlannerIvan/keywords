#!/usr/bin/env python3
"""Validate an atlas.json contract, local media files, and sibling index.md."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

VALID_KINDS = ("keyword", "decision", "dimension", "concept")
REMOTE_PREFIXES = ("http://", "https://", "data:")


def _is_non_empty_str(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_atlas(path: Path) -> tuple[list[str], int]:
    errors: list[str] = []

    try:
        raw_text = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"cannot read atlas file ({path}): {exc}"], 0
    except UnicodeDecodeError as exc:
        return [f"cannot decode atlas file ({path}): {exc}"], 0

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return [f"cannot parse JSON ({path}): {exc}"], 0

    if not isinstance(data, dict):
        return ["atlas root must be a JSON object"], 0

    atlas_root = path.parent.resolve()

    for key in ("title", "question"):
        if not _is_non_empty_str(data.get(key)):
            errors.append(f"missing required non-empty string field: {key}")

    branch_ids: set[str] = set()
    branches = data.get("branches")
    if not isinstance(branches, list) or not branches:
        errors.append("branches must be a non-empty array")
    else:
        for idx, branch in enumerate(branches):
            label_prefix = f"branches[{idx}]"
            if not isinstance(branch, dict):
                errors.append(f"{label_prefix} must be an object")
                continue
            bid = branch.get("id")
            if not _is_non_empty_str(bid):
                errors.append(f"{label_prefix} missing non-empty string id")
            else:
                if bid in branch_ids:
                    errors.append(f"duplicate branch id: {bid}")
                branch_ids.add(bid)
            if not _is_non_empty_str(branch.get("label")):
                errors.append(f"{label_prefix} missing non-empty string label")

    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a non-empty array")
    else:
        for idx, source in enumerate(sources):
            label_prefix = f"sources[{idx}]"
            if not isinstance(source, dict):
                errors.append(f"{label_prefix} must be an object")
                continue
            if not _is_non_empty_str(source.get("label")):
                errors.append(f"{label_prefix} missing non-empty string label")
            if not _is_non_empty_str(source.get("url")):
                errors.append(f"{label_prefix} missing non-empty string url")

    nodes = data.get("nodes")
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes must be a non-empty array")
        nodes = []

    node_ids: set[str] = set()
    valid_nodes: list[tuple[str, dict]] = []
    for idx, node in enumerate(nodes):
        prefix = f"nodes[{idx}]"
        if not isinstance(node, dict):
            errors.append(f"{prefix} must be an object")
            continue
        node_id = node.get("id")
        if not _is_non_empty_str(node_id):
            errors.append(f"{prefix} missing non-empty string id")
            node_tag = prefix
        else:
            if node_id in node_ids:
                errors.append(f"duplicate node id: {node_id}")
            node_ids.add(node_id)
            node_tag = node_id
            valid_nodes.append((node_id, node))

        if not _is_non_empty_str(node.get("label")):
            errors.append(f"{node_tag} missing required non-empty string field: label")

        kind = node.get("kind")
        if not _is_non_empty_str(kind) or kind not in VALID_KINDS:
            errors.append(
                f"{node_tag} invalid or missing kind (expected one of {', '.join(VALID_KINDS)})"
            )

        branch_ref = node.get("branch")
        if not _is_non_empty_str(branch_ref):
            errors.append(f"{node_tag} missing required non-empty string field: branch")
        elif branch_ids and branch_ref not in branch_ids:
            errors.append(f"{node_tag} references unknown branch id: {branch_ref}")

        if not _is_non_empty_str(node.get("summary")):
            errors.append(f"{node_tag} missing required non-empty string field: summary")

        if kind == "keyword" and not _is_non_empty_str(node.get("prompt")):
            errors.append(f"{node_tag} (keyword) missing required non-empty string field: prompt")

        if "examples" in node and node["examples"] is not None:
            examples = node["examples"]
            if not isinstance(examples, list):
                errors.append(f"{node_tag}.examples must be an array")
            else:
                for ex_idx, example in enumerate(examples):
                    ex_tag = f"{node_tag}.examples[{ex_idx}]"
                    if not isinstance(example, dict):
                        errors.append(f"{ex_tag} must be an object")
                        continue
                    src = example.get("src")
                    if not _is_non_empty_str(src):
                        errors.append(
                            f"{ex_tag} missing non-empty src "
                            "(record missing-media notes in index.md or node.why instead)"
                        )
                        continue
                    stripped_src = src.strip()
                    if not stripped_src.lower().startswith(REMOTE_PREFIXES):
                        clean_src = stripped_src.split("?", 1)[0].split("#", 1)[0]
                        src_path = Path(clean_src)
                        if not clean_src:
                            errors.append(f"{ex_tag}.src local file path is empty: {src}")
                        elif src_path.is_absolute():
                            errors.append(f"{ex_tag}.src must not be an absolute path: {src}")
                        else:
                            resolved = (atlas_root / src_path).resolve()
                            if not resolved.is_relative_to(atlas_root):
                                errors.append(f"{ex_tag}.src escapes atlas directory: {src}")
                            elif not resolved.is_file():
                                errors.append(f"{ex_tag}.src local file not found: {src}")

    parent_map: dict[str, str] = {}
    for node_id, node in valid_nodes:
        if "parent" in node and node["parent"] is not None:
            parent_ref = node["parent"]
            if not _is_non_empty_str(parent_ref):
                errors.append(f"{node_id}.parent must be a non-empty string when provided")
            elif parent_ref == node_id:
                errors.append(f"{node_id}.parent cannot reference itself")
            elif parent_ref not in node_ids:
                errors.append(f"{node_id}.parent references unknown node id: {parent_ref}")
            elif node_id not in parent_map:
                parent_map[node_id] = parent_ref

    visited: set[str] = set()
    reported_cycles: set[tuple[str, ...]] = set()
    for start_id in parent_map:
        if start_id in visited:
            continue
        visiting: dict[str, int] = {}
        trail: list[str] = []
        cur: str | None = start_id
        while cur is not None and cur not in visited:
            if cur in visiting:
                cycle_nodes = trail[visiting[cur]:]
                min_idx = min(range(len(cycle_nodes)), key=cycle_nodes.__getitem__)
                canon = tuple(cycle_nodes[min_idx:] + cycle_nodes[:min_idx])
                if canon not in reported_cycles:
                    reported_cycles.add(canon)
                    cycle_str = " -> ".join([*cycle_nodes, cur])
                    errors.append(f"parent cycle detected: {cycle_str}")
                break
            visiting[cur] = len(trail)
            trail.append(cur)
            cur = parent_map.get(cur)
        visited.update(trail)

    index_path = path.parent / "index.md"
    if not index_path.is_file():
        errors.append(f"missing sibling index.md next to {path.name} (expected {index_path})")
    else:
        try:
            if not index_path.read_text(encoding="utf-8").strip():
                errors.append(f"sibling index.md is empty: {index_path}")
        except OSError as exc:
            errors.append(f"cannot read sibling index.md ({index_path}): {exc}")

    return errors, len(node_ids)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate atlas.json required fields, branch/parent references, "
            "local examples[].src files, and sibling index.md."
        )
    )
    parser.add_argument("atlas", type=Path, help="Path to atlas.json")
    args = parser.parse_args()

    errors, node_count = validate_atlas(args.atlas)

    if errors:
        print("ERRORS:", file=sys.stderr)
        for item in errors:
            print(f"- {item}", file=sys.stderr)
        return 1

    print(f"OK: {args.atlas} ({node_count} nodes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
