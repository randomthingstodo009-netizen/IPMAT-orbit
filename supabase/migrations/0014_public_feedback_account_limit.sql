-- Public comments may be indexed, but submission belongs to a signed-in
-- Orbit account. Keep the account id private while exposing only the fields
-- that form the public wall needs.

alter table public.orbit_public_feedback
  add column if not exists user_id uuid references auth.users (id) on delete set null;
create index if not exists orbit_public_feedback_user_idx
  on public.orbit_public_feedback (user_id, created_at desc)
  where user_id is not null;

-- Existing legacy anonymous submissions keep user_id = NULL. Only the public
-- columns are readable from the browser; the account link stays service-role
-- only. RLS still applies to the public read policy.
grant select (id, display_name, message, created_at)
  on public.orbit_public_feedback to anon, authenticated;
drop policy if exists orbit_public_feedback_public_read on public.orbit_public_feedback;
create policy orbit_public_feedback_public_read
  on public.orbit_public_feedback for select
  to anon, authenticated
  using (true);

create or replace function public.orbit_submit_public_feedback(
  p_user_id uuid,
  p_display_name text,
  p_message text,
  p_fingerprint text
)
returns jsonb
language plpgsql
security definer
set search_path = ''
as $$
declare
  already_posted integer;
  saved public.orbit_public_feedback%rowtype;
begin
  if p_user_id is null then
    return jsonb_build_object('error', 'sign_in_required');
  end if;
  if p_display_name is null or char_length(btrim(p_display_name)) < 1
      or char_length(p_display_name) > 50
      or p_message is null or char_length(btrim(p_message)) < 8
      or char_length(p_message) > 600 then
    return jsonb_build_object('error', 'invalid_feedback');
  end if;

  -- Serialize submissions for this account: two simultaneous tabs cannot both
  -- observe one remaining post and race into a third.
  perform pg_catalog.pg_advisory_xact_lock(
    pg_catalog.hashtextextended(p_user_id::text, 20261219));
  select count(*) into already_posted
    from public.orbit_public_feedback
    where user_id = p_user_id;
  if already_posted >= 2 then
    return jsonb_build_object('error', 'limit_reached', 'remaining', 0);
  end if;

  if not public.orbit_feedback_claim_rate_limit(p_fingerprint) then
    return jsonb_build_object('error', 'rate_limited');
  end if;

  insert into public.orbit_public_feedback (user_id, display_name, message)
    values (p_user_id, btrim(p_display_name), btrim(p_message))
    returning * into saved;

  return jsonb_build_object(
    'ok', true,
    'remaining', 1 - already_posted,
    'item', jsonb_build_object(
      'id', saved.id,
      'display_name', saved.display_name,
      'message', saved.message,
      'created_at', saved.created_at
    )
  );
end;
$$;
revoke all on function public.orbit_submit_public_feedback(uuid, text, text, text)
  from public, anon, authenticated;
grant execute on function public.orbit_submit_public_feedback(uuid, text, text, text)
  to service_role;
