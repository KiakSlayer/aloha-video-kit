---
name: aloha-sound
description: "Sound for any ALOHA video: compose new music, choose a few effects by their job, use only sources a business may use, mix, and check for repeats. Use it whenever an ALOHA video is made, edited or re-scored, even if nobody mentions sound, or when someone says music, sound effect, SFX, whoosh, same sound again, เพลง, เสียงประกอบ, เอฟเฟกต์เสียง."
---

# ALOHA sound

This skill is the method. ALOHA's taste is in `motion-lemo/_style/SOUND.md`: read it first, it wins on taste. This skill wins on licences.

**Two kinds of video, two sets of rules.** No face: the generic pack is limited to two effects per film. Our own recordings: the editor's set is wanted (whooshes, riser, hit, key clicks), see `aloha-talking-video`.

Kiak's complaint in December 2026 was the same sound over and over. It came from copying scripts with the tune still inside. So: keep the family, write a new piece every time.

## 1. Decide, from this video's story
1. What is it about, and what should the viewer feel?
2. Does it need music? No is a fine answer when speech is strong or the post gets a trending sound in the app.
3. What on screen has a sound of its own? A page, a zip, a phone. Real things come before editing sounds.
4. What differs from the last three videos in the log (`SOUND.md` and `working/sound-log.md`)? Change at least two of: lead instrument, melody, key, rhythm. No-face films stay at 120 BPM.
5. Which one real place do the effects come from? `references/earshot.md` lists worlds and says which sound fits which moment.

## 2. What we may use
| Source | For | Business use |
|---|---|---|
| Sampler, 97 recorded instruments in `~/lemo-opuscar` | Music, first choice | Yes, CC0. Avoid `piano` and `drum_kit`: they need a credit and an extra download |
| `bash kit.sh earshot ...` | Effects | Yes. Every answer must say `clean` |
| Code (`core/audio/sfx.py`, `pluck.py`) | Clicks, thumps, plucked strings | Yes, ours |
| Our own recording | The real product | Yes |
| A song, a reel's sound, film or game voices, a "comment SFX" pack | Never | No |
Anything else: find the licence first. Not clearly allowed means no.

## 3. Music
Instruments and ranges: `~/lemo-opuscar/core/audio/INSTRUMENTS.md`. Write the notes in the video's own file: `plans/<video>_music.py` for a talking video, `audio/mix.py` for a no-face film. The shared helpers (`bed.py`, `soundkit.py`) hold no notes on purpose.

Give it a shape: a start, one thing added or removed per section, a breath before the main moment, a real ending. Vary force and timing a little.

## 4. Effects
Read `references/earshot.md` before choosing. Then:
1. List the moments with their second: new screens, labels, typed words, the one reveal, the closing ask.
2. Find the reveal. Only that one gets a riser and a big hit.
3. Choose two or three more jobs and leave other moments silent. A job keeps its sound inside one video.
4. The hit lands on the frame, not the start of the file. The tools do this from the second you give.
5. Effects that ring (bell, glass, chime): `--pitch` with a note of the chord playing there.

## 5. Mix and check
- Levels: -14 LUFS, true peak -1 dB or lower. Music about 25 dB under a voice in talking videos. It must make sense on a phone speaker and with the sound off.
- The project tools mix for you: `talk ... finish` and `film build`. Alone: `bash kit.sh mix cues.json <out folder>`.
- Heard over the music? `bash kit.sh balance <music.wav> <effects.wav> <seconds, or events.json>`. The main effect about +5 dB or more.
- Repeats: `bash kit.sh repeats <this video's sound folder or script> <folder with the other videos>`. `SAME TUNE`, `SAME FILE` and `SAME EFFECTS` mean change it. `TOO GENERIC` means change it in a no-face film; in a talking video it is expected.
- Only the sound changes on a finished video: `bash kit.sh swap <old video> <new sound.wav> <new video, next number>`. The picture is not touched.
- Add a line to `working/sound-log.md`: video, music (lead, key, tempo), effects, source.
- You cannot hear it. Say so, and name the seconds the person should listen to. Never write "approved" before they listened.
