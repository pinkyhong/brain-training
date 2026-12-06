// 英文模式下扫全站，找出「仍然是中文」的漏翻文案。
// 用法：LANG=en node i18n_check.js
const puppeteer = require('puppeteer-core');
const { CHROME, BASE, LAUNCH_ARGS } = require('./env');

const LANG = process.env.LANG_CODE || 'en';

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: LAUNCH_ARGS });
  const page = await browser.newPage();
  const errs = [];
  page.on('pageerror', e => errs.push('PAGEERROR: ' + e.message));
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await page.goto(BASE + '?lang=' + LANG, { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 600));

  const out = await page.evaluate(async () => {
    const wait = ms => new Promise(r => setTimeout(r, ms));
    const cjk = /[\u4e00-\u9fff]/;
    const hits = new Map();

    function scan() {
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null);
      let n;
      while ((n = w.nextNode())) {
        const p = n.parentNode;
        if (!p || /^(SCRIPT|STYLE|TEXTAREA)$/.test(p.nodeName)) continue;
        if (p.closest && p.closest('[data-noi18n]')) continue;
        const t = n.nodeValue.replace(/\s+/g, ' ').trim();
        if (!t || !cjk.test(t)) continue;
        hits.set(t, (hits.get(t) || 0) + 1);
      }
      document.querySelectorAll('[placeholder],[alt],[title],[aria-label]').forEach(el => {
        if (el.closest && el.closest('[data-noi18n]')) return;
        ['placeholder', 'alt', 'title', 'aria-label'].forEach(a => {
          const v = el.getAttribute(a);
          if (v && cjk.test(v)) hits.set('@' + a + '=' + v, (hits.get('@' + a + '=' + v) || 0) + 1);
        });
      });
    }

    const B = window.__BT || {};
    for (const id of [...document.querySelectorAll('.screen')].map(s => s.id)) {
      try { window.show(id); await wait(80); } catch (e) {}
      scan();
    }
    const starts = [
      () => B.startPlay(3, 'practice', 123),
      () => B.memStart(12, 'practice', 123),
      () => B.linkStart(6, 4, 'practice', 123),
      () => B.schStart(5, 'practice', 123),
      () => B.flStart(12, 'practice', 123),
      () => B.mgStart(1, 'practice', 123),
      () => B.sdStart(1, 'practice', 123),
      () => B.ngStart('math', 'practice')
    ];
    for (const f of starts) { try { f(); await wait(200); scan(); } catch (e) {} }

    try {
      window.showWin('<svg viewBox="0 0 10 10"></svg>', '标题占位', '副标题占位<br>第二行占位', [
        { label: '再来一次', fn: () => {} }, { label: '返回首页', fn: () => {} }
      ], {});
      await wait(150); scan();
    } catch (e) {}
    for (const fn of ['ironSetup', 'pkOpen', 'openPK']) {
      try { if (typeof window[fn] === 'function') { window[fn](); await wait(180); scan(); } } catch (e) {}
    }
    return [...hits.entries()].sort((a, b) => b[1] - a[1]);
  });

  // 上面 showWin 调用里传的是本脚本自造的占位文案，词表里自然没有，
  // 统计时剔掉，否则每次都报 3 条假残留。
  const SELF_MADE = new Set(['标题占位', '副标题占位', '第二行占位', '副标题占位第二行占位']);
  const real = out.filter(([t]) => !SELF_MADE.has(t.trim()));

  console.log('语言', LANG, '| 页面异常', errs.length ? errs : '无');
  console.log('残留中文', real.length, '条');
  real.forEach(([t, n]) => console.log('  ' + String(n).padStart(3) + ' | ' + t.slice(0, 70)));
  await browser.close();
})();
