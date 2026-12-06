const puppeteer = require('puppeteer-core');
const { CHROME, BASE } = require('./env');   // Chrome 路径与地址由 env.js 统一探测

const VPS = [
  { name: 'iPhoneSE 360x640', w: 360, h: 640, mobile: true, dpr: 2 },
  { name: 'iPhone8 375x667', w: 375, h: 667, mobile: true, dpr: 2 },
  { name: 'iPhone14 390x844', w: 390, h: 844, mobile: true, dpr: 3 },
  { name: 'Android 412x915', w: 412, h: 915, mobile: true, dpr: 2.6 },
  { name: 'iPhoneMax 430x932', w: 430, h: 932, mobile: true, dpr: 3 },
  { name: 'iPad 768x1024', w: 768, h: 1024, mobile: true, dpr: 2 },
  { name: 'iPadAir 820x1180', w: 820, h: 1180, mobile: true, dpr: 2 },
  { name: 'iPad 1024x768', w: 1024, h: 768, mobile: true, dpr: 2 },
  { name: 'iPadAir 1180x820', w: 1180, h: 820, mobile: true, dpr: 2 },
  { name: 'iPhone横 844x390', w: 844, h: 390, mobile: true, dpr: 3 },
  { name: 'Andr横 915x412', w: 915, h: 412, mobile: true, dpr: 2.6 },
];

const GAMES = [
  { name: '滑块归位3x3', open: "__BT.startPlay(3,'practice',123)", screen: 'play' },
  { name: '记忆配对', open: "__BT.memStart(12,'practice',123)", screen: 'memplay' },
  { name: '图形连连看', open: "__BT.linkStart(6,4,'practice',123)", screen: 'linkplay' },
  { name: '舒尔特5x5', open: "__BT.schStart(5,'practice',123)", screen: 'schplay' },
  { name: '快闪记忆', open: "__BT.flStart('practice',1)", screen: 'flplay' },
  { name: '数字合成', open: "__BT.mgStart('easy','practice',123)", screen: 'mgplay' },
  { name: '数独9x9', open: "__BT.sdStart(9,'easy','practice',123)", screen: 'sdplay' },
  { name: '速算冲刺', open: "__BT.ngStart('math','easy',123)", screen: 'ngplay' },
  { name: '迷宫11x11', open: "__BT.ngStart('maze',11,123)", screen: 'ngplay' },
  { name: '找规律', open: "__BT.ngStart('pattern','easy',123)", screen: 'ngplay' },
  { name: '色词干扰', open: "__BT.ngStart('stroop','easy',123)", screen: 'ngplay' },
];

const MEASURE = `(function(){
  var vw = window.innerWidth, vh = window.innerHeight;
  var scr = document.querySelector('.screen.active');
  var out = { vw: vw, vh: vh, screen: scr ? scr.id : null };
  var de = document.scrollingElement || document.documentElement;
  out.docScrollW = de.scrollWidth; out.docClientW = de.clientWidth;
  out.bodyScrollH = document.body.scrollHeight;
  if (scr) {
    var sr = scr.getBoundingClientRect();
    out.screenH = Math.round(sr.height);
    out.screenScrollH = scr.scrollHeight;
    out.screenClientH = scr.clientHeight;
    out.clippedV = scr.scrollHeight - scr.clientHeight;
    out.clippedH = scr.scrollWidth - scr.clientWidth;
    out.overflowStyle = getComputedStyle(scr).overflowY;
    var bad = [];
    scr.querySelectorAll('*').forEach(function(el){
      var r = el.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) return;
      var desc = el.tagName.toLowerCase() + (el.id ? '#'+el.id : '') + (el.className && typeof el.className === 'string' ? '.'+el.className.trim().split(/\\s+/).slice(0,2).join('.') : '');
      if (r.bottom > vh + 2) bad.push({el: desc, why: 'bottom', over: Math.round(r.bottom - vh)});
      else if (r.right > vw + 2) bad.push({el: desc, why: 'right', over: Math.round(r.right - vw)});
      else if (r.left < -2) bad.push({el: desc, why: 'left', over: Math.round(-r.left)});
    });
    out.bad = bad.slice(0, 8);
    out.badCount = bad.length;
  }
  // 输入框字号（iOS 聚焦缩放阈值 16px）
  var small = [];
  document.querySelectorAll('input:not([type=checkbox]), textarea, select').forEach(function(el){
    var fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 16) small.push({ id: el.id || el.className, fs: fs });
  });
  out.smallInputs = small;
  // 可滚动容器的 touch-action
  out.boardTA = getComputedStyle(document.querySelector('#board')||document.body).touchAction;
  return out;
})()`;

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--font-render-hinting=none', '--disable-lcd-text'],
  });
  const results = [];
  for (const vp of VPS) {
    const page = await browser.newPage();
    await page.setViewport({ width: vp.w, height: vp.h, deviceScaleFactor: vp.dpr, isMobile: vp.mobile, hasTouch: vp.mobile });
    await page.goto(BASE, { waitUntil: 'networkidle2', timeout: 30000 });
    await new Promise(r => setTimeout(r, 700));
    const hub = await page.evaluate(MEASURE);
    results.push({ vp: vp.name, game: 'HUB', ...hub });

    for (const g of GAMES) {
      const ok = await page.evaluate(g.open).then(() => true).catch(e => String(e).slice(0, 60));
      if (ok !== true) { results.push({ vp: vp.name, game: g.name, error: ok }); continue; }
      await new Promise(r => setTimeout(r, 450));
      const m = await page.evaluate(MEASURE);
      results.push({ vp: vp.name, game: g.name, ...m });
      await page.evaluate(() => { try { __BT.show('hub'); } catch (e) {} });
      await new Promise(r => setTimeout(r, 120));
    }
    await page.close();
  }
  await browser.close();

  // 输出
  const rows = [];
  for (const r of results) {
    const flags = [];
    if (r.error) flags.push('OPEN_FAIL:' + r.error);
    if (r.clippedV > 2) flags.push('纵向被裁 ' + r.clippedV + 'px');
    if (r.clippedH > 2) flags.push('横向被裁 ' + r.clippedH + 'px');
    if ((r.docScrollW - r.docClientW) > 2) flags.push('页面横向溢出 ' + (r.docScrollW - r.docClientW) + 'px');
    if (r.badCount > 0) flags.push('视觉越界 ' + r.badCount + ' 个');
    if (r.smallInputs && r.smallInputs.length) flags.push('输入框<16px x' + r.smallInputs.length);
    rows.push({ vp: r.vp, game: r.game, flags: flags.join(' | '), bad: r.bad || [] });
  }
  const line = '─'.repeat(100);
  let cur = '';
  for (const r of rows) {
    if (r.vp !== cur) { console.log('\n' + line + '\n■ ' + r.vp); cur = r.vp; }
    const mark = r.flags ? '✗' : '✓';
    console.log(`  ${mark} ${r.game.padEnd(12)} ${r.flags}`);
    if (r.bad && r.bad.length) {
      r.bad.slice(0, 4).forEach(b => console.log(`       · ${b.el} 超 ${b.why} ${b.over}px`));
    }
  }
  require('fs').writeFileSync('/tmp/regression.json', JSON.stringify(results, null, 1));
  console.log('\n明细已存 /tmp/regression.json');
})();
