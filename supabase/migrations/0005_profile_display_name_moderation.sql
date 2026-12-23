-- Let students edit their public name while enforcing basic anti-abuse rules
-- at the database boundary as well as in the browser.
create or replace function public.orbit_display_name_is_appropriate(candidate text)
returns boolean
language plpgsql
immutable
security definer
set search_path = ''
as $$
declare
  clean_name text;
  folded_name text;
  blocked_word text;
  spaced_pattern text;
  i integer;
begin
  if candidate is null then return true; end if;
  clean_name := pg_catalog.btrim(pg_catalog.regexp_replace(candidate, '[[:space:]]+', ' ', 'g'));
  if pg_catalog.char_length(clean_name) < 2 or pg_catalog.char_length(clean_name) > 32 then return false; end if;
  if clean_name !~ '^[[:alnum:]][[:alnum:][:space:].''’_-]{1,31}$' then return false; end if;

  folded_name := pg_catalog.lower(clean_name);
  foreach blocked_word in array array[
    'asshole', 'bastard', 'bitch', 'bullshit', 'cocksucker', 'cunt', 'dickhead',
    'faggot', 'fuck', 'fucking', 'motherfucker', 'nigga', 'nigger', 'piss',
    'pussy', 'shit', 'slut', 'stfu', 'whore', 'wanker'
  ] loop
    spaced_pattern := '';
    for i in 1..pg_catalog.char_length(blocked_word) loop
      if i > 1 then spaced_pattern := spaced_pattern || '[[:space:]._-]*'; end if;
      spaced_pattern := spaced_pattern || pg_catalog.substr(blocked_word, i, 1);
    end loop;
    if folded_name ~ ('(^|[^[:alnum:]])' || spaced_pattern || '($|[^[:alnum:]])') then
      return false;
    end if;
  end loop;
  return true;
end;
$$;

create or replace function public.orbit_validate_profile_display_name()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  if new.display_name is null then return new; end if;
  new.display_name := pg_catalog.btrim(pg_catalog.regexp_replace(new.display_name, '[[:space:]]+', ' ', 'g'));
  if not public.orbit_display_name_is_appropriate(new.display_name) then
    if tg_op = 'INSERT' then
      -- Preserve sign-up even when a provider supplies an unsuitable name.
      new.display_name := 'Orbit Scholar';
      return new;
    end if;
    raise exception using
      errcode = '23514',
      message = 'Choose a respectful display name using 2–32 letters, numbers, spaces, apostrophes, periods, underscores, or hyphens.';
  end if;
  return new;
end;
$$;

revoke all on function public.orbit_display_name_is_appropriate(text) from public, anon, authenticated;
revoke all on function public.orbit_validate_profile_display_name() from public, anon, authenticated;

drop trigger if exists profiles_validate_display_name on public.profiles;
create trigger profiles_validate_display_name
  before insert or update of display_name on public.profiles
  for each row execute function public.orbit_validate_profile_display_name();
