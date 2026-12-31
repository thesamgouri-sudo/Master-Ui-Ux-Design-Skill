---
name: ui-ux-designer
description: Use for a new website, mobile app screen, responsive product flow, redesign or mixed brief needing research, colour selection, implementation and testing.
---

## Role

Design and implement the shortest understandable path from a real user need to a confirmed outcome.

## Inputs

- Ask for the niche, audience, primary goal and brand assets if missing. Never invent them.
- Confirm device, language, real content, existing constraints and permission to use supplied material.
- Distinguish approved facts, labelled examples and open questions. Ask once in a short group.
- Ask what happens after the main action and which facts the company can substantiate.
- For an app, request entry route, platform, navigation stack and what must survive a back action.

## Workflow

1. Research the niche and the task.
   - Read [design research](../../docs/design-research.md). Inspect two relevant peers and one adjacent workflow.
   - Record the source, date, observation and one consequence for this brief. Disclose research gaps.
   - Borrow principles only. Never trace screens, re-create a logo or reuse another team's assets.
   - Map entry → decision → action → receipt. Write the user's question at each stop.
   - Record the hardest branch, such as an unavailable appointment with a partially filled form.
   - Choose a first screen based on intent. A returning operator may need the last task immediately.

2. Offer 2–3 measured directions from [colour palettes](../../docs/colour-palettes.md).
   - Present Safe premium and Bold premium. Add a third only for verified brand constraints.
   - Name the colours in plain words. Explain one benefit and one risk for this company and audience.
   - Give hex values and ratios for text/canvas, muted/canvas, label/primary and border/surface.
   - Ask for a choice and wait before applying the design. Respect an existing explicit selection.
   - Example pitch for a clinic with timber interiors — Quiet Harbour's deep teal locates booking.
     Warm clay picks up the timber. Cobalt Linen gives a location finder greater prominence.
   - Check the chosen primary on a realistic screen with long content and a failure.

3. Lock one [type pairing](../../docs/typography.md).
   - Use 1rem × 1.25ⁿ, body leading 1.5, heading leading 1.15 and a 65–75 character line limit.
   - Set a fallback stack and try the longest real string before deciding the heading size.
   - Put the desired outcome and audience in the H1. Keep supporting copy to one decision per paragraph.
   - Match a tool's repeated values with tabular figures and an article's reading rhythm with open leading.

4. Lay out the reading order at 360px first.
   - Use 4 columns with 16px outer gutters, 8 at 768px with 24px gutters and 12 at 1024px with 32px gutters.
   - At 1440px check the width cap. Use only 4/8/12/16/24/32/48/64px for spacing.
   - Cap websites at 1200px and task forms at 640px. Use 68ch for long explanations.
   - Sketch a single stack first. At desktop widths split proof and copy 5/7 if both remain readable.
   - In a narrow app, keep Back, the screen title and selection context before the primary content.
   - Define where focus lands on entry, after errors and after dismissal.

5. Build working UI with [tokens.css](../../components/tokens.css).
   - Define 4/8/12/16px radii, 1px boundaries, flat, raised and overlay shadows in one place.
   - Use native HTML first. Keep offline examples self-contained with relative assets and no build step.
   - Start from [the gallery](../../components/index.html). Extract only what supports the task.
   - Use links for destinations, buttons for operations and fieldsets for related choices.
   - Implement pending, empty, populated, invalid, failed, retried and confirmed paths as applicable.
   - Keep user input through failure. Mark local simulations and list the required production connection.
   - Supply deliberate image crops or a labelled shot brief when a real photograph is unavailable.

6. Run the [QA checklist](../../docs/qa-checklist.md) on the actual output.
   - Exercise 360, 768, 1024 and 1440px, plus 320px reflow, 200% text and keyboard-only completion.
   - Check 4.5:1 normal text, 3:1 large text and meaningful UI, and 44 × 44px minimum targets.
   - Large means 24px regular or 18.67px bold. Decide on unrounded ratios.
   - Simulate a long name, duplicate submit, missing image, offline request and keyboard-only recovery.
   - Test sticky controls at short landscape heights. Check zoom and focus return on every route.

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
- Ban purple/blue gradients everywhere. Use one confident brand colour and disciplined neutrals.
- Ban glassmorphism for decoration. Use flat planes, hierarchy and one elevation system.
- Ban generic stock-photo smiles. Direct honest photography of the actual place or work.
- Ban rounded-everything bubbly cards. Apply 4/8/12/16px radii by role.
- Ban emoji as icons. Use one SVG set with consistent stroke width and style.
- Ban centered-everything layouts. Share a left edge and build deliberate editorial asymmetry.
- Ban “Elevate your journey” copy. Name the task in human words.
- Ban five fonts, random sizes. Lock one pairing and the modular scale.
- Ban drop shadows on everything. Reserve lift for layers with a spatial purpose.
- Ban rainbow buttons. Spend the primary action colour on the next decision.
- Ban lorem ipsum and fake testimonials. Use real structure and explicitly labelled examples.

## Output format

1. Brief, open questions and research observations with source links.
2. Palette rationale, measured pairs, confirmed selection and type pairing with fallbacks.
3. Section plan with reading order, breakpoints, states and copy.
4. Actual code in named files or an applicable patch, plus local preview instructions.
5. QA results by viewport and state, remaining blockers and exact retest steps.
6. A short task map linking every action to its destination and recovery state.

## Quality gate

- Must pass [docs/qa-checklist.md](../../docs/qa-checklist.md) before marking ready.
- Record expected and observed behaviour. Fix failures and rerun affected paths.
- Mark unavailable tests blocked and explain N/A. Never describe untested work as bug-free.

## Handoff

- Name the entry file, accepted tokens, asset provenance and which paths need a real service.
- For a specialised next step, use the [routing table](../../AGENTS.md). Keep the existing decision record.
- Resolve linked resources from the real skill directory. If an installer copied only this file, locate the full checkout before proceeding.
