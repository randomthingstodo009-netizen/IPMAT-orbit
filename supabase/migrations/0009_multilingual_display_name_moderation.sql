-- PostgreSQL's POSIX [:alnum:] class is locale-dependent and did not include
-- Devanagari in production. Explicitly allow the Devanagari block while using
-- Unicode-aware boundaries for blocked terms.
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
  whole_pattern text;
  separated_pattern text;
  i integer;
begin
  if candidate is null then return true; end if;
  clean_name := pg_catalog.btrim(pg_catalog.regexp_replace(candidate, '[[:space:]]+', ' ', 'g'));
  if pg_catalog.char_length(clean_name) < 2 or pg_catalog.char_length(clean_name) > 32 then return false; end if;
  if clean_name !~ '^[[:alnum:]ऀ-ॿ][[:alnum:][:space:]ऀ-ॿ.''’_-]{1,31}$' then return false; end if;

  folded_name := pg_catalog.lower(clean_name);
  foreach blocked_word in array array[
    'asshole', 'bastard', 'bitch', 'bullshit', 'cocksucker', 'cunt', 'dickhead',
    'faggot', 'fuck', 'fucking', 'motherfucker', 'nigga', 'nigger', 'piss',
    'pussy', 'shit', 'slut', 'stfu', 'whore', 'wanker',
    'चूतिया', 'भोसड़ी', 'भोसड़ीके', 'मादरचोद', 'बहनचोद', 'हरामी', 'लंड', 'गांड'
  ] loop
    whole_pattern := '';
    separated_pattern := '';
    for i in 1..pg_catalog.char_length(blocked_word) loop
      if i > 1 then
        whole_pattern := whole_pattern || '[[:space:]._-]*';
        separated_pattern := separated_pattern || '[[:space:]._-]+';
      end if;
      whole_pattern := whole_pattern || pg_catalog.substr(blocked_word, i, 1);
      separated_pattern := separated_pattern || pg_catalog.substr(blocked_word, i, 1);
    end loop;
    if folded_name ~ ('(^|[^[:alnum:]ऀ-ॿ])' || whole_pattern || '($|[^[:alnum:]ऀ-ॿ])')
      or folded_name ~ separated_pattern then
      return false;
    end if;
  end loop;
  return true;
end;
$$;
revoke all on function public.orbit_display_name_is_appropriate(text) from public, anon, authenticated;
