-- Hôtel des ventes : un joueur met un objet en vente, un autre l'achète.
-- À coller une seule fois dans Supabase : SQL Editor > New query > Run.
-- Taxe de 10 % sur chaque vente. Une vente dure 3 jours, puis l'objet revient au vendeur.

create table if not exists public.auction (
  id bigserial primary key,
  seller uuid not null,
  seller_name text,
  item jsonb not null,
  slot text,
  r int,
  lvl int,
  price int not null check (price > 0),
  buyer uuid,
  buyer_name text,
  created_at timestamptz not null default now(),
  sold_at timestamptz,
  paid boolean not null default false,
  returned boolean not null default false
);
create index if not exists auction_open on public.auction (created_at desc) where buyer is null and not returned;

alter table public.auction enable row level security;
drop policy if exists "voir ventes" on public.auction;
create policy "voir ventes" on public.auction for select to authenticated using (true);
grant select on public.auction to authenticated;

-- Mettre en vente. Prix minimum : la moitié de la valeur de l'objet. 8 ventes ouvertes au maximum.
create or replace function public.ah_list(p_item jsonb, p_price int, p_name text)
returns bigint language plpgsql security definer set search_path = public as $$
declare i bigint; v int; rr int;
begin
  v := coalesce((p_item->>'v')::int, 0);
  rr := coalesce((p_item->>'r')::int, 0);
  if auth.uid() is null or rr < 1 or p_price < greatest(1, v / 2) or p_price > 100000000 then return null; end if;
  if (select count(*) from auction where seller = auth.uid() and buyer is null and not returned) >= 8 then return null; end if;
  insert into auction (seller, seller_name, item, slot, r, lvl, price)
    values (auth.uid(), left(p_name, 40), p_item, p_item->>'slot', rr, coalesce((p_item->>'lvl')::int, 1), p_price)
    returning id into i;
  return i;
end; $$;

-- Acheter. Renvoie l'objet si l'achat a réussi, sinon null.
create or replace function public.ah_buy(p_id bigint, p_name text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare it jsonb;
begin
  update auction set buyer = auth.uid(), buyer_name = left(p_name, 40), sold_at = now()
   where id = p_id and buyer is null and not returned and seller <> auth.uid()
     and created_at > now() - interval '3 days'
   returning item into it;
  return it;
end; $$;

-- Retirer une vente : l'objet revient au vendeur.
create or replace function public.ah_cancel(p_id bigint)
returns jsonb language plpgsql security definer set search_path = public as $$
declare it jsonb;
begin
  update auction set returned = true
   where id = p_id and seller = auth.uid() and buyer is null and not returned
   returning item into it;
  return it;
end; $$;

-- Récupérer l'or des ventes (moins 10 %) et les objets invendus après 3 jours.
create or replace function public.ah_collect()
returns jsonb language plpgsql security definer set search_path = public as $$
declare g bigint; its jsonb;
begin
  with s as (update auction set paid = true
              where seller = auth.uid() and buyer is not null and not paid
              returning price)
  select coalesce(sum(price - price / 10), 0) into g from s;
  with b as (update auction set returned = true
              where seller = auth.uid() and buyer is null and not returned
                and created_at <= now() - interval '3 days'
              returning item)
  select coalesce(jsonb_agg(item), '[]'::jsonb) into its from b;
  delete from auction where (paid or returned) and created_at < now() - interval '30 days';
  return jsonb_build_object('gold', g, 'items', its);
end; $$;

grant execute on function public.ah_list(jsonb, int, text), public.ah_buy(bigint, text), public.ah_cancel(bigint), public.ah_collect() to authenticated;
