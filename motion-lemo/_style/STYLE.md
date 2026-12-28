# Aloha Montage (阿罗哈蒙太奇) — Style Prompt

Based on Constructivist Montage (kino-montage) from Lemo-Opuscar.
Default size: 1080×1920.

> Real Aloha material (the website, the app, product photographs) printed as one ink-and-paper poster with a single blue, and cut on a machine beat. Diagonal bands carry the Thai type; windows cut along the axis hold the products; the website is marked like a document; numbers count, and one yellow block per screen holds the key number or the call to action.
> References (grammar only): Soviet montage cinema of the 1920s (counting, machine rhythm, A + B → idea), constructivist posters and photomontage (steep diagonals, photo cut-outs with geometric blocks, type as structure). Never copy their shots, layouts, slogans or lettering, and never name them in the film.

## 1. Essence, and what it is not

1. **Evidence, recut.** Every picture is real material about Aloha: alohamarketplace.app and app screenshots, product photographs, shown whole and large. The argument comes from how they are cut and set, not from illustration.
2. **One printed sheet.** All material is converted to the same two-tone print (ink → paper); blue is the only colour laid on top, yellow appears once per screen as the key block.
3. **The beat is the editor.** Cuts, slams, wipes and counts sit on a 120 BPM grid; sections accelerate by halving shot length.
4. **Type is structure.** Thai words and numbers are beams: on a −18° band, as solid blocks, stacked. Never floating captions.
5. **Many sellers, one machine.** Many items, hands-free product cut-outs, counts; no person or face is ever the protagonist (faceless channel).

Not a slideshow or a keynote: no centred headline with bullets, no slide transitions, no header bars. Not soft brand motion: no rounded bubbles, no bounce-and-wiggle mascot animation, no gradients. Not Swiss Motion Graphics: asymmetric, diagonal, no grid of white space.

## 2. Materials & rendering

- **Four kinds of element only**: **bands** (blue or ink, along the axis), **windows** (rectangles or parallelograms holding a product photo or a screenshot), **cut-outs** (products on paper, with a printed ink rule along the window edge), **type blocks**. Plus one paper-fibre texture over everything.
- **The print grade** (one function for products and screenshots, done in the page on load): luminance → percentile stretch 0.8 / 99.4 → S-curve `x + s·(x−0.5)·(1−|2x−1|)·2`, s = 0.32 (screenshots 0.18, they keep their UI) → `rgb = INK + (PAPER − INK)·g`.
- **Exempt from the grade**: the logo and น้อง Aloha. They appear only on the end card, upright, in their own colours, never cut, tinted, rotated, flipped or bordered.
- **Screenshots** of alohamarketplace.app or the app are the documents. Marked only with a blue ellipse round a heading, the URL or a button, or a blue marker bar over a sentence that is a `verified: true` line of `_context/08-claims-register.md`. Never mark a claim that is not in the register.
- **Product photos** only from `_assets/products/` (or AI images). Contained, never cropped: the whole product fills a tall window (top edge y 560 at x 0), graded hard (`printGrade(im, .42, 2, 98.5)`) so it reads at feed size. No label on the picture: the audience does not need to be told it is an illustration (Kiak, 2026-12-07).
- **Paper fibre**: a fixed seeded noise canvas multiplied over the frame at α 0.5; grain 3 added by `mux.sh`.

## 3. Colour logic

| Role | Value | Use |
|---|---|---|
| Deep sea blue (primary) | `#055c85` | bands, wipes, wedges, marker ellipses and bars, leaders, the one winner in a comparison |
| Ink | `#10292d` | type, beams, window rules, dark grounds, the URL girder |
| Paper | `#EEF3F1` | ground, reversed type |
| Sun (key) | `#fccf18` | one element per screen: the key-number block or the CTA block, ink type on it |

- Everything photographic is ink-on-paper. Blue is never laid on blue: a blue block on a blue ground becomes ink. The old teals are not used (replaced 2026-12-22).
- Alternate grounds to make cuts land: paper scene → ink scene → paper. In an acceleration the ground alternates blue / ink per cut.

## 4. Type & subtitles

| Use | Face | Size (1080×1920) |
|---|---|---|
| Thai display, hooks | Kanit Bold 700 | 96–150 px on bands and blocks |
| Big numerals | Kanit Bold 700 | 260–420 px, letter-spacing −8 |
| Body | Kanit SemiBold 600 | 44–52 px, ink block, paper type |
| Tags (step label, action labels) | Kanit SemiBold 600 | 26–34 px on an ink tab, letter-spacing 2 |
| URL | Kanit Bold 700 | 52–64 px on the ink girder |

- **Safe area**: key type inside y 160–1500 and x 60–960 (TikTok and Reels UI). The lower part may carry bands and ground only.
- **Placement**: along the −18° axis on a band, or as an ink / blue / sun block; never centred on the frame, never a header.
- No subtitles and no narration by default. On-screen text follows `readcheck.mjs` (Thai counts as "other": characters ÷ 15 + 1.5 s), fully in frame.
- Customer copy in Thai, no em or en dashes, every claim from the register.

## 5. Edit grammar

- **Grid**: 120 BPM (beat 0.5 s, bar 2 s). Every cut, slam, wipe and count lands on a beat, half-beat or sixteenth. The page exports these times as `window.EV`; the mix reads the same list.
- **Units**: a hook of 2 bars, then one tip per 2 bars (4 s, its title and body held for reading), the website on the end card. A section may accelerate by halving (0.5 → 0.25 → 0.125 s, never under 3 frames) with no text in it.
- **Cut rule**: adjacent scenes conflict in direction (left / right slam), value (paper / ink ground) or geometry (band / window).
- **Nothing static for more than a second**: a slow push in the window, a drifting girder, a counter.
- **Transitions inside the medium**: *blue wipe* (a 220 px blue band at 72° sweeps the frame in 0.25 s on the downbeat), *slam* (0.08–0.2 s along the axis, hard stop, frame shake 3–18 px), *flash cut* (one frame of paper at 50–80 %), *hard cut* between grounds of opposite value, *iris* (a blue ellipse on a screenshot opens onto the next scene).
- **The URL girder**: alohamarketplace.app rides an ink band along the axis in every scene; it slams in with the scene.
- **One silence**: half a bar of nothing (ink frame, one blue dot) before the end card's heaviest hit.

## 6. Formats

| Format | How it looks |
|---|---|
| **Hook package** | a blue band slams along the axis; a window cut to the band's edge holds the printed product; the hook words stamp one per eighth; the highlighted word sits on the sun block |
| **Tip unit** | the step number on the sun block, the step label on an ink tag, the title along a blue band, the body on an ink block, the product in a window with a blue ellipse on the detail that matters |
| **Count** | step numbers 01…04 stamp as the film goes; a progress row of ink bars along the top |
| **Acceleration** | product windows tilted ±4–6°, ground alternating blue / ink per cut, a counter of items jumping per cut (graphic, not a fact) |
| **Website document** | a slanted window holds the graded alohamarketplace.app screenshot; a blue ellipse is drawn round the URL or a button; the circle becomes an iris onto the end card |
| **Silence beat** | ink frame, one blue dot |
| **End card** | paper ground; logo upright and untouched; the URL stamped on the ink girder; the CTA on the sun block; mascot untouched, one, beside the CTA |

## 7. Sound palette

This is the family, not the tune: write a new figure for every film and log it in `SOUND.md` (owner, 23 Dec 2026).

- **Score**: original, 120 BPM, sampled instruments. Lead, key and figure change per film; one rising note per step number; the heaviest hit on the end card. The first films' D major machine ostinato is retired.
- **Foley for every printed action**: slam, stamp, wipe, iris, marker. Which sound does each job comes from the film's own world (`SOUND.md`), not a fixed set.
- **Layers**: no voice; music and foley only. Master to −14 LUFS, peaks limited to −1.8 dBFS before `mux.sh`, 25 ms fade at sample 0.

## 8. Native moves

1. **The website is marked, not quoted**: the screenshot is circled in blue where the viewer should act.
2. **The picture acts out the text**: every tip has an `action` in content.json, and the product does what the title says, on the beat after the title lands:
   - `clean`: ink smudges on the shoe, a cloth band sweeps them off, a blue check stamps.
   - `angles`: viewfinder brackets snap onto each named part with a shutter flash, a blue tag stays; an extra tile (box) pops last.
   - `flaw`: a scuff printed on the product, circled in blue, then a loupe pops up magnifying it.
   - `size`: the size number pops in a blue badge (back easing, the biggest type in the scene), then what goes with the item pops one tile per half beat on the band's edge.
   New actions follow the same rule: one clear physical change, on the beat, readable with the sound off.
3. **Count the steps**: numbers stamp on the beat, the progress row fills.
4. **Silence, then the heaviest hit** into the end card.

## 9. Pitfalls of the medium

- **Text in the TikTok UI zone**: keep key type above y 1500 and left of x 960.
- **Type on a band running off frame**: place it from the band's centre line (point + normal), not by eye.
- **Blue on blue**: a blue block on a blue ground disappears; switch it to ink.
- **Two yellows**: one sun block per screen; the CTA scene has no yellow number.
- **The mascot or logo in the grade or on a band**: never; end card only, own colours.
- **Marking an unverified line** on the website: only register lines get a marker bar.
- **Ink type over a window**: give it a paper tab or keep it clear.
- **Short labels in an acceleration** fail reading time: keep text out of fast cuts.
- **A hit at sample 0** overshoots in the AAC encode: fade the first 25 ms.

## 10. Engine

- `demo/index.html`: one Canvas 2D page, stateless `render(t)`, 1080×1920; content from `content.json` (hook, tips, end card: see the skill `aloha-motion`). Helpers after kino-montage: `txt()` (registers text for readcheck), `slam()`, `band()`, `withClip()`, `cover()`, `printGrade()`, `onAxis()`, `shake()`.
- `demo/audio/mix.py`: score and foley from `events.json`, sampled with `$LIB/core/audio/sampler.py`.
- Render with `bash kit.sh film build <film>`; `build.sh` runs readcheck → events → video → mix → mux.
- Techniques: `$LIB/styles/kino-montage/DEMO.md` and its `demo/`.

## 11. Variation space

The agent decides per film: which formats, which product and screenshot, the order of tips, whether an acceleration appears, tempo (110–130 BPM), the axis angle (−15° to −24°).

Our demo: [DEMO.md](DEMO.md).
