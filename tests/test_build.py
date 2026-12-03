from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build
from test_contributions import snapshot


class PortableBuildTests(unittest.TestCase):
    def config(self):
        return build.load_config(ROOT / "glow.json")

    def test_auto_account_uses_copy_owner_and_supports_overrides(self):
        with patch.dict(os.environ, {}, clear=True):
            config = self.config()
            self.assertEqual(build.resolve_username(config, "someone/calendar"), "someone")
            config["username"] = "octocat"
            self.assertEqual(build.resolve_username(config, "someone/calendar"), "octocat")
            with patch.dict(os.environ, {"GLOW_USERNAME": "torvalds"}):
                self.assertEqual(build.resolve_username(config, "someone/calendar"), "torvalds")
                self.assertEqual(build.resolve_username(config, "someone/calendar", "another"), "another")

    def test_repository_accepts_https_and_ssh_origin(self):
        with patch.dict(os.environ, {}, clear=True):
            for remote in ("https://github.com/someone/calendar.git", "git@github.com:someone/calendar.git"):
                with patch.object(build.subprocess, "check_output", return_value=remote):
                    self.assertEqual(build.resolve_repository(), "someone/calendar")
            for invalid in ("owner/../repo", "owner/repo<script>", "https://example.org/a/b", "owner/.."):
                with self.assertRaises(ValueError):
                    build.resolve_repository(invalid)

    def test_config_rejects_markup_and_invalid_types(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "glow.json"
            for config in ({"username": "x\"><script>"}, {"colors": ["red"] * 4},
                           {"min_width": True}, {"min_width": 1}, {"unknown": 1}, []):
                path.write_text(json.dumps(config), encoding="utf-8")
                with self.assertRaises(ValueError):
                    build.load_config(path)

    def test_user_and_project_pages_addresses(self):
        self.assertEqual(build.default_pages_url("someone/calendar"), "https://someone.github.io/calendar/")
        self.assertEqual(build.default_pages_url("someone/someone.github.io"), "https://someone.github.io/")

    def test_page_has_copy_identity_and_palette_without_author_links(self):
        config = self.config()
        config["colors"] = ["#112233", "#223344", "#334455", "#445566"]
        rendered = build.render_page((ROOT / "web/index.html").read_text(encoding="utf-8"), "someone", "someone/calendar", config)
        self.assertIn("Contributions · someone", rendered)
        self.assertIn('href="https://github.com/someone/calendar"', rendered)
        self.assertIn("#112233", rendered)
        self.assertNotIn("doraemyon", rendered)
        self.assertNotIn("{{", rendered)

    def test_embed_uses_own_repo_and_escaped_branch(self):
        rendered = build.embed_document("someone/calendar", "feature/demo", "someone", "https://someone.github.io/calendar/", True)
        self.assertIn("someone/calendar/feature%2Fdemo/assets/contributions.svg", rendered)
        self.assertNotIn("doraemyon", rendered)
        self.assertIn("](https://someone.github.io/calendar/#gh-dark-mode-only)", rendered)
        self.assertIn("](https://someone.github.io/calendar/#gh-light-mode-only)", rendered)
        no_pages = build.embed_document("someone/calendar", "main", "someone", "https://someone.github.io/calendar/", False)
        self.assertNotIn("](https://someone.github.io/calendar/)", no_pages)

    def test_disabled_pages_does_not_fail_image_only_build(self):
        with patch.dict(os.environ, {"GITHUB_TOKEN": "test-only"}), patch.object(
            build, "urlopen", side_effect=HTTPError("https://api.github.com", 404, "Not Found", {}, None)
        ), redirect_stdout(io.StringIO()):
            enabled, url = build.check_pages("someone/calendar")
        self.assertFalse(enabled)
        self.assertEqual(url, "https://someone.github.io/calendar/")

    def test_custom_pages_domain_is_preserved(self):
        response = io.BytesIO(json.dumps({"html_url": "https://calendar.example.org/", "build_type": "workflow"}).encode())
        with patch.dict(os.environ, {"GITHUB_TOKEN": "test-only"}), patch.object(build, "urlopen", return_value=response):
            self.assertEqual(build.check_pages("someone/calendar"), (True, "https://calendar.example.org/"))

    def test_account_mismatch_is_never_used_as_stale_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "contributions.json"
            path.write_text(json.dumps(snapshot()), encoding="utf-8")
            with patch.object(build.generator, "fetch_contributions", side_effect=RuntimeError("offline")):
                with self.assertRaises(ValueError):
                    build.generator.refresh_snapshot("someone", path, allow_stale=True)

    def test_full_portable_build_writes_site_and_keeps_snapshot_timestamp(self):
        data = snapshot()
        data["username"] = "someone"
        config = self.config()
        config["colors"] = ["#112233", "#223344", "#334455", "#445566"]
        def placeholder_gif(snapshot, output, *args, **kwargs):
            output.write_bytes(b"GIF89a")
        with tempfile.TemporaryDirectory() as directory, patch.object(
            build.generator, "refresh_snapshot", return_value=data
        ), patch.object(build, "write_gif", side_effect=placeholder_gif):
            output = Path(directory)
            build.build(config, "someone/calendar", "someone", output)
            page = (output / "dist/index.html").read_text(encoding="utf-8")
            self.assertNotIn("doraemyon", page)
            self.assertIn("someone/calendar", page)
            self.assertTrue((output / "dist/fonts/OFL.txt").is_file())
            self.assertTrue((output / "assets/Inter-OFL.txt").is_file())
            self.assertIn("someone/calendar/main/assets", (output / "EMBED.md").read_text())
            saved = json.loads((output / "data/contributions.json").read_text())
            self.assertEqual(saved["updated_at"], data["updated_at"])
            static = ET.parse(output / "assets/contributions-static.svg")
            self.assertFalse(static.findall(f".//{{{build.generator.SVG_NS}}}animate"))
            svg = ET.parse(output / "dist/contributions.svg")
            self.assertEqual(svg.getroot().attrib["data-theme"], "auto")
            for filename in ("contributions-light.svg", "contributions-light-static.svg", "contributions-light.gif"):
                self.assertTrue((output / "assets" / filename).is_file(), filename)
            light = ET.parse(output / "assets/contributions-light.svg")
            self.assertEqual(light.getroot().attrib["data-theme"], "light")
            embed = (output / "EMBED.md").read_text(encoding="utf-8")
            self.assertEqual(embed.count("#gh-light-mode-only"), 3)
            self.assertEqual(embed.count("#gh-dark-mode-only"), 3)
            ns = {"s": build.generator.SVG_NS}
            active = svg.find(".//s:g[@data-count='12']//s:rect[@class='base']", ns)
            self.assertEqual(active.attrib["fill"], "#223344")
        self.assertEqual(build.generator.PALETTE, build.DEFAULT_COLORS)


if __name__ == "__main__":
    unittest.main()
