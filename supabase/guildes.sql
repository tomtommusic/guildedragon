-- Guildes de joueurs : fondation, membres, points de guilde, talents collectifs.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.

create extension if not exists pgcrypto;

create table if not exists public.guilds (
  id uuid primary key default gen_random_uuid(),
  name text not null unique check (char_length(name) between 3 and 32),
  motto text check (motto is null or char_length(motto) <= 80),
  bonus text not null check (bonus in ('ca','or','xp')),
  emblem jsonb not null default '{}',
  chief uuid not null default auth.uid() references auth.users(id) on delete cascade,
  chief_name text check (chief_name is null or char_length(chief_name) <= 40),
  points integer not null default 0,
  total integer not null default 0,
  goal text,
  talents jsonb not null default '[]',
  created_at timestamptz not null default now()
);

create table if not exists public.guild_members (
  user_id uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  guild_id uuid not null references public.guilds(id) on delete cascade,
  name text not null check (char_length(name) between 1 and 40),
  lvl integer,
  cls text,
  pts integer not null default 0,
  joined_at timestamptz not null default now()
);

create table if not exists public.guild_log (
  id bigserial primary key,
  guild_id uuid not null references public.guilds(id) on delete cascade,
  user_id uuid not null,
  name text,
  src text,
  pts integer not null,
  at timestamptz not null default now()
);

alter table public.guilds enable row level security;
alter table public.guild_members enable row level security;
alter table public.guild_log enable row level security;

-- Lecture : tous les joueurs connectés voient les guildes, leurs membres et leur journal.
drop policy if exists "voir guildes" on public.guilds;
create policy "voir guildes" on public.guilds for select to authenticated using (true);
drop policy if exists "voir membres" on public.guild_members;
create policy "voir membres" on public.guild_members for select to authenticated using (true);
drop policy if exists "voir journal" on public.guild_log;
create policy "voir journal" on public.guild_log for select to authenticated using (true);

-- Fonder : on devient chef, et seulement si on n'est membre d'aucune guilde.
drop policy if exists "fonder" on public.guilds;
create policy "fonder" on public.guilds for insert to authenticated
  with check (chief = auth.uid() and points = 0 and total = 0 and talents = '[]'::jsonb
              and not exists (select 1 from public.guild_members m where m.user_id = auth.uid()));
-- Le chef modifie l'emblème, la devise et l'objectif (les points passent par les fonctions).
drop policy if exists "chef modifie" on public.guilds;
create policy "chef modifie" on public.guilds for update to authenticated using (chief = auth.uid()) with check (chief = auth.uid());
drop policy if exists "chef dissout" on public.guilds;
create policy "chef dissout" on public.guilds for delete to authenticated using (chief = auth.uid());

-- Rejoindre : soi-même seulement. Partir : soi-même, ou renvoyé par le chef.
drop policy if exists "rejoindre" on public.guild_members;
create policy "rejoindre" on public.guild_members for insert to authenticated with check (user_id = auth.uid() and pts = 0);
drop policy if exists "partir" on public.guild_members;
create policy "partir" on public.guild_members for delete to authenticated
  using (user_id = auth.uid() or exists (select 1 from public.guilds g where g.id = guild_id and g.chief = auth.uid()));
drop policy if exists "ma fiche" on public.guild_members;
create policy "ma fiche" on public.guild_members for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());

grant select, insert, delete on public.guilds to authenticated;
grant update (motto, emblem, goal) on public.guilds to authenticated;
grant select, insert, delete on public.guild_members to authenticated;
grant update (name, lvl, cls) on public.guild_members to authenticated;
grant select on public.guild_log to authenticated;

-- Points de guilde : 50 au plus par action, 300 au plus par joueur et par jour (heure du Québec).
create or replace function public.guild_add_points(p_src text, p_pts integer)
returns integer language plpgsql security definer set search_path = public as $$
declare g uuid; n text; done integer; p integer;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  if g is null then return 0; end if;
  select coalesce(sum(pts), 0) into done from guild_log
   where user_id = auth.uid()
     and (at at time zone 'America/Toronto')::date = (now() at time zone 'America/Toronto')::date;
  p := least(greatest(coalesce(p_pts, 0), 0), 50, 300 - done);
  if p <= 0 then return 0; end if;
  insert into guild_log (guild_id, user_id, name, src, pts) values (g, auth.uid(), n, left(coalesce(p_src, ''), 40), p);
  update guilds set points = points + p, total = total + p where id = g;
  update guild_members set pts = pts + p where user_id = auth.uid();
  return p;
end; $$;

-- Talents : seul le chef les débloque, dans l'ordre de chaque branche, avec les points de la guilde.
create or replace function public.guild_unlock(p_tal text)
returns boolean language plpgsql security definer set search_path = public as $$
declare g guilds; c integer; t integer;
begin
  select * into g from guilds where chief = auth.uid();
  if g.id is null or p_tal !~ '^[gfv][1-3]$' or g.talents ? p_tal then return false; end if;
  t := substring(p_tal from 2)::integer;
  if t > 1 and not g.talents ? (left(p_tal, 1) || (t - 1)) then return false; end if;
  c := case t when 1 then 400 when 2 then 900 else 1600 end;
  if g.points < c then return false; end if;
  update guilds set points = points - c, talents = talents || to_jsonb(p_tal), goal = null where id = g.id;
  return true;
end; $$;

revoke all on function public.guild_add_points(text, integer) from public;
revoke all on function public.guild_unlock(text) from public;
grant execute on function public.guild_add_points(text, integer) to authenticated;
grant execute on function public.guild_unlock(text) to authenticated;
grant usage, select on sequence public.guild_log_id_seq to authenticated;

-- L'arène et les classements montrent aussi la guilde de chaque joueur.
create or replace function public.arena_list()
returns table (uid uuid, hero jsonb, seen timestamptz)
language sql stable security definer set search_path = public as $$
  select s.user_id,
         jsonb_strip_nulls(jsonb_build_object(
           'name', h->'name', 'race', h->'race', 'cls', h->'cls', 'lvl', h->'lvl',
           'stats', h->'stats', 'eq', h->'eq', 'feats', h->'feats', 'tal', h->'tal',
           'sk', h->'sk', 'kit', h->'kit', 'hd', h->'hd', 'guild', h->'guild',
           'av', h->'av', 'sx', h->'sx', 'portrait', h->'portrait', 'pframe', h->'pframe',
           'honor', h->'honor', 'w', h->'w', 'l', h->'l', 'titles', h->'titles',
           'abyss', jsonb_build_object('best', h->'abyss'->'best', 'cp', h->'abyss'->'cp'),
           'gclosed', h->'gclosed',
           'pg', jsonb_build_object('name', h->'pg'->'name', 'emb', h->'pg'->'emb'))),
         s.updated_at
    from public.saves s
    cross join lateral (select s.data::jsonb -> 'hero' as h) x
   where s.updated_at > now() - interval '14 days'
     and x.h is not null
     and (x.h ->> 'lvl') ~ '^[0-9]+$'
   order by s.updated_at desc
   limit 60;
$$;
revoke all on function public.arena_list() from public;
grant execute on function public.arena_list() to authenticated;
