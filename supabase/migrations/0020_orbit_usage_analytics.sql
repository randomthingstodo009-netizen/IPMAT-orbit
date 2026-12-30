-- Coarse per-account section-open events for the restricted Orbit admin summary.
-- The browser never receives table privileges; the Edge Function inserts and
-- reads through the service role only after validating the signed-in user.
create table if not exists public.orbit_section_events (
  id          bigint generated always as identity primary key,
  user_id     uuid not null references auth.users (id) on delete cascade,
  section     text not null check (section in (
    'home', 'planner', 'study_paths', 'learn', 'practice', 'mock',
    'leaderboard', 'daily_practice', 'tutor', 'resources', 'feedback'
  )),
  created_at  timestamptz not null default now()
);

create index if not exists orbit_section_events_user_time_idx
  on public.orbit_section_events (user_id, created_at desc);
create index if not exists orbit_section_events_recent_idx
  on public.orbit_section_events (created_at desc);

alter table public.orbit_section_events enable row level security;
alter table public.orbit_section_events force row level security;
revoke all on public.orbit_section_events from anon, authenticated;

-- Aggregate private account records inside the database. The Edge Function
-- calls this only after checking the user's verified email against the
-- server-only admin allowlist. Tutor content and attempt answer payloads are
-- deliberately not returned.
create or replace function public.orbit_admin_usage_summary(p_since timestamptz default now() - interval '30 days')
returns jsonb
language sql
security definer
set search_path = ''
as $$
  with attempt_summary as (
    select user_id,
      count(*)::integer as total,
      count(*) filter (where kind = 'mock')::integer as mock,
      count(*) filter (where kind = 'practice')::integer as practice,
      max(finished_at) as last_at
    from public.attempts group by user_id
  ), daily_summary as (
    select user_id, updated_at from public.daily_progress
  ), section_summary as (
    select user_id, count(*)::integer as total,
      jsonb_object_agg(section, section_count) as sections
    from (
      select user_id, section, count(*)::integer as section_count
      from public.orbit_section_events where created_at >= p_since
      group by user_id, section
    ) section_counts group by user_id
  ), chat_summary as (
    select user_id, count(*)::integer as conversations, max(updated_at) as last_at
    from public.tutor_chats group by user_id
  ), message_summary as (
    select user_id,
      count(*) filter (where role = 'user')::integer as user_messages,
      count(*) filter (where role = 'assistant')::integer as assistant_replies,
      max(created_at) as last_at
    from public.tutor_messages group by user_id
  ), account_rows as (
    select u.id, coalesce(u.email, '') as email,
      coalesce(p.display_name, u.raw_user_meta_data ->> 'full_name', u.raw_user_meta_data ->> 'name', '') as display_name,
      u.created_at, u.last_sign_in_at,
      coalesce(a.total, 0) as attempts_total, coalesce(a.mock, 0) as attempts_mock,
      coalesce(a.practice, 0) as attempts_practice, a.last_at as attempts_last_at,
      d.updated_at as daily_updated_at,
      coalesce(s.total, 0) as section_total, coalesce(s.sections, '{}'::jsonb) as sections,
      coalesce(c.conversations, 0) as tutor_conversations,
      coalesce(m.user_messages, 0) as tutor_user_messages,
      coalesce(m.assistant_replies, 0) as tutor_assistant_replies,
      greatest(c.last_at, m.last_at) as tutor_last_at,
      (coalesce(s.total, 0) > 0
        or a.last_at >= p_since or d.updated_at >= p_since
        or c.last_at >= p_since or m.last_at >= p_since) as active_30d
    from auth.users u
    left join public.profiles p on p.id = u.id
    left join attempt_summary a on a.user_id = u.id
    left join daily_summary d on d.user_id = u.id
    left join section_summary s on s.user_id = u.id
    left join chat_summary c on c.user_id = u.id
    left join message_summary m on m.user_id = u.id
  )
  select jsonb_build_object(
    'generatedAt', now(),
    'windowDays', 30,
    'totals', jsonb_build_object(
      'accounts', (select count(*) from auth.users),
      'activeAccounts30d', (select count(*) from account_rows where active_30d)
    ),
    'accounts', coalesce((
      select jsonb_agg(jsonb_build_object(
        'id', id, 'email', email, 'displayName', display_name,
        'createdAt', created_at, 'lastSignInAt', last_sign_in_at,
        'attempts', jsonb_build_object('total', attempts_total, 'mock', attempts_mock,
          'practice', attempts_practice, 'lastAt', attempts_last_at),
        'dailyProgressUpdatedAt', daily_updated_at,
        'sectionOpens30d', section_total, 'sectionActivity30d', sections,
        'tutor', jsonb_build_object('conversations', tutor_conversations,
          'userMessages', tutor_user_messages, 'assistantReplies', tutor_assistant_replies,
          'lastActivityAt', tutor_last_at)
      ) order by coalesce(last_sign_in_at, created_at) desc) from account_rows
    ), '[]'::jsonb)
  );
$$;

revoke all on function public.orbit_admin_usage_summary(timestamptz) from public, anon, authenticated;
grant execute on function public.orbit_admin_usage_summary(timestamptz) to service_role;

-- Atomically debounce repeated section opens, including requests from multiple
-- tabs arriving at the same time. Returns true only when a row was inserted.
create or replace function public.orbit_record_section_open(p_user_id uuid, p_section text)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
begin
  if p_section is null or p_section not in (
    'home', 'planner', 'study_paths', 'learn', 'practice', 'mock',
    'leaderboard', 'daily_practice', 'tutor', 'resources', 'feedback'
  ) then
    raise exception 'invalid section';
  end if;
  perform pg_advisory_xact_lock(hashtextextended(p_user_id::text || ':' || p_section, 0));
  if exists (
    select 1 from public.orbit_section_events
    where user_id = p_user_id and section = p_section
      and created_at > now() - interval '10 minutes'
  ) then
    return false;
  end if;
  insert into public.orbit_section_events (user_id, section) values (p_user_id, p_section);
  return true;
end;
$$;
revoke all on function public.orbit_record_section_open(uuid, text) from public, anon, authenticated;
grant execute on function public.orbit_record_section_open(uuid, text) to service_role;
