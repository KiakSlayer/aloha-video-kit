# Sound: Aloha
**Two kinds of video, two sets of rules.** No face, made from code or pictures (montage films, Remotion): everything below. Our own recordings of people talking: the section "Talking videos" and the skill `aloha-talking-video`. Neither set leaves ALOHA.

Method, sources and the repeat check: skill `aloha-sound`. Picture and foley rules: `STYLE.md` §7.

**Vibe:** a clean, cheerful machine that works for you
**Always:** 120 BPM (the picture is cut to it), sampled CC0 instruments, no voice, foley on every printed action, a rising note on each step number, one heavy hit on the end card, -14 LUFS
**Change every film:** `CELL` and `MOTIF` (a new figure, not the same notes in a new order), the key or the `KEYS` path, and the lead instruments. Let the story choose: money held in Escrow can wait on a held breath, packing can sound like a work bench, a scam warning is lower and calmer
**Effects (no-face films):** pick one world per film and choose the sounds that fit it, also for the slams, wipes and stamps. Any cleared source below, mixed freely. At most 2 stock editing sounds (whoosh, pop, boom, riser and the like), never as the main effect
**Repeats:** fine now and then, not as a habit. See "What may come back"
**Never:** `audio/mix.py` copied with the tune still inside; the D major `D D F# D A D E F#` figure again
**Source:** the score is written in each film's `audio/mix.py` with the sampler. `soundkit.py` (this folder) does the plumbing: effects from any source, timing, silence, master. It holds no notes, so copying it copies no tune. Remotion films (`motion/`): make a track the same way and put it in `motion/public/music/`

## Where sounds come from
Start from what the moment needs, then take the best fit. `earshot` is one option, not the default.
| Source | Good for | In `mix.py` |
|---|---|---|
| Sampler, about 97 real instruments | All music. Also effects: `woodblock`, `cajon`, `claps`, `triangle`, `timpani`, `gong2`, `sleighbells` can be a stamp, a tick or the end hit | `K.E(...)` in the music, `K.own('tick', S.hit('woodblock', 'a'), 'sampler: woodblock, CC0')` as an effect |
| `earshot` | Real objects: zips, tape, paper, doors | `K.fx('stamp', 'stamp/press', 41)`, must say `clean` |
| Code (`core/audio/sfx.py`, `pluck.py`) | Clicks, thumps, plucked strings, music box | `K.own('thud', X.thump(), 'code, ours')` |
| Our own recording | The real product: a zip, a box, a shutter | `K.own('zip', '<path>', 'recorded by <who>')` |
Anything else: find the licence first. Not clearly allowed for business means no.

## What may come back
| | Rule |
|---|---|
| Small sounds (key, paper, shutter, stamp, tick) and instruments | May return. At most 2 effects shared with any one of the last three films, and an effect used in two films in a row sits out the next one |
| A world | May return, not in the next film |
| Main effect, opening hit, end hit | Not the same as in the last three films |
| Tune | Always new. A returning theme only if Kiak asks for one |
Test: with eyes closed, could you tell this film from the last one? If not, change more.

## Talking videos (own recordings)
The editor's set is wanted here, so the limit of 2 stock editing sounds and the 120 BPM do not apply. Chosen by Kiak on 29 Dec 2026.
- A whoosh on every camera move and picture, big for a picture, thin for a zoom. A key click per typed word.
- Once per video, on its turning point: riser, whoosh and heavy hit together.
- 2 to 4 real sounds from the story's own world, one of them the main one.
- A new, very quiet piece of music under the voice (about 25 dB below it) that stops for a breath before the turning point.
- Still true: a new tune and new effects for every video, at most 2 effects shared with an earlier one, nothing taken from a reel, a row in the log. Speech wins over every effect.
How to make them: `.claude/skills/aloha-talking-video/SKILL.md`.

## What the owner said
| Date | Heard | Said |
|---|---|---|
| 29 Dec 2026 | The three finished talking videos (v2) | "I like this editing style. For generic rules, I mean for no-face videos. For editing like this where I have my own recordings make it this way." And: "Make sure that this style stays in Aloha only not mixup with other projects" |
| 29 Dec 2026 | Talking videos v1 (few effects, no music) | "Learn how they use these sound effects and apply it to our videos", with four editors' reels ([1](https://www.instagram.com/p/DbfgOBztZQR/), [2](https://www.instagram.com/p/DcwlTN3uitC/), [3](https://www.instagram.com/p/C-SVGMXN3fM/), [4](https://www.instagram.com/p/DVMJJeCiHsw/)). So for talking videos: a whoosh on every move, one riser, whoosh and hit on the turning point, clicks on typed words. This overrides "at most 2 stock editing sounds" there, not in the montage films. Answer to v2 the same day: "Keep V2 delete V1", and yes to keeping its quiet music |
| 25 Dec 2026 | Asked: a short Aloha sound that returns on every end card? | "No need". So no logo sound; each end card gets its own hit |
| 25 Dec 2026 | Christmas sound rules | "I'm not saying that we should only use earshot but you can utilize from any sources that we have. Some sounds or musics can be repeated. But if you just use it for every video then that's not a good thing" |
| 25 Dec 2026 | Aloha videos | "I don't want each video to have the same generic sound. Utilize earshot and when to use each sound fx" |
| 23 Dec 2026 | All projects | They keep using the same thing over and over. Global method, each project adapts it to its own vibe |

## Worlds
**Used:** old shop (261224), book and parcel (261225), packing bench (261227), phone (261228). Not the same one twice in a row.

**The product has its own sound. Start there:**
| Product | Sounds |
|---|---|
| Shoes | `step/wood` `step/concrete` `velcro/rip` `cloth/rustle` |
| Bags | `zipper/pull` `belt/buckle` `leather/grab` `bag/drop` |
| Clothes | `cloth/rustle` `zipper/jacket` `scissors/snip` `cupboard/shut` |
| Cameras | `shutter/film` `dial/click` `switch/small` `camera/shutter` |
| Toys, games | `toy/squeak` `dice/roll` `cards/shuffle` `ping_pong/rally` |
| Audio, music | `record/scratch` `crackle/vinyl` `switch/panel` `stop/tape` |
| Phones, gadgets | `phone/vibrate` `tap/glass` `toggle/up` `keyboard/laptop` |
| Books | `book/place` `page/turn` `paper/page` |
| Furniture, home | `drawer/slide` `sofa/sit` `floor/creak` `curtain/draw` |
| Kitchenware | `cup/set` `plate/set` `spoon/stir` `pot_lid/set` |
| Bicycles | `bicycle_bell/ring` `bicycle/freewheel` `ratchet/wrench` |

**What the picture's actions mean** (names in `events.json`):
| Action | Its sound should say | Example: shoes | Example: camera |
|---|---|---|---|
| `slam` (title band lands) | something heavy is put down | `cupboard/shut` | `clapperboard/clap` |
| `type` (words) | one small touch per word | `tap/knuckle` | `dial/click` |
| `stamp` (word or URL printed) | pressed and final | `stamp/press` | `switch/small` |
| `wipe` (scene change) | something is pulled across | `curtain/draw` | `drawer/slide` |
| `girder` (URL bar slides in) | quiet, never the main effect | `slide/panel` | `slide/panel` |
| `pop` (label) | tiny and dry | `tick/wood` | `tick/metal` |
| `marker` (circle) | a pen on paper, or nothing | `marker/whiteboard` | `pencil/write` |
| `final` (end card) | the one heavy hit | `heavy_drop/floor` | `door/slam` |

Money is a banknote on screen: use `cash_register/open` or `paper/card`, never a coin.

## Log (newest first)
The films Kiak's side has made. Videos made with this kit are logged in `working/sound-log.md` on each computer; check both before choosing.

| Film | Music: lead, key, tempo | Effects | Source |
|---|---|---|---|
| talking 03_bookshop-president v2 (chosen by Kiak over v1, 29 Dec 2026) | Flute over viola pizzicato, F major lifting to G when the part-timer becomes president, 112; very quiet under the voice | Editor's set in a bookshop: page and gust whooshes, riser and wide hit, lift ding (main), flyer, pencil, book, thock keys, shop bell | Sampler, earshot |
| talking 02_camera-clerk v2 (chosen by Kiak over v1, 29 Dec 2026) | Hang drum over electric bass, A minor opening to C, 92; stops before the name Alipay | Editor's set with a camera: cape and pass whooshes, riser and sub hit, phone ring (main), shutter, dial, heartbeat, desk bell | Sampler, earshot |
| talking 01_ebay-broken v2 (chosen by Kiak over v1, 29 Dec 2026) | Bassoon and contrabass pizzicato, G minor, clarinet in G major after the turn, 106; dead stop on "silence" | Editor's set at an auction: swell and broom whooshes, riser and deep hit, gavel (main), laptop keys, drawer | Sampler, earshot |
| talking 03_bookshop-president v1 (replaced by v2, deleted) | None, on purpose: talking video | Bookshop and lift: lift ding (main), flyer rip, pencil, book, page, wooden door, book shut | earshot |
| talking 02_camera-clerk v1 (replaced by v2, deleted) | None, on purpose: talking video | Camera and phone call: phone ring (main), shutter, dial, clock, film wind | earshot |
| talking 01_ebay-broken v1 (replaced by v2, deleted) | None, on purpose: talking video | Drawer and auction: gavel (main), dead button, keys, knock, drawer | earshot |
| 261228-xmas12-listgift v2 | Finger-picked nylon guitar, E major, 120 straight; claps, shaker, bass. Stops dead at the refused photo, home strum when the listing goes live | Phone: listing chime (main), key clicks, stapler, cork | Sampler, earshot |
| 261227-xmas9-packing v2 | Marimba and kalimba, C major, 120 in 3-3-2; log drum, box, accordion joins for the lid | Bench: tape (main), bubble wrap, paper, hammer, box lid | Sampler, earshot |
| 261225-xmas6-escrowgift v2 | Hand chimes over harp, a music-box waltz, E flat major, 120 in 3/4; runs down to a clock while the money waits | Till once when the seller is paid (main), book, cloth, drawer | Sampler, earshot |
| 261224-xmas4-checkgift v2 | Clarinet over walking bass, B flat major, 120 swung; vibraphone answers each tag | Old shop: tag clip (main), typewriter, shutter, latch, shop bell at the end | Sampler, earshot |
| 261228-xmas12-listgift v1 (replaced by v2) | "Form filling" figure D F# A F# B D A C#, D major, 120 | Montage foley | Sampler |
| 261227-xmas9-packing v1 (replaced by v2) | "Packing bench" figure D A D E G F# E A, D major, 120 | Montage foley | Sampler |
| 261225-xmas6-escrowgift v1 (replaced by v2) | Pizzicato and marimba, sleigh bells, G major, 120; waits with a ticking woodblock | Montage foley | Sampler |
| 261224-xmas4-checkgift v1 (replaced by v2) | Machine ostinato, sleigh bells and glockenspiel, D major, 120 | Montage foley | Sampler |
| 261217-s3-escrow | The demo's figure again, D major, 120 | Montage foley, coin, lock | Sampler |
| 261214-s1-sneakers | The demo's figure (same script as the demo), D major, 120 | Montage foley | Sampler |
