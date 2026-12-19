-- Brèche du Monde : la vie du titan dépend des Éveillés actifs.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.
--
-- Le premier appel de la semaine fige la liste des NIVEAUX des joueurs actifs
-- depuis le début de la semaine précédente. La fonction ne renvoie que ces niveaux :
-- aucun nom, aucun identifiant, aucune sauvegarde.

create table if not exists public.world_weeks (
  week text primary key,
  levels integer[] not null,
  created_at timestamptz not null default now()
);

-- Personne ne lit ni n'écrit cette table directement : seulement par la fonction ci-dessous.
alter table public.world_weeks enable row level security;

create or replace function public.wb_week_levels(p_week text)
returns integer[]
language plpgsql
security definer
set search_path = public
as $$
declare
  semaine0 constant timestamptz := '2026-01-05 05:00:00+00'; -- lundi minuit, heure du Québec
  n_demande integer;
  n_courante integer;
  debut timestamptz;
  r integer[];
begin
  if p_week !~ '^s-?[0-9]+$' then
    return null;
  end if;
  n_demande := substring(p_week from 2)::integer;

  select levels into r from world_weeks where week = p_week;
  if r is not null then
    return r;
  end if;

  -- On ne fige que la semaine en cours (pas de réécriture du passé ni de l'avenir).
  n_courante := floor(extract(epoch from (now() - semaine0)) / 604800)::integer;
  if n_demande <> n_courante then
    return null;
  end if;

  debut := semaine0 + n_courante * interval '7 days';

  select coalesce(array_agg(least(30, greatest(1, (s.data::jsonb -> 'hero' ->> 'lvl')::integer))), '{}')
    into r
    from saves s
   where s.updated_at >= debut - interval '7 days'
     and (s.data::jsonb -> 'hero' ->> 'lvl') ~ '^[0-9]+$';

  insert into world_weeks (week, levels) values (p_week, r)
  on conflict (week) do nothing;

  select levels into r from world_weeks where week = p_week;
  return r;
end;
$$;

revoke all on function public.wb_week_levels(text) from public;
grant execute on function public.wb_week_levels(text) to anon, authenticated;
