# 在线热更新说明（当前 APK 1.2.10；1.1.4 起为 WebView 壳）

## 结论

从 **1.1.4** 开始 APK 是 WebView 壳；**1.1.6** 起主通道改为 GitHub Pages，解决 jsDelivr `@master` 分支缓存导致新网页不生效的问题；**1.1.8** 修了三处通道隐患（见下）；**1.2.0** 换整套图标并把内置页面升到四语言；**1.2.1** 让桌面应用名也跟着系统语言走；**1.2.9** 起双版本包（标准版 targetSdk 34 / 兼容版 targetSdk 28，按设备 API 自动选包）；**1.2.10** 加原生 `saveImage` 相册直存桥。

- 启动时优先加载线上网页；
- 以后改网页只要推 GitHub（并同步 Gitee 备用分支），朋友**重开 App 就是新版**，不需要再发 APK；
- 只有改原生壳（`MainActivity.java`、权限、图标、应用名、包名、远程地址）才需要重新打 APK。

### 1.2.10 原生存图桥（2026-12-14）

- 新增 `@JavascriptInterface` `BTApp.saveImage(dataUrl, name)`：壳把 PNG dataURL 解码后经 MediaStore 写相册——Android 10+ 用 `RELATIVE_PATH` = `Pictures/BrainTraining`（`IS_PENDING` 两段式），API 28 及以下直接 insert；成功 toast「已保存到相册」，失败返回 false，网页回退「长按图片保存」浮层。
- 双包：标准版 targetSdk 34 / 兼容版 targetSdk 28，同 `versionName 1.2.10` / `versionCode 22`；`version.json` 的 `apk` / `apkOld` / `oldMaxApi` 与 Cloudflare 中转的两个 APK 同步更新。
- 内置兜底页为 v1.2.45；首次联网后热更到线上网页（当前 v1.2.53）。

### 1.2.9 双版本包与设备 API（2026-12-07）

- 同一版本号出两个安装包：标准版（targetSdk 34，鸿蒙卓易通等新运行时）与兼容版（targetSdk 28，老安卓最大兼容）。
- 壳注入 `window.BT_ANDROID_API`，网页按 API ≤ 32 选兼容版、其余选标准版；浏览器打开时按 UA 推断。
- `version.json` 新增 `apkOld` / `oldMaxApi`，Cloudflare 中转同时放两份安装包（`brain-training.apk` / `brain-training-legacy.apk`）。

### 1.2.2 – 1.2.8 壳演进（2026-12-06 ~ 12-07）

- **1.2.2**：安全区避让（壳注入 `--sys-top` / `--sys-bottom`）、关闭 Android 10+ 透明导航栏对比度蒙层。
- **1.2.3**：状态栏毛玻璃；首页版本栏 + 在线更新提示（壳注入 `BT_APP_VERSION`）；APK 在线更新改走 Cloudflare Pages 中转。
- **1.2.4 / 1.2.5**：新增「数立方体」；版本号跟随网页同步递增。
- **1.2.6**：兼容老 WebView（Chromium 84-86），去 `inset` / `aspect-ratio`。
- **1.2.7**：App 内后台下载（`DownloadManager` + `BTApp` 桥），下载完回首页再问安装；外部链接转系统浏览器。
- **1.2.8**：修卓易通等新运行时启动闪退（注册广播补 `RECEIVER_EXPORTED` + 下载状态轮询兜底）。

### 1.2.1 应用名多语言（2026-12-06）

| 系统语言 | 桌面显示名 |
|---|---|
| 简体中文（默认） | 多巴胺脑力锻炼营 |
| English | Dopamine Brain Gym |
| 日本語 | ドーパミン脳トレ道場 |
| 繁體中文（台湾 / 香港） | 多巴胺腦力鍛鍊營 |

- 资源目录：`res/values/`（默认简中）、`values-en/`、`values-ja/`、`values-zh-rTW/`、`values-zh-rHK/`。
- **顺手修掉一个坑**：`build_bt.sh` 原来会用 `$APP` 变量**重写** `res/values/strings.xml`，导致改了资源文件却不生效（源文件里长期留着旧名「数独小宇宙」）。现在删掉这段，资源文件即真理，改名只改 `res/values*/strings.xml`。
- 与网页一致：应用名和页面内语言都跟随系统语言，两者取的名字相同（对应 `manifest.{en,ja,zh-Hant}.webmanifest`）。

### 1.2.0 壳更新（2026-12-06）

| 项目 | 1.1.9 及以前 | 1.2.0 |
|---|---|---|
| 启动图标 | 旧的四宫格图（满版浅紫底，无自适应层） | P1「奶油底 + 粉脑」，并提供 adaptive 分层 |
| 内置兜底页 | 中文单语 | 简中 / 繁中 / 英 / 日，跟随系统语言 |
| 安装包体积 | 933 KB | 342 KB |

- 图标走 `mipmap-anydpi-v26/ic_launcher.xml`（纯色底 + 透明前景层）：Android 8+ 由系统套圆形/圆角遮罩，不会像带透明圆角的图那样「小方块套大遮罩」露白边；Android 7 及以下回退到 `mipmap-*/ic_launcher.png` 满版方形图。
- 内置页仍是**最后一道兜底**（前面依次是 GitHub Pages → Gitee → jsDelivr → Cloudflare），只有全挂或断网才会用到它，所以也一并升到四语言。
- 体积下降是因为 assets 只打包页面真正引用的图标：整份 `icons/` 里的 512/1024 大图 WebView 一个都用不到，之前白占约 1MB。
- **换过图标的版本必须重装，覆盖安装即可**（keystore 未变，`SHA-1 4A:3D:F4:2F…`，不会提示签名冲突）。

### 1.1.8 原生壳修复（2026-12-06）

| 问题 | 现象 | 修法 |
|---|---|---|
| Gitee 备用链失效 | `gitee.com/.../raw/...` 会 302 到带 signature 的地址，该链被内容审核拦成 **451**，国内备用等于没有 | 改用裸域名 `raw.giteeusercontent.com`（实测 200，1.0~1.3s） |
| jsDelivr 兜底是旧版 | 固定 `@125e172` commit，落到这一层拿到的是旧游戏界面 | 改成 `@master`，跟随最新 |
| githack 层有害 | `rawcdn.githack.com` 返回 **175KB 截断旧版**，但校验只查标题能通过，用户会进旧界面 | 整层移除 |
| 系统字体缩放 | 用户把 Android 系统字号调大时，WebView 整体放大导致布局溢出、键盘被裁 | `settings.setTextZoom(100)` 锁死 |

> **2026-12-06 网页更新**：手机横屏对局页改左右分栏（快闪/数独/迷宫不再被裁）、输入框 16px 防 iOS 聚焦放大、`touch-action:manipulation` 禁双击缩放、`text-size-adjust` 防安卓字体增强、空存档不再污染「继续上一局」、迷宫难度参数容错。网页改动已推三通道，**无需重发 APK**；但要让旧壳自动切到可用备用源，需装 **1.1.8**。

> **2026-12-05 网页更新**：新增速算冲刺 / 迷宫逃脱 / 找规律 / 色词干扰 4 个游戏，并全部接入 PK / 在线 PK；速算与色词固定 20 题、找规律 12 题；题面改糖果数字格子，迷宫改用兔子/苹果图标；新增铁人八项，色词选项统一浅色底、无彩色点。1.1.4 及以前的 APK 需安装本次 **1.1.6**；之后网页更新会自动生效。

## 启动顺序

1. **主通道（GitHub Pages）**
   - document URL：`https://pinkyhong.github.io/brain-training/index.html`
   - HTML 内容：原生请求 Pages 首页（带 `?v=` 参数），推送后 10 分钟内自动更新
   - icons / `supabase.js` / manifest：同源走 GitHub Pages
2. **Gitee 国内备用**
   - document URL：`https://raw.giteeusercontent.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html`
   - HTML 内容：原生请求 Gitee raw 裸域名（Gitee 返回 `text/plain`，壳强制按 `text/html` 渲染）
   - icons / `supabase.js` / manifest / sw.js：**由 APK 内置 assets 直接返回**，不依赖 Gitee 的 MIME
   - ⚠️ 不要用 `gitee.com/.../raw/...`：它会 302 到带 signature 的地址，那条链被内容审核拦成 451
3. **jsDelivr `@master` / Cloudflare Pages**：jsDelivr 跟随 master 第三，`brain-training-cn.pages.dev` 最后兜底
   （原第三层 `rawcdn.githack.com` 已移除：实测返回 175KB 截断旧版）
4. **本地兜底**：`file:///android_asset/index.html`（断网可用）

## 关于 Gitee

- **Gitee Pages 已于 2024 年 5 月下线**，官方暂无恢复计划，不能再用它做静态网站托管。
- 这里的 Gitee 备用**不是 Gitee Pages**，而是：
  - 把 `brain-training` 仓库的 `master` 推到你已有的 `pinkyhong/sudoku-pwa` 仓库的 `brain-training` 分支；
  - App 用原生请求读取该分支的 `index.html`（Gitee raw）；
  - 其余资源用 APK 本地包，规避 Gitee raw 把 JS/HTML 返回成 `text/plain` 的问题。
- 新提交首次访问偶尔会返回 `451 The content may contain violation information`（Gitee 内容扫描），壳会自动重试一次；仍失败则继续走 jsDelivr / Cloudflare Pages / 本地。
- **2026-12-06 实测**：`gitee.com/.../raw/` 入口对 `index.html` 已稳定返回「302 → 带 signature 地址 → 451」，不是首次扫描的偶发现象；而裸域名 `raw.giteeusercontent.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html` 直接 200 且内容与本地 md5 一致。所以 1.1.8 起统一走裸域名。
- 若哪天裸域名也被拦，可在 Gitee 网页端把该分支改名为 `brain-training2` 重新推一份（同内容新仓库路径通常能绕过扫描缓存），再改壳里的常量。

## 以后怎么更新

```bash
cd <项目目录>/brain-training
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

朋友端：**完全退出 App 再打开**即可；主通道走 GitHub Pages（带 `?v=` 时间桶，10 分钟内自动更新）。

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

- 腾讯云 EdgeOne Pages / 腾讯云 COS / 阿里云 OSS / 华为云 OBS：开静态网站托管 + HTTPS，把 `PRIMARY` / `GITEE_HTML` 替换成桶域名；
- 这些需要你的云账号，配一次即可；之后仍然只更新网页，不用发 APK。

## Cloudflare Pages 怎么更新

项目 `brain-training-cn`（域名 `brain-training-cn.pages.dev`）。本机已配 wrangler OAuth（`npx -y wrangler@4 login` 一次即可），直接：

```bash
./deploy_cf.sh        # 自动上传并轮询线上 md5，直到与本地一致才返回 0
```

没有凭据（OAuth 与 `CLOUDFLARE_API_TOKEN` 都没有）时，脚本会退化为生成 `../brain-training-cf-upload.zip`：

```bash
./deploy_cf.sh        # → 只生成 zip，index.html 在 zip 根目录
```

然后 Dashboard → Workers & Pages → `brain-training-cn` → Create deployment → Upload assets → 拖入 zip → Deploy（免费版单次上传 25MB / 20000 文件，本站远低于上限）。
部署包内容：`index.html`、图标、`supabase.js`、`sw.js`、manifest、`_headers` 等运行时文件，外加 `android-apk-build/cf_update/` 里的 `version.json` 与两个 APK（`brain-training.apk` / `brain-training-legacy.apk`）。
凭据优先级与排障见 `docs/开发经验.md` 第 4 节「Cloudflare 部署凭据」。

## 打包命令

```bash
cd <项目目录>/android-apk-build
./build_bt.sh
# 输出：dist_bt/多巴胺脑力锻炼营.apk（标准版）+ dist_bt/多巴胺脑力锻炼营-兼容版.apk（兼容版）
# 同时复制到 ~/Downloads/（含 -v1.2.10 归档名）与 ../android-apk-build/cf_update/（brain-training.apk / brain-training-legacy.apk / version.json）
```

当前交付：

- `多巴胺脑力锻炼营.apk`（**1.2.10**，versionCode 22，标准版 targetSdk 34，线上分发名 `brain-training.apk`；主通道 GitHub Pages，Gitee 裸域名 / jsDelivr `@master` / Cloudflare Pages 备用，已锁 `setTextZoom(100)`）
- `多巴胺脑力锻炼营-兼容版.apk`（**1.2.10**，versionCode 22，兼容版 targetSdk 28，线上分发名 `brain-training-legacy.apk`；两个包同包名同版本号，一台设备只装其一）
- 以下为历史版本，仅作回滚参考（1.1.6 及以前的备用通道有缺陷，不要用）：
- `多巴胺脑力锻炼营-1.1.8.apk`（同名版本副本）
- `多巴胺脑力锻炼营-1.1.6.apk` / `多巴胺脑力锻炼营-1.1.5.apk`（旧版，备用通道有缺陷）
- `多巴胺脑力锻炼营-1.1.4.apk`（旧版）
- `多巴胺脑力锻炼营-1.1.3.apk` / `多巴胺脑力锻炼营-1.1.2.apk` / `多巴胺脑力锻炼营-1.1.1.apk` / `多巴胺脑力锻炼营-1.1.0.apk`（旧版）
- `多巴胺脑力锻炼营.1.0.0.apk`（旧版备份）

> 签名证书 SHA-256 全程一致（`f3e55c7b…bd5f`），可直接覆盖安装，无需卸载。

## 验证

```bash
adb install -r 多巴胺脑力锻炼营.apk
adb shell am start -n com.pinkyhong.brain/.MainActivity
adb logcat -s BrainTraining:I
```

正常主通道日志：

```text
html source=pages
intercept ok, html bytes=829859
dom {"t":"多巴胺脑力锻炼营","bt":"object","sup":"object","ico":192,"keys":4,...}
```

强制 Gitee 备用（调试）：

```bash
adb shell am start -n com.pinkyhong.brain/.MainActivity --ez force_gitee true
```

应看到：

```text
debug force gitee
gitee html ok, bytes=262190
page finished: https://raw.giteeusercontent.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html
dom {"t":"多巴胺脑力锻炼营","bt":"object","sup":"object","ico":192,"keys":4,...}
```

断网：`primary html failed` → `gitee html failed` → `fallback to local`，最终仍能打开本地页面。

## 风险说明

- jsDelivr / Gitee raw / Cloudflare Pages 都是第三方通道，可能限流或临时不可达；代码里已有 GitHub Pages / 本地兜底。
- jsDelivr 对 `@master` 有约 12 小时分支缓存，发版后立即落到这一层可能仍拿到上一版；它只是第三优先，可接受。
- Gitee 内容扫描可能对新提交短暂返回 451；`gitee.com/.../raw/` 入口已被稳定拦截，**1.1.8 起改用裸域名** `raw.giteeusercontent.com`。
- 远程页面来自你自己的仓库；请保护好 GitHub / Gitee 账号，避免仓库被改。
- 第三方 CDN 只拿到公开网页文件，不接触用户数据；在线功能仍走 Supabase。