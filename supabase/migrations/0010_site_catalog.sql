-- Public catalog contains only explicitly published content-addressed names.
create table if not exists public.orbit_site_catalog (
  asset text primary key check (asset ~ '^site-assets/sha256-[a-f0-9]{64}\.(json|pdf|png|jpg|jpeg)$'),
  title text not null check (char_length(title) between 1 and 120),
  description text not null default '' check (char_length(description) <= 400),
  published_at timestamptz not null default now()
);
alter table public.orbit_site_catalog enable row level security;
revoke all on public.orbit_site_catalog from public, anon, authenticated;
grant select on public.orbit_site_catalog to anon, authenticated;
grant select, insert, update, delete on public.orbit_site_catalog to service_role;
create policy orbit_site_catalog_read on public.orbit_site_catalog for select to anon, authenticated using (true);

-- Limit uncached B2 fetches globally; cached assets do not call this function.
-- The limit is a cost safety net, not complete DDoS protection.
create table if not exists public.orbit_site_content_budget (
  id boolean primary key default true check (id),
  window_started timestamptz not null default now(),
  requests integer not null default 0
);
alter table public.orbit_site_content_budget enable row level security;
revoke all on public.orbit_site_content_budget from public, anon, authenticated;
create or replace function public.orbit_site_content_permit(p_asset text)
returns boolean language plpgsql security definer set search_path = '' as $$
declare allowed integer;
begin
  if not exists (select 1 from public.orbit_site_catalog where asset = p_asset) then return false; end if;
  insert into public.orbit_site_content_budget as b(id, window_started, requests)
    values (true, clock_timestamp(), 1)
  on conflict(id) do update set
    requests = case when b.window_started < clock_timestamp() - interval '1 minute' then 1 else b.requests + 1 end,
    window_started = case when b.window_started < clock_timestamp() - interval '1 minute' then clock_timestamp() else b.window_started end
  returning requests into allowed;
  return allowed <= 120;
end;
$$;
revoke all on function public.orbit_site_content_permit(text) from public, anon, authenticated;
grant execute on function public.orbit_site_content_permit(text) to service_role;
