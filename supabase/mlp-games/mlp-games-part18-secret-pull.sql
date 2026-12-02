-- My Pretty Pulls: My Little Pony games, part 18: Guess the Secret Pull
-- Run after parts 1-17 (the card list and blurry previews are already in). Safe to run again.
-- Adds My Little Pony questions (Moon / Rainbow / Fun Moments / Star, exact box, pony groups) and lets the
-- Secret Pull functions take 'mlp'. Winx Club and KPop Demon Hunters puzzles are unchanged.

create or replace function public.sp_check(card text, q text) returns boolean language plpgsql stable security definer set search_path = public as $$
declare c game_cards; parts text[] := string_to_array(q, ':');
begin
  select * into c from game_cards where uid = card;
  case parts[1]
    when 'ed'   then return parts[2] = any(c.editions);
    -- KPop: which series, and which line (Classic or Energy), without naming one exact box
    when 'ser'  then return c.editions && (case parts[2] when '1' then array['c1','e1','m1'] when '2' then array['c2','e2'] else array[]::text[] end);
    when 'line' then return c.editions && (case parts[2] when 'classic' then array['c1','c2'] when 'energy' then array['e1','e2'] else array[]::text[] end);
    when 'rar'  then return c.rar = parts[2];
    when 'hit'  then
      if c.fr = 'mlp' then return c.rar not in ('R','SPR','SR','N','NP','BASE','ST','PR'); end if;
      return c.rar not in ('R','QR','SR','PR');
    -- My Little Pony: which kind of box (Moon, Rainbow, Fun Moments, Star)
    when 'mline' then return c.editions && (case parts[2] when 'moon' then array['me1','me2','me3','me4'] when 'rainbow' then array['rb1','rb2']
      when 'fun' then array['fm1','fm2','fm3','fm4'] when 'star' then array['st1'] else array[]::text[] end);
    when 'solo' then return c.main is not null and cardinality(c.appears) = 1;
    when 'char' then return parts[2] = any(c.appears);
    when 'grp'  then
      if c.fr = 'mlp' then
        return c.appears && (case parts[2]
          when 'Mane 6' then array['Twilight Sparkle','Pinkie Pie','Rainbow Dash','Rarity','Fluttershy','Applejack']
          when 'Royals' then array['Princess Celestia','Princess Luna','Princess Cadance','Princess Skystar','Shining Armor','Flurry Heart','Prince Blueblood','Princess Amore']
          when 'Crusaders' then array['Apple Bloom','Sweetie Belle','Scootaloo','Babs Seed']
          when 'Friends' then array['Spike','Starlight Glimmer','Trixie','Sunburst','Sunset Shimmer','Discord','Zecora','Maud Pie','Limestone Pie','Marble Pie','Igneous Rock Pie','Cloudy Quartz','Big McIntosh','Granny Smith','Pear Butter','Twilight Velvet','Night Light','Cheese Sandwich','Mrs. Cup Cake','Mr. Carrot Cake']
          when 'Wonderbolts' then array['Spitfire','Soarin','Fleetfoot','Thunderlane','Vapor Trail','Sky Stinger']
          when 'Student Six' then array['Sandbar','Gallus','Smolder','Yona','Ocellus','Silverstream']
          when 'Pillars' then array['Star Swirl','Somnambula','Flash Magnus','Mage Meadowbrook','Mistmane','Rockhoof','Stygian']
          when 'Villains' then array['Nightmare Moon','Queen Chrysalis','King Sombra','Lord Tirek','Cozy Glow','Smooze']
          when 'Pets' then array['Angel','Winona','Opalescence','Gummy','Tank','Owlowiscious','Breezies','Parasprite','Cockatrice','Jackalope','Manticore','Pigasus','Hydra','Sphinx','Tri-horned Bunyip','Bloofy','Puckwudgie','Fruit Bat','Orthros']
          when 'Everypony' then array['DJ Pon-3','Octavia','Muffins','Lyra Heartstrings','Sweetie Drops','Doctor Whooves','Cheerilee','Nurse Redheart','Cherry Jubilee','Daring Do','Mayor Mare','Countess Coloratura','Songbird Serenade','Coco Pommel','Diamond Tiara','Silver Spoon','Moon Dancer','Twinkleshine','Lemon Hearts','Minuette','Sugar Belle','Bulk Biceps','Iron Will','Steven Magnet','Pizzelle','Ms. Harshwhinny','Peachbottom','Suri Polomare','Zipporwhill','Dr. Caballeron','Lily Valley','Daisy','Junebug','Toola Roola','Coconut Cream','Inky Rose','Sunny Daze','Peachy Pie','Randolph','Fleur de Lis','Trouble Shoes','Mr. Stripes','Plaid Stripes','Night Glider','Party Favor','Double Diamond','Snips','Snails','Gabriella','Prim Hemline','Hoity Toity','Photo Finish','Sapphire Shores','Fancy Pants','Svengallop','Tree Hugger','Sassy Saddles','Zephyr Breeze','Twist','Pipsqueak','Prince Rutherford','Little Strongheart','Calamity Mane','Ember','Garble','Snowfall Frost','Spoiled Rich','Lightning Dust','Bow Hothoof','Windy Whistles','Rose','Blossomforth','Angel Wings','Sheriff Silver Star','Quibble Pants','Auntie Applesauce','Bright Mac','Autumn Blaze','Aunt Orange','Uncle Orange','Pumpkin Cake','Pound Cake','Apple Strudel','Hayseed Turnip Truck','Matilda','Strawberry Sunrise','Golden Harvest','Saffron Masala','Coriander Cumin','Braeburn','Gladmane','Tender Taps','Leigh Stride','Bracer Britches','Charcoal','Chelsea Porcelain','Clump','Dinky Doo','Dusty Pages','Fizzle','Fume','Gary Coronet','Gilda','Goldie Delicious','Grampa Griff','Ice Mirror','Kyrippos II','Little Red','Lucy Clover','Ma Hooffield','Mr. Waddle','Peachy Sweet','Phantom Flitter','Piña Colada','Play Write','Pokey Pierce','Rainbowshine','Rolling Thunder','Rusty Tenure','Sans Smirk','Scalio','Seedsman Hooffield','Short Fuse','Silver Zoom','Snake','Sprig Hooffield','Sprinkle Medley','Sunshower','Tight Ship','Toe-Tapper','Torch Song','Tornado Bolt','Vex']
          else array[]::text[] end);
      end if;
      if c.fr = 'kpdh' then
        return c.appears && (case parts[2]
          when 'HUNTR/X' then array['Rumi','Mira','Zoey']
          when 'Saja Boys' then array['Jinu','Abby','Baby','Mystery','Romance']
          when 'Other' then array['Celine','Bobby','Healer Han','Derpy','Sussie','Demons','Fans']
          else array[]::text[] end);
      end if;
      return c.appears && (case parts[2]
        when 'Winx' then array['Bloom','Stella','Flora','Musa','Tecna','Aisha']
        when 'Specialists' then array['Sky','Brandon','Helia','Riven','Timmy','Nabu']
        when 'Trix' then array['Icy','Darcy','Stormy']
        when 'Pets' then array['Kiko','Milly','Belle','Coco','Pepe','Ginger','Chicko']
        when 'Special guests' then array['Zara Larsson']
        else array[]::text[] end);
    when 'gt'   then return c.n > parts[2]::int;
    else raise exception 'Unknown question';
  end case;
end $$;
revoke all on function public.sp_check(text, text) from public, anon, authenticated;

create or replace function public.sp_state_for(f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); p secret_pull_plays; uid uuid := auth.uid();
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if uid is not null then select * into p from secret_pull_plays where user_id = uid and day = d and fr = f; end if;
  return json_build_object(
    'day', d, 'number', sp_number(d, f), 'fr', f,
    'log', coalesce(p.log, '[]'::jsonb), 'used', coalesce(p.used, 0),
    'finished', coalesce(p.finished, false), 'solved', coalesce(p.solved, false), 'points', coalesce(p.points, 0),
    'card', case when p.finished then sp_card_for(d, f) end,
    'streak', case when uid is null then 0 else sp_streak(uid, f) end,
    'total', case when uid is null then 0 else tr_total(uid) end);
end $$;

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
    if p.used >= 8 then return json_build_object('error', 'no_tries'); end if;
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
  over := ok or p.used >= 8;
  update secret_pull_plays set
      used = case when ok or p.used >= 8 then used else used + 1 end,
      log = log || jsonb_build_array(jsonb_build_object('g', guess, 'a', ok)),
      solved = ok, finished = over, points = sp_points(p.used, ok),
      finished_at = case when over then now() end
    where user_id = uid and day = d and fr = f;
  return json_build_object('correct', ok, 'finished', over, 'card', case when over then card end, 'points', sp_points(p.used, ok));
end $$;

create or replace function public.sp_reveal_for(f text) returns text language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); p secret_pull_plays;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if auth.uid() is null then return sp_card_for(d, f); end if;
  select * into p from secret_pull_plays where user_id = auth.uid() and day = d and fr = f;
  if coalesce(p.finished, false) then return sp_card_for(d, f); end if;
  return null;
end $$;

create or replace function public.sp_peek_for(used_count int, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); u int := used_count; lv int; m game_mosaics;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if auth.uid() is not null then select coalesce(max(used), 0) into u from secret_pull_plays where user_id = auth.uid() and day = d and fr = f; end if;
  lv := case when u >= 6 then 3 when u >= 4 then 2 when u >= 2 then 1 else 0 end;
  if lv = 0 then return null; end if;
  select * into m from game_mosaics where uid = sp_card_for(d, f) and level = lv;
  return json_build_object('level', lv, 'w', m.w, 'h', m.h, 'px', m.px);
end $$;

grant execute on function public.sp_state_for(text), public.sp_ask_for(text, text), public.sp_guess_for(text, text),
  public.sp_reveal_for(text), public.sp_peek_for(int, text) to anon, authenticated;
