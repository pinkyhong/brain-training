# 规则 · 布局（居中 / 横竖屏 / 安全区）

> **这三件事是默认基线，不需要用户每次重新交代。**
> 2026-12-08 用户明确要求：以后凡是新增页面、游戏、弹层、组件，都按本文件做，
> 提交前跑完 §6 验收。违反任何一条都会在真机（尤其 APK 壳）上直接翻车。

---

## 1. 四种必须过的屏幕

| 场景 | 判定条件 | 症状 |
|---|---|---|
| 竖屏标准 | 412×892 一类 | 基准态，`centering_check` 主力视口 |
| **矮竖屏** | `orientation:portrait` + `max-height:700px`（如 360×640） | play 屏 `overflow:hidden` 不可滚动，内容超高把 HUD / 底部选项**直接裁出视口** |
| **横屏矮屏** | `orientation:landscape` + `max-height:540px`（如 740×360） | 图形按 vw 算宽度 → 超出屏幕；HUD 整块在屏外 |
| 横屏较高 | `landscape` + `max-height:520px`（首页压缩块） | 首页 hero 占满，卡片被挤下去 |

**新增任何游戏，必须同时确认这四档都能玩。** 只测竖屏 = 没测。

---

## 2. 安全区（APK 里最容易翻车的一项）

### 变量链（不要自造）
```
壳注入 --sys-top / --sys-bottom   （dp，等于 CSS px；浏览器里不存在）
   ↓ html
--sat / --sab = var(--sys-top, env(safe-area-inset-top, 0px))
--sal / --sar = env(safe-area-inset-left/right, 0px)
   ↓ 兜底
html[data-nosafe-t]{--sat:28px}   /* 卓易通/鸿蒙给不出安全区时 JS 打属性 */
html[data-nosafe-b]{--sab:28px}
```
> Android WebView 的 `env(safe-area-inset-*)` **恒为 0**，只认刘海。别单靠 env()。

### 铁律
1. **新页面一律复用 `.screen` + `.wrap` + `.topbar`** —— 它们自带
   `padding: calc(var(--sat)+14px) ... calc(var(--sab)+22px)`，还有 `body::before` 那条
   高度 = `--sat` 的毛玻璃状态栏 banner（浏览器里高度 0，不显示）。
   **禁止自造独立 `position:fixed` 铺满布局** —— 会顶到状态栏、底部按钮被手势条吃掉。
2. 浮层可以 `position:fixed`，但 top 必须含安全区：
   `.judge-pop{ top:calc(var(--sat) + 92px) }`、`.ol-live{ top:calc(var(--sat) + 44px) }`。
3. **判定浮层这类要贴在内容下方的浮层，不能写死 top** —— 必须按
   `.screen.active .topbar` 的实测 `bottom + 8` 现算，回退 `--sat + 92px`。
   写死会盖住计时器 / 铁人赛横道图。
4. 横屏时要同步压缩 padding：`.screen{padding-top:calc(var(--sat)+6px); padding-bottom:calc(var(--sab)+8px);}`。

### 验证姿势（puppeteer 注入壳的量）
```js
await page.evaluate(() => {
  document.documentElement.style.setProperty('--sys-top', '28px');
  document.documentElement.style.setProperty('--sys-bottom', '24px');
});
```
不注入就截图 = 没验安全区（浏览器里 `--sat` 是 0，看着全对，装进 APK 全错）。

---

## 3. 居中

- 版心：`.wrap{width:100%; max-width:720px; margin:0 auto; display:flex; flex-direction:column;}` —— 居中靠这个，别在子元素上各自 `margin:auto`。
- 横向居中：flex column + `align-items:center`；grid 用 `justify-content:center`，列宽用 `minmax(0,1fr)` 防子元素撑破（`1fr` 会被内容撑开）。
- 图形 / 棋盘 / 卡片宽度：**一律 `min(vw, vh, px)` 三元夹取**，横屏时跟视口高走，不许只写 vw。
- 文字居中用 `text-align:center`，不要用 `padding-left` 硬怼。

### ⚠️ `min()` / `clamp()` 三段式铁律（v1.2.10 定稿）
Mate 20 实测 WebView < 79，**连 `min()/clamp()` 都不支持**：整条声明被丢弃 →
flex 居中容器里元素塌成内容宽（看起来像"没居中"）。所有含 `min()/clamp()` 的声明必须写成：

```css
.ng-cube{
  width:72vw;                                   /* ① 静态回退 */
  --btfw101-width:min(72vw,26vh,250px);         /* ② 原值存进自定义属性，供 polyfill 读 */
  width:min(72vw,26vh,250px);                   /* ③ 现代浏览器走这条 */
}
```
- `--btfwN` 编号**只增不重复**，用完一个取下一个。
- JS 拼接的内联 `clamp()` 没有 CSS 声明可回退，要手写双声明。
- **新增后必须跑 `node tests/mathfn_fallback.js`**；报「注入声明数: 0」是幂等正常（已注入过），不是失败。
- 纯改尺寸没动 `min/clamp` 的话不用重跑。

---

## 4. 横屏矮屏适配（新游戏必补）

主块：`@media (orientation:landscape) and (max-height:540px)`（index.html 内 `/* === 手机横置（矮屏）对局页适配 === */`）。
首页另有 `max-height:520px` 的 hero 压缩块，别混。

新游戏要加进去的固定几行：
```css
#ngplay .play-wrap{gap:6px;}
#ngplay .ng-stage{gap:8px;}
.ng-card{padding:12px;gap:8px;}
.ng-cube{width:52vw;--btfw8-width:min(52vw,34vh,240px);width:min(52vw,34vh,240px);}
.ng-options{grid-template-columns:repeat(4,1fr);gap:8px;}   /* 选项一行四列省高度 */
.ng-maze-wrap{display:grid;grid-template-columns:auto auto;align-items:center;justify-content:center;gap:14px;}
```
- 历史事故：数立方体 4×4 横屏**超出屏幕 215px**，HUD 完全在屏外。
- 迷宫方向键横屏挪到棋盘右侧（两列网格），别放下面。

---

## 5. 矮竖屏适配（360×640 一类）

块：`@media (orientation:portrait) and (max-height:700px)`。
原因：`#ngplay / #play / #flplay / #sdplay / ...` 都是 `overflow:hidden`（对局页禁滚），
内容超高不会滚动，**直接把 HUD 或底部选项裁掉**。

已修的既有 bug：360×640 下 memo 溢出 24px、balance 溢出 55px、「视角转换」底部两个选项被裁 62px。
处理手法：`.ng-card{padding:10px;gap:7px}`、`.ng-opt{padding:7px 8px}`、图形宽度收一档
（`.ng-cube{width:min(72vw,26vh,250px)}`）、`.iron-rail` 高度压缩。

> 矮屏 + 横屏两条 media query 是**并列**关系，不是二选一：一个手机既能竖也能横。

---

## 6. 验收命令（提交前必跑）

```bash
cd tests

node centering_check.js        # 4 视口 × (hub / ngdetail / 4 新游戏)：水平居中(左右差≤4px)、无横向溢出、卡片完整在视口内、HUD 不被遮
node newgames_safe.js          # 竖屏 412×892 + 横屏 740×360，注入 --sys-top/--sys-bottom 查安全区
GAMES=cube node newgames_safe.js   # 指定游戏（GAMES 逗号分隔）
node cube_safe_check.js        # 数立方体竖屏四屏（detail/practice/play/tutorial）
node cube_safe_land.js         # 数立方体 740×360 横屏
node mathfn_fallback.js        # 本次动过 min()/clamp() 就必须跑
npm run sweep                  # 12 视口横向滚动 + 徽章溢出扫描
```
`centering_check.js` 目前只覆盖 `reverse/memo/view/balance` 四款新游戏；
老游戏用 `npm run sweep` + `GAMES=xxx node newgames_safe.js` 补。**给新游戏加进去**（改 `GAMES` 数组）。

---

## 7. 提交前自检（逐条打勾）

1. 新页面是否用了 `.screen` + `.wrap` + `.topbar`？有没有自造 fixed 铺满？
2. 所有 fixed 元素的 top/left 是否含 `--sat` / `--sal`？
3. 新写的尺寸有没有**裸** `min()` / `clamp()`（缺三段式回退）？
4. 横屏 `max-height:540px` 块里有没有这个游戏？选项是否一行四列？
5. 360×640 竖屏下 HUD 和底部按钮还在视口内吗？
6. §6 的命令跑过了吗？`mathfn_fallback` 绿吗？

> 真机基准机：**Mate 20（WebView < 79）** —— 它过了，其他机型基本都过。
