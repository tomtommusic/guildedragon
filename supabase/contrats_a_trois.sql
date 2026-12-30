-- Contrats jusqu'à 3 joueurs, et journal d'entraide (ce que ta copie a fait pour les autres).
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run. Les contrats à deux continuent de marcher.
alter table public.guild_coop add column if not exists size int not null default 2;
alter table public.guild_coop add column if not exists c_uid uuid;
alter table public.guild_coop add column if not exists c_name text;
alter table public.guild_coop add column if not exists c_task text;
alter table public.guild_coop add column if not exists c_done boolean not null default false;
alter table public.guild_coop add column if not exists c_claim boolean not null default false;
alter table public.guild_coop add column if not exists help jsonb not null default '[]'::jsonb;

create or replace function public.coop_active(u uuid)
returns bigint language sql stable security definer set search_path = public as $$
  select id from guild_coop
   where (a_uid = u and not a_claim) or (b_uid = u and not b_claim) or (c_uid = u and not c_claim)
   order by id desc limit 1;
$$;

create or replace function public.coop_offer3(p_a text, p_b text, p_c text)
returns bigint language plpgsql security definer set search_path = public as $$
declare g uuid; n text; i bigint; t text[] := array['chasse','breche','abime'];
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  if g is null or p_a = p_b or not (p_a = any(t)) or not (p_b = any(t)) then return null; end if;
  if p_c is not null and (not (p_c = any(t)) or p_c = p_a or p_c = p_b) then return null; end if;
  delete from guild_coop where a_uid = auth.uid() and b_uid is null and created_at < now() - interval '7 days';
  if coop_active(auth.uid()) is not null then return null; end if;
  insert into guild_coop (guild_id, a_uid, a_name, a_task, b_task, c_task, size)
    values (g, auth.uid(), n, p_a, p_b, p_c, case when p_c is null then 2 else 3 end) returning id into i;
  return i;
end; $$;

create or replace function public.coop_accept(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
declare g uuid; n text; c guild_coop;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  select * into c from guild_coop where id = p_id;
  if g is null or c.id is null or c.guild_id <> g or c.a_uid = auth.uid() or c.b_uid = auth.uid() then return false; end if;
  if coop_active(auth.uid()) is not null then return false; end if;
  if c.b_uid is null then
    update guild_coop set b_uid = auth.uid(), b_name = n, accepted_at = case when size = 2 then now() else accepted_at end where id = p_id and b_uid is null;
    return found;
  elsif c.size = 3 and c.c_uid is null then
    update guild_coop set c_uid = auth.uid(), c_name = n, accepted_at = now() where id = p_id and c_uid is null;
    return found;
  end if;
  return false;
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
  if found then return true; end if;
  update guild_coop set c_done = true where id = p_id and c_uid = auth.uid();
  return found;
end; $$;

create or replace function public.coop_solo(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_coop set solo_by = auth.uid()
   where id = p_id and solo_by is null and accepted_at < now() - interval '24 hours'
     and ((a_uid = auth.uid() and a_done) or (b_uid = auth.uid() and b_done) or (c_uid = auth.uid() and c_done))
     and not (a_done and b_done and (size = 2 or c_done));
  return found;
end; $$;

create or replace function public.coop_claim(p_id bigint)
returns text language plpgsql security definer set search_path = public as $$
declare c guild_coop; me uuid := auth.uid(); r text;
begin
  select * into c from guild_coop where id = p_id;
  if c.id is null or (c.a_uid <> me and coalesce(c.b_uid::text,'') <> me::text and coalesce(c.c_uid::text,'') <> me::text) then return null; end if;
  if (c.a_uid = me and c.a_claim) or (c.b_uid = me and c.b_claim) or (c.c_uid = me and c.c_claim) then return null; end if;
  if c.solo_by is not null then r := case when c.solo_by = me then 'half' else 'none' end;
  elsif c.a_done and c.b_done and (c.size = 2 or c.c_done) then r := 'full';
  else return null; end if;
  if c.a_uid = me then update guild_coop set a_claim = true where id = p_id;
  elsif c.b_uid = me then update guild_coop set b_claim = true where id = p_id;
  else update guild_coop set c_claim = true where id = p_id; end if;
  if r = 'full' then perform guild_add_points('coop', 25); elsif r = 'half' then perform guild_add_points('coop', 12); end if;
  return r;
end; $$;

-- Journal d'entraide : ta copie a aidé un partenaire pendant un de ses combats.
create or replace function public.coop_help(p_id bigint, p_to uuid, p_txt text)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_coop set help = (case when jsonb_array_length(help) >= 20 then help - 0 else help end)
      || jsonb_build_array(jsonb_build_object('to', p_to, 'by', auth.uid(), 't', left(p_txt, 200), 'at', now()))
   where id = p_id and auth.uid() in (a_uid, b_uid, c_uid) and p_to in (a_uid, b_uid, c_uid);
  return found;
end; $$;

revoke all on function public.coop_offer3(text, text, text) from public;
revoke all on function public.coop_help(bigint, uuid, text) from public;
grant execute on function public.coop_offer3(text, text, text) to authenticated;
grant execute on function public.coop_help(bigint, uuid, text) to authenticated;
grant execute on function public.coop_accept(bigint), public.coop_cancel(bigint), public.coop_done(bigint), public.coop_solo(bigint), public.coop_claim(bigint) to authenticated;
