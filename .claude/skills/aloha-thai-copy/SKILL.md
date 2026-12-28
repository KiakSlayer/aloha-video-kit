---
name: aloha-thai-copy
description: Write Thai social and ad copy for Aloha Marketplace: TikTok scripts, Instagram carousels, Facebook posts, Meta ads (primary text, headline, description) and LINE OA messages. Use this skill whenever the user asks for a caption, hook, script, carousel copy, ad copy, post text, LINE broadcast or any customer-facing Thai text for Aloha, even if they only say "write something for TikTok" or "give me hooks". Always returns 5 hook options and 1 recommended, uses the hook library and brand voice, and ends with a self-check.
---

# Aloha Thai Copy

Writes customer-facing Thai copy for Aloha. Thai for the copy, English for internal notes.

## Step 0: read first
1. `_library/winning-hooks.md` for hook formulas
2. `brand/voice.md` for voice and grammar rules, `brand/messaging.md` for lines by audience
3. `_context/09-glossary-th-en.md` for approved wording
4. `_context/08-claims-register.md` before writing any stat or feature promise
5. The brief. Pricing, discounts, offers and guarantees come only from the brief.

Apply the `aloha-brand` skill for visuals and its final brand-check.

## Hooks
### Where hooks come from
Take formulas only from `_library/winning-hooks.md`. That file has **no performance data**, so never call any hook "proven", "top" or "winning". Say "used in past posts" and point to the post ID.

Formulas logged there:
| Formula | Pattern seen | Example (verbatim, post) |
|---|---|---|
| Warning / shock | Risk first, with ⚠️ | 5 ข้อสังเกต ⚠️ มิจฉาชีพหลอกขายมือถือมือสอง (IG-01) |
| Contrast / twist | Flip the expected good news | ราคาถูก อาจไม่ใช่โชคดี แต่อาจเป็นกลโกง (IG-01) |
| Numbered tip | "ข้อที่ N: <problem>" | ข้อที่ 1: ราคาถูกผิดปกติ (IG-02) |
| Benefit triplet | Three nouns with bullets | ซื้อ • ขาย • จ่าย (FB-01) |
| Newcomer tag | Label the brand as new | แพลตฟอร์มมือสองน้องใหม่ (FB-01) |
| Audience call-out | Address the trade directly | พี่ ๆ เพื่อน ๆ ร้านมือถือ ร้านคอม... (IG-07) |
| Location / swipe cue | Point to the next step | พิกัดอยู่รูปสุดท้าย ➡️➡️➡️ (IG-01) |

Not found in the library: question, POV, before/after, curiosity story. The brandbook asks TikTok and Reels to open with curiosity or a twist. If you use one of these, label it **untested** and say it is a gap to test, never "proven".

### Claim-carrying hooks
Some logged hooks contain claims the register has not verified (for example "ลงขายง่ายใน 1 นาที!" holds a timing claim, and "ครบในแอปเดียว" has no register row). Reusing a hook does not clear its claim. Run it through `aloha-claims-check`. Never reuse text from FB-02 and IG-07.

### Required hook output
Every task starts with this block:
```
HOOKS (5 options)
1. <Thai hook> | formula: <name> | basis: <post ID or "untested">
2. ...
5. ...
RECOMMENDED: #<n>
Why: <one or two sentences tied to the audience, platform and brief>
```
The five options should use at least three different formulas. The reason for the pick must come from the brief and audience, not from "this performed best", because no performance data exists.

## Thai rules (from brand/voice.md)
- Register: standard written Thai, neutral. Light colloquial touches are fine (จิ้มลิงก์หน้าไบโอ, พิกัด, ทักมาคุยกันได้เลย).
- Slang level low. No text-speak, no elongated spellings.
- **Particles:** captions, posts and scripts use neither ครับ nor ค่ะ. DMs and customer replies use the admin's particle, ค่ะ (คะ in questions) or ครับ. **Ask first** ("Use ค่ะ/คะ or ครับ?") and never guess. This applies to LINE OA replies to real customers.
- Pronouns: speak as เรา to คุณ. A named co-founder may speak as themselves in a voiceover.
- Sentences: headline of 3 to 9 words, then 2 to 4 short lines. Tip formula: signal, why it is risky, what to check.
- Emoji: caption habits are "To fill". Seen in images only: ⚠️, ➡️➡️➡️, ♥. Use sparingly.
- Hashtags (brandbook): #ALOHAMarketplaceThailand first, then up to three topic tags. Not verifiable from the posts.
- Website is alohamarketplace.app. Always one next step at the end.
- Banned: ปลอดภัย 100%, รับเงินทันที, ฟรีทุกอย่าง, em and en dashes.

## Structures per format
Fill the one that matches the task. Full templates with examples are in `references/formats.md`.

### TikTok script (9:16, 1080x1920)
Hook must land in the first 2 seconds, in the top third of the frame, max 2 lines on screen.
| Time | Visual | VO | On-screen text |
|---|---|---|---|
| 0:00 to 0:02 | Hook visual | Hook line | Hook, max 2 lines |
| 0:02 to ... | Proof or demo | Short Thai line | Key word |
| end | Logo badge end card | One CTA | alohamarketplace.app |

Captions on screen for every spoken line. VO in conversational Thai. Logo appears on the end card only.

### IG carousel (1080x1440, 3:4)
Slide 1 cover with the hook. One idea per slide, headline plus 2 to 4 lines. Last slide: one CTA. Give copy slide by slide as `Slide N | headline | body | visual note`. Add a swipe cue on the cover.

### FB post (feed 1080x1350, 4:5; link or ad 1200x628)
Hook line, 2 to 4 short lines, one CTA, hashtags.

### Meta ad
| Field | Limit (Meta guidance, confirm in Ads Manager) |
|---|---|
| Primary text | About 125 characters show before "ดูเพิ่มเติม". Put hook and point first |
| Headline | About 40 characters recommended |
| Description | About 30 characters recommended |

Limits count characters, and Thai vowel and tone marks count too. Give counts next to each field. Provide 2 to 3 variants per field when asked for tests. Never write pricing or offers unless the brief states them.

### LINE OA message
Short, one idea, one CTA. Broadcast has no particle. Replies to a real customer use ค่ะ/คะ or ครับ, asked first. Rich menu items are Browse, Sell, Help, Track order. Character limits and format rules: To fill.

## Self-check (end of every output)
Print this block and mark each line `PASS` or `FAIL` with the fix.
```
SELF-CHECK
S1 No em or en dash anywhere in the copy
S2 No banned phrase (ปลอดภัย 100%, รับเงินทันที, ฟรีทุกอย่าง)
S3 CTA present, one only, points to alohamarketplace.app or the brief's action
S4 5 hook options and 1 recommended with reason are present
S5 Claims passed to aloha-claims-check, result: CLEAR or BLOCKED (list)
S6 Particles correct: none in captions, DM particle was asked
```
If S5 is not CLEAR, replace blocked lines with the safe rewrites before handoff or mark the line "To fill".

Then end the output with: **Sources, Assumptions, Open questions.**

Save drafts to `working/<YYYY-MM-campaign>/`. Never publish, schedule or boost. A person approves it before it is used.
