---
name: aloha-claims-check
description: Stop unverified claims before anything is published. Extracts every number, statistic, superlative and feature promise from an Aloha draft, matches each to _context/08-claims-register.md, and outputs a table with status and action plus a safe rewrite for every blocked line. Use this skill whenever reviewing, editing or approving any Aloha copy, caption, script, ad, LINE message, deck or post, and always before anything is posted, even if the user only says "check this", "is this OK to post" or "final pass".
---

# Aloha Claims Check

A claim that is wrong or unprovable can mislead customers, so nothing leaves `working/` until this check is CLEAR. Judge by the register, never from memory. The register changes as policies and evidence arrive.

## Step 0: read
1. The draft (file path or pasted text).
2. `_context/08-claims-register.md` in full.
3. The brief for the task. Pricing, discounts, free shipping, payout speed and guarantees count only if the brief states them.

## Procedure

### 1. Extract
List every item in the draft that asserts something checkable:
- **Numbers and stats:** percentages, amounts, counts, timings ("1 นาที"), dates, years.
- **Superlatives and absolutes:** ที่สุด, อันดับ 1, ที่แรก, แห่งแรก, เบอร์ 1, ที่เดียว, ครบ, ทุก, เท่านั้น, ทันที, 100%.
- **Feature promises:** ส่งฟรี, คืนเงิน, ตรวจสอบแล้ว, ยืนยันตัวตน, Escrow, AI, ผ่อนชำระ, payment methods, app availability.
- **Offers:** price, discount, free listing, 0% commission, guarantee, protection, payout speed.
- **Legitimacy and partners:** DBD registration, fellowships, awards, logos, payment or delivery providers.
- **Comparisons:** any named competitor (Shopee, Facebook Marketplace, Kaidee) or "better than".
- **Traction:** transactions, listings, sellers, traffic.

Quote each item exactly as written. Include text inside image notes and on-screen text, not only captions. Include "safe" sounding words used absolutely (for example "ปลอดภัย" as a promise of no risk).

### 2. Match
For each item, find the closest register row (sections A to F) and note the section. Match on meaning, not exact words: a rewording that changes scope is a different claim (for example "ไม่ถูกใจคืนเงิน 100%" is not "ไม่ได้รับของ คืนเงิน 100%").

### 3. Status
| Status | Meaning |
|---|---|
| verified | Row exists with `verified: true` (section A) and the draft wording stays inside its scope |
| unverified | Row exists but `verified: false` (sections B, C, D, E) |
| hold | Row is in section F, or the register says "never use" or "do not claim" |
| missing | No register row covers it |

### 4. Block
Mark the draft BLOCKED if any item is:
- not `verified: true` (unverified or missing),
- a Hold item,
- a price, discount, free shipping, payout speed or guarantee that is not in the brief, even if a register row exists. A verified row makes a claim *possible*, the brief makes it *requested*,
- an [offer] row without brief support,
- verified but stretched past its register scope (extra timings, dispute outcomes, other categories). Release timings and dispute outcomes are internal and never go in copy.

Competitor comparisons and market statistics stay blocked until the register says otherwise. Copy may describe scam *patterns*, not statistics.

### 5. Rewrite
Give a safe rewrite for every blocked line. Options in order:
1. Replace with a verified claim that serves the same purpose (see `references/safe-rewrites.md`).
2. Describe the mechanism or pattern with no number.
3. Cut the line.
4. Write "To fill" and name the evidence needed.
A rewrite must itself pass this check. Do not rewrite a banned line into another unverified claim. Example: the refund line is an [offer] row, so it can replace "ปลอดภัย 100%" only when the brief states it.

## Output format
Always use this shape. Use "keep", "rewrite" or "remove" for action.

```
CLAIMS CHECK: <file or title> | Date: <YYYY-MM-DD>
VERDICT: CLEAR | BLOCKED (n items)

| # | Claim (exact text) | Register match | Status | Action |
|---|---|---|---|---|
| 1 | "..." | A: Escrow row | verified | keep |
| 2 | "..." | F: ... | hold | remove |
| 3 | "..." | none | missing | rewrite |

SAFE REWRITES
1. Line 2: "<blocked text>" -> "<safe Thai text>"  (why: <reason>)
2. ...

BLOCKERS TO CLEAR
- <evidence or approval needed, owner if known>
```
If the register row has a wording rule (for example free shipping must never say the price has no shipping cost), quote the rule in the Register match column.

VERDICT is CLEAR only when every row is verified/keep or the line was rewritten and re-checked. Say CLEAR plainly when it is, without hedging.

Finish with **Sources, Assumptions, Open questions** (CLAUDE.md rule). Cite register sections used. Under Open questions, raise gaps such as an unlisted claim that needs a new register row (Kiak approves additions).

## Boundaries
- Do not edit `_context/08-claims-register.md`. Propose new rows in Open questions.
- Do not mark a claim verified because it appears in a past post. FB-02 and IG-07 contain banned lines and stay unreusable.
- Do not approve. Report the verdict, a person approves.
- Do not publish, activate ads or spend money.
- The copy itself follows `aloha-brand` and `aloha-thai-copy`. This skill checks claims only.

Worked examples of common blocks and their rewrites: `references/safe-rewrites.md`.
