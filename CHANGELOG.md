# 更新日志

版本号规则：网页（`index.html`）随 commit 发布，APK 壳单独版本号（`versionName` / `versionCode`）。
装过一次 APK 之后，**网页更新会自动热更新，不必重下 APK**；只有改原生壳（图标、应用名、权限、远程地址）才需要发新包。

## 1.2.3 — 2026-12-06

壳版本 `versionCode 15` / `versionName 1.2.3`，网页版本 `1.2.3`。这版把 1.2.2 之后的几项修复一起收进正式包，并把 GitHub Release 的说明与附件对齐到当前代码。

- **状态栏毛玻璃**：顶部与状态栏重叠的地方加了一条 `backdrop-filter: blur(18px)` 的半透明带，图标和卡片不再糊在一起（浏览器里高度为 0，不影响网页版）。
- **修连连看图形缺失**：12 个水果 SVG 原有固定 `filter id="mfc1..mfc12"`，同页反复插入后卓易通 WebView 会引用到隐藏容器里的定义，导致部分图形消失。已去掉 SVG 内 `<filter>`，投影改用 CSS `drop-shadow`。
- **首页底部版本栏 + 在线更新提示**：显示网页版本与 App 版本（壳注入）；发现新版时显示「有新版本」和下载按钮。
- **APK 在线更新走 Cloudflare Pages 中转**（`https://brain-training-cn.pages.dev/brain-training.apk`），不再走 GitHub 直链，国内下载更快；`version.json` 由打包脚本自动生成。
- 继承 1.2.2 的安全区避让与透明导航条修复；四语文案同步。

> 装过 APK 后网页改动会自动热更新；这一版主要解决 GitHub Release 上的说明和 APK 还停留在旧包的问题。

## 版本栏与在线更新 — 2026-12-06

### 首页底部版本栏

首页最底部新增一行版本信息：网页版本 + App 版本。原生壳在 `onPageFinished` 里注入 `window.BT_APP_VERSION`，浏览器打开时显示「浏览器」。四语均已同步。

### 在线更新提示（APK 走 Cloudflare Pages 中转）

- 网页启动后异步读取 `version.json`（优先 CF Pages，失败退回 GitHub Pages / Gitee），发现新版本就在版本栏显示「有新版本 vX.Y.Z」和「下载更新」按钮。
- **下载链接走 `https://brain-training-cn.pages.dev/brain-training.apk`，不走 GitHub Release 直链**——实测 CF 国内约 270 KB/s，比 GitHub 快得多。
- `version.json` 与 APK 由 `build_bt.sh` 在打包时生成到 `android-apk-build/cf_update/`，`deploy_cf.sh` 一并上传；网页版本从 `index.html` 的 `WEB_VER` 常量自动提取，App 版本取自构建脚本的 `VN`，两处不用手改。

## 网页修复 — 2026-12-06

### 修「卓易通里连连看部分水果图形缺失」

现象：华为卓易通里的 APK 打开连连看，20 张牌只有 8 张能看到水果，其余只剩彩色底板，无法配对；记忆配对也有同类风险。本机 Chrome 完全正常。

根因：12 个水果 SVG 各自写了 `<filter id="mfc1">`…`mfc12`，而记忆配对、连连看、教程页会把同一套 SVG 反复插进 DOM。标准浏览器按第一个定义解析 `url(#mfcN)` 没问题，但卓易通的 WebView 会引用到隐藏容器里的定义，导致图形整个不渲染。

处理：SVG 内不再写 `<filter>` 和 `filter="url(#mfcN)"`，改在 `.ltile svg` / `.mface.front svg` 上用 CSS `drop-shadow(0 2px 2.6px rgba(90,70,140,.20))`，视觉基本一致且不再有 id 冲突。纯网页改动，重开 App 即热更新。

## 1.2.2 — 2026-12-06

壳版本 `versionCode 14` / `versionName 1.2.2`，安装包 340 KB。

### 修「顶部被状态栏压住、底部贴着手势条」

现象：APK 里返回按钮压在状态栏上、盘面上沿被顶掉一截，底部的「步数 / 提示」贴着手势条，点不准也看不清。

根因是个很常见的误解：`env(safe-area-inset-*)` 只在 iOS Safari 里等于状态栏/导航栏高度，**Android WebView 里恒为 0**（它只认刘海 display cutout）。而壳又开了沉浸式（`LAYOUT_FULLSCREEN | LAYOUT_HIDE_NAVIGATION`），页面于是铺到了系统栏下面。

壳其实一直在把量到的真实高度注入成 `html` 上的 `--sys-top` / `--sys-bottom`（`onPageFinished` 后推一次），但**网页里从来没用过这两个变量**，等于白量。

- `:root` 新增 `--sat / --sab / --sal / --sar`：优先取 `--sys-*`，浏览器里退回 `env()`
- `.screen` 四边 padding、`.ol-live` 的 top、横屏矮屏媒体查询全部改用这四个变量
- 实测：浏览器里 paddingTop 仍是 14px（不受影响）；壳注入 28/24 后为 42/46px
- **容器拿不到安全区时兜底**：鸿蒙上的「卓易通」这类 Android 容器量不到系统栏高度，两个注入值都是 0。此时在 WebView UA 下给 `html` 打 `data-nosafe-t/b`，退回经验常量（顶部 28px、底部 28px）；壳一旦能给出真实值就立刻撤掉，不叠加
- **状态栏毛玻璃**：系统状态栏本身是透明的，页面滚到顶部时卡片会和状态栏图标叠在一起。现在页面自己在顶部垫一层 28px 的磨砂带（`backdrop-filter: blur(18px)` + 底色半透明），把两者分开；浏览器里该高度为 0，不会出现

### 修「底部导航条那条白边」

- `windowBackground` 与 WebView 背景色从 `#EEE9FA`（淡紫）改成 `#F3EBD9`（与网页 body 同色）。网页没铺满时露出的是同色底，不再是突兀的浅色条。
- Android 10+ 默认会给透明导航栏垫一层对比度蒙层（`setNavigationBarContrastEnforced`），浅色页面下就是一条白边 —— 现已关掉，导航栏真正透出网页背景。
- 补 `windowLightNavigationBar`，浅色页面下导航图标为深色。

⚠️ 这版改的是**原生壳**，需要装一次新 APK（覆盖安装即可，签名未变）。之后继续热更新。

## 1.2.1 — 2026-12-06

壳版本 `versionCode 13` / `versionName 1.2.1`，安装包 336 KB。

### 桌面应用名跟随系统语言

| 系统语言 | 桌面显示名 |
|---|---|
| 简体中文（默认） | 多巴胺脑力锻炼营 |
| English | Dopamine Brain Gym |
| 日本語 | ドーパミン脳トレ道場 |
| 繁體中文（台湾 / 香港） | 多巴胺腦力鍛鍊營 |

- 资源目录 `res/values/`（默认简中）、`values-en/`、`values-ja/`、`values-zh-rTW/`、`values-zh-rHK/`。
- 修掉一个存在很久的坑：`build_bt.sh` 会用变量**重写** `res/values/strings.xml`，导致改资源文件不生效（源文件里长期留着旧名「数独小宇宙」）。现在删掉该段，资源文件即真理。

### 网页：四语言 + 首页语言选择

- 简体中文 / English / 日本語 / 繁體中文，按手机系统语言自动切换：`?lang=` 参数 > `localStorage` > 浏览器语言 > 简中；`zh-TW/HK/MO` 归到繁体。
- 首页新增语言选择条，随时手动切换，选择会被记住。
- 四种语言各自一份 `manifest`，装到桌面上的名字和页面语言一致。
- 文案覆盖 403 条，静态校验 100%，英文模式下全站残留中文 0。

### 网页：其它改动

- 前 7 个游戏卡片补回「在线」标签（此前只剩「可练习 / PK」，与实际能力不符）。
- 「继续上一局」右侧新增**一键清除**所有存档，误点可取消，清完回到空状态。
- 首页大图标与 App 图标统一为 K8 / P1 奶油硬糖风格（脑身 `#FFFDF8` + 投影、底 `#FFF6E7` 圆角）。

## 1.2.0 — 2026-12-06

壳更新，`versionCode 12`。

| 项目 | 1.1.9 及以前 | 1.2.0 |
|---|---|---|
| 启动图标 | 旧四宫格图（满版浅紫底，无自适应层） | P1「奶油底 + 粉脑」，并提供 adaptive 分层 |
| 内置兜底页 | 中文单语 | 简中 / 繁中 / 英 / 日，跟随系统语言 |
| 安装包体积 | 933 KB | 342 KB |

- 图标走 `mipmap-anydpi-v26/ic_launcher.xml`（纯色底 + 透明前景层），Android 8+ 由系统套圆形 / 圆角遮罩，不会出现「小方块套大遮罩」露白边；Android 7 及以下回退满版方形 PNG。
- 体积下降：assets 只打包页面真正引用的图标，512 / 1024 大图 WebView 用不到，此前白占约 1 MB。

## 1.1.8 — 2026-12-06

原生壳修复。

| 问题 | 现象 | 修法 |
|---|---|---|
| Gitee 备用链失效 | `gitee.com/.../raw/...` 302 到带 signature 地址后被内容审核拦成 **451** | 改用裸域名 `raw.giteeusercontent.com` |
| jsDelivr 兜底是旧版 | 固定 commit `@125e172`，落到这层拿到旧界面 | 改 `@master`，跟随最新 |
| githack 层有害 | `rawcdn.githack.com` 返回 175 KB **截断旧版**，但校验只查标题能通过 | 整层移除 |
| 系统字体缩放 | 系统字号调大时 WebView 整体放大、布局溢出、键盘被裁 | `settings.setTextZoom(100)` 锁死 |

## 1.1.6 — 2026-12-05

- 主通道从 jsDelivr 改为 **GitHub Pages**，解决 jsDelivr `@master` 分支缓存导致新网页不生效。
- 启动顺序：GitHub Pages → Gitee 裸域名 → jsDelivr → Cloudflare Pages → 本地 assets 兜底。

## 1.1.4 — 2026-12-05

- APK 改为 WebView 壳，网页内容在线加载，后续前端更新无需重新发版。

## 网页更新（不涉及壳）

- **2026-12-06**：手机横屏对局页改左右分栏（快闪 / 数独 / 迷宫不再被裁）、输入框 16px 防 iOS 聚焦放大、`touch-action:manipulation` 禁双击缩放、`text-size-adjust` 防安卓字体增强、空存档不再污染「继续上一局」、迷宫难度参数容错。
- **2026-12-05**：新增速算冲刺 / 迷宫逃脱 / 找规律 / 色词干扰 4 个游戏，并全部接入 PK / 在线 PK；速算与色词固定 20 题、找规律 12 题；题面改糖果数字格子，迷宫改用兔子 / 苹果图标；新增铁人八项，色词选项统一浅色底。
