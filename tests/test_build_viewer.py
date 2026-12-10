"""Unit tests for keywords/scripts/build_viewer.py standalone offline builds."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILDER = ROOT / "scripts" / "build_viewer.py"
TEMPLATE = ROOT / "assets" / "keywords-viewer.html"
TOKENS = ROOT / "assets" / "dsh-tokens.css"
BENTO_FIXTURE = ROOT / "evals" / "fixtures" / "bento-atlas.json"


class BuildViewerTest(unittest.TestCase):
    def test_build_viewer_has_no_planners_review_core_dependency(self) -> None:
        src = BUILDER.read_text(encoding="utf-8")
        self.assertNotIn("planners-review-core", src)
        self.assertNotIn("has drifted from", src)

    def test_standalone_build_in_isolated_temp_dir_matches_in_tree_build_byte_for_byte(self) -> None:
        with tempfile.TemporaryDirectory(prefix="keywords-standalone-") as td:
            base = Path(td)
            isolated_skill = base / "keywords-isolated"
            (isolated_skill / "scripts").mkdir(parents=True)
            (isolated_skill / "assets").mkdir(parents=True)
            shutil.copy2(BUILDER, isolated_skill / "scripts" / "build_viewer.py")
            shutil.copy2(TEMPLATE, isolated_skill / "assets" / "keywords-viewer.html")
            shutil.copy2(TOKENS, isolated_skill / "assets" / "dsh-tokens.css")

            empty_home = base / "empty-home"
            empty_home.mkdir()
            env = {**os.environ, "HOME": str(empty_home)}

            isolated_out = base / "isolated-viewer.html"
            res_isolated = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(isolated_skill / "scripts" / "build_viewer.py"),
                    str(BENTO_FIXTURE),
                    "--output",
                    str(isolated_out),
                ],
                cwd=str(base),
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(res_isolated.returncode, 0, res_isolated.stdout + res_isolated.stderr)
            self.assertEqual(res_isolated.stderr, "", f"expected zero stderr warnings, got: {res_isolated.stderr}")

            in_tree_out = base / "in-tree-viewer.html"
            res_tree = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(BUILDER),
                    str(BENTO_FIXTURE),
                    "--output",
                    str(in_tree_out),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res_tree.returncode, 0, res_tree.stdout + res_tree.stderr)
            self.assertEqual(res_tree.stderr, "", f"expected zero stderr warnings, got: {res_tree.stderr}")

            isolated_bytes = isolated_out.read_bytes()
            self.assertEqual(isolated_bytes, in_tree_out.read_bytes())

            html = isolated_bytes.decode("utf-8")
            self.assertIn("/*===DSH_TOKENS_BEGIN===*/", html)
            self.assertIn("/*===DSH_TOKENS_END===*/", html)
            self.assertIn("window.ATLAS =", html)
            self.assertNotIn("{{REVIEW_BRIDGE}}", html)

    def test_missing_bundled_tokens_fails_without_referencing_review_core(self) -> None:
        with tempfile.TemporaryDirectory(prefix="keywords-missing-tokens-") as td:
            base = Path(td)
            isolated_skill = base / "keywords-no-tokens"
            (isolated_skill / "scripts").mkdir(parents=True)
            (isolated_skill / "assets").mkdir(parents=True)
            shutil.copy2(BUILDER, isolated_skill / "scripts" / "build_viewer.py")
            shutil.copy2(TEMPLATE, isolated_skill / "assets" / "keywords-viewer.html")

            out = base / "out.html"
            res = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(isolated_skill / "scripts" / "build_viewer.py"),
                    str(BENTO_FIXTURE),
                    "--output",
                    str(out),
                ],
                cwd=str(base),
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(res.returncode, 0)
            combined = res.stdout + res.stderr
            self.assertIn("dsh-tokens.css", combined)
            self.assertNotIn("planners-review-core", combined)


if __name__ == "__main__":
    unittest.main()
