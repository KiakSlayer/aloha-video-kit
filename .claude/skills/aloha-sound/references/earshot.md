# earshot: which sound, when

`earshot` makes 922 sounds. The goal is not a well-behaved set of effects. It is that **nobody could swap this video's effects into the last one.** Owner, 25 Dec 2026: "I don't want each video to have the same generic sound."

## 1. Pick a world first

A world is one real place this story could happen in. Take every effect from it, also the editing jobs: in a workshop a title lands as a hammer, in a wardrobe as a cupboard door. Do not use a world from the last three log rows.

| World | Fits stories about | Sounds |
| --- | --- | --- |
| Shop counter | buying, prices, being paid | `cash_register/open` `bell/shop` `typewriter/key` `clip/snap` `drawer/wood` `coins/handful` `paper/card` |
| Packing bench | packing, repairing, making | `tape/peel` `bubblewrap/pop` `paper/crumple` `hammer/nail` `hit/wood` `scissors/cut` `ratchet/wrench` |
| Desk | rules, forms, study, lists | `stapler/desk` `pen/click` `pencil/write` `page/turn` `stamp/press` `book/shut` `shredder/paper` |
| Phone | chat, apps, listing, scams | `phone/vibrate` `tap/glass` `send/lift` `receive/drop` `notify/pair` `toggle/up` `delete/drop` |
| Photo studio | photos, condition, details | `shutter/film` `camera/shutter` `dial/click` `switch/lamp` `clapperboard/clap` `bulb/burst` |
| Wardrobe | clothes, bags, shoes | `zipper/pull` `cloth/rustle` `belt/buckle` `leather/grab` `velcro/rip` `scissors/snip` `cupboard/shut` |
| Toy box | toys, games, kids, fun facts | `toy/squeak` `dice/roll` `cards/shuffle` `ball/bounce` `balloon/burst` `pinball/play` `ping_pong/rally` |
| Kitchen | food, cafes, recipes | `cup/set` `spoon/stir` `kettle/boil` `toaster/pop` `plate/set` `egg/crack` `glass/clink` `pan/sizzle` |
| Front door | delivery, meeting, arriving | `doorbell/ring` `door/knock` `step/wood` `lock/key` `bag/drop` `envelope/tear` `door/open` |
| Street | going out, travel, bikes | `step/concrete` `bicycle_bell/ring` `skateboard/roll` `car_door/slam` `pass/car` `turn_signal/tick` |
| Music room | audio gear, records, nostalgia | `record/scratch` `crackle/vinyl` `stop/tape` `sticks/count` `rim/shot` `snap/finger` `switch/panel` |
| At home | clearing out, furniture, evenings | `drawer/slide` `curtain/draw` `floor/creak` `sofa/sit` `switch/light` `key/table` `window/open` |
| Stage | results, contests, launches | `drum/roll` `applause/audience` `party_popper/pop` `gavel/strike` `whistle/referee` `buzzer/deny` |
| Clock room | waiting, deadlines, exams | `clock/ticktock` `stopwatch/tick` `clock/mechanical` `timer/done` `bell/desk` |

Not here? Make one from the video's own subject: `bash kit.sh earshot sounds --search "<thing>"`.

## 2. When a moment gets a sound, and which kind

Ask what the moment **means**, then find that job in your world. The ids below are the plain choice when the world has nothing.

| The moment | It needs | Plain choice | Do not |
| --- | --- | --- | --- |
| A big word lands | Weight that matches its size | `heavy_drop/floor` `timpani/hit` `hit/wood`; small words `thump/soft` | Hit every title. One heavy, the rest light |
| Words appear one by one | One key or tap per word | `typing_key/light` `typewriter/key` | Lay a typing loop over it |
| A thing comes in, or leaves | Air that arrives, or fades. Big thing low, small thing thin | in `swoosh/in`, out `swoosh/out`, small `swipe/cloth`, paper `slide/paper` | Whoosh on every cut |
| A thing is put down | The material it is made of | `land/wood` `cup/set` `book/place` `bag/drop` | Use one thud for all materials |
| A new step or page | Something turning over | `page/turn` `paper/page` `drawer/slide` | Change it halfway through the video |
| A step number | A note, one step higher each time | `note/marimba --pitch ...` or the sampler | Use the same note four times |
| A label or chip appears | Tiny and dry | `tick/wood` `pop/pluck` `tap/knuckle` | More than four in a row |
| Right, safe, done | Short, going up or closing firmly | `tick/glass` `success/fifth` `lock/latch` | A fanfare for a small tick |
| Wrong, refused, a scam | Low, going down, or a sudden stop | `error/knock` `buzzer/deny` `paper/ball` `delete/snip` | A scary boom, if the brand reassures |
| A photo is taken | One shutter | `shutter/film` `shutter/dslr` | A shutter on a normal cut |
| Money moves | The till or the paper, once | `cash_register/open` `paper/card` | Coins, if the picture shows a banknote |
| A message goes or comes | Up when sent, down when received | `send/lift` `receive/drop` | A real app's own sound |
| Waiting | A slow tick with room around it | `clock/tick` `clock/ticktock` | Music at full level under it |
| Just before the reveal | A rise, or silence. Silence is stronger | `rise/air` `drum/roll` `rise/breath` | Use it twice |
| The reveal | The main effect: the realest sound in the story | From the world | A stock impact |
| The closing ask | One bell or door, once | `bell/desk` `doorbell/ring` `elevator/ding` | A logo sting and a bell together |

**No sound** is right when: the last effect was less than a quarter of a second ago, the music already marks the moment, nothing on screen changes meaning, or someone is speaking the important word.

## 3. The generic pack: two per video at most

These make every video sound like every other edit: `whoosh`, `swoosh`, `whoosh_big`, `whoosh_fast`, `pop/soft`, `ui_pop`, `impact`, `boom`, `sub_drop`, `cut_hit`, `riser`, `shine`, `glitch`, `slam/title`, and everything that starts with `pro_`. Use at most two different ones, quietly, never as the main effect. `repeats.py` counts them. The one exception: ALOHA's own recordings, where Kiak chose the editor's set (skill `aloha-talking-video`).

Swap them for something from the world: a whoosh becomes `cloth/flag` or `curtain/draw`; a pop becomes `cork/pop` or `tick/wood`; an impact becomes `cupboard/shut` or `heavy_drop/floor`.

## 4. Make it this video's own

- **Name the sound:** `bash kit.sh earshot make --sound zipper/pull --seed 731 -o zip.wav`. Plain words also work, but when earshot lacks the sound it picks the nearest: "leather handbag clasp" gave a closing door. If the answer says `the pick is a guess`, do not use it: search again or build it.
- **Shape it**, from -1 to 1: `--size` (big or small object), `--bright` (close and crisp, or dull), `--hard`, `--ring`, `--space` (the room), `--energy`. Give all effects in a video about the same `--space`, so they sit in one room.
- **Count it:** `--events 3` for three knocks or steps.
- **Tune it:** `--pitch Bb5` for sounds that ring, a note of the chord playing there.
- **Build what is missing**, from parts:
  ```bash
  bash kit.sh earshot build "a shoebox opened, tissue paper" --no-listen --part "a lid lifted, sound=slide/paper" --part "tissue paper rustling, for 1 s, sound=paper/crumple" -o box.wav
  ```
  `bash kit.sh earshot recipe --list` shows 99 finished examples.
- A new `--seed` is a new take of the **same** sound. It does not count as a new effect.

## 5. Before you render: the cue sheet

Write it, then read it once without the video. It should tell the story by itself.

| Second | On screen | It means | Sound | Main? |
| --- | --- | --- | --- | --- |

- Exactly one main effect, and it was not in the last three videos.
- About six to ten different sounds in 30 seconds. The same job keeps the same sound.
- No more than two sounds shared with any one of the last three videos.

## 6. Good to know

Run it as `bash kit.sh earshot make ...`. `make`, `build --no-listen`, `sounds` and `recipe` work. The listening commands (`describe`, `match`, `timeline`, `critique`) need an extra that this kit does not install, so you cannot check how a sound is heard. Say so.
