# itch.io 商店页文案（可直接粘贴）

> 状态：文案完成，等素材（封面 / 截图）补齐后即可上架。
> 打包：`./deploy_itch.sh` → `~/Downloads/brain-training-itch.zip`（根目录即 index.html，`ITCH=true` 单机模式）
> 重要：itch 包是**离线单机版**，在线 PK / 排行榜全部关闭。文案里不得承诺实时对战，否则会吃差评。

---

## 1. 基本信息字段

| 字段 | 填写值 |
| --- | --- |
| Title | 多巴胺脑力锻炼营 · Brain Training Camp |
| 项目类型 | Game → HTML |
| Genre | Puzzle |
| 定价 | Free（可开 "Name your own price" 收打赏，建议先 Free 攒量） |
| 平台 | HTML5（勾选 Mobile friendly） |
| 语言 | English / 简体中文 / 繁體中文 / 日本語（游戏内可切） |

### Tagline（卡片副标题，一行）

```
16 brain games in one page. Same daily puzzle for everyone. No install, no signup.
```

### 短描述（搜索结果与卡片摘要，≤200 字符）

```
16 quick brain games in a single page — memory, math, logic, spatial. One shared daily puzzle, plus challenge codes to race friends offline. Free, no signup, built for phones.
```

### 标签（最多 10 个，itch 用小写连字符）

```
brain-training, puzzle, memory, math, daily-challenge, mobile, casual, short, singleplayer, logic
```

---

## 2. 英文描述（粘贴到 itch Description，支持 HTML）

```html
<p><strong>16 small games that fit in one page.</strong> No install, no account, no loading screen between rounds — tap a game, play in 30 seconds, close the tab.</p>

<p>Some test memory. Some test mental arithmetic. Some test whether you can hold a 3D shape in your head. All of them are short enough to play while waiting for a bus, and hard enough that you will want one more try.</p>

<h2>What's inside</h2>
<ul>
  <li><strong>Memory</strong> — Memory Match, Card Flip Memory, Flash Recall, Reverse Recall</li>
  <li><strong>Numbers</strong> — Quick Math, Merge Numbers, Sudoku (4x4 / 6x6 / 9x9)</li>
  <li><strong>Logic</strong> — Pattern Logic, Color Clash (Stroop), Balance Scale</li>
  <li><strong>Spatial</strong> — Cube Count, Perspective, Slide Puzzle, Maze Escape, Shape Link</li>
  <li><strong>Attention</strong> — Schulte Grid</li>
</ul>

<h2>The daily puzzle</h2>
<p>Every day there is exactly one puzzle, and it is the same puzzle for everybody. The date picks both the game and the layout, so two people on opposite sides of the world get an identical board. Play it, keep your streak alive, come back tomorrow.</p>

<h2>Challenge codes</h2>
<p>Finish a round and you get a short code. Send it to a friend, they load the exact same board and try to beat your time and score. No servers, no lobbies, no waiting for anyone to come online — it works on a plane.</p>

<h2>Iron Run</h2>
<p>All 16 games back to back, one clock, no breaks. Your split times are tracked per game, so you can see exactly where you fell apart.</p>

<h2>Details</h2>
<ul>
  <li>Runs entirely in the browser, works offline after the first load</li>
  <li>Personal bests tracked per game and per difficulty</li>
  <li>Achievements, streaks, and a combo counter for consecutive correct answers</li>
  <li>Keyboard playable on desktop (1-9 to answer, Esc to go back, Space to continue)</li>
  <li>Four languages: English, Simplified Chinese, Traditional Chinese, Japanese</li>
  <li>No ads, no accounts, no analytics that identify you</li>
</ul>

<p><em>This page hosts the offline build. The full web version also has live online duels and a shared leaderboard — but everything described above works right here without a connection.</em></p>
```

> 最后那段斜体是**必须保留的诚实声明**。itch 版 `ITCH=true`，在线入口整块隐藏；不写清楚，玩家点开发现没有对战会直接差评。

---

## 3. 中文对照（自查用，不必上传）

- **一句话**：16 款脑力小游戏装在一个网页里，免安装免注册，手机打开就能玩。
- **每日一题**：每天全球同一题，日期同时决定「玩哪款」和「哪套题」，两人在不同国家打开是同一张盘。
- **挑战码**：打完生成短码，发给朋友，对方载入同一张盘比时间比分数。纯本地编码，飞机上也能玩。
- **铁人赛**：16 关连打一条时间轴，分项计时，能看出自己哪一关崩的。
- **不承诺**：实时对战、全球排行榜（itch 版没有）。

---

## 4. 素材清单（待补）

| 用途 | 尺寸 | 内容建议 | 状态 |
| --- | --- | --- | --- |
| 封面 Cover | 630×500 | 首页 16 图标网格 + 标题，暖色背景 | 待做 |
| 截图 1 | 1280×720 | 首页（16 个游戏卡片全貌） | 待截 |
| 截图 2 | 1280×720 | 每日一题弹窗（显示连续天数） | 待截 |
| 截图 3 | 1280×720 | 一款对局中（数立方体或翻牌记忆，视觉最强） | 待截 |
| 截图 4 | 1280×720 | 结算页（成绩 + 个人最佳 + 挑战码） | 待截 |
| 截图 5 | 1280×720 | 铁人赛横道图（16 项分时） | 待截 |
| GIF（可选） | ≤3MB | 连击弹出 + 判定浮层 3 秒 | 待录 |

截图统一用手机竖屏 390×844 的 2 倍图裁成 1280×720 会变形，**改用横屏或加背景板留白**，别硬拉。

---

## 5. 上架 Checklist

1. `./deploy_itch.sh` 出包，`unzip -l` 确认根目录就是 `index.html`
2. 本地 `python3 -m http.server` 起 `dist_itch/` 自测一遍（`--keep` 保留产物）
3. itch 新建项目 → 填 Title / Tagline / 短描述 / 标签 / Genre
4. Uploads → 传 ZIP → 勾 **This file will be played in the browser** + **Mobile friendly** → 视口设 800×600 或 "Fullscreen"
5. Embed 选项：勾 **Click to launch in fullscreen**（对局页不能有 itch 边框挤高度）
6. 传封面与 5 张截图，截图顺序按上表
7. Pricing → Free（或 Name your own price，最低 0）
8. 保存草稿 → 手机上打开 itch 页面真机点一遍 → Publish
9. 发布后在游戏内「关于」页补 itch 链接（可选）

---

## 6. 已知风险

- **iframe 里的 localStorage**：itch 是 iframe 托管，部分浏览器隐私模式会拦。游戏已做降级，但存档可能不落盘，文案里不要承诺「进度永久保存」。
- **全屏**：iframe 内 `requestFullscreen` 可能被拒，已做特性检测与隐藏，不影响主流程。
- **在线入口**：`ITCH=true` 写死，不靠 URL 参数，避免玩家手动拼 `?itch=0` 把假在线露出来。
