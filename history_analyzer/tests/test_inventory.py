"""A register that moved between repositories must read as one record."""
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader("epikrisis", str(ROOT / "bin/epikrisis"))
spec = importlib.util.spec_from_loader(loader.name, loader)
epikrisis = importlib.util.module_from_spec(spec)
loader.exec_module(epikrisis)


class MovedInventory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.frm = Path(self.tmp.name)
        self.day = 0

    def git(self, repo, *args):
        when = f"2026-09-{10 + self.day:02d}T00:00:00Z"
        env = dict(os.environ, GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
        return subprocess.run(["git", "-C", str(repo), *args], check=True,
                              env=env, capture_output=True, text=True).stdout.strip()

    def repo(self, name):
        repo = self.frm / name
        repo.mkdir()
        self.git(repo, "init", "-b", "main")
        self.git(repo, "config", "user.name", "Test")
        self.git(repo, "config", "user.email", "test@example.invalid")
        return repo

    def write(self, repo, path, reg, msg):
        self.day += 1
        f = repo / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(reg))
        self.git(repo, "add", path)
        self.git(repo, "commit", "-m", msg)

    def build(self):
        old, new = self.repo("old"), self.repo("new")
        self.write(old, "tools/reg.json", {"a": {"status": "member"}}, "start")
        self.write(old, "tools/reg.json", {"a": {"status": "member"},
                                           "b": {"status": "candidate"}}, "add b")
        self.day += 1
        self.git(old, "rm", "-q", "tools/reg.json")
        self.git(old, "commit", "-m", "move the register")
        self.write(new, "reg.json", {"a": {"status": "member"},
                                     "b": {"status": "candidate"}}, "arrive")
        self.write(new, "reg.json", {"a": {"status": "member"},
                                     "b": {"status": "member"}}, "b joins")
        sources = [{"id": n, "commit": self.git(self.frm / n, "rev-parse", "HEAD"),
                    "first_commit": "2026-09-01"} for n in ("old", "new")]
        return {"sources": sources}

    def test_earlier_address_makes_the_move_a_transition(self):
        corpus = self.build()
        inv = {"source": "new", "path": "reg.json",
               "earlier": [{"source": "old", "path": "tools/reg.json"}]}
        ev, stats = epikrisis.detect_inventory(corpus, str(self.frm), inv)
        got = [(e["detector"], e["measure"]["tool"], e["source"]) for e in ev]
        self.assertEqual(got, [("listed", "a", "old"), ("listed", "b", "old"),
                               ("joined", "b", "new")])
        self.assertEqual(stats, {"revisions": 5, "unreadable": 0,
                                 "addresses": 2, "moved": 1})
        starts = [e for e in ev if e["measure"].get("at_inventory_start")]
        self.assertEqual([e["at"]["date"] for e in starts], ["2026-09-11"])

    def test_without_earlier_the_move_reads_as_a_founding(self):
        corpus = self.build()
        ev, _ = epikrisis.detect_inventory(
            corpus, str(self.frm), {"source": "new", "path": "reg.json"})
        starts = [e for e in ev if e["measure"].get("at_inventory_start")]
        self.assertEqual({e["measure"]["tool"] for e in starts}, {"a", "b"})

    def test_an_earlier_address_with_no_history_fails(self):
        corpus = self.build()
        inv = {"source": "new", "path": "reg.json",
               "earlier": [{"source": "old", "path": "tools/other.json"}]}
        with self.assertRaises(SystemExit):
            epikrisis.detect_inventory(corpus, str(self.frm), inv)


if __name__ == "__main__":
    unittest.main()
