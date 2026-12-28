# ALOHA video kit

Makes short vertical videos (1080x1920) for ALOHA Marketplace, the secondhand marketplace Thais can trust. Core line: ซื้อ-ขายของมือสอง ไม่ต้องลุ้น. Website: https://alohamarketplace.app

The people here are ALOHA team members, often not technical. Talk to them in plain words, in the language they write in. Run the commands for them and tell them what you see, not how it works.

## First
- No file `working/_tools/ready`? The kit is not set up on this computer. Offer to do it: `bash kit.sh setup`, in the background because it downloads about 4 GB. A FAIL line at the end: fix it, or tell them what to send to Kiak. "EPERM" or "operation not permitted" means that your sandbox blocks it, not that the kit is broken: ask them to type `! bash kit.sh check` themselves.
- Before a new video: `bash kit.sh update`, so the claims and brand rules are the newest.
- Every tool goes through `bash kit.sh ...` (run it without words to see the list). On Windows use the Bash tool (Git Bash), never PowerShell, for these.

## Which skill
| They have | Skill |
|---|---|
| A recording they filmed: someone talking, hands on a product | `aloha-talking-video` |
| No footage, only text and product pictures | `aloha-motion` (Aloha Montage) |
| No script or caption yet | `aloha-thai-copy` first |
| Any music or sound effect | `aloha-sound` |
| "Is this on brand?", "Can we say this?" | `aloha-brand`, `aloha-claims-check` |

## Always
- Customer-facing copy in Thai. No em or en dashes. No ครับ or ค่ะ in post captions.
- Every number, promise or fact on screen, in the voice or in the caption must be `verified: true` in `_context/08-claims-register.md`. Otherwise leave it out or write "To fill". On wording and look, `brand/` wins. On claims, the register always wins.
- No prices, discounts or guarantees unless the brief states them.
- Never alter the logo or the mascot (น้อง Aloha). Money is a banknote, never a coin with ฿.
- Never publish, upload, run ads or spend money. People do that.
- This style is for ALOHA only. Do not use it, or copy its skills, for another brand or project.
- The kit is private: do not share it, its claims register or its brand notes outside the team.
- End a finished video or text with: Sources, Assumptions, Open questions.

## Folders
| Folder | What |
|---|---|
| `working/<YYYY-MM-name>/raw/` | Recordings, untouched |
| `working/<YYYY-MM-name>/edit/` | Plans, photos and finished talking videos |
| `motion-lemo/<YYMMDD>-<name>/` | One folder per no-face film. `_style/` holds the style |
| `working/sound-log.md` | One line per video made here: its music and effects |
| `brand/`, `_context/`, `_library/`, `_assets/products/` | Brand rules, claims, hooks, product photos. Read only |

Everything someone makes stays on their computer (git ignores it). Do not change the kit's own files and do not commit or push: Kiak keeps the kit, and a changed file blocks the next update. Something in the kit is wrong or missing? Write down what, so they can tell Kiak.
