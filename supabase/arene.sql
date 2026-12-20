-- L'arène des Éveillés : défier le reflet des autres joueurs.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.
--
-- 1) arena_list() renvoie la fiche de COMBAT des joueurs actifs depuis 14 jours :
--    nom, race, classe, niveau, caractéristiques, équipement porté, talents, guilde, portrait, honneur.
--    record et point de passage de l'Abîme, brèches fermées.
--    Rien d'autre : ni or, ni inventaire, ni quêtes, ni adresse courriel.
-- 2) arena_duels garde la trace des défis, pour que chacun voie qui l'a défié.

create or replace function public.arena_list()
returns table (uid uuid, hero jsonb, seen timestamptz)
language sql
stable
security definer
set search_path = public
as $$
  select s.user_id,
         jsonb_strip_nulls(jsonb_build_object(
           'name', h->'name', 'race', h->'race', 'cls', h->'cls', 'lvl', h->'lvl',
           'stats', h->'stats', 'eq', h->'eq', 'feats', h->'feats', 'tal', h->'tal',
           'sk', h->'sk', 'kit', h->'kit', 'hd', h->'hd', 'guild', h->'guild',
           'av', h->'av', 'sx', h->'sx', 'portrait', h->'portrait', 'pframe', h->'pframe',
           'honor', h->'honor', 'w', h->'w', 'l', h->'l', 'titles', h->'titles',
           'abyss', jsonb_build_object('best', h->'abyss'->'best', 'cp', h->'abyss'->'cp'),
           'gclosed', h->'gclosed')),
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

create table if not exists public.arena_duels (
  id bigserial primary key,
  attacker uuid not null default auth.uid() references auth.users(id) on delete cascade,
  defender uuid not null references auth.users(id) on delete cascade,
  a_name text not null check (char_length(a_name) between 1 and 40),
  d_name text not null check (char_length(d_name) between 1 and 40),
  a_lvl integer not null check (a_lvl between 1 and 60),
  won boolean not null,
  at timestamptz not null default now()
);

alter table public.arena_duels enable row level security;

-- Chacun voit les duels qu'il a lancés et ceux qu'il a reçus.
drop policy if exists "voir mes duels" on public.arena_duels;
create policy "voir mes duels" on public.arena_duels
  for select to authenticated
  using (attacker = auth.uid() or defender = auth.uid());

-- Un défi par adversaire et par jour (heure du Québec), jamais contre soi-même.
drop policy if exists "un defi par jour" on public.arena_duels;
create policy "un defi par jour" on public.arena_duels
  for insert to authenticated
  with check (
    attacker = auth.uid()
    and defender <> auth.uid()
    and (
      select count(*) from public.arena_duels d
       where d.attacker = auth.uid() and d.defender = arena_duels.defender
         and (d.at at time zone 'America/Toronto')::date = (now() at time zone 'America/Toronto')::date
    ) < 1
  );

grant select, insert on public.arena_duels to authenticated;
grant usage, select on sequence public.arena_duels_id_seq to authenticated;
