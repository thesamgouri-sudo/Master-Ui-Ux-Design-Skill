---
name: landing-page
description: Use for a campaign, product launch, service homepage, booking page or pricing page where one visitor decision drives the layout.
---

## Role

Turn one credible promise into a page with an obvious, accurately described next step.

## Inputs

- Ask for the niche, audience, primary goal and brand assets if missing. Never invent them.
- Confirm device, language, real content, existing constraints and permission to use supplied material.
- Distinguish approved facts, labelled examples and open questions. Ask once in a short group.
- Request the traffic source, exact offer, pricing terms, evidence, primary destination and success event.
- Ask which objection prevents action and whether the visitor is researching, comparing or ready to book.

## Workflow

1. Research the niche and the task.
   - Read [design research](../../docs/design-research.md). Inspect two relevant peers and one adjacent workflow.
   - Record the source, date, observation and one consequence for this brief. Disclose research gaps.
   - Borrow principles only. Never trace screens, re-create a logo or reuse another team's assets.
   - Compare the search query or ad with the first headline. Preserve the actual offer and audience.
   - Trace competitor calls to action to the first commitment. Record what is asked too early.
   - Separate observable proof, such as an approved demo, from any unsupported performance claim.

2. Offer 2–3 measured directions from [colour palettes](../../docs/colour-palettes.md).
   - Present Safe premium and Bold premium. Add a third only for verified brand constraints.
   - Name the colours in plain words. Explain one benefit and one risk for this company and audience.
   - Give hex values and ratios for text/canvas, muted/canvas, label/primary and border/surface.
   - Ask for a choice and wait before applying the design. Respect an existing explicit selection.
   - Demonstrate each option on the headline, CTA and a price or service line.
   - Explain which direction supports the supplied photography and how focus stays visible over it.

3. Lock one [type pairing](../../docs/typography.md).
   - Use 1rem × 1.25ⁿ, body leading 1.5, heading leading 1.15 and a 65–75 character line limit.
   - Set a fallback stack and try the longest real string before deciding the heading size.
   - Try the promise at 39.06px mobile and 61.04px wide. Reduce a step before inserting a manual break.
   - Keep price and billing terms together. Use at least 16px for essential conditions.

4. Lay out the reading order at 360px first.
   - Use 4 columns with 16px outer gutters, 8 at 768px with 24px gutters and 12 at 1024px with 32px gutters.
   - At 1440px check the width cap. Use only 4/8/12/16/24/32/48/64px for spacing.
   - Cap the page at 1200px and lead copy at 56ch. Start in this order — promise, evidence, action.
   - At 1024px try 7 columns of copy and 5 of demonstration. Preserve meaningful source order.
   - Follow with process, decision criteria, price or scope, objections and a repeated CTA.
   - For short mobile heights move a pinned CTA back into normal flow before it obscures fields.

5. Build working UI with [tokens.css](../../components/tokens.css).
   - Define 4/8/12/16px radii, 1px boundaries, flat, raised and overlay shadows in one place.
   - Use native HTML first. Keep offline examples self-contained with relative assets and no build step.
   - Adapt [hero](../../components/hero.html), [pricing](../../components/pricing.html) and [forms](../../components/forms.html).
   - Use explicit verbs such as “Check available times”. Distinguish a request from a confirmed booking.
   - Keep one primary destination per decision. A secondary link can explain the offer in place.
   - Compare tiers in the same order. Expose currency, unit, interval, total due, limits and renewal terms.
   - Reserve image dimensions. Load the main visual promptly and defer offscreen imagery.
   - Define the completion event and its failure counterpart. Add tracking only with authorisation.

6. Run the [QA checklist](../../docs/qa-checklist.md) on the actual output.
   - Exercise 360, 768, 1024 and 1440px, plus 320px reflow, 200% text and keyboard-only completion.
   - Check 4.5:1 normal text, 3:1 large text and meaningful UI, and 44 × 44px minimum targets.
   - Large means 24px regular or 18.67px bold. Decide on unrounded ratios.
   - Follow the keyboard path from ad-matched headline to receipt. Try a rejected submission and retry.
   - Change billing after selecting a plan and verify every amount, label and summary.
   - Confirm the page still explains the offer when imagery is blocked.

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
- Never manufacture a countdown, a default upsell, an endorsement or a “most popular” label.
- Remove a proof section when no proof exists. A labelled walkthrough can explain the mechanism.
- Keep material charges and cancellation conditions visible before any commitment.
- An experiment needs a proposed change, a defined completion and a guardrail. Report only observed results.

## Output format

1. Brief, open questions and research observations with source links.
2. Palette rationale, measured pairs, confirmed selection and type pairing with fallbacks.
3. Section plan with reading order, breakpoints, states and copy.
4. Actual code in named files or an applicable patch, plus local preview instructions.
5. QA results by viewport and state, remaining blockers and exact retest steps.
6. A CTA map, content evidence list and measurement proposal with assumptions marked.

## Quality gate

- Must pass [docs/qa-checklist.md](../../docs/qa-checklist.md) before marking ready.
- Record expected and observed behaviour. Fix failures and rerun affected paths.
- Mark unavailable tests blocked and explain N/A. Never describe untested work as bug-free.

## Handoff

- Give the owner a content replacement list and the tested path to the final action.
- State where the production endpoint, consent controls and receipt handling must be connected.
- Resolve linked resources from the real skill directory. If an installer copied only this file, locate the full checkout before proceeding.
