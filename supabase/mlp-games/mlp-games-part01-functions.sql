-- My Pretty Pulls: My Little Pony games, part 1 of 17: game functions
-- Run the parts in order (1, 2, 3 …) in the Supabase SQL editor. Safe to run again.
-- Adds 'mlp' to Daily Trivia. Winx Club and KPop Demon Hunters puzzles are unchanged.
-- My Little Pony puzzle #1 is Dec 1, 2026.

-- Which kind of box a card comes in, when it only comes in one kind (null for cards shared across kinds, and promos)
create or replace function public.mlp_line(e text[]) returns text language sql immutable as $$
  select case when e <@ array['me1','me2','me3','me4'] then 'Moon Edition'
              when e <@ array['rb1','rb2'] then 'Rainbow Edition'
              when e <@ array['fm1','fm2','fm3','fm4'] then 'Fun Moments Edition'
              when e <@ array['st1'] then 'Star Edition' end;
$$;

create or replace function public.sp_number(d date, f text) returns int language sql immutable as $$
  select d - case when f = 'kpdh' then date '2026-11-09' when f = 'mlp' then date '2026-11-30' else date '2026-11-05' end;
$$;

create or replace function public.tr_build(d date, i int, f text) returns json
language plpgsql stable security definer set search_path = public as $$
declare n int := d - date '2026-11-05'; seed text := (select seed from game_config); qn trivia_questions;
  c game_cards; kind text; opts text[]; ans text; prompt text; fact text; diff text; k int; h1 int; h2 int; extra json;
  hs int := ('x' || substr(md5(seed || d::text || 'slots' || case when f = 'winx' then '' else f end), 1, 6))::bit(24)::int;
  w1 int; w2 int; j int; kinds text[]; today_card text := sp_card_for(d, f);
begin
  if i not between 0 and 4 then raise exception 'Bad question'; end if;
  if f = 'winx' and d < date '2026-11-10' then return tr_build_v1(d, i); end if;
  if f = 'kpdh' then kinds := array['rar','char','box','zoom','odd']; n := d - date '2026-11-09';
  elsif f = 'mlp' then kinds := array['rar','char','box','zoom','odd']; n := d - date '2026-11-30';
  else kinds := array['rar','char','box','zoom','odd','trans']; end if;
  w1 := hs % 5; w2 := (w1 + 1 + (hs / 5) % 4) % 5;
  if i in (w1, w2) then
    select count(*) into k from trivia_questions where active and fr = f;
    if k = 0 then raise exception 'No questions loaded'; end if;
    select * into qn from trivia_questions where active and fr = f
      order by md5(id::text || seed || 'tq') offset ((2 * n + case when i = least(w1, w2) then 0 else 1 end) % k) limit 1;
    prompt := qn.question; ans := qn.answer; fact := qn.fact; diff := qn.difficulty; kind := 'q';
    opts := array_append(qn.wrong, qn.answer);
  else
    j := (select count(*) from generate_series(0, i - 1) x where x not in (w1, w2));
    kind := (select kk from unnest(kinds) kk order by md5(kk || seed || d::text || 'kinds' || case when f = 'winx' then '' else f end) offset j limit 1);
    select g.* into c from game_cards g
      where g.fr = f and exists (select 1 from game_mosaics m where m.uid = g.uid) and g.uid <> today_card
        and (kind <> 'char' or (g.main is not null and cardinality(g.appears) = 1))
        and (kind <> 'box' or f <> 'mlp' or mlp_line(g.editions) is not null)
        and (kind <> 'trans' or (g.transformation is not null and g.transformation not like 'No transformation%'
             and g.appears && array['Bloom','Stella','Flora','Musa','Tecna','Aisha']))
      order by md5(g.uid || seed || d::text || 'tc' || j::text) limit 1;
    if c.uid is null then
      kind := 'box';
      select g.* into c from game_cards g where g.fr = f and exists (select 1 from game_mosaics m where m.uid = g.uid) and g.uid <> today_card
        and (f <> 'mlp' or mlp_line(g.editions) is not null)
        order by md5(g.uid || seed || d::text || 'tc' || j::text) limit 1;
    end if;
    h1 := ('x' || substr(md5(c.uid || seed || d::text || 'h1'), 1, 6))::bit(24)::int;
    h2 := ('x' || substr(md5(c.uid || seed || d::text || 'h2'), 1, 6))::bit(24)::int;
    diff := 'Card'; fact := c.num;
    if kind = 'rar' then
      prompt := 'What rarity is this card?'; ans := c.rar;
      opts := array_append(array(select r from (select distinct rar r from game_cards where fr = f and rar <> c.rar and (f = 'winx' or rar <> 'PR')) x
                order by md5(r || seed || d::text || i::text) limit 3), c.rar);
    elsif kind = 'char' then
      prompt := 'Who''s on this blurry card?'; ans := c.main;
      opts := array_append(array(select m from (select distinct main m from game_cards where fr = f and main is not null and main <> c.main and cardinality(appears) = 1) x
                order by md5(m || seed || d::text || i::text) limit 3), c.main);
    elsif kind = 'trans' then
      prompt := 'What transformation is shown on this card?'; ans := c.transformation;
      opts := array_append(array(select t from (
                select distinct transformation t from game_cards where fr = 'winx' and transformation is not null and transformation not like 'No transformation%'
                union select unnest(array['Charmix','Harmonix','Bloomix','Mythix','Butterflix'])) x
                where t <> c.transformation order by md5(t || seed || d::text || i::text) limit 3), c.transformation);
    elsif kind = 'zoom' then
      prompt := 'Which card is this close-up from?'; ans := c.uid;
      opts := array_append(array(select g2.uid from game_cards g2
                where g2.fr = f and g2.uid <> c.uid and exists (select 1 from game_mosaics m where m.uid = g2.uid)
                order by (g2.rar <> c.rar), md5(g2.uid || seed || d::text || i::text) limit 3), c.uid);
      extra := json_build_object('zx', 25 + h1 % 51, 'zy', 22 + h2 % 50);
    elsif kind = 'odd' then
      prompt := 'What''s wrong with this card?';
      k := h1 % 4;
      ans := (array['It''s mirrored','The colors are wrong','Two pieces are swapped','Nothing, it''s right'])[k + 1];
      opts := array['It''s mirrored','The colors are wrong','Two pieces are swapped','Nothing, it''s right'];
      extra := json_build_object('fx', (array['m','h','s','n'])[k + 1], 'a', h2 % 9, 'b', (h2 % 9 + 1 + (h1 / 4) % 8) % 9, 'hue', 110 + h2 % 140);
    elsif f = 'mlp' then
      prompt := 'Which kind of box can you pull this card from?';
      ans := mlp_line(c.editions);
      opts := array['Moon Edition','Rainbow Edition','Fun Moments Edition','Star Edition'];
    elsif f = 'kpdh' then
      prompt := 'Which box can you pull this card from?';
      ans := case when 'm1' = any(c.editions) then 'Special Mini Edition'
                  when c.editions && array['c1','c2'] and c.editions && array['e1','e2'] then 'Both Classic and Energy'
                  when c.editions && array['c1','c2'] then 'Classic Edition only'
                  when c.editions && array['e1','e2'] then 'Energy Edition only' else 'Promo card' end;
      opts := array['Classic Edition only','Energy Edition only','Both Classic and Energy','Special Mini Edition'];
    else
      prompt := 'Which box can you pull this card from?';
      ans := case when 'promo' = any(c.editions) then 'Promo card'
                  when 'daily' = any(c.editions) and 'magic' = any(c.editions) then 'Both Daily and Magic'
                  when 'daily' = any(c.editions) then 'Daily Edition only' else 'Magic Edition only' end;
      opts := array['Daily Edition only','Magic Edition only','Both Daily and Magic','Promo card'];
    end if;
  end if;
  opts := array(select o from unnest(opts) o order by md5(o || seed || d::text || i::text || 'shuffle'));
  return json_build_object('i', i, 'kind', kind, 'difficulty', diff, 'question', prompt, 'options', opts,
    'card', case when kind <> 'q' then c.uid end, 'answer', ans, 'fact', fact, 'extra', extra);
end $$;
revoke all on function public.tr_build(date, int, text) from public, anon, authenticated;

create or replace function public.tr_state_for(f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); p trivia_plays; uid uuid := auth.uid();
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  if uid is not null then select * into p from trivia_plays where user_id = uid and day = d and fr = f; end if;
  return json_build_object('day', d, 'number', sp_number(d, f), 'fr', f,
    'answers', coalesce(p.answers, '[]'::jsonb), 'finished', coalesce(p.finished, false),
    'score', coalesce(p.score, 0), 'sparkles', coalesce(p.sparkles, 0),
    'total', case when uid is null then 0 else tr_total(uid) end);
end $$;

create or replace function public.tr_get_for(i int, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); uid uuid := auth.uid(); p trivia_plays; q json; left_s numeric := 20;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  q := tr_build(d, i, f);
  if uid is not null then
    insert into trivia_plays (user_id, day, fr) values (uid, d, f) on conflict do nothing;
    select * into p from trivia_plays where user_id = uid and day = d and fr = f for update;
    if p.finished then return json_build_object('error', 'finished'); end if;
    if i <> jsonb_array_length(p.answers) then return json_build_object('error', 'order'); end if;
    if p.served_i is distinct from i then
      update trivia_plays set served_i = i, served_at = now() where user_id = uid and day = d and fr = f;
    else
      left_s := greatest(0, 20 - extract(epoch from now() - p.served_at));
    end if;
  end if;
  return json_build_object('i', i, 'kind', q->>'kind', 'difficulty', q->>'difficulty', 'question', q->>'question',
    'options', q->'options', 'card', case when q->>'kind' <> 'char' then q->>'card' end, 'extra', q->'extra',
    'peek', case when q->>'kind' = 'char' then (select json_build_object('w', m.w, 'h', m.h, 'px', m.px) from game_mosaics m where m.uid = q->>'card' and m.level = 3) end,
    'seconds', round(left_s, 1));
end $$;

create or replace function public.tr_answer_for(i int, choice text, f text) returns json language plpgsql security definer set search_path = public as $$
declare d date := sp_today(); uid uuid := auth.uid(); p trivia_plays; q json; ok boolean; done boolean := false; sc int; sp int := 0;
begin
  if f not in ('winx','kpdh','mlp') then raise exception 'Unknown game'; end if;
  q := tr_build(d, i, f);
  ok := coalesce(choice, '') = q->>'answer';
  if uid is not null then
    select * into p from trivia_plays where user_id = uid and day = d and fr = f for update;
    if p.user_id is null or p.finished then return json_build_object('error', 'finished'); end if;
    if i <> jsonb_array_length(p.answers) or p.served_i is distinct from i then return json_build_object('error', 'order'); end if;
    if now() - p.served_at > interval '23 seconds' then ok := false; end if;
    sc := p.score + case when ok then 1 else 0 end;
    done := i = 4;
    if done then sp := sc + case when sc = 5 then 2 else 0 end; end if;
    update trivia_plays set answers = answers || jsonb_build_array(jsonb_build_object('c', coalesce(choice, ''), 'ok', ok)),
      score = sc, served_i = null, finished = done, sparkles = sp, finished_at = case when done then now() end
      where user_id = uid and day = d and fr = f;
  end if;
  return json_build_object('correct', ok, 'answer', q->>'answer', 'fact', q->>'fact', 'card', q->>'card', 'finished', done,
    'score', sc, 'sparkles', sp, 'total', case when uid is null then 0 else tr_total(uid) end);
end $$;

grant execute on function public.sp_number(date, text), public.tr_state_for(text), public.tr_get_for(int, text), public.tr_answer_for(int, text, text) to anon, authenticated;
