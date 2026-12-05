# 在线热更新说明（APK 1.1.0 起）

## 结论

从 **1.1.0** 开始，APK 只是一个 WebView 壳：

- 启动时优先加载线上网页；
- 以后改网页只要推 GitHub，朋友**重开 App 就是新版**，不需要再发 APK；
- 只有改原生壳（`MainActivity.java`、权限、图标、包名、远程地址）才需要重新打 APK。

## 启动顺序

1. **文档 URL**：`https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html`
   - 这样相对资源（`icons/`、`supabase.js`、`manifest`）都从 jsDelivr 加载，国内通常比 GitHub Pages 快。
2. **HTML 内容**：`shouldInterceptRequest` 里用原生 HTTP 拉取
   `https://rawcdn.githack.com/pinkyhong/brain-training/master/index.html`
   - jsDelivr 会把 `.html` 当 `text/plain`，不能直接渲染；
   - rawcdn 返回 `text/html`，且 `cache-control: no-store`，push 后就是最新；
   - 原生请求不会触发 raw.githack 的“外部内容提示”页（浏览器直接打开才会）。
3. **HTML 兜底**：rawcdn 失败 → 再原生拉 jsDelivr 的 HTML（带 10 分钟 `?v=` 参数）。
4. **页面兜底**：HTML 都失败 → 跳 GitHub Pages。
5. **本地兜底**：GitHub Pages 也失败 → `file:///android_asset/index.html`（断网可用）。

> 注意：HTML 的 document URL 仍是 jsDelivr，所以页面 Origin、localStorage、Supabase 都在 jsDelivr 下；资源也走 jsDelivr。

## 以后怎么更新

```bash
cd /Users/pinkyhong/codearts/2026-12-02-11-02-20/brain-training
# 改 index.html / 图标 / supabase.js ...

git add -A
git -c user.email=dev@local -c user.name=dev commit -m "feat: ..."
git push origin master          # 生产（朋友用的就是这个）
# 需要先测试再发生产时：先推 test，确认后再推 origin

# 如果改了 icons / supabase.js / manifest / sw.js，清一下 jsDelivr 缓存：
../android-apk-build/purge_jsdelivr.sh
```

朋友端：**完全退出 App 再打开**即可。HTML 从 rawcdn 实时取，通常不用等缓存。

## 什么时候还要发 APK

只有以下改动需要重新打包并让朋友覆盖安装：

- `android-apk-build/java/com/pinkyhong/brain/MainActivity.java`
- `AndroidManifest.xml` / 权限
- 应用图标、应用名、包名
- 远程地址常量（例如以后换成国内 OSS/CDN）

网页、样式、游戏逻辑、图标之外的资源，都不需要。

## 如果 CDN 在朋友那边还是慢/被墙

改 `MainActivity.java` 顶部的常量即可，改完重新打一次 APK：

```java
private static final String PRIMARY = "https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html";
private static final String HTML_FRESH = "https://rawcdn.githack.com/pinkyhong/brain-training/master/index.html";
private static final String BACKUP  = "https://pinkyhong.github.io/brain-training/index.html";
```

更稳的国内方案（需要你有对应账号，配一次即可）：

- 腾讯云 COS / 阿里云 OSS / 华为云 OBS：开静态网站托管 + HTTPS，把 `PRIMARY` 和 `HTML_FRESH` 都改成桶域名；
- 或 Gitee Pages（需实名/审核）。

改完后 `PRIMARY` 指向的页面会作为 document URL，资源也从同一域名加载；`HTML_FRESH` 可以指向同一个地址。

## 打包命令

```bash
cd /Users/pinkyhong/codearts/2026-12-02-11-02-20/android-apk-build
./build_bt.sh
# 输出：dist_bt/多巴胺脑力锻炼营.apk
```

当前交付：

- `多巴胺脑力锻炼营.apk`（1.1.0，热更新壳）
- `多巴胺脑力锻炼营-1.1.0.apk`（同名版本副本）
- `多巴胺脑力锻炼营.1.0.0.apk`（旧版备份）

## 真机/模拟器验证

```bash
adb install -r 多巴胺脑力锻炼营.apk
adb shell am start -n com.pinkyhong.brain/.MainActivity
adb logcat -s BrainTraining:I
```

正常日志应包含：

```text
load primary: https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html
html source=githack
intercept ok, html bytes=...
page finished: https://cdn.jsdelivr.net/...
dom {"t":"多巴胺脑力锻炼营","bt":"object","keys":4,...}
```

断网时会看到 `html source` 失败 → `redirect to backup` → `fallback to local`，最终仍能打开本地页面。

## 风险说明

- rawcdn.githack / jsDelivr 都是第三方免费 CDN，可能限流或不可达；代码里已有 GitHub Pages / 本地兜底。
- 远程页面来自你自己的仓库；请保护好 GitHub 账号，避免仓库被改。
- 第三方 CDN 只拿到公开的网页文件，不接触用户数据；在线功能仍走 Supabase。