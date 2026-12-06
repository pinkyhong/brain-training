-- 首页「今日 / 累计人数」自控统计（替代第三方 abacus 计数）
--
-- 用法：打开 Supabase 控制台 → SQL Editor → 粘贴本文件全部内容 → Run。
-- 执行完前端会自动优先走这里的 RPC；RPC 不可用时仍回退 abacus，不会白屏。
--
-- 自检（执行后在终端跑，等价于前端调用；uid 相同应返回相同 today_count）：
--   K=sb_publishable_27yjDoIDbUw859_50XS-fg_al4CZf6u
--   curl -s -X POST https://xbnlnbthzjzrxjsndnsx.supabase.co/rest/v1/rpc/bt_track_visit \
--     -H "apikey: $K" -H "Authorization: Bearer $K" -H 'Content-Type: application/json' \
--     -d '{"p_uid":"probe-1"}'
--   期望：[{"today_count":N,"total_count":M}]；若报 PGRST202 说明函数没建成功，
--   若读表返回 42501 permission denied 才是正确状态（匿名只能调函数，不能读表）。
--
-- 设计要点：
--   * 主键 (day, uid)：同一设备同一天只记一次，天然去重，不用先查后写。
--   * uid 是前端随机生成的匿名串（bt_uid），不含任何个人信息。
--   * security definer + revoke 表权限：匿名用户只能调函数，不能直接读写表。

create table if not exists public.bt_visits (
  day date not null,
  uid text not null,
  created_at timestamptz not null default now(),
  primary key (day, uid)
);

create index if not exists bt_visits_day_idx on public.bt_visits (day);

alter table public.bt_visits enable row level security;

create or replace function public.bt_track_visit(p_uid text)
returns table(today_count bigint, total_count bigint)
language plpgsql
security definer
set search_path = public
as $$
declare
  d date := (now() at time zone 'Asia/Shanghai')::date;
  t bigint;
  s bigint;
begin
  -- p_uid 为空时退化成「不记名」：给个固定串，避免 null 破坏主键
  if p_uid is null or length(btrim(p_uid)) = 0 then
    p_uid := 'anon';
  end if;

  insert into public.bt_visits(day, uid) values (d, p_uid)
    on conflict (day, uid) do nothing;

  select count(*) into t from public.bt_visits where day = d;
  select count(*) into s from public.bt_visits;
  return query select t, s;
end $$;

revoke all on public.bt_visits from anon, authenticated;
grant execute on function public.bt_track_visit(text) to anon, authenticated;

-- 可选：把 abacus 的历史累计数一次性写进来，避免切换后累计从 1 开始（只执行一次）。
-- 2026-12-06 时 abacus 累计 101 人，其中今日 23 人 → 历史 78 人。
--
-- ⚠️ 必须插到「昨天」，不能插到今天：day 用的是 Asia/Shanghai 当天日期，
--    插今天会让 today_count 立刻虚高 78，把今日真实数据污染掉。
-- ⚠️ 保持注释状态：本文件可能被重复执行，若长期留在正文里，明天再跑就会又插到今天-1。
--    迁移时单独复制下面 4 行执行一次即可。
-- insert into public.bt_visits(day, uid)
-- select ((now() at time zone 'Asia/Shanghai')::date - 1), 'legacy-' || g
-- from generate_series(1, 78) g
-- on conflict (day, uid) do nothing;
