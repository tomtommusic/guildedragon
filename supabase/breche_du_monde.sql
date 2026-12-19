-- La Brèche du Monde : un titan commun à tous les joueurs, une semaine à la fois.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.

create table if not exists public.world_hits (
  id bigserial primary key,
  week text not null,
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  pseudo text not null check (char_length(pseudo) between 1 and 40),
  dmg integer not null check (dmg between 0 and 3000),
  at timestamptz not null default now()
);

alter table public.world_hits enable row level security;

-- Tout le monde peut lire les coups (pour le tableau des dégâts).
drop policy if exists "lire les coups" on public.world_hits;
create policy "lire les coups" on public.world_hits
  for select to anon, authenticated using (true);

-- Un joueur connecté n'inscrit que ses propres coups, 3 assauts par jour (heure du Québec).
drop policy if exists "frapper 3 fois par jour" on public.world_hits;
create policy "frapper 3 fois par jour" on public.world_hits
  for insert to authenticated
  with check (
    user_id = auth.uid()
    and (
      select count(*) from public.world_hits h
      where h.user_id = auth.uid()
        and (h.at at time zone 'America/Toronto')::date = (now() at time zone 'America/Toronto')::date
    ) < 3
  );

-- Le tableau : total des dégâts par joueur et par semaine.
create or replace view public.world_board with (security_invoker = true) as
  select week, user_id, max(pseudo) as pseudo, sum(dmg)::int as dmg, count(*)::int as coups
  from public.world_hits
  group by week, user_id;

grant select on public.world_board to anon, authenticated;
grant select on public.world_hits to anon, authenticated;
grant insert on public.world_hits to authenticated;
grant usage, select on sequence public.world_hits_id_seq to authenticated;
