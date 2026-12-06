// 双人联机 PK 集成测试：验证「结算显示名次」+「别人完赛静默推送」
const puppeteer = require('puppeteer-core');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const { CHROME, BASE: URL } = require('./env');   // Chrome 路径与地址由 env.js 统一探测

async function mk(b, nick) {
  const ctx = await b.createBrowserContext();
  const p = await ctx.newPage();
  await p.evaluateOnNewDocument(n => { try { localStorage.setItem('bt_nick', n); localStorage.setItem('bt_accept', '1'); } catch (e) {} }, nick);
  const errs = [];
  p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(URL, { waitUntil: 'networkidle2', timeout: 40000 });
  await p.waitForFunction('window.BT_RT && BT_RT.ready === true', { timeout: 25000 });
  p.__errs = errs;
  return p;
}
async function fin(p, total) {
  await p.evaluate(t => {
    IRON.times = [t / 3, t / 3, t / 3];
    IRON.seeds = [101, 102, 103];
    IRON.total = t;
    BT_RT.reportResult();
  }, total);
}

(async () => {
  const b = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'] });
  const A = await mk(b, 'AAA');           // 房主
  const B = await mk(b, 'BBB');           // 对手
  console.log('两名玩家上线，presence 就绪');

  await A.click('[data-mode="tri"]');
  await sleep(600);
  await A.waitForFunction('BT_RT.users && BT_RT.users.length>0', { timeout: 25000 });
  await A.click('#ironOnline');
  await A.waitForFunction('document.querySelectorAll("#olPickList input").length>0', { timeout: 20000 });
  console.log('A 看到对手列表了');
  await A.click('#olPickList input');
  await sleep(200);
  await A.evaluate(() => { const b = document.querySelector('#olPickCard button.primary'); if (b) b.click(); });
  await B.waitForFunction('document.querySelector("#olInviteOverlay").classList.contains("on")', { timeout: 20000 });
  console.log('B 收到邀请卡');
  await B.click('#olAccBtn');
  await A.waitForFunction(() => { const b = document.querySelector('#olStartBtn'); return b && !b.disabled; }, { timeout: 20000 });
  await A.click('#olStartBtn');
  await A.waitForFunction('IRON.active === true', { timeout: 20000 });
  await B.waitForFunction('IRON.active === true', { timeout: 20000 });
  console.log('比赛开始，双方进入第 1 项');

  // A 先完赛（30s）
  await fin(A, 30);
  await sleep(2500);
  const aBoard = await A.evaluate(() => document.getElementById('olPickCard').innerText.replace(/\n{2,}/g, '\n'));
  const bPill = await B.evaluate(() => { const l = document.getElementById('olLive'); return { on: l.classList.contains('on'), txt: l.textContent, overlayOpen: document.getElementById('olPickOverlay').classList.contains('on'), playing: IRON.active }; });
  console.log('\n[A 完赛后]');
  console.log('  A 的结算卡:\n   ', aBoard.split('\n').slice(0, 6).join('\n    '));
  console.log('  B 的静默提示:', JSON.stringify(bPill));

  // B 后完赛（45s）
  await fin(B, 45);
  await sleep(2500);
  const aAfter = await A.evaluate(() => document.getElementById('olPickCard').innerText.replace(/\n{2,}/g, '\n'));
  const bAfter = await B.evaluate(() => document.getElementById('olPickCard').innerText.replace(/\n{2,}/g, '\n'));
  console.log('\n[B 也完赛后]');
  console.log('  A 的结算卡:\n   ', aAfter.split('\n').slice(0, 8).join('\n    '));
  console.log('  B 的结算卡:\n   ', bAfter.split('\n').slice(0, 8).join('\n    '));

  console.log('\n页面报错:', JSON.stringify([...(A.__errs || []), ...(B.__errs || [])]));
  await A.screenshot({ path: '/tmp/pk-a.png' });
  await B.screenshot({ path: '/tmp/pk-b.png' });
  await b.close();
})().catch(e => { console.log('FAILED:', e.message); process.exit(1); });
