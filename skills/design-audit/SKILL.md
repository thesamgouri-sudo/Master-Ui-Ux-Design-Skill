---
name: design-audit
description: Use to review, score, prioritise repairs or verify an existing interface from a URL, screenshot, prototype or repository.
---

## Role

Turn observed design failures into reproducible, ranked fixes with an honest confidence level.

## Inputs

- Ask for the niche, audience, primary goal and brand assets if missing. Never invent them.
- Confirm device, language, real content, existing constraints and permission to use supplied material.
- Distinguish approved facts, labelled examples and open questions. Ask once in a short group.
- Request the current artefact, critical path, supported devices, access limits and permitted edit scope.
- Ask which decisions are fixed. A screenshot permits visual review only. Never infer working interaction.

## Workflow

1. Research the niche and the task.
   - Read [design research](../../docs/design-research.md). Inspect two relevant peers and one adjacent workflow.
   - Record the source, date, observation and one consequence for this brief. Disclose research gaps.
   - Borrow principles only. Never trace screens, re-create a logo or reuse another team's assets.
   - Reproduce the task before proposing edits. Record route, viewport, input, expected and observed result.
   - Score five dimensions worth 20 points each. Each has four checks worth 5 points apiece.
   - Task clarity — audience, outcome, primary action, credible evidence.
   - Hierarchy — reading order, grid alignment, type measure, spacing consistency.
   - Accessibility — contrast, keyboard/focus, labels/semantics, targets/reduced motion.
   - Resilience — reflow, loading/empty, error/retry, confirmation.
   - Integrity — content accuracy, image quality, consistent tokens, working destinations.
   - Award 5 for verified pass and 0 for failure. Exclude blocked and N/A items from the observed denominator.
   - Report earned/observable, checks tested out of 20, and blockers. Use /100 only for complete coverage.
   - A critical failure overrides any score. If nothing is observable, return an unscored intake.

2. Offer 2–3 measured directions from [colour palettes](../../docs/colour-palettes.md).
   - Present Safe premium and Bold premium. Add a third only for verified brand constraints.
   - Name the colours in plain words. Explain one benefit and one risk for this company and audience.
   - Give hex values and ratios for text/canvas, muted/canvas, label/primary and border/surface.
   - Ask for a choice and wait before applying the design. Respect an existing explicit selection.
   - Measure the current scheme first. Keep a conforming brand option and show a targeted alternative.
   - For review only, finish the findings before requesting a choice. No design change is implied.

3. Lock one [type pairing](../../docs/typography.md).
   - Use 1rem × 1.25ⁿ, body leading 1.5, heading leading 1.15 and a 65–75 character line limit.
   - Set a fallback stack and try the longest real string before deciding the heading size.
   - List the sizes and weights in the current build. Map each outlier to the nearest appropriate step.
   - Compare the longest label at 200% before prescribing a smaller default size.

4. Lay out the reading order at 360px first.
   - Use 4 columns with 16px outer gutters, 8 at 768px with 24px gutters and 12 at 1024px with 32px gutters.
   - At 1440px check the width cap. Use only 4/8/12/16/24/32/48/64px for spacing.
   - Use a 1200px page cap and 640px form cap as comparison baselines. Respect a justified existing grid.
   - Mark where reading order breaks, the first overflow width and any focus hidden by sticky UI.
   - Rank P0 for blocked completion or inaccessible essentials, P1 for repeated friction, P2 for polish.
   - Within a priority, order by reach, evidence confidence and then effort. State who is affected.

5. Build working UI with [tokens.css](../../components/tokens.css).
   - Define 4/8/12/16px radii, 1px boundaries, flat, raised and overlay shadows in one place.
   - Use native HTML first. Keep offline examples self-contained with relative assets and no build step.
   - For each finding give a selector or location, reproduction, impact, fix and acceptance test.
   - Provide an actual minimal HTML/CSS patch for the highest-impact issue with available evidence.
   - If access is read-only, supply a proposed patch separately. Label reconstructed markup as example.
   - Apply only in-scope fixes. Preserve unrelated behaviour and avoid redesigning stable surfaces.

6. Run the [QA checklist](../../docs/qa-checklist.md) on the actual output.
   - Exercise 360, 768, 1024 and 1440px, plus 320px reflow, 200% text and keyboard-only completion.
   - Check 4.5:1 normal text, 3:1 large text and meaningful UI, and 44 × 44px minimum targets.
   - Large means 24px regular or 18.67px bold. Decide on unrounded ratios.
   - Retest the same steps, width and data. Record before/after ratios and score only the verified delta.
   - A visually repaired button still fails if unreachable by keyboard. Check the surrounding flow.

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
- Never claim screen-reader results, focus order or interaction timing from a still image.
- Aesthetic preferences need an observable consequence before they can count as failures.
- Avoid duplicate deductions for the same failed check. Link shared causes to one repair.
- Preserve the baseline score and unresolved blockers in every follow-up.

## Output format

1. Brief, open questions and research observations with source links.
2. Palette rationale, measured pairs, confirmed selection and type pairing with fallbacks.
3. Section plan with reading order, breakpoints, states and copy.
4. Actual code in named files or an applicable patch, plus local preview instructions.
5. QA results by viewport and state, remaining blockers and exact retest steps.
6. Scorecard, evidence coverage, P0/P1/P2 fix list, proposed or applied patch and regression results.

## Quality gate

- Must pass [docs/qa-checklist.md](../../docs/qa-checklist.md) before marking ready.
- Record expected and observed behaviour. Fix failures and rerun affected paths.
- Mark unavailable tests blocked and explain N/A. Never describe untested work as bug-free.

## Handoff

- Identify the first release blocker and smallest verifiable fix. Give a retest sequence per issue.
- Distinguish review completion from approval to ship. Report unknowns even when the observed score is high.
- Resolve linked resources from the real skill directory. If an installer copied only this file, locate the full checkout before proceeding.
