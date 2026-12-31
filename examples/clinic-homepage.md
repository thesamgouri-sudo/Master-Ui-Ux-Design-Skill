# Dental clinic homepage · from first question to request

**Worked example.** This is an illustrative brief for a general dental practice. The practice, content decisions and workflow are examples. No clinician, fee, opening time or availability is asserted.

## Brief and research

A new patient is on a phone. They want to know what a first visit involves and whether sending a request reserves a time. The example practice has a timber reception desk and white walls. Its goal is a request for contact. No booking service or approved images were supplied.

Apply [the research notes](../docs/design-research.md) in three places. Use Airbnb's idea of orienting a visitor with a sequence of spaces. Use the Lightning form pattern to keep labels and instructions together. Use Stripe's distinction between a correctable input and a failed transaction to separate a valid request from an actual booking. Before a real launch, inspect two local practices and confirm the reception workflow with the clinic.

## Choice shown to the practice

| Choice | Why it fits | Text / canvas | Muted / canvas | Label / button | Border / surface |
| --- | --- | ---: | ---: | ---: | ---: |
| Safe premium · Quiet Harbour | Deep teal `#075C59` distinguishes the request action. Warm clay `#913E28` relates to the timber in reception. | 13.15:1 | 6.37:1 | 7.82:1 | 3.86:1 |
| Bold premium · Cobalt Linen | Cobalt `#184DA6` is easier to make prominent in a busy location finder. The linen canvas `#F8F5ED` suits a practice with several branches. | 14.51:1 | 6.56:1 | 7.92:1 | 4.06:1 |

**Example decision** — Quiet Harbour. This single-practice brief needs a calm introduction and one contact action. The second option would spend extra visual emphasis on a location choice the visitor never makes. Use [the complete palette](../docs/colour-palettes.md).

Georgia headings and Arial body keep the preview offline. Start with 39.06px headings and 16px body text, 1.15 and 1.5 leading. At 768px place the visit outline beside the introduction. At 1024px use a 7/5 split inside 1200px. Keep request fields within 640px.

## Section plan and copy

| Section | Visitor's question | Example content or direction |
| --- | --- | --- |
| Header | Where am I? | Practice name and a descriptive link to first-visit information. Confirm the real name before publication. |
| Hero | Is this for me? | “Plan your first dental visit.” Explain exactly what a request does. |
| First visit | What happens next? | Introduce the person who responds, how options are discussed and how a time is agreed. Verify those steps with reception. |
| Photography | Will I recognise the entrance? | Commission a 3:2 exterior frame with the door visible and a 4:5 reception crop. Exclude patient records and identifiable bystanders. Use a factual caption. |
| Practical details | Can I get there? | Insert verified access details, address, opening hours and transport information. Omit unverified fields from the public page. |
| Request | Have I booked? | “Choose when you would like a call.” Confirm that the selection is a preference. Avoid collecting health details in a general enquiry form. |

## Working page

Save the following as an HTML file inside this directory, beside this guide. The shared stylesheet is the only dependency. The demo collects a preference only. In production, replace the preview with an approved contact route, validated contact fields and a confirmed response.

```html
<!DOCTYPE html>
<html lang="en" data-palette="quiet-harbour">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>First dental visit · Example clinic</title>
  <link rel="stylesheet" href="../components/tokens.css">
</head>
<body>
  <a class="skip button" href="#main">Skip to content</a>
  <header class="mast">
    <div class="wrap row between">
      <strong>Example dental clinic</strong>
      <a href="#visit">First visit</a>
    </div>
  </header>
  <main class="wrap stack" id="main" tabindex="-1">
    <div class="intro split">
      <div class="stack">
        <p class="eyebrow">New patients · Example content</p>
        <h1>Plan your first dental visit</h1>
        <p class="lead">Choose a preferred time of day for a call. Reception will discuss available appointments before you decide.</p>
        <a class="button primary" href="#request">Choose a call time</a>
      </div>
      <section class="panel stack" id="visit" aria-labelledby="steps">
        <h2 id="steps">How a request works</h2>
        <ol class="stack">
          <li>Share your preferred part of the day.</li>
          <li>Discuss suitable times with reception.</li>
          <li>Confirm a time together before travelling.</li>
        </ol>
      </section>
    </div>
    <section class="rule-top stack" aria-labelledby="arrival">
      <h2 id="arrival">Finding the practice</h2>
      <p class="muted">Example placeholder — add the verified entrance photograph, address, access details and hours here.</p>
    </section>
    <section id="request" class="panel demo stack" aria-labelledby="request-title">
      <h2 id="request-title">When would you like a call?</h2>
      <form class="stack" novalidate>
        <label for="period">Preferred time of day (required)</label>
        <select id="period" required aria-describedby="help problem">
          <option value="">Choose a time of day</option>
          <option>Morning</option>
          <option>Afternoon</option>
        </select>
        <p id="help">This preview sends no request and reserves no appointment.</p>
        <p id="problem" class="error" hidden>Choose morning or afternoon.</p>
        <button type="submit" class="primary">Check preference</button>
        <p role="status" class="success"></p>
      </form>
    </section>
    <div class="commit"><a href="#period">Review call preference</a></div>
  </main>
  <script>
    const field = document.querySelector('#period');
    const problem = document.querySelector('#problem');
    const statusLine = document.querySelector('[role="status"]');
    field.addEventListener('change', () => {
      field.removeAttribute('aria-invalid');
      problem.hidden = true;
      statusLine.textContent = '';
    });
    document.querySelector('form').addEventListener('submit', event => {
      event.preventDefault();
      if (!field.value) {
        field.setAttribute('aria-invalid', 'true');
        problem.hidden = false;
        field.focus();
        return;
      }
      statusLine.textContent = field.value + ' selected. No request was sent.';
    });
  </script>
</body>
</html>
```

## Handoff and QA

- Check 360, 768, 1024 and 1440px. Follow the time link, submit an empty choice, correct it by keyboard and change a successful choice. The old confirmation must clear.
- Error text on white is 7.54:1. The primary focus indicator against the canvas is 7.28:1. Verify the sticky link never covers the selected field.
- Reference [form recovery](../components/forms.html) for field-level validation. For live submission, preserve entries on failure, block duplicate requests and confirm only what the service acknowledges.
- **Production blockers** include approved clinic facts, licensed imagery, verified policies, an accessible contact alternative, a secure service and a full [QA run](../docs/qa-checklist.md) against that service.
