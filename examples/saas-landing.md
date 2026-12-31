# SaaS landing page · demonstrate the change

**Worked example.** Proof Desk is a fictional review tool for small print teams. All copy, sample jobs and plan terms are illustrative. There are no customer claims, live accounts or purchases.

## Brief and research

A production editor following a link about proof revisions wants to know whether a change to a print order would be obvious before approval. The conversion is a completed sample comparison. There are no approved screenshots or performance figures.

Borrow alignment discipline from [Linear and the other references](../docs/design-research.md). Keep each field in the same location across revisions. Borrow the instructional sequence from Stripe's documentation by pairing the action with the expected outcome. Use the comparison principles in the research guide to put limits in the same order for both plans. A live project should also inspect two actual alternatives and observe an editor checking a proof.

## Palette presentation

| Direction | Company fit and trade-off | Text / canvas | Muted / canvas | Label / button | Border / surface |
| --- | --- | ---: | ---: | ---: | ---: |
| Safe premium · Drafting Ink | Forest `#075843` on warm paper `#F7F7F2` feels at home beside print work. Keep rust `#A13C20` for the changed field label. | 14.06:1 | 6.09:1 | 8.45:1 | 4.00:1 |
| Bold premium · Signal Blue | Blue `#1949CB` separates the main control from technical detail. It could compete with marked-up proofs in a busy editor. | 15.18:1 | 6.57:1 | 7.35:1 | 4.04:1 |

**Example decision** — Drafting Ink gives the paper sample visual priority. Pair Georgia and Arial. Keep one 1.25 scale, tabular numbers and 68ch body measure. Use 16px gutters at 360px, 24px at 768px and 32px at 1024px. Stop at 1200px on wider screens.

## Page sequence

| Section | Copy or behaviour | Why here |
| --- | --- | --- |
| Promise | “Catch proof changes before your print team signs off.” | Matches the entry question. |
| Product demonstration | “Compare revisions” reveals the changed quantity beside the original. | Demonstrates the mechanism without a borrowed screen or a testimonial. |
| Explanation | “Read the original. Inspect the revision. Resolve the difference.” | Makes the next task explicit. |
| Plans | Compare one editor with five editors. Keep the same feature order and state the billing period. | A visitor can evaluate the offer after seeing the workflow. |
| Objection | “Do I need an account?” Explain the local sample. | Removes uncertainty before the final link back to the comparison. |

## Working page

Save the block to an HTML file in this directory. The comparison runs locally. The plan link opens the included [pricing study](../components/pricing.html), where the example amounts can be checked.

```html
<!DOCTYPE html>
<html lang="en" data-palette="drafting-ink">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Proof Desk · Example revision tool</title>
  <link rel="stylesheet" href="../components/tokens.css">
</head>
<body>
  <a class="skip button" href="#main">Skip to content</a>
  <header class="mast">
    <nav class="wrap row between" aria-label="Page">
      <strong>Proof Desk · Example</strong>
      <a href="#plans">Plans</a>
    </nav>
  </header>
  <main class="wrap stack" id="main" tabindex="-1">
    <section class="intro split" aria-labelledby="promise">
      <div class="stack">
        <p class="eyebrow">For print teams</p>
        <h1 id="promise">Catch proof changes before your print team signs off</h1>
        <p class="lead">Read the original. Inspect the revision. Resolve the difference.</p>
        <button type="button" class="primary" id="compare" aria-expanded="false" aria-controls="revision">
          Compare revisions
        </button>
      </div>
      <div class="panel stack numeral">
        <h2>Sample job · River bend</h2>
        <p>Original order · A3 · 24 copies</p>
        <div id="revision" class="paper stack tight" hidden>
          <p class="eyebrow">Quantity changed</p>
          <p>Revised order · A3 · 30 copies</p>
          <p>Confirm the additional 6 copies with the editor before printing.</p>
        </div>
        <p id="notice" role="status">One revision is available.</p>
      </div>
    </section>
    <section id="plans" class="rule-top stack" aria-labelledby="plans-title">
      <h2 id="plans-title">Choose by team size</h2>
      <p>Example monthly pricing in USD. Both plans include print-ready exports.</p>
      <div class="grid two">
        <article class="panel stack">
          <h3>Solo</h3>
          <p>1 editor · 3 projects · $12 billed monthly</p>
        </article>
        <article class="panel stack">
          <h3>Studio</h3>
          <p>5 editors · Unlimited projects · $24 billed monthly</p>
        </article>
      </div>
      <a href="../components/pricing.html">Review billing options</a>
    </section>
    <section class="rule-top stack" aria-labelledby="faq">
      <h2 id="faq">Before you try it</h2>
      <details>
        <summary>Do I need an account?</summary>
        <p>No. The sample runs in your browser. No files are uploaded.</p>
      </details>
      <a href="#compare">Return to the comparison</a>
    </section>
  </main>
  <script>
    const button = document.querySelector('#compare');
    const panel = document.querySelector('#revision');
    const notice = document.querySelector('#notice');
    button.addEventListener('click', () => {
      panel.hidden = !panel.hidden;
      button.setAttribute('aria-expanded', String(!panel.hidden));
      button.textContent = panel.hidden ? 'Compare revisions' : 'Hide revision';
      notice.textContent = panel.hidden
        ? 'One revision is available.'
        : 'Quantity increased from 24 to 30 copies. Paper size is unchanged.';
    });
  </script>
</body>
</html>
```

## Handoff and QA

- At 360px test whether the comparison remains understandable after wrapping. At 768, 1024 and 1440px confirm the original and revision align. Test the button twice using Space. Check the accessible expanded state, focus and announcement.
- Verify 30 − 24 = 6 against the sample. Remove colour and confirm the change is still explicit. The primary indicator on canvas is 7.86:1.
- Select Studio in the pricing study, switch to annual and check the $240 total. Confirm that returning to monthly restores $24. No payment should occur.
- **Measurement proposal** — count the first successful reveal per eligible visit if analytics is authorised. Track failed comparisons separately. No telemetry is installed in the example.
- **Production blockers** include verified plan terms, supported file types, an approved demo job, permission handling, an accessible error path and the [release gate](../docs/qa-checklist.md) against the real product.
