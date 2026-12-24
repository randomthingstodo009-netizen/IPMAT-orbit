-- Recover only the pre-season UTC day of Dec 23, 2026, from existing records.
-- No student profile, attempt, or daily-progress rows are rewritten.
create or replace function public.get_orbit_leaderboard()
returns table (rank bigint, display_name text, points bigint)
language sql
stable
security definer
set search_path = ''
as $$
  with season as (
    select starts_at,
      case when statement_timestamp() < starts_at then starts_at
        else starts_at + floor(extract(epoch from (statement_timestamp() - starts_at)) / 1296000)::integer * interval '15 days'
      end as round_start,
      case when statement_timestamp() < starts_at then 0
        else floor(extract(epoch from (statement_timestamp() - starts_at)) / 1296000)::integer
      end as round_number
    from public.orbit_leaderboard_settings where singleton = true
  ), attempt_totals as (
    select a.user_id,
      sum(case a.kind
        when 'mock' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 3 + 20 else 0 end
        when 'practice' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 2 + 5 else 0 end
        else 0::bigint end) as points
    from public.attempts as a cross join season as s
    where a.created_at >= s.round_start and a.created_at < s.round_start + interval '15 days'
    group by a.user_id
  ), daily_tracks as (
    select d.user_id, t.key as track, day_entry.day_key as activity_day,
      case when t.value ->> 'correct' ~ '^[0-9]{1,5}$' then (t.value ->> 'correct')::integer else 0 end as correct,
      case when t.value ->> 'answered' ~ '^[0-9]{1,5}$' then (t.value ->> 'answered')::integer else 0 end as answered
    from public.daily_progress as d
    cross join lateral pg_catalog.jsonb_each(
      case when pg_catalog.jsonb_typeof(d.data -> 'days') = 'object' then d.data -> 'days' else '{}'::jsonb end
    ) as day_entry(day_key, day_value)
    cross join lateral pg_catalog.jsonb_each(
      case when pg_catalog.jsonb_typeof(day_entry.day_value -> 'tracks') = 'object' then day_entry.day_value -> 'tracks' else '{}'::jsonb end
    ) as t(key, value)
  ), daily_track_points as (
    select user_id, activity_day,
      least(greatest(correct, 0), least(greatest(answered, 0), 100))::bigint * 2 + case
        when (track = 'qa' and answered >= 4) or (track = 'vocabulary' and answered >= 27)
          or (track = 'idioms' and answered >= 15) or (track = 'rc' and answered >= 5)
        then 5 else 0 end as points
    from daily_tracks
  ), daily_totals as (
    select p.user_id, sum(p.points)::bigint as points
    from daily_track_points as p cross join season as s
    where s.round_number = 0
      or (p.activity_day ~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$'
        and p.activity_day >= to_char(s.round_start::date, 'YYYY-MM-DD')
        and p.activity_day <= to_char(statement_timestamp()::date, 'YYYY-MM-DD'))
    group by p.user_id
  ), daily_season_points as (
    select current.user_id,
      case when s.round_number = 0
        then greatest(current.points - coalesce(baseline.points, 0), 0)::bigint
        else current.points
      end as points
    from daily_totals as current
    cross join season as s
    left join public.orbit_leaderboard_daily_baseline as baseline using (user_id)
  ), recovered_attempt_points as (
    -- Restore the complete UTC day immediately before the season started.
    -- This is a read-only credit from retained attempts; attempt rows are untouched.
    select a.user_id,
      sum(case a.kind
        when 'mock' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 3 + 20 else 0 end
        when 'practice' then case when a.total > 0 then least(greatest(a.correct, 0), least(greatest(a.total, 0), 100))::bigint * 2 + 5 else 0 end
        else 0::bigint end)::bigint as points
    from public.attempts as a
    where a.created_at >= timestamptz '2026-12-23 00:00:00+00'
      and a.created_at < timestamptz '2026-12-24 00:00:00+00'
    group by a.user_id
  ), recovered_daily_points as (
    select p.user_id, sum(p.points)::bigint as points
    from daily_track_points as p
    where p.activity_day = '2026-12-23'
    group by p.user_id
  ), totals as (
    select user_id, sum(points)::bigint as points
    from (
      select user_id, points from attempt_totals
      union all
      select user_id, points from daily_season_points
      union all
      select user_id, points from recovered_attempt_points
      union all
      select user_id, points from recovered_daily_points
    ) as activity_points
    group by user_id
  ), top_ten as (
    select case
        when public.orbit_display_name_is_appropriate(p.display_name)
          then coalesce(nullif(btrim(p.display_name), ''), 'Orbit Scholar')
        else 'Orbit Scholar'
      end as display_name,
      coalesce(t.points, 0)::bigint as points, p.created_at, p.id
    from public.profiles as p left join totals as t on t.user_id = p.id
    order by coalesce(t.points, 0) desc, display_name asc, p.created_at asc, p.id asc
    limit 10
  )
  select row_number() over (order by points desc, display_name asc, created_at asc, id asc) as rank,
    display_name, points
  from top_ten order by rank;
$$;
revoke all on function public.get_orbit_leaderboard() from public;
grant execute on function public.get_orbit_leaderboard() to anon, authenticated;
