-- Licensed, one-photo-per-headword catalog for the Daily VARC vocabulary track.
-- Each photo is served through the same private-B2, hash-verified site-content
-- gate as the rest of the public learning catalog.
alter table public.orbit_site_catalog
  drop constraint if exists orbit_site_catalog_kind_check;
alter table public.orbit_site_catalog
  add constraint orbit_site_catalog_kind_check
  check (kind in ('resource', 'mock', 'lesson', 'daily', 'daily-image'));

alter table public.orbit_site_catalog
  add constraint orbit_site_catalog_daily_image_check
  check (kind <> 'daily-image' or (
    asset ~ '^site-assets/sha256-[a-f0-9]{64}[.](png|jpg|jpeg)$'
    and metadata is not null
    and jsonb_typeof(metadata) = 'object'
    and metadata ?& array['term_key','term','meaning','alt','source_page','source_id','creator','license','license_url']
    and metadata->>'term_key' ~ '^[a-z0-9]+(-[a-z0-9]+)*$'
    and char_length(metadata->>'term') between 1 and 160
    and char_length(metadata->>'meaning') between 1 and 1200
    and char_length(metadata->>'alt') between 1 and 500
    and metadata->>'source_page' like 'https://%'
    and char_length(metadata->>'source_id') between 1 and 500
    and char_length(metadata->>'creator') between 1 and 300
    and char_length(metadata->>'license') between 1 and 100
    and metadata->>'license_url' like 'https://%'
    and octet_length(metadata::text) <= 8192
  ));

create unique index if not exists orbit_site_catalog_daily_image_term_unique
  on public.orbit_site_catalog ((metadata->>'term_key'))
  where kind = 'daily-image';
create unique index if not exists orbit_site_catalog_daily_image_source_unique
  on public.orbit_site_catalog ((metadata->>'source_id'))
  where kind = 'daily-image';

create table if not exists public.orbit_daily_varc_image_jobs (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  total integer not null check (total between 1 and 1000),
  completed integer not null default 0 check (completed between 0 and total),
  failed integer not null default 0 check (failed between 0 and total),
  status text not null default 'queued' check (status in ('queued', 'running', 'complete', 'partial', 'failed')),
  last_error text check (last_error is null or char_length(last_error) <= 500)
);
alter table public.orbit_daily_varc_image_jobs enable row level security;
revoke all on public.orbit_daily_varc_image_jobs from public, anon, authenticated;
grant select, insert, update on public.orbit_daily_varc_image_jobs to service_role;
