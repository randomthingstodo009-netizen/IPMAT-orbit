-- Dedicated site-content credentials live in Vault, separate from student
-- files. Only the service role may read them. Provisioning is a one-time action;
-- never overwrite an existing key without an explicit rotation procedure.
create or replace function public.orbit_site_content_credentials()
returns jsonb language sql security definer set search_path = '' as $$
  select case when count(*) = 3 then jsonb_object_agg(name, decrypted_secret) end
  from vault.decrypted_secrets
  where name in ('orbit_site_b2_bucket_id', 'orbit_site_b2_key_id', 'orbit_site_b2_application_key');
$$;
revoke all on function public.orbit_site_content_credentials() from public, anon, authenticated;
grant execute on function public.orbit_site_content_credentials() to service_role;

create or replace function public.orbit_provision_site_content_credentials(p_bucket_id text, p_key_id text, p_key text)
returns boolean language plpgsql security definer set search_path = '' as $$
begin
  if coalesce(p_bucket_id, '') = '' or coalesce(p_key_id, '') = '' or coalesce(p_key, '') = '' then
    raise exception 'Missing site-content credentials';
  end if;
  perform pg_catalog.pg_advisory_xact_lock(714229671);
  if exists (select 1 from vault.secrets where name in
    ('orbit_site_b2_bucket_id', 'orbit_site_b2_key_id', 'orbit_site_b2_application_key')) then
    raise exception 'Site-content credentials already exist';
  end if;
  perform vault.create_secret(p_bucket_id, 'orbit_site_b2_bucket_id');
  perform vault.create_secret(p_key_id, 'orbit_site_b2_key_id');
  perform vault.create_secret(p_key, 'orbit_site_b2_application_key');
  return true;
end;
$$;
revoke all on function public.orbit_provision_site_content_credentials(text, text, text) from public, anon, authenticated;
grant execute on function public.orbit_provision_site_content_credentials(text, text, text) to service_role;
