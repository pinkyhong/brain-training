# 项目指令（WorkBuddy「项目」配置用）

> 用途：等客户端支持「项目」功能后，把下面 **横线之间** 的内容整段粘进
> `项目 → 新建项目 → 指令`。它会拼进该项目下每次任务的上下文，所有成员共享。
>
> 如果你的版本还没有「项目」入口（5.12.x 及更早），不用等——`.codebuddy/` 已经起到同样作用了。

---

【项目】多巴胺脑力锻炼营 —— 单页益智游戏 PWA，11 个小游戏 + 铁人三项/五项/八项 + 在线 PK。全部逻辑在仓库根目录的 `index.html`（约 3600 行 / 268KB），无构建步骤。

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

【详细规则】见 `.codebuddy/rules/release.md`（四通道发版与 jsDelivr 假成功）、`redlines.md`（红线）、`testing.md`（测试要求）；人读文档见 `docs/协作指南.md`。

---

## 附：还支持「团队空间」的版本

如果你的版本有「资料库 → 团队空间」（5.12.3 有，我确认过），可以建一个空间放：

- `docs/协作指南.md`
- `.codebuddy/rules/*.md` 三份
- `tests/README.md`

邀请成员时权限给「查看」即可——代码和规则的真源在 Git 仓库，团队空间只做**阅读入口**，避免两处内容不一致。
