# 规则 · 发版与多通道分发

**发版 = 一条 commit 同时推到 4 条通道，每条通道的产物必须逐字节一致。**

## 一、四条通道与顺序

APK 壳按下表顺序 fallback，任何一条给了旧内容，用户就会看到旧界面：

| # | 通道 | 地址 | 更新方式 |
|---|---|---|---|
| 1 | GitHub Pages（生产） | `pinkyhong.github.io/brain-training/` | `git push origin master` → Actions 自动部署（1–10 分钟） |
| 2 | Gitee（国内备用） | `raw.giteeusercontent.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html` | `git push git@gitee.com:pinkyhong/sudoku-pwa.git master:brain-training` |
| 3 | jsDelivr | `cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html` | 自动跟随 master，但**必须 purge** |
| 4 | Cloudflare Pages | `brain-training-cn.pages.dev` | `./deploy_cf.sh` 生成 zip → 后台直传 |

另有测试站 `pinkyhong.github.io/brain-training-test/`，用 `./deploy_test.sh` 更新，**不属于生产链路**。

## 二、发版固定动作（顺序不能乱）

```bash
# 0. 改完先跑测试（见 testing.md），不过不许发
# 1. 提交：用 -u，不要用 -A（工作区有未跟踪的 *-icon-options/ 草稿）
git add -u && git commit -m "feat(xxx): ..."

# 2. 生产
git push origin master

# 3. 测试站（脚本会处理测试仓的提交历史，别手工 git push test master）
./deploy_test.sh

# 4. Gitee
git push git@gitee.com:pinkyhong/sudoku-pwa.git master:brain-training

# 5. Cloudflare（受控浏览器直传，见下）
./deploy_cf.sh

# 6. jsDelivr 清缓存
cd ../android-apk-build && ./purge_jsdelivr.sh

# 7. 四通道逐个算 md5 与本地比对（见下）
```

## 三、验收：必须逐通道算 md5

```bash
L=$(md5 -q index.html); SZ=$(wc -c < index.html); echo "LOCAL $L / ${SZ}B"
chk(){ f=/tmp/v_$3.html; code=$(curl -sL -m 25 -o "$f" -w "%{http_code}" "$2"); \
  s=$(wc -c < "$f"|tr -d ' '); m=$(md5 -q "$f"); \
  [ "$m" = "$L" ] && st="OK  " || st="DIFF"; printf "%-10s %s http=%s size=%s\n" "$1" "$st" "$code" "$s"; }
chk "GH生产" "https://pinkyhong.github.io/brain-training/index.html?v=$(date +%s)" a
chk "GH测试" "https://pinkyhong.github.io/brain-training-test/index.html?v=$(date +%s)" b
chk "CF"     "https://brain-training-cn.pages.dev/index.html?v=$(date +%s)" c
chk "Gitee"  "https://raw.giteeusercontent.com/pinkyhong/sudoku-pwa/raw/brain-training/index.html?t=$(date +%s)" d
chk "jsDelivr" "https://cdn.jsdelivr.net/gh/pinkyhong/brain-training@master/index.html?t=$(date +%s)" e
```

**不要靠「部署按钮点了」「Actions 绿了」判断成功，只认 md5。**

## 四、三个高频坑

### 1. jsDelivr 的假成功

- `purge.jsdelivr.net` 返回 `{"status":"finished","throttled":true}` 时是**假成功**——`finished` 但缓存没动。
- 当日反复 purge 会触发 per-path 限流，之后不同边缘节点各返回不同旧版本。
- 判据：`data.jsdelivr.com/v1/packages/gh/pinkyhong/brain-training/resolved?specifier=master` 看它解析到哪个 commit。
- **按 sha 取永远是准的**（`@<sha>/index.html`）。若 sha 正确而 `@master` 不对，说明仓库没问题，只是别名解析缓存。
- 对策：隔 10–30 分钟重跑一次，别猛刷。**一次 purge ≠ 永久生效**，master 每次新 push 都可能回退。

### 2. Gitee 必须用裸域名

`gitee.com/pinkyhong/sudoku-pwa/raw/brain-training/...` 会 302 到带签名的地址后返回 **451**（内容审核拦截）。
只有 `raw.giteeusercontent.com/...` 是 200。

### 3. Cloudflare Pages 只能走后台直传

有 `CLOUDFLARE_API_TOKEN` 时 `./deploy_cf.sh` 一条命令搞定。没有 token 时走受控浏览器：

```bash
PROF=<独立配置目录>
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --user-data-dir="$PROF" --remote-debugging-port=9333 \
  --no-first-run --no-default-browser-check \
  --no-sandbox --disable-gpu --in-process-gpu --disable-dev-shm-usage \
  "https://dash.cloudflare.com/<account>/pages/view/brain-training-cn"
```

- 那三个 `--no-sandbox/--disable-gpu/--in-process-gpu` **必须加**，否则沙箱初始化 FATAL。
- 走 CDP 导航到 `/deployments/new`，往 `input[type=file][accept=".zip"]` 塞 zip，点 Save and deploy。
- CF 有部署延迟，判据同样用 md5 轮询，不要看页面提示。
