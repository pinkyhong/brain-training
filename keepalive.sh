#!/bin/bash
# Supabase 免费项目保活：调用 RPC bt_track_visit 产生一次真实数据库写入。
# 说明：Supabase 判定闲置看的是「数据库活动」，/auth/v1/health 不算，
#       所以这里必须走 REST RPC，不能用 health 端点探测代替。
# 频率建议：每天一次即可（7 天窗口内留足余量）。
set -u
BASE="$(cd "$(dirname "$0")" && pwd)"
SRC="$BASE/index.html"
LOG="/Users/pinkyhong/codearts/2026-12-02-11-02-20/keepalive.log"
TS(){ date "+%Y-%m-%d %H:%M:%S"; }
line(){ echo "$(TS) $*" | tee -a "$LOG"; }

# 从 index.html 读取 Supabase 配置，保证 key 只有一处真相
get_conf(){
  python3 - "$SRC" "$1" <<'PY'
import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
key=sys.argv[2]
m=re.search(r"var SB=\{\s*url:'([^']+)'[\s\S]{0,200}?key:'([^']+)'",s)
if not m:
    m=re.search(r"url:'([^']+\.supabase\.co)'[\s\S]{0,200}?key:'(sb_publishable_[^']+)'",s)
print(m.group(1)+' '+m.group(2) if m else '')
PY
}
read URL KEY < <(get_conf src)
if [ -z "${URL:-}" ] || [ -z "${KEY:-}" ]; then
  line "FAIL 无法从 index.html 读取 Supabase 配置"
  exit 1
fi

# 固定 uid：保活请求每天占一个统计名额，用专用串避免和真实用户混在一起
BODY='{"p_uid":"keepalive-bot"}'
resp=""; code="000"
for i in 1 2 3; do
  resp=$(curl -sS --max-time 20 -w '\nHTTP=%{http_code}' -X POST "$URL/rest/v1/rpc/bt_track_visit" \
    -H "apikey: $KEY" -H "Authorization: Bearer $KEY" -H 'Content-Type: application/json' \
    -d "$BODY" 2>&1)
  code=$(printf '%s' "$resp" | grep -o 'HTTP=[0-9]*' | tail -1 | cut -d= -f2)
  [ "$code" = "200" ] && break
  sleep 3
done
line "rpc http=$code resp=$(printf '%s' "$resp" | head -1)"
if [ "$code" = "200" ]; then
  line "RESULT PASS（数据库写入成功，项目保持活跃）"
  exit 0
else
  line "RESULT FAIL（保活失败，检查项目是否被暂停）"
  exit 1
fi
