import contextlib
import datetime
import importlib.util
import io
import json
import re
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("law_status", REPO / "scripts" / "law_status" / "check.py")
ls = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ls)

LAWS = [
    {"name": "甲法", "date": "2030-01-01", "source": "flk", "plugins": ["x-legal"]},
    {"name": "审理乙纠纷案件适用法律若干问题的解释", "date": "2029-01-01", "source": "flk", "plugins": ["x-legal"]},
    {"name": "丙条例", "date": "2020-03-01", "issued": "2020-01-15", "source": "flk", "plugins": ["y-legal"]},
]
ROWS = [
    ["中华人民共和国甲法", "2029-10-01", "2030-01-01", 3],
    ["最高人民法院关于审理乙纠纷案件适用法律若干问题的解释", "2028-12-01", "2029-01-01", 3],
    ["最高人民法院关于审理乙纠纷案件适用法律若干问题的解释（二）", "2029-12-01", "2030-01-01", 3],
    ["丙条例", "2020-01-15", "", 3],
]


class Compare(unittest.TestCase):
    def names(self, rows):
        return [p.split("（")[0].split(" ")[0] for p in ls.compare(LAWS, rows)[1]]

    def test_unchanged(self):
        ok, problems = ls.compare(LAWS, ROWS)
        self.assertEqual((len(ok), problems), (3, []))

    def test_replaced_version(self):
        rows = [["中华人民共和国甲法", "2031-05-01", "2031-06-01", 3]] + ROWS[1:]
        ok, problems = ls.compare(LAWS, rows)
        self.assertIn("2031-06-01", problems[0])
        self.assertIn("x-legal", problems[0])

    def test_pending_version_reported(self):
        rows = ROWS + [["中华人民共和国甲法", "2031-05-01", "2032-01-01", 4]]
        self.assertIn("待施行", ls.compare(LAWS, rows)[1][0])

    def test_our_version_not_yet_valid_is_reported(self):
        rows = [["中华人民共和国甲法", "2029-10-01", "2030-01-01", 4]] + ROWS[1:]
        self.assertEqual(self.names(rows), ["甲法"])

    def test_missing(self):
        self.assertIn("查不到", ls.compare(LAWS, ROWS[:3])[1][0])

    def test_html_and_brackets(self):
        self.assertEqual(ls.norm("<em>中华人民共和国</em>甲法(2030年修正)"), "甲法（2030年修正）")

    def test_recent_excludes_known(self):
        got = ls.recent(LAWS, ROWS, 3650, datetime.date(2030, 1, 1))
        self.assertEqual([r[0][-3:] for r in got], ["（二）"])

    def test_short_catalogue_rejected(self):
        class R:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self, *a): return json.dumps({"total": 1, "rows": [{"title": "甲", "sxx": 3}]}).encode()
        old = ls.urllib.request.urlopen
        ls.urllib.request.urlopen = lambda *a, **k: R()
        try:
            with self.assertRaises(RuntimeError):
                ls.fetch_catalogue(0)
        finally:
            ls.urllib.request.urlopen = old


class Extend(unittest.TestCase):
    def test_extend(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            ref = root / "x-legal" / "references"
            ref.mkdir(parents=True)
            tpl = ref / "china-x-authority-template.md"
            tpl.write_text("# 样板\n\n> 核对：2029-12-27。\n> 有效截止：2030-01-26（核对日后第 30 日）。\n\n正文 2030-01-26\n", encoding="utf-8")
            (root / "x-legal" / "README.md").write_text("工作日按样板，例如 2030-01-26 是调休上班日\n", encoding="utf-8")
            (ref / "currency-watch.md").write_text("过了 2030-01-26 重新核对\n", encoding="utf-8")
            today = datetime.date(2030, 1, 10)
            self.assertEqual(ls.extend("x-legal", today, root), [tpl])
            t = tpl.read_text(encoding="utf-8")
            self.assertIn("有效截止：2030-02-09（版本状态核对后第 30 日）", t)
            self.assertIn("核对：2029-12-27", t)
            self.assertIn("正文 2030-01-26", t)
            self.assertEqual((root / "x-legal" / "README.md").read_text(encoding="utf-8"), "工作日按样板，例如 2030-01-26 是调休上班日\n")
            self.assertIn("2030-01-26", (ref / "currency-watch.md").read_text(encoding="utf-8"))
            self.assertEqual(ls.extend("x-legal", today, root), [])
            ls.extend("x-legal", datetime.date(2030, 2, 1), root)
            self.assertEqual(tpl.read_text(encoding="utf-8").count("> 版本状态："), 1)

    def test_several_templates_in_one_plugin(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref = Path(tmp) / "x-legal" / "references"
            ref.mkdir(parents=True)
            for n in ("a", "b"):
                (ref / f"china-{n}-authority-pack-template.md").write_text("> 有效截止：2030-01-26（核对日后第 30 日）。\n", encoding="utf-8")
            self.assertEqual(len(ls.extend("x-legal", datetime.date(2030, 1, 10), Path(tmp))), 2)
            for f in ref.iterdir():
                self.assertIn("> 版本状态：2030-01-10", f.read_text(encoding="utf-8"))

    def test_two_dates_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            ref = Path(tmp) / "x-legal" / "references"
            ref.mkdir(parents=True)
            f = ref / "china-a-authority-template.md"
            f.write_text("> 补收的有效截止 2030-01-25\n> 有效截止：2030-01-26（核对日后第 30 日）。\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                ls.extend("x-legal", datetime.date(2030, 1, 10), Path(tmp))
            self.assertIn("2030-01-26", f.read_text(encoding="utf-8"))

    def test_shared_law_blocks_every_plugin(self):
        laws = json.loads(ls.LAWS.read_text(encoding="utf-8"))["laws"]
        rows = [[x["name"], x.get("issued", "2000-01-01"), x["date"], 3] for x in laws if x["source"] == "flk" and x["name"] != "刑法"]
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "c.json"
            f.write_text(json.dumps(rows), encoding="utf-8")
            users = next(x for x in laws if x["name"] == "刑法")["plugins"]
            old, ls.extend = ls.extend, lambda *a: self.fail("不应顺延")
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    ls.main(["--catalogue", str(f), "--extend", *users])
            finally:
                ls.extend = old
            self.assertEqual(buf.getvalue().count("没有顺延"), len(users))

    def test_blocked_when_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "c.json"
            f.write_text("[]", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = ls.main(["--catalogue", str(f), "--extend", "ip-legal"])
            self.assertEqual(code, 1)
            self.assertIn("没有顺延", buf.getvalue())


class RealList(unittest.TestCase):
    def test_laws_json(self):
        laws = json.loads(ls.LAWS.read_text(encoding="utf-8"))["laws"]
        flk = [x for x in laws if x["source"] == "flk"]
        self.assertGreater(len(flk), 140)
        self.assertEqual(len({x["name"] for x in flk}), len(flk))
        for x in flk:
            self.assertRegex(x.get("issued") or x["date"], r"^\d{4}-\d{2}-\d{2}$", x["name"])
        for x in laws:
            for p in x["plugins"]:
                self.assertTrue((REPO / p / ".claude-plugin" / "plugin.json").exists(), p)

    def test_every_plugin_using_a_law_is_listed(self):
        """样板里每一个规范名称或简称，都要能对上清单，并登记了这个插件；否则规范变了拦不住它顺延。"""
        index = {}
        for law in json.loads(ls.LAWS.read_text(encoding="utf-8"))["laws"]:
            for name in [law["name"]] + law.get("alias", []):
                index.setdefault(name, set()).update(law["plugins"])
        seen = 0
        for f in REPO.glob("*/references/**/*.md"):
            if "authority" not in str(f.relative_to(REPO)) or "case-authority" in f.name:
                continue
            text = f.read_text(encoding="utf-8")
            used = set(re.findall(r"【([^】]+?)第[0-9]+条", text))
            if not used:  # 诉讼、合同样板没有【】标记，看带版本的小节标题
                for h in re.findall(r"(?m)^### (.*(?:施行|修正|修订|法释|法〔|刑法|交纳办法).*)$", text):
                    h = re.sub(r"^[0-9—、 .]+", "", h).split("｜")[0]
                    used.add(re.sub(r"（(?![一二三四五]）).*", "", h).strip())
            seen += len(used)
            for name in used:
                self.assertIn(f.relative_to(REPO).parts[0], index.get(name, ()), f"{f.name}：{name}")
        self.assertGreater(seen, 300)

    def test_expiry_only_in_template(self):
        """有效截止只写在样板开头，其他文件照抄日期的，顺延以后就会对不上。"""
        for plugin in {p.parts[len(REPO.parts)] for p in REPO.glob("*/.claude-plugin/plugin.json")}:
            for tpl in (REPO / plugin).glob("references/*authority*template.md"):
                for date in set(ls.EXPIRY.findall(tpl.read_text(encoding="utf-8"))):
                    for p in (REPO / plugin).rglob("*.md"):
                        if p != tpl and p.name not in ("currency-watch.md", "test-cases-cn.md") and "authority" not in p.name:
                            self.assertNotRegex(p.read_text(encoding="utf-8"), rf"(有效截止|过了)[^\n]{{0,6}}{date}", str(p))

    def test_templates_have_one_expiry(self):
        for f in REPO.glob("*/references/*authority*template.md"):
            self.assertLessEqual(len(set(ls.EXPIRY.findall(f.read_text(encoding="utf-8")))), 1, f.name)


if __name__ == "__main__":
    unittest.main()
