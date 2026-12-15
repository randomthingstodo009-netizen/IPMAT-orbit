-- Metadata is public; answers remain in the associated public B2 JSON object.
-- Writers remain service-role only. Existing resources keep their old kind.
alter table public.orbit_site_catalog add column if not exists kind text not null default 'resource';
alter table public.orbit_site_catalog add column if not exists metadata jsonb;
alter table public.orbit_site_catalog add constraint orbit_site_catalog_kind_check
  check (kind in ('resource', 'mock'));
alter table public.orbit_site_catalog add constraint orbit_site_catalog_mock_check
  check (kind <> 'mock' or (asset like '%.json' and metadata is not null and jsonb_typeof(metadata) = 'object' and octet_length(metadata::text) <= 65536));

-- A published mock's ID identifies one immutable version.
create unique index if not exists orbit_site_catalog_mock_id_unique
  on public.orbit_site_catalog ((metadata->>'id')) where kind = 'mock';
