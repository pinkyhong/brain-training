# 多巴胺脑力锻炼营 · 交接文档（HANDOFF）

> 用途：让新接手的 Agent 在不加载旧 23MB 会话的前提下，快速理解项目并继续开发。
> 基线：`brain-training` @ commit `15be5e1` + 2026-12-05 工作区修复，`index.html` 共 2701 行 / 175 KB。
> 更新时间：2026-12-05

---

## 1. 一句话说明

纯静态单页 PWA，7 个小游戏 + 铁人三项/五项 + 在线人数/在线 PK，使用 Supabase Realtime（Presence + Broadcast），通过 GitHub Pages 部署。**没有构建步骤，直接改 `index.html` 即可。**

---

## 2. 立即上手

```bash
# 项目目录
cd /Users/pinkyhong/codearts/2026-12-02-11-02-20/brain-training

# 本地预览（不要用 file://，Supabase 和 PWA 需要 http）
python3 -m http.server 8080
# 打开 http://localhost:8080/index.html

# 语法自检：本机没有 node，直接浏览器打开看 Console 是否有 SyntaxError
# 或用 macOS 自带 JXA 编译内联脚本（把绝对路径换成实际路径）：
osascript -l JavaScript -e 'ObjC.import("Foundation");var p="/Users/pinkyhong/codearts/2026-12-02-11-02-20/brain-training/index.html";var h=ObjC.unwrap($.NSString.stringWithContentsOfFileEncodingError(p,$.NSUTF8StringEncoding,null));var r=/<script>([\s\S]*?)<\/script>/g,m,i=0;while((m=r.exec(h))!==null){i++;new Function(m[1]);}console.log("JS OK "+i)'
```

线上地址：

| 用途 | 地址 | 仓库 | 部署方式 |
|---|---|---|---|
| 生产 | https://pinkyhong.github.io/brain-training/ | `pinkyhong/brain-training` | GitHub Actions（`master`/`main` 推送触发） |
| 测试 | https://pinkyhong.github.io/brain-training-test/ | `pinkyhong/brain-training-test` | Pages 分支部署（`master` 根目录），Actions 工作流已移除 |
| 独立数独 | https://pinkyhong.github.io/sudoku-pwa-test/ | `pinkyhong/sudoku-pwa-test` | 独立项目，**不要混入本项目改动** |

本地 git 远程：

```bash
git remote -v
# origin = git@github.com:pinkyhong/brain-training.git      （生产）
# test   = git@github.com:pinkyhong/brain-training-test.git （测试）
```

发布约定：**先推 `test` 验证，再推 `origin` 生产**。测试站推送后需推一次提交触发 Pages 分支重建；生产站依赖 Actions。

---

## 3. 文件清单

| 文件 | 作用 | 备注 |
|---|---|---|
| `index.html` | 全部 UI + 样式 + 游戏逻辑 + 在线逻辑 | 单文件，175 KB，2701 行；改前先备份/用 git diff |
| `supabase.js` | Supabase JS SDK 打包产物（约 223 KB） | 不要手改；升级 SDK 时整体替换 |
| `manifest.webmanifest` | PWA 清单 | 名称、图标、主题色 |
| `sw.js` | Service Worker | 目前几乎为空（不缓存），改缓存策略时注意版本号 |
| `icons/` | 应用图标与 7 个项目图标 | `proj-slide.png` / `proj-memory.png` / `proj-link.png` / `proj-merge.png` / `proj-schulte.png` / `proj-flash.png` / `proj-sudoku.svg` |
| `*-icon-options/` | 本地图标候选草稿 | 已在 `.gitignore` 排除，不参与部署 |
| `.github/workflows/deploy.yml` | 生产 Actions 部署 | 测试仓库已删除该文件 |
| `README.md` | 极简说明 | 可补充链接到本文件 |
| `HANDOFF.md` | 本交接文档 | 新增 |
| `NEXT_TASKS.md` | 待办清单与验收标准 | 新增 |
| `HOT_UPDATE.md` | APK 在线热更新说明（1.1.1 起） | 新增 |

项目外层（`/Users/pinkyhong/codearts/2026-12-02-11-02-20/`）还有：

- `多巴胺脑力锻炼营.apk`：已打包的 Android WebView 壳（`android-apk-build/` 生成）。
- `android-apk-build/`：APK 构建脚本与暂存目录（`build_bt.sh`、`.stage_bt/`、`dist_bt/`）。
- `app-store/`：应用介绍、隐私政策、截图、商店图标。
- `health_check.sh` / `health.log`：线上健康检查脚本与日志。
- `sudoku-pwa-test/`：独立数独项目，**与主项目分开维护**。

APK 1.1.1 的 `assets/index.html` 为 175710 字节，与当前网页版一致；1.1.1 起默认加载线上网页，本地包只做断网兜底。

---

## 4. 页面与代码映射

所有页面都是 `<section class="screen">`，通过 `show(id)` 切换（`index.html:1184`）。

| 玩法 | section id | 核心 JS（行号基于当前版本） | 状态对象 |
|---|---|---|---|
| 首页/入口 | `hub` | `updateHub()` `index.html:2558` | `stt`、`OL` |
| 滑块归位 二级菜单 | `detail` | — | — |
| 滑块归位 练习选盘 | `practice` | `practiceSize` `index.html:1325` | — |
| 滑块归位 对局 | `play` | `startPlay:1211`、`renderBoard:1222`、`tryMove:1244`、`slideByDir:1270`、`finish:1294` | `S` |
| 记忆配对 | `memdetail` / `mempractice` / `memplay` / `mempk` / `memtutorial` | `memStart:1420`、`flipMem:1447` | `M` |
| 图形连连看 | `linkdetail` / `linkpractice` / `linkplay` / `linkpk` / `linktutorial` | `linkStart:1538`、`linkConnect` | `L` |
| 舒尔特方格 | `schdetail` / `schpractice` / `schplay` / `schpk` / `schtutorial` | `schStart`、`schDeck` | `C` |
| 快闪记忆 | `fldetail` / `flplay` / `flpk` / `fltutorial` | `FL_LEVELS:1850`、`flStart:1857`、`buildFlPad:1862`、`flShowQuestion:1871`、`flCheck:1895` | `F` |
| 数字合成（2048 类） | `mgdetail` / `mgpractice` / `mgplay` / `mgpk` / `mgtutorial` | `mgStart`、`mgMove`（触摸手势 `index.html:2077` 起） | `D` |
| 数独 | `sddetail` / `sdpractice` / `sdplay` / `sdpk` / `sdtutorial` | `sdStart`、`sdGen:2071`、`sdInput` | `SD` |
| 铁人三项/五项 | `tri` / `triplay` | `ironBegin:2472`、`ironEventDone:2494`、`ironFinish:2501` | `IRON` |
| 在线 PK 选择 | `online` | `openOnline:2387`、`ONLINE_CFG` | `onlineProj` / `onlineVal` |
| 在线大厅/PK | `online` 及各 `*pk` | Presence/Broadcast `index.html:2538-2701` | `stt` / `OL` |

调试接口：`window.__BT`（`index.html:2536`），可直接在控制台调用 `__BT.startPlay(...)`、`__BT.flStart(...)`、`__BT.mgMove(...)` 等做快速验证。

---

## 5. 在线能力现状（重要）

- Supabase 项目 URL / publishable key 内联在 `index.html:2541` 的 `CFG`。**不要把 key 复制到文档或提交信息里**，改配置只改这一处。
- 已真正联网的部分：
  - 首页「当前在线 N 人」：Supabase Presence，频道 `bt-hub`，`updateHub()` `index.html:2558`。
  - 接受/拒绝 PK、铁人三项/五项的在线邀请与成绩广播：`index.html:2564` 起。
- **未真正联网的部分**：各小游戏的「在线 PK」目前只是本地同盘/同题挑战码（`H1-...` / `M1-...` / `F1-...` 等编码），`online` 页面文案也写明「接入后端后开放」。
- Supabase 仍无持久化业务表；「今日/累计人数」改用外部计数服务 abacus（见第 9 节），不写用户身份信息。

---

## 6. 当前状态

- 最新 commit：`15be5e1`；工作区包含 2026-12-05 的 5 项修复（未提交/未推送）。
- 工作区还有 `?? icon-options/`（本地图标草稿，可忽略）。
- 2026-12-05 已完成：
  1. 滑块归位支持四向手机滑动 + 位移动画；点击仍保留兼容桌面；
  2. 对局页禁止页面滚动，棋盘/键盘加 `touch-action:none`，闪存页压缩高度适配小屏；
  3. 快闪键盘改为 1-9 / 空位 / 0 / 删除，0 在底部中间；
  4. 快闪最难档 700ms → 800ms；
  5. 首页新增「今日 / 累计」人数（外部计数服务，断网显示缓存/—）。
- 数字合成已恢复 ↑←↓→ 4 个按钮，并与滑动、键盘方向键并存：桌面可用鼠标点按钮，手机可滑动。
- 旧会话因 `ProviderError: ... x-auth-token not found` 中断，已归档到 `~/.codearts/kernel/sessions_archive/`。
- 本地验证：18 项浏览器断言全部 PASS（滑动四向、无效方向、键盘布局、0 键、800ms、按钮移除、滚动/`touch-action`、统计元素）。

---

## 7. 已知坑与开发约定

1. **单文件很大**：不要整份读入上下文。用 `grep -n` 定位后按行段 `sed -n 'a,bp'` / 编辑器局部读取。
2. **改 UI 先看 CSS 顶部**：`.screen`（`index.html:23`）、`.board`（`:75`）、`.fl-pad`（`:181`）、`.hub-net`（`:257`）是本次需求的关键样式。
3. **移动端滚动**：菜单页允许纵向滚动；对局页（`#play/#flplay/#mgplay/#sdplay/#linkplay/#memplay/#schplay/#triplay`）已 `overflow:hidden`，棋盘/键盘已加 `touch-action:none`。新增棋盘必须一起加，否则会带动页面。
4. **行号会漂移**：本文行号基于 `15be5e1`；改代码后用 `grep -n` 重新定位。
5. **测试站与生产站共用同一份代码历史**，但仓库独立；不要为了测试站删文件而影响 `origin` 生产仓库。
6. **APK 需要重新打包**才能反映网页改动；`android-apk-build/build_bt.sh` 可参考。
7. **数独独立项目**：`sudoku-pwa-test` 有独立仓库，不要在其中提交多巴胺主项目文件（历史上有一次误放已回滚）。

---

## 8. 接手检查清单

- [x] 阅读 `NEXT_TASKS.md`；T1 的 4 个按钮已确认属于数字合成并已移除。
- [x] 本地验证完成（Headless Chrome，18 项断言全部 PASS）。
- [x] JS 语法自检通过（3 个内联脚本）。
- [ ] 手机/WebView 实测：滑动不滚页、动画不卡、键盘布局正确、统计能显示。
- [ ] 推 `test` 分支验证 → 推 `origin` 生产 → 需要时重新打 APK。
- [x] `NEXT_TASKS.md` 已同步状态。

---

## 9. 2026-12-05 修复记录

| 项 | 实现 |
|---|---|
| T1 | `tryMove()` 加 FLIP 位移动画；新增 `slideByDir()` + `#board` 的 touchstart/touchmove/touchend；数字合成保留 ↑←↓→ 按钮 + 滑动 + 键盘，桌面鼠标可操作 |
| T2 | `html,body` 禁止 overscroll；对局页 `overflow:hidden`；`.play-wrap` 用 flex 填满剩余高度；闪存键盘/舞台紧凑化；棋盘与键盘 `touch-action:none` |
| T3 | `buildFlPad()` 改为 1-9 + 空占位 + 0 + 删除；0 在底部中间，删除在底部右 |
| T4 | `FL_LEVELS` 最后一档 `ms` 改为 800 |
| T5 | 末尾新增统计脚本：abacus 计数；同一设备累计只 +1、同一天今日只 +1；`localStorage` 缓存；失败显示 — |

注意：

- 统计依赖第三方 `abacus.jasoncameron.dev`（CORS 开放）。若该服务不可达，会显示上次缓存或 `—`；要完全自控可改用 `NEXT_TASKS.md` T5 的 Supabase 表 + RPC 方案。
- 网页代码已提交并推送；APK 1.1.1 已改为在线热更新壳（含 Gitee 国内备用），详见第 10 节。

---

## 10. APK 在线热更新（1.1.1 起）

详细说明见 `HOT_UPDATE.md`，这里只记关键点：

- 壳源码：`android-apk-build/java/com/pinkyhong/brain/MainActivity.java`（注意不是 sudoku 那份）。
- document URL 用 jsDelivr：`https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html`，让 icons / supabase.js 等资源走 jsDelivr。
- 因为 jsDelivr 把 `.html` 返回成 `text/plain`，壳用 `shouldInterceptRequest` 原生拉 HTML，强制 `text/html` 交给 WebView。
- HTML 首选 `https://rawcdn.githack.com/pinkyhong/brain-training/master/index.html`（`no-store`，push 即最新）；失败再回 jsDelivr。
- **Gitee 国内备用**：Gitee Pages 已于 2024-05 下线，改用现有 `pinkyhong/sudoku-pwa` 仓库的 `brain-training` 分支 raw：
  `https://gitee.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html`。
  壳原生拉 HTML，icons / supabase.js / manifest / sw.js 由 APK 本地 assets 返回，规避 Gitee raw 的 `text/plain`。
- 页面兜底顺序：主 CDN → Gitee → GitHub Pages → 本地。Gitee 新提交首次访问可能 451，壳会自动重试一次。
- 以后改网页除了 `git push origin master`，还要同步 Gitee：`git push git@gitee.com:pinkyhong/sudoku-pwa.git master:brain-training`。
- 以后改网页：推 `origin master` 即可，朋友重开 App 就是新版；只有改原生壳才需要重发 APK。
- 改 icons / supabase.js / manifest / sw.js 后，可运行 `android-apk-build/purge_jsdelivr.sh` 清 jsDelivr 缓存。
- 模拟器验证日志：`adb logcat -s BrainTraining:I`，正常应出现 `html source=githack`、`intercept ok`、`dom {"t":"多巴胺脑力锻炼营","bt":"object","keys":4,...}`。
