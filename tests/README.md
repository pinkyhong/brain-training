# 回归测试

用 `puppeteer-core` 驱动**本机已装的 Chrome**（不下载 Chromium），直接调用页面暴露的调试接口 `window.__BT` / `window.BT_RT`，不用靠点 UI 猜状态。

## 快速开始

```bash
# 1. 起本地静态服务（另开一个终端）
cd ..                     # 回到仓库根目录
python3 -m http.server 8099 --bind 127.0.0.1

# 2. 装依赖
cd tests && npm install

# 3. 跑
npm run smoke      # 11 个游戏冒烟 + 收集 console 错误
```

## 四个测试

| 命令 | 文件 | 验证什么 | 耗时 |
|---|---|---|---|
| `npm run smoke` | `smoke.js` | 11 个游戏逐个进入、点击、检查 console 是否有错 | ~40s |
| `npm run iron` | `iron_rule.js` | 铁人赛「答错不推进、必须重答本题直到对」 | ~30s |
| `npm run pk` | `pk2.js` | 双人真联机 PK：结算名次 + 别人完赛的静默推送 | ~60s |
| `npm run sweep` | `sweep.js` | 12 个视口（手机竖/横、平板、桌面）扫描布局溢出 | ~90s |
| `npm run all` | — | smoke + iron + pk（**发版前最低要求**） | ~2min |

## 环境变量

```bash
CHROME_PATH="/path/to/chrome"     # Chrome 可执行文件；env.js 会自动尝试常见路径
BASE_URL="http://127.0.0.1:8099/index.html"   # 被测地址；也可以指向测试站
```

想测线上版本，直接：

```bash
BASE_URL="https://pinkyhong.github.io/brain-training/index.html" npm run smoke
```

## 注意

- `npm run pk` 会**真的连线上 Supabase 房间**。跑之前确认没有真人在对局，否则会互相干扰。
- 测试里数独的 `selectSdCell(r, c)` 收**两个参数**（行、列），不是扁平索引。传错会让 `SD.selIndex` 变 `NaN`。
- 断言输出统一用 `PASS` / `FAIL` 前缀，方便 `grep FAIL`。
- 新增测试遵循：一个文件测一件事、命名 `动词-对象.js`、末尾显式 `browser.close()`。
