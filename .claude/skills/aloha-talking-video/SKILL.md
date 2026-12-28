---
name: aloha-talking-video
description: "ALOHA only. Edit a recording that the ALOHA team filmed themselves (someone talking to camera, a sketch, hands on a product, an interview) into a finished 9:16 video in the style Kiak chose: snap zooms, real photos and logos behind the speaker, word by word Thai captions, a whoosh on every move, one riser and hit on the turning point, quiet new music, ALOHA end card. Use it whenever someone says they filmed, recorded or shot something, drops a .MOV or .mp4 in raw/ or Downloads, or asks to edit, cut, caption, add sound effects to or make a new version of a talking video, even if they only say \"I finished recording\" or \"edit it like the last ones\". Not for videos without own footage (that is aloha-motion) and never for another project."
---

# ALOHA talking videos

Turns a recording into a finished vertical video in one fixed style. Kiak compared two styles on 29 Dec 2026, kept this one, and said: "I like this editing style. For editing like this where I have my own recordings make it this way."

## Which rules apply

| The video | Style | Sound rules |
|---|---|---|
| **Own recording** (this skill) | This one | The editor's set is wanted: whooshes, riser, hit, key clicks. "At most 2 stock editing sounds" does **not** apply |
| **No face, made from code or pictures** | `aloha-motion` (Aloha Montage) | The generic rules: own world per film, at most 2 stock editing sounds |

**ALOHA only.** Kiak: "Make sure that this style stays in Aloha only not mixup with other projects." So do not copy this skill, its numbers or its sounds into a shared skill or another project, and do not bring another project's look in here. The tool refuses folders outside this kit's `working/`.

## Before you cut
Read `_context/08-claims-register.md`, the script or idea if there is one (ask for it), and `motion-lemo/_style/SOUND.md`. Then hold on to these:

- **Real pictures only.** Inserts are real photos or real logos from the internet, never drawn or generated. Kiak's rule. Licence must allow business use, credit goes in the post caption: `references/photos.md`.
- **What was said must be true.** People improvise. Compare every fact, name, year and number with the register before it becomes a caption. Wrong: cut it, or correct it on screen with a label. A story that is only passed on gets the label "เรื่องที่เล่าต่อกันมา".
- Payment and seller identity: only in the register's words, and only in videos Kiak cleared for it. Not sure? Ask Kiak before finishing.
- Captions show what is really said, so a spoken ครับ stays. The post caption has no ครับ or ค่ะ. No em or en dashes anywhere. No prices or guarantees the plan does not state.
- One call to action, the same in voice and end card. The logo is on the end card only, untouched.
- Do not change a real person's face, body or words. Cutting out the background is fine.
- The recording stays on this computer. Never upload it, never edit the file in `raw/`.
- Never post. People do that, after Kiak has seen the video.

## Folders
```
working/<campaign>/raw/<NN>_<slug>_take<N>.MOV      the recordings, untouched
working/<campaign>/edit/plans/<NN>_<slug>.py        the plan: cuts, shots, captions, sounds
                        plans/<NN>_<slug>_music.py  this video's own music
                        assets/<NN>_<what>.jpg      photos and logos, credits.json
                        build/<NN>_<slug>/          made by the tool, can be deleted after posting
                        <NN>_<slug>_v1.mp4          what people look at
                        review.md                   one section per video
```
If the recording is in Downloads, ask, then move and rename it into `raw/`.

## Steps
`T="bash kit.sh talk"`, `E=working/<campaign>/edit`. First time on a computer: `bash kit.sh setup`.

1. **Listen.** `$T $E hear <recording>`: what is said, with seconds, and where the pauses are. About 2 minutes per minute of recording, so run it in the background. Its words are a guess, often wrong for names.
2. **Look.** `$T $E frame <recording> 3 <out.jpg>`, open it, read `FACE` from the grid.
3. **Choose the story.** Cut false starts, repeats and slips; keep the last good try. Open on the strongest line, not a greeting. Find the **turning point**, the one line the video exists for. Then list which words need a picture.
4. **Get the photos.** `references/photos.md`.
5. **Write the plan.** `references/plan.md` has the format and a skeleton; `references/style.md` the numbers and the mistakes already made. The plans of the three approved videos are in `examples/`. Borrow their shape, not their sounds.
6. **`$T $E prep <video>`**: tightens pauses, times every word, prints the timeline. Fix and repeat; it takes seconds.
7. **`$T $E cutout <video>`** in the background (about 3 minutes per minute of video), while you write the music.
8. **`$T $E stills <video> <out.jpg>`** and look at every frame: is the face free, are words readable, does each picture show what is being said? Add seconds to look at a moment: `stills <video> out.jpg 12.4 12.6`.
9. **Sound.** `$T $E sounds <video>`, then `$T $E music <video>`, then `prep` again. See below.
10. **`$T $E picture <video>`** (about 3 minutes per minute of video, background), then **`finish <video>`**, then **`check <video>`**. Act on each LOOK line, or say why it is fine. When only sound changed, `prep` and `finish` are enough: the picture is not drawn again.
11. Pull a few frames out of the finished file and look at them. Then write the review section and hand over.

`finish` saves the next free `_vN`. While nobody has seen a version yet, redo it in place with `finish <video> v1`. After that, make the next number and keep both until one is chosen.

**Several videos:** plan and draw them side by side. Keep it to two `picture` steps at once (each already runs as two halves), and choose all music and effect sets together so they differ from each other.

## The style in short
- **Camera:** something changes every 2 to 3 seconds, never more than 4.5. A zoom snaps in 11 frames with motion blur, then drifts.
- **Behind the head:** photos and big numbers sit behind the speaker, logos and labels above the head. The room is tinted deep sea blue. A few photos fill the screen for a second or two.
- **Captions:** on the chest, no box, two to four words, each word appearing as it is spoken, the key word bigger in ALOHA yellow.
- **Hook:** a title stays through the first line. Frame 0 is complete, because it is the cover.
- **Pauses** over 0.26 s are shortened to 0.13 s.
- **End card:** 2.6 s, white, logo, one yellow call to action, alohamarketplace.app.

## Sound
Follow the skill `aloha-sound` for method, licences and the mixer, with these choices for ALOHA's own recordings:

| Moment | Sound | How often |
|---|---|---|
| Camera move or picture | Whoosh: bigger for a picture, thin for a zoom. The tool places them from `AIR` | Each one, two sounds taking turns |
| The turning point | Riser, then whoosh and heavy hit on the same word, one yellow light sweep (`LEAKS`) | **Once per video** |
| The hook word | A short hit | Once |
| Words typed on screen | One key click per word | When typing is shown |
| A real thing on screen | Its own sound: gavel, phone, book, shutter | 2 to 4 per video, one of them is what people remember |
| End card | A closing sound and one bell or hit | Once |

- **Same jobs, new sounds.** Choose another whoosh, hit, riser and world for every video; share at most 2 effects with an earlier one. Write the ids and new seeds in `SOUNDS`.
- **Music: a new, quiet piece per video**, about 25 dB under the voice (`MUSIC_LUFS = -30`). It holds its breath just before the turning point and changes there (key, lead or an added instrument). Never reuse a tune.
- Leave one or two moves silent on purpose (`'quiet': True`) where silence says more, such as "เงียบกริบ".
- **Speech wins.** Under a riser or hit that overlaps words, start at -6 for the riser and +1 for the hit. `check` names lines an effect covers.
- **Repeat check**, with `R="bash kit.sh repeats"`:
  - effects: `$R $E/build/<video> $E/build`. `TOO GENERIC` is expected here and fine; `SAME FILE` and `SAME EFFECTS` are not.
  - tune: `$R $E/plans/<video>_music.py $E/plans`. Look only for `SAME TUNE`.
- Never take sound from a reel or a "comment SFX" pack.
- Add a line to `working/sound-log.md`.

## Hand over
Run `aloha-claims-check` on the spoken and written text, then add to `review.md` per video: file and length; what was cut and why; what was added or corrected on screen; seconds worth listening to; the post caption ready to copy (with the "ภาพจาก ..." credit line and #ALOHAMarketplaceThailand first); 5 first lines with 1 recommended (`aloha-thai-copy`); the photo table (file, source link, author, licence).

Tell the person in a few plain lines: where the file is, what to look and listen for, what needs a decision. Say that you cannot hear the sound; never write "approved" before they said so. End with Sources, Assumptions, Open questions.

## Limits
- One recording file per video. Several clips: join them first with ffmpeg into a new file in `raw/`, then times run through the joined file; use `'face'` on shots framed differently.
- The cut-out expects a person facing the camera. For hands, products, walking or several people moving, use the camera mode `film` (the recording as filmed, no cut-out) and check stills.
- Recordings in HDR would look pale. Check with `ffprobe` that `color_transfer` is `bt709`; if not, convert this one first and ask them to switch HDR video off on the phone.
