-- Additive OneDrive content catalog and private synchronization state.
-- Existing B2 catalog, student accounts, attempts, and private-file storage are
-- intentionally unchanged. Only the Edge Function service role may access
-- Graph tokens, delta cursors, upload sessions, or webhook state.

create table if not exists public.orbit_onedrive_items (
  public_id uuid primary key default gen_random_uuid(),
  drive_item_id text not null unique,
  parent_drive_item_id text,
  name text not null,
  relative_path text not null,
  category text not null default '',
  mime_type text not null default 'application/octet-stream',
  size_bytes bigint not null default 0 check (size_bytes >= 0),
  etag text,
  is_folder boolean not null default false,
  is_published boolean not null default true,
  is_deleted boolean not null default false,
  modified_at timestamptz,
  synced_at timestamptz not null default now()
);

create index if not exists orbit_onedrive_items_public_idx
  on public.orbit_onedrive_items (category, name)
  where is_published and not is_deleted and not is_folder;
create index if not exists orbit_onedrive_items_path_idx
  on public.orbit_onedrive_items (relative_path);

alter table public.orbit_onedrive_items enable row level security;
alter table public.orbit_onedrive_items force row level security;
revoke all on public.orbit_onedrive_items from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_onedrive_items to service_role;

-- No Graph token, delta link, callback state, subscription secret, or upload
-- session URL is ever readable by a browser role.
create table if not exists public.orbit_onedrive_private_state (
  state_key text primary key check (char_length(state_key) between 1 and 80),
  state_value jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.orbit_onedrive_private_state enable row level security;
alter table public.orbit_onedrive_private_state force row level security;
revoke all on public.orbit_onedrive_private_state from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_onedrive_private_state to service_role;

create table if not exists public.orbit_onedrive_oauth_states (
  state_hash text primary key check (state_hash ~ '^[a-f0-9]{64}$'),
  code_verifier text not null,
  initiated_by uuid not null references auth.users(id) on delete cascade,
  expires_at timestamptz not null,
  created_at timestamptz not null default now()
);
alter table public.orbit_onedrive_oauth_states enable row level security;
alter table public.orbit_onedrive_oauth_states force row level security;
revoke all on public.orbit_onedrive_oauth_states from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_onedrive_oauth_states to service_role;

create table if not exists public.orbit_onedrive_upload_sessions (
  session_id uuid primary key default gen_random_uuid(),
  initiated_by uuid not null references auth.users(id) on delete cascade,
  upload_url_ciphertext text not null,
  upload_url_iv text not null,
  file_name text not null,
  relative_folder text not null default '',
  mime_type text not null,
  total_bytes bigint not null check (total_bytes > 0),
  uploaded_bytes bigint not null default 0 check (uploaded_bytes >= 0),
  expires_at timestamptz not null,
  completed_at timestamptz,
  created_at timestamptz not null default now()
);
alter table public.orbit_onedrive_upload_sessions enable row level security;
alter table public.orbit_onedrive_upload_sessions force row level security;
revoke all on public.orbit_onedrive_upload_sessions from public, anon, authenticated;
grant select, insert, update, delete on public.orbit_onedrive_upload_sessions to service_role;

comment on table public.orbit_onedrive_items is
  'Sanitized OneDrive catalog. Public visibility is controlled only by is_published; Graph URLs and credentials are never stored here.';
comment on table public.orbit_onedrive_private_state is
  'Service-role-only Graph refresh token, delta cursor, and webhook subscription state. Token values are encrypted by the Edge Function before storage.';
comment on table public.orbit_onedrive_upload_sessions is
  'Service-role-only resumable Graph upload sessions; upload URLs are encrypted at rest and never returned to the browser.';
