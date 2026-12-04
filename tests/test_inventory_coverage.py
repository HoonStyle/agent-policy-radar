import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import scan_instructions as scan
import analyze_overlap as analyze
import generate_recommendations as recommend


class CoverageTests(unittest.TestCase):
    def pipeline(self, root, targets, *, max_bytes=1000000, globs=None):
        config = root / "targets.json"
        inventory = root / "inventory.json"
        analysis = root / "analysis.json"
        config.write_text(json.dumps({"targets": targets, "globs": globs or []}), encoding="utf-8")
        console = io.StringIO()
        with contextlib.redirect_stdout(console):
            with patch.multiple(scan, ROOT=root, TARGETS=config, REPORT=inventory), patch.object(sys, "argv", ["scan", "--max-bytes", str(max_bytes)]):
                self.assertEqual(scan.main(), 0)
            with patch.multiple(analyze, ROOT=root, INVENTORY=inventory, JSON_REPORT=analysis, MD_REPORT=root / "analysis.md"):
                self.assertEqual(analyze.main(), 0)
            with patch.multiple(recommend, ROOT=root, ANALYSIS=analysis, OUT_DIR=root / "recommendations"):
                self.assertEqual(recommend.main(), 0)
        inv = json.loads(inventory.read_text(encoding="utf-8"))
        overlap = json.loads(analysis.read_text(encoding="utf-8"))
        current = json.loads((root / "recommendations/current.json").read_text(encoding="utf-8"))
        self.assertEqual(inv["coverage"], overlap["coverage"])
        self.assertEqual(overlap["coverage"], current["coverage"])
        return inv, current, console.getvalue()

    def target(self, path, name="target"):
        return {"id": name, "scope": "project", "path": str(path)}

    def test_missing_survives_to_zero_candidate_result(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve(); good = root / "good.md"; good.write_text("Fixture only.", encoding="utf-8")
            inv, final, console = self.pipeline(root, [self.target(good), self.target(root / "missing.md", "missing")])
            self.assertEqual(final["candidate_count"], 0)
            self.assertEqual(final["coverage"]["status"], "partial")
            self.assertEqual(final["coverage"]["explicit_target_count"], 2)
            self.assertEqual(len(final["coverage"]["issues"]), 1)
            self.assertEqual(final["coverage"]["issues"][0]["id"], "missing")
            self.assertIn("partial", console.lower())
            self.assertIn("partial", (root / "analysis.md").read_text(encoding="utf-8"))
            self.assertEqual(len(inv["records"]), 1)

    def test_resolve_and_stat_denial_continue_once(self):
        for stage in ("resolve", "stat"):
            with self.subTest(stage=stage), tempfile.TemporaryDirectory() as d:
                root = Path(d).resolve(); good = root / "good.md"; bad = root / "bad.md"
                good.write_text("Fixture only.", encoding="utf-8")
                counts = {"bad": 0}
                if stage == "resolve":
                    original = scan.expand_path
                    def probe(value):
                        if str(value) == str(bad):
                            counts["bad"] += 1
                            raise PermissionError("synthetic resolve denial")
                        return original(value)
                    hook = patch.object(scan, "expand_path", side_effect=probe)
                else:
                    original = Path.is_file
                    def probe(path):
                        if path == bad:
                            counts["bad"] += 1
                            raise PermissionError("synthetic stat denial")
                        return original(path)
                    hook = patch.object(Path, "is_file", probe)
                with hook:
                    inv, final, _ = self.pipeline(root, [self.target(bad, "bad"), self.target(good, "good")])
                self.assertEqual(counts["bad"], 1)
                self.assertEqual([r["id"] for r in inv["records"]], ["good"])
                self.assertEqual(final["coverage"]["status"], "partial")
                self.assertEqual(final["coverage"]["issues"][0]["stage"], stage)

    def test_read_denial_and_truncation_reach_final(self):
        for mode in ("read", "truncated"):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as d:
                root = Path(d).resolve(); good = root / "good.md"; bad = root / "bad.md"
                good.write_text("ok", encoding="utf-8"); bad.write_text("A" * 100, encoding="utf-8")
                original = Path.read_bytes
                def probe(path):
                    if path == bad and mode == "read":
                        raise PermissionError("synthetic read denial")
                    return original(path)
                with patch.object(Path, "read_bytes", probe):
                    _, final, console = self.pipeline(root, [self.target(good), self.target(bad, "bad")], max_bytes=20)
                self.assertEqual(final["coverage"]["status"], "partial")
                self.assertEqual(final["coverage"]["issues"][0]["stage"], mode)
                self.assertIn("partial", console.lower())

    def test_healthy_dedup_and_exclusion_are_not_partial(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve(); good = root / "good.md"; secret = root / "settings.json"
            good.write_text("Fixture only.", encoding="utf-8"); secret.write_text("NEVER_READ_SENTINEL", encoding="utf-8")
            original = Path.read_bytes
            def probe(path):
                self.assertNotEqual(path, secret)
                return original(path)
            with patch.object(Path, "read_bytes", probe):
                inv, final, _ = self.pipeline(root, [self.target(good), {"id":"excluded","scope":"mcp","path":str(secret)}], globs=[{"scope":"project","pattern":str(root / "*.md")}, {"scope":"skill","pattern":str(root / "absent-*.md")}])
            self.assertEqual(final["coverage"]["status"], "configured-inputs-only")
            self.assertEqual(final["coverage"]["issues"], [])
            self.assertEqual(final["coverage"]["scanned_file_count"], 1)
            self.assertEqual(final["coverage"]["excluded_count"], 1)
            self.assertEqual(len(inv["records"]), 2)
            self.assertNotIn("NEVER_READ_SENTINEL", json.dumps(final))

    def test_partial_report_with_candidates_keeps_warning_in_markdown(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve(); a = root / "a.md"; b = root / "b.md"
            text = "Always preserve this synthetic fixture instruction without publishing private contents."
            a.write_text(text, encoding="utf-8"); b.write_text(text, encoding="utf-8")
            _, final, _ = self.pipeline(root, [self.target(a, "a"), self.target(b, "b"), self.target(root / "missing.md", "missing")])
            self.assertGreater(final["candidate_count"], 0)
            for f in final["files"]:
                body = (root / "recommendations" / f).read_text(encoding="utf-8")
                self.assertIn("partial", body.lower())
                self.assertIn("missing", body)

    def test_glob_directories_skip_but_explicit_directory_is_issue(self):
        for explicit in (False, True):
            with self.subTest(explicit=explicit), tempfile.TemporaryDirectory() as d:
                root = Path(d).resolve(); good = root / "good.md"; folder = root / "directories"
                good.write_text("Fixture only.", encoding="utf-8"); folder.mkdir()
                (folder / "server-a").mkdir(); (folder / "server-b").mkdir()
                (folder / "private.json").write_text("NEVER_READ_SENTINEL", encoding="utf-8")
                targets = [self.target(good)]
                if explicit:
                    targets.append(self.target(folder / "server-a", "required-file"))
                _, final, _ = self.pipeline(root, targets, globs=[{"scope": "mcp", "pattern": str(folder / "*")}])
                coverage = final["coverage"]
                self.assertEqual(coverage["status"], "partial" if explicit else "configured-inputs-only")
                self.assertEqual(len(coverage["issues"]), int(explicit))
                self.assertEqual(coverage["scanned_file_count"], 1)
                self.assertEqual(coverage["excluded_count"], 1)
                self.assertEqual(len(coverage["skipped_glob_directories"]), 1 if explicit else 2)
                self.assertNotIn("NEVER_READ_SENTINEL", json.dumps(final))

    def test_legacy_report_is_explicitly_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve(); inv = root / "inventory.json"; analysis = root / "analysis.json"
            inv.write_text('{"records":[]}', encoding="utf-8")
            with patch.multiple(analyze, ROOT=root, INVENTORY=inv, JSON_REPORT=analysis, MD_REPORT=root / "analysis.md"):
                analyze.main()
            with patch.multiple(recommend, ROOT=root, ANALYSIS=analysis, OUT_DIR=root / "recommendations"):
                recommend.main()
            final = json.loads((root / "recommendations/current.json").read_text(encoding="utf-8"))
            self.assertEqual(final["coverage"]["status"], "unknown")
