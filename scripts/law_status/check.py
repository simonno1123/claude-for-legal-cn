#!/usr/bin/env python3
"""核对条文样板用到的规范有没有换版本。只用 Python 标准库。

  check.py                    从国家法律法规数据库取现行目录并比对
  check.py --catalogue F      改用已取得的目录（JSON：[[名称, 公布日, 施行日, 状态], …]）
  check.py --extend 插件 …    比对全部通过后，把这些插件样板的有效截止顺延到 30 天后

判断方法：名称相同、施行日期（空白的用公布日期）相同、状态为"有效"，就是同一版本，
条文没有变，不重读正文。名称相同而日期不同、查不到、或者另有"尚未生效"的新版本，都报出来。
该库收录有滞后（2027-01-01 实测），没有报出来的，不等于没有新规定。
"""
import argparse
import datetime
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAWS = Path(__file__).resolve().parent / "laws.json"
API = "https://flk.npc.gov.cn/law-search/search/list"
# 宪法、法律、行政法规、监察法规、司法解释；不含地方法规
CODES = [100, 101, 102, 110, 120, 130, 140, 150, 155, 160, 170, 180, 190, 195, 200,
         201, 210, 215, 220, 311, 320, 330, 340, 350]
VALID, PENDING = 3, 4


def norm(s):
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"中华人民共和国|[《》〈〉＜＞\s]", "", s).replace("(", "（").replace(")", "）")


def fetch_catalogue(delay=0.7):
    rows, page = [], 1
    while True:
        body = {"searchRange": 1, "sxrq": [], "gbrq": [], "searchType": 2, "sxx": [VALID, PENDING],
                "gbrqYear": [], "flfgCodeId": CODES, "zdjgCodeId": [], "searchContent": "",
                "pageNum": page, "pageSize": 100}
        req = urllib.request.Request(API, data=json.dumps(body).encode(), headers={
            "Content-Type": "application/json;charset=utf-8", "User-Agent": "Mozilla/5.0 (claude-for-legal-cn)"})
        with urllib.request.urlopen(req, timeout=40) as r:
            j = json.load(r)
        got = j.get("rows") or []
        rows += [[re.sub(r"<[^>]+>", "", x["title"]), x.get("gbrq") or "", x.get("sxrq") or "", x["sxx"]] for x in got]
        if not got or len(rows) >= j["total"]:
            break
        page += 1
        time.sleep(delay)
    if len(rows) < 1000:  # 2027-01-01 为 1528 件；明显偏少说明接口变了，不能当作"都查过"
        raise RuntimeError(f"目录只取到 {len(rows)} 件，可能是接口有变化")
    return rows


def compare(laws, rows):
    """返回 (一致的名称, 问题列表)。"""
    table = [(norm(t), issued, effective, status, t) for t, issued, effective, status in rows]
    ok, problems = [], []
    for law in laws:
        key = norm(law["name"])
        hits = [r for r in table if r[0] == key] or [
            r for r in table if r[0].endswith(key) and r[0].startswith(("最高人民法院", "最高人民检察院"))]
        same = [r for r in hits if (r[1] == law["issued"] if law.get("issued") else r[2] == law["date"])]
        pending = [r for r in hits if r[3] == PENDING and r not in same]
        where = "、".join(law["plugins"])
        if not any(r[3] == VALID for r in same):
            seen = "；".join(f"{r[4]}（公布 {r[1]}，施行 {r[2] or '空白'}）" for r in hits[:3]) or "查不到"
            problems.append(f"{law['name']}（样板：{law.get('issued') or law['date']}）→ {seen}〔{where}〕")
        elif pending:
            problems.append(f"{law['name']} 有新版本待施行：{pending[0][4]}（施行 {pending[0][2]}）〔{where}〕")
        else:
            ok.append(law["name"])
    return ok, problems


def recent(laws, rows, days, today):
    since = (today - datetime.timedelta(days=days)).isoformat()
    known = {(norm(x["name"]), x.get("issued"), x["date"]) for x in laws}
    return sorted((r for r in rows if r[1] >= since and not any(
        norm(r[0]).endswith(n) and (r[1] == i if i else r[2] == d) for n, i, d in known)),
        key=lambda r: r[1], reverse=True)


EXPIRY = re.compile(r"有效截止[：:]?\s*(\d{4}-\d{2}-\d{2})")


def extend(plugin, today, root=ROOT):
    """顺延一个插件的样板；同一插件里照抄这个日期的说明一并改。动态清单要逐项看，不顺延。"""
    new = (today + datetime.timedelta(days=30)).isoformat()
    base = root / plugin
    templates = [p for p in base.glob("references/*authority*template.md") if EXPIRY.search(p.read_text(encoding="utf-8"))]
    changed = []
    for tpl in templates:
        dates = set(EXPIRY.findall(tpl.read_text(encoding="utf-8")))
        if len(dates) > 1:
            raise ValueError(f"{tpl.name} 写了几个有效截止日期（{'、'.join(sorted(dates))}），先统一成最早的一个")
    for tpl in templates:
        text = tpl.read_text(encoding="utf-8")
        old = EXPIRY.search(text).group(1)
        if old >= new:
            continue
        line = f"> 版本状态：{today.isoformat()} 查过，所收规范都没有换版本，条文沿用上面写明的核对结果，没有逐字重读。\n"
        text = re.sub(r"(?m)^> 版本状态：.*\n", "", text)
        i = text.index("> 有效截止：") if "> 有效截止：" in text else text.index("有效截止：")
        text = (text[:i] + line + text[i:]).replace(f"有效截止：{old}（核对日后第 30 日", f"有效截止：{new}（版本状态核对后第 30 日")
        text = re.sub(re.escape(f"有效截止：{old}（按最早的核对日") + r"[^）]*）", f"有效截止：{new}（版本状态核对后第 30 日）", text)
        text = text.replace(f"有效截止：{old}", f"有效截止：{new}")
        tpl.write_bytes(text.encode())
        changed.append(tpl)
        for p in sorted(base.rglob("*.md")):
            if p in templates or p.name in ("currency-watch.md", "test-cases-cn.md"):
                continue
            s = p.read_text(encoding="utf-8")
            lines = [x.replace(old, new) if old in x and re.search("样板|有效截止|核对", x) else x for x in s.split("\n")]
            if "\n".join(lines) != s:
                p.write_bytes("\n".join(lines).encode())
                changed.append(p)
    return changed


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--catalogue")
    ap.add_argument("--days", type=int, default=35, help="列出最近多少天公布的")
    ap.add_argument("--extend", nargs="+", metavar="插件")
    args = ap.parse_args(argv)
    today = datetime.date.today()
    laws = json.loads(LAWS.read_text(encoding="utf-8"))["laws"]
    flk = [x for x in laws if x["source"] == "flk"]
    try:
        rows = json.loads(Path(args.catalogue).read_text(encoding="utf-8")) if args.catalogue else fetch_catalogue()
    except (OSError, RuntimeError, ValueError, KeyError) as e:
        print(f"没有查成：{e}")
        return 2
    ok, problems = compare(flk, rows)
    print(f"目录 {len(rows)} 件；样板用到的 {len(flk)} 部中，{len(ok)} 部版本没有变。")
    for p in problems:
        print("要看：" + p)
    for t, issued, effective, status in recent(laws, rows, args.days, today):
        print(f"新公布：{t}（公布 {issued}，施行 {effective or '空白'}）")
    if args.extend:
        for plugin in args.extend:
            others = [x["name"] for x in laws if x["source"] == "other" and plugin in x["plugins"]]
            if any(plugin in p.rsplit("〔", 1)[1].rstrip("〕").split("、") for p in problems):
                print(f"{plugin}：有规范要先处理，没有顺延。")
                continue
            try:
                files = extend(plugin, today)
            except ValueError as e:
                print(f"{plugin}：{e}，没有顺延。")
                continue
            print(f"{plugin}：改了 {len(files)} 个文件。" + (f"以下不在该库，要另外核对过才能提交：{'、'.join(others)}" if others else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
