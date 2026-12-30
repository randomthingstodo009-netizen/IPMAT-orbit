-- Throttle public-triggered Graph delta syncs. This allows OneDrive changes to
-- become visible on site visits/polls without exposing a scheduler credential.
-- Only the Edge Function service role can claim the short lease.
create or replace function public.orbit_onedrive_claim_public_sync()
returns boolean
language plpgsql
security definer
set search_path = pg_catalog, public
as $$
declare
  claimed boolean;
begin
  insert into public.orbit_onedrive_private_state (state_key, state_value, updated_at)
  values (
    'public_sync_lease',
    jsonb_build_object('lease_until', (clock_timestamp() + interval '30 seconds')::text),
    clock_timestamp()
  )
  on conflict (state_key) do update
    set state_value = excluded.state_value,
        updated_at = excluded.updated_at
    where coalesce(
      (public.orbit_onedrive_private_state.state_value ->> 'lease_until')::timestamptz,
      'epoch'::timestamptz
    ) <= clock_timestamp()
  returning true into claimed;

  return coalesce(claimed, false);
end;
$$;

revoke all on function public.orbit_onedrive_claim_public_sync() from public, anon, authenticated;
grant execute on function public.orbit_onedrive_claim_public_sync() to service_role;
comment on function public.orbit_onedrive_claim_public_sync() is
  'Atomically grants the OneDrive Edge Function a 30-second public sync lease to coalesce catalog-triggered Graph delta polling.';
