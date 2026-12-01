-- ============================================================================
-- Orbit — AI tutor: conversations and messages
--
-- Two tables. A conversation is a thread the student can come back to; a
-- message is one turn in it. Messages are stored rather than only held in the
-- browser because the tutor is only for signed-in students: the point of it is
-- that the explanation you were reading at midnight is still there in the
-- morning, on any device.
--
-- The assistant's replies are stored too, so a reload never loses an answer
-- that has already been paid for.
--
-- Security matches 0001 and 0002: RLS enabled and forced, every policy scoped
-- to the signed-in user, anon granted nothing. A student cannot read another
-- student's questions.
--
-- A conversation belongs to a student; messages belong to a conversation and
-- are therefore reachable only through the policy on the conversation they
-- point at, checked with exists().
-- ============================================================================

create table if not exists public.tutor_chats (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references auth.users (id) on delete cascade,
  title       text not null default 'New conversation'
                check (char_length(title) between 1 and 120),
  -- Where the student was when they asked: 'tutor' for the standalone screen,
  -- or the context they carried in from a question they were stuck on.
  origin      text not null default 'tutor'
                check (origin in ('tutor', 'practice', 'mock', 'daily')),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

create index if not exists tutor_chats_user_idx
  on public.tutor_chats (user_id, updated_at desc);

create table if not exists public.tutor_messages (
  id          uuid primary key default gen_random_uuid(),
  chat_id     uuid not null references public.tutor_chats (id) on delete cascade,
  user_id     uuid not null references auth.users (id) on delete cascade,
  role        text not null check (role in ('user', 'assistant')),
  content     text not null check (char_length(content) between 1 and 12000),
  -- Token accounting, so a runaway conversation can be seen rather than guessed.
  tokens      integer,
  created_at  timestamptz not null default now()
);

create index if not exists tutor_messages_chat_idx
  on public.tutor_messages (chat_id, created_at);

alter table public.tutor_chats    enable row level security;
alter table public.tutor_chats    force  row level security;
alter table public.tutor_messages enable row level security;
alter table public.tutor_messages force  row level security;

drop policy if exists "chats: read own"   on public.tutor_chats;
drop policy if exists "chats: insert own" on public.tutor_chats;
drop policy if exists "chats: update own" on public.tutor_chats;
drop policy if exists "chats: delete own" on public.tutor_chats;

create policy "chats: read own"
  on public.tutor_chats for select
  to authenticated
  using (auth.uid() = user_id);

create policy "chats: insert own"
  on public.tutor_chats for insert
  to authenticated
  with check (auth.uid() = user_id);

create policy "chats: update own"
  on public.tutor_chats for update
  to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);

create policy "chats: delete own"
  on public.tutor_chats for delete
  to authenticated
  using (auth.uid() = user_id);

drop policy if exists "messages: read own"   on public.tutor_messages;
drop policy if exists "messages: insert own" on public.tutor_messages;
drop policy if exists "messages: delete own" on public.tutor_messages;

-- Read and delete go through the parent conversation as well as the row, so a
-- forged chat_id cannot be used to attach to someone else's thread.
create policy "messages: read own"
  on public.tutor_messages for select
  to authenticated
  using (
    auth.uid() = user_id
    and exists (
      select 1 from public.tutor_chats c
      where c.id = chat_id and c.user_id = auth.uid()
    )
  );

create policy "messages: insert own"
  on public.tutor_messages for insert
  to authenticated
  with check (
    auth.uid() = user_id
    and exists (
      select 1 from public.tutor_chats c
      where c.id = chat_id and c.user_id = auth.uid()
    )
  );

create policy "messages: delete own"
  on public.tutor_messages for delete
  to authenticated
  using (auth.uid() = user_id);

revoke all on public.tutor_chats    from anon;
revoke all on public.tutor_messages from anon;
grant select, insert, update, delete on public.tutor_chats    to authenticated;
grant select, insert, delete         on public.tutor_messages to authenticated;

-- Keep the conversation's updated_at honest without the client having to say so.
create or replace function public.touch_tutor_chat()
returns trigger
language plpgsql
security invoker
set search_path = ''
as $$
begin
  update public.tutor_chats
     set updated_at = now()
   where id = new.chat_id;
  return new;
end;
$$;

drop trigger if exists tutor_messages_touch_chat on public.tutor_messages;
create trigger tutor_messages_touch_chat
  after insert on public.tutor_messages
  for each row execute function public.touch_tutor_chat();
