-- Explicit public publication only. Existing resources and mocks retain their kind.
alter table public.orbit_site_catalog drop constraint if exists orbit_site_catalog_kind_check;
alter table public.orbit_site_catalog add constraint orbit_site_catalog_kind_check
  check (kind in ('resource', 'mock', 'lesson', 'daily'));
alter table public.orbit_site_catalog add constraint orbit_site_catalog_learning_check
  check (kind not in ('lesson', 'daily') or
    (asset like '%.json' and metadata is not null and jsonb_typeof(metadata) = 'object'
      and octet_length(metadata::text) <= 65536));
create unique index orbit_site_catalog_lesson_id_unique
  on public.orbit_site_catalog ((metadata->>'id')) where kind = 'lesson';

-- The shared Daily progress record is keyed by a day number, not an asset ID.
-- Reserve a number permanently on first publication; unlisting the catalog row
-- disables fetching, but must never allow a different asset to reuse that day.
create table public.orbit_daily_registry (
  day integer primary key check (day between 61 and 10000),
  asset text not null unique check (asset ~ '^site-assets/sha256-[a-f0-9]{64}\.json$')
);
alter table public.orbit_daily_registry enable row level security;
revoke all on public.orbit_daily_registry from public, anon, authenticated, service_role;
grant select on public.orbit_daily_registry to anon, authenticated, service_role;
create policy orbit_daily_registry_read on public.orbit_daily_registry for select to anon, authenticated using (true);

create or replace function public.orbit_reserve_daily_catalog_day()
returns trigger language plpgsql security definer set search_path = '' as $$
declare n integer; existing text; last_day integer;
begin
  if tg_op = 'UPDATE' and old.kind = 'daily' and
     (new.kind <> old.kind or new.asset <> old.asset or new.metadata <> old.metadata) then
    raise exception 'Published Daily day and content are immutable';
  end if;
  if new.kind <> 'daily' then return new; end if;
  if jsonb_typeof(new.metadata->'day') <> 'number' or
     coalesce(new.metadata->>'day', '') !~ '^[0-9]{1,5}$' then
    raise exception 'Invalid Daily day';
  end if;
  n := (new.metadata->>'day')::integer;
  if n < 61 or n > 10000 or new.metadata <> jsonb_build_object('day', n) then
    raise exception 'Invalid Daily metadata';
  end if;
  perform pg_catalog.pg_advisory_xact_lock(712939042);
  select asset into existing from public.orbit_daily_registry where day = n;
  if existing is not null then
    if existing <> new.asset then raise exception 'Daily day already reserved'; end if;
  else
    select coalesce(max(day), 60) into last_day from public.orbit_daily_registry;
    if n <> last_day + 1 then raise exception 'Daily days must be published in order'; end if;
    insert into public.orbit_daily_registry(day, asset) values (n, new.asset);
  end if;
  return new;
end;
$$;
revoke all on function public.orbit_reserve_daily_catalog_day() from public, anon, authenticated;
create trigger orbit_reserve_daily_catalog_day
  before insert or update on public.orbit_site_catalog
  for each row execute function public.orbit_reserve_daily_catalog_day();
