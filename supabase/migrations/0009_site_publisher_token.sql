-- Dedicated publishing token: never reuses the student-file scheduler token.
do $$
begin
  if not exists (select 1 from vault.secrets where name = 'orbit_site_publisher_token') then
    perform vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'orbit_site_publisher_token');
  end if;
end $$;
create or replace function public.orbit_verify_site_publisher(p_token text)
returns boolean language sql security definer set search_path = '' as $$
  select p_token ~ '^[0-9a-f]{64}$' and exists (
    select 1 from vault.decrypted_secrets
    where name = 'orbit_site_publisher_token' and decrypted_secret = p_token
  );
$$;
revoke all on function public.orbit_verify_site_publisher(text) from public, anon, authenticated;
grant execute on function public.orbit_verify_site_publisher(text) to service_role;
