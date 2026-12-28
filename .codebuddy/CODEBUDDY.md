# 多巴胺脑力锻炼营 — 项目记忆

> 这个文件会被 WorkBuddy / CodeBuddy 自动加载为项目级记忆。团队成员 clone 仓库后即自动生效，无需额外配置。
> **规则细节见 `.codebuddy/rules/`；本文件只讲「这个项目是什么、代码在哪、怎么跑」。**

## 一、项目是什么

单页益智游戏 PWA，面向移动端。一个 `index.html` 装下全部逻辑（约 11,700 行 / 830KB），**没有任何构建步骤**。

- **18 个小游戏**：滑块归位、记忆配对、图形连连看、舒尔特方格、快闪记忆、数字合成、数独、速算冲刺、迷宫逃脱、找规律、色词干扰、数立方体、倒序复述、翻牌记忆、视角转换、重量天平、三角拼图、叠叠消
- **组合玩法**：铁人三项 / 五项 / 八项（随机或自选项目串联）
- **对战**：本地挑战码 PK（同种子同题）、在线 PK（Supabase Realtime 房间）
- **存档**：练习模式自动存档，首页「继续上一局」恢复（`localStorage`，按域名隔离）
- **额外分发**：Android WebView 热更新壳（APK），只负责加载网页，改网页不用重发 APK

## 二、文件地图

| 路径 | 作用 | 能不能改 |
|---|---|---|
| `index.html` | **全部游戏与 UI 逻辑**，唯一的真源码 | 核心，改动前先看 rules |
| `supabase.js` | 本地引入的 Supabase SDK（勿改） | ❌ 不要改 |
| `sw.js` | Service Worker | 谨慎，改了要升缓存版本 |
| `manifest.webmanifest` | PWA 清单 | 谨慎 |
| `icons/` | 应用图标 | 谨慎 |
| `deploy_test.sh` | 部署到测试站（GitHub Pages 测试仓） | 可改 |
| `deploy_cf.sh` | 生成 / 上传 Cloudflare Pages 包 | 可改 |
| `supabase/bt_visits.sql` | 首页统计建表脚本（幂等） | 可改 |
| `tests/` | 回归测试脚本（puppeteer-core） | 可改，鼓励补充 |
| `docs/` | 团队协作文档 | 可改 |
| `HANDOFF.md` / `NEXT_TASKS.md` / `HOT_UPDATE.md` | 历史交接与待办 | 只读参考 |
| `*-icon-options/`、`pattern-options/` | 图标/图案草稿对比页 | **本地草稿，别提交** |

## 三、常用命令

```bash
# 本地起服务（测试脚本默认连 8099）
python3 -m http.server 8099 --bind 127.0.0.1

# 跑回归（详见 tests/README.md）
cd tests && npm install && npm run smoke      # 11 游戏冒烟
npm run iron                                  # 铁人严格规则
npm run pk                                    # 双人联机 PK（需要两个浏览器上下文）
npm run sweep                                 # 12 视口响应式扫描

# 发版（三条通道，详见 .codebuddy/rules/release.md）
git add -u && git commit -m "feat: ..."
git push origin master        # 生产，Actions 自动部署
./deploy_test.sh              # 测试站
git push git@gitee.com:pinkyhong/sudoku-pwa.git master:brain-training   # 国内备用
```

## 四、技术约束（改动前必须知道）

1. **单文件是刻意设计**，不是技术债。APK 壳只下载 `index.html` 一个文件做热更新，拆成多文件会直接破坏热更新链路。
   → 新增功能**写在 `index.html` 内对应区块**，不要新建 js 文件。
2. **无构建 = 无编译期检查**。语法错了浏览器才报。改完务必：
   `node -e "new Function(require('fs').readFileSync('index.html','utf8').match(/<script>([\s\S]*)<\/script>/)[1])"` 或直接跑 `npm run smoke`。
3. **对局页 `overflow:hidden`**，菜单页才允许滚动。新增全屏页面要加进禁滚名单。
4. **输入框字号不得低于 16px**，否则 iOS 聚焦会放大整页。
5. **`index.html` 太大，不要整份读进上下文**。用 `grep -n` 定位 + `sed -n 'a,bp'` 局部读。
6. **布局三件事是默认基线，不需要用户重复交代**（居中 / 横竖屏 / 安全区）：
   - 新页面一律 `.screen` + `.wrap` + `.topbar`（自带 `--sat/--sab` padding + 毛玻璃状态栏带），**禁止自造 fixed 铺满**
   - 尺寸一律 `min(vw,vh,px)` 三元夹取，且必须写成**三段式**（静态回退 + `--btfwN` + 原值），老 WebView <79 不支持 `min()/clamp()`
   - 新游戏必须同时补横屏 `max-height:540px` 和矮竖屏 `max-height:700px` 两块 media query
   - 提交前跑 `tests/centering_check.js`、`tests/newgames_safe.js`、动过 `min/clamp` 再跑 `mathfn_fallback.js`
   → **完整细则与自检清单见 `.codebuddy/rules/layout.md`，改动布局前必读**。
7. **图标必须先出 ≥4 组候选给用户挑，选定后才接入**：新图标要与现有 UI 同族（外壳 rx28 + 2.5px 描边 +
   左上淡黄点 `cx24 cy22 r15` + `feDropShadow #4D2E72 .20`，主体两色只取品牌色板），
   对比页落 `icon-styles/pick.html`，**必须同时展示 126px / 46px / 32px** 三个尺寸（小尺寸糊的淘汰），
   用户明确选定后才写 `icons/` 与页面常量。内联 SVG 落地时禁 `<filter id>`，改 CSS `drop-shadow`。
   → **完整流程见 `.codebuddy/rules/icons.md`**。

## 五、代码分区（多人协作的分工边界）

各游戏用函数前缀天然分区，**请只改自己负责的前缀区块**，能大幅减少 git 冲突：

| 前缀 | 模块 | 大致函数数 |
|---|---|---|
| `sd*` | 数独 | 29 |
| `ng*` | 速算 / 色词 / 找规律 / 迷宫（NG 框架共用） | 34 |
| `fl*` | 快闪记忆 | 12 |
| `sch*` | 舒尔特方格 | 6 |
| `mem*` | 记忆配对 | 6 |
| 无前缀 | 框架层：路由 `show()`、存档、铁人 `IRON`、在线 `OL`、统计 | — |

**框架层（`IRON` / `OL` / 存档 / `show()`）改动影响所有游戏，改前先和其他人打招呼。**

## 六、已知的坑（详解在 rules/）

- jsDelivr 的 `@master` 会冻在旧快照，purge 会返回 `throttled:true` 的**假成功**
- Gitee 的 `gitee.com/.../raw/...` 被审核拦成 451，必须用裸域名 `raw.giteeusercontent.com`
- `push` 到 `master` 会**直接上线生产**，没有缓冲
- 测试仓里不能有 `.github/workflows`，否则 Pages 部署会打架
- APK 里顶部被状态栏压住 / 底部按钮按不到 → 见 `rules/layout.md`（安全区变量链 + 布局铁律）
- 横屏 / 360×640 矮屏内容被裁 → 见 `rules/layout.md` §4 §5
