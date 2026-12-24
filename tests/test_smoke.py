# -*- coding: utf-8 -*-
"""lawlit 冒烟测试（stdlib unittest，不联网）。"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lawlit.ledger import Ledger  # noqa: E402
from lawlit.models import Record, normalize_title, record_key  # noqa: E402
from lawlit.sanitize import cookie_names, redact, redact_cookie  # noqa: E402
from lawlit.sources import ALL, get  # noqa: E402


class TestRegistry(unittest.TestCase):
    def test_count(self) -> None:
        from lawlit import registry

        rows = registry.all_sources()
        self.assertEqual(len(rows), 200)
        self.assertEqual(len({r["id"] for r in rows}), 200)

    def test_stats(self) -> None:
        from lawlit import registry

        s = registry.stats()
        self.assertEqual(s["total"], 200)
        self.assertEqual(sum(s["by_status"].values()), 200)
        self.assertEqual(sum(s["by_group"].values()), 200)

    def test_search(self) -> None:
        from lawlit import registry

        hk = registry.search(region="香港")
        self.assertEqual(len(hk), 5)
        self.assertTrue(all("香港" in (r.get("region") or "") for r in hk))
        warn_eu = registry.search(status="warn", group="02")
        self.assertTrue(warn_eu)
        self.assertTrue(all(r["status"] == "warn" and r["group"] == "02" for r in warn_eu))

    def test_unknown(self) -> None:
        from lawlit import registry

        with self.assertRaises(KeyError):
            registry.get("definitely-not-a-source")

    def test_row_shape(self) -> None:
        from lawlit import registry

        row = registry.get("worldlii-org")
        for k in ("id", "name", "url", "status", "status_label", "group", "group_name"):
            self.assertIn(k, row)
        self.assertEqual(row["status"], "warn")


class TestCollect(unittest.TestCase):
    def test_detect_block(self) -> None:
        from lawlit.fetcher import looks_blocked

        self.assertTrue(looks_blocked(403, "<html>百度安全验证</html>"))
        self.assertTrue(looks_blocked(200, "<html>Just a moment... cloudflare</html>"))
        self.assertFalse(looks_blocked(200, "<html><title>CourtListener</title></html>"))

    def test_skip_bad_source(self) -> None:
        from lawlit.fetcher import fetch_source

        res = fetch_source(
            {"id": "x", "url": "https://example.invalid", "status": "bad"}, timeout=1
        )
        self.assertFalse(res.ok)
        self.assertEqual(res.engine, "skipped")

    def test_extract_links(self) -> None:
        from lawlit.collect import extract_links

        html = (
            '<a href="/a">著作权 第一案</a>'
            '<a href="/b">其他页面</a>'
            '<a href="https://other.example/x">外部</a>'
            '<a href="#top">跳过</a>'
        )
        rows = extract_links(html, "https://www.example.com/", kw="著作权", limit=10)
        self.assertEqual(rows[0]["url"], "https://www.example.com/a")
        self.assertEqual(rows[0]["score"], 2)
        self.assertTrue(all("other.example" not in r["url"] for r in rows))
        self.assertEqual(len(rows), 2)

    def test_extract_only_kw(self) -> None:
        from lawlit.collect import extract_links

        html = '<a href="/a">著作权</a><a href="/b">无关</a>'
        rows = extract_links(html, "https://x.example/", kw="著作权", only_kw=True)
        self.assertEqual(len(rows), 1)


class TestSources(unittest.TestCase):
    def test_registry(self) -> None:
        self.assertIn("cnki", ALL)
        self.assertIn("heinonline", ALL)
        self.assertIn("lexis", ALL)
        self.assertIn("springer", ALL)
        self.assertIn("jipitec", ALL)
        self.assertGreaterEqual(len(ALL), 6)

    def test_urls(self) -> None:
        url = get("cnki").url("虚拟数字人 著作权")
        self.assertIn("kns.cnki.net", url)
        self.assertIn("%E8%99%9A%E6%8B%9F", url)  # 已 URL 编码
        self.assertIn("terms=", get("heinonline").url("digital twin"))
        self.assertIn("pdsearchterms=", get("lexis").url("virtual performer"))
        self.assertIn("query=", get("springer").url("AI and law"))

    def test_plan_shape(self) -> None:
        plan = get("cnki").plan("数字人")
        for key in ("source", "name", "keyword", "search_url", "login", "engine"):
            self.assertIn(key, plan)

    def test_unknown_source_raises(self) -> None:
        with self.assertRaises(KeyError):
            get("nope")


class TestSanitize(unittest.TestCase):
    def test_cookie(self) -> None:
        text = "Cookie: BDUSS=abcdef123; SUB=xyz; STOKEN=999"
        out = redact_cookie(text)
        self.assertNotIn("abcdef123", out)
        self.assertNotIn("xyz", out)
        self.assertIn("BDUSS=***", out)

    def test_cookie_names(self) -> None:
        self.assertEqual(cookie_names("BDUSS=a; STOKEN=b"), ["BDUSS", "STOKEN"])

    def test_paths_and_org(self) -> None:
        raw = r"文件在 D:\昔涟工作区\cnki\a.py，学校是西南政法大学，邮箱 me@example.com"
        out = redact(raw)
        self.assertNotIn("昔涟工作区", out)
        self.assertNotIn("西南政法大学", out)
        self.assertNotIn("me@example.com", out)
        self.assertIn("<WORKDIR>", out)

    def test_hex_and_query(self) -> None:
        raw = "https://x/?webEnc=0123456789abcdef0123456789abcdef"
        out = redact(raw)
        self.assertNotIn("0123456789abcdef0123456789abcdef", out)


class TestLedger(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.led = Ledger(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_dedupe(self) -> None:
        r1 = Record(source="cnki", title="虚拟数字人 著作权 研究")
        r2 = Record(source="cnki", title="虚拟数字人  著作权 研究")  # 归一化后同 key
        self.assertEqual(r1.key, r2.key)
        self.assertTrue(self.led.append(r1))
        self.assertFalse(self.led.append(r2))

    def test_stats(self) -> None:
        self.led.append(Record(source="cnki", title="A"))
        self.led.append(Record(source="cnki", title="B", status="failed"))
        self.led.append(Record(source="lexis", title="C", status="paid"))
        s = self.led.stats()
        self.assertEqual(s["counts"]["downloaded"], 1)
        self.assertEqual(s["counts"]["failed"], 1)
        self.assertEqual(s["counts"]["paid"], 1)
        self.assertEqual(s["by_source"]["cnki"], 2)

    def test_normalize(self) -> None:
        self.assertEqual(normalize_title("Hello, World!"), "helloworld")
        self.assertEqual(record_key("T", "cnki"), record_key("t", "cnki"))


class TestCli(unittest.TestCase):
    def _run(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-m", "lawlit", *args],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
        )

    def test_sources_json(self) -> None:
        p = self._run("sources", "--json")
        self.assertEqual(p.returncode, 0, p.stderr)
        rows = json.loads(p.stdout)
        self.assertTrue(any(r["id"] == "cnki" for r in rows))

    def test_plan(self) -> None:
        p = self._run("--home", tempfile.mkdtemp(), "plan", "--source", "cnki", "--kw", "数字人")
        self.assertEqual(p.returncode, 0, p.stderr)
        rows = json.loads(p.stdout)
        self.assertEqual(rows[0]["source"], "cnki")
        self.assertIn("kns.cnki.net", rows[0]["search_url"])

    def test_overview(self) -> None:
        p = self._run("--home", tempfile.mkdtemp(), "overview")
        self.assertEqual(p.returncode, 0, p.stderr)
        data = json.loads(p.stdout)
        self.assertEqual(data["app"], "lawlit")
        self.assertIn("sources", data)
        self.assertIn("stats", data)


class TestSites(unittest.TestCase):
    def test_count(self) -> None:
        from lawlit import sites

        self.assertEqual(len(sites.SITES), 13)

    def test_browser_sites(self) -> None:
        from lawlit import sites

        browser_ids = {sid for sid, s in sites.SITES.items() if s.browser}
        self.assertIn("hklii-hk", browser_ids)
        self.assertIn("curia-europa-eu", browser_ids)
        self.assertIn("sso-agc-gov-sg", browser_ids)

    def test_registered_and_ok(self) -> None:
        from lawlit import registry, sites

        for sid in sites.SITES:
            row = registry.get(sid)  # 不存在会抛 KeyError
            self.assertEqual(row["status"], "ok", sid)

    def test_text(self) -> None:
        from lawlit.sites import _text

        self.assertEqual(_text("<b>hello</b>  &amp; world"), "hello & world")

    def test_unknown(self) -> None:
        from lawlit import sites

        with self.assertRaises(KeyError):
            sites.get_site("no-such-site")

    def test_cli_sites(self) -> None:
        p = self._run_sites("sites")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("courtlistener-com", p.stdout)

    def test_cli_search_unknown(self) -> None:
        p = self._run_sites("search", "no-such-site", "x")
        self.assertNotEqual(p.returncode, 0)

    @staticmethod
    def _run_sites(*args: str):
        import subprocess

        return subprocess.run(
            [sys.executable, "-X", "utf8", "-m", "lawlit", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(Path(__file__).resolve().parents[1]),
        )


class TestCorpus(unittest.TestCase):
    def test_presets(self) -> None:
        from lawlit import corpus

        self.assertEqual(len(corpus.CASELAW_PRESETS), 11)
        self.assertEqual(len(corpus.STATUTE_PRESETS), 17)
        self.assertIsNotNone(corpus.find_caselaw_preset("Baker_v_Selden"))
        self.assertIsNotNone(corpus.find_statute_preset("US_17USC_101"))
        self.assertIsNone(corpus.find_caselaw_preset("nope-x"))

    def test_strip_html(self) -> None:
        from lawlit.corpus import strip_html

        html = "<div><p>hello &amp; <b>world</b></p><script>bad()</script><p>next</p></div>"
        out = strip_html(html)
        self.assertIn("hello & world", out)
        self.assertIn("next", out)
        self.assertNotIn("bad()", out)

    def test_cut_text(self) -> None:
        from lawlit.corpus import cut_text

        text = "A" * 300 + "Historical and Revision Notes" + "B" * 100
        out = cut_text(text, ["Historical and Revision Notes"])
        self.assertEqual(out, "A" * 300)

    def test_build_case_doc(self) -> None:
        from lawlit.corpus import build_case_doc

        data = {
            "name": "Foo v. Bar",
            "name_abbreviation": "Foo v. Bar",
            "decision_date": "1930-01-01",
            "court": {"name": "2d Cir."},
            "citations": [{"cite": "45 F.2d 119"}],
            "first_page": 119,
            "last_page": 125,
            "casebody": {
                "head_matter": "HEAD",
                "opinions": [{"type": "majority", "text": "OPINION BODY"}],
            },
        }
        text, name, date = build_case_doc(data)
        self.assertEqual(name, "Foo v. Bar")
        self.assertEqual(date, "1930-01-01")
        self.assertIn("# Foo v. Bar", text)
        self.assertIn("45 F.2d 119", text)
        self.assertIn("OPINION BODY", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
