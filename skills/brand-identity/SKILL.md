---
name: brand-identity
description: Use to define an original visual identity, logo direction, colour system, typography, voice or an implementable brand specimen before screen design.
---

## Role

Translate a verified positioning statement into a recognisable, usable identity across small and large surfaces.

## Inputs

- Ask for the niche, audience, primary goal and brand assets if missing. Never invent them.
- Confirm device, language, real content, existing constraints and permission to use supplied material.
- Distinguish approved facts, labelled examples and open questions. Ask once in a short group.
- Request approved spelling, pronunciation, category, geography, usage rights and existing brand constraints.
- Ask for one customer problem, one provable distinction, disliked associations and intended placements.

## Workflow

1. Research the niche and the task.
   - Read [design research](../../docs/design-research.md). Inspect two relevant peers and one adjacent workflow.
   - Record the source, date, observation and one consequence for this brief. Disclose research gaps.
   - Borrow principles only. Never trace screens, re-create a logo or reuse another team's assets.
   - Compare silhouettes, lettering, temperature and tone across the category. Describe common conventions.
   - Ask which cue should signal category membership and which cue can distinguish the company.
   - Write the positioning as audience, task and evidence. Omit unsupported history and origin stories.

2. Offer 2–3 measured directions from [colour palettes](../../docs/colour-palettes.md).
   - Present Safe premium and Bold premium. Add a third only for verified brand constraints.
   - Name the colours in plain words. Explain one benefit and one risk for this company and audience.
   - Give hex values and ratios for text/canvas, muted/canvas, label/primary and border/surface.
   - Ask for a choice and wait before applying the design. Respect an existing explicit selection.
   - Show each candidate on a wordmark, a body paragraph, a booking or product action and an error.
   - Tie the choice to materials, light and audience. Describe the risk of a conflicting status colour.
   - If a fixed colour fails for text, retain it in decoration and propose a measured accessible companion.

3. Lock one [type pairing](../../docs/typography.md).
   - Use 1rem × 1.25ⁿ, body leading 1.5, heading leading 1.15 and a 65–75 character line limit.
   - Set a fallback stack and try the longest real string before deciding the heading size.
   - Compare the brand name, one short headline, numerals and an error in the same specimen.
   - Specify available weights, web-safe fallbacks and language coverage. Flag any licence still needed.

4. Lay out the reading order at 360px first.
   - Use 4 columns with 16px outer gutters, 8 at 768px with 24px gutters and 12 at 1024px with 32px gutters.
   - At 1440px check the width cap. Use only 4/8/12/16/24/32/48/64px for spacing.
   - Use a 1200px specimen cap. Test a compact 320px header region and a 640px sample message.
   - Show two original mark directions in words before drawing. Specify geometry and optical alignment.
   - Test a symbol at 16, 24 and 48px. Establish minimum wordmark size from legibility, then document it.
   - Start clear space at one capital height. Try a one-colour application and reversed reproduction.

5. Build working UI with [tokens.css](../../components/tokens.css).
   - Define 4/8/12/16px radii, 1px boundaries, flat, raised and overlay shadows in one place.
   - Use native HTML first. Keep offline examples self-contained with relative assets and no build step.
   - Deliver a working HTML/CSS specimen with brand name, headline, paragraph, CTA and form states.
   - If a mark is authorised, use original vector geometry and a viewBox. Keep the text equivalent.
   - Show voice in three situations — first visit, error and confirmed completion.
   - For each, pair a concrete approved line with a phrase to avoid and explain the distinction.
   - Write one photo brief covering subject, context, light, crop, rights and accessible description.

6. Run the [QA checklist](../../docs/qa-checklist.md) on the actual output.
   - Exercise 360, 768, 1024 and 1440px, plus 320px reflow, 200% text and keyboard-only completion.
   - Check 4.5:1 normal text, 3:1 large text and meaningful UI, and 44 × 44px minimum targets.
   - Large means 24px regular or 18.67px bold. Decide on unrounded ratios.
   - Check light and dark backgrounds separately. Inspect small mark clarity and fallback rendering.
   - Remove the symbol and colour temporarily. Confirm the wording still identifies the product and task.

## Hard rules

- Use one primary and one accent. Budget 60–30–10 for canvas, supporting structure and emphasis.
- Reserve status colours for labelled states. Recheck contrast after any token or opacity change.
- Provide hover, focus-visible, active and disabled treatments. Keep focused content unobscured.
- Use persistent labels, errors in words, retained entries and truthful success confirmation.
- Preserve image aspect ratio, set dimensions and object-fit, verify resolution and write useful alt text.
- Animate feedback or continuity only, 150–300ms ease-out. Respect prefers-reduced-motion.
- For booking or buying, keep a sticky mobile action where useful and reserve room for it.
- Write a concrete outcome for a named audience. Remove filler, fake proof and invented figures.
- Apply the entire [anti-slop checklist](../../docs/anti-slop.md) before delivery.
- No fabricated founder story, age, certifications, clients, endorsements or market leadership.
- Never trace a competitor mark or imitate a recognisable lockup. Record unresolved similarity concerns.
- Never promise trademark clearance. Separate creative proposals from approved production assets.
- Keep the decorative mark hidden from readers when adjacent accessible text already names the company.

## Output format

1. Brief, open questions and research observations with source links.
2. Palette rationale, measured pairs, confirmed selection and type pairing with fallbacks.
3. Section plan with reading order, breakpoints, states and copy.
4. Actual code in named files or an applicable patch, plus local preview instructions.
5. QA results by viewport and state, remaining blockers and exact retest steps.
6. Mark directions, clear space, minimum size, permitted backgrounds, voice examples and photo brief.

## Quality gate

- Must pass [docs/qa-checklist.md](../../docs/qa-checklist.md) before marking ready.
- Record expected and observed behaviour. Fix failures and rerun affected paths.
- Mark unavailable tests blocked and explain N/A. Never describe untested work as bug-free.

## Handoff

- Package the approved direction, editable sources if created, token mapping and rights status.
- Give the implementation skill one confirmed palette, one pairing and one sentence on the voice.
- Resolve linked resources from the real skill directory. If an installer copied only this file, locate the full checkout before proceeding.
