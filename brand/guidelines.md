# Brand Guidelines

How to use the brand day to day. The looks are in `identity.md`, the words in `voice.md`, the book in `ALOHA-CI-v4.pdf`.

## 01. Ten rules
1. One idea, one yellow element, one action.
2. Say the mechanism, not "safe".
3. No claim outside the register.
4. Never alter the logo or น้อง Aloha.
5. Deep sea blue, never bright blue.
6. Calm where money is, Montage where attention is. Never both.
7. Thai first. No dashes. No ครับ or ค่ะ in captions.
8. Show the real item and its flaws.
9. Never joke about someone who lost money. Never name a competitor.
10. A human approves before anything goes public.

## 02. Channels
| Channel | Size | Register | Must have |
|---|---|---|---|
| TikTok, Reels, Stories | 1080 x 1920 | Montage | Hook in the top third, captions, logo on the end card |
| Instagram feed, carousel | 1080 x 1440 | Montage | One idea per slide, source on the last |
| Facebook feed | 1080 x 1350 | Montage | Clear without the caption |
| Square | 1080 x 1080 | Montage | |
| Link, ad | 1200 x 628 | Montage or Calm | Core line or one offer with terms |
| Facebook cover | 851 x 315, design at 2x | Calm | Keep words in the centre. Phones crop the sides |
| Profile picture | 1080 x 1080 master | Badge | Logo inside the circle crop |
| LINE rich menu | 2500 x 1686 or 2500 x 843, under 1 MB | Calm | Browse, Sell, Help, Track order. Primary buttons, white icons (v2) |
| Pitch, deck | 1920 x 1080 | Calm | White, square panels, section header, page number bottom right, source on every number (v2) |
| App store images | Check the store's current sizes | Calm | Real screens only |

Sizes: Instagram and Facebook feed are Kiak's decisions of 2026-11-02. Cover: [Facebook help](https://www.facebook.com/help/125379114252045). Rich menu: [LINE for Business](https://www.linebiz.com/jp-en/manual/OfficialAccountManager/rich-menus/). Check platform pages again before a big campaign.

## 03. Interface
- One `primary` button per screen. Second action: `primary-soft`. Yellow marks, it never submits.
- Product card: photo, trust badge, name (brand, model, key spec, condition), price, location and one condition fact (v2).
- Never a struck-through original price we cannot prove (v2).
- Trust badges (v2): ผู้ขายยืนยันตัวตนแล้ว, คุ้มครองการชำระเงิน, นัดรับนอกแอป ไม่คุ้มครอง. The offer badge needs a live offer in the register.
- Hero banner (v2): white ground, headline left, น้อง Aloha right, one offer, one button.
- Order page always shows the money line: ผู้ซื้อ, พักไว้, ผู้ขาย, with the current step marked.
- Errors: what happened, what to do. No joke.

## 04. Print and paper
- Business card 90 x 54 mm. Logo on white, name in Kanit, one blue edge.
- Letter and email: white, ink text, logo top left, blue line. No slogan in legal letters.
- Parcel label and tape: wait for the one-color logo, which still has to be ordered. Until then use white stickers with the full logo.
- Always ask for a proof.

Templates: `templates/email-signature.html`, `templates/letterhead.html`.

## 05. Partners
See `architecture.md` 05. ALOHA leads, thin line, partner. Equal weight. Written permission first.

## 06. Who decides (Brandbook v2.0)
- **Owner: Kiak.** Approves changes to this CI, new claims, new templates and any use of the logo or mascot outside the rules.
- Anyone on the team can propose a change: say what and why. Kiak answers within a week.
- Approved changes go here first, then to templates, Canva and the app.
- **Versions:** 4.1 for wording or small fixes, 5.0 for a change to logo, color or type.
- **Fees:** only the dated 0% commission line. Any other fee wording needs Kiak.
- **Review:** every 6 months, next in June 2027.

## 07. Crisis voice
1. Reply within the team's agreed time (To fill). First words: we have seen it.
2. No mascot, emoji, hashtags or scheduled posts until it is settled.
3. Facts only. Never confirm a scam or name a person before the check is finished.
4. Move private details to a private channel.
5. Close in public with what changed.

## 08. Checklist before publishing
- [ ] One idea, one yellow element, one action
- [ ] Every claim found in the register
- [ ] No banned line (`messaging.md` 08)
- [ ] No em or en dash, no ครับ or ค่ะ
- [ ] Logo has clear space and is the original file
- [ ] One น้อง Aloha at most, untouched
- [ ] Correct size, words inside the safe area
- [ ] Thai marks are not cut or touching
- [ ] Contrast passes
- [ ] No private data in a photo or screenshot
- [ ] Link goes to alohamarketplace.app
- [ ] A human said yes

## 09. Where things live
Switched over on 2026-12-17.

| Looking for | Read | If files disagree |
|---|---|---|
| Strategy, positioning, voice, messages, look | `brand/` | `brand/` wins |
| What may be claimed | `_context/08-claims-register.md` | The register always wins |
| Company facts, personas, products, channels, glossary, past posts | `_context/` | `brand/` wins on wording and look |
| Logo, mascot, fonts, tokens | `brand/assets/`, same files in `_context/brand-assets/` | They must match. Change both |

The skills load their files from both folders. Do not delete `_context/`.
