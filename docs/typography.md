# Typography that survives real content

Choose one pairing per product and keep it through checkout, help and errors. Each row offers an offline stack and an optional [Google Fonts](https://fonts.google.com/) pairing in **heading / body** order. A repeated family uses weight for hierarchy. Confirm language coverage, required weights and font rights before shipping. No example downloads a font.

| Niche | Web-safe first choices | Google Fonts option | What to set first |
| --- | --- | --- | --- |
| Dental / medical clinic | Georgia / Arial | Source Serif 4 / Source Sans 3 | Appointment instructions and a long practitioner name |
| Salon / beauty | Georgia / Verdana | Lora / DM Sans | Treatment, duration and price on one scan line |
| Restaurant / cafe | Georgia / Arial | Fraunces / Work Sans | Dish, price and allergen line after wrapping |
| Law firm | Times New Roman / Arial | Libre Baskerville / Source Sans 3 | Practice heading and a full paragraph of guidance |
| Real estate | Georgia / Arial | Newsreader / Public Sans | Long street name, floor area and local price |
| Finance / fintech | Arial / Arial | IBM Plex Sans / IBM Plex Sans | Negative balances, decimals and ambiguous 0/O |
| SaaS / tech startup | Georgia / Arial | Source Serif 4 / Inter | Hero headline and the most crowded toolbar |
| Fitness / gym | Trebuchet MS / Arial | Barlow Condensed / Barlow | Time and class name at arm's length |
| Luxury / jewellery | Georgia / Verdana | Cormorant Garamond / Karla | Collection title and a small, readable metal specification |
| Kids / education | Trebuchet MS / Verdana | Nunito / Atkinson Hyperlegible | Instruction, answer choices and mixed-case letterforms |
| Home services / trades | Arial / Verdana | Archivo / Public Sans | Phone numbers, coverage area and quote action |
| Fashion / boutique | Times New Roman / Arial | Bodoni Moda / DM Sans | Editorial title, variant name and size guidance |

Append `serif` to a serif stack and `sans-serif` to a sans stack. For example, use `"Source Serif 4", Georgia, serif` paired with `Inter, Arial, sans-serif`. Use only installed or supplied faces. If the product needs another writing system, test a language-appropriate fallback with a fluent reader. Measure the longest legitimate string in that script.

## The 1.25 scale

Base size is `1rem`. Each step equals `1rem × 1.25ⁿ`. Values below are rounded for reading. The stylesheet keeps the underlying steps in rem. Keep the root at the reader's default size.

| Token | Step | At 16px | Use |
| --- | ---: | ---: | --- |
| `--type-small` | −1 | 12.80px | Brief secondary metadata and eyebrow labels |
| `--type-body` | 0 | 16.00px | Body, fields, buttons and instructions |
| `--type-lead` | 1 | 20.00px | Lead paragraph or card title |
| `--type-title` | 2 | 25.00px | Group title or dashboard total |
| `--type-section` | 3 | 31.25px | Section heading or compact page title |
| `--type-page` | 4 | 39.06px | Mobile display or desktop page title |
| `--type-display` | 5 | 48.83px | Tablet display |
| `--type-hero` | 6 | 61.04px | Wide hero or gallery heading |

- Use 1.5 unitless leading for body and controls and 1.15 for headings. Let the line box grow for scripts that need it. Never clip accents or descenders.
- Cap reading columns at 65–75 characters. Start at 68ch and count a representative line, since ch measures the width of a zero. Narrow screens naturally fit less.
- Start at 360px with the page step for display. Move up one step at 768px and another at 1024px if the headline fits. Keep article copy stable at 1440px. Prefer natural wrapping and balanced titles to hard line breaks.
- Give task-heavy screens three or four active sizes. Keep labels at the body size. Use 400 for reading, 700 for controls and a single heading weight. Save tightly set display faces for short titles.
- Use tabular figures and a common currency precision for comparable values. Right-align numbers and left-align names. Never hide the distinguishing part of an identifier.
- For optional web fonts, load only used weights, provide fallbacks and use `font-display: swap`. Test with the font blocked, 200% text size and 400% page zoom. Look for a shifted button, orphaned unit or clipped error.

[Inspect the implementation](../components/tokens.css) · [Run the type checks](qa-checklist.md)
