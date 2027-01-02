/*
 * 条文样板与官方网页逐字比对。在官方网页的浏览器控制台里运行，不经过命令行抓取。
 * 用法见 docs/UPDATE_CHECKS.md"条文样板到期核对"。
 *
 *   await cna.page([['节名', '同站网址']])   普通网页；网址留空则比对当前页
 *   cna.flk(); await cna.wait()               国家法律法规数据库检索页：逐节找同名的有效文本，读官方 Word 全文比对
 *   cna.reader('节名'); await cna.wait()      国家法律法规数据库的阅读器页（flk 读不到 Word 时用）
 *   先设 cna.use = ['ip'] 可以只核一部分样板；cna.ref 是样板所在的分支或者提交
 *
 * 节名取样板"三、条文原文"下的三级标题：有"｜"的取后半，去掉括号里的说明。
 * 正文全文查找；阿拉伯数字按所在位置逐处比对（阅读器会把页码夹进正文，报告里"样板 无，官网 某数"的先看是不是页码）。
 * 只统一空白和标点的全半角，不改文字。
 */
(() => {
  const REPO = 'https://raw.githubusercontent.com/simonno1123/claude-for-legal-cn/';
  const std = (dir, name) => `${dir}/references/china-${name}-authority-template.md`;
  const study = (name) => `law-student/references/authority/${name}.md`;
  const FILES = {
    employment: std('employment-legal', 'employment'),
    privacy: std('privacy-legal', 'privacy'),
    product: std('product-legal', 'product'),
    regulatory: std('regulatory-legal', 'regulatory'),
    company: std('corporate-legal', 'company'),
    ai: std('ai-governance-legal', 'ai'),
    ip: std('ip-legal', 'ip'),
    clinic: std('legal-clinic', 'clinic'),
    hub: std('legal-builder-hub', 'governance'),
    civil: study('civil'),
    criminal: study('criminal'),
    procedure: study('procedure'),
    public: study('public'),
  };
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const cna = { ref: 'main', use: Object.keys(FILES), result: null, step: '' };

  // 同名的新旧两版（"旧商标法｜商标法"）用简称区分
  const sectionName = (h) => {
    if (!h.includes('｜')) return h.split('（')[0];
    const [short, full] = h.split('｜');
    return /^[新旧]/.test(short) ? short : full.split(/（(?![一二三四五六七八九十]+）)/)[0];
  };

  // 读取样板，按节归集：{节名: [[样板/条文标签, 正文]]}
  cna.load = async () => {
    const all = {};
    for (const f of cna.use) {
      const url = `${REPO}${cna.ref}/${FILES[f]}`;
      const res = await fetch(url);
      if (!res.ok) throw new Error(`样板读取失败 ${res.status} ${url}`);
      let s = await res.text();
      s = s.slice(Math.max(0, s.indexOf('## 三、条文原文'))).split(/\n## 四、/)[0];
      for (const sec of s.split(/\n###? /).slice(1)) {
        const i = sec.indexOf('\n');
        const k = sectionName(sec.slice(0, i));
        for (const a of sec.slice(i).split(/\n(?=【)/).slice(1)) {
          const m = a.match(/^【(.*?)】([\s\S]*)/);
          const text = m[2].replace(/^>.*$/gm, '').replace(/\*\*/g, '').split(/\n#/)[0];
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

  // 官方 Word（zip）里的 word/document.xml 转成文字
  const docxText = async (buf) => {
    const v = new DataView(buf);
    let e = buf.byteLength - 22;
    while (e >= 0 && v.getUint32(e, true) !== 0x06054b50) e--;
    let p = v.getUint32(e + 16, true);
    for (let n = v.getUint16(e + 10, true); n > 0; n--) {
      const [size, len, extra, note, at] = [v.getUint32(p + 20, true), v.getUint16(p + 28, true),
        v.getUint16(p + 30, true), v.getUint16(p + 32, true), v.getUint32(p + 42, true)];
      if (new TextDecoder().decode(new Uint8Array(buf, p + 46, len)) === 'word/document.xml') {
        const from = at + 30 + v.getUint16(at + 26, true) + v.getUint16(at + 28, true);
        const part = new Blob([new Uint8Array(buf, from, size)]);
        const xml = v.getUint16(p + 10, true) === 0 ? await part.text()
          : await new Response(part.stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();
        const d = new DOMParser().parseFromString(xml, 'application/xml');
        return [...d.getElementsByTagName('w:p')]
          .map((q) => [...q.getElementsByTagName('w:t')].map((t) => t.textContent).join('')).join('\n');
      }
      p += 46 + len + extra + note;
    }
    throw new Error('Word 里没有正文');
  };

  const SXX = { 1: '已废止', 2: '已修改', 3: '有效', 4: '尚未生效' };
  const plain = (t) => norm(t.replace(/<[^>]*>/g, '')).replace(/[《》〈〉<>]/g, '');
  const flkSearch = async (title) => {
    const res = await fetch('/law-search/search/list', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ searchRange: 1, sxrq: [], gbrq: [], searchType: 2, sxx: [], gbrqYear: [],
        flfgCodeId: [], zdjgCodeId: [], searchContent: title, orderByParam: { order: '-1', sort: '' },
        pageNum: 1, pageSize: 20 }),
    });
    return (await res.json()).rows || [];
  };
  const flkText = async (id) => {
    const j = await (await fetch(`/law-search/download/pc?format=docx&bbbs=${id}&fileId=`)).json();
    const buf = await (await fetch(j.data.url)).arrayBuffer();
    // 少数仍是旧式 .doc，正文是 UTF-16
    return new Uint8Array(buf, 0, 2).join() === '208,207' ? new TextDecoder('utf-16le').decode(buf) : docxText(buf);
  };

  // 取某一件的官方全文，补收条文时用：await cna.text('全称', '公布日期，可省')
  cna.text = async (full, date) => {
    const hit = (await flkSearch(full)).find((r) => plain(r.title) === plain(full) && (date ? r.gbrq === date : r.sxx === 3));
    return hit ? flkText(hit.bbbs) : null;
  };

  // list 为空时核对所选样板的全部节；也可以写 [['节名', '全称', '公布日期']]，核对指定的一版
  cna.flk = (list) => {
    cna.result = null;
    cna.out = [];
    (async () => {
      const all = await cna.load();
      const jobs = list || Object.keys(all).map((k) => [k]);
      for (const [n, [k, full, date]] of jobs.entries()) {
        cna.step = `${n + 1}/${jobs.length} ${k}`;
        try {
          const names = (full ? [full] : [k, `中华人民共和国${k}`]).map(plain);
          const hits = (await flkSearch(names[names.length - 1])).filter((r) => names.includes(plain(r.title)));
          const hit = hits.find((r) => (date ? r.gbrq === date : r.sxx === 3));
          if (!hit) {
            cna.out.push(`${k} 未找到有效文本 ${hits.map((r) => `${r.gbrq}${SXX[r.sxx]}`).join('、')}`);
          } else {
            const o = cna.compare(all[k], await flkText(hit.bbbs));
            cna.out.push(line(k, o, `${SXX[hit.sxx]} 公布${hit.gbrq} 施行${hit.sxrq}`));
          }
        } catch (e) { cna.out.push(`${k} 出错：${e}`); }
        await sleep(600);
      }
      cna.result = cna.out.join('\n');
    })().catch((e) => { cna.result = `出错：${e}`; });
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
