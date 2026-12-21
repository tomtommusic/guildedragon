-- Liste des comptes du jeu, avec le héros de chacun (lecture seulement, ne modifie rien).
-- À coller dans Supabase : SQL Editor > New query > Run.
select u.email,
       u.created_at::date            as compte_cree,
       u.last_sign_in_at::date       as derniere_connexion,
       s.data::jsonb->'hero'->>'name' as heros,
       s.data::jsonb->'hero'->>'lvl'  as niveau,
       s.updated_at::date            as derniere_sauvegarde
  from auth.users u
  left join public.saves s on s.user_id = u.id
 order by s.updated_at desc nulls last;
