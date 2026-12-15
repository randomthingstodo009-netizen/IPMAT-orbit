-- Private B2 quota reservations and durable deletion outbox. The tables and RPCs
-- are intentionally inaccessible to browser roles; only the Edge Function's
-- service role may use them. A single advisory lock serializes reservations,
-- releases, and deletion of each account.
create table if not exists public.orbit_private_file_reservations (
  user_id uuid not null,
  file_key text primary key,
  size_bytes integer not null check (size_bytes between 1 and 3145728),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  state text not null default 'pending' check (state in ('pending', 'stored', 'deleting'))
);
create index if not exists orbit_private_file_reservations_user_idx
  on public.orbit_private_file_reservations(user_id);
create table if not exists public.orbit_private_file_deletions (
  user_id uuid primary key,
  deleted_at timestamptz not null default now()
);
alter table public.orbit_private_file_reservations enable row level security;
alter table public.orbit_private_file_deletions enable row level security;
revoke all on public.orbit_private_file_reservations, public.orbit_private_file_deletions from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_private_file_reservations, public.orbit_private_file_deletions to service_role;

create or replace function public.orbit_reserve_private_file(p_user uuid, p_key text, p_size integer)
returns boolean language plpgsql security definer set search_path = '' as $$
declare n bigint; used bigint;
begin
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_user::text, 0));
  if not exists (select 1 from auth.users where id = p_user)
     or exists (select 1 from public.orbit_private_file_deletions where user_id = p_user)
     or p_size < 1 or p_size > 3145728
     or left(p_key, 37) <> p_user::text || '/' then return false; end if;
  select count(*), coalesce(sum(size_bytes), 0) into n, used
    from public.orbit_private_file_reservations where user_id = p_user;
  if n >= 25 or used + p_size > 31457280 then return false; end if;
  insert into public.orbit_private_file_reservations(user_id, file_key, size_bytes)
    values (p_user, p_key, p_size);
  return true;
end $$;
create or replace function public.orbit_release_private_file(p_user uuid, p_key text)
returns void language plpgsql security definer set search_path = '' as $$
begin
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_user::text, 0));
  delete from public.orbit_private_file_reservations where user_id = p_user and file_key = p_key;
end $$;
create or replace function public.orbit_queue_private_file_deletion()
returns trigger language plpgsql security definer set search_path = '' as $$
begin
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(old.id::text, 0));
  insert into public.orbit_private_file_deletions(user_id, deleted_at)
    values (old.id, now()) on conflict (user_id) do update set deleted_at = excluded.deleted_at;
  return old;
end $$;
drop trigger if exists orbit_queue_private_file_deletion on auth.users;
create trigger orbit_queue_private_file_deletion before delete on auth.users
  for each row execute function public.orbit_queue_private_file_deletion();
revoke all on function public.orbit_reserve_private_file(uuid,text,integer) from public, anon, authenticated;
revoke all on function public.orbit_release_private_file(uuid,text) from public, anon, authenticated;
revoke all on function public.orbit_queue_private_file_deletion() from public, anon, authenticated;
grant execute on function public.orbit_reserve_private_file(uuid,text,integer) to service_role;
grant execute on function public.orbit_release_private_file(uuid,text) to service_role;

create or replace function public.orbit_finish_private_file_deletion(p_user uuid)
returns void language plpgsql security definer set search_path = '' as $$
begin
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_user::text, 0));
  if exists (select 1 from auth.users where id = p_user) then
    raise exception 'account still exists';
  end if;
  delete from public.orbit_private_file_reservations where user_id = p_user;
  delete from public.orbit_private_file_deletions where user_id = p_user;
end $$;
revoke all on function public.orbit_finish_private_file_deletion(uuid) from public, anon, authenticated;
grant execute on function public.orbit_finish_private_file_deletion(uuid) to service_role;

-- Mark progress and reconcile only if the worker's snapshot is still current.
create or replace function public.orbit_set_private_file_state(p_user uuid, p_key text, p_state text)
returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if p_state not in ('stored', 'deleting') then return false; end if;
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_user::text, 0));
  update public.orbit_private_file_reservations set state = p_state, updated_at = now()
    where user_id = p_user and file_key = p_key;
  return found;
end $$;
create or replace function public.orbit_reconcile_private_file(p_user uuid, p_key text, p_updated timestamptz, p_exists boolean)
returns void language plpgsql security definer set search_path = '' as $$
begin
  perform pg_catalog.pg_advisory_xact_lock(pg_catalog.hashtextextended(p_user::text, 0));
  if p_exists then
    update public.orbit_private_file_reservations set state = 'stored', updated_at = now()
      where user_id = p_user and file_key = p_key and updated_at = p_updated and state in ('pending', 'deleting');
  else
    delete from public.orbit_private_file_reservations
      where user_id = p_user and file_key = p_key and updated_at = p_updated and state in ('pending', 'deleting');
  end if;
end $$;
revoke all on function public.orbit_set_private_file_state(uuid,text,text) from public, anon, authenticated;
revoke all on function public.orbit_reconcile_private_file(uuid,text,timestamptz,boolean) from public, anon, authenticated;
grant execute on function public.orbit_set_private_file_state(uuid,text,text) to service_role;
grant execute on function public.orbit_reconcile_private_file(uuid,text,timestamptz,boolean) to service_role;
