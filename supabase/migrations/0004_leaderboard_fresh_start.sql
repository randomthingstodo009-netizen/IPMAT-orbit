-- Fresh scoring epoch for the public leaderboard. Historical activity is not
-- backfilled: all existing accounts start at zero when this migration runs.
-- Subsequent mock/practice attempts are counted by created_at. Daily progress
-- is a best-so-far JSON snapshot, so preserve each user's initial total and
-- award only increases made after this migration.
create table if not exists public.orbit_leaderboard_settings (
  singleton boolean primary key default true check (singleton),
  starts_at timestamptz not null default clock_timestamp()
);
insert into public.orbit_leaderboard_settings (singleton)
values (true)
on conflict (singleton) do nothing;

create table if not exists public.orbit_leaderboard_daily_baseline (
  user_id uuid primary key references auth.users (id) on delete cascade,
  points bigint not null default 0
);

alter table public.orbit_leaderboard_settings enable row level security;
alter table public.orbit_leaderboard_settings force row level security;
alter table public.orbit_leaderboard_daily_baseline enable row level security;
alter table public.orbit_leaderboard_daily_baseline force row level security;
revoke all on public.orbit_leaderboard_settings from public, anon, authenticated;
revoke all on public.orbit_leaderboard_daily_baseline from public, anon, authenticated;

with daily_tracks as (
  select d.user_id, t.key as track,
    case when t.value ->> 'correct' ~ '^[0-9]{1,5}$' then (t.value ->> 'correct')::integer else 0 end as correct,
    case when t.value ->> 'answered' ~ '^[0-9]{1,5}$' then (t.value ->> 'answered')::integer else 0 end as answered
  from public.daily_progress as d
  cross join lateral pg_catalog.jsonb_each(
    case when pg_catalog.jsonb_typeof(d.data -> 'days') = 'object' then d.data -> 'days' else '{}'::jsonb end
  ) as day_entry(day_key, day_value)
  cross join lateral pg_catalog.jsonb_each(
    case when pg_catalog.jsonb_typeof(day_entry.day_value -> 'tracks') = 'object' then day_entry.day_value -> 'tracks' else '{}'::jsonb end
  ) as t(key, value)
), daily_totals as (
  select user_id,
    sum(least(greatest(correct, 0), least(greatest(answered, 0), 100))::bigint * 2 + case
      when (track = 'qa' and answered >= 4)
        or (track = 'vocabulary' and answered >= 27)
        or (track = 'idioms' and answered >= 15)
        or (track = 'rc' and answered >= 5)
      then 5 else 0 end)::bigint as points
  from daily_tracks group by user_id
)
insert into public.orbit_leaderboard_daily_baseline (user_id, points)
select user_id, points from daily_totals
on conflict (user_id) do nothing;

create or replace function public.get_orbit_leaderboard()
returns table (rank bigint, display_name text, points bigint)
language sql
stable
security definer
set search_path = ''
as $$
  with scoring_epoch as (
    select starts_at from public.orbit_leaderboard_settings where singleton = true
  ), attempt_totals as (
    select a.user_id,
      sum(case a.kind
        when 'mock' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 3 + 20 else 0 end
        when 'practice' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 2 + 5 else 0 end
        else 0::bigint end) as points
    from public.attempts as a
    cross join scoring_epoch as epoch
    where a.created_at >= epoch.starts_at
    group by a.user_id
  ), daily_tracks as (
    select d.user_id, t.key as track,
      case when t.value ->> 'correct' ~ '^[0-9]{1,5}$' then (t.value ->> 'correct')::integer else 0 end as correct,
      case when t.value ->> 'answered' ~ '^[0-9]{1,5}$' then (t.value ->> 'answered')::integer else 0 end as answered
    from public.daily_progress as d
    cross join lateral pg_catalog.jsonb_each(
      case when pg_catalog.jsonb_typeof(d.data -> 'days') = 'object' then d.data -> 'days' else '{}'::jsonb end
    ) as day_entry(day_key, day_value)
    cross join lateral pg_catalog.jsonb_each(
      case when pg_catalog.jsonb_typeof(day_entry.day_value -> 'tracks') = 'object' then day_entry.day_value -> 'tracks' else '{}'::jsonb end
    ) as t(key, value)
  ), daily_totals as (
    select user_id,
      sum(least(greatest(correct, 0), least(greatest(answered, 0), 100))::bigint * 2 + case
        when (track = 'qa' and answered >= 4)
          or (track = 'vocabulary' and answered >= 27)
          or (track = 'idioms' and answered >= 15)
          or (track = 'rc' and answered >= 5)
        then 5 else 0 end)::bigint as points
    from daily_tracks group by user_id
  ), daily_new_points as (
    select current.user_id, greatest(current.points - coalesce(baseline.points, 0), 0)::bigint as points
    from daily_totals as current
    left join public.orbit_leaderboard_daily_baseline as baseline using (user_id)
  ), totals as (
    select user_id, sum(points)::bigint as points
    from (
      select user_id, points from attempt_totals
      union all
      select user_id, points from daily_new_points
    ) as activity_points
    group by user_id
  ), top_ten as (
    select coalesce(nullif(btrim(p.display_name), ''), 'Orbit Scholar') as display_name,
      coalesce(t.points, 0)::bigint as points, p.created_at, p.id
    from public.profiles as p
    left join totals as t on t.user_id = p.id
    order by coalesce(t.points, 0) desc, display_name asc, p.created_at asc, p.id asc
    limit 10
  )
  select row_number() over (order by points desc, display_name asc, created_at asc, id asc) as rank,
    display_name, points
  from top_ten
  order by rank;
$$;

revoke all on function public.get_orbit_leaderboard() from public;
grant execute on function public.get_orbit_leaderboard() to anon, authenticated;
