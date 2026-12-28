-- A properly licensed, semantically relevant photo may illustrate more than one
-- vocabulary term. Catalog pointers remain unique by asset and by term, while
-- each pointer records its own meaning and attribution. A term suffix keeps the
-- B2 path unique without changing the content hash checked by site-content.
alter table public.orbit_site_catalog
  drop constraint if exists orbit_site_catalog_asset_check;
alter table public.orbit_site_catalog
  add constraint orbit_site_catalog_asset_check
  check (asset ~ '^site-assets/sha256-[a-f0-9]{64}(-[a-z0-9]+(-[a-z0-9]+)*)?[.](json|pdf|png|jpg|jpeg)$');

alter table public.orbit_site_catalog
  drop constraint if exists orbit_site_catalog_daily_image_check;
alter table public.orbit_site_catalog
  add constraint orbit_site_catalog_daily_image_check
  check (kind <> 'daily-image' or (
    asset ~ '^site-assets/sha256-[a-f0-9]{64}(-[a-z0-9]+(-[a-z0-9]+)*)?[.](png|jpg|jpeg)$'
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

-- Reuse is permissible when the same source photograph genuinely fits multiple
-- terms; each term still has its own catalog pointer and attribution metadata.
drop index if exists public.orbit_site_catalog_daily_image_source_unique;
