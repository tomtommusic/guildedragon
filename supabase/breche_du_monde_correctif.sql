-- Correctif : donne aux joueurs le droit de lire et d'inscrire leurs coups.
-- À coller dans Supabase : SQL Editor > New query > Run (une seule fois).
grant usage on schema public to anon, authenticated;
grant select on public.world_hits to anon, authenticated;
grant insert on public.world_hits to authenticated;
grant usage, select on sequence public.world_hits_id_seq to authenticated;
grant select on public.world_board to anon, authenticated;
