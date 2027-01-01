/*
 * 条文样板与官方网页逐字比对。在官方网页的浏览器控制台里运行，不经过命令行抓取。
 * 用法见 docs/UPDATE_CHECKS.md"条文样板到期核对"。
 *
 *   await cna.page([['节名', '同站网址']])   普通网页；网址留空则比对当前页
 *   cna.reader('节名'); await cna.wait()      国家法律法规数据库的阅读器页
 *
 * 节名取样板"三、条文原文"下的三级标题：有"｜"的取后半，去掉括号里的说明。
 * 正文全文查找；阿拉伯数字按所在位置逐处比对（阅读器会把页码夹进正文，报告里"样板 无，官网 某数"的先看是不是页码）。
 * 只统一空白和标点的全半角，不改文字。
 */
(() => {
  const REPO = 'https://raw.githubusercontent.com/simonno1123/claude-for-legal-cn/';
  const NAMES = ['employment', 'privacy', 'product', 'regulatory'];
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const cna = { ref: 'main', result: null, step: '' };

  const sectionName = (h) => h.includes('｜')
    ? h.split('｜')[1].split(/（(?![一二三四五六七八九十]+）)/)[0]
    : h.split('（')[0];

  // 读取样板，按节归集：{节名: [[样板/条文标签, 正文]]}
  cna.load = async () => {
    const all = {};
    for (const f of NAMES) {
      const url = `${REPO}${cna.ref}/${f}-legal/references/china-${f}-authority-template.md`;
      const res = await fetch(url);
      if (!res.ok) throw new Error(`样板读取失败 ${res.status} ${url}`);
      let s = await res.text();
      s = s.slice(s.indexOf('## 三、条文原文')).split(/\n## 四、/)[0];
      for (const sec of s.split(/\n### /).slice(1)) {
        const i = sec.indexOf('\n');
        const k = sectionName(sec.slice(0, i));
        for (const a of sec.slice(i).split(/\n(?=【)/).slice(1)) {
          const m = a.match(/^【(.*?)】([\s\S]*)/);
          const text = m[2].replace(/^>.*$/gm, '').split(/\n#/)[0]
            .replace(/^\s*第[一二三四五六七八九十百千零]+条(之[一二三四五六七八九十]+)?\s*/, '');
          (all[k] = all[k] || []).push([`${f}/${m[1]}`, text]);
        }
      }
    }
    return all;
  };

  const WIDE = { '(': '（', ')': '）', '%': '％', ',': '，', ':': '：', ';': '；' };
  const norm = (s) => s.replace(/[\u200b\ufeff\s]/g, '').replace(/[()%,:;]/g, (c) => WIDE[c]);

  // 每一处数字记在它前面有几个正文字的位置上，避免"1万…234万"与"12万…34万"拼起来相同而漏报。
  // 一条的开头、结尾夹着的页码落不进正文范围，不会报告。
  const gaps = (s) => {
    const m = new Map();
    let n = 0;
    for (const c of s) {
      if (/[0-9]/.test(c)) m.set(n, (m.get(n) || '') + c);
      else if (!/[—－-]/.test(c)) n++;
    }
    return m;
  };

  cna.compare = (arts, source) => {
    const raw = norm(source);
    let t = '';
    const at = [];
    for (let i = 0; i < raw.length; i++) {
      if (!/[0-9—－-]/.test(raw[i])) { t += raw[i]; at.push(i); }
    }
    const out = { n: arts.length, ok: 0, bad: [], digits: [] };
    for (const [name, text] of arts) {
      const w = norm(text);
      const x = w.replace(/[0-9—－-]/g, '');
      const i = t.indexOf(x);
      if (i < 0) {
        let p = x.length;
        while (p > 6 && t.indexOf(x.slice(0, p)) < 0) p--;
        const j = t.indexOf(x.slice(0, p));
        out.bad.push([name, `${p}/${x.length}`, `样板:${x.slice(Math.max(0, p - 8), p + 14)}`,
          `官网:${p > 6 ? t.slice(Math.max(0, j + p - 8), j + p + 14) : '未找到'}`]);
        continue;
      }
      out.ok++;
      const [want, got] = [gaps(w), gaps(raw.slice(at[i], at[i + x.length - 1] + 1))];
      // 样板以数字开头或结尾的，到正文范围外紧邻处取；可能和页码连在一起，所以只要求贴着正文的一段相同
      const [head, tail] = [want.get(0), want.get(x.length)];
      const before = raw.slice(0, at[i]).match(/[0-9]*$/)[0];
      const after = raw.slice(at[i + x.length - 1] + 1).match(/^[0-9]*/)[0];
      if (head) got.set(0, before.endsWith(head) ? head : before);
      if (tail) got.set(x.length, after.startsWith(tail) ? tail : after);
      const diff = [...new Set([...want.keys(), ...got.keys()])]
        .filter((k) => want.get(k) !== got.get(k)).sort((p, q) => p - q)
        .map((k) => `${x.slice(Math.max(0, k - 8), k)}【样板 ${want.get(k) || '无'}，官网 ${got.get(k) || '无'}】${x.slice(k, k + 6)}`);
      if (diff.length) out.digits.push([name, ...diff]);
    }
    return out;
  };

  const line = (k, o, title) => `${k} ${o.ok}/${o.n}${title ? ` [${title}]` : ''}`
    + (o.bad.length ? ` 不符${o.bad.length}条${JSON.stringify(o.bad.slice(0, 6))}` : '')
    + (o.digits.length ? ` 数字${JSON.stringify(o.digits)}` : '');

  cna.page = async (list) => {
    const all = await cna.load();
    const out = [];
    for (const [k, url] of list) {
      let src = document.body.innerText;
      let title = document.title;
      if (url) {
        const buf = await (await fetch(url)).arrayBuffer();
        let h = new TextDecoder('utf-8').decode(buf);
        if (/charset=["']?gb/i.test(h.slice(0, 2000))) h = new TextDecoder('gb18030').decode(buf);
        const d = new DOMParser().parseFromString(h, 'text/html');
        d.querySelectorAll('script,style').forEach((e) => e.remove());
        src = d.body.textContent;
        title = d.title;
      }
      out.push(all[k] ? line(k, cna.compare(all[k], src), title.slice(0, 40)) : `${k} 样板没有这一节`);
    }
    return out.join('\n');
  };

  // 阅读器按页加载文字层：先等就绪再滚动，缺条时最多滚四遍
  cna.reader = (k, ms = 700) => {
    cna.result = null;
    const box = () => document.querySelector('.rDocument');
    (async () => {
      const ready = () => /\.ofd/.test(document.title) && box()
        && box().innerText.replace(/\s/g, '').length > 60;
      for (let i = 0; i < 60 && !ready(); i++) await sleep(500);
      await sleep(1500);
      const all = await cna.load();
      if (!all[k]) { cna.result = `${k} 样板没有这一节`; return; }
      let o;
      for (let pass = 0; pass < 4; pass++) {
        for (let y = 0; y <= box().scrollHeight; y += 1000) {
          box().scrollTop = y;
          box().dispatchEvent(new Event('scroll'));
          cna.step = `第${pass + 1}遍 ${y}/${box().scrollHeight}`;
          await sleep(ms);
        }
        await sleep(1500);
        o = cna.compare(all[k], document.body.innerText);
        if (!o.bad.length) break;
      }
      cna.result = line(k, o);
    })().catch((e) => { cna.result = `出错：${e}`; });
  };

  cna.wait = async (seconds = 25) => {
    const end = Date.now() + seconds * 1000;
    while (!cna.result && Date.now() < end) await sleep(500);
    return cna.result || cna.step;
  };

  window.cna = cna;
})();
