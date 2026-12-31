# Contributing

Bring a specific interface problem and a reproducible way to see the improvement. Keep each change small enough to check independently.

## Before opening a pull request

1. Describe the user, task, failing condition and expected behaviour. Include the affected file and a reduced example. Never attach private client work, secrets or real customer data.
2. Read [the router](AGENTS.md) and relevant skill. Keep skill names identical to directory names. Each skill needs only `name` and `description` in frontmatter, the seven existing sections in order, and 80–140 lines.
3. Name your research sources and link to the original guidance. Write a new principle, the decision it supports and a test. Do not copy company assets, text, logos, page layouts or illustrations.
4. Keep gallery examples framework-free and functional from a file URL without an internet connection. Use original art or material cleared for redistribution. Keep English example content visibly labelled.
5. Update the affected example, README links and changelog. Open the Markdown preview and check local links and heading anchors.

## If you change a palette

- Keep one role per line in each `:root[data-palette="…"]` block. Use six-digit hex, the same identifier and the same 11 roles in [the guide](docs/colour-palettes.md) and [tokens.css](components/tokens.css).
- Run the following commands from the repository root with Python 3.9 or newer. Substitute the changed ID in the first command. The checker prints that matrix before testing it for staleness.

```bash
python3 scripts/check_palettes.py --show drafting-ink
python3 scripts/check_palettes.py
```

- Update the matrix, summary ratios and every usage sample. Recheck the default root values for Drafting Ink, the native colour scheme and the descriptive reason for each option.
- Keep the gallery option list in the guide's order. If deliberately expanding the collection, update the expected count in the checker and the published totals in the docs.
- Verify measured interaction states in the browser. The checker covers published pairs and token parity. It cannot inspect rendered overlays or keyboard behaviour.

## Browser smoke test

Open [the gallery](components/index.html) offline. Change to a light and a dark palette. Navigate into each changed example. Confirm that the theme follows. Copy the CSS or check the manual selection fallback.

| Study | Test |
| --- | --- |
| Buttons | Save, mark ready and undo twice. Check disabled controls and focus. |
| Forms | Submit empty fields, enter a malformed address, correct it and clear the form. |
| Cards | Expand a note, save two prints, then deselect one. Check the announced shortlist. |
| Pricing | Select Studio and switch to annual. The example must show $20/month and $240 billed annually. Press Escape in review. |
| Hero | Follow the outline, open the booking preview, close it and follow the form link. |
| Dashboard | Filter to Printing, sort by copies, trigger a failure and retry. The two visible rows should still total 40 sample copies. |

Run the full [QA checklist](docs/qa-checklist.md) and [anti-slop review](docs/anti-slop.md). Attach the browser, widths, keyboard sequence, comparison ratios, before/after evidence and any blocked tests to the pull request. Keep contributor screenshots and recordings free of personal information.

Contributions are published under the [MIT licence](LICENSE). Submit only work you have the right to share.
