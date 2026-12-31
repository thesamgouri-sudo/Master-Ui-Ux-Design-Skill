# Route a design request

Read the request in the context of the current product. Match the intended outcome, even when the user never names a skill. Open the linked skill and follow its workflow. For a global install, resolve the real skill directory first. The shared resources are two levels above it.

| If the user says something like | Start here | First useful result |
| --- | --- | --- |
| “Make a site for my salon”, “Design this app flow”, “Rework onboarding” | [ui-ux-designer](skills/ui-ux-designer/SKILL.md) | Brief and task map |
| “Improve trial starts”, “Sell this service”, “Build pricing” | [landing-page](skills/landing-page/SKILL.md) | Entry promise, objections and CTA path |
| “Make the table usable”, “Design my admin panel”, “Explain these metrics” | [dashboard-ui](skills/dashboard-ui/SKILL.md) | Operator decision, data contract and state plan |
| “Why does this feel off?”, “Review accessibility”, “Score this screen” | [design-audit](skills/design-audit/SKILL.md) | Evidence, observed score and ranked repairs |
| “Find our colours”, “Define a voice”, “Suggest logo directions” | [brand-identity](skills/brand-identity/SKILL.md) | Positioning, original directions and measured palettes |

## Mixed requests

- For an audit and redesign, capture the baseline first. Carry the evidence into the appropriate build skill and retest the same tasks.
- For identity and a screen, settle the identity first. Reuse the approved palette and type. Ask for a new decision only when a constraint changes.
- For a landing page with a product preview, use landing-page for the page and dashboard-ui for the embedded task. Keep one coherent set of tokens.
- For a site with multiple equally important routes, use ui-ux-designer to own navigation, shared components and final QA.
- If the task is genuinely ambiguous, ask which action matters most. A small requested code repair should stay within its stated scope.

## Shared working agreement

1. Ask for missing niche, audience, goal and brand assets. Accept an explicit “no assets yet”. Never invent a company history, price, credential, statistic or endorsement.
2. Read [research](docs/design-research.md) and inspect relevant current references. Record what was seen and what remains unknown. Reuse principles only.
3. For new design decisions, explain 2–3 [palette options](docs/colour-palettes.md) by company fit, trade-off and exact ratios. Respect an explicit choice. Otherwise wait for one before applying colours. A review can report findings without approval to edit.
4. Pair [type](docs/typography.md) with the chosen palette. Plan 360px first and build with [the tokens](components/tokens.css). Inspect the [working examples](components/index.html) as needed.
5. Apply [anti-slop](docs/anti-slop.md) and run [QA](docs/qa-checklist.md). Return the rationale, section plan, implementation files, observed results, open risks and next test. Never imply unperformed checks passed.

## Working in this repository

Keep file previews offline. The public examples use English and labelled sample data. Leave personal material in `private/`. Preserve relative links. Run `python3 scripts/check_palettes.py` after changing documentation or colour values. Use [CONTRIBUTING.md](CONTRIBUTING.md) for the release checks.
