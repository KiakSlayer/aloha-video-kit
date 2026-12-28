---
name: aloha-brand
description: Apply the Aloha Marketplace brand (voice and visual identity) to any copy or visual, and review existing work against it. Use this skill whenever creating, editing or reviewing Aloha captions, posts, scripts, ads, LINE messages, carousels, decks, banners, thumbnails or any image that shows the logo, the mascot น้อง Aloha or brand colors, even if the user never says "brand". Also use for "is this on brand", "check this design", or before any Aloha draft is posted. Delivers a quick-reference card plus a pass/fail brand-check.
---

# Aloha Brand

Applies the Aloha brand to copy and visuals. The card below is a fast reminder only. The source of truth is CI 3.0 in `brand/`, with claims and glossary in `_context/`, so read them first. Files change, and a stale memory of a hex code is how off-brand work ships.

## Step 0: read before any work
Read these in full, every time:
1. `brand/context.md` (the brand in one page)
2. `brand/voice.md` for copy, `brand/messaging.md` for lines and calls to action
3. `brand/identity.md` for visuals, with `_context/04-visual-identity.md` (sizes, files)
4. `_context/09-glossary-th-en.md` (approved Thai wording, banned wording)

Then, if the work contains any stat, feature or promise, also read `_context/08-claims-register.md` and run `aloha-claims-check`. Brand voice says how to sound. The register says what may be claimed.

If files disagree: `_context/08-claims-register.md` wins on claims, `brand/` wins on everything else, and both win over this card. Report the conflict under Open questions.

## Quick-reference card

### Colors (tokens, from 04-visual-identity.md)
| Role | Hex | Use |
|---|---|---|
| brand-blue | #055c85 | Deep sea blue: wave, mascot body, graphics. Text on it is white, never ink (2.1:1) |
| brand-sun | #fccf18 | Sun, wordmark, highlight. Never text on white |
| primary | #055c85 | Buttons, links, bottom bar. The same blue as brand-blue |
| primary-soft | #e8f2f8 | Chips, info panels |
| ink | #10292d | Primary text, text on yellow |
| ink-muted | #5a6c6f | Captions |
| surface / alt / line | #ffffff / #f5f8fa / #d9e4ec | Grounds, borders |
| success / danger | #1e7a46 / #b42318 | States only, with icon and word |

Balance about 70% white and neutrals, 20% blue, 10% yellow. One yellow element per screen. No bright blue (the FB-01 blue is off-brand) and no teal (replaced 2026-12-22).

### Fonts
- Kanit (SemiBold 600, Medium 500): headlines, prices, social cover text.
- Noto Sans Thai (400, 600): body and UI.
- TT Norms Pro is retired. Do not mix Thai and English in one headline unless it is a brand or product name (iPhone, ALOHA).
- Thai text in images is rendered in Canva or code, never inside AI-generated pixels.

### Logo
- Wave with sun above, wordmark ALOHA in yellow. Write ALOHA in capitals always.
- Stacked PNG on white or surface-alt. Mark for avatars and headers under 64px. Badge for photos, video and colored grounds.
- Clear space: height of the "A". Minimum 64px wide (stacked), 24px (mark).
- Never recolor, stretch, rotate, outline or add effects. Never on a photo without the badge.

### Mascot น้อง Aloha
- Glossy 3D, deep sea blue body, big eyes, small open smile. Face and body unchanged.
- Never recolor, distort, add teeth, or place in scary, sad or violent scenes. In scam-warning content it is reassuring beside the warning, never the victim or the scammer.
- One mascot per frame. It never replaces the logo. Use transparent PNGs on colored grounds.
- Pose matches the action: cart for buying, box for selling or receiving, phone for listing.

### Top 10 do and don't
| # | Do | Don't |
|---|---|---|
| 1 | Write customer-facing copy in Thai | Mix English into a Thai headline |
| 2 | Lead with a risk the reader recognizes, then the proof | Open with a brand slogan |
| 3 | Keep headlines to 3 to 9 words, then 2 to 4 short lines | Write dense paragraphs |
| 4 | End with one single next step | Stack several CTAs |
| 5 | Keep captions neutral, friend to friend, no ครับ or ค่ะ | Guess ครับ or ค่ะ in a DM. Ask first |
| 6 | Speak as เรา to คุณ, like a friend | Sound like an office or a legal notice |
| 7 | Use words from the glossary (ผู้ซื้อ, ผู้ขาย, มิจฉาชีพ, ตรงปก) | Invent new product names or category lists |
| 8 | Use the deep sea blue tokens and one yellow highlight per screen | Use bright blue, red or orange as brand colors |
| 9 | Show the logo with the mascot in promo posts | Let the mascot replace the logo |
| 10 | Use "To fill" for any unverified stat or claim | Add prices, discounts or guarantees the brief does not state |

### Banned phrases (never write, never quote)
- **ปลอดภัย 100%** and variants such as มั่นใจ ปลอดภัย 100%. No platform promises zero risk.
- **รับเงินทันที** and any instant seller payout. Sellers wait until the buyer receives the item (escrow).
- ฟรีทุกอย่าง or anything implying every cost is free.
- Em and en dashes in any copy.
- Reusing, reposting, boosting or copying FB-02 and IG-07. They stay live but contain banned lines.
- Old website address from the IG-07 slide. Use alohamarketplace.app.

More wording, safe replacements and edge cases: `references/wording-guide.md`. Visual edge cases and layout patterns: `references/visual-checks.md`.

## Final brand-check
Run this after drafting and before handoff. Output one line per item as `PASS`, `FAIL` or `N/A`, and for every FAIL give the fix. Any FAIL means the work is not ready. Skip nothing silently: mark `N/A` with a reason.

```
BRAND CHECK
Copy
C1  Customer-facing text is in Thai (decks are English by decision 2026-11-02: mark N/A for decks, with that reason)
C2  No banned phrase (ปลอดภัย 100%, รับเงินทันที, ฟรีทุกอย่าง)
C3  Every stat or claim is verified: true in 08-claims-register.md, else "To fill"
C4  No price, discount or guarantee unless the brief states it
C5  No em or en dash anywhere
C6  Particles right: none in captions, DM asked ค่ะ/คะ or ครับ first
C7  Speaks as เรา to คุณ where a person is needed
C8  Headline 3 to 9 words, one next step, plain everyday words
C9  ALOHA in capitals, URL is alohamarketplace.app
C10 Hashtags: #ALOHAMarketplaceThailand first, then up to 3 topic tags
Visual
V1  Only token colors, no bright blue, one yellow element per screen
V2  Kanit for headlines, Noto Sans Thai for body
V3  Logo unaltered, right variant, clear space and minimum size kept
V4  Mascot unaltered, one per frame, never victim or scammer
V5  Size matches platform (see 04-visual-identity.md)
V6  Thai text rendered in Canva or code, not AI pixels
V7  Real photos and honest condition, faces blurred in scam content
Format
F1  Ends with Sources, Assumptions, Open questions
RESULT: PASS (all pass or N/A) / FAIL (list failed IDs)
```

Items C1 to C10 apply to copy, V1 to V7 to visuals. Mark the group that does not apply as `N/A` for the whole group. For the CTA and claim questions that need the register, hand the draft to `aloha-claims-check` rather than judging claims by memory.

## Hard rules from CLAUDE.md
Never publish, activate ads or spend money. Never alter the logo or the mascot. Output goes to `working/`, a person approves it before it is posted.
