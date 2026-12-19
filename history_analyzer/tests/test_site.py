"""What the site builder must not be allowed to do quietly.

A renderer is dangerous in a repository like this one in a specific way: it
produces a page that reads correctly and is wrong. These tests are aimed at that
-- that nothing is dropped, that no link goes nowhere, and that an unfamiliar
construct stops the build instead of being guessed at.

    python3 -m unittest discover -s history_analyzer/tests
"""
import importlib.machinery
import json
import importlib.util
import os
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
# bin/site carries no .py suffix, so the loader is named rather than guessed.
_p = os.path.join(ROOT, "bin", "site")
spec = importlib.util.spec_from_loader("site", importlib.machinery.SourceFileLoader("site", _p))
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)


def build():
    out = tempfile.mkdtemp()
    site.main.__globals__["sys"].argv = ["site", out]
    site.main()
    return out


class Converter(unittest.TestCase):
    def test_it_refuses_what_it_has_not_been_taught(self):
        for src, why in [("![a](b.png)", "image"),
                         ("text[^1] more", "footnote"),
                         ("~~gone~~", "strikethrough"),
                         ("#### too deep", "deep heading"),
                         ("<table><tr></tr></table>", "raw html")]:
            with self.subTest(why=why):
                with self.assertRaises(site.Unsupported):
                    site.convert(src, "t.md", "s/d")

    def test_a_paragraph_opening_with_a_block_character_still_advances(self):
        # The first version of this looped forever on a line beginning with a
        # code span, which is how most sentences about a command begin here.
        for src in ["`ratio` reported a number.", "`a` and\n`b` and\n`c`."]:
            with self.subTest(src=src):
                self.assertIn("<p>", site.convert(src, "t.md", "s/d"))

    def test_code_spans_are_not_searched_for_markup(self):
        out = site.convert("use `a**b**c` here", "t.md", "s/d")
        self.assertIn("a**b**c", out)
        self.assertNotIn("<strong>", out)

    def test_a_link_to_evidence_leaves_the_site_and_prose_stays_in_it(self):
        self.assertTrue(site.link("figures.json", "s/d").startswith("http"))
        self.assertTrue(site.link("../../../docs/notes.md", "s/d").startswith("http"))
        self.assertEqual(site.link("report.md", "s/d"), "report.html")
        self.assertEqual(site.link("census-light.svg", "s/d"), "census-light.svg")


class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = build()

    def test_every_local_link_resolves(self):
        bad = []
        for dirpath, _, files in os.walk(self.out):
            for f in files:
                if not f.endswith(".html"):
                    continue
                p = os.path.join(dirpath, f)
                for t in re.findall(r'(?:href|src|srcset)="([^"]+)"', open(p).read()):
                    if t.startswith(("http", "mailto", "#")):
                        continue
                    if not os.path.exists(os.path.normpath(os.path.join(dirpath, t))):
                        bad.append(f"{os.path.relpath(p, self.out)} -> {t}")
        self.assertEqual(bad, [])

    def test_every_run_with_a_corpus_reaches_the_listing(self):
        # The index is a landing page and names a chosen few; runs.html is the
        # page that must account for all of them.
        listing = open(os.path.join(self.out, "runs.html")).read()
        for r in site.runs():
            self.assertIn(r["stamp"], listing, f"{r['subject']}/{r['stamp']} missing")
            self.assertIn(r["subject"], listing)

    def test_the_index_reaches_every_document_site_json_advertises(self):
        idx = open(os.path.join(self.out, "index.html")).read()
        cfg = json.load(open(os.path.join(site.HERE, "site.json")))
        items = [cfg["highlight"]] + [i for s in cfg["sections"] for i in s["items"]]
        for it in items:
            href = f"{it['subject']}/{it['stamp']}/{it['doc'][:-3]}.html"
            self.assertIn(href, idx)
            self.assertTrue(os.path.exists(os.path.join(self.out, href)))

    def test_every_ecosystem_run_displays_all_tracked_counts_and_pins(self):
        listing = open(os.path.join(self.out, "runs.html")).read()
        for r in site.runs():
            if r["corpus"]["kind"] != "ecosystem":
                continue
            sources = r["corpus"]["commit_tracking"]["sources"]
            self.assertTrue({"cvc5", "ethos"} <= {s["id"] for s in sources})
            self.assertTrue(all(s["ref"] == "main" for s in sources))
            start = (f'<tr><td><code>{r["subject"]}</code></td>'
                     f'<td><code>{r["stamp"]}</code></td>')
            row = listing.split(start, 1)[1].split("</tr>", 1)[0]
            for s in sources:
                self.assertIn(f'{s["id"]} (main)', row)
                self.assertIn(f'{s["commits"]:,}', row)
                self.assertIn(s["commit"], row)
            for f in r["prose"]:
                page = open(os.path.join(self.out, r["subject"], r["stamp"],
                                         f[:-3] + ".html")).read()
                with self.subTest(run=r["stamp"], doc=f):
                    tracking = r["corpus"]["commit_tracking"]
                    self.assertIn(tracking.get("cutoff", tracking["method"]), page)
                    for s in sources:
                        self.assertIn(f'{s["id"]} (main)', page)
                        self.assertIn(f'{s["commits"]:,}', page)
                        self.assertIn(s["commit"], page)

    def test_compact_census_matches_pinned_status_counts_and_note(self):
        cfg = json.load(open(os.path.join(site.HERE, "site.json")))["highlight"]
        run = os.path.join(site.HERE, "runs", cfg["subject"], cfg["stamp"])
        corpus = json.load(open(os.path.join(run, "corpus.json")))
        spec = json.load(open(os.path.join(run, "figures.json")))
        sources = corpus["sources"] + corpus["commit_tracking"]["sources"]
        statuses = corpus["source_selection"]["registered_status"]
        windows = {s["id"]: dict(s["values"]) for s in spec["series"]}
        for src in spec["context"]["repositories"]:
            for window in windows:
                windows[window][src["id"]] = src[window]
        idx = open(os.path.join(self.out, "index.html")).read()
        note = open(os.path.join(self.out, cfg["subject"], cfg["stamp"], "note.html")).read()
        table = re.search(r'<table id="commit-overview">.*?</table>', idx, re.S).group()
        self.assertIn(table, note)
        chart = re.search(r'<figure class="activity".*?</figure>', idx, re.S).group()
        self.assertIn(chart, note)
        self.assertNotIn("overview-light.svg", idx)
        self.assertEqual(table.count("<tr>"), len(sources) + 2)
        for w in windows:
            number = w.removeprefix("stretch")
            self.assertIn(f'<th title="Stretch {number}">S{number}</th>', table)
        rows = {tr.find("td/a").text: tr.findall("td") for tr in ET.fromstring(table).findall("tbody/tr")
                if tr.find("td/a") is not None}
        for src in sources:
            name = src["id"]
            repo, status, history, *counts = rows[name]
            self.assertEqual(repo.find("a").get("href"), f'{src["origin"]}/commit/{src["commit"]}')
            self.assertEqual(status.text, statuses[name].title())
            self.assertEqual(history.text, f'{src["commits"]:,}')
            self.assertEqual(len(counts), len(windows))
            for cell, series in zip(counts, spec["series"]):
                w = series["id"]
                reading = cell.find("span")
                self.assertEqual(reading.find("span").tail, f'{windows[w][name]:,}')
                role = series.get("registered_status", statuses)[name]
                if role == "unlisted" and "--until=" in series["command"]:
                    end = series["command"].split("--until=")[1][:10]
                    if src["first_commit"] > end:
                        role = "before"
                label = site.figures.ROLES[role][1]
                self.assertEqual(reading.get("class"), f"reading {role}")
                self.assertEqual(reading.get("title"), label)
                self.assertIn(label, reading.find("span").text)
        totals = {"all_time": sum(s["commits"] for s in sources),
                  **{w: sum(v.values()) for w, v in windows.items()}}
        for total in totals.values():
            self.assertIn(f"<strong>{total:,}</strong>", table)
        for tile in cfg["stats"]:
            self.assertIn(f'<b>{totals[tile["measure"]]:,}</b>', idx)
        panels = ET.fromstring(chart[chart.index('<div class="panels">'):chart.index("</figure>")])
        self.assertEqual(len(panels), len(windows))
        peak = max(max(v.values()) for v in windows.values())
        for panel, (window, values) in zip(panels, windows.items()):
            bars = panel.findall("ol/li")
            top = sorted((n for n, v in values.items() if v), key=lambda n: (-values[n], n))[:5]
            self.assertEqual([bar.find("span").text for bar in bars], top)
            for bar, name in zip(bars, top):
                count = values[name]
                share = 100 * count / totals[window]
                self.assertEqual(bar.find('b[@class="volume"]').text, f"{count:,}")
                self.assertEqual(bar.find('b[@class="share"]').text, f"{share:.1f}%")
                self.assertEqual(bar.find("div").get("style"),
                                 f"--volume:{100*count/peak:.3f}%;--share:{share:.3f}%")

    def test_archived_chart_themes_still_show_tracked_repositories(self):
        rel = "eunoia-ecosystem-s2/2026-12-08"
        corpus = json.load(open(os.path.join(site.RUNS, rel, "corpus.json")))
        spec = json.load(open(os.path.join(site.RUNS, rel, "figures.json")))
        sources, series = site.figures.figure_data(corpus, spec, spec["figures"][0])
        for mode in ("light", "dark"):
            svg = ET.parse(os.path.join(self.out, rel, f"overview-{mode}.svg")).getroot()
            labels = [el.text for el in svg.iter("{http://www.w3.org/2000/svg}text")]
            for src in sources:
                self.assertEqual(labels.count(src["id"]), len(series))
                for window in series.values():
                    self.assertIn(f'{src["id"]} {window["values"][src["id"]]}', svg.attrib["aria-label"])

    def test_nothing_is_dropped_from_a_source_document(self):
        for r in site.runs():
            for f in r["prose"]:
                md = open(os.path.join(r["dir"], f)).read()
                out = open(os.path.join(self.out, r["subject"], r["stamp"],
                                        f[:-3] + ".html")).read()
                # The surrounding census is rendered from corpus.json.
                out = re.search(r"<article>(.*?)</article>", out, re.S).group(1)
                fence, heads, cells = False, 0, 0
                for ln in md.split("\n"):
                    if ln.lstrip("> ").startswith("```"):
                        fence = not fence
                        continue
                    if fence:
                        continue
                    if re.match(r"^#{1,3} ", ln):
                        heads += 1
                    # A separator carries dashes; `| | |` is an empty header
                    # row and is a row. Testing only for "no letters" counts
                    # such a header as a separator and under-counts by one.
                    if ln.startswith("|") and not re.match(r"^\|[\s:|-]*-[\s:|-]*\|$", ln):
                        cells += 1
                with self.subTest(doc=f"{r['subject']}/{r['stamp']}/{f}"):
                    self.assertEqual(len(re.findall(r"<h[123] id=", out)), heads)
                    self.assertEqual(len(re.findall(r"<tr>", out)), cells)

    def test_the_self_assessment_marking_is_on_every_page(self):
        for dirpath, _, files in os.walk(self.out):
            for f in files:
                if f.endswith(".html"):
                    with self.subTest(page=f):
                        self.assertIn("self-assessment",
                                      open(os.path.join(dirpath, f)).read())

    def test_it_will_not_write_the_site_into_the_evidence(self):
        site.main.__globals__["sys"].argv = ["site", os.path.join(site.RUNS, "x")]
        with self.assertRaises(SystemExit):
            site.main()


class StretchHistory(unittest.TestCase):
    def setUp(self):
        rd = os.path.join(ROOT, "runs/eunoia-ecosystem-s2/2026-12-16")
        with open(os.path.join(rd, "corpus.json")) as f:
            self.corpus = json.load(f)
        with open(os.path.join(rd, "figures.json")) as f:
            self.spec = json.load(f)
        self.fig = self.spec["figures"][0]

    def test_handoffs_promotions_and_absence(self):
        _, _, stretches = site.figures.census(self.corpus, self.spec, self.fig)
        for name, expected in {
            "anoieu": "president member member member",
            "kanon": "member president president president",
            "logos": "member member member foundation",
            "kairos": "before member member foundation",
            "ethos": "candidate candidate candidate foundation",
            "noesis": "unlisted child member member",
            "paideia": "before member unlisted unlisted",
            "eikon": "before before member member",
            "koine": "member member member member",
        }.items():
            self.assertEqual([s["roles"][name] for s in stretches], expected.split(), name)

    def test_incomplete_history_and_stale_markdown_fail(self):
        with self.assertRaisesRegex(SystemExit, "out of date"):
            site.overview(self.corpus, self.spec, self.fig, note="stale")
        del self.spec["series"][0]["registered_status"]["cvc5"]
        with self.assertRaisesRegex(SystemExit, "register statuses for stretch1"):
            site.overview(self.corpus, self.spec, self.fig)

    def test_empty_stretch_has_no_leader(self):
        self.spec["series"][-1]["values"].update(eikon=0, kanon=0)
        page, totals = site.overview(self.corpus, self.spec, self.fig)
        self.assertEqual(totals["stretch4"], 0)
        self.assertIn('<ol></ol><div class="subtotal">0 commits<span>0 active</span>', page)


class OverviewData(unittest.TestCase):
    def setUp(self):
        rd = os.path.join(ROOT, "runs/eunoia-ecosystem-s2/2026-09-18")
        self.corpus = json.load(open(os.path.join(rd, "corpus.json")))
        self.spec = json.load(open(os.path.join(rd, "figures.json")))
        self.fig = next(f for f in self.spec["figures"] if f["name"] == "overview")

    def test_new_window_counts_update_table_totals_and_chart_together(self):
        context = next(s for s in self.spec["context"]["repositories"] if s["id"] == "cvc5")
        context["stretch2"] = 9
        _, totals = site.overview(self.corpus, self.spec, self.fig)
        panels, _, _, _ = site.figures.build_figure(self.corpus, self.spec, self.fig)
        self.assertEqual(totals["stretch2"], 230)
        self.assertIn(("cvc5", 9), panels[1]["rows"])
        self.assertIn("230 commits", panels[1]["sub"])

    def test_compact_headers_scale_past_nine_stretches(self):
        self.fig["format"] = "table"
        sources = self.corpus["sources"] + self.corpus["commit_tracking"]["sources"]
        self.corpus["source_selection"] = {"registered_status": {s["id"]: "member" for s in sources}}
        for i in range(3, 11):
            window = f"stretch{i}"
            self.fig["panels"].append(window)
            self.spec["series"].append({"id": window, "command": "fixture",
                                        "values": {s["id"]: i for s in self.corpus["sources"]}})
            for tracked in self.spec["context"]["repositories"]:
                tracked[window] = i
        table, totals = site.overview(self.corpus, self.spec, self.fig)
        self.assertIn('<th title="Stretch 10">S10</th>', table)
        self.assertEqual(totals["stretch10"], 10 * len(sources))
        del self.corpus["source_selection"]["registered_status"]["cvc5"]
        with self.assertRaisesRegex(SystemExit, "register statuses"):
            site.overview(self.corpus, self.spec, self.fig)

    def test_missing_derivation_is_rejected_for_tables_too(self):
        del self.spec["series"][0]["command"]
        with self.assertRaisesRegex(SystemExit, "no command"):
            site.overview(self.corpus, self.spec, self.fig)

    def test_stale_window_pin_fails_instead_of_reusing_old_counts(self):
        self.corpus["commit_tracking"]["sources"][0]["commit"] = "0" * 40
        with self.assertRaisesRegex(SystemExit, "do not match its pin"):
            site.overview(self.corpus, self.spec, self.fig)

    def test_missing_tracked_history_fails_instead_of_dropping_rows(self):
        del self.corpus["commit_tracking"]
        with self.assertRaisesRegex(SystemExit, "pins are missing"):
            site.overview(self.corpus, self.spec, self.fig)

    def test_missing_window_count_fails_instead_of_becoming_zero(self):
        del self.spec["context"]["repositories"][0]["stretch2"]
        with self.assertRaisesRegex(SystemExit, "has no count"):
            site.overview(self.corpus, self.spec, self.fig)


if __name__ == "__main__":
    unittest.main()
