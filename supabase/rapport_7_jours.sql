-- Rapport des 7 derniers jours. Lecture seulement : ne change rien.
-- Supabase > SQL Editor > New query > coller > Run. Copier la cellule « rapport ».
with p as (
  select s.user_id, s.updated_at, s.data->'hero' h, s.data->'hist' hist
  from public.saves s where s.updated_at > now() - interval '7 days'
), j as (
  select p.user_id, p.updated_at, p.h,
    (select coalesce(jsonb_agg(left(x->>'t',180) order by (x->>'ts')::bigint desc), '[]'::jsonb)
       from (select x from jsonb_array_elements(coalesce(p.hist,'[]'::jsonb)) x
             where (x->>'ts')::bigint > (extract(epoch from now() - interval '7 days')*1000)::bigint
             order by (x->>'ts')::bigint desc limit 40) z) as journal,
    (select count(*) from jsonb_array_elements(coalesce(p.hist,'[]'::jsonb)) x
       where (x->>'ts')::bigint > (extract(epoch from now() - interval '7 days')*1000)::bigint) as nb
  from p
)
select jsonb_build_object(
  'joueurs_actifs', (select count(*) from p),
  'joueurs', (select coalesce(jsonb_agg(jsonb_build_object(
      'nom', h->>'name', 'classe', h->>'cls', 'niveau', h->>'lvl', 'or', h->>'gold',
      'abime_record', h->'abyss'->>'best', 'parangon', h->>'par', 'arene', concat(h->>'w','V/',h->>'l','D'),
      'vu', to_char(updated_at at time zone 'America/Toronto','YYYY-MM-DD HH24:MI'),
      'evenements_7j', nb, 'journal', journal) order by updated_at desc), '[]'::jsonb) from j),
  'arene_duels', (select count(*) from public.arena_duels where at > now() - interval '7 days'),
  'breche_coups', (select count(*) from public.world_hits where at > now() - interval '7 days'),
  'guildes', (select coalesce(jsonb_agg(jsonb_build_object('nom', g.name, 'membres', (select count(*) from public.guild_members m where m.guild_id = g.id), 'points', g.total)), '[]'::jsonb) from public.guilds g),
  'guilde_journal_7j', (select count(*) from public.guild_log where at > now() - interval '7 days'),
  'contrats_7j', (select count(*) from public.guild_coop where created_at > now() - interval '7 days'),
  'ventes_mises', (select count(*) from public.auction where created_at > now() - interval '7 days'),
  'ventes_conclues', (select count(*) from public.auction where sold_at > now() - interval '7 days')
) as rapport;
