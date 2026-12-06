# 规则 · 红线（碰了会出事）

## 一、绝对不能提交的内容

| 别提交 | 原因 |
|---|---|
| `android-apk-build/`（尤其 `debug.keystore`） | **签名密钥。丢了就无法发布覆盖安装包**；泄露了别人能伪造你的 APK。该目录刻意不纳入本仓库 |
| 任何 PAT / API Token（GitHub、Cloudflare、Supabase service_role） | 仓库是 **public**，提交即公开 |
| `*-icon-options/`、`pattern-options/` | 本地草稿对比页，不该上线（已在 `.gitignore` 部分覆盖，但不是全部——所以提交用 `git add -u` 而非 `-A`） |
| `.browser-profile/`、`node_modules/` | 本地运行态 |

> 前端里的 `sb_publishable_...`（Supabase publishable key）是**设计上公开**的，可以留在 `index.html`。但要确认**绝不是** `service_role` 密钥。

## 二、不能随手改的文件

1. **`supabase.js`** — 本地引入的 SDK，改了就得同步所有调用点，风险高收益低。
2. **`.github/workflows/deploy.yml` 里的「Wait for pages artifact」步骤** — 删掉会复现偶发 `No artifacts named "github-pages"` 部署失败。
3. **测试仓 `brain-training-test` 里不能出现 `.github/workflows`** — 会和 Pages 部署打架。`deploy_test.sh` 已自动剔除，**别绕过脚本手工推**。
4. **`sw.js` 的缓存版本号** — 改静态资源时必须同步升版本，否则用户拿到旧缓存。

## 三、不能破坏的移动端约束

这些是踩过真机问题后修的，退回去会立刻复发：

- **输入框 `font-size` 不得小于 16px** — iOS 聚焦时会放大整页，导致页面横向滚动
- **对局页必须 `overflow:hidden`** — 新增全屏页面要加进禁滚名单（`#ngplay` 曾经漏掉）
- **`html` 保留 `-webkit-text-size-adjust:100%; text-size-adjust:100%`**
- **按钮/棋盘 `touch-action` 要正确** — `manipulation` 禁双击缩放，棋盘另需 `none`
- **横屏矮屏（`orientation:landscape and (max-height:540px)`）有专门分栏布局** — 加快闪/数独/迷宫时别破坏这组 media query

## 四、不能删的功能钩子

删除或绕过会导致规则失效、线上行为异常：

| 钩子 | 作用 |
|---|---|
| `ironStrict()` | 铁人赛「答错不许跳过、必须重答本题」的唯一开关。**绕过它等于破坏游戏规则** |
| `OL.started` | 在线 PK 中防止 presence sync 冲掉结算卡。删了房主看不到名次 |
| `OL.rankSent` | 结算榜单只广播一次，删了会重复推送 |
| `saveLooksEmpty()` | 清理历史空存档（否则首页「继续上一局」出现空局） |
| `saveXxx(force)` 的 `force` 参数 | 手动 💾 强制保存走这条，默认路径是「没玩过不写档」 |
| `ngStart` 里的难度夹取（5–13） | 防非法难度值崩盘 |

## 五、协作红线

- **不要直接 push 到 `master`**（它等于生产）。团队约定走分支 + PR，至少让第二个人看过 diff。
- **不要同时改框架层**（`IRON` / `OL` / 存档 / `show()`）。改之前先在群里说一声，否则必冲突。
- **不要 `git push --force`**。测试仓有大量部署提交，force 会把别人工作冲掉。
- **不要复制别人的 `.git` 目录**。本地 git 配置（remote 追踪、hooks）会一起带过去，造成推到错仓库。
