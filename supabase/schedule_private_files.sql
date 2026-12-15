-- Run after migrations 0004-0006 and deploying private-files-maintenance.
-- Only database administrators may read Vault or manage cron/net jobs.
do $$
begin
  if not exists (select 1 from vault.secrets where name = 'orbit_private_files_scheduler_token') then
    raise exception 'Apply the scheduler secret migration first';
  end if;
end $$;
select cron.schedule(
  'orbit-private-files-maintenance', '*/15 * * * *',
  $job$
    select net.http_post(
      url := 'https://pwqqmgysmvvjnycnjjel.supabase.co/functions/v1/private-files-maintenance',
      headers := jsonb_build_object(
        'Content-Type', 'application/json',
        'x-orbit-scheduler-token', (select decrypted_secret from vault.decrypted_secrets where name = 'orbit_private_files_scheduler_token' limit 1)
      ),
      body := '{}'::jsonb,
      timeout_milliseconds := 120000
    );
  $job$
);
