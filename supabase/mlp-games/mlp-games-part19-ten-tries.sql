-- My Pretty Pulls: My Little Pony games, part 19: 10 tries for My Little Pony Secret Pull
-- Run after part 18. Safe to run again. Winx Club and KPop Demon Hunters keep 8 tries.
-- My Little Pony: 10 tries, the mystery card gets clearer after 3, 6 and 8 tries. Sparkles stay the same
-- as the other games (10, minus 1 per try used, at least 2).

create or replace function public.sp_max_tries(f text) returns int language sql immutable as $$
  select case when f = 'mlp' then 10 else 8 end;
$$;

create or replace function public.sp_ask_for(q text, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); card text; uid uuid := auth.uid(); p secret_pull_plays; ans boolean;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if f = 'mlp' then
    if q !~ '^(ed:(me[1-4]|rb[12]|fm[1-4]|st1|promo)|mline:(moon|rainbow|fun|star)|rar:[A-Z]{1,5}|hit|solo|char:.{2,40}|grp:[A-Za-z0-9 &]{2,30}|gt:[0-9]{1,3})$' then raise exception 'Unknown question'; end if;
  elsif q !~ '^(ed:(daily|magic|promo|c1|e1|m1|c2|e2)|ser:[12]|line:(classic|energy)|rar:[A-Z]{1,4}|hit|solo|char:[A-Za-z .''-]{2,30}|grp:[A-Za-z /&]{2,30}|gt:[0-9]{1,3})$' then raise exception 'Unknown question'; end if;
  card := sp_card_for(d, f);
  ans := sp_check(card, q);
  if uid is not null then
    insert into secret_pull_plays (user_id, day, fr) values (uid, d, f) on conflict do nothing;
    select * into p from secret_pull_plays where user_id = uid and day = d and fr = f for update;
    if p.finished then return json_build_object('error', 'finished'); end if;
    if p.used >= sp_max_tries(f) then return json_build_object('error', 'no_tries'); end if;
    update secret_pull_plays set used = used + 1, log = log || jsonb_build_array(jsonb_build_object('q', q, 'a', ans))
      where user_id = uid and day = d and fr = f;
  end if;
  return json_build_object('answer', ans);
end $$;

create or replace function public.sp_guess_for(guess text, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); card text; uid uuid := auth.uid(); p secret_pull_plays; ok boolean; over boolean;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  card := sp_card_for(d, f); ok := (guess = card);
  if uid is null then
    return json_build_object('correct', ok, 'card', case when ok then card end);
  end if;
  insert into secret_pull_plays (user_id, day, fr) values (uid, d, f) on conflict do nothing;
  select * into p from secret_pull_plays where user_id = uid and day = d and fr = f for update;
  if p.finished then return json_build_object('error', 'finished'); end if;
  over := ok or p.used >= sp_max_tries(f);
  update secret_pull_plays set
      used = case when ok or p.used >= sp_max_tries(f) then used else used + 1 end,
      log = log || jsonb_build_array(jsonb_build_object('g', guess, 'a', ok)),
      solved = ok, finished = over, points = sp_points(p.used, ok),
      finished_at = case when over then now() end
    where user_id = uid and day = d and fr = f;
  return json_build_object('correct', ok, 'finished', over, 'card', case when over then card end, 'points', sp_points(p.used, ok));
end $$;

create or replace function public.sp_peek_for(used_count int, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); u int := used_count; lv int; m game_mosaics;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if auth.uid() is not null then select coalesce(max(used), 0) into u from secret_pull_plays where user_id = auth.uid() and day = d and fr = f; end if;
  lv := case when f = 'mlp' then (case when u >= 8 then 3 when u >= 6 then 2 when u >= 3 then 1 else 0 end)
             else (case when u >= 6 then 3 when u >= 4 then 2 when u >= 2 then 1 else 0 end) end;
  if lv = 0 then return null; end if;
  select * into m from game_mosaics where uid = sp_card_for(d, f) and level = lv;
  return json_build_object('level', lv, 'w', m.w, 'h', m.h, 'px', m.px);
end $$;

grant execute on function public.sp_ask_for(text, text), public.sp_guess_for(text, text), public.sp_peek_for(int, text) to anon, authenticated;

-- So Kinsey can test it again today: clears today's My Little Pony Secret Pull for the site admin account only
delete from public.secret_pull_plays where fr = 'mlp' and day = sp_today() and user_id in (select user_id from public.site_admins);
