---
name: lexicon-signal-dev
description: Work on Lexicon Signal (repo lexicon-signal), Chris's late-night radio word game: change it, make and fit its pixel art, test it on every screen, publish the phone link. Not for Hereafter Man or Port Stacker.
---

# Lexicon Signal dev loop (repo: lexicon-signal)

Chris's radio word game (Idle Looping Studios). One HTML page, played from the artifact link on his phone, in a browser with keys or
a controller, and as an installed offline web app (GitHub Pages) on his Retroid Pocket 2S and phones. This is the workflow as it runs today: when how something gets done
changes, update this skill (propose it again as an improvement) and the repo copy (`.claude/skills/lexicon-signal-dev/SKILL.md`) in
the same batch.

## Rules that always apply
- American English everywhere: game text, code, comments, docs (color, center, gray...). Chris 2026-11-13.
- Originality (the repo is public): never name another game, game company, game character or a copyrighted/living artist anywhere in
  the repo: code, comments, docs, file names, commit messages, issues, art prompts saved here. Describe what something does instead.
  Talking about references with Chris in chat is fine; none of it goes in the repo.
- Before every commit run `python3 -I tools/namecheck.py` and read its list; remove anything that names something that isn't ours.
  The check holds no list of forbidden names on purpose.
- Never change Hereafter Man (christopherlunardi/Hereafter-Man-Claude-1) or Port Stacker Deluxe (christopherlunardi/port-stacker).
  Port Stacker may be cloned read-only for reference (the handheld shell and the Workshop page came from it).
- Never type his passwords, never use OneDrive.

## The look (decided 2026-11-12)
- Late-90s computer-game pixel art: a night room with damask wallpaper, a window with a city and a radio tower (red beacon), a big
  1940s wooden radio on a sideboard, and a wood-and-brass interface bar along the bottom (text log, two brass plates, part slots;
  the words-left gauge was dropped for more slots, the radio's six lamps show words left). The target picture is `art/concept/look-target.png`.
- Done the old-school way: the game draws at a real low resolution (W x 400, W = 532..950 from the screen's shape, 712 at 16:9; W x 425 with a 120-tall bar; screens narrower than 1.7:1, i.e. phones, get
  W x 495 with a 190-tall two-row bar; the room is 305 tall either way) and
  the canvas is scaled up with hard square pixels. Every art piece is shown at its TRUE pixel size, never resized (2026-11-12):
  ChatGPT's pixel art is fake pixels of uneven size, so each source is run once through RetroDiffusion's fix_pixel_art (standard
  engine, $0.002; pass the raw.githubusercontent.com URL of the source in the public repo; the result comes back as base64 in a saved
  tool-result file) and saved as `src/NAME_fixed.png`. If a fixed image comes back with non-square pixels (the UI kit did), its rows
  are evened out (SQUARE in build.py). Resizing art to fit a layout is what made it look rough: size the layout to the art instead.
  The room's light (lamp low right, moonlight round the window, darker edges) is applied smoothly per layout, no palette snapping,
  fairly dark (ambient ~.44; Chris found brighter too much). The window glass is emissive (skips room light). Live things are drawn
  with pixel lines; no CRT filter. Light is a smooth glow pass on the fine layer (`drawGlows`): beacon, the unseen lamp, battery
  lamps, dial, meter, lit keys, flying letters, sparks. Never dithered pixel halos (Chris doesn't like them).
- Things rearrange by screen shape: the wallpaper is a tile, the sideboard and bar are left end + repeated middle + right end, panels
  are 9-sliced from the log box, the bar is made taller by repeating its plain middle rows. Narrow (4:3) screens tuck the window
  behind the radio's left edge (beacon still visible).
- Slots (Chris 2026-11-15): 3 velvet KEY slots, a small gap (SLOT_KG), then 3 part slots (KEY_SLOTS, PART_SLOTS), on every screen.
  The velvet is painted into the bar art (buildBar: velvetRegion + velvetTone; VELVET 1, brighter crimson, Chris 2026-11-16: the deepened red sank into the cherry wood; #velvet-N shows the others). partSlots() lists keys first (the red
  key always, even at level 0) then parts; slotBox(k) maps the k-th entry onto its group (slotPos/slotPX). Use slotAt()/slotBox(),
  never L.slotX + k * L.slotStep. Copies of one part stack in its slot (x2, x3).
  Wide screens: log | plates | 6 slots in one row. Narrow: log and plates on top, the slots centered in a row under them.
  All 3 part slots full and a new kind of part picked: the swap screen (phase "swap") asks which part to take out (all its copies go);
  left/right + A, or tap the slot; B or a tap on the room goes back to the picker. Picker cards say "STACKS: XN" or
  "SLOTS FULL: SWAP ONE". `#test-swap` opens the swap screen.
- The night's goal is a signal tube along the top of the bar, the full inner width (2026-11-12, Chris wanted a satisfying fill bar):
  a brass-capped glass channel (drawn in buildBar) with a row of light cells drawn on the fine layer (`drawTube`, `tubeGlows`).
  When a word reaches the tower, a glowing beam arcs from the beacon down to the tube's head and lands with a thump and sparks; only
  then does the count run. Each cell pops on white and fades to its color (deep amber to gold to white-hot along the tube) with a
  click that climbs in pitch; a sheen runs along the lit part; a word that can be sent blinks the cells it would add; a full tube
  flashes, bursts and pulses white-hot, then the night clears. A new night drains it. `#test-word-fill` starts at 17 of 30.
- Slots show what their part is doing (2026-11-12, Chris: parts need a logical visual). Spare Battery and Fine Tuning Knob carry a
  lamp per copy in their slot: a battery lamp is an extra word (spent before the radio's six lamps), a knob lamp an extra retune
  (spent after the radio's own one); the log says when one is spent. A part that changes the traced word lights its slot frame;
  parts waiting for their moment (Echo Tube first word, Night Owl last word, Carrier) glow softly; Echo dims once used. When a word
  lands, every part that changed it flashes and a tag ("x2", "+6") rises off its slot (`partHits`, `slotState`, `drawSlotStates`).
  `#test-word-parts` fits two batteries, a knob, an echo tube and an amp.
- The room is built the full screen height (the sideboard's drawer rows carry on down, fading into shadow). On the title screen the
  bar is away; it rises into place with a thud when a run starts (`barShow` moves `L.barY`).
- The six lamps under the glass (Chris 2026-11-14): the strip is plain wood now (build.py fills it from the radio's own wood) with
  Chris's one lamp (src/bench/lamp.png, PixelLab's clean lamp he touched up) stamped six times, evenly spaced (lamp0..5 points are
  rewritten there); the game lights them at the mark + half a pixel each way.
- Cast shadow under the bar and the run score (POP 1, Workshop pop-r1): drawn under every light.
- Lit lamps are drawn on the fine layer (`drawLamp`) at the socket's true middle (`L.lamps`: half a pixel right of the marked
  point, the fifth one more), radius 7 world px, so they sit dead center (2026-11-12, Chris saw them off-center).
- The window (2026-11-12): Chris picked design 7 of 9 (stained glass sun across the top, tall pane below), 141 wide x 233 tall.
  Its ChatGPT source had no recoverable pixel grid (fix_pixel_art standard found nonsense, neural redrew it), so it was shrunk with
  our own k-centroid downscale (`art/pixel/kdown.py`): each pixel takes the main color of what it covers, sharp and true. Use
  that when fix_pixel_art can't find the grid. build.py marks the panes (WIN_PANES, the glass: emissive, rain falls there), the
  light spots (window_lights: lit building windows, the stained glass; the game blooms them) and keeps the beacon's pink halo by
  keying only magenta that touches the picture's edge. A sash bar (a copy of the transom) crosses the tall pane at SASH_Y so it
  reads as a window that opens; the panes split there (rain stays off the bar).
  The night is option 2's teal-green (Chris): build.py recolors the panes' blue pixels by brightness rank to option 2's colors,
  sampled from windows9.png; the rain is tinted to match.
- Rain (drawRain): faint slanted streaks and drops sliding down the panes in fits and starts, clipped to the panes and kept off
  the radio on narrow screens. The room's sound is rain (a soft filtered-noise wash, fine hiss, the odd drip); there is no constant
  static hiss any more (static is only a sound effect, e.g. retune).
- Every part's effect shows where it acts (Chris 2026-11-12: "no visual indicator that I have another word"). A Spare Battery adds
  a small light on the radio's bottom lip under the lamp row (one per battery, centered), separate from the tuning lights; spare
  words are spent first. A used lamp or light flares white and fades with a click. Retunes are small lamps on the base lip under the right (tuning) knob, one per retune a night, lit while
  unused (a Fine Tuning Knob adds one). Slot lamps still show copies too. Any new part gets a visual like this in the same batch.
- The radio's round meter (top right) was painted out in build.py (a mirror of the cabinet's plain left side, plus plain wood
  beside it); the spot is free for something better later. drawMeter is unused.
- Never put a // comment in the middle of a line of code: it silently cuts off the calls after it (it hid the whole play area once).
- The radio is radio5 (482 x 274 true size, glass 229 x 152): ChatGPT redraw of the old radio with a bigger glass, fixed with
  fix_pixel_art (standard) and its rows evened out (SQUARE 3.236). The old 4x4 radio source stays in src/ for reference. The title's
  painted glass is still the 4x4 picture, kept in proportion inside the bigger glass for now.
- Bar contents always sit inside the bar's inner gold border, centered on one line with one equal gap.
- Part icons (2026-11-12, Chris found the old ones not good enough): build.py cuts each icon as the biggest blob in its sheet cell
  (no neighbour bits or specks). Slots draw the full icon on the fine layer at one art pixel per fine pixel (full detail, no shrink),
  lit softly from behind; never make the slots bigger (Chris). Stackable parts show a lamp per copy instead of an "x2".
  The part picker is three display cases 9-sliced from the slot frame, the icon at world size lit from behind, the name stamped on a
  brass plate (plate3, two lines on a taller plate if needed), the effect in lit amber, and a lamp label (NEW / STACKS X2 / SWAP A
  PART). The chosen case rises with a warm frame; the others dim. Score tags are small dark chips with dot-matrix figures.
- Display rules: the screen canvas is twice the world size (FINE = 2). The room, keys, bar and menu panels draw in world pixels and
  are scaled up; every display draws on the fine grid on top: the dial is a lit amber dot-matrix (all dot positions faintly visible,
  marquee when idle), the meter needle and ticks are fine lines, the log types itself out in ink with a blinking cursor (older lines
  fade), plates are stamped (dark letters, light edge under), counts on slots are outlined. All lettering is our own 5x7 font (F5 in
  the script): ink = 5x7 at 2 fine px, dot = 5x7 dots, key = the same letters smoothed 2x and made bold. Selected keys light up
  amber with dark letters. On small screens (phones) text scales 1.5x (TK) and the log shows 2 lines.

## Where things live
- `index.html`: the whole game, written as a page body (the artifact host adds doctype/head). Shell CSS first (the studio's
  handheld: d-pad, A/B, Select/Start; `padmode` with a controller, `inapp` for the future launcher), then one canvas and one script.
- `words.js`: `window.LEX_WORDS`, made by `python3 -I tools/words.py` from `tools/wordlists/` (2026-11-13): ENABLE (public domain),
  SCOWL/ESDB size 70 (American, British, Canadian spellings, no abbreviations; free, keep `SCOWL-Copyright.txt` with it; built from
  github.com/en-wl/wordlist with `./scowl word-list 70 A,B,Z,C 1 --deaccent --wo-poses=abbr`) and our own `extra.txt` (newer slang,
  internet and crude words with their forms; crude words are allowed (Chris), slurs against groups and brand names are not). 3-12 letters.
  Add words to extra.txt and rerun; never edit words.js by hand. Chris wants to talk about a bigger list of our own later.
- `art/pixel/src/`: ChatGPT sources (wallpaper, window, radio, sideboard, uikit, icons) and their `_fixed` versions.
  `art/pixel/build.py` cuts every sprite from the fixed images at true size (crops and points written in source pixels), builds the
  wallpaper tile, the window glass mask, the 12 part icons at two sizes and the interface palette, and packs it all into
  `art/pixel/atlas.png` + `atlas.json` (the only art the game loads).
  `art/pixel/preview.py` / `mock.py` render stills of the room / full screen for judging. `art/pixel/pix.py` = palette helpers.
- The old painted version's layers and `art/compose.py` are kept in `art/` for reference; the game no longer uses them.
- Live link: https://claude.ai/artifact/TcdvDWboTHP3Lh1RrqggS3 . Publish `index.html` with files
  `{"words.js": "words.js", "studio.js": "studio.js", "art/pixel/atlas.png": "art/pixel/atlas.png", "art/pixel/atlas.json":
  "art/pixel/atlas.json"}`.

## Start of the game
- Splash ("PRESS ANY BUTTON"/"TAP TO START": a phone needs one press before it plays sound) -> the Idle Looping Studios intro
  (`studio.js`, copied unchanged from port-stacker's generated game/src/js/09c-studio.js; its player is in index.html, `studioStart`...
  `studioEnd`, picture on the sound's clock, any press skips) -> the title. Only our own hashes (#test-, #keys-, #title-) skip to the title; any other hash (the host can add one) still gets the splash and intro.
  Publish studio.js with the game.

## Title tips and sound
- The title dial scrolls game tips, one at a time in random order (`TIPS` in index.html). Keep them true: every change to a rule,
  number, control or part updates the tips it touches in the same batch; drop tips that no longer hold, add tips for new things.
- The title glass letters flicker at random, each on its own clock (`glassFl`): a random stutter to switch on, then frequent short
  random dips and the odd slow fade-out-and-back.
- Sound on phones: `Sound.ensure` sets the page's audio session to playback and loops a second of silence in an audio element, so
  an iPhone's silent switch doesn't mute the game (same fix as the studio's other games); finger-up, click and key presses also
  wake the sound.

## Dot glass keys (the play area)
- The game's look (Chris 2026-11-12, Workshop glass-r1): dot glass with three of the round's takes together, set by GF in the script:
  deep glass (recessed key wells, each letter's soft glow on the dots round it, a faint curved reflection on the pane), clear path
  (lit links from key edge to key edge with arrowheads and a running bead, a lit stud on the first key, nothing crosses a letter)
  and lift-off (sent letters rise whole off the glass while the fill drains down the key, then break into dots with a few sparks;
  the send holds a little longer). `#glass-N` still opens a single take (#glass-0 is plain dot glass from before).
- The traced word's path (Chris: its order wasn't clear): a lit line from key to key through their middles (soft glow + bright core,
  brighter once it's a real word), a ring on the first key, and three bright beads running along it from first letter to last.
- Letters flicker randomly and subtly: each key has its own random clock and now and then dips gently for a few frames; the whole
  letter dims at once: never single dots dropping out (Chris dislikes it; low-battery dot failure and per-dot shimmer were removed). Picked letters stay steady while the traced letters aren't a word yet; once they are, they flicker too, and a
  light wipe sweeps corner to corner across the word's keys one after another (`dotOkAt`), then a faint one runs through now and
  then while the word stays good (Chris, 2026-11-12: subtle, and the wipe only for a real word).

## Rules of play
- Parts and the red key (Chris 2026-11-13): EVERY part stacks (each copy adds the same again) and the picker can offer any part.
  A red key is always on the glass (a word through it x2; two red keys in a word x3). The parts: Tube Amp +1 boost; Spare Battery
  +1 word; Fine Tuning Knob +1 retune and +1 boost per retune still kept; Long Wave Coil 5+ letter words x2, x2.5, x3... (coilX);
  Shortwave Crystal 3-4 letter words x2, x3...; Echo Tube first word x3, x4...; Night Owl Clock last word x3, x5, x7... (owlX), and an
  unused last word pays the leftover word bonus times that (all four retuned from the balance sim, Chris 2026-11-13); Treble Slider +3
  signal per letter worth 3+; Vowel Antenna vowels +1 signal each (it no longer adds vowels: that made scores worse); Red Lamp (id
  carrier) +1 red key; Red Heat (id heat, the fuse icon via `icon`) red keys multiply one more. Static Filter was dropped.
  Every slot shows a lamp per copy. Score = signal (letter values + 2 + adds) x boost (length - 2, at least 1, + adds) x multipliers.
- Targets (Chris 2026-11-15, after his runs kept dying at nights 5-7; x1.45 after night 5 since the keys): 50 on night 1, x1.6 a night to night 5, then x1.4 (50, 80,
  130, 205, 330, 460, 645, 900...), rounded to 5 (was 40, x1.8, x1.5). Points are rounded (the coil can give halves). Balance is
  checked with the bot simulator in tools/balance (README there; the game's rules copied into sim.js: keep them in step; t3.js whole
  runs, t9.js trade limits, env T=base,g1,g2 and TRADE/TMAX/TCLOSE). With smart picks: casual ~9.4 nights, good ~11, expert ~16.
  Rerun it after any change to scoring, parts or targets. Only the target rises with the nights; the parts are the answer to it.
- An unused retune pays retuneShare of the night's target when it clears: a sixth to night 3, a quarter to night 6, a third after.
- The trade (Chris 2026-11-15): a lost night with at least three-quarters of its target (TRADE_REACH) and a slot holding 2+ copies
  of a non-rare part opens the trade screen (phase "trade", drawTrade, nightLost): left/right picks among stackable slots, A trades one
  copy and the night counts (next night, no part, no bonus), B or the GIVE UP plate ends the run. Unlimited trades doubled runs in
  the sim; the three-quarter rule gives about one a run. #test-trade. The play log notes picked "trade:<id>" and run.trades.
- Pace mark: REMOVED 2026-11-17 (PACE = 0; Chris: the tube already previews the word). It was (Workshop pace-r1, picked 2, 2026-11-15): a brass mark on the tube where this word should reach to keep pace
  (paceNeed = what's left / words left), the cells up to it outlined; it lights when the traced word gets there. PACE 2 (#pace-N
  shows the other looks). The night intro plaque says ABOUT N A WORD.
- Red key (Workshop redkey-r1, Chris picked 1, 2026-11-15): its red glow is bigger and breathes slowly (REDPOP 1), and the red scan
  runs quicker (frame * .42). #redpop-N shows the other looks (drawn in paGlassVar, the glass the game uses, and the glow pass;
  #test-togo-3-idle-redpop-N puts the red key on the second row's G). Videos for a Workshop round: a -step hash + LEXSTEP, ffmpeg.
- Requests and the Stranger's Hat (Chris 2026-11-15): requests come only with the hat, a regular stacking part (id hat, its icon
  Chris's ChatGPT painting k-shrunk to src/hat_icon_fixed.png, 62x44). It's a mystery: until you've fitted one (remembered on the
  device, lexsig.hatKnown) its picker card shows the blurb and "??? MYSTERY"; then its desc. With it, a caller brings a request
  (makeReq: a mixed deck REQ_KINDS: letters together 2/3/4 (CHUNKS), a rare letter, 5+/6+/7+ letters, a double letter, 4+/5+
  through the red key, 3 then 4 vowels (easier early, Chris), same ends, and now and then a song title to spell exactly (REQ_LISTS 3/4/5)). It stays on the sill until a word
  fills it (reqMet); pay by difficulty REQ_PAY (x4 easy, x5 letters, x8 a title) +2 per extra hat (reqX), and the word keeps its
  lamp. The pay is ADDED as (reqX-1) x the word's plain signal x boost (sc.reqB), never multiplied into the other parts' multipliers
  (Chris 2026-11-15: echo x red x request made one word 1134 on a 130 night; sim REQMUL=1 shows the old way). The hat's slot lights
  when the traced word fills it (partHits); the word's tags show REQUEST once. A quiet unmarked lean (REQ_BIAS, leanCh) for the letter
  kinds, only for request letters not already on the glass (a Z request once filled a row with Zs). Letter requests start with
  B F H K, adding W Y V J X Z as more are filled.
  The card (src/reqcard_pixellab.png, stamp wiped, made 96x64 in build.py by repeating ruled rows and plain columns) has a small
  top line, a big line (lit letters as you trace: reqLit) and a bottom line, REQUEST stamped, the x in red; PLAYED when filled.
  drawReqCard(X, Y, z) draws it on the sill and in the close-up (drawReqZoom: up to 3x in the middle when a new one lands, or on a tap
  on the card; any press closes it). Sim (tools/balance, RQ=mix default, HAT=0 off, START=hat to start with one): a hat run lasts
  about as long as an Amp or Coil run and scores more; a request every ~1.5 nights. The caller: a close-up PixelLab silhouette in a fedora, smoking
  (src/caller_pixellab.png); his reaching frame is PixelLab's edit painted over by Chris (src/bench/caller_reach.png), split in
  build.py: the forearm (cut at the elbow) is its own sprite "caller_hand" that lowers on the card's top as it slides under the
  sash; his coat is filled in behind it. Cigarette tips in points.caller (tip, tipR), glowing, bright while he reaches, with smoke.
  CALLER times; drawCaller (in drawRain, behind the rain; city lights under him skipped); drawReqSlip (src/reqcard_pixellab.png,
  its stamp box wiped); Sound.paper. #test-togo-3-met-req-4 puts LINK on the glass as the request, traced.
- Shine (Chris 2026-11-15): prominent brass plates outside play get the title buttons' hard-striped light sweep every SHINE_PER
  frames (shinyPlateCv): the night intro plaque and every big title plate on a sheet (edgePlate with key lettering: DEAD AIR, the
  night report, PAUSED, HIGH SCORES...). Any new plate of that kind uses shinyPlateCv too.
- Top plate (Workshop pace-r2, Chris picked 3, 2026-11-15): a dark lit window set in the plate shows score / target (70 / 205),
  the score bright amber, the target dimmer, brighter still once the tube is full. TOGO 3; #togo-N shows the others.
- Parts, 2026-11-15: the Echo Tube is now the PILOT LAMP (same id "echo", same effect, the old Red Lamp picture via icon "carrier":
  two tubes looked alike). New part SIGNAL METER (id meter, meterB): every word sent this night (S.nw.length) adds +1 boost per copy
  to the words after; its icon is Chris's painted needle meter (src/meter_icon.png, kdown 44x56). Sim: about as strong as the
  Long Wave Coil. Player-facing text never says "boost" (Chris: confusing): +1 boost is said as "scores as if it were 1 letter longer"
  (it is exactly that, since boost = letters - 2).
- Speed (2026-11-16, the handheld felt slow): never set ctx.shadowBlur in a per-frame draw. Bake blurred shadows once with
  shCache(key, w, h, pad, fn(x, pad, s)) and stamp them (key icon shadows, slot glows, the green ring, the score's cast shadow, the
  last-word rim); s = 1/RS keeps them looking the same at half render size. dim() draws straight on the screen; blitOver(box) copies
  only the box drawn into on the world-size overlay. The report's dot screen is a cached picture. Profile with Playwright + the CDP
  Profiler on a #test-...-step page (window.__lex, LEXSTEP).
- Gold key + request (2026-11-16): resolveWord(w, p) picks a letter that also fills the open request first (MO? with OW wanted = MOW).
- Key cards (Chris 2026-11-16, makeOffers/keyGroups): a key card is a coin flip between a NEW key and a LEVEL-UP (red counts as
  owned); an overdrive brings one of each. A new key is offered even with the key slots full: choosing it opens the swap screen on the
  keys (never the red key); the key taken out leaves the glass (swapConfirm clears wild / blue / ice / tap charge).
- Reroll / banish (Chris 2026-11-16): one stock S.tokens, 3 at the start of a run, +1 per overdrive. shopReroll() deals new cards
  (Y in the picker), shopBanish(k) takes the card out of the run (S.banned, never offered again) and deals one in its place (X).
  Look (Workshop "reroll", decided): REROLL_STYLE 4, ONE brass "REROLL / BANISH" plate beside MELT THEM (plateKinds, tokenRow), its
  lamps = the stock. A (or tap, or Y) opens a small menu in the plate row: REROLL ALL / BANISH ONE (TOKM, tokMenuKey). Banish
  then asks for a card (red frame, A banishes, B backs out). Styles 1-3 (plates, dial, tokens) stay behind #reroll-N.
  #test-reroll[-melt]-reroll-N.
- Fonts are EMBEDDED (Chris 2026-11-16: ready for packaging, nothing from the internet): tools/fonts/*.woff2 (Alfa Slab One, Bungee
  cut to Latin, Silkscreen, Special Elite) with their licenses beside them; `python3 -I tools/fonts.py` writes them as data URIs into
  the <style id="fonts"> block at the top of index.html. Run it after adding or changing a font. No Google Fonts links anywhere.
- Trades are OFF (TRADE_ON false, Chris 2026-11-16: a lost night ends the run). The trade code stays for a later rework where you'd
  have to give up a key. Tips about trading were removed. human.js runs without trades unless TRADE=1.
- Balance from the human bot (2026-11-16, applied): Signal Meter +1 per 2 words sent (meterB; was every word, median 12 nights as a
  starting part against 7 with none); Treble Slider +5 per letter worth 3+ (was 3, the weakest); a filled request brings the next one
  right away (S.reqNext: the PLAYED card shows 2.5 s, then the caller comes back; it keeps its lamp). After: meter 10, hat 10, treble 9.
- Human bot (2026-11-16): tools/balance/human.js runs the sim with a bot tuned on Chris's own play logs (ArtifactData plays/<his id>/runs
  on the phone link): mostly 3-4 letter words (spot S3..S7), word commonness (Z, RARE), sends a random word it saw 40% of the time
  (GREEDY .6), almost never retunes (RT 0), picks parts the way he does (HIS weights; PICK=smart/random to compare). It matches his
  lengths, commonness and lamps left per night; median run 7 nights. Env knobs: START, N, CARRY, NOTRADE, TMAX, KODDS/KUP, REQNOW,
  REQLAMP=0, MDIV/MCAP (meter), TREB (treble per letter), PAY_<kind>.
- KEYS (Chris 2026-11-15): red, gold and tap are keys (`key:true` in PARTS; Red Lamp and Red Heat are gone, folded into the red key).
  A key stacks like a part, but each copy is the next level on its ladder (KEY_LADDER, then KEY_MORE; keyStep(id, lv)):
  red: start x2 (on the glass from the start, in key slot 1 at level 0) / L1 x3 / L2 +5 signal / L3 a second red key / L4 x4 / +1x each
  (redX, redSig, redN); a word through both red keys pays each one's signal and multiplier (redMul: x3 x3 = x9; Chris 2026-12-09, was once); gold: L1 a gold key / L2 its letter worth 3 / L3 a second gold key / +2 signal each (goldN, goldSig);
  tap: L1 charges / L2 charges twice as fast / L3 pays its charge twice / faster (tapAdd, tapPay; sc.charge is what S.tap becomes).
  Picker card for a key: "NEW KEY" or "KEY: LEVEL n" and the next level's line (partDesc); the slot's inspect card lists every level
  (keyNow). Keys come up in the picker with KEY_ODDS .25 + KEY_ODDS_UP .15 per night in a row without one (S.keyDry, bad-luck
  protection); an overdrive always has one. The red key slot icon is the gold key recolored in build.py (iconL_redkey) until Chris
  has one painted (src/redkey_icon_fixed.png, now Chris's: a short diagonal key, tuning-knob bow round a red pilot lamp, kdown 51x51).
  Keys are colored keys (Chris 2026-11-15), each with its own silhouette so they read apart at slot size: gold tall and lacy, red
  short, round and diagonal; the Center Tap is now the GREEN KEY (id still "tap"; src/greenkey_icon.png drawn lying flat, kdown 64x32,
  transposed upright as greenkey_icon_fixed.png). Its look on the glass is Workshop topic "green" (decided: 1, the green ring; GREEN_STYLE 1..5, #green-N,
  #test-green[-red][-full]); the middle key can also be the red key, so its look must never copy or hide the red key's.
  BLUE KEY (2026-11-15; in the normal picker since 2026-11-16, BLUE_ON true): words that miss it freeze one more key
  beside it (blueAfter, blueNb: 4 sides at L1, 8 from L2); a word through it pays x(2 + frozen keys) (blueX; x2 per frozen key from L3);
  a word touching the ice without it breaks all the ice and the blue key, which moves to another key and starts over (from L4 the key holds and half the ice stays; see the 2026-11-18 note at the end). Frozen keys and the blue key are pinned in collapse() (letters
  above fall past them); the frost spreads to all eight keys around it from level 1 (level 2: two keys a miss); the ice keeps from night to night and through a retune (a retune gives the frozen keys new letters but keeps the squares and the multiplier) (Chris 2026-11-16: planning); a miss freezes at the end of the turn (Chris: a turn is over when everything it caused is over; blueSpread runs once no letters fly or fall; a key still falling freezes when it lands, iceSoon), so used neighbors can freeze too; letters falling past frozen keys are drawn first and clipped out of the frozen squares (fallClip), so they pass behind the ice; once every key it can reach is frozen, each miss adds +1 more (S.blueDeep, reset when cashed or broken). Key placement (Chris 2026-11-16, ensureHot/place): a key's first appearance in a run lands on a plain key; after that a returning key
  may land on another key (red inside the blue key: both pay) but never on ice, and blue never on the green middle key. Frost spreads only to the blue key's
  neighbors; when it reaches the red or gold key, that key hops to an open key (keyHop, hopFx: a bright arc and a ring where it lands,
  "The frost pushed the red key away."), so it is never locked in ice. Frost can cover the green key. Look: Workshop topic "blue"
  (decided: 4, blue letters; BLUE_STYLE 1..5, drawIce, blueGlow; the blue key has no outline: outlines are the green key's). #test-blue[-red][-green]-blue-N.
  Icon: the gold key turned blue until src/bluekey_icon_fixed.png. Modeled in the balance sim (about level with the other keys).
  Tests: #test-keys, #test-keyup (melter on keys).
- Overdrive (2026-11-15): 1.5x = four cards with a key guaranteed ("OVERDRIVE: KEY GUARANTEED"); 2x (OVERDRIVE2) = pick two
  (S.picks; fitPart stays in the shop for the second, "PICK ONE MORE"). Signal past the target carries into the next night's tube,
  up to CARRY_MAX (a quarter) of its target (S.carry, startNight). Tests: #test-over2, #test-carry. Targets went to x1.45 after
  night 5 to make up for it (sim: casual 10.4 nights before, 10.7 after; scores higher).
- The red key (2026-11-13, history): always exactly one; a word through it x(2 + Red Heat copies). Red Lamp (id carrier, its red lamp icon)
  added +5 signal per copy to a word through the red key. Rare parts (`rare:true`, gold frame and gold label RARE: ONCE ONLY,
  offered one night in six, one in two after an overdrive, never twice; now keys, above): the Gold Key (id gold) puts a gold wildcard key "?" on
  the glass (t.wild, ch "?", value 0); resolveWord() reads it as the first letter that makes a real word. It can also be the red key
  (then it's any letter and doubles). Its icon is a stand-in drawn in build.py until src/gold_icon_fixed.png exists.
  Tests: #test-word-gold, #test-shop-gold.
- Play log (2026-11-13, Chris: study how people really play): every word (night, word, points, length, multiplier, red/gold used,
  words and retunes left, seconds taken), failed tries, retunes, parts offered and picked, nights and how the run ended. Kept on
  the device in localStorage lexsig.runs (last 40 runs); on the claude.ai link also saved to the artifact database, collection
  "plays" (owner reads; read it with ArtifactData list). The web app and Android app have no database: pause menu SHARE PLAY LOG
  sends the log through the phone's share sheet (or copies it). Use the logs to build human-like bots for the balance check.
- Part labels (Workshop tags-r1, Chris picked 3, the lit line): cardTag() draws a thin brass rule near the case's foot with the label
  lit under it (gold for rare). Layout rule: every case keeps a TAG_ZONE (64 fine px) at its foot that nothing else may enter, and
  all cases grow to the tallest one's needs (shopGeom); `#test-shop-all-N` shows parts 4N..4N+3 to check.
- Title cabinet (Chris's art src/title_cabinet.png cut to cab_top and cab_row, 2026-11-13): the radio stands on a tall walnut cabinet;
  titleCabinet() draws its top (never over the radio) and drawer rows down off the bottom of the screen, darker each row, into the
  title's still background at true size (it runs off the sides on narrow screens). The menu plates sit in the top's empty panel
  (TCAB), shrinking their padding to fit, never the art. The high score scrolls on the title dial every other message.
- Title menu (MENU_STYLE 6, Chris's art src/title_console.png cut to tpanel / tplate / tplate_lit): the wooden console under the
  radio with a brass plate per option (START, HOW TO PLAY, HIGH SCORES), the chosen one pressed in and lit; slice3Cv stretches a
  sprite from its ends and repeated middle.
- Night report (2026-11-13, redone several times with Chris; phase "report", drawReport, reportTimes): a parchment sheet, NIGHT N
  CLEARED on a brass nameplate on its top edge. The words fold into one line (N WORDS, BEST word +pts, a SHOW (Y) chip) that opens into
  its own scrolling list (Y, C/R, or tap the line; up/down, wheel or drag scroll; a thumb shows when it runs past what fits). Then
  SIGNAL score / target (OVERDRIVE! in red, put in the free gap beside the first leftover row's lamps so their rising "+N" tags never
  cross it: lampRow() gives the lamps' places to both), then the leftovers as lit lamps (WORDS LEFT, RETUNE LEFT, "N EACH"): one by one each goes
  dark, a "+N" rises and the NIGHT SCORE (the sheet's lit counter) counts up. Then the night score flies down into the run score's
  rolling drums in the room's corner (drawn over the sheet during the report), which roll up. Each lamp paying in plays
  Sound.lampPay(i) (a switch click and a bell that climbs lamp by lamp). The night score sits on a full lit-dot screen (dotScreen,
  every dot place faintly there, "mid" dots) that dips now and then like the glass and has a slow sheen. Bottom plate: TALLYING... then PRESS A.
  The sheet keeps clear of the drums on narrow screens. REPORT_TYPE (#rtype-N) sets the type: 0 small pixel ink (default), 1 bold key
  lettering, 2 the How to Play cards' fonts; Chris found the bold key "big thick" and wants one locked type system (open question).
  #test-report, #test-report-long (16 words).
- Leftover bonus (Chris 2026-11-13): when a night clears, each word (lit lamp, spare battery words too) left pays a quarter of the
  night's target and each unused retune a sixth, rounded to 5 (nightBonus; night 1: 10 and 5, night 5: 40 and 25), added to the run
  [Since 2026-11-16 each lamp still lit pays a third of the night's target (Chris): paying the night's best word again (2026-11-14 to
  11-16) let one huge first word (red, Pilot Lamp, saved-up blue ice) earn thousands in lamps. The report row reads N EACH; the Night
  Owl's unused last word pays a third of the target x3. An unused retune pays half the target (Chris 2026-11-16).]
  [Night Owl Clock: when words are left, the unused last word pays the word bonus times the clock (x3, x4 with two...). It is not a
  lamp: the report shows it as a word line under the words header, above the folding list and always in view
  ("NIGHT OWL: LAST WORD UNUSED   10 X3 +30"), and the night score starts with it. Card: "even if left over" (Chris 2026-11-13).]
  score. The report shows them under NIGHT TOTAL (which carries OVERDRIVE! in red now) row by row with a pop each (WORDS LEFT 2 x 10
  +20, RETUNE LEFT 1 x 5 +5), the lamps pay into the night score (see Night report). How to Play (FILL THE TUBE, STUCK? RETUNE) and
  the tips say so.
- The signal tube (Chris 2026-11-13): a thin window cut into the wood (12 tall), centered in the band between the bar's top border
  and the log, shadowed top/left, warm light bottom/right, no bright outline; the end lamp sits inside its right end.
- One rivet everywhere (Chris 2026-11-13): build.py draws a clean 7x7 brass rivet (dark rim, bright top-left, screw slot) and stamps
  it over every painted rivet (RIVETS: plate, logbox, slot, bar_left/right, tplate/_lit; centers measured per piece, kept symmetric).
  On painted frames the new rivet sits right over the painted one (moving it inward showed the old one; painting old ones out
  with inpaint smeared the frames: both reverted, Chris 2026-11-13). Only the plate's (painted out by row copy) sit a pixel inside.
  It is also the sprite "rivet" for rivets drawn in code (the score counter). Short plates (plate3, hh < 26) are built from
  "plate_bare" with one rivet each end, halfway down (small plates want two, not four). New framed art gets its rivets stamped too.
- nine() fills a framed panel's edges and middle with the art's whole middle span (a short repeated strip showed as ridges, Chris
  2026-11-13). Short plates' two rivets sit a pixel above halfway, on the face's middle. plate3 repeats the plate's whole middle span too,
  and build.py draws a dark line along the bottom of the plate's face (like the top) so the bottom rim reads apart. The sides
  stay as drawn (lines down them made the rounded ends ragged).
  The log box's outer top and bottom
  rows are even bands (they were speckled: 'hairy').
- The copy lamps in a part slot sit inside its dark window (13 world px up from its bottom), clear of the brass frame.
- Pixel Bench (Chris 2026-11-13, copied from his other project's touch-up page): art/bench/index.html, published at
  https://claude.ai/artifact/9VAQd2RwmbaReh6yxaFVuD with capabilities {db, assets, downloads}. build.py (BENCH) writes the frames
  under the rivets (logbox, plate bare, slot, bar ends and middle, title plates) to art/bench/img/ and manifest.json, and uses
  art/pixel/src/bench/NAME.png instead of the cut piece when Chris has sent one (before the rivets are stamped). Fixes arrive in
  ArtifactData collection "edits": fetch with Artifact read path <asset id>, save as painted, mark done, rebuild, republish both.
  One piece at a time (Chris): manifest.json holds only the next piece to do; after a fix goes in, the next goes up.
  All eight pieces were painted by Chris on 2026-11-13 (he gave each an inner border line); rivets were moved inside those
  borders (plate 8,8/93,8/8,17/93,17; slot 6,6/52,6/6,56/52,56; title plates 9,9/88,9/9,24/88,24, lit and unlit always the same).
  If he sends one twice, use the one he names (usually the later); check resends pixel by pixel (RGB, not getbbox on RGBA).
- The dial window (2026-11-13): dial0/dial1 mark the painted window's inner edges; build.py also writes atlas.json dialRows, the
  window's rounded shape row by row, and the game fills (dialFill) and clips (dialClip) to exactly that shape, never a box.
- Sheets and margins (2026-11-13, Chris: "things are always too close to the gold borders"): text never sits nearer a frame than
  INSET (logbox 22 world px x, 18 y: the gold frame is 8 deep and the corner rivets reach 12; plate 16 x, 6 y). Parchment screens use
  sheet() (logbox + top nameplate + optional bottom prompt plate, body kept inside INSET) and edgePlate(); the run score shows in
  scoreDisplay(). The report, DEAD AIR, HIGH SCORES and PAUSED are built this way. Any new panel follows the same rule.
- The run score is always on show in the rolling-drum counter (see score-r1), except while the report or DEAD AIR shows it big.
- `#test-...` pages expose window.__lex(js) to run code in the game's scope, for screenshots of any screen.
- The melter (2026-11-13, art iconL_melter / iconL_molten; since 2026-11-15 the Molten Upgrade levels up a KEY of your choice,
  red included, and the plate shows once the 3 part slots are full): once all five slots were full the picker shows a MELT THEM plate under the
  cases (down to reach it, or tap; meltPlate, kept above the bar). Choosing it opens the melter screen (phase "melt", drawMelt): the
  parts on offer arc into its mouth one by one, a lamp lights (S.melt, kept all run), then the next night. At five lamps it pours a
  Molten Upgrade (phase "upgrade", drawUpgrade): the screen goes back to the picker's card view with one gold-framed case, MOLTEN
  UPGRADE (the ingot, its plate, "One of your parts gains a copy.", and at its foot which part: COIL X1 > X2); left / right or a tap
  on a bar slot picks the part (it glows with +1), A upgrades it; rare parts can't. #test-upgrade. A or a tap skips the melter ahead.
  The melter screen's block (title, big melter, lamps, message, prompt) is centered in the room above the bar (Chris: it sat too high).
  Tests: #test-melt (one lamp lit), #test-melt-full (four lit, so the next melt pays out).
- Arcade scoring (Chris 2026-11-13: the goal is a high score, the run goes on until you lose): the run score is all signal beamed
  (S.total), shown in the dial's marquee and at game over; the best ten runs on this device are kept in localStorage lexsig.scores
  (HIGH SCORES on the title menu, HIGH SCORE n under it, NEW HIGH SCORE / NUMBER n ON YOUR BOARD at game over).
- Overdrive: finish a night at OVERDRIVE (1.5) x its target or more: a red flash over the room, OVERDRIVE on the dial, and the part
  picker offers four instead of three. The tube's end lamp burns red while the traced word would do it. `#test-word-od` is 5 short.
  The picker's cases grow to fit the longest description; keep part descriptions short.
- Red Lamp checked (2026-11-13): stacking red keys grows only slowly (+12-16% a copy, five copies +55-71%); the Long Wave Coil and
  Tube Amp stacks are the strong ones (three coils +232% for a good player).
- The letters carry over from night to night (only a new run fills a fresh glass), so a big word can be saved for later.
- Reading a part (INSPECT): tap its slot, or press down past the bottom row and left/right along the slots; a card above the bar
  gives its name, what a copy does, how many are fitted and what it adds to the traced word. Up/A/B or a tap elsewhere closes it.
- 5x5 keys in the radio glass (N, NN in the script; 4x4 until 2026-11-12, when the radio was redrawn as radio5 with a glass about
  25% bigger so the keys stay the same size; H5() maps an old 4x4 position onto the 5x5 grid); trace touching letters (8 directions), 3+ letters. Score = signal (letter values) x boost (length-2)
  x part multipliers; every word carries +2 signal so short words count. 6 words a night (one per lamp), 1 retune; targets: see
  Targets above; pick 1 of 3 parts. (Before the red key, night 1 at 40 in 5 words was too hard: Chris kept losing.)
- Night intro (Chris 2026-11-14, Workshop intro-r1, picked 1): each night opens with a big brass plaque over the dimmed room (NIGHT N, the
  signal to beam in big red figures, words and retunes, about how much a word needs) that waits for A or a tap (nightHold, drawIntro,
  INTRO; #intro-N, #test-intro-N). Test hashes skip it unless they say intro-. The old plaque below is INTRO 0.
- The goal is said plainly: a brass plaque that drops in at the top of the room with a clunk ("NIGHT 1 / BEAM 30 SIGNAL IN 6 WORDS"),
  holds, then lifts away (any press sends it off; Chris disliked the old dark box over the glass), the top plate shows "N TO GO" with a fill bar, the log says what's left after each word, and the tower beacon burns brighter
  as the night's signal fills.
- Used keys vanish; the keys above fall down their column with a heavy drop, one short bounce and a thud; new keys fall in from
  the top. No input while keys are falling or letters are flying.
- Sent letters fly to the tower beacon; it flashes and the score counts up on the plate; the log reports everything.
- The dial always shows the traced word's value on its right, counting up as letters go in (plain amber while it can't be sent).
  When it can be sent the whole dial lights warm, the word and number go bright and the number gets a "+". A hovered key (mouse,
  or the button cursor) previews dimly: its letter after the word and "+gain" before the number. Every key shows its value as dots.
- Input (Chris 2026-11-12: a four-button game, Start is a real pause, Select doesn't mute): A add letter, A on the last letter sends,
  X sends from anywhere, B back, Y retune (also R, or tapping the right tuning knob), Start pause (Esc/P). The phone shell has all
  four face buttons in a diamond (X SEND top, Y RETUNE left, A PICK right, B BACK bottom; .btns --dia/--fb) and the SELECT and PAUSE
  pills. Select alone does nothing (held 1.5 s: dev panel). The pause menu (pauseItems) is RESUME, SOUND, NEW RUN,
  QUIT TO TITLE, and in the app CHECK FOR UPDATE / LOAD NEW BUILD, UPDATE APP (when launcher.json is newer) and EXIT GAME; anything
  that throws the run away asks twice. The Android launcher maps BUTTON_X to "x" and BUTTON_Y to "y".
  Colors on Android: the launcher uses a 32-bit window and turns off WebView dark recoloring (forceDark / algorithmic darkening,
  values-v29 forceDarkAllowed=false); the screen canvas is opaque ({alpha:false}).
- Render scale (2026-11-12, after Chris's side-by-side video of the Pocket 2S lagging behind his phone): everything draws in fine
  units (CVW x CVH = W*FINE x H*FINE; never use cv.width/cv.height for layout). When the screen shows the canvas at under .62 of its
  size in device pixels, RS = .5: the canvas holds half the pixels each way and draw() starts with ctx.setTransform(RS,...) (the title
  close-up's own setTransform multiplies by RS). ctx.imageSmoothingEnabled is forced on while RS < 1 so halved text never drops rows.
  The pause menu's foot shows FPS, draw ms, FULL/HALF size and the canvas size: ask Chris to read it off the device.
- Screen color (pause menu, saved in lexsig.colour): NORMAL / SOFT / SOFTER, a CSS filter on the canvas (less saturation, a touch
  darker, hue nudged from red toward orange). The 2S screen shows the warm browns far redder and stronger than a phone; the page
  itself sends the same colors, so this is a per-screen setting, not a fix in the art.
- Fonts: Chris doesn't want outside display fonts on the game screen (2026-11-12: "big blocky text... doesn't match anything").
  The pause menu is a logbox parchment panel in the game's own "key" lettering; the start prompt is back to the dial's "dot"
  lettering. The smooth fonts (HOWF) stay only on the How to Play cards, which he liked.
- Words on the phone (Chris 2026-11-14): when the handheld shell (on-screen controller) is showing, every prompt and tip uses the
  controller's words (PRESS A, never TAP), though taps still work: SHELL (checked in layout), TAPW() = talk about tapping (touch and
  no shell, e.g. the installed web app on a phone). Tips are filtered (tipFits): CLICK tips only on a computer, TAP tips only with TAPW().
- The retune knob as a place (Chris 2026-11-14): with buttons, right past the last column of the bottom two rows lands on the right knob (higher rows still wrap) (KNOB,
  drawKnobFocus: a ring and a card, RETUNE / SWAP EVERY LETTER FOR NEW ONES / PRESS A: N LEFT TONIGHT); A retunes, left or B goes
  back. Night 1's log adds "Stuck? Press Y to retune" (tap the right knob on touch). Wording: no "tune in" anywhere (Chris didn't
  like it): PRESS A TO PLAY / PLAY AGAIN, the log starts "On the air.", the phone's A button says PICK.
- Request card focus (Chris 2026-11-16, CARDF, cardKey, drawCardFocus): from the bottom two rows, left past column 1 picks the card on
  the sill (when one is there); A reads it up close (A again puts it back); right or B back to the keys; left wraps to the glass's
  right side. Right from the retune knob wraps to the glass's left side.
- Night over (Chris 2026-11-16): once the last word fills the tube (or the last lamp goes out), S.ending is set: the glass dims and the
  cursor goes, so it never looks playable while the night wraps up. startNight clears it.
- Tube end lamp (Chris 2026-11-12): a round lamp at the right end of the signal tube lights and pulses only while the traced word would
  fill the tube (S.score + pts >= S.target); a word that falls short never lights the last preview cell. How to Play's FILL THE TUBE
  card and the tips say so. Test with #test-word-near (score 3 short) and #test-word-fill.
- Sound on the handheld (Chris heard crackling): in the app the AudioContext uses latencyHint "playback" (bigger buffers), the music
  pads use one oscillator per note instead of a detuned pair, and a limiter (DynamicsCompressor) sits after master so stacked sounds
  can't clip. Keep idle sources off the sound thread: nothing runs into a silent gain.
  Also
  touch/mouse drag or tap. Gamepad standard mapping, bottom face = A.
- Keyboard (Chris 2026-11-12, after a typing experiment he rejected: the keyboard does NOT type words): WASD/arrows move, Space or
  Enter picks the letter under the cursor (again on the last letter sends), Backspace back, R retune, M sound. The bottom row is the four
  face buttons too (Chris 2026-11-13): Z pick (A), X back (B), C retune (Y), V send (X). Keep keys few and
  clear, and list them in the line under the game.
- Mouse/touch: click or tap letters, or drag across them. A click on a key that doesn't touch the last letter keeps the word and
  flashes MUST TOUCH (it used to restart the word from that key, which looked like the word vanishing). With one letter picked, a
  click elsewhere just moves the start.
- Play area workshop (2026-11-12). Round 1 (six key styles: pixel keys, typewriter, glow tubes, neon glass, ivory tiles, brass keys;
  KEY_STYLES 0..5): Chris picked glow tubes (index 2) but wanted the play area to have more vibe. Round 2 adds
  five whole play-area directions, KEY_STYLES 6..10: valve bank, signal scope, stencil plates, switchboard, dot glass. They draw the
  whole glass on the fine layer (`drawPlayArea`, one `pa...` function each, plus `paGlows` and `paFlyers`) and share a few clocks:
  `t.lit` (traced, eased), `t.land` (just landed), `lockK` (word can be sent), `addT`/`sendT`/`arriveT`, and `ghosts` (the places a
  sent word left). In these looks letters lift off before they fly and the keys above wait a little longer before falling.
  The game is one game with one look: dot glass (KS 10, a const) on every link and in every browser (Chris: no versions) (2026-11-12: a style remembered in one browser made Chris's phone
  and Claude window look different); `#keys-N` no longer switches looks (`#test-word-keys-N` with a word traced). Web fonts:
  Special Elite, Bungee Hairline, Bungee, Limelight, Share Tech Mono, Stardos Stencil, Alfa Slab One. Value dots stay in every style
  (Chris likes them), bright enough to read on unselected keys. He likes it dark with smooth glow. (Select no longer switches sound: that's in the pause menu, or M.)

## Title menu and How to Play
- The title's brass plate is a menu: START and HOW TO PLAY, an arrow by the one you're on (up/down, A or Start; tap a line).
- HOW TO PLAY (`HOW_CARDS`): six cards over a live demo of the real game run by a small script (cursor moves, letters picked, words
  sent, retune, the part picker): spell a word, letters must touch, send it, fill the tube, retune, radio parts. The card pops up in a
  spot that doesn't matter for what's shown (HOW_AT: the wall left of the radio; below the tower light when the beam matters; on
  phones, the bar under the tube, or between the picker and slots for parts), and what it's about is ringed with a moving dashed
  glow (howTarget). NEVER shrink the game or cover what's being shown (Chris). Its words are smooth type at the page's real size (title Alfa Slab One, text Special Elite; Chris said the
  big pixel letters looked terrible and off-center), button chips with centered labels. A/right next, B/left back (B on the first: title), tap right/left half. The demo never clears the night.
- ALWAYS keep How to Play true to the game (Chris): any change to a rule, number, control, part or what something looks like
  updates the card text and its demo script in the same batch, along with the dial TIPS.

## Dev mode (owner only, the same as the studio's other games)
- Ways in: on by itself from a file, a #dev link, unlocked before on this device (localStorage lexsig.devkey), or claude.ai says
  you own the artifact (window.claude.use("user").isOwner(); the game artifact declares the user capability); the secret combo on
  any pad, the handheld's buttons or keys: DOWN DOWN UP UP RIGHT LEFT RIGHT LEFT B A; or the dev code (same code and hash as the
  other games): press and hold the name above the screen about a second, or tap it five times.
- Once on: a DEV button in the name bar and ` open the panel (Esc closes); on a pad or the handheld, hold SELECT ~1.5 s (a short
  press does nothing); the d-pad moves, A presses, B/SELECT/START close. The panel: fit any part (works this
  night), take parts out, endless words, +1 word/retune, +10 signal, win/lose night, next/previous night, new letters, part
  picker, new run, title, studio intro, sound. Nothing is saved. New parts appear by themselves (it reads PARTS).

## Every change
1. Art: save the upload to `art/pixel/src/`, run it through fix_pixel_art (save as NAME_fixed.png), add its entry in `build.py`
   (crop and marked points in source pixels), run `python3 -I art/pixel/build.py`, check a still with `mock.py`.
   Code: edit `index.html`.
2. Syntax check: extract the inline script and `node --check` it.
3. Screenshots: copy index.html (wrapped in doctype/head), words.js and art/pixel/atlas.* into a scratch folder, serve it with
   `python3 -m http.server` (fetch needs http), shoot with Playwright (Chrome at /usr/bin/google-chrome) at 1280x800, phone
   390x844 with touch, and 640x480. Add `#test-shop` (part picker) or `#test-word` (RAT traced) to the URL for set-up screens.
   The web fonts are blocked in the sandbox: install @fontsource packages with npm and add local @font-face rules to the test page.
   Clips: a hash ending in `-step` (e.g. `#test-word-keys-6-step`) stops the game running by itself; `LEXSTEP(n)` advances n
   frames. Press keys with Playwright, step 2 frames, screenshot the canvas, repeat, then encode with ffmpeg (30 fps, H.264,
   yuv420p, no sound) into `workshop/img/<topic>-<round>/`. A Workshop option's images may be .mp4 files.
4. `python3 -I tools/release.py` (build number + comment check) then `python3 -I tools/web.py` (the GitHub site's web app). Name check, commit with a plain
   message, push (that deploys the web app), republish the link. Tell Chris in a few lines what changed.

## The Retroid app (Android, built the same way as the studio's other game)
- Since 2026-11-12 the installable web app (below) is the main way to play on the Retroid; this app stays until Chris says otherwise.
- `android/`: a small launcher app (MainActivity, ApkProvider; package com.idlelooping.lexiconsignal, fixed sideload key
  lexiconsignal-sideload.jks). On start and on coming back it reads dist/version.json from GitHub (main); if that build is newer it
  downloads dist/lexicon-signal.html, checks its sha256 and replaces the older copy, then plays the newest build it has (the
  downloaded one or the one inside the app). Offline it plays what it has. It sends the buttons to the game's ssKey(name, down),
  calls ssInApp(), ssUpdateReady(build) (loads on the title screen) and ssAppUpdate(code) (UPDATE APP on the title menu).
- `.github/workflows/android.yml` builds the app on GitHub when android/ changes and puts it on the "launcher" release:
  https://github.com/christopherlunardi/lexicon-signal/releases/download/launcher/LexiconSignal.apk (Chris installs it once).
- Every game change that should reach the Retroids: `python3 -I tools/release.py` (bumps tools/build.txt, writes the one-file
  dist/lexicon-signal.html with words, studio intro, art and fonts inside, and dist/version.json), then commit and push.
  The page reads window.LEX_ASSETS when present (that build) and fetches the art files otherwise (the phone link).

## The installable web app: the main way to play on the Retroid and phones (2026-11-12)
- Live at https://christopherlunardi.github.io/lexicon-signal/ (GitHub Pages, source: GitHub Actions). Installed on Chris's Retroid
  Pocket 2S as a Chrome web app.
- Why: the Android app runs inside the 2S's built-in WebView, which is locked at v80 (firmware RP2S V1.0.0.37, Aug 2023, already
  the newest; it can't be updated). Measured there: ~15 fps (65 ms frames, GPU only 4 ms: WebView's own graphics thread was the
  bottleneck), audio crackle, and a slow intro (the intro runs on the sound clock, so a struggling sound thread drags it). Chrome 157
  on the same device runs the game fast. The web app runs in Chrome's current engine, so it is now the main way to play there.
- Retired (2026-11-18); dist/ and android.yml removed 2026-11-22. Kept for reference only.
- Build: `python3 -I tools/web.py`, always after `tools/release.py` (every content change needs a new build number: the service
  worker's cache is named lexsig-BUILD and an unchanged number keeps serving the old files). It writes `web/`: index.html wrapped in
  a full head (manifest link, theme color, icons, the fonts from web/fonts instead of the internet, window.LEX_BUILD, pwa.js at the
  end), words.js, studio.js, the art (atlas + title glass), icons (192, 512 and a maskable 512, made from the radio sprite with LS
  in dial dots), manifest.webmanifest, version.json, pwa.js and sw.js (their sources are tools/web/pwa.js and tools/web/sw.js), and
  .nojekyll. Never edit web/ by hand. Commit web/; `.github/workflows/pages.yml` deploys it on every push that changes web/.
- Manifest: name "Lexicon Signal", display fullscreen (display_override fullscreen then standalone), orientation landscape, dark
  background/theme (#0b0806), id/start_url/scope "./" (relative to the Pages path).
- pwa.js: when the page runs installed (display-mode fullscreen or standalone, or navigator.standalone) it adds body.pwa, which hides
  the controller, the name bar and the foot line and makes the screen fill the display (it needs align-self/justify-self stretch:
  the shell's grid rules otherwise shrink the fixed screen). Opened as a normal web page nothing changes. .pwa is not .inapp (that
  one changes the sound and expects the Android bridge). A controller works through the normal Gamepad API.
- Updates: sw.js precaches every file of the build and serves from the cache (offline it runs entirely from it; version.json always
  goes to the network). On launch with a network pwa.js asks for an update; a new build downloads in the background and waits.
  pwa.js then sets window.LEX_RELOAD and calls the game's ssUpdateReady(build): the game switches on the title screen (right away
  if it's there, otherwise on the next START; never mid-game; reloadBuild uses LEX_RELOAD when present, else the Android bridge),
  and the old cache is deleted.
- Touch has no Start button: tapping the radio's left knob pauses (the right one retunes). Everything else is reachable by touch.
- Installing on the Retroid: Daijisho (Chris's home launcher) hides Chrome's install option, so: Android settings > Home app >
  Quickstep, force-stop Chrome, reopen the site in Chrome, ⋮ > "Install and create shortcut" > Install, then set the Home app back
  to Daijisho. The device's settings are Chris's to change: tell him the steps, don't change them yourself.
  On a phone: open the link in Chrome, ⋮ > Install app (or Add to Home screen).
- Testing here: serve a folder holding a `lexicon-signal` link to web/ with http.server (the Pages path), check the manifest and
  service worker, go offline and reload, play a word (count oscillators made through an AudioContext wrapper for sound); fake
  installed mode by patching matchMedia in an init script (the display-mode emulation in the dev tools protocol doesn't take).
- Testing on the device (when the session has a shell on Chris's PC): the Retroid is on adb, at
  %LOCALAPPDATA%\Microsoft\WinGet\Packages\Google.PlatformTools_Microsoft.Winget.Source_8wekyb3d8bbwe\platform-tools\adb.exe.
  `adb shell dumpsys gfxinfo com.idlelooping.lexiconsignal` gives the Android app's frame times; SurfaceFlinger shows nothing for
  Chrome's surface, so read the web app's speed from the pause menu's FPS line instead. Esc or Back sent over adb closes the app.

## Workshop (options Chris looks at and plays, like the other games)
- Lexicon Signal Workshop: https://claude.ai/artifact/LuTEWxDDeCazkUDjiXCrdj , built from `workshop/` (index.html + workshop.json +
  img/<topic>-<round>/). `python3 -I workshop/build.py` makes the playable copy `workshop/play.html` (+ words.js, art/pixel/atlas.*,
  generated, not in git); an option's `play` is `play.html#...` (the game reads `#keys-N`, `#test-word`, `#test-shop` from the hash).
- When Chris asks for options for anything, they go on the Workshop as a new topic or round.
- A round in workshop.json: question, found, status open|decided (+chosen), options {id, title, note, images [{src,label}], play}.
- Publish index.html with `root` workshop and a files map of everything new (unchanged files are kept). Capabilities: db rule
  feedback read/write owner, plus user; omit them on republish.
- Read his answers: ArtifactData list on the Workshop, collection `feedback`, doc `<topic>-<round>` {pick, notes{id:text}, general,
  submitted}. Act on submitted ones, then mark the round decided (chosen) in workshop.json and republish.
- menu-r1 (open, 2026-11-12): five title-menu looks under the radio, MENU_STYLE 1..5 (bar and parchment, brass plates, station
  buttons, dial windows, parchment tags), `#menu-N`; each option its own container on dark floorboards (Chris: no bare black).
- glass-r1 (open, 2026-11-12; Chris compared dot glass with the old green scope look, kept dot glass and asked for variations of
  it): six takes on dot glass, GLASS_STYLE 1..6 (deep glass: recessed wells, letter bloom, curved sheen; warm-up: letters strike on
  as keys land; word lock: the word's keys flash and lock, the rest of the glass dips; clear path: edge-to-edge links with
  arrowheads; lift-off: sent letters rise off the glass while the fill drains; side meter: deeper amber, the value as a lamp stack
  beside the letter). 0 = the game's look, untouched and the default (`paDotGlass` hands over to `paGlassVar` only when
  GLASS_STYLE > 0; its pictures are cached in `gvSpr`). `#glass-N` opens one, `#test-word-glass-N` with RAT traced, `-step` on the
  end for clips. Media in workshop/img/glass-r1/ (glass-N.mp4, glass-N.jpg, glass-N-close.jpg; every clip is the same seeded
  sequence: take T back, add it again so the word locks, X to send, pick four letters, B four times). Whole-frame time at 640x480
  with the processor slowed 6x (Playwright, CDP Emulation.setCPUThrottlingRate, a 1-pixel read after each step so the drawing is
  really done): every option within noise of option 0 or a little faster. When Chris picks, fold the chosen ideas into
  paDotGlass and drop the rest.
- Speed (2026-11-12, Chris: the app lagged): the game steps at a fixed 60 a second (loop), glows are cached sprites (bloomSpr),
  resting keys draw from two cached layers (dotKeyCache), the dial's dot field is cached; keep per-frame drawing lean.
- carrier-r1 (decided: 5, red scan, now the game's look): five looks for the Carrier Lamp's red key in dot glass, HOT_STYLE 1..5 (red letter, red
  backlight, ember fill, pilot lamp, red scan), `#hot-N` opens one (`#test-word-hot-N` fits the carrier). No red outline (Chris).
  A picked red key fills red in every look.
- title-r1 (open, 2026-11-12): five title entrances in the game, TITLE_STYLES 1..5 (tuning in, from the tower, neon across the street,
  fill the tube, programme sheet, 6 radio close-up (Chris's sketch: no bar, radio at 3 fine px per art px, title lit as keys in the
  glass, PRESS START plate). The glass is Chris's painted picture (`art/title/`: build.py splits glass-title-src.jpg into
  glass-lit/glass-dim + a box per letter; the game fades each letter's box of the lit one over the dim one: switch-on stutter,
  breathing, the odd dropout). Publish art/title/glass-lit.png, glass-dim.png, glass.json with the game.; 0 = the old parchment box). The game opens on 6 now (Chris: put it in while we tweak it), `#title-N` opens one (`#title-N-step` for clips).
  The logo is a placeholder built in code (`buildLogo`/`drawLogo`: LEXICON in bevelled brass cells, SIGNAL in lit dot-matrix,
  waves); a real logo from ChatGPT replaces it later. A press during an entrance skips to its settled screen (`titleBusy`).
- tgap-r1 (decided: 1 blank keys, now the game's look, 2026-11-13): what fills the dark strips beside the painted 4x4 logo in the wider 5x5 title glass, TITLE_GAP 0..5
  (as now, blank keys, soft edges, thicker frame, band scales, zoom to fill), `#title-6-tgap-N`; drawn once into titleBg (titleGapDraw).
- goldkey-r1 (decided: 1, the letter reel, now the game's look) (open, 2026-11-13): how the Gold Key looks and works on the glass, GOLD_STYLE 0..5 (0 as now and the default, letter reel,
  gold lamp board, shows its letter, brass housing, gilded word), `#goldkey-N`; `#test-word-gold-goldkey-N` fits it with the gold key
  at H5(13) and nothing traced (L, I, N then the gold key makes LINE), `#test-word-goldred-goldkey-N` makes it the red key too. All in
  `gkKey` / `gkBase` / `gkGlow` / `gkAfter` (cached in gvSpr); in 1..5 the key shows the letter it stands for (`gkLetterOf`) and that
  letter is sent in gold (flyer/ghost `gold`), the beacon flashes gold (`goldFlash`), 4 and 5 bring the beam and tube down gold too.
  Media in workshop/img/goldkey-r1/ (gold-N.mp4: gold key, then the same as the red key; gold-N.jpg; gold-N-close.jpg). Frame time at
  640x480, processor slowed 6x: every option within noise of option 0 (about 27-30 ms at rest, 28-35 with a word, both ways).
- type-r1 (decided: Silkscreen, 2026-11-13; Chris also: pixel lettering limits the HUD): everything printed on paper or brass
  ("ink", "ink3", "key" in ftext/textW) is set in Silkscreen (OFL, tools/fonts/Silkscreen.woff2 + Silkscreen-OFL.txt; the Google
  fonts link for the artifact) at whole multiples of its 8 px grid (ink 16*TK, ink3 24*TK, key 32), centered where the old glyphs
  were (each Silkscreen letter has one grid unit of space on its left: ftext starts a unit early, textW leaves both sides out, so
  centered text is truly centered). Text on brass plates sits 1 world px above the plate's middle (their bottom rim is deeper). Lit displays keep the dots. The old lettering stands in until the font has loaded (TF_READY); #type-old shows it. Never draw a
  pixel number scaled: the dot kinds come at their own sizes ("dot" 3 px pitch, "mid" 6, "big" 8), bigNum(s, cx, y, col, cells, z, kind).
- Button names follow the device (Chris 2026-11-13): INPUT is "pad" (controller, handheld app, the phone shell's buttons), "keys"
  (keyboard: Z pick, X back, V send, C retune, Esc pause, arrows move) or "touch"; BTN("A") and btn("PRESS {A} ...") name the right
  thing everywhere (prompts, tips, How to Play text and its key chips, which become keycaps on a keyboard). New prompts use btn().
- finish-r1 (decided: 6, the moving tube screen, the game's default now; Chris wanted the tube screen and asked for it to move, kept
  cheap): FINISH_STYLE 0..6 (#finish-N picks one; 6 = one baked canvas of scanlines + vignette drawn creeping down with a faint
  flicker, plus a soft band rolling down every ~9 s; about the cost of option 1). The others: drawFinish() at the end of draw(): 1 vignette + warm soft-light, 2 + moving grain tiles, 3 haze (the frame shrunk to 1/10
  and laid back with 'screen'), 4 scanlines + haze + vignette, 5 all light. Stills in workshop/img/finish-r1/.
- PixelLab UI redo (Chris 2026-11-14, Tier 1: 2,000 generations a month): UI pieces are being redone one at a time as real pixel
  art with create_ui_asset (10 generations at <= 341x192), palette locked to colours taken from the piece being replaced, the old
  piece (snapped to that palette, small) as style_image_base64, and `pieces` to give the panel its shape. Show Chris old vs new and a
  stretch test at the game's sizes; only fit it after he approves. Plain shapes are drawn in code instead; the font stays Silkscreen.
  Done: the bottom bar (src/bar_panel_pixellab.png, cropped to src/bar_panel.png 329x93; build.py cuts bar_left / bar_mid /
  bar_right from it, with its own rivets, over Chris's bench paint of the old bar).
  Done: the log box (src/logbox_pixellab.png: brass only, symmetrical, empty corner pads for our rivets; frames.logbox recolors its
  parchment to the old tones and adds a pixel parchment tile + stepped aged edge; it also frames every big parchment panel) and the
  radio's screen bezels: frames.bezel redraws the brass ring round the main glass (its inner edge is exactly glass0..glass1; the game
  clips the glass to GLASS_R = 6 rounded corners everywhere, title included) and the dial screen (wider, 108..372 x 9..42, 7 thick,
  inside all glass; dial0/dial1 and dialRows come from it).
  Done: the brass plate (src/plate_brass.png: PixelLab's plate, src/pending/plate_pixellab.png, cropped, rim rows evened out, face
  made solid brass so plates read as metal and the paper stays for the log and panels; our rivets, two at each end inside the rim,
  one each end on short plates). Everything else comes from PixelLab; only the two screen bezels are drawn in code.
  Done: the part slot / case frame (src/slot_pixellab.png, brass only with empty corner pads, fitted to 59x64 with corners kept; its pale
  brass toned down to the log box's gold, then Chris repainted the corners on the Pixel Bench: src/bench/slot2.png is what the game uses;
  two PixelLab redos were rejected, the original was better), the
  rivet (Chris's bench paint, src/bench/rivet.png, used everywhere, the bar's corners included over PixelLab's), the run score on
  the brass plate. Rivets touch their frame's inner edge evenly (plate 7,7/94,7/7,18/94,18; logbox 6,6/185,6/6,74/185,74; slot
  5,5/53,5/5,58/53,58; title plates y 8 and 24; short plates x+4 and x+w-12). One brass: build.py runs frames.unify_brass on every
  brass piece (one shared 7-step ramp, BRASS; parchment, wood and glass untouched) and the bezels use the same ramp. New brass art
  gets the same treatment.
- Center Tap (gold part, id tap, Chris 2026-11-14): the middle key (TAP_I 12) holds a charge for the whole run (S.tap). A word through
  it first adds its length to the charge, then scores the whole charge as flat points (scoreOf .tap). drawTapRing: a gold ring round the
  middle key and the charge on a dark chip at its top right. Icon: its own
  picture: src/tap_icon.png (ChatGPT) k-centroid shrunk to its 152 px native grid, cropped, shrunk to 46x60 = tap_icon_fixed.png.
  Sim: the strongest single part (+1.8 nights).
- rare-r1 (decided: 3, the jewel box, the game's look for every gold part now, 2026-11-14; Chris: more one-time gold parts are coming and they must read as a different kind on the card and in
  the slot): RARE_STYLE 0 as before, 1 gilded (gildRegion recolors brass to gold), 2 + glint, 3 jewel box (gilded + velvet), 4 gold
  seal (pixel medallion, top-right), 5 gilded + glint + seal. #rare-N; #test-shop-gold-rare-N, #test-word-rareslots-rare-N.
- score-r1 (decided: 1, rolling drums, now the game's only score display, 2026-11-13): drawScoreDrums, a brass-framed drum counter in
  the room's bottom-left corner above the bar. It counts with the tube (S.startTotal + S.shown while playing), so bar and counter run
  up together, then the frame flares (SC.kick). No points fly to it (Chris: enough score animation already; keep all the existing
  ones). Shown in play, shop, swap, melt, upgrade; hidden on the report and DEAD AIR. Grows a drum past 5 figures, scales down to fit
  its corner. The old small box and the other looks were dropped. `#test-word-score-1` starts a run at 1180.
- Rounds: keys-r1 decided (glow tubes), keys-r2 decided: first signal scope, then Chris saw dot glass on his phone and switched to it (KS 10, always on).
  Next: build dot glass out as THE play area and drop the other styles' code.

## Art prompts (ChatGPT)
- The Vowel Antenna icon was redrawn on its own (src/vowel_icon.png, k-centroid shrunk to vowel_icon_fixed.png, 35x62) and swapped
  in after the palette is taken in build.py, so the interface colors don't shift. Do the same for any other single redrawn icon.
- One layer at a time, the look target attached for style. Pixel-art wording: low-resolution late-1990s computer game look, crisp
  hard-edged square pixels, no anti-aliasing, limited palette, small ordered dithering. Lit flatly and evenly (the game adds light).
- Solid flat pure magenta (#FF00FF) background, never "transparent" (it comes back as a painted checkerboard).
- Leave every live part blank (dial, meter, glass, lamps, slots, plates): the game draws those.
- Long pieces drawn evenly so the middle can repeat. UI kits: separate pieces with magenta space between.
- Give Chris the WHOLE prompt every time, never "change this line". To explore looks, ask for 6-9 options in one grid image.

## Working with Chris
- He dictates by voice; "I don't know" is a filler, not doubt.
- He sends quick notes while you work: fold them into the current batch, don't publish a half-done batch.
- Keep replies short and plain: what changed, then one question if one is needed. Show looks as pictures.
- He only wants the Fable model (subagents) when he asks for it.
- danger-r1, loss-r1, gover-r1 (open, 2026-11-18): the end of a run. DANGER 1..4 (last-word warning: red tube, fading signal,
  heartbeat, red tube + light static; `#test-danger-danger-N`), LOSS 1..3 (power down, signal lost, letters fall; phase "dying",
  any press skips; `#test-danger-loss-N`, the recorder sets S.words = 0 then calls nightLost()), GOVER 1..3 (GAME OVER sheet, OFF THE
  AIR plaque, SIGN-OFF station log; stats nights cleared, words sent, best and longest word (S.sent, S.longest), the keys and parts
  with x2 / LV2 tags; NEW RUN | LOGBOOK | QUIT TO TITLE, awake after OVER_READY frames; `#test-gover-gover-N`). Option 1 of each is live until Chris picks.
- The dial rule (Chris 2026-11-18): the dial scrolls extras; anything important (dialFlash) flashes in, centered: three quick blinks,
  a steady hold on a lit field (red ones on a dark field), then it blinks out. New important messages use dialFlash, never the marquee.
- Picked 2026-11-18: DANGER 2 fading signal (+ letter glitches, GLITCH), LOSS 1 power down, GOVER 3 sign-off log over the dark room
  (overBackdrop: nearly black, beacon blinking, dial dead), DIALFX 2 glow (dialAttention, drawn in drawGlows so it falls over the
  glass; bloom sprites only). Important dial messages carry big: true (LAST WORD, OVERDRIVE).
- power-r1 (decided 1, warm-up, 2026-11-18): a new run's night 1 starts powered off (S.powerOff: tiles parked above the glass with a huge wait,
  lamps and dial off) until the plaque is gone, then POWER 1..3 (warm-up, tune in, lamp cascade) and the letters fall in.
  `#test-power-intro-power-N`. Test hashes without "power" skip it.
- The Android launcher app is retired (Chris 2026-11-18): the Retroids play the GitHub Pages web app. Don't build or change android/.
- Dev mode on the web app (Retroid): hold Select 1.5 s to get the dev code box once (or open the game once with #dev); after that
  holding Select opens the dev panel, as everywhere else. Pressing Select alone still does nothing.
- Key glows fade out above the glass (paGlows vis), so letters falling in never light the wood above it.
- Dev panel actions added 2026-11-18: OVERDRIVE, +1 REROLL / BANISH, LAST WORD, GAME OVER SCREEN, POWER UP (LOSE NIGHT plays the
  power-down). Keep DEV_ACTIONS, HOW_CARDS and TIPS true whenever a rule changes (Chris asked to keep them up to date).
- Part card text (Chris 2026-11-18): STACK[id] = { v(n), t(v) } says what a part does with n copies; no "(x3...)" lists. The picker
  (partDesc) shows the value with one more copy and what you have now beside it: "Words of 3 or 4 letters x3 (now x2)." Reading a
  fitted part (partNow) shows what it does now. A new stacking part needs a STACK entry.
- bonus-r1 (decided 3, corner marks, 2026-11-18): bonusMarks draws in a key's top left corner one square if a part lifts the letter
  (Vowel Antenna, or Treble Slider on letters worth 3+); more copies burn it brighter (amber to white, glow from 3, pulse from 5). No counts. `#test-bonus-bonus-N`.
- Gold key words (Chris 2026-11-18): resolveWord picks the most common word the gold letter can make (tierOf: words.js groups split by
  " | ", most common first: SCOWL size 35, 40-50, 60, the other everyday lists, ENABLE only). A word that fills an open request wins.
- Rerolls deal cards you weren't just shown wherever they can (makeOffers(true) leaves out the last deal's ids).
- endlamp-r1 (decided 3, 2026-11-18): the tube's end lamp is bigger with a strong glow, pings when it lights, and a band of light runs
  along the tube into it while the traced word will clear (orange-red for overdrive). ENDL 0..4, `#test-endl-endl-N`.

- Blue key break rule (Chris 2026-11-18): a word that uses a frozen key without the blue key breaks ALL the ice and the blue key too;
  the blue key comes back on another plain key (never red / gold / green, never a key of that word; blueAfter picks one that isn't
  beside the old spot or above a leaving letter when it can) and starts over at x2 (no ice, S.blueDeep 0). Level 4: the blue key
  holds and half the ice (rounded down, never the used keys) stays, S.blueDeep halves. blueMove carries the broken key to its new
  place (hidden there until BM_SHOW: blueHid); iceFx entries wait with t below 0 so the break runs outward from the used key.
- icecrack-r1 (open, 2026-11-18): how the ice shows what the traced word will do. iceMood.d = danger (path has ice, no blue key),
  iceMood.r = reward (path has the blue key); iceMoodStep makes the frozen keys and the blue key tremble, iceLookDraw draws the
  cracks (crackSet: cached lines in each key's edge band, clear of the letter and the top left corner marks), iceFxDraw the breaks,
  the cash-in and the move. ICE_LOOK 1 hairline, 2 fault lines, 3 pressure (in the game for now), 4 lights; `#icelook-N`,
  `#test-icelook[-over][-lv4]-icelook-N` (-over: red key on ice, green key frozen, gold key beside, corner marks). Everything is
  drawn in drawIce, before the red outline, green ring, chips and corner marks, so those stay on top. Recorder steps: set S.path
  for traces, call send() for sends, LEXSTEP(2) per video frame.
- icecrack-r1 decided 2 (fault lines), Chris 2026-11-18: ICE_LOOK = 2.
- Blue key sounds (Chris 2026-11-18, every case its own sound): through it with no ice, a two-note chime; with ice, a glassy burst and a
  rising run (one more note per frozen key); a key freezing, a cold tink; the frost deepening, a higher tink; ice used without it, the
  crack, a sad falling two-note drop (Sound.iceLose), a red flinch over the glass and the lost multiplier falling off struck out (lossPop).
- Videos WITH SOUND (Chris wants sound in Workshop videos): tools/record_with_sound.py shows how. Before the page loads, an init script
  swaps AudioContext for an OfflineAudioContext behind a Proxy whose currentTime is a virtual clock (window.__vt), advanced by 2/60 with
  every LEXSTEP(2); at the end window.__wav(t0, t1) renders the audio to a WAV that ffmpeg muxes in (-c:a aac -shortest). Call
  Sound.ensure() through __lex after load. Use it for any video where sound matters, and give that Workshop option "sound": true
  (the page then shows a Play with sound button; videos otherwise play muted).

- icerest-r1 (open, 2026-11-18): how the frozen keys and the blue key look at rest. ICE_REST 0 as before (blue letters, a sprig), 1 frosted
  panes (+ a sheen crossing now and then), 2 rime (corner sprigs and an edge fringe, thicker the more the blue key holds: iceRestLv;
  a snow crystal on the blue key), 3 frost veins (a vein from each frozen key to the blue key along linkPts, the same lines as the
  fault-line cracks, with a drifting bead; in the game for now), 4 ice blocks (+ a level meter on the blue key's right edge, one
  segment per key it can reach), 5 cold light (the dot fields glow blue). `#icerest-N`; `#test-icerest[-full][-over]-icerest-N`
  (-full: all eight frozen, S.blueDeep 3; -over: green middle key frozen, red and gold keys beside the ice, corner marks).
  Code: iceRestDraw (the frozen keys) and iceRestBlue (the blue key), called from drawIce before iceLookDraw, the chip, the green ring
  and the corner marks; blueGlow grows the blue key's light with irCharge (heat = frozen / reachable, dk = S.blueDeep / 4). Pictures
  are made once per key size (irSpr; `knock` clears the top left corner for the corner marks). Rules kept by every look: stay inside
  the key (only the veins cross the gap), half strength on a key that is also red / gold / green (irSoft), fade on a picked key
  (t.lit) and under the danger veil (iceMood.d), grow in from the edges when a key freezes (irGrow, t.iceT), and ice waiting to
  shatter keeps its look and its blue letter (iceFx entries with t below 0). Recorder: the steps in the round's "found" text, built on
  tools/record_with_sound.py (rest, a miss, all frozen + deepened, a trace over the ice and let go); stills are close-ups of the glass.
  Delete the frame folders after encoding: a 13 s recording is about 500 MB of frames and the disk filled up once.

## How to Play and the Service Manual (Chris 2026-11-18)
- How to Play is five short cards (spell, send, fill the tube, retune, radio parts): just enough to play. Its last card's A is DONE
  (back to the title; it points to the Service Manual under How to Play but doesn't open it, Chris 2026-11-18). Keep the cards short; detail goes in the manual.
- The Service Manual (MAN, MAN_SECS, manLayout, manFig, drawManual in index.html) holds every rule in depth with worked examples,
  printed like an old receiver's service booklet: cream paper, black and red ink, numbered sections, ruled tables, line drawings.
  Open from HOW TO PLAY on the title (its plates flip over to THE BASICS / SERVICE MANUAL, TSUB; B or a tap off them flips back;
  Chris 2026-11-18: the title menu stays three plates), or the pause menu (SERVICE MANUAL; the run stays paused).
  Contents: up/down + A opens a section; in a section up/down reads and B goes back (no left/right: Chris 2026-11-18). Touch: tap a line, drag to read, tap CONTENTS.
  Small screens (phone shell, Retroid) get bigger print (manSize: BK/HK).
- KEEP IT TRUE: tables come from the game's numbers (STACK, KEY_LADDER, KEY_MORE, VALUES, REQ_PAY, targetFor), but the words and the
  worked examples are hand-written: every rule or number change updates the section it touches in the same batch.
  The requests section shows as torn-out pages until the Stranger's Hat has been fitted once (hatKnown).
- Ice at rest: ICE_REST = 4, ice blocks with the blue key's level meter (Chris picked it 2026-11-18; keep it clear of the green key).
- The blue key's chip (Chris 2026-11-18): a bright rim marks the blue key apart from frozen keys, and the chip sits on that rim like a tag, on the top edge (bottom edge on the top row), so it never reads as the key below's.
- release.py refuses to build when code follows a // comment on the same line (the melter plate's draw was cut off that way 2026-11-17, which hid the picker's plates on every screen).
- The power-down (loss look 1) takes every key's extras with it, key by key (lossGone(i)): glows, the blue key's rim and tag, the green key's charge, the red key's ring; tags flash off with their key (lossChips). Anything new drawn for a key must check lossGone too (Chris 2026-11-18).
- Never say "boost" to the player (Chris dislikes the word; the game says "scores as if it were N letters longer"). The manual calls it LENGTH.
- Keys early (Chris 2026-11-19): while the red key is the only key, a key card is always a new key (an overdrive deals two new keys).
- wordok-r1 (open, 2026-11-19): extra signs that the traced word is good to send, additions only. WORDOK 0 as now, 1 dial lock-on, 2 tuning
  eye (green, above the right grille), 3 SEND lamp (above the left grille), 4 focus lock (corner brackets on the glass), 5 hot path, 6 SEND
  tag on the last letter. wordOkFx() draws them after drawFlyers. #wordok-N; videos with sound by scratchpad rec_wok.py pattern (busy glass
  #test-icerest-over, trace, word held, broken by one more letter, back, send).
- wordok decided 7 (reverse blink), Chris 2026-11-19: WORDOK = 7 in the game.
- wordok-r3 (open, 2026-11-19, Chris found 7 a bit much): 8 soft wash blink, 9 slow breathe, 10 only the word reversed (blinking),
  11 two quick blinks then a steady soft glow, 12 blinking block cursor. All fills follow the dial window (dialFill / dialClip, A.dialRows)
  so nothing lights over the bezel. The #wordok-N hash reads 2-digit numbers.
- wordok decided 8 (soft wash blink), Chris 2026-11-19: WORDOK = 8 (no big glow; the dial window takes a soft warm wash every half second).
- Last word (Chris 2026-11-19, it barely showed): LAST WORD flashes in on the dial at once, then again whenever nothing's been traced
  for a second and 2.5 s have passed since it last showed (lastIdle / lastWarn); while tracing it cuts in over the word for
  80 frames every 4 s (keep: setPath doesn't clear it). No extra tag on the dial (Chris 2026-11-19).
- Word list is neutral (Chris 2026-11-19): if it's a real word it goes in, whatever its tone; don't leave words out to avoid offense. Still no brand or company names, no first or last names.
- Swap screen (Chris 2026-11-19): the OUT frame uses slotBox (key slots, the gap, part slots); the panel grows to show what the part or key going out does (partNow / keyNow). keyNow skips a key's first ladder step (its desc says it).
- Picker menu hints (Chris 2026-11-19): when the plate row sits right under the cases (menuTight), the reroll/banish menu's control line takes the title's place at the top instead of printing over the plates.
- goldlook-r1 / greenlook-r1 (open, 2026-11-19): GOLDLOOK 1 gold letter, 2 shimmer, 3 shake, 4 gold setting, 5 gold letter + glow, 6 gold plate; GREENLOOK 1 green letter, 2 charge bar (left edge), 3 battery tag, 4 breathing ring, 5 corner lamp (bottom left). Videos by scratchpad rec_keys.py (scenes gold, goldover, green, greenover). Workshop near 256 MiB: dropped the decided green-r1, goldkey-r1, redkey-r1 media and topics.
- goldlook decided 2, the gold shimmer (Chris 2026-11-19): GOLDLOOK = 2.
- greenlook decided 4, the breathing ring (Chris 2026-11-19, found all the green options boring): GREENLOOK = 4.
- Acronyms (Chris 2026-11-20): common acronyms people say as a word go in (extra.txt: nato, nasa, jpeg, yolo, covid...); ones spelled letter by letter (FBI, USA, DIY) stay out.
- tally-r1 (open, 2026-11-20): the count-up when a word is sent (TALLY 0 off, 1 on the dial, 2 chips on the keys, 3 both). tallyStart/tallyStep/tallySkip; send() hands over to sendFly() after it. Videos by scratchpad rec_tally.py (JOKER through the red key with treble, amp, coil, green charge).
- tally r1 decided 3 (both); tally-r2 (open, 2026-11-20) on top of it: 4 sparks from the slots, 5 tidy chips, 6 live tube, 7 all three. Videos full screen by scratchpad rec_tally2.py.
- tally-r3 (2026-11-20): TALLY 8 = slower (x2.2), sparks lead each part step in order of operations; the step (chip and dial sum) lands with the spark; no sparks to the dial.
- Count-up: when it ends the letters fly with no part hits (sendFly(used, sc, {})), so slots don't flash a second time. release.py's comment check also catches '} // (...) code'.
- Count-up 8/9: the length is one chip '5 LETTERS X3' that the longer-parts' sparks update (X4). TALLY 9 scores the plain word first (2, letters, length), then the parts in order (tallyOrder).
- tally decided 9 (Chris 2026-11-20): TALLY = 9 in the game. The opening chip reads 'BASE +2' (the 2 every word carries); the manual's scoring section describes the count-up.
- tallyfx-r1 (open, 2026-11-20): TLP 1 phases (quicker within each part of the count, a beat between parts, soft sounds Sound.tlStep/tlWhoosh/tlTotal), 2 + roll-up (plain word chips gather into 'JOKER 45'), 3 one climbing tune, 4 both. #tlp-N on top of tally 9. Videos by scratchpad rec_tfx.py.
- tallyfx decided 2 (Chris 2026-11-21): TLP = 2, phases + roll-up. Speed still to be tuned after he plays it.
- Gold keys: any number in one word (up to 3) are filled together (goldFills, cached per letters); the most common word wins, a request-filling one first (Chris 2026-11-22: two gold keys + OAT found nothing).

- 2026-11-22 (Chris): he only plays on the GitHub site (installed as an app); never the Android app. release.py no longer writes dist/; dist/ and .github/workflows/android.yml are gone. Sharing his play log from the installed site: pause (Start) > SHARE PLAY LOG opens the phone's share sheet (newest 3 runs), or copies it where sharing isn't offered.
- 2026-11-23 (Chris): the pause menu's SOUND line became MUSIC and EFFECTS level rows (0..10 each, 10 = the standard mix, saved in lexsig.vol; the rain follows MUSIC). Left/right step, A switches off and back, a tap on the pips sets the level. M still mutes everything. Fixed: the Service Manual opened from pause didn't take up/down (move() asked pauseKey before manKey).
- 2026-11-23 (Chris): planned, not built yet: a Station Logbook in place of HIGH SCORES (records, a word library that never trims, charts, a personality type from the kinds of words sent). Type names so far: Edgelord (swears, crude words, slurs), TOO ONLINE (was Too Much Computer: too long, Chris 2026-11-23) (internet slang, said-as-a-word acronyms), Tile Shark (weird legal short words), Wordcel (long fancy words; name 'for now'), Doomer (dark words), Short Wave (mostly 3-letter words), Long Haul (7+ letters), Romantic, Gourmand (food). Dead Air was cut.
- 2026-11-23 (Chris): the Station Logbook is built. Title menu LOGBOOK (took HIGH SCORES' place) and the sign-off screen's LOGBOOK
  button (opens on the front page, like every way in: Chris 2026-11-23); dev panel LOGBOOK. It is the Service Manual's book engine with MAN.book = "log" (bookSecs() picks
  LOG_SECS or MAN_SECS; manOpen(from, book, sec)). Data: lexsig.book (never trimmed: every word's sends / best / first sent, a line
  per run, time on the air), filled by bookSync from plSave; the play log's runs are caught up on start (fills it the first time,
  closes runs left halfway). #test- pages don't write to it, except #test-book... pages. Pages: records, top ten, personality, most
  sent, best, longest, every word A to Z, charts of runs, words and parts. New book blocks: big, bars, cols, wgrid, ptype, logcover.
- Personality types: PTYPES in index.html (name, tagline, write-up, base = how often an ordinary player sends that kind). Word kinds:
  tools/wordlists/kinds.txt (edgelord, online, doomer, romantic, gourmand; edgelord also takes extra.txt's # crude section), written
  into words.js as window.LEX_KINDS by tools/words.py; tileshark (ENABLE-only words of 5 letters or less), wordcel (long and
  uncommon), short (3 letters) and long (7+) are worked out in kindsOf(). Type = the kind that stands out most (x1.15 its base, 3+
  sends) once 15 words are sent; nothing stands out: Easy Listening. A streak = the next one that stands out.
- 2026-11-23 (Chris: a best word's score means nothing without what made it): send() works out each word's breakdown (brOf over
  tallySteps: letters + base, each part's signal, length and its parts, each multiplier, green key / request added on) into the play
  log (words[].br) and the logbook keeps the best send's (BOOK.w[word][3]). Shown as the manual's framed example boxes (brEx): the
  best word on Records, the top ten on Best Words. Words sent before this show the play log's rougher numbers, marked as such.
- 2026-11-23 (Chris: a different song per retune, maybe 5, without losing how the sounds are tuned with the music): STATIONS in the
  Sound module. Station 0 NIGHT PULSE is the game's own music, unchanged (checked by rendering offline against the old build). Each
  station: band "pulse" (the game's synth: ch/rt chord loop) or "jazz" (the band-through-the-wall engine from workshop/music-r1.js:
  prog chart, piano/bass/brush/ride/lead), shift (semitones from station 0's A minor) and optional alt (its mode's 7 steps). Every
  pitched effect takes its note through P(m) / PF(hz) (key and mode of the station on now; identity on station 0); the beacon plays
  chordNow() (the band's current chord). Never give a new effect a fixed pitch: use q(midi) or PF(hz). Unpitched thumps, ticks and
  sweeps stay as they are. level = loudness matched to station 0 in 150 Hz..5 kHz. tune(i, sweep): the old station fades under the
  retune static, the new one starts on its first beat 0.55 s later. ROT = the retune order, [0] in the shipped game (no change);
  #...-stn-a-b-c sets it (and gives 5 retunes a night); dev panel STATION steps through all. Workshop topic "stations" r1 (clips
  rendered offline: tools/sound/render.js + station_clips.py, music + scripted effects, seeded random).
- Stations r1 decided (Chris 2026-11-23): LAST CALL TRIO is the second song: he likes its noir feel and that there's hardly any tune
  ("you kinda play the melody when you're playing"), so new songs are groove and chords with almost no lead. r2 (open): four
  candidates for a third song, jazz band with a `groove` (jGroove: bossa, bolero, serial; shuffle = the swing players with no lead):
  BACK ROOM BLUES, RAIN BOSSA, PALM ROOM, MIDNIGHT SERIAL; new players jOrgan, jPluck, jDrum, jRim, jShaker, jTick, jTheremin.
  A retune that changes station plays Sound.dial() (between-stations static: a narrow band of hiss sweeping, heterodyne whistles,
  crackle, a murmur) instead of the plain retune sound, and the new song starts 1.05 s later (Sound.next(gap)).
- Stations decided (Chris 2026-11-23, "just simple"): the game has two, ROT = [0, 1] (NIGHT PULSE, LAST CALL TRIO). Every night starts
  on the first (startNight calls Sound.home()); each retune turns the dial (Sound.dial) to the other, so two retunes come back. r2's
  four songs (stations 6..9) stay in the code for the Workshop only. A tip and the manual's retune section say so.
- 2026-11-23 (Chris: the Logbook should open on a leaderboard and good-looking cards of your numbers you can click into, then a way
  into everything, like How to Play leads into the manual; couldn't scroll back up). Workshop "logfront" r1: Chris picked LOGFRONT 1 Ledger (the default now);
  2 Stamped, 3 Chart (#logfront-N; 0 = the old cover and contents, the game's default until he picks). Front page = MAN.sec -1
  (lfBlocks / lfLay: lftitle, lfstamp, lfchart, lfboard, lfpodium, lfcards, lfall), contents = -2; selectable spots are the layout's
  items (row, x, w; lfNav moves, lfGo opens; MAN.fsel), MAN.via says where B goes back to. #...-bookdemo fills a made-up logbook in
  memory (never saved) for Workshop pictures and play links. Fixed: the contents' first line scrolls back to the very top.
  Front page cards (2026-12-06, audit leftover: tiles too small on phones): with two columns (phones, handhelds) a card that spells
  its word in tiles (best, most sent, longest) gets a row of its own; the tiles fill the card's width (capped at the picture's height)
  and each letter is the key lettering scaled to about half a tile (lfViz "keys").
- Every release: after pushing, check the GitHub site really deployed (`gh run list --workflow pages.yml -L 1`, wait with
  `gh run watch <id> --exit-status`); if it failed, `gh run rerun <id>`. On 2026-11-23 three deploys failed silently ("No artifacts
  named github-pages"), so the Retroid app sat on build 260 while the phone link had 262. pages.yml now retries the deploy once.
- 2026-11-23 (Chris): the song goes back to the original (ROT[0], Sound.home) on a new night, a new run and going back to the title
  (howExit), whatever is added later. Workshop "pers" r1: Chris picked PERS 1 (you vs everyone, the default now): the personality page without the list of every type, with a WHY in
  words (1 in N against an ordinary player, xLift) and a picture: PERS 1 you vs everyone bars, 2 needle meters (log scale), 3 more or
  less bars from an ordinary-player line (#pers-N; 0 = as before). PERS 1 shows every type in the comparison and WHAT EACH TYPE MEANS at the bottom (Chris 2026-11-23); a note explains the kind sent most if
  it isn't the type (his Tile Shark puzzle). bookdemo now looks like his logbook (a Doomer with 60 Tile Shark words).
- The Workshop artifact can hold at most 256 MB a version. On 2026-11-23 it hit that: the videos of decided rounds were dropped from
  the published page and workshop.json (their stills stay; the files stay in the repo). When a round is decided, drop its .mp4s
  from the next publish (files: {"img/...mp4": null}) and from its options' images.
- 2026-11-23 (Chris: collect everyone's play data wherever they play). The first time a player reaches the title, HELP TUNE THE
  TOWER asks (lexsig.share yes/no; pause menu SEND PLAY DATA switches it). With yes, plFlush posts finished runs from lexsig.runs (and
  runs left 6 hours) to https://idlelooping.com/api/plays/ (text/plain JSON {v, pid, owner, runs}); offline or failed posts wait and
  retry at start, after each night and run, when the page is hidden or left, on "online" and every 10 minutes; a run goes out while
  in progress and again whenever it has grown (lexsig.sent2: id -> how far it was when sent); the receiver updates the row until
  the run ends. The receiver is api/plays.js in the
  idleloopingwebsite repo: one row per run in table plays of the site's Neon Postgres database "lexicon-plays" (made through Vercel
  Storage, free plan; Vercel gives it DATABASE_URL), columns pid, run_id, owner, started, got, build, place, how_ended, reached, total,
  words, data (the whole run, jsonb). Read it with the Neon connector in claude.ai (run SQL on lexicon-plays). Tested live
  2026-11-23 from idlelooping.com and the GitHub site. The claude.ai link doesn't post (its page can't reach other sites); it keeps
  writing to its own "plays" database (ArtifactData), unless the player said no.
- 2026-11-23 (Chris): pause menu = RESUME, SERVICE MANUAL, LOGBOOK, OPTIONS (PAUSE.sub "opt": MUSIC, EFFECTS, SEND PLAY DATA, SHARE
  PLAY LOG, BACK; B or a tap outside goes back), the app's own items, then NEW RUN and QUIT TO TITLE at the bottom. SCREEN COLOR is
  gone (colorMode always 0).
- Quitting (Chris 2026-11-23): a run counts once a night has been cleared (reached > 1): quitRun() puts it in the top ten like any
  run (the run score only goes up) and the logbook keeps it as a run. Quitting or leaving on night 1 is a restart: its words still go
  in the logbook, the run doesn't (bookSync skips it; old ones are filtered out of BOOK.runs at start). Play data sends every run, quit
  ones marked end "quit".
- 2026-11-23: builds 269 and 270 stopped at start (black screen on Chris's Pocket 6) when the logbook already held a night-1 run:
  boot code called bookSave, which read BOOK_DEMO before its const line ran (TDZ). Fixed in 271 (BOOK_DEMO declared next to BOOK; boot
  cleanup in try). Rule: anything that runs while the script is starting must only touch names declared above it; test boot with a
  filled logbook (scratchpad crash.js seeds one), not only with empty storage.
- Personality type rates from real players (Chris 2026-11-24: real numbers, but the game stays fully offline). PTYPES base values are
  baked in and refreshed by hand with tools/kind_rates.js (header has the SQL export; each player counts once; blended with the first
  guesses with weight K=4 while players are few; writes tools/kind_rates.json). First refresh 2026-11-24: 4 players, 1,301 words.
  When the numbers stop moving between refreshes, set FROZEN and stop.
- Audit 2026-11-24 (two fresh agents, visual + functional). Timed game flow goes through later(frames, fn) (ticked in update(),
  cleared by resetFlow() on new run / quit), never setTimeout, so a night-clear can't fire into a new run. Ask notices answer only
  to A (B moves to NO THANKS). Every localStorage read checks its shape (bad data must not stop boot). Runs carry an id; a run with
  no end found at boot counts as "left" (past night 1 it enters the top ten). Button names in tips go through {B}/{X}/{START}.
  Open from the audit: the How to Play cards are small on phones and cover the part slots (drawHowCard placement).
  Audit scripts: scratchpad audit-func/t*.js (seeded states, each prints PASS/FAIL).
- Gold key word choice (Chris 2026-11-24: ?ORRY read LORRY). Group 0 (SCOWL 35, 36k words) has no order inside, so ties went
  alphabetical. tools/wordlists/scowl-common.txt counts how many of SCOWL's three everyday lists carry each size-35 word; words.py
  writes LEX_SUB0 (in 2 lists | in 0-1 lists) and goldRank() sorts gold fills by it. A fill that meets an open request still comes
  first. Ties inside a rank are still alphabetical (?AT reads BAT, not CAT): a true frequency list would fix that.
  Never put a release out before its tests finish (build 274 broke the screen: `show` was a const).
- Room light on wide screens (Chris 2026-11-25): the lamp's pool sits at the right edge; the edge darkening (buildRoom's v and the
  finish overlay's FIN.vig) is lifted where the lamp reaches, so the light builds to the right edge instead of going bright, then dark
  (it read as light from nowhere on the RP6). A visible lamp source may come later.
- 2026-12-31 (Chris: "there should be saving, continue or restart"): the run saves itself (lexsig.save; runKeep / runTick / runResume,
  above newRun). Written whenever the run settles (keys at rest, nothing in flight), from the first sent word on; phases play, report,
  shop, upgrade (swap and melt resume at the picker). With one saved the title says CONTINUE | NEW RUN (asks SURE?) | HELP | LOGBOOK
  (HELP is HOW TO PLAY: four plates are too tight for the long words); the pause menu's last line is SAVE AND QUIT. A loss or a new run
  clears it (runForget), and the last lamp going out does too, so quitting can't undo a loss. A run left still counts as it stands
  (the 2026-11-23 rule); continuing opens the same run id, so its line in the top ten, logbook and play data grows: any code that
  records a run must replace by id, never add. New run state goes on S as plain data (it's saved whole); state kept outside S, or
  counted in `frame`s, must be set again in runResume. #test-save[-step] is the only play test page that writes the save.
