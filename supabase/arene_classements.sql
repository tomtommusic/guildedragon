-- Mise à jour de l'arène : ajoute le record de l'Abîme et les brèches fermées
-- à la fiche publique des joueurs, pour les classements.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.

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
