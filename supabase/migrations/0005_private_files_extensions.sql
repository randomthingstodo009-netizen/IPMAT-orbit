-- Required for the private-files maintenance schedule. The schedule itself
-- is installed separately after its service-role credential is placed in Vault.
create extension if not exists pg_cron;
create extension if not exists pg_net;
