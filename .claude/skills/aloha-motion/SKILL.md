---
name: aloha-motion
description: Make a finished 9:16 ALOHA video without any filmed footage, in the Aloha Montage style, from an approved Thai script and product pictures. Use it whenever someone asks to animate a script, make a no-face or faceless video, a tips video, a Reel or TikTok from text or product photos, or says "make the video", "animate this" for ALOHA. Not for recordings the team filmed themselves (that is aloha-talking-video).
---

# Aloha Montage: videos without footage

Someone filmed themselves, a product or a place? Use `aloha-talking-video` instead: other style, other sound rules.

The style: ink and paper with one deep sea blue and one yellow block, Kanit type on slanted bands, product pictures that act out the text, cut on a 120 BPM beat. Rules: `motion-lemo/_style/STYLE.md`. Look at `styleframe.jpg` and `test.jpg` there first.

## Hard rules
- Input is approved Thai copy. No copy yet: `aloha-thai-copy` first. Do not invent copy here.
- Every stat or promise on screen is `verified: true` in `_context/08-claims-register.md`. Run `aloha-claims-check` on the text before building.
- No price, discount or guarantee unless the brief states it. No em or en dashes. No ครับ or ค่ะ.
- Never alter the logo or the mascot. In scam warnings the mascot is a calm companion, never the victim or the scammer.
- No label such as "ภาพประกอบ" on product pictures. Show the product whole and large.
- Never publish. People do that.

## Make a film
1. **Copy the closest film folder** to `motion-lemo/<YYMMDD>-<name>/` (the date is the posting date):

| Copy | When | Its actions |
|---|---|---|
| `motion-lemo/_style/demo` | Product tips with a photo | `clean` `angles` `flaw` `size` |
| `motion-lemo/261217-s3-escrow` | How something works, no photo needed. It also has a cover | `pay` `escrow` `stop` |
| `motion-lemo/261227-xmas9-packing` | Steps done by hand. Best example of the sound helper | `photo` `wrap` `fill` `seal` |

2. **Write `content.json`**: `label`, `hook` `{lines[2], image}`, 3 to 5 `tips[]` `{title, body, image, action, ...}`, `end` `{cta, website, site}`. Optional `tipSeconds` (6 when a body line is long) in the escrow and packing films.
3. **Add product pictures** to `assets/`, from `_assets/products/` or real photos the team owns.
4. **Pick the action that shows what the title says.** Positions are fractions of the picture, 0 to 1 (add `--q grid=1` to a still to read them):
   - `clean` + `stains: [[x, y, r], ...]`: smudges are wiped off, a check stamps.
   - `angles` + `spots: [[label, x, y], ...]` + optional `extra: [icon, label]` (`box`, `bag`, `lace`): brackets and a shutter on each part.
   - `flaw` + `spot: [x, y]`: a scuff is circled and magnified.
   - `size` + `size: [unit, number]` + `items: [[icon, label], ...]`: the number pops, then each item.
   - `pay` + `methods: [..]`, `escrow` + `parties: [buyer, seller]`, `stop` + `stamp`.
   - Nothing fits? Write a new action in `index.html` (`ACT`): one clear physical change on the beat, readable with the sound off, and give it a sound.
5. **Check single frames**: `bash kit.sh film still motion-lemo/<film> 2 6 11 16` saves them in `stills/`. Look at one frame in the middle of each action and at the end card: nothing clipped, nothing covered, readable at phone size.
6. **Write new sound**: skill `aloha-sound`. A new `audio/mix.py` every time, with the helper `motion-lemo/_style/soundkit.py` (`Kit`: `E` for a note, `fx` and `cue` for an effect, `finish` for the master). A film outside `motion-lemo/` cannot find that helper. Use `261227-xmas9-packing/audio/mix.py` to see how it works, not for its tune. Delete the copied `audio/fx/` if there is one.
7. **Build**: `bash kit.sh film build motion-lemo/<film>` (a few minutes, run it in the background). It checks reading time (every line must say OK), draws the picture, plays the score, masters to -14 LUFS. Result: `out/film.mp4` and `out/film.jpg`.
8. **Only the sound changed?** `bash kit.sh film sound motion-lemo/<film>`, then `bash kit.sh swap <last mp4> motion-lemo/<film>/out/mix.wav <next version mp4>`.
9. Look at frames of the finished file, run `bash kit.sh repeats motion-lemo/<film> motion-lemo`, add a line to `working/sound-log.md`, and hand over with the caption.

**Cover:** the escrow film has one: `bash kit.sh film still motion-lemo/<film> 0 --q cover=1 --prefix cover_`.

**Timing:** hook 4 s, each tip 5 s (the action starts 1 s in), half a second of silence, end card 4 s.

## Limits
- No voice and no filmed footage. Put screen recordings between clips in an editor such as CapCut.
- The two mascot poses (cart for buying, box for selling or receiving) are all there is.

Hand over with Sources, Assumptions, Open questions. Say that you cannot hear the sound.
