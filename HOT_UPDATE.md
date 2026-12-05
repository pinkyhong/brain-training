# 在线热更新说明（APK 1.1.6 起；1.1.4 为旧壳）

## 结论

从 **1.1.4** 开始 APK 是 WebView 壳；**1.1.6** 起主通道改为 GitHub Pages，解决 jsDelivr `@master` 分支缓存导致新网页不生效的问题。

- 启动时优先加载线上网页；
- 以后改网页只要推 GitHub（并同步 Gitee 备用分支），朋友**重开 App 就是新版**，不需要再发 APK；
- 只有改原生壳（`MainActivity.java`、权限、图标、包名、远程地址）才需要重新打 APK。

> **2026-12-05 网页更新**：新增速算冲刺 / 迷宫逃脱 / 找规律 / 色词干扰 4 个游戏，并全部接入 PK / 在线 PK；速算与色词固定 20 题、找规律 12 题；题面改糖果数字格子，迷宫改用兔子/苹果图标；新增铁人八项，色词选项统一浅色底、无彩色点。1.1.4 及以前的 APK 需安装本次 **1.1.6**；之后网页更新会自动生效。

## 启动顺序

1. **主通道（GitHub Pages）**
   - document URL：`https://pinkyhong.github.io/brain-training/index.html`
   - HTML 内容：原生请求 Pages 首页（带 `?v=` 参数），推送后 10 分钟内自动更新
   - icons / `supabase.js` / manifest：同源走 GitHub Pages
2. **Gitee 国内备用**
   - document URL：`https://gitee.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html`
   - HTML 内容：原生请求 Gitee raw（Gitee 返回 `text/plain`，壳强制按 `text/html` 渲染）
   - icons / `supabase.js` / manifest / sw.js：**由 APK 内置 assets 直接返回**，不依赖 Gitee 的 MIME
3. **rawcdn / jsDelivr 固定 commit / Cloudflare Pages**：rawcdn 第三，`@125e172` 第四，`brain-training-cn.pages.dev` 最后兜底
4. **本地兜底**：`file:///android_asset/index.html`（断网可用）

## 关于 Gitee

- **Gitee Pages 已于 2024 年 5 月下线**，官方暂无恢复计划，不能再用它做静态网站托管。
- 这里的 Gitee 备用**不是 Gitee Pages**，而是：
  - 把 `brain-training` 仓库的 `master` 推到你已有的 `pinkyhong/sudoku-pwa` 仓库的 `brain-training` 分支；
  - App 用原生请求读取该分支的 `index.html`（Gitee raw）；
  - 其余资源用 APK 本地包，规避 Gitee raw 把 JS/HTML 返回成 `text/plain` 的问题。
- 新提交首次访问偶尔会返回 `451 The content may contain violation information`（Gitee 内容扫描），壳会自动重试一次；仍失败则继续走 GitHub Pages / 本地。

## 以后怎么更新

```bash
cd /Users/pinkyhong/codearts/2026-12-02-11-02-20/brain-training
# 改 index.html / 图标 / supabase.js ...

git add -A
git -c user.email=dev@local -c user.name=dev commit -m "feat: ..."

# 1) 推 GitHub 生产
git push origin master

# 2) 同步 Gitee 国内备用分支（必须做，否则备用源停留在旧版）
git push git@gitee.com:pinkyhong/sudoku-pwa.git master:brain-training

# 3) 如果改了 icons / supabase.js / manifest / sw.js，清一下 jsDelivr 缓存
../android-apk-build/purge_jsdelivr.sh
```

朋友端：**完全退出 App 再打开**即可；主通道从 rawcdn 实时取 HTML，通常不用等缓存。

## 什么时候还要发 APK

只有以下改动需要重新打包并让朋友覆盖安装：

- `android-apk-build/java/com/pinkyhong/brain/MainActivity.java`
- `AndroidManifest.xml` / 权限
- 应用图标、应用名、包名
- 远程地址常量
- APK 内置的 `assets/icons` / `assets/supabase.js`（如果 Gitee 备用源要用到新版资源）

网页、样式、游戏逻辑等都不需要。

## 如果希望更稳的国内托管

当前 Gitee raw 是零成本备用，但属于“借用 raw 文件”，不是正式静态托管。要更稳可以：

- 腾讯云 EdgeOne Pages / 腾讯云 COS / 阿里云 OSS / 华为云 OBS：开静态网站托管 + HTTPS，把 `PRIMARY` / `HTML_FRESH` / `GITEE_HTML` 替换成桶域名；
- 这些需要你的云账号，配一次即可；之后仍然只更新网页，不用发 APK。

## 打包命令

```bash
cd /Users/pinkyhong/codearts/2026-12-02-11-02-20/android-apk-build
./build_bt.sh
# 输出：dist_bt/多巴胺脑力锻炼营.apk
```

当前交付：

- `多巴胺脑力锻炼营.apk`（**1.1.6**，主通道 GitHub Pages，含 Gitee / rawcdn / jsDelivr 固定 commit / Cloudflare Pages 备用）
- `多巴胺脑力锻炼营-1.1.6.apk`（同名版本副本）
- `多巴胺脑力锻炼营-1.1.4.apk`（旧版）
- `多巴胺脑力锻炼营-1.1.3.apk` / `多巴胺脑力锻炼营-1.1.2.apk` / `多巴胺脑力锻炼营-1.1.1.apk` / `多巴胺脑力锻炼营-1.1.0.apk`（旧版）
- `多巴胺脑力锻炼营.1.0.0.apk`（旧版备份）

## 验证

```bash
adb install -r 多巴胺脑力锻炼营.apk
adb shell am start -n com.pinkyhong.brain/.MainActivity
adb logcat -s BrainTraining:I
```

正常主通道日志：

```text
load primary: https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html
html source=jsdelivr
intercept ok, html bytes=208501
dom {"t":"多巴胺脑力锻炼营","bt":"object","sup":"object","ico":192,"keys":4,...}
```

强制 Gitee 备用（调试）：

```bash
adb shell am start -n com.pinkyhong.brain/.MainActivity --ez force_gitee true
```

应看到：

```text
debug force gitee
gitee html ok, bytes=...
page finished: https://gitee.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html
dom {"t":"多巴胺脑力锻炼营","bt":"object","sup":"object","ico":192,"keys":4,...}
```

断网：`primary html failed` → `gitee html failed` → `fallback to local`，最终仍能打开本地页面。

## 风险说明

- rawcdn.githack / jsDelivr / Gitee raw 都是第三方通道，可能限流或临时不可达；代码里已有 GitHub Pages / 本地兜底。
- Gitee 内容扫描可能对新提交短暂返回 451；已加重试一次。
- 远程页面来自你自己的仓库；请保护好 GitHub / Gitee 账号，避免仓库被改。
- 第三方 CDN 只拿到公开网页文件，不接触用户数据；在线功能仍走 Supabase。