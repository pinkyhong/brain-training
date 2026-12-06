# 多巴胺脑力锻炼营

![games](https://img.shields.io/badge/games-11-ffc9de?style=flat-square)
![i18n](https://img.shields.io/badge/i18n-%E7%AE%80%C2%B7%E7%B9%81%C2%B7EN%C2%B7%E6%97%A5-c0a9ff?style=flat-square)
![build](https://img.shields.io/badge/build-none%20%C2%B7%20single%20file-9ad0f5?style=flat-square)
[![apk](https://img.shields.io/github/v/release/pinkyhong/brain-training?style=flat-square&label=APK&color=ffd43b)](https://github.com/pinkyhong/brain-training/releases/latest)
[![downloads](https://img.shields.io/github/downloads/pinkyhong/brain-training/latest/total?style=flat-square&label=%E4%B8%8B%E8%BD%BD&color=ffd43b)](https://github.com/pinkyhong/brain-training/releases/latest)
![pwa](https://img.shields.io/badge/PWA-offline%20ready-8ce99a?style=flat-square)
![license](https://img.shields.io/badge/license-MIT-4c9a6a?style=flat-square)

**▶ 在线试玩**：https://pinkyhong.github.io/brain-training/　　**📦 下载 APK**：[Releases](https://github.com/pinkyhong/brain-training/releases/latest)

多巴胺配色单页益智应用，共 11 个小游戏：滑块归位 / 记忆配对 / 图形连连看 / 数字合成 / 舒尔特方格 / 快闪记忆 / 数独 / 速算冲刺 / 迷宫逃脱 / 找规律 / 色词干扰，含铁人三项·五项·八项、在线人数与在线PK（Supabase Realtime）。

- 打开方式：浏览器直接打开 `index.html`
- 在线功能依赖 `supabase.js` 与网络
- 11 个游戏均支持单机练习中途自动保存（对局页另有 💾 手动保存），首页「继续上一局」可恢复
- 2026-12-05 新增的 4 个游戏为纯网页热更新；APK 1.1.8 起主通道为 GitHub Pages → Gitee → jsDelivr → Cloudflare，后续网页更新自动生效
- 新游戏全部支持 PK / 在线 PK：速算冲刺、色词干扰固定 20 题，找规律 12 题，迷宫同迷宫比步数/用时
- 题面数字改为糖果色数字格子；迷宫兔子和苹果使用 SVG 图标

## 参与开发

```bash
git clone git@github.com:pinkyhong/brain-training.git && cd brain-training
python3 -m http.server 8099 --bind 127.0.0.1     # 打开 http://127.0.0.1:8099/index.html
cd tests && npm install && npm run smoke          # 18 项全 ok 说明环境正常
```

- **新人先读**：`docs/协作指南.md`（15 分钟上手 + 三条最容易改错的地方）
- **规则是自动生效的**：`.codebuddy/` 下的文件会被 WorkBuddy / CodeBuddy 自动加载为项目级记忆，
  clone 下来 AI 就按团队约定工作，不用每次交代
- **发版前最低要求**：`cd tests && npm run all`（smoke + iron + pk 三项全绿）
- **发版权限在维护者手上**，成员提交分支 + PR 即可

## 交接文档

- **`docs/开发经验.md`：开发经验与维护手册 — 为什么这么设计、哪里最容易改坏、坑速查表、发版 checklist。接手/维护先读这份**
- `docs/协作指南.md`：团队上手指南、分区边界、红线
- `.codebuddy/CODEBUDDY.md`：项目记忆（架构、文件地图、命令）— AI 自动加载
- `.codebuddy/rules/`：发版流程 / 红线 / 测试要求 — AI 自动加载
- `tests/`：回归测试脚本（puppeteer-core + 本机 Chrome）
- `HANDOFF.md`：架构、页面/代码映射、Supabase、部署与已知坑
- `NEXT_TASKS.md`：待实现的 5 项需求与验收标准
- `HOT_UPDATE.md`：APK 在线热更新说明
- `CHANGELOG.md`：版本更新日志（网页改动 + 壳版本）
- `CREDITS.md`：图形素材来源（Twemoji / OpenMoji）
- `pattern-options/`：图案风格对比页（A 软糖水果已选）
- `docs/social-card.html`：仓库社交预览卡的源文件（改完用无头 Chrome 截 1280×640 覆盖 `docs/social-preview.png`）

## 许可

本仓库代码以 **MIT** 发布，见 `LICENSE`。

第三方图形不适用 MIT：记忆配对 / 图形连连看的水果图标来自 **Twemoji（CC-BY 4.0）**，保留署名即可商用；
`pattern-options/` 里的 OpenMoji 参考图（CC BY-SA 4.0）仅用于风格挑选，未进入正式页面。详见 `CREDITS.md`。

