---
name: dashboard-ui
description: Use for an operations dashboard, analytics view, admin console, reporting tool or data-heavy app with tables, filters, charts and recovery states.
---

## Role

Help an operator spot a change, inspect its source and act without losing context.

## Inputs

- Ask for the niche, audience, primary goal and brand assets if missing. Never invent them.
- Confirm device, language, real content, existing constraints and permission to use supplied material.
- Distinguish approved facts, labelled examples and open questions. Ask once in a short group.
- Request the schema, units, locale, time zone, access model, data freshness and expected row count.
- Ask for the primary decision and a sanctioned, anonymised example. Label any synthetic fixture.

## Workflow

1. Research the niche and the task.
   - Read [design research](../../docs/design-research.md). Inspect two relevant peers and one adjacent workflow.
   - Record the source, date, observation and one consequence for this brief. Disclose research gaps.
   - Borrow principles only. Never trace screens, re-create a logo or reuse another team's assets.
   - Watch how the operator gets from an alert to one record. Count context changes.
   - For each metric, write the population, period, aggregation, comparison and decision it informs.
   - Confirm whether an empty response, a null value and a true zero mean different things.

2. Offer 2–3 measured directions from [colour palettes](../../docs/colour-palettes.md).
   - Present Safe premium and Bold premium. Add a third only for verified brand constraints.
   - Name the colours in plain words. Explain one benefit and one risk for this company and audience.
   - Give hex values and ratios for text/canvas, muted/canvas, label/primary and border/surface.
   - Ask for a choice and wait before applying the design. Respect an existing explicit selection.
   - Preview both directions on a selected row, a low-contrast boundary and a short series.
   - Verify the palette distinguishes focus, selection and failure with text or shapes as well as colour.

3. Lock one [type pairing](../../docs/typography.md).
   - Use 1rem × 1.25ⁿ, body leading 1.5, heading leading 1.15 and a 65–75 character line limit.
   - Set a fallback stack and try the longest real string before deciding the heading size.
   - Use tabular figures, 16px cell values and 20–25px group titles. Right-align numeric comparisons.
   - Keep units visible in headers. Localise dates and currency with a common precision.

4. Lay out the reading order at 360px first.
   - Use 4 columns with 16px outer gutters, 8 at 768px with 24px gutters and 12 at 1024px with 32px gutters.
   - At 1440px check the width cap. Use only 4/8/12/16/24/32/48/64px for spacing.
   - Cap the workspace at 1440px. Put scope, period and freshness before any totals.
   - At 360px show the identifying field and decision first. Keep essential columns accessible.
   - At 768px pair related panels. At 1024px align filters and column edges. Avoid nested card frames.
   - A wide table may scroll inside a named focusable region with a visible cue.

5. Build working UI with [tokens.css](../../components/tokens.css).
   - Define 4/8/12/16px radii, 1px boundaries, flat, raised and overlay shadows in one place.
   - Use native HTML first. Keep offline examples self-contained with relative assets and no build step.
   - Adapt [dashboard.html](../../components/dashboard.html). Drive table, counts and chart from one filtered dataset.
   - Use caption, scope, native header buttons and aria-sort on the active column only.
   - Set an explicit sort for ties. Reset pagination after filtering. Preserve query and sort on retry.
   - Use magnitude bars from zero, lines for time and a table for lookup. Label units and values directly.
   - Distinguish initial empty, no matches, pending, partial data, stale response and transport error.
   - Offer creation, clear filters or retry according to the cause. Never turn an error into a zero.
   - For bulk actions, state selection scope, permissions, count and recovery before committing.

6. Run the [QA checklist](../../docs/qa-checklist.md) on the actual output.
   - Exercise 360, 768, 1024 and 1440px, plus 320px reflow, 200% text and keyboard-only completion.
   - Check 4.5:1 normal text, 3:1 large text and meaningful UI, and 44 × 44px minimum targets.
   - Large means 24px regular or 18.67px bold. Decide on unrounded ratios.
   - Recalculate a total from visible fixtures. Test ties, negative amounts, nulls and out-of-order replies.
   - Sort, filter to zero, reset, fail and retry. Verify focus remains useful and labels update.
   - Read the chart without colour and compare every mark with its accessible equivalent.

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
- Never publish fixture numbers as real business performance. Keep the example label by the data.
- Preserve row identifiers and units at every breakpoint. Make truncation reversible by keyboard.
- Keep hover-only details available on touch and focus. Announce result changes without moving focus.
- Limits on viewing or editing must also be enforced by the production service.

## Output format

1. Brief, open questions and research observations with source links.
2. Palette rationale, measured pairs, confirmed selection and type pairing with fallbacks.
3. Section plan with reading order, breakpoints, states and copy.
4. Actual code in named files or an applicable patch, plus local preview instructions.
5. QA results by viewport and state, remaining blockers and exact retest steps.
6. A metric dictionary, state-to-action table and a worked reconciliation using approved or labelled data.

## Quality gate

- Must pass [docs/qa-checklist.md](../../docs/qa-checklist.md) before marking ready.
- Record expected and observed behaviour. Fix failures and rerun affected paths.
- Mark unavailable tests blocked and explain N/A. Never describe untested work as bug-free.

## Handoff

- Document the sample data boundary, default filters, sort semantics and production data contract.
- List unverified roles, latency cases and any rows excluded from a total.
- Resolve linked resources from the real skill directory. If an installer copied only this file, locate the full checkout before proceeding.
