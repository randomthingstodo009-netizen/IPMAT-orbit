-- Create the scheduler credential entirely inside Vault. It is never sent to
-- a client, checked into Git, or read out by deployment tooling. Only the Edge
-- worker's service role may call the verifier.
do $$
begin
  if not exists (select 1 from vault.secrets where name = 'orbit_private_files_scheduler_token') then
    perform vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'orbit_private_files_scheduler_token');
  end if;
end $$;
create or replace function public.orbit_verify_private_files_scheduler(p_token text)
returns boolean language sql security definer set search_path = '' as $$
  select p_token ~ '^[0-9a-f]{64}$' and exists (
    select 1 from vault.decrypted_secrets
    where name = 'orbit_private_files_scheduler_token' and decrypted_secret = p_token
  );
$$;
revoke all on function public.orbit_verify_private_files_scheduler(text) from public, anon, authenticated;
grant execute on function public.orbit_verify_private_files_scheduler(text) to service_role;
