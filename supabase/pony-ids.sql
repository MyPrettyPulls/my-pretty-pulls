-- My Pretty Pulls · "Identify a pony" (My Little Pony card windows)
-- Run once in Supabase > SQL Editor. Safe to run again.
--
-- Collectors send a pony name and/or description for a card, with an optional pin on the card picture.
-- Kinsey reviews them at /pony-review. "Add to card" shows the name on that card for everyone.

-- ---------- Site admins (who can open /pony-review) ----------
create table if not exists public.site_admins (
  user_id uuid primary key references auth.users(id) on delete cascade
);
alter table public.site_admins enable row level security;  -- no policies: only the functions below read it

-- Kinsey's account. Adds whichever of these emails has a My Pretty Pulls account.
insert into public.site_admins (user_id)
  select id from auth.users where lower(email) in ('myprettypulls@gmail.com', 'sipsandstorylines@gmail.com')
on conflict do nothing;

create or replace function public.is_site_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from site_admins where user_id = auth.uid());
$$;
grant execute on function public.is_site_admin() to anon, authenticated;

-- ---------- Submissions ----------
create table if not exists public.pony_ids (
  id          bigint generated always as identity primary key,
  created_at  timestamptz not null default now(),
  card_uid    text not null,
  card_num    text not null,
  card_name   text,
  pony_name   text,
  features    text,
  pin_x       real check (pin_x between 0 and 100),
  pin_y       real check (pin_y between 0 and 100),
  email       text,
  user_id     uuid references auth.users(id) on delete set null,
  ip          text,
  status      text not null default 'new' check (status in ('new', 'added', 'rejected')),
  final_name  text,
  reviewed_at timestamptz
);
create index if not exists pony_ids_status on public.pony_ids (status, created_at desc);
alter table public.pony_ids enable row level security;  -- no policies: everything goes through the functions below

-- Send a pony ID (anyone, signed in or not). Max 20 a day per person.
create or replace function public.submit_pony_id(card_uid text, card_num text, card_name text, pony_name text,
  features text, pin_x real default null, pin_y real default null, email text default null)
returns json language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); addr text; recent int;
  nm text := left(nullif(trim(submit_pony_id.pony_name), ''), 80);
  ft text := left(nullif(trim(submit_pony_id.features), ''), 600);
begin
  if coalesce(length(nm), 0) < 2 and coalesce(length(ft), 0) < 5 then return json_build_object('error', 'empty'); end if;
  if coalesce(length(submit_pony_id.card_uid), 0) not between 3 and 60 then return json_build_object('error', 'card'); end if;
  begin
    addr := split_part(current_setting('request.headers', true)::json->>'x-forwarded-for', ',', 1);
  exception when others then addr := null;
  end;
  select count(*) into recent from pony_ids p
    where p.created_at > now() - interval '1 day'
      and ((uid is not null and p.user_id = uid) or (addr is not null and addr <> '' and p.ip = addr));
  if recent >= 20 then return json_build_object('error', 'too_many'); end if;
  insert into pony_ids (card_uid, card_num, card_name, pony_name, features, pin_x, pin_y, email, user_id, ip)
  values (submit_pony_id.card_uid, left(submit_pony_id.card_num, 40), left(submit_pony_id.card_name, 120), nm, ft,
    case when submit_pony_id.pin_x between 0 and 100 and submit_pony_id.pin_y between 0 and 100 then submit_pony_id.pin_x end,
    case when submit_pony_id.pin_x between 0 and 100 and submit_pony_id.pin_y between 0 and 100 then submit_pony_id.pin_y end,
    left(nullif(trim(submit_pony_id.email), ''), 200), uid, nullif(addr, ''));
  return json_build_object('ok', true);
end $$;
grant execute on function public.submit_pony_id(text, text, text, text, text, real, real, text) to anon, authenticated;

-- Ponies Kinsey added: shown on the cards for everyone (names only, nothing about who sent them)
create or replace function public.pony_ids_added()
returns table (card_uid text, pony_name text)
language sql stable security definer set search_path = public as $$
  select distinct p.card_uid, p.final_name from pony_ids p where p.status = 'added' and p.final_name is not null;
$$;
grant execute on function public.pony_ids_added() to anon, authenticated;

-- Kinsey's review queue (admins only). st = 'new', 'added' or 'rejected'.
create or replace function public.pony_id_queue(st text)
returns table (id bigint, created_at timestamptz, card_uid text, card_num text, card_name text, pony_name text, features text,
  pin_x real, pin_y real, email text, username text, status text, final_name text)
language plpgsql stable security definer set search_path = public as $$
begin
  if not is_site_admin() then return; end if;
  return query
    select p.id, p.created_at, p.card_uid, p.card_num, p.card_name, p.pony_name, p.features, p.pin_x, p.pin_y, p.email,
           pr.username, p.status, p.final_name
    from pony_ids p left join profiles pr on pr.id = p.user_id
    where p.status = st
    order by case when st = 'new' then p.created_at end asc, p.reviewed_at desc nulls last, p.created_at desc
    limit 300;
end $$;
grant execute on function public.pony_id_queue(text) to authenticated;

-- Add to card / Not right / Move back to New (admins only)
create or replace function public.review_pony_id(sub_id bigint, decision text, name text default null)
returns json language plpgsql security definer set search_path = public as $$
declare r pony_ids;
begin
  if not is_site_admin() then return json_build_object('error', 'not_admin'); end if;
  if decision not in ('new', 'added', 'rejected') then return json_build_object('error', 'decision'); end if;
  if decision = 'added' and coalesce(length(trim(name)), 0) < 2 then return json_build_object('error', 'name'); end if;
  select * into r from pony_ids where id = sub_id;
  if not found then return json_build_object('error', 'missing'); end if;
  update pony_ids set status = decision,
    final_name = case when decision = 'added' then left(trim(name), 80) else null end,
    reviewed_at = case when decision = 'new' then null else now() end
  where id = sub_id;
  return json_build_object('ok', true, 'card_uid', r.card_uid,
    'removed', case when r.status = 'added' and decision <> 'added' then r.final_name end);
end $$;
grant execute on function public.review_pony_id(bigint, text, text) to authenticated;
