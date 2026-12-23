-- Réputation des guildes avec les factions : chaque point gagné par un membre monte aussi la guilde.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run. (Après guildes.sql.)

alter table public.guilds add column if not exists rep jsonb not null default '{}';

create table if not exists public.guild_rep_log (
  id bigserial primary key,
  user_id uuid not null,
  k text not null,
  n integer not null,
  at timestamptz not null default now()
);
alter table public.guild_rep_log enable row level security;

-- Au plus 2 points par appel et 12 par joueur et par jour (heure du Québec).
create or replace function public.guild_rep_add(p_k text, p_n integer)
returns integer language plpgsql security definer set search_path = public as $$
declare g uuid; done integer; p integer;
begin
  select guild_id into g from guild_members where user_id = auth.uid();
  if g is null or p_k not in ('aube','main','veilleurs') then return 0; end if;
  select coalesce(sum(n), 0) into done from guild_rep_log
   where user_id = auth.uid()
     and (at at time zone 'America/Toronto')::date = (now() at time zone 'America/Toronto')::date;
  p := least(greatest(coalesce(p_n, 0), 0), 2, 12 - done);
  if p <= 0 then return 0; end if;
  insert into guild_rep_log (user_id, k, n) values (auth.uid(), p_k, p);
  update guilds set rep = jsonb_set(rep, array[p_k], to_jsonb(coalesce((rep->>p_k)::integer, 0) + p)) where id = g;
  return p;
end; $$;

revoke all on function public.guild_rep_add(text, integer) from public;
grant execute on function public.guild_rep_add(text, integer) to authenticated;
