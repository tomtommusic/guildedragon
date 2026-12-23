-- Contrats à deux : deux membres d'une même guilde font chacun une moitié du contrat, chacun de son côté.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run. (Après guildes.sql.)

create table if not exists public.guild_coop (
  id bigserial primary key,
  guild_id uuid not null references public.guilds(id) on delete cascade,
  a_uid uuid not null,
  a_name text,
  a_task text not null check (a_task in ('chasse','breche','abime')),
  b_uid uuid,
  b_name text,
  b_task text not null check (b_task in ('chasse','breche','abime')),
  a_done boolean not null default false,
  b_done boolean not null default false,
  a_claim boolean not null default false,
  b_claim boolean not null default false,
  solo_by uuid,
  created_at timestamptz not null default now(),
  accepted_at timestamptz
);

alter table public.guild_coop enable row level security;
drop policy if exists "voir contrats" on public.guild_coop;
create policy "voir contrats" on public.guild_coop for select to authenticated using (true);
grant select on public.guild_coop to authenticated;

-- Un joueur n'a qu'un contrat en cours à la fois (offert, accepté, ou pas encore réclamé).
create or replace function public.coop_active(u uuid)
returns bigint language sql stable security definer set search_path = public as $$
  select id from guild_coop
   where (a_uid = u and not a_claim) or (b_uid = u and not b_claim)
   order by id desc limit 1;
$$;

create or replace function public.coop_offer(p_a text, p_b text)
returns bigint language plpgsql security definer set search_path = public as $$
declare g uuid; n text; i bigint;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  if g is null or p_a = p_b or p_a not in ('chasse','breche','abime') or p_b not in ('chasse','breche','abime') then return null; end if;
  delete from guild_coop where a_uid = auth.uid() and b_uid is null and created_at < now() - interval '7 days';
  if coop_active(auth.uid()) is not null then return null; end if;
  insert into guild_coop (guild_id, a_uid, a_name, a_task, b_task) values (g, auth.uid(), n, p_a, p_b) returning id into i;
  return i;
end; $$;

create or replace function public.coop_accept(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
declare g uuid; n text; c guild_coop;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  select * into c from guild_coop where id = p_id;
  if g is null or c.id is null or c.guild_id <> g or c.b_uid is not null or c.a_uid = auth.uid() then return false; end if;
  if coop_active(auth.uid()) is not null then return false; end if;
  update guild_coop set b_uid = auth.uid(), b_name = n, accepted_at = now() where id = p_id and b_uid is null;
  return found;
end; $$;

create or replace function public.coop_cancel(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  delete from guild_coop where id = p_id and a_uid = auth.uid() and b_uid is null;
  return found;
end; $$;

create or replace function public.coop_done(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_coop set a_done = true where id = p_id and a_uid = auth.uid() and b_uid is not null;
  if found then return true; end if;
  update guild_coop set b_done = true where id = p_id and b_uid = auth.uid();
  return found;
end; $$;

-- Terminer seul : 24 h après l'accord, celui qui a fini sa moitié peut faire aussi celle de l'autre.
create or replace function public.coop_solo(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_coop set solo_by = auth.uid()
   where id = p_id and solo_by is null and accepted_at < now() - interval '24 hours'
     and ((a_uid = auth.uid() and a_done and not b_done) or (b_uid = auth.uid() and b_done and not a_done));
  return found;
end; $$;

-- Réclamer : 'full' si les deux moitiés sont faites, 'half' pour celui qui a fini seul, 'none' pour l'absent.
create or replace function public.coop_claim(p_id bigint)
returns text language plpgsql security definer set search_path = public as $$
declare c guild_coop; me uuid := auth.uid(); r text;
begin
  select * into c from guild_coop where id = p_id;
  if c.id is null or (c.a_uid <> me and coalesce(c.b_uid::text,'') <> me::text) then return null; end if;
  if (c.a_uid = me and c.a_claim) or (c.b_uid = me and c.b_claim) then return null; end if;
  if c.solo_by is not null then r := case when c.solo_by = me then 'half' else 'none' end;
  elsif c.a_done and c.b_done then r := 'full';
  else return null; end if;
  if c.a_uid = me then update guild_coop set a_claim = true where id = p_id; else update guild_coop set b_claim = true where id = p_id; end if;
  if r = 'full' then perform guild_add_points('coop', 25); elsif r = 'half' then perform guild_add_points('coop', 12); end if;
  return r;
end; $$;

revoke all on function public.coop_active(uuid) from public;
revoke all on function public.coop_offer(text, text) from public;
revoke all on function public.coop_accept(bigint) from public;
revoke all on function public.coop_cancel(bigint) from public;
revoke all on function public.coop_done(bigint) from public;
revoke all on function public.coop_solo(bigint) from public;
revoke all on function public.coop_claim(bigint) from public;
grant execute on function public.coop_offer(text, text) to authenticated;
grant execute on function public.coop_accept(bigint) to authenticated;
grant execute on function public.coop_cancel(bigint) to authenticated;
grant execute on function public.coop_done(bigint) to authenticated;
grant execute on function public.coop_solo(bigint) to authenticated;
grant execute on function public.coop_claim(bigint) to authenticated;
grant usage, select on sequence public.guild_coop_id_seq to authenticated;
