# Aloha Montage — our demo

One example among many. Don't reuse its story, arc, shots, props or timings.

Demo: "ได้คู่ใหม่แล้ว คู่เก่าล่ะ" (28.5 s, 1080×1920, 30 fps) · poster `test.jpg` · source in `demo/`

After 12.12, list the old pair of sneakers in four steps. All on-screen Thai is approved copy; no claim appears.

## Story & structure

Shape: one object's journey through a process (four steps), then the place to do it.

- Hook (0–4 s): a blue band slams on the downbeat; the printed sneakers in a window cut to the band; "ได้คู่ใหม่แล้ว" on the band, "คู่เก่าล่ะ" on the sun block; the URL girder; four empty progress bars light one per sixteenth.
- Four tips (4–24 s, 5 s each, 2.5 bars): number on the sun block, label tag, title on the band, body block, then the product acts out the tip (smudges wiped off, viewfinder brackets on each angle, the scuff under a loupe, the size popping with its items); grounds alternate paper / ink; blue wipes at 3.75 and 13.75, hard cuts at 9 and 19.
- Silence (24–24.5 s): ink, one blue dot, true silence.
- End card (24.5–28.5 s): heaviest hit; logo upright; the website's search bar printed in a slanted window and circled at its search button; the URL stamped on the ink girder; CTA on the sun block; the mascot lands beside it.

## Shots

| # | Time | Format | Native move / note |
|---|---|---|---|
| 1 | 0.00–4.00 | hook package | hook lines at 0.25 / 0.5 (readcheck 3.45 s for 3.10 s needed) |
| 2 | 4.00–9.00 | tip unit, paper | `clean`: smudges wiped 5.0–6.4, check stamps at 6.5 |
| 3 | 9.00–14.00 | tip unit, ink | `angles`: sole, heel, size label snap at 10.0 / 10.5 / 11.0, box tile at 11.5 |
| 4 | 14.00–19.00 | tip unit, paper | `flaw`: scuff circled at 15.0, loupe pops at 15.5 |
| 5 | 19.00–24.00 | tip unit, ink | `size`: EU 42 pops at 20.0, items at 20.5 / 21.0 / 21.5 |
| 6 | 24.00–24.50 | silence beat | score and foley gated |
| 7 | 24.50–28.50 | end card, website document | the website is marked, not quoted |

## Score

120 BPM, D major machine ostinato (D D F# D A D E F#), spiccato cellos and staccato bassoon, staccato tuba / trombone on the beat, snare from tip 2, trumpet and horn motif, one rising xylophone note per step, keys stepping 0 / +5 / +7 / 0 per tip, timpani rolls into the wipes and the silence, D-major tutti with gong on the end card, one tubular bell. Foley: slams, stamps, windows, girders, whooshes, cloth scrub, shutter clicks, pops. Master −14 LUFS, peak −1.5 dBFS.

## Build notes

`content.json` holds every line and image (plus `action` per tip with its positions in image fractions: `stains`, `spots` + `extra`, `spot`, `size` + `items`). `index.html` draws, `audio/mix.py` scores from `events.json`, `build.sh` runs readcheck → events → video (13 s for 855 frames, 4 workers) → mix → mux → poster. Run it through `bash kit.sh film build <folder>`.

Pitfalls met: the hook missed reading time by 0.15 s at 1.0 s entry (moved to 0.25 / 0.5); a long body line ran under the girder (width capped at 760 px); the URL ran off frame (moved to x 330); marks below the band were hidden (keep them inside the window, y between the window rule and the band); the website screenshot carries unverified lines (ลงขายฟรี, ครบในแอปเดียว) and brand logos, so only the search bar is used. Labels on the product (ภาพประกอบ) were dropped at Kiak's request; tags must never cover each other (draw all brackets first, then all tags).
