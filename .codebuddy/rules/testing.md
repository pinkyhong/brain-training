# 规则 · 测试要求

**没有构建步骤，所以没有编译期兜底。改完必须跑测试，否则就是把 bug 直接发给线上用户。**

## 一、改什么 → 跑什么

| 你改了 | 最少要跑 | 为什么 |
|---|---|---|
| `index.html` 任意位置 | `npm run smoke` | 单文件，任何语法错误都会让**全部 11 个游戏**白屏 |
| 某个游戏的逻辑 | `npm run smoke` | 冒烟会逐个进游戏、点一下、抓 console 错误 |
| `IRON` / 铁人流程 / 任何 `ironStrict()` 相关 | `npm run iron` | 验证「答错不推进、必须重答本题」 |
| `OL` / 在线 PK / 结算 / 广播 | `npm run pk` | 双人真联机，验证名次与静默推送 |
| 布局、CSS、media query、字号 | `npm run sweep` | 12 个视口逐个截图，专抓横向滚动/元素裁切 |
| 存档逻辑 | `npm run smoke` + 手动验「继续上一局」 | 存档 bug 不报错，只会静默丢进度 |

**发版前的最低要求：`smoke` + `iron` + `pk` 三项全绿。**

## 二、怎么跑

```bash
# 1. 起本地服务（脚本默认连 8099）
python3 -m http.server 8099 --bind 127.0.0.1

# 2. 装依赖（只需一次）
cd tests && npm install

# 3. 跑
npm run smoke     # 11 游戏冒烟 + console 错误收集
npm run iron      # 铁人严格重答规则
npm run pk        # 双人联机 PK（起两个独立浏览器上下文）
npm run sweep     # 12 视口响应式扫描
```

Chrome 路径通过环境变量覆盖（Windows / Linux 成员必设）：

```bash
CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" npm run smoke
BASE_URL="http://127.0.0.1:8099/index.html" npm run smoke
```

## 三、测试为什么这么写

- 用 `puppeteer-core` + **本机已装的 Chrome**，不下载 Chromium（省几百 MB，也避免 CI 环境差异）。
- 页面暴露了调试接口 `window.__BT` / `window.BT_RT`，测试直接调到内部状态，不用靠点 UI 猜。
- 在线测试需要真实 Supabase 连接，**会用到线上房间**。跑之前确认没有真人在对局。

## 四、失败怎么排查

1. **`Cannot find module 'puppeteer-core'`** → 没在 `tests/` 里 `npm install`。
2. **连不上 8099** → 本地服务没起，或端口被占：`lsof -i :8099`。
3. **`Chrome not found`** → 设 `CHROME_PATH`。
4. **在线测试出现 presence 看不到对方** → 这是**等待时间不够**，不是 bug。测试脚本已把等待拉到 10 轮 × 1.5s，若仍失败先查网络。
5. **数独相关测试报 `NaN`** → 检查是不是把 `selectSdCell(r, c)` 当扁平索引调了。它收的是**两个参数**，不是 `selIndex`。

## 五、写新测试的约定

- 一个文件测一件事，命名 `动词-对象.js`（如 `save-restore.js`）。
- 末尾必须**显式关掉 browser**，否则进程挂住。
- 断言输出用 `PASS` / `FAIL` 前缀，便于 grep。
- 不要往仓库里放一次性 debug 脚本，验证完就删。
