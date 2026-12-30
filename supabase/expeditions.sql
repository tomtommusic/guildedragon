-- Expéditions de guilde : 2 ou 3 joueurs, une préparation chacun, puis l'assaut final.
-- Une expédition par type, par guilde et par semaine (semaine qui commence le lundi, heure du Québec).
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.

create table if not exists public.guild_exped (
  id bigserial primary key,
  guild_id uuid not null references public.guilds(id) on delete cascade,
  ex text not null check (ex in ('croc','monastere','colosse')),
  week date not null,
  size int not null default 3 check (size in (2,3)),
  created_by uuid not null,
  created_at timestamptz not null default now(),
  unique (guild_id, ex, week)
);

create table if not exists public.guild_exped_mem (
  exped_id bigint not null references public.guild_exped(id) on delete cascade,
  user_id uuid not null,
  name text,
  step text,
  step_ok boolean not null default false,
  step_done boolean not null default false,
  boss_won boolean not null default false,
  tries int not null default 0,
  claimed boolean not null default false,
  joined_at timestamptz not null default now(),
  primary key (exped_id, user_id)
);

alter table public.guild_exped enable row level security;
alter table public.guild_exped_mem enable row level security;
drop policy if exists "voir expeditions" on public.guild_exped;
drop policy if exists "voir membres expeditions" on public.guild_exped_mem;
create policy "voir expeditions" on public.guild_exped for select to authenticated using (true);
create policy "voir membres expeditions" on public.guild_exped_mem for select to authenticated using (true);
grant select on public.guild_exped, public.guild_exped_mem to authenticated;

create or replace function public.exped_week()
returns date language sql stable as $$
  select date_trunc('week', now() at time zone 'America/Toronto')::date;
$$;

-- Lancer une expédition (et y entrer).
create or replace function public.exped_start(p_ex text, p_size int)
returns bigint language plpgsql security definer set search_path = public as $$
declare g uuid; n text; i bigint;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  if g is null or p_ex not in ('croc','monastere','colosse') or p_size not in (2,3) then return null; end if;
  insert into guild_exped (guild_id, ex, week, size, created_by) values (g, p_ex, exped_week(), p_size, auth.uid())
    on conflict (guild_id, ex, week) do nothing returning id into i;
  if i is null then return null; end if;
  insert into guild_exped_mem (exped_id, user_id, name) values (i, auth.uid(), n);
  return i;
end; $$;

-- Rejoindre une expédition de sa guilde, s'il reste une place.
create or replace function public.exped_join(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
declare g uuid; n text; e guild_exped; c int;
begin
  select guild_id, name into g, n from guild_members where user_id = auth.uid();
  select * into e from guild_exped where id = p_id;
  if g is null or e.id is null or e.guild_id <> g or e.week <> exped_week() then return false; end if;
  select count(*) into c from guild_exped_mem where exped_id = p_id;
  if c >= e.size then return false; end if;
  insert into guild_exped_mem (exped_id, user_id, name) values (p_id, auth.uid(), n) on conflict do nothing;
  return found;
end; $$;

-- Choisir son étape de préparation (une seule personne par étape).
create or replace function public.exped_pick(p_id bigint, p_step text)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  if exists (select 1 from guild_exped_mem where exped_id = p_id and step = p_step and user_id <> auth.uid()) then return false; end if;
  update guild_exped_mem set step = left(p_step, 20) where exped_id = p_id and user_id = auth.uid() and not step_done;
  return found;
end; $$;

-- Terminer son étape de préparation (réussie ou non).
create or replace function public.exped_step(p_id bigint, p_ok boolean)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_exped_mem set step_done = true, step_ok = coalesce(p_ok, false)
   where exped_id = p_id and user_id = auth.uid() and step is not null and not step_done;
  return found;
end; $$;

-- Noter un assaut contre le boss (il faut avoir fait sa préparation).
create or replace function public.exped_boss(p_id bigint, p_won boolean)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_exped_mem set tries = tries + 1, boss_won = boss_won or coalesce(p_won, false)
   where exped_id = p_id and user_id = auth.uid() and step_done;
  return found;
end; $$;

-- Réclamer la récompense après avoir vaincu le boss (une fois).
create or replace function public.exped_claim(p_id bigint)
returns boolean language plpgsql security definer set search_path = public as $$
begin
  update guild_exped_mem set claimed = true where exped_id = p_id and user_id = auth.uid() and boss_won and not claimed;
  if found then perform guild_add_points('exped', 30); return true; end if;
  return false;
end; $$;

revoke all on function public.exped_start(text, int), public.exped_join(bigint), public.exped_pick(bigint, text), public.exped_step(bigint, boolean), public.exped_boss(bigint, boolean), public.exped_claim(bigint) from public;
grant execute on function public.exped_start(text, int), public.exped_join(bigint), public.exped_pick(bigint, text), public.exped_step(bigint, boolean), public.exped_boss(bigint, boolean), public.exped_claim(bigint), public.exped_week() to authenticated;
grant usage, select on sequence public.guild_exped_id_seq to authenticated;
