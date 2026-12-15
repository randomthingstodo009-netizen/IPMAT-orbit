-- Remove the one-time provisioning helper after credentials are stored in Vault.
drop function if exists public.orbit_provision_site_content_credentials(text, text, text);
