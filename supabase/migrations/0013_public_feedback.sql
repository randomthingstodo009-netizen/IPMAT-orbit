-- Public feedback wall: feedback is published immediately after submission.
-- The public browser can neither insert nor read the table directly; the
-- public-feedback Edge Function is the only public interface. It uses the
-- service role for the table and a separate, private hashed-IP rate limit.

create table if not exists public.orbit_public_feedback (
  id uuid primary key default gen_random_uuid(),
  display_name text not null check (char_length(display_name) between 1 and 50),
  message text not null check (char_length(message) between 8 and 600),
  created_at timestamptz not null default now()
);
create index if not exists orbit_public_feedback_created_idx
  on public.orbit_public_feedback (created_at desc);
alter table public.orbit_public_feedback enable row level security;
alter table public.orbit_public_feedback force row level security;
revoke all on public.orbit_public_feedback from public, anon, authenticated;
grant select, insert on public.orbit_public_feedback to service_role;

create table if not exists public.orbit_feedback_rate_limits (
  fingerprint_hash text primary key check (fingerprint_hash ~ '^[a-f0-9]{64}$'),
  last_submitted_at timestamptz not null
);
alter table public.orbit_feedback_rate_limits enable row level security;
alter table public.orbit_feedback_rate_limits force row level security;
revoke all on public.orbit_feedback_rate_limits from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_feedback_rate_limits to service_role;

create or replace function public.orbit_feedback_claim_rate_limit(p_fingerprint text)
returns boolean
language plpgsql
security definer
set search_path = ''
as $$
declare
  previous timestamptz;
  now_at timestamptz := pg_catalog.clock_timestamp();
begin
  if p_fingerprint is null or p_fingerprint !~ '^[a-f0-9]{64}$' then
    return false;
  end if;

  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_fingerprint, 781239));
  delete from public.orbit_feedback_rate_limits
    where last_submitted_at < now_at - interval '30 days';

  select last_submitted_at into previous
    from public.orbit_feedback_rate_limits
    where fingerprint_hash = p_fingerprint
    for update;
  if found and previous > now_at - interval '90 seconds' then
    return false;
  end if;

  insert into public.orbit_feedback_rate_limits (fingerprint_hash, last_submitted_at)
    values (p_fingerprint, now_at)
    on conflict (fingerprint_hash) do update set last_submitted_at = excluded.last_submitted_at;
  return true;
end;
$$;
revoke all on function public.orbit_feedback_claim_rate_limit(text) from public, anon, authenticated;
grant execute on function public.orbit_feedback_claim_rate_limit(text) to service_role;
