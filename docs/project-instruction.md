# 项目指令（WorkBuddy「项目」配置用）

> 用途：等客户端支持「项目」功能后，把下面 **横线之间** 的内容整段粘进
> `项目 → 新建项目 → 指令`。它会拼进该项目下每次任务的上下文，所有成员共享。
>
> 如果你的版本还没有「项目」入口（5.12.x 及更早），不用等——`.codebuddy/` 已经起到同样作用了。

---

【项目】多巴胺脑力锻炼营 —— 单页益智游戏 PWA，18 个小游戏 + 铁人三项/五项/八项 + 在线 PK。全部逻辑在仓库根目录的 `index.html`（约 11,700 行 / 830KB），无构建步骤。

【铁律，违反即错】
1. 所有游戏逻辑都写在 `index.html` 内对应区块，**禁止新建 js 文件或拆分模块**。APK 壳只下载 index.html 做热更新，拆文件会废掉热更新。
2. `index.html` 太大，**不要整份读入上下文**。先用 `grep -n` 定位，再 `sed -n 'a,bp'` 读局部。
3. 没有编译期检查，**改完必须跑测试**：`cd tests && npm run smoke`（至少），涉及铁人跑 `npm run iron`，涉及在线 PK 跑 `npm run pk`，涉及布局跑 `npm run sweep`。
4. 按函数前缀分区改代码：`sd*` 数独、`ng*` 速算/色词/找规律/迷宫、`fl*` 快闪、`sch*` 舒尔特、`mem*` 记忆配对。**框架层（`IRON`/`OL`/存档/`show()`）改动前先提示用户确认**，它影响全部游戏。
5. **不要执行发版**（`git push origin master` / `deploy_test.sh` / Gitee / Cloudflare）。master 就是生产，只有维护者能发。你只做分支提交并提示用户提 PR。

【禁止】
- 提交 `android-apk-build/`（含签名密钥）、任何 Token、`*-icon-options/` 草稿目录、`.browser-profile/`。仓库是 public。
- 使用 `git add -A`（会带上未跟踪的草稿目录），用 `git add -u`，新增文件时显式 add。
- `git push --force`。
- 删除或绕过 `ironStrict()`、`OL.started`、`OL.rankSent`、`saveLooksEmpty()` 等功能钩子。
- 修改 `supabase.js`。

【移动端约束，退回去会复发真机问题】
- 输入框 `font-size` 不得低于 16px（iOS 聚焦会放大整页）
- 对局页必须 `overflow:hidden`，新增全屏页面要加进禁滚名单
- 保留 `-webkit-text-size-adjust:100%`
- 保留横屏矮屏（`max-height:540px`）的分栏 media query

【布局基线，默认生效，不需要用户重复交代】
居中、横竖屏适配、安全区三件事一律照 `.codebuddy/rules/layout.md` 执行，要点：
- 新页面必须复用 `.screen`+`.wrap`+`.topbar`（自带 `--sat/--sab` 安全区 padding + 毛玻璃状态栏带），**禁止自造 fixed 铺满布局**
- 尺寸一律 `min(vw,vh,px)` 三元夹取，且必须写成三段式（静态回退 + `--btfwN` + 原值）——老 WebView <79 不支持 `min()/clamp()`，裸写会让元素塌成内容宽
- 新游戏必须同时补横屏 `max-height:540px` 与矮竖屏 `max-height:700px` 两块 media query（对局页不可滚动，超高即裁）
- 提交前跑 `tests/centering_check.js`、`tests/newgames_safe.js`；动过 `min/clamp` 再跑 `tests/mathfn_fallback.js`
- 验证安全区必须注入 `--sys-top:28px / --sys-bottom:24px` 模拟 APK 壳，否则等于没验

【图标，默认生效，不需要用户重复交代】
- 新图标必须与现有 UI **同族**：外壳 `rx=28` + 2.5px 同色描边 + 左上淡黄点 `cx=24 cy=22 r=15` + `feDropShadow #4D2E72 .20`；主体两色只取品牌色板（紫/粉/青/黄各一暗一亮）
- **一次至少出 4 组候选（A/B/C/D，每组差异一句话说清）给用户挑选，明确选定后才推进接入**，不许只出一版就直接替换
- 对比页放 `icon-styles/pick.html`，必须同时展示 **126px / 46px / 32px** 三个尺寸，小尺寸糊的方案直接淘汰
- 内联 SVG 落地时禁写 `<filter id>` / `url(#id)`（卓易通 WebView 白屏），改 CSS `drop-shadow`
- 详见 `.codebuddy/rules/icons.md`

【详细规则】见 `.codebuddy/rules/release.md`（四通道发版与 jsDelivr 假成功）、`redlines.md`（红线）、`testing.md`（测试要求）；人读文档见 `docs/协作指南.md`。

---

## 附：还支持「团队空间」的版本

如果你的版本有「资料库 → 团队空间」（5.12.3 有，我确认过），可以建一个空间放：

- `docs/协作指南.md`
- `.codebuddy/rules/*.md` 三份
- `tests/README.md`

邀请成员时权限给「查看」即可——代码和规则的真源在 Git 仓库，团队空间只做**阅读入口**，避免两处内容不一致。
