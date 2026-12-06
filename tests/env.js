// 统一的环境探测：Chrome 路径 + 被测地址
// 团队成员机器不同（mac / win / linux），Chrome 装的位置也不同，这里统一兜住。
const fs = require('fs');

const CANDIDATES = [
  process.env.CHROME_PATH,
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',   // macOS
  '/Applications/Chromium.app/Contents/MacOS/Chromium',
  'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',      // Windows
  'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe',
  '/usr/bin/google-chrome',                                         // Linux
  '/usr/bin/chromium',
  '/usr/bin/chromium-browser',
].filter(Boolean);

const CHROME = CANDIDATES.find(p => { try { return fs.existsSync(p); } catch (e) { return false; } });

if (!CHROME) {
  console.error(
    '\n[env] 找不到 Chrome。请显式指定：\n' +
    '  CHROME_PATH="/path/to/chrome" npm run smoke\n'
  );
  process.exit(1);
}

// 被测页面：默认本地静态服务（python3 -m http.server 8099）
const BASE = process.env.BASE_URL || 'http://127.0.0.1:8099/index.html';

// 统一的启动参数。沙箱相关的几个在部分 Linux/CI 环境是必需的。
const LAUNCH_ARGS = ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage'];

module.exports = { CHROME, BASE, LAUNCH_ARGS };
