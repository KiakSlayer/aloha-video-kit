# Brand Identity

Values live in `assets/tokens.json`. The designed version of this file is `ALOHA-CI-v4.pdf`. CI 3.0 (2026-12-17) added what v2 was missing. **CI 4.0 (decided by the team, 2026-12-22) changes one thing: teal became deep sea blue.** The logo shape, sun yellow, fonts and the mascot's shape and face did not change.

## 01. Idea: calm water, bright signal
Deep sea blue and white are the calm. Sun yellow is the one signal you should look at. If everything is yellow, nothing is.

## 02. Two registers
| | **Calm** | **Montage** |
|---|---|---|
| Where | App, web, LINE, support, email, pitch, print | TikTok, Reels, Instagram, Facebook posts, video |
| Ground | White, surface-alt | Paper #eef3f1 with light grain |
| Shape | Rounded 8, 16, 24, pill | Straight bands at 18 degrees, square blocks |
| Type | Kanit 600 and Noto Sans Thai | Kanit 700, very large |
| Photo | Full color, real items | One ink, printed on paper |
| Yellow | One badge or tag | One block |
| Feeling | I know what happens next | Stop, look at this |

Never mix them in one layout. The logo, blue, ink, Kanit and the voice hold them together.

## 03. Logo
- **Files:** `assets/logo/`. Master is `aloha-logo.svg`.
- **Versions:** stacked (default), mark (small spaces, app icon, avatar), badge (logo on a white disc, for photos and color).
- **Clear space:** the height of the letter A on every side.
- **Smallest size:** stacked 64 px or 18 mm. Mark 24 px or 7 mm. Under 64 px wide, use the mark.
- **Ground:** white or surface-alt. Paper in the Montage register. Everything else uses the badge.
- **Never:** recolor, stretch, rotate, outline, add shadow, retype the word, place in a band, animate the drawing.
- **Known limit:** the yellow word on white has a contrast of 1.49 to 1. It is a logo, so WCAG does not require more, but never depend on it to be read. Write ALOHA in text close by on small or low quality uses.
- **On dark, photo or color:** always the badge, the logo on a white disc (Brandbook v2.0).
- **To order (approved 2026-12-17):** a one-color version for stamps, parcel tape and engraving, from the original artist. Until it arrives, nobody draws one.

## 04. Color
| Token | Hex | RGB | CMYK (computed) | Job |
|---|---|---|---|---|
| brand-blue | #055c85 | 5 92 133 | 96 31 0 48 | Logo, mascot, big shapes |
| brand-sun | #fccf18 | 252 207 24 | 0 18 90 1 | The one signal |
| primary | #055c85 | 5 92 133 | 96 31 0 48 | Buttons, links, bands. The same blue as the logo |
| primary-hover | #00486a | 0 72 106 | 100 32 0 58 | Pressed |
| ink | #10292d | 16 41 45 | 64 9 0 82 | Text |
| ink-muted | #5a6c6f | 90 108 111 | 19 3 0 56 | Second text |
| surface-alt | #f5f8fa | 245 248 250 | 2 1 0 2 | Section ground |
| paper | #eef3f1 | 238 243 241 | 2 0 1 5 | Montage ground |
| success | #1e7a46 | 30 122 70 | 75 0 43 52 | Done |
| danger | #b42318 | 180 35 24 | 0 81 87 29 | Error, scam warning |

CMYK is a mathematical conversion. **Ask the printer for a proof before any print run.** Pantone: match by eye with a swatch book at the printer. No number is given because none was checked.

**Balance:** 70 white and neutral, 20 blue, 10 sun. **Tints:** blue 80 to 10, sun 60 and 30, for illustration.

**Contrast (WCAG AA needs 4.5 for text, 3 for large text and icons)**
| Use | Ratio | Result |
|---|---|---|
| ink on white | 15.25 | Yes |
| ink on sun | 10.22 | Yes |
| white on brand-blue and primary | 7.30 | Yes |
| brand-blue and primary on white | 7.30 | Yes |
| paper on primary | 6.51 | Yes |
| sun on primary | 4.89 | Yes |
| ink on brand-blue | 2.09 | No. Text on blue is white |
| sun on white | 1.49 | No |

**Charts:** blue #0470a5, amber #c98a00, violet #7b5ea7, clay #c8553d, in this order. Tested for color blindness on white. Amber is under 3 to 1, so label every series directly. Dark set is in the tokens.

## 05. Type
| Style | Font | Size / line | Use |
|---|---|---|---|
| display | Kanit 600 | 44 / 56 | Hero |
| h1, h2 | Kanit 600 | 32 / 44, 24 / 34 | Titles |
| h3 | Kanit 500 | 18 / 28 | Cards |
| price | Kanit 600 | 20 / 28 | Prices |
| body | Noto Sans Thai 400 | 16 / 26 | Text |
| button | Noto Sans Thai 600 | 15 / 22 | Actions |
| caption | Noto Sans Thai 400 | 13 / 20 | Details |
| montage-hook | Kanit 700 | 96 to 150 on 1080 | Social headline |

Thai needs tall lines: at least 1.25 times for headlines, 1.6 for text, or the marks above and below collide. Break lines between words, never inside one. No letter spacing on Thai. No all caps except ALOHA. Both fonts are free under the Open Font License.

**Gap:** the folder holds Kanit 400, 600 and 700. Add Kanit 500 for h3.

## 06. Layout
- **Phone:** 4 columns, 16 margin, 12 gap. **Desktop:** 12 columns, 1200 wide, 24 gap.
- **Space:** 4, 8, 12, 16, 20, 24, 32, 48. **Radius:** 8 input, 16 card, 24 banner, pill button.
- **Montage canvas (1080 x 1920):** keep words inside x 60 to 960, y 160 to 1500. Bands at 18 degrees, rising to the right.

## 07. Icons
Lucide, 2 px line, round ends, one color. Icon in `primary` on a `primary-soft` tile. Trust set, fixed in v2: check badge (verified), shield with lock (protected payment), truck (tracked delivery), coin with a return arrow (refund), id card (seller profile). No rainbow tiles. An icon never stands alone for a promise.

## 08. Photography
- **Real item first.** Daylight, plain ground, the whole item in frame.
- **The six shots:** front, back, label or serial area, worst flaw, in use or with scale, everything in the box. Cover private numbers.
- **Show flaws.** Never retouch a scratch out (v2). A circled scratch builds more trust than a perfect studio shot.
- **People:** real Thai people, hands holding real devices, everyday settings (v2). Written consent.
- **Scam news screenshots:** only on problem slides or warning content, faces blurred (v2).
- **Never:** AI-made images of a real listing, brand shop photos passed off as the item, a visible ID card or slip.
- **Montage:** the same photo in ink on paper, background removed, one object.

## 09. Mascot: น้อง Aloha
From Brandbook v2.0:
- Use it to make a moment friendly: hero banners, onboarding, empty states, video intros, celebrations.
- It does what the user is doing: cart (buying), box (receiving), phone (listing).
- Body is deep sea blue, face stays the same. The current files are the original renders with the body color shifted (2026-12-22). Ask the 3D artist for new renders in #055c85. Never recolor, distort or add a mouthful of teeth.
- Never in a scary, sad or violent scene. Beside a scam warning it reassures. It is never the victim or the scammer.
- One per frame. It never replaces the logo. 2D versions match the 3D shape and face.

In the Montage register it appears on the end card only (Montage standard).
**Files:** cart and unbox, 640 px, so print only up to about 5 cm at 300 dpi.
**Missing:** the phone pose, plus standing and waving. Order from the original 3D artist. **Original 3D file: To fill.**

## 10. Motion and sound
- **Calm:** 120, 200, 320 ms, `cubic-bezier(0.2, 0, 0, 1)`. Move only to show cause. Respect reduced motion.
- **Montage:** 120 BPM, cuts on the beat, bands slide along the 18 degree line. Full rules: `../motion-lemo/_style/STYLE.md`.
- **Sound:** steady machine rhythm, D major, loudness around -14 LUFS. Every video must work muted.
- **Money** is a Thai banknote, never a coin with a ฿ sign.

## 11. Accessibility
Text 4.5 to 1. Touch area 44 px. Visible focus: 2 px ring, 2 px away. State = icon + word + color. Captions on every video. Alt text says what the item is and its condition.
