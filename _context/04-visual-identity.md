# Visual Identity

**CI 3.0 (Kiak 2026-12-17) adds to this file:** Calm and Montage looks, paper, tints, chart colors, photo, print and motion rules. See `../brand/identity.md`. Every value below still holds.

Source of truth: Brandbook v2.0, now CI 4.0 (`brand/ALOHA-CI-v4.pdf`, owner Kiak). It wins over past posts and older files. Also read: logo SVG and PNG, 2 mascot images, `tokens.json`, 9 past-post images. Colors read from images are marked "detected" and are approximate. Updated 2026-11-02. Anything not confirmed is "To fill".

## Files in `brand-assets/`
| Asset | File | Notes |
|---|---|---|
| Primary logo, vector | `logo/aloha-logo.svg` | Approved master (Kiak, 2026-11-02), wave recolored to deep sea blue 2026-12-22. Two fills only: #055c85 and #fccf18 |
| Mark (wave and sun), vector and PNG | `logo/aloha-mark.svg`, `.png` | Transparent PNG |
| Stacked logo, PNG | `logo/aloha-logo-stacked.png` | Transparent, default lockup |
| Logo badge, PNG | `logo/aloha-logo-badge.png` | Logo centered on white, square 1000x1000 |
| Mascot cart pose | `mascot/aloha-mascot-cart.jpg` (+ `-transparent.png`) | 640px, white background original |
| Mascot unbox pose | `mascot/aloha-mascot-unbox.jpg` (+ `-transparent.png`) | Transparent versions are plain background removals. Check edges at large sizes |
| Tokens | `tokens.json` | Colors, type, spacing, radius, shadow (light and dark) |
| Fonts | `fonts/` | Empty. Download Kanit and Noto Sans Thai from Google Fonts into this folder |

## Colors
**Deep sea blue replaced teal on 2026-12-22 (team decision).**
**Brand (confirmed from the logo SVG):** brand-blue #055c85 (wave, mascot body), brand-sun #fccf18 (sun, wordmark).
| Token | Hex | Use |
|---|---|---|
| primary | #055c85 | Interactive elements (buttons, links, bottom bar). The same blue as the logo. White text on it is 7.3:1 |
| primary-soft | #e8f2f8 | Chips, info panels, secondary buttons |
| highlight | #fccf18 | One promo or attention element per screen. Text on it is on-highlight |
| on-highlight, ink | #10292d | Text on yellow, primary text |
| ink-muted | #5a6c6f | Captions, secondary text |
| surface, surface-alt, line | #ffffff, #f5f8fa, #d9e4ec | Grounds and borders |
| success, danger | #1e7a46, #b42318 | States only, always with icon and word |

Dark-mode values and pitch-only phase colors are in `tokens.json`.
- Balance: about 70% white and neutrals, 20% blue, 10% yellow. One yellow element per screen.
- Text on blue is white, never ink (2.1:1). Never yellow text on white.

**Detected in past posts (approximate):**
- Yellow highlight #f8c818 in the IG-01 cover and FB-02 banner, close to brand-sun.
- FB-02 uses the old brand color, roughly #0898a8 to #1898a8. Do not reuse it.
- Black text, roughly #080808, on IG slides. New work uses brand ink #10292d.
- FB-01 poster: bright blue, roughly #2868e8. Off-brand: new work uses deep sea blue #055c85, not this blue.
- Red label (กลโกง) and orange app button appear in posts and are not brand colors. To fill: is red allowed for warnings (brandbook danger is #b42318)?

## Fonts
- Headlines, prices, social cover text: Kanit (SemiBold 600, Medium 500 for h3). Body and UI: Noto Sans Thai (400, 600). Retired: TT Norms Pro.
- Styles: social-hook 56/68, display 44/56, h1 32/44, h2 24/34, h3 18/28, price 20/28, body 16/26, button 15/22, caption 13/20.
- Fonts are confirmed per the brandbook (Kiak, 2026-11-02). Font files are not yet in `fonts/`.
- Do not mix Thai and English in one headline unless it is a brand or product name (iPhone, ALOHA).
- Thai text in images: render in Canva or code, not inside AI-generated pixels.

## Logo rules
- Smiling wave with a sun above, wordmark ALOHA in yellow below.
- Stacked PNG on white or surface-alt. Mark for app icon, avatars, headers under 64px wide. Badge for photos, video and colored backgrounds. The badge is the Facebook and TikTok profile picture. In TikTok and Reels it appears in the end card only.
- Clear space: height of the "A" on every side. Minimum size: 64px wide (stacked), 24px (mark).
- Never recolor, stretch, rotate, outline or add effects. Never put it on a photo without the badge.
- Past posts: logo top center on carousel slides, top left on the FB-02 banner, and centered inside the PromptPay QR in IG-05. Logo inside a QR is not covered by the brandbook. To fill.
- Write ALOHA in capitals always.

## Mascot น้อง Aloha rules
- Soft glossy 3D character in deep sea blue with big eyes and a small open smile, the logo wave come to life. Keep body blue and face unchanged.
- Never recolor, distort, add teeth, or place it in scary, sad or violent scenes. In scam-warning content it is reassuring beside the warning, never the victim or scammer.
- One mascot per frame. It never replaces the logo. 2D versions for TikTok must match the 3D shape and face.
- Show it doing what the user does: cart for buying, box for selling or receiving, phone for listing.
- Poses available as files: pushing a cart, opening a box. Poses seen in past posts but not in `brand-assets/`: standing and waving (FB-01 footer), holding a phone and a tote bag (FB-01 app hero). To fill: source files for those.
- Uses: hero banners, onboarding, empty states, TikTok intros, celebrations. Not used in the 7-slide scam carousel.
- Use the transparent PNGs on colored grounds. Originals have a white background.

## Photo and footage style
- Product photos: real items on clean light backgrounds, daylight. Show condition honestly, never retouch out scratches. Lifestyle: real Thai people, hands holding real devices, everyday settings.
- Scam news or chat screenshots only on problem or warning content, faces blurred. IG-04 blurs names in the quoted chats.
- Past posts also use cutout product shots on white (iPhone, sneakers, headphones, camera), app screenshots in a phone frame, a simple A, B, C diagram, and a PromptPay QR comparison.
- Footage: Captions on screen for every spoken line. Voiceover conversational Thai. Founder-to-camera 45 to 60 seconds and app screen recordings of 45 seconds appear in the vault calendar. Camera, lighting and editing style: To fill.
- Icons: Lucide rounded line, 2px stroke. Trust icons: check-badge, shield-lock, truck, rotate-ccw coin, id-card.

## Layout patterns seen in past posts
- **Scam carousel (IG-01 to IG-07):** white ground with a light gray icon pattern. Logo top center. Numbered title "ข้อที่ N:" in large black bold text, then a proof visual, then 2 to 4 lines of body. Key words colored (the old brand color), highlighted (yellow band) or labeled (red). Cover is a black banner with a warning sign. Last slide: link, buyer and seller bullets, call to shops.
- **FB-01 poster:** left column text with headline triplet, 3-step "how to list" strip, app screenshot in a phone frame on the right, rounded feature strip (free listing, free shipping, easy payment, refund), footer with mascot, store badges and QR.
- **FB-02 banner:** the old brand color and white, product cutouts around a phone, three white proof tiles, yellow CTA button with chevron.
- Rounded pills, soft cards, mascot and logo recurring. The brandbook rules apply: radius-md cards, radius-lg banners, pills for buttons.

## Sizes per platform
| Use | Size | Source |
|---|---|---|
| TikTok, Reels, Stories | 1080x1920 (9:16) | Given by you and Brandbook. Hook in top third, max 2 lines |
| Instagram feed and carousel | **1080x1440 (3:4)** | Kiak decision 2026-11-02. 4:5 is dropped for Instagram |
| Square | 1080x1080 | Given by you |
| Facebook link or ad | 1200x628 | Given by you |
| Facebook feed | **1080x1350 (4:5)** | Kiak decision 2026-11-02, matches Brandbook section 09 (1:1 or 4:5). Not changed by the Instagram decision |
| Profile picture | Badge, square | Brandbook. Pixel size: To fill |
| Facebook cover | Focus categories plus core line | Brandbook. Pixel size: To fill |
| LINE rich menu | Browse, Sell, Help, Track order | Pixel size: To fill |

Past posts were exported at: IG slides 1536x2048 (3:4, matches the new standard), FB-01 1638x2048 (4:5), FB-02 1731x909 (about 1.9:1). Safe-zone margins per platform: To fill.

Shape and spacing tokens (radius, spacing scale, shadow): see `brand-assets/tokens.json`.

## To fill and conflicts
**To fill**
- Font files in `brand-assets/fonts/` (fonts themselves are confirmed).
- Mascot files for the standing, waving and phone poses.
- Rules for a logo inside a QR code, red warning labels and orange accents.
- Safe zones, and pixel sizes for the profile picture, Facebook cover and LINE rich menu.
- Footage style: camera, lighting, editing, music (no video provided).
- Original photo files.
- Phase-traction #7b5ea7 and phase-scale #f2a516 (pitch only) still need checking against the deck file.

**Conflicts**
None open. Brandbook section 09 lists Facebook as 1:1 or 4:5, and Kiak's Facebook standard is 4:5. The brandbook PDF has not yet been updated with the Instagram 1080x1440 size: Kiak to add it.

## Sources
- Brandbook v2.0 sections 02 to 06 and 09; `brand-assets/` files; 9 past-post images; vault Content Calendar; Kiak decisions 2026-11-02

## Assumptions
- Colors marked "detected" were sampled from compressed images and are approximate.
- The brandbook PDF was renamed from v1 to v2 to match its cover.

## Open questions
- Kiak: add the Instagram 1080x1440 size to the brandbook PDF?
- Can you supply the other mascot poses and the font files?
