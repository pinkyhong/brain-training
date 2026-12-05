# NEXT_TASKS · 多巴胺脑力锻炼营

> 状态：2026-12-05，旧会话最后一条消息中的 5 项已全部完成代码修改，并通过本地 Headless Chrome 的 18 项断言。
> 2026-12-05 追加：第 8~11 个游戏（速算冲刺 / 迷宫逃脱 / 找规律 / 色词干扰）已完成代码与本地验证，并全部接入 PK / 在线 PK；另有铁人八项。
> 仍需：真机（iOS / Android WebView / 鸿蒙）回归、推测试站、推生产站。纯网页改动无需重发 APK。
> 行号基于当前工作区版本（`index.html` 3333 行 / 246 KB）；改动后请用 `grep -n` 重新定位。

原需求原文：

> 滑块归位的移动方式用手机上的滑动方式不用点击，滑动做好动画过渡效果，模拟真实的滑动，类似2048那个取消上下左右4个按钮改为手机触屏的上下左右滑动，朋友反馈还是有页面滚动的问题，估计是页面的自适应适配没有做好，快闪记忆的数字键盘参考真实的键盘，0在最底部，降低一点难度，最难的时间改为0.8秒，首页找个角落加上今日人数及总人数

---

## T1. 滑块归位四向滑动 + 动画（已完成）

### 实现
- `tryMove()` `index.html:1244`：保留原移动规则，新增 FLIP 位移动画（旧位置 → 新位置，160ms），尊重 `prefers-reduced-motion`。
- 新增 `slideByDir(dir)` `index.html:1270`，把滑动方向映射为「空格相邻块」：
  - 右滑 → 空格左侧块右移；
  - 左滑 → 空格右侧块左移；
  - 下滑 → 空格上方块下移；
  - 上滑 → 空格下方块上移；
  - 空格已在对应边界时忽略，不计步数。
- `#board` 新增 `touchstart / touchmove / touchend / touchcancel` `index.html:1281`，阈值 24px；`touchmove` 时 `preventDefault`，配合 `#board{touch-action:none}`（`index.html:78`）防止滚页。
- 点击仍保留（`index.html:1233`），桌面端可继续用。
- 数字合成的 ↑←↓→ 按钮已恢复（`index.html:967-972`），与滑动、键盘方向键并存；桌面端可用鼠标点按钮，手机端可滑动。`mgMove` 逻辑不变。

### 已验证
- 右/左/上/下滑动各 1 次，目标块进入空格、空格位置正确、步数 +1。
- 空格在边界时反向滑动不改变棋盘、不增加步数。
- 数字合成页 `.mg-key` 数量为 4；点击上/下/左/右按钮均能正确移动。
- 对局页 `overflowY=hidden`，`#board` / `#flPad` 的 `touch-action=none`。

### 待真机确认
- 动画是否跟手、是否掉帧；iOS Safari / 鸿蒙 WebView 的手势冲突。
- 快速连续滑动时动画是否叠层（当前会重渲染，通常无问题）。

---

## T2. 修复页面滚动 / 自适应（已完成）

### 实现
- `html,body{overflow:hidden;overscroll-behavior:none}` `index.html:15`。
- `.screen` 默认仍可纵向滚动（菜单页需要）；对局页单独禁止：
  `#play,#flplay,#mgplay,#sdplay,#linkplay,#memplay,#schplay,#triplay{overflow:hidden}` `index.html:26`。
- `.play-wrap` 改为 `flex:1 1 auto; min-height:0; justify-content:space-between` `index.html:70`，让棋盘/键盘在剩余高度内布局，不再靠页面滚动。
- 棋盘/键盘统一 `touch-action:none` `index.html:78`。
- 快闪页压缩高度：`.fl-stage` 最小高度 `clamp(84px,15vh,160px)`、`.fl-pad` 宽 `min(88vw,320px)`、`.fl-key` 内边距/字号用 `clamp`，小屏不溢出。

### 已验证
- 对局页 `overflowY=hidden`；棋盘/键盘 `touch-action:none`。
- 需要进一步用真实设备看横屏矮屏（`@media (orientation:landscape) and (max-height:520px)`）与安全区。

### 待真机确认
- iPhone SE / 360×640 / 横屏 / 刘海屏安全区。
- 首页项目卡片仍能正常滚动。

---

## T3. 快闪记忆键盘改成真实布局（已完成）

### 实现
- `buildFlPad()` `index.html:1862`：
  ```
  1 2 3
  4 5 6
  7 8 9
    0 删除
  ```
- 第 10 格为 `.fl-key.ghost`（不可见、不可点、占位），0 在第 11 格（底部中间），删除在第 12 格（底部右）。
- 新增 `.fl-key.ghost{visibility:hidden;pointer-events:none;...}` 样式。

### 已验证
- 键盘 12 个格子；文本顺序 `1..9, 空, 0, 删除`；0 在底部中间；ghost 在底部左；点击 0 能输入 `"0"`。

---

## T4. 快闪最难档改为 0.8 秒（已完成）

### 实现
- `FL_LEVELS` `index.html:1850` 最后一档：`{len:7,ms:700}` → `{len:7,ms:800}`，其余 7 档不变。

### 已验证
- `__BT.FL_LEVELS[7].ms === 800`。

---

## T5. 首页「今日人数 / 总人数」（已完成，外部计数）

### 实现
- 首页新增 `index.html:295`：
  ```html
  <div class="hub-stats">今日 <b id="hubToday">—</b> 人 · 累计 <b id="hubTotal">—</b> 人</div>
  ```
- 末尾新增统计脚本 `index.html:2661`：
  - 计数服务：`https://abacus.jasoncameron.dev`，命名空间 `pinkyhong-brain-training`；
  - 「累计」：同一设备一生只 `hit` 一次（`localStorage.bt_total_sent`）；
  - 「今日」：同一设备同一天只 `hit` 一次（`localStorage.bt_day_sent`，key 为 `day-YYYY-MM-DD`）；
  - 成功后读回两个计数；失败时显示 `localStorage.bt_stats_cache` 的上次值，否则 `—`；
  - 不发送任何用户标识或个人信息。
- 已验证：Headless Chrome 首次加载后 `hubToday=1`、`hubTotal=1`；离线/服务不可用时代码有 catch，不会阻塞首页。

### 注意
- 依赖第三方计数服务，若国内网络不可达会显示 `—` 或缓存值。需要完全自控时，改用下面的 Supabase 方案（需在 Supabase SQL Editor 执行）：

```sql
create table if not exists public.bt_visits (
  day date not null,
  uid text not null,
  created_at timestamptz not null default now(),
  primary key (day, uid)
);
alter table public.bt_visits enable row level security;

create or replace function public.bt_track_visit(p_uid text)
returns table(today_count bigint, total_count bigint)
language plpgsql security definer set search_path = public as $$
declare
  d date := (now() at time zone 'Asia/Shanghai')::date;
  t bigint; s bigint;
begin
  insert into public.bt_visits(day, uid) values (d, p_uid)
    on conflict (day, uid) do nothing;
  select count(*) into t from public.bt_visits where day = d;
  select count(*) into s from public.bt_visits;
  return query select t, s;
end $$;

revoke all on public.bt_visits from anon, authenticated;
grant execute on function public.bt_track_visit(text) to anon, authenticated;
```

前端改为：
```js
client().rpc('bt_track_visit', { p_uid: localStorage.getItem('bt_uid') || (localStorage.setItem('bt_uid', crypto.randomUUID()), localStorage.getItem('bt_uid')) })
  .then(function(r){ if(!r.error && r.data && r.data[0]) setStats(r.data[0].today_count, r.data[0].total_count); });
```

---

## 回归与发布清单

- [x] JS 语法自检（3 个内联脚本）。
- [x] Headless Chrome 18 项断言（滑动四向、无效方向、键盘布局、0 键、800ms、按钮移除、滚动/touch-action、统计元素）。
- [x] 首页统计实际返回 1/1。
- [ ] iOS Safari / Android Chrome / 鸿蒙 WebView 真机回归。
- [ ] 推 `test` 分支验证：`git push test master`（测试站为分支部署，推送后等 Pages 重建）。
- [ ] 推 `origin` 生产：`git push origin master`（Actions 部署）。
- [ ] 需要 APK 时：同步 `index.html` 到 `android-apk-build/.stage_bt/bt/assets/` 后运行 `build_bt.sh`。

## 调试入口

`window.__BT` 已暴露 `slideByDir` 与 `FL_LEVELS`，可直接在 Console 验证：

```js
__BT.startPlay(3,'practice',123);
__BT.S.board=[1,0,2,3,4,5,6,7,8]; __BT.S.blank=1; __BT.S.moves=0;
__BT.slideByDir('left');   // 期望 [1,2,0,...]，moves=1
__BT.flStart('practice',1);
document.querySelectorAll('#flPad .fl-key').length; // 12
__BT.FL_LEVELS[7].ms;      // 800
```

---

## T8. 新增 4 个游戏（已完成，2026-12-05）

### 实现
- 通用框架 `NG_CFG` / `NG`：`index.html:2715` 起；页面 `ngdetail / ngpractice / ngplay / ngtutorial` 在 `index.html:1234` 起。
- 首页新增 4 张 `proj-card`（`data-ng`），共 11 个游戏；图标 SVG 已内联为 data URI，兼容旧 APK 的 Gitee/本地兜底。
- 速算冲刺：固定 20 题，连击加分，答错只清空连击（T9 起改为固定题，用于 PK）。
- 迷宫逃脱：DFS 生成 7×7 / 9×9 / 11×11，滑动 + 方向键。
- 找规律：12 题，等差 / 倍数 / 交替 / 斐波那契 / 平方。
- 色词干扰：固定 20 题，点字的颜色而非字义，4 / 5 / 6 色（T9 起改为固定题，用于 PK）。
- 存档：4 个独立 key，RNG 状态续接；离开对局自动保存并停表，对局页提供 💾，首页恢复卡片同步。

### 已验证
- Headless Chrome 360×760 / 390×844：4 个首页卡片、4 个页面、难度选择、教学 3 步、答题反馈、倒计时结束、12 题完赛、迷宫 BFS 通关、存档→离开→继续、11×11 不溢出、图标解码正常。
- JS 语法检查（JXA）通过。

### 待真机确认
- 迷宫滑动与页面滚动的手势冲突；11×11 在 360×640 矮屏是否仍完整可见。
- iOS Safari / 鸿蒙 WebView 的点击延迟与音效（无音效）。

---

## T9. 新游戏加入 PK / 在线 PK（已完成，2026-12-05）

### 实现
- 速算冲刺、色词干扰改为**固定 20 题**；找规律保持固定 12 题；迷宫按同一种子生成同迷宫。
- 详情页新增「PK 对战」「在线 PK」；`ngpk` 页支持昵称、难度、发起挑战与粘贴挑战码加入。
- 挑战码 `N1-<key>-<diff>-<seed>-<correct>-<wrong>-<time>-<steps>-<nick>`。
- 排名规则：速算/色词/找规律先比正确率，再比用时；迷宫先比步数，再比用时。
- `ONLINE_CFG` 增加 math / maze / pattern / stroop，在线 PK 统一大厅可直接选难度进入。
- 题面：速算与找规律数字改为糖果色数字格子；迷宫起点/终点改用兔子/苹果 SVG 图标。

### 已验证
- 速算 20 题、色词 20 题、找规律 12 题均能正确结束并结算。
- 4 个游戏详情页 PK / 在线 PK 均能进入对应 `ngpk`；在线选难度可带入。
- 发起挑战生成 `N1-...` 挑战码；加入后同难度/同种子；错误挑战码被拒绝。
- 迷宫 SVG 图标 2 个、无 emoji；11×11 布局正常；练习存档/继续正常。

### 待真机确认
- 20 题 PK 在手机上的时长是否合适；迷宫 11×11 在 360×640 矮屏的滑动体验。

---

## T10. 铁人八项 + 色词选项底色（已完成，2026-12-05）

### 实现
- 首页「更多模式」新增「铁人八项」卡片（`data-mode="octa"`，图标 `icons/iron8.svg` 内联）。
- `openTri('octa')`：`IRON.need=8`，标题/说明自动切换；随机抽 8 或自选 8。
- `IRON_PROJECTS` 从 7 扩到 11，加入速算/迷宫/找规律/色词；`ironStartEvent` 路由到 `ngStart`，`ngFinish` 在 `IRON.active` 时调用 `ironEventDone`。
- 铁人在线 `ironBeginOnline` 支持 8 项。
- 色词干扰选项改为浅色渐变底 + 彩色圆点，题干颜色不再直接铺在选项底色上。

### 已验证
- 铁人三项/五项/八项分别抽取 3/5/8 项；八项说明显示 11 个项目。
- 8 项完整流程（速算/迷宫/找规律/色词交替）自动通关，`IRON.times.length=8`、结算「全部完成！」正常。
- 色词 4 个选项无内联背景、底色为浅色，正确色仅体现在圆点。
- JS 语法检查通过。
