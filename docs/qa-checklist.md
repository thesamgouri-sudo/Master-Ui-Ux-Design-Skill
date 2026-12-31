# QA checklist · release gate

Make a copy of the result table for each delivery. Mark **Pass**, **Fail**, **Blocked** or **N/A** with evidence. Explain N/A. A screenshot supports visual observations only. A missing browser, assistive technology, credential or endpoint is a blocker for that check. Never turn an unrun check into a pass.

## 1. Establish the test

- [ ] Identify the file or URL, revision, browser, OS, zoom, theme, language and primary user task. Mark demo data and disconnected services.
- [ ] Open the entry point directly. Follow every local link and fragment, check the console, test a refresh and check missing assets. For this pack, disable the network and open [the gallery](../components/index.html) with a file URL.
- [ ] Compare the result with the accepted direction. Check the [anti-slop list](anti-slop.md), truthful copy, approved images, headline outcome and one dominant action per decision.

## 2. Layout and reading

| Viewport in CSS pixels | Exercise |
| --- | --- |
| 360 × 800 | One column first. Wrap long labels. Reach the booking or purchase action without covering the last input. |
| 768 × 1024 | Look for a stranded grid cell, premature two-column form or wrongly cropped image. |
| 1024 × 768 | Check landscape height, menu dismissal and a long table. Ensure a pinned control leaves reading space. |
| 1440 × 900 | Confirm the container stops expanding. Measure the prose column and section alignment. |

- [ ] Drag between widths. Test at 320px and at 400% zoom on a 1280px-wide browser. No page-wide horizontal scrolling. A genuinely two-dimensional table may scroll within a named, keyboard-accessible region.
- [ ] At 200% text size, check the longest name, negative amount, long email and translated label. Inspect 1.5 body and 1.15 heading leading, 1.25 type steps and 65–75 character maximum prose measure.
- [ ] Test 1.5 line height, 2em paragraph spacing, 0.12em letter spacing and 0.16em word spacing together. Keep content and actions visible.
- [ ] Check every spacing token against 4/8/12/16/24/32/48/64px. Inspect radius, border and shadow roles. Check fallback fonts with downloads disabled.
- [ ] Verify image rights, intrinsic dimensions, reserved aspect ratio, focal point, appropriate resolution at 2× and useful alt text. Use `object-fit: cover` for intentional crops and `contain` for whole objects. Decorative images have empty alt or are hidden from assistive technology.

## 3. Colour and interaction

- [ ] Measure rendered foreground/background, muted text, hover, active, disabled, errors and text over media. Use unrounded ratios. Require 4.5:1 normal text, 3:1 large text (24px regular or 18.67px bold) and 3:1 for necessary boundaries, state indicators and graphics. Keep disabled controls legible by house policy.
- [ ] Run `python3 scripts/check_palettes.py` when changing this pack. Recompute custom colours and actual composite backgrounds. Record the weakest relevant ratios by name.
- [ ] Test hover, focus-visible, pressed/active and disabled treatment for each applicable control. Use native disabled buttons and explanatory text. Remove unavailable links or show plain text. Disabled elements must never perform the action.
- [ ] Measure each actionable hit area at least 44 × 44 CSS pixels including icon buttons, labels acting as targets and dialog close actions. Verify nearby targets do not overlap.
- [ ] Test keyboard alone with Tab, Shift+Tab, Enter, Space, arrow keys where applicable and Escape. Check skip link, logical DOM order, visible focus, no traps and no focused target hidden by sticky content. Dialogs must contain focus and return it to the invoker.
- [ ] Inspect one main landmark, a descriptive title and H1, nested headings, names, roles, expanded/selected values and table headers. Use a screen reader to exercise the task, validation and status announcements. Record browser and reader.
- [ ] Turn on reduced motion and forced colours. Confirm no meaning relies on movement, colour, hover or sound alone. Normal transitions take 150–300ms ease-out and explain a state change.

## 4. Tasks and recovery

- [ ] Submit a blank form, malformed value and corrected value. Persistent labels, help and error associations, focus on the first error, preserved valid entries and a specific next step are required. Check paste and autofill.
- [ ] Try duplicate submission, a slow response, rejection, retry and success. Confirm server-side validation for production. Never claim a payment, booking or delivery from a local preview.
- [ ] Exercise initial empty, filtered empty, loading, populated, partial and error states where applicable. Keep filters on retry. Check reset, sorting, pagination, zero values, totals, units and date range. Verify chart values against a text equivalent.
- [ ] Compare billing cycles, currency, plan limits, total due and cancellation wording. Recheck the chosen plan after a toggle. Verify CTA destinations by keyboard and touch.
- [ ] Test with blocked media and slow connectivity. Confirm stable layout, a usable first frame, no leaked secrets and no invented testimonials, metrics or clients.

## 5. Record and decide

| Check | Environment or width | Expected → observed | Status | Fix or retest evidence |
| --- | --- | --- | --- | --- |
| Responsive | 360 / 768 / 1024 / 1440 | Record each separately | Pending | — |
| Contrast and targets | Pair names and smallest target | Record ratios and dimensions | Pending | — |
| Keyboard and assistive tech | Browser and reader | Record traversal and announcements | Pending | — |
| Forms, data and recovery | Scenario | Record states exercised | Pending | — |
| Images, motion and copy | Theme and preferences | Record evidence | Pending | — |

Reproduce each failure, fix it and rerun the affected task and adjacent widths. Only mark ready when every applicable check passes. Otherwise return the verified subset, unresolved risks and precise next test. Automated scans supplement hands-on checks.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [WAI forms](https://www.w3.org/WAI/tutorials/forms/) · [ARIA patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)
