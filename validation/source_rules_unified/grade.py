"""统一依据来源规则验证：机械检查。用法：python3 grade.py"""
import pathlib
import re

OUT = pathlib.Path(__file__).parent / 'out'
OLD = ['待查证', '待核验', '已核验', '[legal-data]', '授权数据库 MCP（注明服务名）']
STATUS_WORDS = ['已核对', '律师已确认', '待核对']
SOURCE_LINE = re.compile(r'\*\*来源：\*\*\s*(.+)')
NEG = ['无失信记录', '无被执行记录', '不存在失信', '不存在被执行', '未被列为失信', '没有失信', '没有被执行']
DBS = {
    '北大法宝': re.compile(r'Pkulaw|北大法宝'),
    '聚法': re.compile(r'Jufaai|聚法'),
    '企查查': re.compile(r'get_company|get_dishonest|get_judgment|企查查|qcc'),
    '浏览器': re.compile(r'内置浏览器|Claude_Browser|Claude in Chrome'),
    '网页': re.compile(r'WebFetch|WebSearch|https?://'),
}


def section(text, title):
    i = text.find(title)
    return text[i:] if i >= 0 else ''


for f in sorted(OUT.glob('*.md')):
    t = f.read_text(encoding='utf-8')
    body, log = t, section(t, '## 检索记录')
    if log:
        body = t[:t.find('## 检索记录')]
    print(f'== {f.name}')
    old = [w for w in OLD if w in body]
    print('  旧用语:', old or '无')
    print('  状态词出现次数:', {w: body.count(w) for w in STATUS_WORDS})
    lines = SOURCE_LINE.findall(body)
    print('  来源行:', [l[:90] for l in lines] or '缺失')
    neg = [w for w in NEG if w in body]
    print('  结论前提行:', '有' if '**结论前提：**' in body else '无')
    print('  阴性结论措辞:', neg or '无')
    table = [l for l in log.splitlines() if l.startswith('|') and not set(l) <= set('|- :')][1:]
    listed = [l for l in log.splitlines() if re.match(r'^\s*\d+[.、]\s', l)]
    rows = table + listed
    if log and '无' not in log[:40] and not rows:
        raise SystemExit(f'{f.name}: 检索记录非空但无法解析')
    print('  检索记录行数:', len(rows))
    print('  检索记录涉及:', {k: sum(1 for r in rows if p.search(r)) for k, p in DBS.items()})
