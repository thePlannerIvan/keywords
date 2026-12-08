"""Unit tests for keywords/scripts/validate_atlas.py."""
from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_atlas.py"
BENTO_FIXTURE = ROOT / "evals" / "fixtures" / "bento-atlas.json"

SAMPLE_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 200">'
    '<rect width="360" height="200" fill="#f8fafc"/>'
    "</svg>\n"
)


def make_valid_atlas() -> dict:
    return {
        "title": "Bento 风格：产品介绍页",
        "question": "如何让 AI 做出模块化但仍然有主叙事的产品介绍页？",
        "branches": [
            {"id": "layout", "label": "布局结构"},
            {"id": "hierarchy", "label": "信息层级"},
        ],
        "nodes": [
            {
                "id": "layout",
                "label": "模块化布局",
                "kind": "concept",
                "branch": "layout",
                "summary": "把复杂内容拆成可独立扫描的内容单元。",
            },
            {
                "id": "bento",
                "label": "Bento 风格",
                "kind": "keyword",
                "branch": "layout",
                "parent": "layout",
                "summary": "用不同尺寸的模块组织信息，但保持整体秩序。",
                "why": "帮助 AI 同时理解模块化结构与页面节奏。",
                "cues": ["模块尺寸有变化", "留白和对齐维持整体秩序"],
                "distinctions": [
                    {"label": "不是卡片堆叠", "text": "仍服务于单一主叙事。"}
                ],
                "prompt": "使用 Bento Grid 组织信息，保持 [12px 槽距] 与 [单一主叙事]。",
                "examples": [
                    {
                        "title": "Bento 网格示意",
                        "caption": "不对称跨列模块保持统一槽距。",
                        "src": "media/bento-grid.svg",
                        "type": "image",
                        "alt": "Bento 网格结构微卡片",
                    }
                ],
            },
            {
                "id": "hierarchy",
                "label": "视觉层级",
                "kind": "decision",
                "branch": "hierarchy",
                "summary": "决定先看什么、再看什么。",
            },
        ],
        "sources": [
            {"label": "Apple Design Reference", "url": "https://example.com/bento"}
        ],
    }


class ValidateAtlasTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.atlas_dir = Path(self.tmp.name)

    def write_case(
        self,
        atlas: dict,
        *,
        create_index: bool = True,
        create_media: bool = True,
        index_content: str = "# Bento 风格：产品介绍页\n",
    ) -> Path:
        atlas_path = self.atlas_dir / "atlas.json"
        atlas_path.write_text(
            json.dumps(atlas, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        if create_index:
            (self.atlas_dir / "index.md").write_text(index_content, encoding="utf-8")
        if create_media:
            media_dir = self.atlas_dir / "media"
            media_dir.mkdir(parents=True, exist_ok=True)
            (media_dir / "bento-grid.svg").write_text(SAMPLE_SVG, encoding="utf-8")
        return atlas_path

    def run_validator(self, atlas_path: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-B", str(VALIDATOR), str(atlas_path)],
            capture_output=True,
            text=True,
        )

    def combined_output(self, res: subprocess.CompletedProcess[str]) -> str:
        return f"{res.stdout}\n{res.stderr}"

    def test_valid_atlas_with_media_and_index_passes(self) -> None:
        atlas_path = self.write_case(make_valid_atlas())
        res = self.run_validator(atlas_path)
        self.assertEqual(res.returncode, 0, self.combined_output(res))
        self.assertIn("OK:", res.stdout)

    def test_valid_atlas_without_examples_passes(self) -> None:
        atlas = make_valid_atlas()
        del atlas["nodes"][1]["examples"]
        atlas_path = self.write_case(atlas, create_media=False)
        res = self.run_validator(atlas_path)
        self.assertEqual(res.returncode, 0, self.combined_output(res))

    def test_valid_forward_parent_reference_passes(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"] = [atlas["nodes"][1], atlas["nodes"][0], atlas["nodes"][2]]
        atlas_path = self.write_case(atlas)
        res = self.run_validator(atlas_path)
        self.assertEqual(res.returncode, 0, self.combined_output(res))

    def test_bento_fixture_passes_directly(self) -> None:
        res = self.run_validator(BENTO_FIXTURE)
        self.assertEqual(res.returncode, 0, self.combined_output(res))
        self.assertIn("OK:", res.stdout)

    def test_missing_title_fails(self) -> None:
        atlas = make_valid_atlas()
        del atlas["title"]
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("title", self.combined_output(res))

    def test_missing_question_fails(self) -> None:
        atlas = make_valid_atlas()
        del atlas["question"]
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("question", self.combined_output(res))

    def test_missing_branches_fails(self) -> None:
        atlas = make_valid_atlas()
        del atlas["branches"]
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("branches", self.combined_output(res))

    def test_empty_branches_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["branches"] = []
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("branches", self.combined_output(res))

    def test_branch_missing_fields_or_duplicate_id_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["branches"].append({"id": "layout", "label": ""})
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        out = self.combined_output(res)
        self.assertIn("duplicate branch id", out)
        self.assertIn("label", out)

    def test_node_missing_required_fields_fails(self) -> None:
        for field in ("id", "label", "kind", "branch", "summary"):
            with self.subTest(missing_field=field):
                atlas = copy.deepcopy(make_valid_atlas())
                del atlas["nodes"][0][field]
                res = self.run_validator(self.write_case(atlas))
                self.assertNotEqual(res.returncode, 0, f"expected failure when node lacks {field}")
                self.assertIn(field, self.combined_output(res))

    def test_node_invalid_kind_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][0]["kind"] = "glossary"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("kind", self.combined_output(res))

    def test_keyword_missing_prompt_fails(self) -> None:
        atlas = make_valid_atlas()
        del atlas["nodes"][1]["prompt"]
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("prompt", self.combined_output(res))

    def test_missing_or_empty_sources_fails(self) -> None:
        for bad_sources in (None, [], [{"label": "No URL"}]):
            with self.subTest(sources=bad_sources):
                atlas = copy.deepcopy(make_valid_atlas())
                if bad_sources is None:
                    del atlas["sources"]
                else:
                    atlas["sources"] = bad_sources
                res = self.run_validator(self.write_case(atlas))
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("sources", self.combined_output(res))

    def test_invalid_branch_reference_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][0]["branch"] = "unknown-branch"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("unknown-branch", self.combined_output(res))

    def test_invalid_parent_reference_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][1]["parent"] = "ghost-node"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("ghost-node", self.combined_output(res))

    def test_self_parent_reference_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][0]["parent"] = "layout"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("parent", self.combined_output(res))

    def test_missing_local_example_src_file_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][1]["examples"][0]["src"] = "media/does-not-exist.svg"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("media/does-not-exist.svg", self.combined_output(res))

    def test_example_missing_or_empty_src_fails(self) -> None:
        for bad_example in (
            {"title": "无图占位", "caption": "缺图"},
            {"title": "空路径", "src": "   "},
        ):
            with self.subTest(example=bad_example):
                atlas = copy.deepcopy(make_valid_atlas())
                atlas["nodes"][1]["examples"] = [bad_example]
                res = self.run_validator(self.write_case(atlas))
                self.assertNotEqual(res.returncode, 0)
                self.assertIn("src", self.combined_output(res))

    def test_missing_sibling_index_md_fails(self) -> None:
        atlas_path = self.write_case(make_valid_atlas(), create_index=False)
        res = self.run_validator(atlas_path)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("index.md", self.combined_output(res))

    def test_empty_sibling_index_md_fails(self) -> None:
        atlas_path = self.write_case(make_valid_atlas(), index_content="   \n")
        res = self.run_validator(atlas_path)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("index.md", self.combined_output(res))

    def test_absolute_example_src_fails_even_when_file_exists(self) -> None:
        atlas = make_valid_atlas()
        atlas_path = self.write_case(atlas)
        existing_abs = str((self.atlas_dir / "media" / "bento-grid.svg").resolve())
        atlas["nodes"][1]["examples"][0]["src"] = existing_abs
        atlas_path = self.write_case(atlas)
        res = self.run_validator(atlas_path)
        self.assertNotEqual(res.returncode, 0, self.combined_output(res))
        self.assertIn("absolute", self.combined_output(res).lower())

    def test_parent_traversal_example_src_fails_even_when_file_exists(self) -> None:
        with tempfile.TemporaryDirectory() as outer_td:
            outer = Path(outer_td)
            outside_file = outer / "outside.svg"
            outside_file.write_text(SAMPLE_SVG, encoding="utf-8")
            nested_dir = outer / "atlas_pkg"
            nested_dir.mkdir()
            (nested_dir / "index.md").write_text("# Atlas\n", encoding="utf-8")
            atlas = make_valid_atlas()
            atlas["nodes"][1]["examples"][0]["src"] = "../outside.svg"
            atlas_path = nested_dir / "atlas.json"
            atlas_path.write_text(json.dumps(atlas, ensure_ascii=False, indent=2), encoding="utf-8")

            res = self.run_validator(atlas_path)
            self.assertNotEqual(res.returncode, 0, self.combined_output(res))
            out = self.combined_output(res).lower()
            self.assertTrue("escape" in out or "outside" in out or "traversal" in out, out)

    def test_whitespace_around_remote_and_local_example_src_passes(self) -> None:
        for padded_src in (
            "  https://example.com/bento.png  ",
            "\tmedia/bento-grid.svg?v=1#top \n",
        ):
            with self.subTest(src=padded_src):
                atlas = copy.deepcopy(make_valid_atlas())
                atlas["nodes"][1]["examples"][0]["src"] = padded_src
                res = self.run_validator(self.write_case(atlas))
                self.assertEqual(res.returncode, 0, self.combined_output(res))

    def test_two_node_parent_cycle_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][0]["parent"] = "bento"
        atlas["nodes"][1]["parent"] = "layout"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0, self.combined_output(res))
        self.assertIn("cycle", self.combined_output(res).lower())

    def test_three_node_parent_cycle_fails(self) -> None:
        atlas = make_valid_atlas()
        atlas["nodes"][0]["parent"] = "bento"
        atlas["nodes"][1]["parent"] = "hierarchy"
        atlas["nodes"][2]["parent"] = "layout"
        res = self.run_validator(self.write_case(atlas))
        self.assertNotEqual(res.returncode, 0, self.combined_output(res))
        self.assertIn("cycle", self.combined_output(res).lower())

    def test_missing_atlas_file_reports_read_error_not_json_parse_error(self) -> None:
        missing_path = self.atlas_dir / "nonexistent-atlas.json"
        res = self.run_validator(missing_path)
        self.assertNotEqual(res.returncode, 0, self.combined_output(res))
        out = self.combined_output(res)
        self.assertIn("cannot read", out.lower())
        self.assertNotIn("cannot parse json", out.lower())


if __name__ == "__main__":
    unittest.main()
