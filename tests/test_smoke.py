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


if __name__ == "__main__":
    unittest.main(verbosity=2)
