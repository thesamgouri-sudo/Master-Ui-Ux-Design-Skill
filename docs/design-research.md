# Design research · from observation to decision

A visitor deciding whether to call a clinic needs different evidence from a dispatcher looking for an overdue job. Start with the decision, then borrow the principle that makes it easier. The observations below are paraphrased. The numbers, palettes, layouts and implementation rules in this pack are our own unless a standard is identified.

## Research before drawing

1. Record the audience, top task, device, language, constraints and what the company can prove. Ask for missing brand material. Separate approved facts from example copy.
2. Study two direct peers and one product outside the category that handles the same decision. Follow one task past the first click. Capture URLs, date, a friction point and one pattern worth testing. Report any inaccessible source.
3. Write a small test. For a salon, give someone a phone and ask them to find the duration and price of a cut before picking a time. Watch where they backtrack. A competitor's layout alone is weak evidence.
4. Build the smallest complete path at 360px, including failure and recovery. Compare it with the original task at 768, 1024 and 1440px. Revise the hierarchy before adding detail.

## What we take from the systems

| Source and observation | Decision in this pack | How to catch a bad implementation |
| --- | --- | --- |
| [Apple Human Interface Guidelines · Layout](https://developer.apple.com/design/human-interface-guidelines/layout) accommodates different text sizes and available space. | Keep the action after its explanation in reading order. Let labels wrap and columns collapse. | Double text size. A clipped price or missing submit button fails. |
| [Material Design 3 · Colour roles](https://m3.material.io/styles/color/the-color-system/) pairs surfaces with the content drawn on them. | Store a foreground contract for each fill. Use the surface colour as the primary button label only after measuring it. | Change from light to dark and inspect every filled control. |
| [Shopify Polaris · Page](https://shopify.dev/docs/api/app-home/v1.1/web-components/layout-and-structure/page) places actions in the context of a merchant task. | Give a page one owner for the title and its main action. Put item actions on the item. | Selecting a row must never make a page-wide delete look like a row command. |
| [Atlassian · Spacing](https://atlassian.design/foundations/spacing/) and [elevation](https://atlassian.design/foundations/elevation) organise gaps and layers into separate systems. | Use 8px within a field, 16px between fields, 32px between sections. A flat card needs no shadow. | Hide all dividers. Related controls should still group together. |
| [IBM Carbon · Tables](https://v10.carbondesignsystem.com/components/data-table/usage/) and [empty states](https://www.carbondesignsystem.com/building-blocks/core/patterns/empty-states) address scanning and absent data. | Keep headers stable. Explain the difference between a new account, filtered results and a failed request. | Zero matches offers a reset. A failed request offers retry and retains the query. |
| [Salesforce Lightning · Form element](https://www.lightningdesignsystem.com/2e1ef8501/p/96252b-form-element/v/66650) treats label, control, hint and validation as a unit. | Connect visible labels with `for` and hints and errors with `aria-describedby`. | After a failed submit, focus the first issue and check what the user hears. |
| [Microsoft Fluent 2 · Elevation](https://fluent2.microsoft.design/elevation) and [motion](https://fluent2.microsoft.design/motion/) help explain spatial changes. | Put depth under raised or modal layers. Use 150ms for feedback, 200ms for short transitions and up to 300ms for a larger move, all ease-out. | With reduced motion, selection, loading and dismissal must remain obvious. |
| [Radix Primitives · Accessibility](https://www.radix-ui.com/primitives/docs/overview/accessibility) treats focus and keys as component behaviour. | Start with native controls. Give a dialog an accessible name, initial focus, Escape and focus return. | Open and dismiss with the keyboard twice. Verify the second opening starts cleanly. |
| [shadcn/ui · Theming](https://ui.shadcn.com/docs/theming) separates roles from component styles. | Change a variable at the root, then check every consumer. Keep literal brand hex values out of component rules. | A palette change must update focus, borders and form feedback as well as buttons. |
| [Vercel Geist · Colours](https://vercel.com/geist/colors) uses a range of neutral values for common interface jobs. | Use text, muted text and boundary tokens. Reserve stronger colour for a decision or state. | Squint at the page. A field outline should never compete with the action. |

## Five products, five trade-offs

- **[Linear · Interface redesign](https://linear.app/now/how-we-redesigned-the-linear-ui)**. Shared alignment across small regions reduces the work of repeatedly finding controls. Align the list title, first column and filter origin. Increase density by removing repeated wrappers before reducing type.
- **[Stripe · Checkout](https://stripe.com/resources/more/checkout-screen-best-practices) and [the integration guide](https://docs.stripe.com/checkout/quickstart)**. A buyer needs a clear total and a recoverable mistake. A developer needs a runnable step and a way to verify it. Put billing period, currency and total next to commitment. In documentation, put code next to its assumptions and provide an expected result.
- **[Airbnb · Listing editor and photo tours](https://news.airbnb.com/airbnb-2023-winter-release)**. A sequence of rooms can explain space better than an attractive montage. Brief each image as an answer to a question. For a clinic, show the entrance, reception and chair in visit order. Secure rights, specify a focal point, supply 3:2 and 4:5 crops and preserve identifying details on narrow screens.
- **[Notion · Page customisation](https://www.notion.com/help/customize-and-style-your-content)**. Reading and comparison benefit from different measures. Cap prose at 68ch. Let the adjacent dataset use the available width. Honour zoom at either density.
- **[Figma · Designing UI3](https://www.figma.com/blog/our-approach-to-designing-ui3/)**. A tool needs space for the artefact and discoverable controls. Keep global navigation stable. Change the inspector when selection changes, label unfamiliar icons and provide a clear way back.

## Two kinds of craft

The [Awwwards presentation on visual storytelling, p. 11](https://assets.awwwards.com/awards/gallery/2020/10/live-presentation-chiara-denis-petr.pdf#page=11) puts typography, cropping and scroll timing in one composition. [Resn's launch case study, p. 5](https://assets.awwwards.com/awards/gallery/2020/10/resn-vanmoof.pdf#page=5) combines product exploration with live questions. The useful test is what the visitor learns from the treatment.

| Situation | Spend the visual emphasis here | Keep predictable |
| --- | --- | --- |
| Boutique collection | One asymmetric spread, an intentional crop and a short product name | Size, material, price and return details beside purchase |
| Software launch | Show one actual input becoming an output. Offer a static first frame. | The proposition and CTA work before motion or media loads |
| Operations dashboard | A single comparison with direct labels and a clear time range | Row order, filter state, units, keyboard order and retry |
| Booking flow | One orientation image and a plain explanation of the next step | Labels, focus, corrections and whether a time is confirmed |

[Awwwards · Mobile performance, pp. 32–37](https://www.awwwards.com/brainfood-mobile-performance-vol3.pdf#page=32) connects visual priorities to loading cost. Reserve aspect ratios, serve appropriate image sizes, defer below-fold media and keep the first meaningful image discoverable in the HTML. Avoid scroll takeover and decorative loading sequences. The [hero example](../components/hero.html) uses an original vector composition so the first frame also works offline.

## Colour as a decision system

[USWDS theme tokens](https://designsystem.digital.gov/design-tokens/color/theme-tokens/) describes proportional use of colour families. Our **60–30–10** adaptation budgets the whole composition. Roughly 60% is the quiet canvas, 30% supporting surfaces and secondary structure, and up to 10% emphasis shared by the primary action and one accent. Check the balance by eye. Avoid filling a quota with red or green status messages.

Warm greys have a yellow or red bias. They can connect ivory paper, skin and wood. Blue or green biased greys often sit more quietly alongside diagrams and dense controls. Compare swatches against the actual photography in daylight and low light. Use value contrast for legibility and saturation for emphasis. A vivid yellow on white can fail even when the hues feel far apart.

[Nielsen Norman Group on colour context](https://www.nngroup.com/articles/color-enhance-design/), the [NHS colour guidance](https://service-manual.nhs.uk/design-system/styles/colour) and [Shopify's ecommerce examples](https://www.shopify.com/in/blog/website-color-schemes) inform the hypotheses below. Test them with the intended audience and locale. No hue guarantees trust or conversion.

| Context | Working hypothesis | Countercheck |
| --- | --- | --- |
| Dental and medical | Deep teal for wayfinding, pale cool canvas, warm details for orientation | A warning must read as a warning beside the booking control. |
| Beauty | Plum or earth tones against warm paper leave room for texture | Verify skin and hair colours against unfiltered references. |
| Food | Brick, olive or cream support naturally warm dishes | Keep price and allergen information on an opaque surface. |
| Law and finance | Ink and cool stone support prolonged reading and numeric comparison | Show loss, gain and pending in words with distinct signs. |
| Real estate and trades | Quiet slate frames rooms. A single high-contrast action survives outdoor use. | Try a sunlit phone and an unusually long address. |
| Tech | Quiet chrome allows a screenshot or current task to carry colour | Confirm focus and selection are visible together. |
| Fitness | A dark field can make one bright interval cue easy to locate | Separate the timer cue from failure and pause. |
| Luxury and fashion | Ink, restrained gold and more empty space give material detail room | Keep dimensions, size guidance and prices legible. |
| Children and education | A friendly hue can identify one action repeatedly | Ask a learner to recognise it by shape and verb in greyscale. |

## From the first click to recovery

- **Landing**. Following [Unbounce's landing-page anatomy](https://unbounce.com/landing-page-articles/the-anatomy-of-a-landing-page/), match the entry promise, describe the outcome for a named audience, demonstrate it, answer one real objection and repeat the same destination. If a change is tested, define the completion event and a guardrail such as failed submissions. Keep unmeasured uplift out of the copy.
- **Pricing**. [NN/g on B2B trust](https://www.nngroup.com/articles/b2b-trust-from-b2c/) shows the value of comparisons in a consistent order. Compare equivalent units. Put the amount charged today next to any monthly equivalent. Test a billing switch after a plan is selected.
- **Forms**. [WAI validation](https://www.w3.org/WAI/tutorials/forms/validation/) and [GOV.UK error messages](https://design-system.service.gov.uk/components/error-message/) inform the repair path. Preserve correct entries. Name the field and offer a concrete correction. Validate again on the server. Only announce a completed transaction after confirmation.
- **Dashboards**. Follow [USWDS visualisation guidance](https://designsystem.digital.gov/components/data-visualizations/) by exposing the values behind a chart. Label units, period and population. Start magnitude bars at zero. Sorting a table should preserve its filters. An unavailable value is different from zero.
- **Type**. [Carbon's typography strategies](https://www.carbondesignsystem.com/building-blocks/foundations/typography/style-strategies) distinguish expressive from task-heavy settings. Use fewer steps of the same 1.25 scale in a tool. Keep 1.5 body leading and 1.15 heading leading. [Carbon motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) likewise suggests matching the pace to the task.

## What the numbers mean

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) sets AA contrast at 4.5:1 for normal text and 3:1 for large text (18pt regular or 14pt bold, approximately 24px or 18.67px). [Meaningful control boundaries, states and graphical objects](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) need 3:1 against relevant adjacent colours. Check the unrounded value. Meaning must survive removal of colour.

The 44 × 44 CSS pixel target is a stronger house rule based on enhanced target sizing. WCAG 2.2 AA sets a 24px minimum with exceptions. Our spacing scale, 150–300ms timing, exact grid and 60–30–10 split are project decisions. No contrast calculator can establish full accessibility.

Go from [palette choices](colour-palettes.md) to [type](typography.md), then run the [release checks](qa-checklist.md).
