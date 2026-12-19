import importlib.machinery
import importlib.util
import json
from pathlib import Path
import re
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader("shared_site", str(ROOT / "ecosystem_report/site"))
spec = importlib.util.spec_from_loader(loader.name, loader)
site = importlib.util.module_from_spec(spec)
loader.exec_module(site)


class SharedSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.out = Path(cls.temp.name) / "site"
        site.build(cls.out)

    def test_homepage_has_two_analyses_and_both_tables(self):
        home = (self.out / "index.html").read_text()
        self.assertIn('href="history.html"', home)
        self.assertIn('href="loc/index.html"', home)
        self.assertIn('id="commit-overview"', home)
        history = (self.out / "history.html").read_text()
        chart = re.search(r'<figure class="activity".*?</figure>', history, re.S).group()
        self.assertIn(chart, home)
        self.assertIn('class="loc-counts"', home)
        self.assertIn("History analysis", home)
        self.assertIn("LOC analysis", home)

    def test_loc_counts_and_pins_reach_homepage_and_dedicated_report(self):
        home = (self.out / "index.html").read_text()
        paths = list((ROOT / "loc_analyzer/runs").glob("*/*/loc.json"))
        latest = max(paths, key=lambda p: (
            json.loads((p.parent / "corpus.json").read_text())["recorded_at"],
            p.parent.parent.name, p.parent.name))
        for path in paths:
            data = json.loads(path.read_text())
            report = self.out / "loc" / data["subject"] / data["run"] / "index.html"
            page = report.read_text()
            for src in data["sources"]:
                for text in (src["id"], src["commit"], f'{src["implementation"]["lines"]:,}',
                             f'{src["documentation"]["lines"]:,}'):
                    self.assertIn(text, page)
                    if path == latest:
                        self.assertIn(text, home)
            for name in ("corpus.json", "loc.json", "files.jsonl", "report.md"):
                self.assertEqual((report.parent / name).read_bytes(), (path.parent / name).read_bytes())

    def test_all_local_links_resolve_across_both_analyses(self):
        for path in self.out.rglob("*.html"):
            for target in re.findall(r'(?:href|src|srcset)="([^"]+)"', path.read_text()):
                if target.startswith(("http", "mailto", "#")):
                    continue
                self.assertTrue((path.parent / target.split("#")[0]).exists(), f"{path}: {target}")

    def test_language_breakdowns_are_linked_and_reconcile_with_snapshot_counts(self):
        home = (self.out / "index.html").read_text()
        index = (self.out / "loc/index.html").read_text()
        self.assertRegex(home, r'href="loc/[^\"]+/languages.html"')
        self.assertRegex(index, r'href="[^\"]+/languages.html"')
        for path in (self.out / "loc").glob("*/*/languages.json"):
            data = json.loads(path.read_text())
            counts = json.loads((path.parent / "loc.json").read_text())
            page = (path.parent / "languages.html").read_text()
            summary = (path.parent / "index.html").read_text()
            self.assertIn('href="languages.html"', summary)
            self.assertIn('href="languages.json"', page)
            self.assertIn("C/C++ headers", page)
            self.assertEqual(data["totals"]["total_lines"], counts["totals"]["total_lines"])
            for src, expected in zip(data["sources"], counts["sources"]):
                self.assertEqual(src["commit"], expected["commit"])
                self.assertEqual(sum(g["lines"] for g in src["languages"]), expected["total_lines"])
                self.assertEqual(sum(g["implementation_lines"] for g in src["languages"]),
                                 expected["implementation"]["lines"])
                self.assertEqual(sum(g["documentation_lines"] for g in src["languages"]),
                                 expected["documentation"]["lines"])
                self.assertNotIn("JSON / JSONL", [g["language"] for g in src["languages"]])
                self.assertIn(f'id="repo-{src["id"]}"', page)
                self.assertIn(f'href="#repo-{src["id"]}"', page)
                for group in src["languages"]:
                    self.assertIn(f'{group["lines"]:,}', page)
            # The CLI and public download must describe the same analysis.
            import subprocess
            raw = subprocess.check_output(["python3", str(ROOT / "loc_analyzer/bin/loc"), "languages",
                                           data["subject"], "--run", data["run"]], text=True)
            self.assertEqual(json.loads(raw), data)

    def test_public_reports_use_policy_counts_and_current_denominators(self):
        for path in [self.out / "index.html", self.out / "loc/index.html",
                     *self.out.glob("loc/*/*/index.html")]:
            page = path.read_text()
            self.assertIn("JSON/JSONL", page)
            self.assertNotIn("documentation (.md)", page)
            # Documentation-only repositories, in the snapshots that still count them.
            for name in ("aisthesis", "eschaton"):
                if f">{name}</a>" in page:
                    self.assertRegex(page, rf'>{name}</a>.*?<td>0</td>')
        self.assertRegex((self.out / "loc/eunoia-ecosystem/2026-12-04/index.html").read_text(),
                         r'>aisthesis</a>.*?<td>0</td>')
        for path in self.out.glob("loc/*/*/languages.html"):
            page = path.read_text()
            self.assertIn("% of implementation", page)
            self.assertNotIn("non-Markdown", page)
            self.assertNotIn("<th>JSON / JSONL</th>", page)

    def test_build_cannot_replace_analyzers_or_repository(self):
        for path in (ROOT, ROOT / "loc_analyzer", ROOT / "history_analyzer", ROOT.parent):
            with self.assertRaisesRegex(ValueError, "ignored site/"):
                site.build(path)

    def test_highlighted_history_and_latest_loc_share_pins(self):
        highlight = json.loads((ROOT / "history_analyzer/site.json").read_text())["highlight"]
        history = json.loads((ROOT / "history_analyzer/runs" / highlight["subject"] /
                              highlight["stamp"] / "corpus.json").read_text())
        snapshots = [json.loads(p.read_text()) for p in (ROOT / "loc_analyzer/runs").glob("*/*/corpus.json")]
        loc = max(snapshots, key=lambda s: (s["recorded_at"], s["subject"], s["run"]))
        self.assertEqual(highlight["stamp"], loc["run"])
        history_pins = {s["id"]: s["commit"] for s in history["sources"] + history["commit_tracking"]["sources"]}
        self.assertEqual(history_pins, {s["id"]: s["commit"] for s in loc["sources"]})
        statuses = history["source_selection"]["registered_status"]
        self.assertEqual(set(statuses), set(history_pins))
        self.assertEqual(statuses["noesis"], "member")
        self.assertEqual(statuses["kanon"], "president")
        self.assertEqual(statuses["paideia"], "unlisted")
        self.assertEqual(statuses["pathos"], "candidate")
        foundations = {"cvc5", "ethos", "kairos", "logos"}
        self.assertEqual({n for n, status in statuses.items() if status == "foundation"}, foundations)
        self.assertEqual({s["id"] for s in history["commit_tracking"]["sources"]}, foundations)
        self.assertFalse({s["id"] for s in history["sources"]} & foundations)
        self.assertTrue({"eunoia", "telos", "hermeneia", "eikon"} <= history_pins.keys())
        self.assertFalse({"aisthesis", "eschaton"} & history_pins.keys())
        self.assertEqual(len(history_pins), 18)
        home = (self.out / "index.html").read_text()
        language = (self.out / "loc" / loc["subject"] / loc["run"] / "languages.html").read_text()
        for name in history_pins:
            self.assertIn(history_pins[name], home)
            self.assertIn(f'id="repo-{name}"', language)
        self.assertIn("https://github.com/cvc5/kairos/commit/" + history_pins["kairos"], home)
        self.assertIn("https://github.com/cvc5/kairos/blob/" + history_pins["kairos"], language)


if __name__ == "__main__":
    unittest.main()
