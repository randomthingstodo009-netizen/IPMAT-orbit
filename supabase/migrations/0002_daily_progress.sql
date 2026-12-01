-- ============================================================================
-- Orbit — Daily VARC progress
--
-- Mocks and practice sets are one row per finished attempt (0001). Daily VARC
-- is a different shape: it is the day the student is on plus what they scored
-- in each of the three tracks. It is small, always read and written whole, so
-- one row of jsonb per student is the honest model rather than a row per event.
--
-- Security matches 0001: RLS enabled and forced, every policy scoped to the
-- signed-in user, and the anon role granted nothing.
-- ============================================================================

create table if not exists public.daily_progress (
  user_id     uuid primary key references auth.users (id) on delete cascade,
  data        jsonb not null default '{}'::jsonb,
  updated_at  timestamptz not null default now(),
  created_at  timestamptz not null default now()
);

alter table public.daily_progress enable row level security;
alter table public.daily_progress force row level security;

drop policy if exists "daily: read own"   on public.daily_progress;
drop policy if exists "daily: insert own" on public.daily_progress;
drop policy if exists "daily: update own" on public.daily_progress;
drop policy if exists "daily: delete own" on public.daily_progress;

create policy "daily: read own"
  on public.daily_progress for select
  to authenticated
  using (auth.uid() = user_id);

create policy "daily: insert own"
  on public.daily_progress for insert
  to authenticated
  with check (auth.uid() = user_id);

create policy "daily: update own"
  on public.daily_progress for update
  to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);

create policy "daily: delete own"
  on public.daily_progress for delete
  to authenticated
  using (auth.uid() = user_id);

revoke all on public.daily_progress from anon;
grant select, insert, update, delete on public.daily_progress to authenticated;
