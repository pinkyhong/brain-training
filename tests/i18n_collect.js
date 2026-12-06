// 遍历全站所有页面与关键弹窗，把「实际渲染出来的文字片段」全量导出。
// 用途：多语言化的词条底表——不依赖源码里怎么拼字符串，只看最后屏幕上出现了什么。
const fs = require('fs');
const puppeteer = require('puppeteer-core');
const { CHROME, BASE, LAUNCH_ARGS } = require('./env');

const OUT = process.env.OUT || '/tmp/corpus.json';

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: LAUNCH_ARGS });
  const page = await browser.newPage();
  await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  page.on('pageerror', e => console.error('PAGEERROR', e.message));
  await page.goto(BASE, { waitUntil: 'networkidle2' });
  await new Promise(r => setTimeout(r, 700));

  const corpus = await page.evaluate(async () => {
    const wait = ms => new Promise(r => setTimeout(r, ms));
    const bag = new Map();       // 文字 -> 出现次数
    const attrs = new Map();
    const SKIP = /^[\s\d\p{P}\p{S}]*$/u;   // 纯数字/标点/符号跳过

    function eatText(root) {
      const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
      let n;
      while ((n = w.nextNode())) {
        const t = n.nodeValue.replace(/\s+/g, ' ').trim();
        if (!t || SKIP.test(t)) continue;
        if (!/[\u4e00-\u9fff]/.test(t)) continue;   // 只收含中文的，英文串本来就不用翻
        bag.set(t, (bag.get(t) || 0) + 1);
      }
      root.querySelectorAll('[placeholder],[alt],[title],[aria-label]').forEach(el => {
        ['placeholder', 'alt', 'title', 'aria-label'].forEach(a => {
          const v = el.getAttribute && el.getAttribute(a);
          if (v && /[\u4e00-\u9fff]/.test(v)) attrs.set(a + '=' + v.trim(), (attrs.get(a + '=' + v.trim()) || 0) + 1);
        });
      });
    }

    function eatAll() {
      eatText(document.body);
      // 弹窗常挂在 body 末端的浮层里，单独再扫一遍
      document.querySelectorAll('.win,.mask,.overlay,.bt-win').forEach(eatText);
    }

    const screens = [...document.querySelectorAll('.screen')].map(s => s.id);
    for (const id of screens) {
      try { window.show(id); await wait(90); } catch (e) {}
      eatAll();
    }

    // 逐个游戏开局，把对局中的文字也收进来
    const B = window.__BT || {};
    const starts = [
      () => B.startPlay(3, 'practice', 123),
      () => B.memStart(12, 'practice', 123),
      () => B.linkStart(6, 4, 'practice', 123),
      () => B.schStart(5, 'practice', 123),
      () => B.flStart(12, 'practice', 123),
      () => B.mgStart(1, 'practice', 123),
      () => B.sdStart(1, 'practice', 123),
      () => B.ngStart('math', 'practice'),
    ];
    for (const f of starts) {
      try { f(); await wait(160); eatAll(); } catch (e) {}
    }

    // 结算弹窗（showWin 是动态拼的，必须真触发一次）
    try {
      window.showWin('<svg viewBox="0 0 10 10"></svg>', '测试标题', '测试副标题<br>第二行', [
        { label: '再来一次', fn: () => {} }, { label: '返回首页', fn: () => {} }
      ], {});
      await wait(120); eatAll();
      document.querySelectorAll('.win-btns button,.win button').forEach(b => { try { b.click(); } catch (e) {} });
      await wait(120);
    } catch (e) {}

    // 大厅/铁人/PK 入口
    for (const fn of ['ironSetup', 'pkOpen', 'openPK', 'startIron', 'ngPkOpen']) {
      try { if (typeof window[fn] === 'function') { window[fn](); await wait(150); eatAll(); } } catch (e) {}
    }
    // 所有带文字按钮点一轮（只在首页与大厅，避免把对局点乱）
    try {
      window.show('hub'); await wait(120); eatAll();
      document.querySelectorAll('#hub button,#hub [onclick]').forEach(b => { try { b.click(); } catch (e) {} });
      await wait(200); eatAll();
    } catch (e) {}

    return {
      texts: [...bag.entries()].sort((a, b) => b[1] - a[1]),
      attrs: [...attrs.entries()].sort((a, b) => b[1] - a[1]),
      screens
    };
  });

  fs.writeFileSync(OUT, JSON.stringify(corpus, null, 1));
  console.log('屏幕', corpus.screens.length, '| 文本片段', corpus.texts.length, '| 属性', corpus.attrs.length);
  console.log('已写入', OUT);
  await browser.close();
})();
