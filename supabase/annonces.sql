-- Annonces du créateur : un message affiché sur l'écran d'accueil de tous les joueurs.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.
create table if not exists public.annonces (
  id bigserial primary key,
  t text not null,
  at timestamptz not null default now()
);
alter table public.annonces enable row level security;
drop policy if exists "lire annonces" on public.annonces;
create policy "lire annonces" on public.annonces for select to anon, authenticated using (true);
grant select on public.annonces to anon, authenticated;

-- Première annonce.
insert into public.annonces (t) values ('Une nouvelle version du jeu est disponible. Rafraîchis ta page pour en profiter : F5 sur ordinateur, ou glisse vers le bas sur téléphone. Après ça, le jeu se mettra à jour tout seul.');

-- Pour les joueurs encore sur une vieille version (ils ne voient pas encore les annonces) :
-- un message dans le journal de chaque guilde.
insert into public.guild_log (guild_id, user_id, name, src, pts)
select g.id, (select m.user_id from public.guild_members m where m.guild_id = g.id limit 1),
       '📢 Annonce', 'Rafraîchis ta page (F5, ou glisse vers le bas sur téléphone) pour avoir la nouvelle version', 0
from public.guilds g where exists (select 1 from public.guild_members m where m.guild_id = g.id);
