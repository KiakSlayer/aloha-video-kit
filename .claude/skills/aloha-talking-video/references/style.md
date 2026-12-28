# Where the style comes from, and what went wrong once

## The references Kiak sent (29 Dec 2026)
Measured, never copied. Kiak: "Learn how they use these sound effects and apply it to our videos", and for the editing: these reels and the guide.

| Reference | What they do | Here |
|---|---|---|
| [justdodani](https://www.instagram.com/p/DVMJJeCiHsw/) | Three layers on one cut: a riser of about 2 s, a whoosh on the cut, a heavy hit right after | Once, on the turning point |
| [mattashbee](https://www.instagram.com/p/DbfgOBztZQR/) | A whoosh on everything that moves, a key click per typed word, a light flash | `AIR`, `key`, `LEAKS` |
| [viewcci](https://www.instagram.com/p/DcwlTN3uitC/) | One sound per job, "pick two or three and use them the same way" | A job keeps its sound inside a video |
| [wasaymedia](https://www.instagram.com/p/C-SVGMXN3fM/) | Riser, swoosh, shutter, typing | A shutter only when a camera is on screen. No glitch: nothing we show makes that sound |
| [clean style](https://www.instagram.com/p/DTK_xqoD4Q7/) | Zooms that snap in a third of a second, then drift; words without a box; a bigger coloured key word | `SNAP`, captions |
| [socialcontentking](https://www.instagram.com/p/DXL9nodDevc/) | Pictures and logos behind the head, a darker room | `pic`, the blue tint |
| [milleemd](https://www.instagram.com/p/De2SEI7JP8r/) and [guide](https://milleemd.com/guides/claude-x-remotion/) | A title through the hook, two or three words on the exact word, short pauses, graphics off the face | `title`, `CAPS`, `TIGHT` |

## The numbers (in `talk.py`; change them only if Kiak asks)
| | |
|---|---|
| Snap | 11 frames, starts 4 frames before the word, so the fastest frame is on the word. A full-screen cut lands exactly on it |
| Size of the speaker | `talk` 1.12 to 1.17, `in` 1.36 to 1.31, `pic` 1.045 to 1.065 |
| Caption size | 74, key word 104, Kanit SemiBold, soft dark shadow, white and #fccf18 |
| Caption place | Centre at 1470 to 1510: on the chest and inside Instagram's 4:5 crop |
| Room | 60% #06222f over the background, a soft blue light behind the head |
| Loudness | -14 LUFS in all. Music about 25 dB under the voice, small swishes 13 to 14 under, main hits 3 to 7 under |

## What went wrong once
- **A pale line around the hair** from the bright wall. Solved in the tool; still look at the hair in stills when a dark photo is behind.
- **A face in a photo hidden by the speaker's hair.** Lower `height` (800 to 860) and move `focus`.
- **A sentence that matters on screen for 0.7 s.** The payment rule needs about 2 s: give it its own shot and let it start with the first word.
- **Labels on top of each other or of the logo.** Look at the frame where both are up, not only at each caption.
- **Chat bubbles appearing over the photo that was still leaving.** The tool now waits; keep a chat on a `pic` without a photo.
- **A riser over words.** The line became harder to understand. Lower the riser first, then the hit, then that shot's `air`.
- **A riser that peaked early.** `riser/build` does; `riser/air`, `riser/rush` and `riser/swell` end on the cut. Read the peak second in the output of `sounds`.
- **Speakers change facts.** In the first three videos the seller got the wrong nationality, a promise was added after the payment line, and a passed-on story was told as fact. All were cut or corrected on screen. Compare every time.
- **Automatic transcripts of Thai are unreliable**, also for checking. That is why `check` compares known text with the voice instead.
