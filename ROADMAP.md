# My Pretty Pulls: plans agreed with Kinsey

## Backgrounds
- Each franchise page has its own full background. Winx Club = soft rainbow glitter, fine glitter, twinkling stars, shooting-star shimmers (done).
  KPop Demon Hunters = dusk-stage sky with glowing, patterned light lines that drift and pulse (done, on /kpop-demon-hunters).
- Combined "My collection" page (build when KPop Demon Hunters is added):
  - Starts from a soft neutral shimmer. A brand-new account with no cards sees only that.
  - Each franchise adds its signature layer only once the person owns at least 1 card from it
    (Winx: rainbow glitter + shooting stars; KPDH: glowing patterned light lines, inspired by the show's style,
    not a copy of Rumi's markings; MLP: pastel Equestria sky, puffy clouds, rainbow trails). Layers stack as more franchises are collected.

## Later
- Sparkle Store (button says "Coming soon"; what Sparkles buy is undecided).
- eBay prices, card backs.

## KPop Demon Hunters (added Nov 2026)
- Page: /kpop-demon-hunters. 399 cards: Series 1 Classic + Energy (KPDH01, 170), Special Mini Edition (KPDHM01, 41), Series 2 Classic + Energy (KPDH02, 178), 10 promos.
- KAYOU products on the page: tiles (picture + name) for every card product and the merch line; tap one for details.
  Product photos live in products/<id>.webp (listed in PROD_IMGS); per-style photos are products/<id>-<n>.webp (STYLE_IMGS).
  Still drawn: Costco box, Laser Ticket, promo cards.
- Winx Costume Party (WCP01, Nov 11 2026): real numbers and names in (CPCARDS), plus PR-001..003. Pictures (Dec 1): cut from the card chart image on KAYOU's online store product page (about 226 px wide; -l is 1.6x), FR keychain cards with the pink background removed; PR-001..003 straightened from the store's promo photo. Product window gallery: 4-pack box, 36-pack box, the 3 promos, online-store card frame gift (products/winx-mini-1-g1..g4).
- To do: confirm Series 2 card numbers once collectors list them (marked "not confirmed" for now); add card pictures (none yet, cards show colour placeholders);
  KPDH on profiles shows in the card grid, but profile stats and the games are still Winx only.

## Standard for every collection page (Winx, KPDH, and every new IP)
- Products guide: a closed-by-default panel "Every <IP> product from KAYOU". Opens to picture tiles in two groups,
  Cards and Merchandise; each tile opens a details window (headings + bullet lists) with a link to the product's
  KAYOU page and a source credit. Set it up with FRANCH.<id>.products (see W_PRODUCTS / K_PRODUCTS).
- Merchandise is trackable per style (product "items"). Saved like cards, as <IP>-M|<product>|<n>.
- Top counters: Everything collected, Cards, Merchandise, Extras to trade, Binder value.
- Card lists: every collection block and every rarity has Hide/Show, plus Hide all / Show all.
  Works in "Every card" and in a single edition. Remembered on the device.
- Winx merch: none from KAYOU yet ("additional collectibles will follow"); add to W_PRODUCTS when it arrives.
- Merchandise is tracked in the collection list (its own "Merchandise" block and tile), per style, like cards.
  Master list: Google Sheet "Kayou Merchandise List" (one tab per IP). Item IDs (last column) must match the site.
- Trade list ("Make a trade list"): needs + extras (+ merch), follows filters and hidden sections, adds public profile link.

## KPop Demon Hunters background (Nov 2026)
- Day: pastel stage with colour-changing rainbow lines (richer colours, thin lines). No sparkles.
- Every 30–90 s it fades into a dark sparkly night for 10–25 s (sparkles + shooting stars), then back. Lines keep changing colour.
- At night in light mode, text sitting straight on the background turns light; panels, cards and buttons keep their colours.
- Profile pages (/profile, /u/name) follow what the person collects: Winx only = Winx sparkles; KPop only = KPop day/night; both = KPop day/night with sparkles always on. Winx collection page keeps its always-on sparkles.
- Reduced-motion users stay on day. Demon-marking experiments were dropped.

## Profiles with more than one collection (Nov 2026)
- Top counters: "Total collection" across every collection the person has started (cards + merch), total items, editions completed, extras. With only one collection the first counter is named after it.
- One panel per started collection (Everything / Cards / Merchandise / Extras + edition tiles + "Open collection"). Collections they haven't started stay hidden. New IPs show up automatically once added to FRANCH.
- "Your collection" grid gets a tab per collection when there's more than one, plus the favourite-character tab.
- Favourite character, profile picture and showcase can come from any collection. Share image uses the combined numbers.
- Still Winx-only: badges.

## KPop Demon Hunters card pictures (Nov 2026)
- Pictures come from KAYOU's set pages. tools/kpdh-kayou-pages.py lists every picture link in page order; tools/kpdh-image-map.json matches each to a card number.
- Kinsey downloads them (save a page of all pictures as "Webpage, Complete", zip the _files folder); files keep KAYOU's names so they can be matched.
- Converted to cards/<number>-s.webp (560px) and -l.webp (1260px max); ◇CR uses "crp" in the file name. Holo Rare GIFs stay animated (K_ANIM, no extra shine).
- Done: all 389 set cards (Series 1, Mini Edition, Series 2). Promos have no pictures on KAYOU's pages yet.
- Laser Tickets: real styles (8 Regular, 8 Special, 2 Secret Saja Boys, 2 Super Secret HUNTR/X) with pictures cut from KAYOU's page.

## KPop card effects (Nov 2026)
- Series 1 Rare (KPDH01-R): holo on the round "story" pictures and LIVE badges; purple (HUNTR/X) frames also holo on the top/bottom bands; pink (Saja Boys) frames' bands are shine only. Masks: cards/<key>-m.webp (holo) and -m2.webp (pink shine), made by tools/kpdh-rare-masks.py.
- A card effect's mask can now be a named file: ["shine","m2"] uses cards/<key>-m2.webp.
- Classic Edition Series 1 (only cards in C1; Kinsey does each collection separately), masks made by tools/kpdh-c1-masks.py:
  QR foil in the card's colours + holographic glitter; SR shiny pop-outs (-m), silver foil top-right square (-m2), shiny black edges (-m3);
  SSR fine holo shimmer over the whole card; HR as is (animated); UR shattered background, gold signature (-m2), silver+holo white outlines (-m3);
  ZR holo on background lines (-m) + demon markings (-m2, ZR-006/008); CR shifting silver shine over the whole card.
- Energy Edition Series 1: QR, SR, SSR, UR, ◇CR, HR same as Classic. New (tools/kpdh-e1-masks.py): SE raised gold shine on frame/lettering (-m) + sparkle in the glow behind the girls (-m2);
  BP shiny shimmer all over; SP rich, saturated colourful foil (shine kept low) on every colour except black/white and dark flat purples (-m); LR sparkly patterned black background (-m) + holo silver details (-m2) + shiny red chains (-m3); TR plain shine.
- Series 2 (Classic + Energy), masks by tools/kpdh-s2-masks.py: SE silver version of GOLDEN (chrome frame -m, sparkle in blue glow -m2); BP silver holo + shine + tiny holo glitter;
  ◇CR holo + fine coloured shine; SP vivid colours + holo (-m); LR holo letters (-m) + sparkles; UR holo/silver on letters, background lines and silver (-m); QR/TR same as Series 1;
  SSR vivid + soft bright foil; SR holo lines + fine sparkles; R holo on the black/silver clapperboard only (-m); ZR fine shimmer + holo silver HUNTR/X lettering (-m); CR fine shimmer + very fine glitter.
  HR (Series 2) not described yet.
- Still to describe: Special Mini Edition. Until then those cards get a plain shine.

## Serial numbers (Nov 2026)
- Serialized cards get a "Serial number" box per copy owned in the card window: KPDH01 SE (/366, birthday numbering), KPDH01 BP (/999), KPDH02 SE, BP, ◇CR (print run not announced, so no "/ out of").
- Saved on the device (localStorage mpp.serials) and, once supabase/card-serials.sql has been run, to the account (table card_serials, private to each person).

## KPop Demon Hunters games (Nov 2026)
- /play and /trivia open a page to pick the Winx Club or KPop Demon Hunters version; /play/winx, /play/kpop-demon-hunters, /trivia/winx, /trivia/kpop-demon-hunters are the games (Winx/KPop switch at the top of each).
- Database: supabase/kpop-games/kpop-games-part1..6.sql, run in order after trivia-no-repeat-kinds.sql (split because the Supabase editor rejects one big file). Adds fr ('winx'/'kpdh') to game_cards, trivia_questions, secret_pull_plays, trivia_plays; KPop cards + blurry previews; *_for(f) functions; old function names stay as the Winx version so the live site keeps working. Winx puzzles are unchanged (checked).
- Sparkles and the leaderboard are shared across all games. Streaks: per game on the game page; overall (either game) on profiles/leaderboard.
- KPop Secret Pull only uses cards with pictures. KPop card trivia kinds: rarity, who's on it, box, close-up, what's wrong (no transformations).
- Trivia questions come from the "Winx Trivia" and "Kpop Trivia" tabs of the card sheet (no fun facts). To update: regenerate with tools/games (trivia_qs.py) and rerun the trivia part (part 6).
- KPop puzzle numbers start at #1 on Nov 10, 2026.

## Profile: favourites per collection, tidier edit window (preview)
- One favourite character per IP (Winx Club, KPop Demon Hunters…). Header shows a chip for each; the favourites panel shows each one's name, have/total bar in their colour, up to 6 owned cards, and "See all" (opens a tab of just that character).
- Edit profile window: About you / Favorites / Avatar / Showcase are fold-up sections; the open ones are remembered. Avatar and showcase pickers can filter by IP.
- Showcase tray at the top of the picker: the 5 chosen cards in order, drag (or arrows) to rearrange, ✕ to remove.
- Needs supabase/profile-favorites.sql (adds profiles.fav_chars). Until it's run, saving still works with one favourite and shows a note.
- Night mode: panels, docs (badges/about/legal), store buttons, chips and footer pills keep dark text; text sitting on the background turns light with a soft dark glow so it stays readable while the background fades.

## Showcase for each collection (preview)
- Profile showcase has a row for each collection (up to 5 cards each), stacked like the favourites panel, so the two columns line up. Single-IP collectors see one row with no label.
- Empty slots say "Pick a favorite pull" and open the showcase section of Edit profile.
- Edit profile: one box per collection with drag / arrows / ✕; the picker numbers cards within their own collection and stops at 5 per collection.
- Arrange mode on the profile works per row (cards can't be dragged between collections).
- Share image mixes cards from each collection (5 total).
- Stored in the same profiles.showcase list. Needs supabase/showcase-per-collection.sql (raises the 5-card limit). Until it's run, saving keeps the first 5 and shows a note.
- KPop Series 2 card numbers checked against printed cards: "not confirmed" notes removed.

## Badges v2: every collection, bigger Shimmer (preview)
- 112 automatic badges (+6 social). Run supabase/badges-v2.sql after the KPop games parts. If badges-setup.sql is ever rerun, rerun badges-v2.sql after it.
- Built by tools/badges/make_badges.py from the site's card list (dump_cards.py → /tmp/carddata.json). Rerun both when cards/merch are added, then rerun the SQL.
- badge_cards = every card + merch item; badge_rules = what each collection badge needs (filters + need_frac/need_count, groups per character or collection). Database awards from it; the Badges page reads it for "You have X / Y".
- Rarity sets per series: Winx Fairy Diary, Costume Party, KPop S1, Special Mini, S2. Shimmer = cards × rarity weight (R/SR/QR/HR 2, SSR/FR/SRP/UR 4, TR/UGR/GP/AR 8, ZR/LR/SP/CR/CRP 15, serialized KPop SE/BP + S2 CRP 60, PR 10), rounded to 5, min 25; old Winx values never lowered.
- Collection %: 50/100/200/500. Editions 150. Costume Party Complete 250.
- General: cards 50/100/250/500, Double Feature, First Merch, On Display, Secret Style (any secret merch), Biggest Fan / Superfan (scaled by the character's card count: 1.5×, 25–150 / 3×, 50–300), Curator, All About Me, time milestones 25/75/200.
- KPop fun: HUNTR/X Forever, Saja Boys Stan, Derpy & Sussie, Costco Haul, Numbered Pull (needs card-serials.sql). Winx: All Six Fairies.
- Games (Sparkles) count either game; new: Hunter's Instinct, Double Duty, Double Perfect, Trivia Champion.
- Existing earners are topped up to the new amounts when the file runs.
- Badges page: each category folds up (Show/Hide, remembered per device in localStorage "mpp.badgeCatsClosed"); a sticky bar of category chips (with earned counts) jumps to a section and opens it; Show all / Hide all. Chips scroll sideways on phones.

## News and Pretty Pull Updates (preview)
- /news (+ /news/<slug>) and /updates (+ /updates/<slug>); menu section "What's new" and footer links. _redirects updated.
- Posts live in content/news.json and content/updates.json (Kinsey sends posts; Claude adds them). Newest first automatically.
- "draft": true posts only show on the preview site (preview.*, localhost) with a Draft label. Remove it to publish.
- News tags: winx, kpdh (one filter per collection, always shown), tcg (Trading card world), potw (Pretty Pull of the Week). The newest potw post is featured at the top; with none, an invite to tag @myprettypulls shows instead.
  potw fields: {handle, platform (tiktok/instagram/youtube), url, photo (content/news/<file>.webp), card}. Get the fan's OK before using their photo.
- Body text: ## heading, - list, **bold**, *italic*, [link](/path or https://), ![caption](image), !![caption](image) for a long sheet (shows the top, tap for full size). "thumb" = news-card picture only; "cover" = top of the post. In updates, "## You asked, we built" and "## Behind the scenes" become callouts; the number of "You asked" items shows as "💬 N ideas from you".
- Drafted history (needs Kinsey's review): Hello (Nov 5, when the site was started), Daily games + Badges (Nov 7), KPop arrives (Nov 9), KPop games + card shine (Nov 10), Profiles + 100 badges (Nov 11). Two draft news posts: Costume Party, KPop Series 2.
- KAYOU product sheets in posts are cut into one picture per section (info, promo, each rarity) in content/news/<post>-<part>.webp, stacked in the post, instead of one long image. Plain ![alt](src) images have no caption.

## KPop characters fix (preview)
- 95 KPop cards (scene/screenshot/album cards whose name isn't a character) had no characters, so the game answered "No" to HUNTR/X etc. K_APPEARS_NUM (by card number) in index.html now lists who's on each; source: tools/games/kpop_appears_fix.py (UNSURE list = for Kinsey to check).
- KPop groups are now HUNTR/X, Saja Boys, Other (Celine, Bobby, Healer Han, Derpy, Sussie + labels "Demons"/"Fans"). K_TAGS keeps the labels out of favorites and "Is ___ on it?".
- Needs supabase/kpop-characters.sql (updates game_cards + badge_cards, new sp_check). kpop-games-part1.sql updated to match.

## Fixes from first user feedback (preview)
- BUG: signed-in binders loaded every public profile's cards too (loadRemote had no user filter; RLS lets anyone read public profiles' cards). New users saw Kinsey's binder and couldn't remove those cards. loadRemote now filters .eq("user_id", uid); loadSerials too (RLS already limited it).
- Freezing: +/− re-rendered the whole page per tap. Now quickCard() updates just that tile (and the detail sheet), and the full render runs once, 700 ms after the last tap (renderSoon). ~98 → 8 ms per tap at 4× CPU slowdown.
- "Reset collection" button in the card toolbar on every collection page (preselects that collection), plus Menu > Account "Reset my collection" (signed in or not). Choose one collection or Everything; type RESET to enable the button. Deletes collection_items (and saved serials) for those cards from the database first, then clears the binder; badges follow via checkBadges.

## Home page (preview)
- "/" is now Home: greeting (or visitor intro), My collections tiles with progress, Latest news preview, Pretty Pull of the Week (or the tag-us invite), Play today (Secret Pull + Trivia with today's status, top-3 weekly leaderboard), Badges + Sparkle Store tiles, Latest update.
- Winx Club moved from "/" to /winx-club (KPop stays /kpop-demon-hunters). Old bookmarks to "/" now open Home.
- /collection ("My collections" in the menu): collectors of one collection go straight to it; two or more (or none) see a picker. Sample/visitor binders count as none.
- _redirects: /winx-club and /collection added. Unknown paths fall back to Home.

## My Little Pony (preview, Nov 14 2026)
- Pull rates for ME3 (March 2026, 24 packs/box) and ME4 (Oct 2026, 12 packs/box) from KAYOU's product pages (Kinsey's screenshots).
- Page: /my-little-pony (menu, home tiles and My collections link to it; _redirects updated). Starts with KAYOU's US Friendship Eternal Cards · Moon Edition Series 1–4: 826 cards (ME1 186, ME2 189, ME3 289 of 290, ME4 162).
- Card numbers and names: collector checklist at data.mlpmerch.com (Kayou card database), checked against KAYOU's rarity counts. Printed numbers keep the level mark (MLPME01-SR-001L2); search also works without it (SR-001). Picture files will leave it off: cards/mlpme01-sr-001-s.webp, ◇ZR = "zrp".
- Each Moon Edition series is its own edition (ME1–ME4), no shared cards. New rarities: ◇ZR Zenith Rare Parallel (ZRP), SC Secret Rare, SGR Super Golden Rare, LSR Limited Super Rare, and SR = Spark Rare for MLP (key SPR, shows as "SR").
- Characters: groups Mane 6, Princesses & royals, Cutie Mark Crusaders, Friends & family, Wonderbolts, Student Six, Pillars of Equestria, Villains, Pets & creatures, Everypony else. "Princess Twilight Sparkle" counts as Twilight Sparkle. 100 scene cards (HR story cards, ZR/SGR/◇ZR scenes) have no characters tagged yet.
- Products guide: Moon Edition 1–4 tiles + a "Trading Card Game · coming soon" group (Starter Decks, Boosters). The card list has a "My Little Pony Trading Card Game · Coming soon" block (Hide/Show) under the Moon Edition series.
- Background: pastel sky, drifting puffy clouds, rainbow trails instead of shooting stars, sparkles on. Profiles: MLP only = MLP sky; KPop + anything = KPop day/night with sparkles.
- To do: more promo cards (KAYOU's pages show no box promos for Moon Edition; overseas-exclusive cards and the Hasbro sweepstakes card left out until Kinsey researches them); tag characters on scene cards; MLP merch; Rainbow, Fun Moments and Star Editions; the TCG; MLP badges (rerun dump_cards.py + make_badges.py + SQL); MLP games.
- MLP promo cards (M_PROMOS): NYCC 2026 jumbo art card that came with the NYCC exclusive My Little Pony: Friendship Is Magic #1 comic. No number from KAYOU yet, so it's MLP-PR-NYCC26 and the card window says so (noNum). Photo of the comic: products/mlp-promos.webp.

## KPop background on phones (Nov 14 2026)
- On phones and tablets (max-width 820px or no hover) the animated, blurred SVG lines stuttered. There, 4 still pictures of the lines (the 4 keyframes of the 28 s loop, colours included, with the day colour boost baked in) fade into each other (.bg-kf, kfade) while the layer drifts. No redrawing while it runs. Computers keep the original moving lines.

## My Little Pony card pictures (Nov 15 2026)
- All 827 Moon Edition pictures from KAYOU's series pages (ME1 series-7zzyc8zq, ME2 series-wusnjcxp, ME3 series-5r09mbdf, ME4 series-0m4ou242). Matched by page order within each rarity; numbers checked with OCR of the printed card numbers and the Mane 6 cards checked by eye.
- Fixes from the pictures: ME3 HR-060 Trixie added (290 cards now); ME2 HR "045-052" are really HR-023 to 030; ME1 and ME2 SGR-004 is Rarity and SGR-005 Fluttershy (KAYOU's own labels have them swapped).
- Download routine that worked: the built-in browser builds a zip of a series page's pictures (with manifest.json), Kinsey clicks the download button (the pane blocks downloads Claude starts), saves to OneDrive/Desktop/My Pretty Pulls; Claude stages the zip. Server HTML has full-size PNGs; swap .png for .webp to get the small versions.
- ME1 pull rates from KAYOU's page: 20:24 packs 3R+1SR+1HR+1SSR+2 HR/SSR/UR/LSR; 4:24 3R+1SR+1HR+1SSR+2 LSR/SGR/SC. Released Sept 2025.

## My Little Pony: Rainbow, Fun Moments and Star Editions (Nov 15 2026, preview)
- Added RB1 (series-mjrrqnhj), RB2 (series-6j45wgxd), FM1 (uwn0xy7l), FM2 (bkh5xfg6), FM3 (rpfua4fi), FM4 (7nthr0lb, out Dec 2026), ST1 (nogr2a7b). Edition counts match KAYOU exactly (146/170/127/136/148/287/105). 1,669 MLP cards total.
- Shared cards: one card per picture, keyed by its printed number; the card lists every box it comes in (editions) and counts once. Built by matching identical pictures across all 11 KAYOU pages plus OCR of the printed numbers (eyeballed where OCR failed).
- Reprints: INT02-x-nnn = MLPME01-x-nnn and INT03 = MLPME02 (same picture, new number), and FME01-SR reprints of ME1 SRs: merged into the Moon card, shown as "Also printed as" and searchable. INT01 (shared by RB1 + FM1) is its own block "Shared cards (INT01)".
- KAYOU's names on these pages are often shifted; names come from the Moon data or from the page where the card sits at its own number. Kinsey's research tab "MLP Cards to Check" in the card sheet is left as is.
- New rarity keys: XR, USR, MTR, TGR, TPR (Transparent Rare, code TR), FUR (Fun Rare, code FR), ST, BASE, N, NP (◇N), SCR, ARP (◇AR), OR. Picture keys turn ◇X into Xp (fme04-crp-003). Pull rates per rarity come from KAYOU's pack lines (M_NEWODDS).

## For later: MLP TCG promos
- Kinsey's source: https://kayoumylittleponycardgame.miraheze.org/wiki/Promotional_cards (TCG only, not Friendship Eternal): FunTCG order promos PR01-06 (Wave 1) and BP02-CR01-06 (Wave 2); event promos MCM London (BP01-CR01-06), BiliBiliWorld (BP03-GR10, BP03-SR13), SDCC 2026 (BP01-CR07-12), NYCC/Pony Day 2026 (TK-01 Treat); Chinese PR07-15, Japanese SD01/BP02 promos; TR01 trial decks. Use when the TCG section is built.

## MLP characters from the card sheet + Identify a pony (Dec 1 2026, preview)
- Characters on every MLP card now come from Kinsey's "MLP All Cards" tab (column "Characters on it"), added to the name-based tagging (M_CAST, 316 cards changed). Spelling fixed on import: Twlight/Twighlight/Twilight Spakle → Twilight Sparkle, Shutterfly → Fluttershy, Scootalooo, Sliverstream, Muad Pie, Apple Jack, Lighting Dust, Glida → Gilda, Snail → Snails, Princess Celestina → Celestia, Spark → Spike, Derpy → Muffins (the site's name for her); "Apple Bloom Sweetie Belle" and "Rainbow Dash Spike" split. 41 new names added (Soarin to Wonderbolts, the rest to Everypony else).
- M_IDHELP: cards Kinsey marked with unidentified ponies ("some": ME1 HR-005, HR-006, HR-016, FM1 N-018 and ◇N-018) get a highlighted "Some ponies on this card haven't been identified yet" box; RB2 BASE-001 to 018 are "none" (scenery cards, no ponies, not counted as untagged).
- Every MLP card window has "🔍 Identify a pony": tap the pony on the card picture (pin, optional), type a name (suggests known characters) and/or describe it, optional email. Max 20 a day per person.
- Database: run supabase/pony-ids.sql once. Tables pony_ids + site_admins (Kinsey's account added by email); functions submit_pony_id, pony_ids_added, pony_id_queue, review_pony_id, is_site_admin.
- /pony-review (menu > Account > "Pony IDs to review", admins only): New / Added / Not added. "Add to card" (name editable first) shows the pony on that card for everyone right away (loaded at page start). To make it permanent, add it to the sheet tab and re-import.

## MLP merchandise (Dec 1 2026, preview)
- The 4 merch products on KAYOU's US My Little Pony page (all Oct 2026), 56 styles: Acrylic Stand Adventure Edition (series-8gse15td, 18 + secret Dawnlight Celestia), Acrylic Stand Fantasy Edition (ysh7t0mu, 16 + 2 secret Friendship), Gel Pen Fantasy Edition (qehxs6c6, 11 + 2 secret), Magic Garden Metal Enamel Magnetic Badge (3zamajbz, 6). Item ids MLP-M|<product>|n, style numbers MLP-M-ASA/ASF/GP/MGB-nn.
- KAYOU names the Fantasy stands only by style type; names come from the art (Cutie Mark Candy, Rollin' with My Bestie, You Pancake My Day, Cutie Crunch Crew, Perfect Matcha). Gel pen secrets aren't named either: seapony Applejack/Rarity/Pinkie Pie (blue) and Twilight/Fluttershy/Rainbow Dash (purple). Princess Skystar added to Princesses & royals.
- Master list: "My Little Pony" tab in the Kayou Merchandise List sheet.
- Pictures: products/mlp-<product>.webp (display box) and products/mlp-<product>-<n>.webp (styles, 300 px tall), from mlp-merch.zip (built in the built-in browser from KAYOU's series pages, webp + manifest.json; Kinsey downloads it to Downloads, Claude stages it).
- Not on KAYOU's US site yet, but US distributors list them for Nov 2026: Magic Garden Glitter Acrylic Card Frame (Art Edition), Acrylic Badge (Dream Seek Edition), Magic Garden Acrylic Charm (Art Edition). Add when KAYOU posts styles. Also the Fun Moments Card Album Collector Box-004 on KAYOU's shop.
- Box pictures (Dec 1): Kinsey's screenshots of KAYOU's MLP page → products/moon-1..4, rainbow-1..2, fun-1..4, star-1 (white background made transparent from the edges). TCG: tcg-starter (3 decks combined) + gallery of the 6 starter decks and the Bonus Pack (tcg-starter-<pony>, tcg-bonus-pack); tcg-boosters (Fantasy Wonderland) + gallery of Fantasy Wonderland, Discord!!!, Nightmare Night, Hearth's Warming Eve (tcg-<name>). Discord!!! added to the boosters text.

## My Little Pony Daily Trivia (Dec 1 2026, preview)
- /trivia/my-little-pony. 100 written questions from Kinsey's "My Little Pony Trivia" spreadsheet (difficulty set by Claude: Easy/Medium/Hard; Q45 reworded, Q58 "younger" → "older brother"). Card questions: rarity, who's on it (blurry), which kind of box (Moon / Rainbow / Fun Moments / Star, only cards found in one kind of box), close-up, what's wrong.
- Puzzle #1 is Dec 1, 2026 (sp_number base 2026-11-30).
- Database: supabase/mlp-games/mlp-games-part01..17.sql in order: functions (mlp_line, tr_* accept 'mlp'), card list (game_cards fr='mlp', 1,675 cards), blurry previews (game_mosaics, all 3 levels, ready for Secret Pull), trivia questions. Tested on a local Postgres copy.
- Front end: GVERS lists which versions each game has. MLP Secret Pull isn't in GVERS.play yet (/play/my-little-pony sends you to /play).
- Next: MLP Secret Pull (sp_check groups and questions for MLP, GVERS.play, picker groups/editions).

## My Little Pony Secret Pull (Dec 1 2026, preview)
- /play/my-little-pony. Uses the MLP game cards and blurry previews from mlp-games parts 2-16. Needs supabase/mlp-games/mlp-games-part18-secret-pull.sql (sp_check: mline:moon/rainbow/fun/star, MLP pony groups, MLP "hit" = rarer than R/SR/◇N/BASE/ST; sp_* functions accept 'mlp'; MLP question pattern allows names with digits/accents).
- Questions: Moon / Rainbow / Fun Moments / Star Edition, promo, exact box (11), rarer than SR, rarity, the 10 pony groups, solo, character, card number above.
- 10 tries for My Little Pony (Winx and KPop keep 8); the picture clears at 3, 6 and 8 tries. Sparkles unchanged (10 minus tries, min 2). Needs mlp-games-part19-ten-tries.sql (sp_max_tries). Part 19 also clears the site admin's MLP Secret Pull for that day so Kinsey can retest.
- Ponies added later from Identify a pony are only on the site's card list, not in game_cards; rerun the card part if a lot get added.

## My Little Pony card shine (Dec 1 2026, preview)
- Moon Edition 1 (Kinsey's descriptions), masks by tools/mlp-me1-masks.py (cards/mlpme01-<rar>-<n>-m.webp):
  SC Secret Rare: gold picture frame + gold foil lines around the characters (the arch), light fine glitter all over.
  SGR: silver holographic outlines (the drawn lines), shimmer in the card's own colours.
  LSR: gold holographic glitter outlines (pony outline, stars, name banner), rainbow shimmer.
  R: holographic star shapes over the whole card (fx/star-shapes.webp, fx-holo-stars). SPR (prints "SR"): star-mask was hit or miss, so now a twinkling holographic starburst overlay (fx/starbursts.webp, fx-holo-bursts).
  HR: same as Winx Club Holo Rare. SSR: holo line work (-m), fine holo shimmer inside the solid dark border (-m2). UR: fine shimmer in the card's own colours over the whole card (eyes included).
- Moon Edition 1 is fully described. The same pictures are reused by shared cards (Fun Moments etc.), so they get the same finish.
- Moon Edition 2 (Kinsey's photos), masks by tools/mlp-me2-masks.py:
  ZRP (Diamond ZR): same as ME1 SC (gold frame + gold lines + light glitter).
  ZR: gold panels/letters (-m), soft holo glitter on the scene (-m2), dark sparkle + stars on the black panels (-m3).
  SC: holo + stars on the textured crystal background only (-m, pony's smooth shapes left clean), holo-screen + shine on edges/gold (-m2).
  SGR: gold glitter on top/bottom bands + gold (-m), holo glitter + fine sheen over the card. LSR: gold foil outlines (-m) + fine shimmer.
  UR, HR, SSR, SR, R: same as Moon Edition 1.
- Moon Edition 3 (Kinsey's photos), masks by tools/mlp-me3-masks.py:
  ◇ZR: matte storybook finish, soft gold on the frame (-m) + light sheen.
  ZR 001-007 (Childhood Memory): gold foil frame/lettering (-m) + fine sparkle over the card. ZR 008-014 (crystal ponies, no photo yet): gold lines (-m) + holo on the crystal ponies (-m2).
  SC: rose-gold frame (-m), rainbow holo over the picture (-m2). SGR: same finish as ME2 (gold frame/trim -m). LSR: same as ME2 (thin gold outlines).
  SSR: gold shifting holographic outline around the pony + signature (-m, long thin gold loops). UR, HR: same as ME1. SR: silver dotted holo (fx-pixel) on the white starburst + gold title (-m, tools/mlp-me4-masks.py) - Kinsey's photo. R: same as ME1.
- Moon Edition 4 (Kinsey's photos), masks by tools/mlp-me4-masks.py:
  ◇ZR: gold outlines over everything (-m). ZR: rainbow holo + sparkle all over, gold lines (-m). SC: shattered-glass holo all over + gold foil (-m).
  SGR: heavy gold foil (-m) + silver sparkle on the pale background (-m2). LSR: gold outline (-m, the pale-yellow line) + rainbow sparkle on the dark space (-m2).
  SSR: heavy glitter over the whole card (silver on white) + gold foil outlines with glitter (-m) + holo on the small outlined treats/stars/gems (-m2). SR: silver dotted holo + disco tiles over the whole panel inside the wavy border, not on the pony or the solid outer border (-m; pony cut out with OpenCV GrabCut seeded with a centre oval; on a few cards part of a pony catches some sparkle). R: sparkly glitter frame around the ID card (-m). UR, HR: same as ME1.
- Rule (Kinsey): the same card in different collections gets the same shine everywhere. fxFor picks the MLP rarity from the picture's file name,
  and MLP_SAME_PIC links 11 Fun Moments SR cards whose files are copies of Moon Edition 1/2 SR pictures. Re-check for copies when new sets are described.
- Other MLP sets still use the old placeholder finishes until Kinsey describes them.

## Winx Club merchandise (Dec 2 2026, preview only)
- First Winx merch item: Card Album Series 1 (KAYOU WX-KC-PP-001, Nov 2026), 1 style "We Are the Winx" (all six Winx). Product id winx-album.
- Pictures (products/winx-album*.webp) are screenshots of KAYOU's product images (the image server is blocked from the workspace), dark background cut out.
- Specs from Kinsey's KAYOU screenshots: 10 pages, 9 pockets per side (180 cards), PP + non-woven fabric. Size/box details still unknown. The "more on the way" note (Acrylic Card Frame, Mini Card Album) now shows under the merch tiles too.
- Not live: the Dec 4 go-live publishes the release-dec4 branch (card shine + post) only.

## Profile collection: by collection and series (Dec 3 2026, preview only)
- Kinsey: on someone's public profile every card was mixed together, so you couldn't see what they're missing or could trade.
- Now: a tab per collection they've started (no mixed "All cards"), a series menu (All series / each series with have/total / Merchandise),
  and Has / Missing / Extras to trade. Cards in set order, grouped by series, 12 per series with "Show all". Extras show a +N badge.
- Favorite-character tabs kept (every card with that character, rarest first).
