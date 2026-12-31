# Colour palettes · 12 niches, 24 choices

Start with the customer's task and the company's real materials. Show both options for the niche. Offer a third only when approved brand colours justify it and you have measured its pairs. Name a trade-off, ask for a choice and wait. When a direction is already approved, record it. Never silently swap in another palette.

| Niche | Safe premium | Bold premium |
| --- | --- | --- |
| Dental / medical clinic | Quiet Harbour · `#075C59` | Cobalt Linen · `#184DA6` |
| Salon / beauty | Rose Clay · `#78384F` | Aubergine Silk · `#FFC3A6` |
| Restaurant / cafe | Kiln · `#943A20` | Night Market · `#FFD076` |
| Law firm | Chambers · `#203D5D` | Oxblood · `#711F35` |
| Real estate | Open House · `#185647` | Blueprint · `#164F9C` |
| Finance / fintech | Ledger · `#193E70` | After Hours · `#83DCEC` |
| SaaS / tech startup | Drafting Ink · `#075843` | Signal Blue · `#1949CB` |
| Fitness / gym | Trackside · `#A03814` | Split Time · `#CEFA68` |
| Luxury / jewellery | Assay · `#EAC987` | Midnight Enamel · `#FFD477` |
| Kids / education | Storybook · `#2450A7` | Rainforest · `#006451` |
| Home services / trades | Work Order · `#154C85` | Beacon · `#FFDA5D` |
| Fashion / boutique | Selvedge · `#292622` | Atelier Red · `#A2142A` |

## Read the swatches as a contract

Use the [live gallery](../components/index.html) to preview each option. For a project, set the indicated `data-palette` on `<html>` with [tokens.css](../components/tokens.css), or copy the block and replace its selector with `:root`. Set `color-scheme` to match the canvas when using a block alone.

- Give about 60% to the canvas, 30% to surface and secondary structure, and 10% to emphasis. Use one primary for action, one accent for a small highlight. Status colours are reserved for messages with words.
- Use **text**, **muted-text**, **primary**, **secondary**, **accent**, **success**, **warning** and **error** on **background** or **surface**. The primary fill uses **surface** as its label, including on dark themes. Use **border** for meaningful outlines on either base. Separate similarly coloured surfaces with this border when the edge matters.
- The lower triangle covers all 55 distinct unordered pairs per palette. Look up the later role's row and the earlier role's column. Contrast is symmetric. The omitted diagonal is always 1:1. A blank cell has its value in the other half. Entries are ratios to 1, rounded to two decimals for display only.
- **T** passes 4.5:1 for normal text. **U** passes 3:1 only for large text (24px regular or 18.67px bold and above) and meaningful UI. **×** fails both. Never use a failed pair to convey information. A background beside a surface can be decorative. Green text directly on red often fails and is unnecessary.
- **P** primary, **S** secondary, **A** accent, **BG** background, **SF** surface, **T** text, **M** muted text, **B** border, **OK** success, **W** warning, **E** error. Column T means text. A suffix T means the pair passes for text.

[WCAG contrast](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio) uses sRGB linearised at 0.04045 and luminance coefficients 0.2126, 0.7152 and 0.0722. Divide the lighter luminance plus 0.05 by the darker plus 0.05. Check composites separately if adding transparency, photography or interaction overlays.

Run `python3 scripts/check_palettes.py` from the repository root to verify 1,320 ratios, including 432 required combinations, CSS parity and gallery choices. Use `--show drafting-ink` for one matrix. For a change, update the CSS and documentation blocks, regenerate the matrix with `--show`, then rerun. Revisit the short summaries and examples too.

## Present a decision

> Your rooms have warm wood and cool white walls. Quiet Harbour picks up both and gives new patients one clear booking colour. Cobalt Linen gives the location finder more emphasis. Which should guide the homepage?

Attach the measured text, muted, button and boundary ratios for each option. Use the chosen palette through validation, hover, focus and recovery.

## 1. Dental / medical clinic

### Safe premium · Quiet Harbour

**Calm trust.** Deep teal keeps booking easy to find on a cool canvas. A clay accent connects clinical rooms to warm wood.

Text on canvas 13.15:1 · Muted on canvas 6.37:1 · Button label on primary 7.82:1 · Border on canvas 3.59:1.

```css
:root[data-palette="quiet-harbour"] {
  --primary: #075C59;
  --secondary: #355365;
  --accent: #913E28;
  --background: #F2F8F7;
  --surface: #FFFFFF;
  --text: #152F33;
  --muted-text: #465F61;
  --border: #708685;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.04 × |  |  |  |  |  |  |  |  |  |
| A | 1.09 × | 1.13 × |  |  |  |  |  |  |  |  |
| BG | 7.28 T | 7.59 T | 6.69 T |  |  |  |  |  |  |  |
| SF | 7.82 T | 8.15 T | 7.18 T | 1.07 × |  |  |  |  |  |  |
| T | 1.81 × | 1.73 × | 1.97 × | 13.15 T | 14.13 T |  |  |  |  |  |
| M | 1.14 × | 1.19 × | 1.05 × | 6.37 T | 6.84 T | 2.07 × |  |  |  |  |
| B | 2.03 × | 2.11 × | 1.86 × | 3.59 U | 3.86 U | 3.66 U | 1.77 × |  |  |  |
| OK | 1.04 × | 1.09 × | 1.04 × | 6.98 T | 7.50 T | 1.88 × | 1.10 × | 1.94 × |  |  |
| W | 1.08 × | 1.13 × | 1.01 × | 6.74 T | 7.24 T | 1.95 × | 1.06 × | 1.88 × | 1.04 × |  |
| E | 1.04 × | 1.08 × | 1.05 × | 7.01 T | 7.54 T | 1.87 × | 1.10 × | 1.95 × | 1.01 × | 1.04 × |

### Bold premium · Cobalt Linen

**Confident clarity.** Choose cobalt for a busy multi-location directory where patients need to spot a single next step quickly. Warm linen softens the search area.

Text on canvas 14.51:1 · Muted on canvas 6.56:1 · Button label on primary 7.92:1 · Border on canvas 3.73:1.

```css
:root[data-palette="cobalt-linen"] {
  --primary: #184DA6;
  --secondary: #283954;
  --accent: #8C461F;
  --background: #F8F5ED;
  --surface: #FFFFFF;
  --text: #172335;
  --muted-text: #485970;
  --border: #737F91;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.47 × |  |  |  |  |  |  |  |  |  |
| A | 1.14 × | 1.67 × |  |  |  |  |  |  |  |  |
| BG | 7.27 T | 10.69 T | 6.40 T |  |  |  |  |  |  |  |
| SF | 7.92 T | 11.64 T | 6.97 T | 1.09 × |  |  |  |  |  |  |
| T | 2.00 × | 1.36 × | 2.27 × | 14.51 T | 15.81 T |  |  |  |  |  |
| M | 1.11 × | 1.63 × | 1.02 × | 6.56 T | 7.15 T | 2.21 × |  |  |  |  |
| B | 1.95 × | 2.87 × | 1.72 × | 3.73 U | 4.06 U | 3.90 U | 1.76 × |  |  |  |
| OK | 1.06 × | 1.55 × | 1.08 × | 6.88 T | 7.50 T | 2.11 × | 1.05 × | 1.85 × |  |  |
| W | 1.09 × | 1.61 × | 1.04 × | 6.65 T | 7.24 T | 2.18 × | 1.01 × | 1.78 × | 1.04 × |  |
| E | 1.05 × | 1.54 × | 1.08 × | 6.92 T | 7.54 T | 2.10 × | 1.05 × | 1.86 × | 1.01 × | 1.04 × |

## 2. Salon / beauty

### Safe premium · Rose Clay

**Soft and composed.** A mulberry booking action and pale blush canvas sit quietly beside natural-light portraits and treatment menus.

Text on canvas 13.65:1 · Muted on canvas 6.40:1 · Button label on primary 8.48:1 · Border on canvas 3.62:1.

```css
:root[data-palette="rose-clay"] {
  --primary: #78384F;
  --secondary: #59444D;
  --accent: #88411D;
  --background: #FBF5F3;
  --surface: #FFFFFF;
  --text: #35232A;
  --muted-text: #6D535C;
  --border: #927B81;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.05 × |  |  |  |  |  |  |  |  |  |
| A | 1.14 × | 1.20 × |  |  |  |  |  |  |  |  |
| BG | 7.85 T | 8.25 T | 6.90 T |  |  |  |  |  |  |  |
| SF | 8.48 T | 8.90 T | 7.44 T | 1.08 × |  |  |  |  |  |  |
| T | 1.74 × | 1.66 × | 1.98 × | 13.65 T | 14.73 T |  |  |  |  |  |
| M | 1.23 × | 1.29 × | 1.08 × | 6.40 T | 6.90 T | 2.13 × |  |  |  |  |
| B | 2.17 × | 2.28 × | 1.90 × | 3.62 U | 3.91 U | 3.77 U | 1.77 × |  |  |  |
| OK | 1.13 × | 1.19 × | 1.01 × | 6.95 T | 7.50 T | 1.97 × | 1.09 × | 1.92 × |  |  |
| W | 1.17 × | 1.23 × | 1.03 × | 6.71 T | 7.24 T | 2.03 × | 1.05 × | 1.85 × | 1.04 × |  |
| E | 1.12 × | 1.18 × | 1.01 × | 6.98 T | 7.54 T | 1.96 × | 1.09 × | 1.93 × | 1.01 × | 1.04 × |

### Bold premium · Aubergine Silk

**Expressive and intimate.** For a night studio, a plum field frames high-contrast cut details. Keep the peach action away from skin samples.

Text on canvas 16.46:1 · Muted on canvas 10.99:1 · Button label on primary 9.51:1 · Border on canvas 5.72:1.

```css
:root[data-palette="aubergine-silk"] {
  --primary: #FFC3A6;
  --secondary: #DDC7E8;
  --accent: #F3A8C9;
  --background: #201721;
  --surface: #332334;
  --text: #FFF7F3;
  --muted-text: #DCC8D4;
  --border: #A58D9D;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.01 × |  |  |  |  |  |  |  |  |  |
| A | 1.21 × | 1.19 × |  |  |  |  |  |  |  |  |
| BG | 11.28 T | 11.12 T | 9.33 T |  |  |  |  |  |  |  |
| SF | 9.51 T | 9.37 T | 7.87 T | 1.19 × |  |  |  |  |  |  |
| T | 1.46 × | 1.48 × | 1.76 × | 16.46 T | 13.87 T |  |  |  |  |  |
| M | 1.03 × | 1.01 × | 1.18 × | 10.99 T | 9.26 T | 1.50 × |  |  |  |  |
| B | 1.97 × | 1.94 × | 1.63 × | 5.72 T | 4.82 T | 2.88 × | 1.92 × |  |  |  |
| OK | 1.02 × | 1.00 × | 1.19 × | 11.11 T | 9.37 T | 1.48 × | 1.01 × | 1.94 × |  |  |
| W | 1.05 × | 1.06 × | 1.27 × | 11.83 T | 9.97 T | 1.39 × | 1.08 × | 2.07 × | 1.06 × |  |
| E | 1.21 × | 1.20 × | 1.00 × | 9.30 T | 7.84 T | 1.77 × | 1.18 × | 1.63 × | 1.20 × | 1.27 × |

## 3. Restaurant / cafe

### Safe premium · Kiln

**Warm appetite.** A tomato menu link and oat canvas suit a daylight café. The olive accent leaves most of the colour to the food.

Text on canvas 13.99:1 · Muted on canvas 6.82:1 · Button label on primary 7.28:1 · Border on canvas 3.65:1.

```css
:root[data-palette="kiln"] {
  --primary: #943A20;
  --secondary: #544237;
  --accent: #526124;
  --background: #FBF5E9;
  --surface: #FFFFFF;
  --text: #30231C;
  --muted-text: #675144;
  --border: #907C6F;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.30 × |  |  |  |  |  |  |  |  |  |
| A | 1.07 × | 1.40 × |  |  |  |  |  |  |  |  |
| BG | 6.70 T | 8.75 T | 6.25 T |  |  |  |  |  |  |  |
| SF | 7.28 T | 9.50 T | 6.79 T | 1.09 × |  |  |  |  |  |  |
| T | 2.09 × | 1.60 × | 2.24 × | 13.99 T | 15.19 T |  |  |  |  |  |
| M | 1.02 × | 1.28 × | 1.09 × | 6.82 T | 7.40 T | 2.05 × |  |  |  |  |
| B | 1.84 × | 2.40 × | 1.71 × | 3.65 U | 3.96 U | 3.83 U | 1.87 × |  |  |  |
| OK | 1.03 × | 1.27 × | 1.10 × | 6.91 T | 7.50 T | 2.03 × | 1.01 × | 1.89 × |  |  |
| W | 1.00 × | 1.31 × | 1.07 × | 6.67 T | 7.24 T | 2.10 × | 1.02 × | 1.83 × | 1.04 × |  |
| E | 1.04 × | 1.26 × | 1.11 × | 6.94 T | 7.54 T | 2.01 × | 1.02 × | 1.90 × | 1.01 × | 1.04 × |

### Bold premium · Night Market

**Vivid and warm.** A saffron action stays distinct on a dark counter for an evening menu. Reserve coral for a single seasonal feature.

Text on canvas 15.68:1 · Muted on canvas 10.72:1 · Button label on primary 9.77:1 · Border on canvas 5.67:1.

```css
:root[data-palette="night-market"] {
  --primary: #FFD076;
  --secondary: #F0DBB9;
  --accent: #FF997A;
  --background: #201D17;
  --surface: #322A20;
  --text: #FFF6E7;
  --muted-text: #DECCB3;
  --border: #A6937B;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.07 × |  |  |  |  |  |  |  |  |  |
| A | 1.44 × | 1.54 × |  |  |  |  |  |  |  |  |
| BG | 11.63 T | 12.44 T | 8.07 T |  |  |  |  |  |  |  |
| SF | 9.77 T | 10.44 T | 6.78 T | 1.19 × |  |  |  |  |  |  |
| T | 1.35 × | 1.26 × | 1.94 × | 15.68 T | 13.17 T |  |  |  |  |  |
| M | 1.09 × | 1.16 × | 1.33 × | 10.72 T | 9.00 T | 1.46 × |  |  |  |  |
| B | 2.05 × | 2.19 × | 1.42 × | 5.67 T | 4.76 T | 2.77 × | 1.89 × |  |  |  |
| OK | 1.08 × | 1.16 × | 1.33 × | 10.73 T | 9.01 T | 1.46 × | 1.00 × | 1.89 × |  |  |
| W | 1.02 × | 1.09 × | 1.41 × | 11.41 T | 9.59 T | 1.37 × | 1.06 × | 2.01 × | 1.06 × |  |
| E | 1.30 × | 1.39 × | 1.11 × | 8.97 T | 7.54 T | 1.75 × | 1.19 × | 1.58 × | 1.20 × | 1.27 × |

## 4. Law firm

### Safe premium · Chambers

**Quiet authority.** Use navy and parchment for long practice descriptions. A restrained bronze marker helps readers locate the contact section.

Text on canvas 14.15:1 · Muted on canvas 6.96:1 · Button label on primary 11.13:1 · Border on canvas 3.78:1.

```css
:root[data-palette="chambers"] {
  --primary: #203D5D;
  --secondary: #454C57;
  --accent: #804812;
  --background: #F8F7F1;
  --surface: #FFFFFF;
  --text: #192735;
  --muted-text: #4A5665;
  --border: #757F8C;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.28 × |  |  |  |  |  |  |  |  |  |
| A | 1.51 × | 1.18 × |  |  |  |  |  |  |  |  |
| BG | 10.37 T | 8.07 T | 6.86 T |  |  |  |  |  |  |  |
| SF | 11.13 T | 8.66 T | 7.36 T | 1.07 × |  |  |  |  |  |  |
| T | 1.36 × | 1.75 × | 2.06 × | 14.15 T | 15.18 T |  |  |  |  |  |
| M | 1.49 × | 1.16 × | 1.02 × | 6.96 T | 7.47 T | 2.03 × |  |  |  |  |
| B | 2.74 × | 2.13 × | 1.81 × | 3.78 U | 4.06 U | 3.74 U | 1.84 × |  |  |  |
| OK | 1.48 × | 1.16 × | 1.02 × | 6.99 T | 7.50 T | 2.03 × | 1.00 × | 1.85 × |  |  |
| W | 1.54 × | 1.20 × | 1.02 × | 6.75 T | 7.24 T | 2.10 × | 1.03 × | 1.78 × | 1.04 × |  |
| E | 1.48 × | 1.15 × | 1.02 × | 7.02 T | 7.54 T | 2.01 × | 1.01 × | 1.86 × | 1.01 × | 1.04 × |

### Bold premium · Oxblood

**Formal and distinctive.** Burgundy suits a specialist practice with a short service list. Use the teal accent on editorial details to keep legal cautions separate.

Text on canvas 14.91:1 · Muted on canvas 6.62:1 · Button label on primary 10.77:1 · Border on canvas 3.50:1.

```css
:root[data-palette="oxblood"] {
  --primary: #711F35;
  --secondary: #3D3645;
  --accent: #14615E;
  --background: #F9F4EE;
  --surface: #FFFFFF;
  --text: #271D24;
  --muted-text: #64525B;
  --border: #907E81;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.08 × |  |  |  |  |  |  |  |  |  |
| A | 1.49 × | 1.60 × |  |  |  |  |  |  |  |  |
| BG | 9.85 T | 10.60 T | 6.62 T |  |  |  |  |  |  |  |
| SF | 10.77 T | 11.59 T | 7.24 T | 1.09 × |  |  |  |  |  |  |
| T | 1.51 × | 1.41 × | 2.25 × | 14.91 T | 16.31 T |  |  |  |  |  |
| M | 1.49 × | 1.60 × | 1.00 × | 6.62 T | 7.24 T | 2.25 × |  |  |  |  |
| B | 2.81 × | 3.03 U | 1.89 × | 3.50 U | 3.83 U | 4.26 U | 1.89 × |  |  |  |
| OK | 1.44 × | 1.55 × | 1.04 × | 6.86 T | 7.50 T | 2.18 × | 1.04 × | 1.96 × |  |  |
| W | 1.49 × | 1.60 × | 1.00 × | 6.62 T | 7.24 T | 2.25 × | 1.00 × | 1.89 × | 1.04 × |  |
| E | 1.43 × | 1.54 × | 1.04 × | 6.89 T | 7.54 T | 2.16 × | 1.04 × | 1.97 × | 1.01 × | 1.04 × |

## 5. Real estate

### Safe premium · Open House

**Confident and spacious.** Evergreen and cool stone frame bright interior photography. Reserve rust for a map key or small location detail.

Text on canvas 13.66:1 · Muted on canvas 6.28:1 · Button label on primary 8.53:1 · Border on canvas 3.68:1.

```css
:root[data-palette="open-house"] {
  --primary: #185647;
  --secondary: #384F55;
  --accent: #914023;
  --background: #F5F7F3;
  --surface: #FFFFFF;
  --text: #172C27;
  --muted-text: #496059;
  --border: #71847D;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.02 × |  |  |  |  |  |  |  |  |  |
| A | 1.20 × | 1.22 × |  |  |  |  |  |  |  |  |
| BG | 7.92 T | 8.06 T | 6.58 T |  |  |  |  |  |  |  |
| SF | 8.53 T | 8.69 T | 7.09 T | 1.08 × |  |  |  |  |  |  |
| T | 1.73 × | 1.70 × | 2.08 × | 13.66 T | 14.73 T |  |  |  |  |  |
| M | 1.26 × | 1.28 × | 1.05 × | 6.28 T | 6.77 T | 2.17 × |  |  |  |  |
| B | 2.15 × | 2.19 × | 1.79 × | 3.68 U | 3.96 U | 3.72 U | 1.71 × |  |  |  |
| OK | 1.14 × | 1.16 × | 1.06 × | 6.96 T | 7.50 T | 1.96 × | 1.11 × | 1.89 × |  |  |
| W | 1.18 × | 1.20 × | 1.02 × | 6.72 T | 7.24 T | 2.03 × | 1.07 × | 1.83 × | 1.04 × |  |
| E | 1.13 × | 1.15 × | 1.06 × | 6.99 T | 7.54 T | 1.95 × | 1.11 × | 1.90 × | 1.01 × | 1.04 × |

### Bold premium · Blueprint

**Architectural and crisp.** Blue holds its edge beside monochrome elevations. For new developments, use the ochre accent on the selected floor marker.

Text on canvas 13.93:1 · Muted on canvas 6.26:1 · Button label on primary 7.98:1 · Border on canvas 3.61:1.

```css
:root[data-palette="blueprint"] {
  --primary: #164F9C;
  --secondary: #2E4255;
  --accent: #83500F;
  --background: #F1F5FC;
  --surface: #FFFFFF;
  --text: #13273A;
  --muted-text: #495C74;
  --border: #728199;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.30 × |  |  |  |  |  |  |  |  |  |
| A | 1.18 × | 1.54 × |  |  |  |  |  |  |  |  |
| BG | 7.30 T | 9.48 T | 6.16 T |  |  |  |  |  |  |  |
| SF | 7.98 T | 10.36 T | 6.73 T | 1.09 × |  |  |  |  |  |  |
| T | 1.91 × | 1.47 × | 2.26 × | 13.93 T | 15.23 T |  |  |  |  |  |
| M | 1.16 × | 1.51 × | 1.02 × | 6.26 T | 6.85 T | 2.22 × |  |  |  |  |
| B | 2.02 × | 2.62 × | 1.70 × | 3.61 U | 3.95 U | 3.85 U | 1.73 × |  |  |  |
| OK | 1.06 × | 1.38 × | 1.11 × | 6.86 T | 7.50 T | 2.03 × | 1.09 × | 1.90 × |  |  |
| W | 1.10 × | 1.43 × | 1.08 × | 6.62 T | 7.24 T | 2.10 × | 1.06 × | 1.83 × | 1.04 × |  |
| E | 1.06 × | 1.37 × | 1.12 × | 6.89 T | 7.54 T | 2.02 × | 1.10 × | 1.91 × | 1.01 × | 1.04 × |

## 6. Finance / fintech

### Safe premium · Ledger

**Precise and stable.** Ink blue leaves gains and losses to their own labels. Cool greys help align repeated account and period comparisons.

Text on canvas 14.72:1 · Muted on canvas 6.90:1 · Button label on primary 10.69:1 · Border on canvas 3.63:1.

```css
:root[data-palette="ledger"] {
  --primary: #193E70;
  --secondary: #344D63;
  --accent: #674193;
  --background: #F3F6FA;
  --surface: #FFFFFF;
  --text: #102336;
  --muted-text: #41576D;
  --border: #718296;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.22 × |  |  |  |  |  |  |  |  |  |
| A | 1.40 × | 1.15 × |  |  |  |  |  |  |  |  |
| BG | 9.86 T | 8.11 T | 7.03 T |  |  |  |  |  |  |  |
| SF | 10.69 T | 8.79 T | 7.62 T | 1.08 × |  |  |  |  |  |  |
| T | 1.49 × | 1.81 × | 2.09 × | 14.72 T | 15.96 T |  |  |  |  |  |
| M | 1.43 × | 1.18 × | 1.02 × | 6.90 T | 7.48 T | 2.13 × |  |  |  |  |
| B | 2.72 × | 2.23 × | 1.94 × | 3.63 U | 3.94 U | 4.06 U | 1.90 × |  |  |  |
| OK | 1.43 × | 1.17 × | 1.02 × | 6.92 T | 7.50 T | 2.13 × | 1.00 × | 1.91 × |  |  |
| W | 1.48 × | 1.21 × | 1.05 × | 6.68 T | 7.24 T | 2.20 × | 1.03 × | 1.84 × | 1.04 × |  |
| E | 1.42 × | 1.17 × | 1.01 × | 6.95 T | 7.54 T | 2.12 × | 1.01 × | 1.91 × | 1.01 × | 1.04 × |

### Bold premium · After Hours

**Focused and technical.** A pale cyan action on deep ink suits a low-light reconciliation desk. Keep amber for pending records with text.

Text on canvas 16.41:1 · Muted on canvas 10.60:1 · Button label on primary 9.30:1 · Border on canvas 5.83:1.

```css
:root[data-palette="after-hours"] {
  --primary: #83DCEC;
  --secondary: #C3D0EA;
  --accent: #CBB2FF;
  --background: #101923;
  --surface: #1D2A39;
  --text: #F0F7FF;
  --muted-text: #BBCAD9;
  --border: #8296AD;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.01 × |  |  |  |  |  |  |  |  |  |
| A | 1.18 × | 1.19 × |  |  |  |  |  |  |  |  |
| BG | 11.32 T | 11.42 T | 9.58 T |  |  |  |  |  |  |  |
| SF | 9.30 T | 9.38 T | 7.87 T | 1.22 × |  |  |  |  |  |  |
| T | 1.45 × | 1.44 × | 1.71 × | 16.41 T | 13.49 T |  |  |  |  |  |
| M | 1.07 × | 1.08 × | 1.11 × | 10.60 T | 8.71 T | 1.55 × |  |  |  |  |
| B | 1.94 × | 1.96 × | 1.64 × | 5.83 T | 4.79 T | 2.81 × | 1.82 × |  |  |  |
| OK | 1.00 × | 1.01 × | 1.18 × | 11.31 T | 9.29 T | 1.45 × | 1.07 × | 1.94 × |  |  |
| W | 1.06 × | 1.05 × | 1.26 × | 12.03 T | 9.89 T | 1.36 × | 1.14 × | 2.06 × | 1.06 × |  |
| E | 1.20 × | 1.21 × | 1.01 × | 9.46 T | 7.77 T | 1.73 × | 1.12 × | 1.62 × | 1.20 × | 1.27 × |

## 7. SaaS / tech startup

### Safe premium · Drafting Ink

**Sharp and approachable.** Forest ink and warm paper suit a working tool that also needs an editorial landing page. Rust marks small points of interest, leaving save actions unmistakable.

Text on canvas 14.06:1 · Muted on canvas 6.09:1 · Button label on primary 8.45:1 · Border on canvas 3.72:1.

```css
:root[data-palette="drafting-ink"] {
  --primary: #075843;
  --secondary: #304E4B;
  --accent: #A13C20;
  --background: #F7F7F2;
  --surface: #FFFFFF;
  --text: #152A25;
  --muted-text: #50615D;
  --border: #72837C;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.07 × |  |  |  |  |  |  |  |  |  |
| A | 1.28 × | 1.37 × |  |  |  |  |  |  |  |  |
| BG | 7.86 T | 8.43 T | 6.14 T |  |  |  |  |  |  |  |
| SF | 8.45 T | 9.06 T | 6.60 T | 1.07 × |  |  |  |  |  |  |
| T | 1.79 × | 1.67 × | 2.29 × | 14.06 T | 15.11 T |  |  |  |  |  |
| M | 1.29 × | 1.38 × | 1.01 × | 6.09 T | 6.54 T | 2.31 × |  |  |  |  |
| B | 2.11 × | 2.27 × | 1.65 × | 3.72 U | 4.00 U | 3.78 U | 1.64 × |  |  |  |
| OK | 1.13 × | 1.21 × | 1.14 × | 6.98 T | 7.50 T | 2.02 × | 1.15 × | 1.88 × |  |  |
| W | 1.17 × | 1.25 × | 1.10 × | 6.74 T | 7.24 T | 2.09 × | 1.11 × | 1.81 × | 1.04 × |  |
| E | 1.12 × | 1.20 × | 1.14 × | 7.01 T | 7.54 T | 2.00 × | 1.15 × | 1.89 × | 1.01 × | 1.04 × |

### Bold premium · Signal Blue

**Crisp and energetic.** Use electric blue when a developer tool needs high visibility among code samples. A warm accent can identify the current step.

Text on canvas 15.18:1 · Muted on canvas 6.57:1 · Button label on primary 7.35:1 · Border on canvas 3.74:1.

```css
:root[data-palette="signal-blue"] {
  --primary: #1949CB;
  --secondary: #293C63;
  --accent: #993E12;
  --background: #F3F6FD;
  --surface: #FFFFFF;
  --text: #121F38;
  --muted-text: #4A5970;
  --border: #727F96;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.49 × |  |  |  |  |  |  |  |  |  |
| A | 1.07 × | 1.59 × |  |  |  |  |  |  |  |  |
| BG | 6.80 T | 10.11 T | 6.36 T |  |  |  |  |  |  |  |
| SF | 7.35 T | 10.93 T | 6.88 T | 1.08 × |  |  |  |  |  |  |
| T | 2.23 × | 1.50 × | 2.39 × | 15.18 T | 16.42 T |  |  |  |  |  |
| M | 1.03 × | 1.54 × | 1.03 × | 6.57 T | 7.11 T | 2.31 × |  |  |  |  |
| B | 1.82 × | 2.70 × | 1.70 × | 3.74 U | 4.04 U | 4.06 U | 1.76 × |  |  |  |
| OK | 1.02 × | 1.46 × | 1.09 × | 6.93 T | 7.50 T | 2.19 × | 1.05 × | 1.85 × |  |  |
| W | 1.01 × | 1.51 × | 1.05 × | 6.69 T | 7.24 T | 2.27 × | 1.02 × | 1.79 × | 1.04 × |  |
| E | 1.03 × | 1.45 × | 1.10 × | 6.97 T | 7.54 T | 2.18 × | 1.06 × | 1.86 × | 1.01 × | 1.04 × |

## 8. Fitness / gym

### Safe premium · Trackside

**Direct and energetic.** Deep red-orange against pale stone gives a class timetable a strong entry point. Separate errors with words and an icon.

Text on canvas 13.99:1 · Muted on canvas 6.43:1 · Button label on primary 6.84:1 · Border on canvas 3.50:1.

```css
:root[data-palette="trackside"] {
  --primary: #A03814;
  --secondary: #313D44;
  --accent: #005F67;
  --background: #F8F7F2;
  --surface: #FFFFFF;
  --text: #20282B;
  --muted-text: #505C61;
  --border: #7E8586;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.63 × |  |  |  |  |  |  |  |  |  |
| A | 1.08 × | 1.51 × |  |  |  |  |  |  |  |  |
| BG | 6.38 T | 10.41 T | 6.91 T |  |  |  |  |  |  |  |
| SF | 6.84 T | 11.16 T | 7.41 T | 1.07 × |  |  |  |  |  |  |
| T | 2.19 × | 1.34 × | 2.02 × | 13.99 T | 15.00 T |  |  |  |  |  |
| M | 1.01 × | 1.62 × | 1.07 × | 6.43 T | 6.90 T | 2.17 × |  |  |  |  |
| B | 1.82 × | 2.97 × | 1.97 × | 3.50 U | 3.76 U | 3.99 U | 1.83 × |  |  |  |
| OK | 1.10 × | 1.49 × | 1.01 × | 6.99 T | 7.50 T | 2.00 × | 1.09 × | 1.99 × |  |  |
| W | 1.06 × | 1.54 × | 1.02 × | 6.75 T | 7.24 T | 2.07 × | 1.05 × | 1.93 × | 1.04 × |  |
| E | 1.10 × | 1.48 × | 1.02 × | 7.03 T | 7.54 T | 1.99 × | 1.09 × | 2.00 × | 1.01 × | 1.04 × |

### Bold premium · Split Time

**High energy and contrast.** Lime on charcoal makes the start control visible at a distance for an interval tool. Ice blue can indicate recovery.

Text on canvas 17.17:1 · Muted on canvas 11.21:1 · Button label on primary 12.29:1 · Border on canvas 6.09:1.

```css
:root[data-palette="split-time"] {
  --primary: #CEFA68;
  --secondary: #D1DDCD;
  --accent: #80DBF3;
  --background: #121713;
  --surface: #222A23;
  --text: #F6FAF2;
  --muted-text: #C3CFBD;
  --border: #899A89;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.17 × |  |  |  |  |  |  |  |  |  |
| A | 1.31 × | 1.12 × |  |  |  |  |  |  |  |  |
| BG | 15.12 T | 12.90 T | 11.53 T |  |  |  |  |  |  |  |
| SF | 12.29 T | 10.49 T | 9.37 T | 1.23 × |  |  |  |  |  |  |
| T | 1.14 × | 1.33 × | 1.49 × | 17.17 T | 13.96 T |  |  |  |  |  |
| M | 1.35 × | 1.15 × | 1.03 × | 11.21 T | 9.12 T | 1.53 × |  |  |  |  |
| B | 2.48 × | 2.12 × | 1.89 × | 6.09 T | 4.95 T | 2.82 × | 1.84 × |  |  |  |
| OK | 1.31 × | 1.11 × | 1.00 × | 11.58 T | 9.41 T | 1.48 × | 1.03 × | 1.90 × |  |  |
| W | 1.23 × | 1.05 × | 1.07 × | 12.32 T | 10.02 T | 1.39 × | 1.10 × | 2.02 × | 1.06 × |  |
| E | 1.56 × | 1.33 × | 1.19 × | 9.69 T | 7.88 T | 1.77 × | 1.16 × | 1.59 × | 1.20 × | 1.27 × |

## 9. Luxury / jewellery

### Safe premium · Assay

**Restrained and luminous.** A fine gold action on near-black gives a small collection room. Use negative space around each piece and let the metal carry the shine.

Text on canvas 16.63:1 · Muted on canvas 11.28:1 · Button label on primary 9.49:1 · Border on canvas 5.91:1.

```css
:root[data-palette="assay"] {
  --primary: #EAC987;
  --secondary: #DBCDB8;
  --accent: #EAAE9A;
  --background: #181714;
  --surface: #282622;
  --text: #FBF6EB;
  --muted-text: #D6CCBB;
  --border: #9C9384;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.02 × |  |  |  |  |  |  |  |  |  |
| A | 1.20 × | 1.22 × |  |  |  |  |  |  |  |  |
| BG | 11.27 T | 11.47 T | 9.41 T |  |  |  |  |  |  |  |
| SF | 9.49 T | 9.66 T | 7.92 T | 1.19 × |  |  |  |  |  |  |
| T | 1.48 × | 1.45 × | 1.77 × | 16.63 T | 14.01 T |  |  |  |  |  |
| M | 1.00 × | 1.02 × | 1.20 × | 11.28 T | 9.50 T | 1.47 × |  |  |  |  |
| B | 1.91 × | 1.94 × | 1.59 × | 5.91 T | 4.98 T | 2.82 × | 1.91 × |  |  |  |
| OK | 1.02 × | 1.00 × | 1.22 × | 11.44 T | 9.64 T | 1.45 × | 1.01 × | 1.94 × |  |  |
| W | 1.08 × | 1.06 × | 1.29 × | 12.17 T | 10.26 T | 1.37 × | 1.08 × | 2.06 × | 1.06 × |  |
| E | 1.18 × | 1.20 × | 1.02 × | 9.57 T | 8.06 T | 1.74 × | 1.18 × | 1.62 × | 1.20 × | 1.27 × |

### Bold premium · Midnight Enamel

**Dramatic and rare.** Deep marine sets off warm gold in a single-piece reveal. A pale jade accent can pick out a motif without recolouring the product.

Text on canvas 16.33:1 · Muted on canvas 11.69:1 · Button label on primary 9.96:1 · Border on canvas 6.03:1.

```css
:root[data-palette="midnight-enamel"] {
  --primary: #FFD477;
  --secondary: #CBDEF2;
  --accent: #8AE0C8;
  --background: #0C1A28;
  --surface: #152E41;
  --text: #FCF6E9;
  --muted-text: #C5D5DF;
  --border: #809BAC;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.02 × |  |  |  |  |  |  |  |  |  |
| A | 1.10 × | 1.12 × |  |  |  |  |  |  |  |  |
| BG | 12.51 T | 12.79 T | 11.37 T |  |  |  |  |  |  |  |
| SF | 9.96 T | 10.19 T | 9.06 T | 1.26 × |  |  |  |  |  |  |
| T | 1.31 × | 1.28 × | 1.44 × | 16.33 T | 13.01 T |  |  |  |  |  |
| M | 1.07 × | 1.09 × | 1.03 × | 11.69 T | 9.31 T | 1.40 × |  |  |  |  |
| B | 2.07 × | 2.12 × | 1.89 × | 6.03 T | 4.80 T | 2.71 × | 1.94 × |  |  |  |
| OK | 1.11 × | 1.14 × | 1.01 × | 11.22 T | 8.94 T | 1.45 × | 1.04 × | 1.86 × |  |  |
| W | 1.05 × | 1.07 × | 1.05 × | 11.94 T | 9.51 T | 1.37 × | 1.02 × | 1.98 × | 1.06 × |  |
| E | 1.33 × | 1.36 × | 1.21 × | 9.39 T | 7.48 T | 1.74 × | 1.24 × | 1.56 × | 1.20 × | 1.27 × |

## 10. Kids / education

### Safe premium · Storybook

**Friendly and orderly.** Use blue for the same learning action on every page. Cream paper and a burnt orange detail leave space for illustrations.

Text on canvas 13.06:1 · Muted on canvas 6.15:1 · Button label on primary 7.55:1 · Border on canvas 3.66:1.

```css
:root[data-palette="storybook"] {
  --primary: #2450A7;
  --secondary: #3F4D70;
  --accent: #A44012;
  --background: #FFF9EA;
  --surface: #FFFFFF;
  --text: #202D48;
  --muted-text: #515F76;
  --border: #7A8296;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.11 × |  |  |  |  |  |  |  |  |  |
| A | 1.19 × | 1.32 × |  |  |  |  |  |  |  |  |
| BG | 7.19 T | 7.97 T | 6.02 T |  |  |  |  |  |  |  |
| SF | 7.55 T | 8.38 T | 6.32 T | 1.05 × |  |  |  |  |  |  |
| T | 1.82 × | 1.64 × | 2.17 × | 13.06 T | 13.72 T |  |  |  |  |  |
| M | 1.17 × | 1.30 × | 1.02 × | 6.15 T | 6.46 T | 2.12 × |  |  |  |  |
| B | 1.96 × | 2.18 × | 1.64 × | 3.66 U | 3.85 U | 3.57 U | 1.68 × |  |  |  |
| OK | 1.01 × | 1.12 × | 1.19 × | 7.14 T | 7.50 T | 1.83 × | 1.16 × | 1.95 × |  |  |
| W | 1.04 × | 1.16 × | 1.15 × | 6.89 T | 7.24 T | 1.89 × | 1.12 × | 1.88 × | 1.04 × |  |
| E | 1.00 × | 1.11 × | 1.19 × | 7.17 T | 7.54 T | 1.82 × | 1.17 × | 1.96 × | 1.01 × | 1.04 × |

### Bold premium · Rainforest

**Playful and focused.** A green action and berry accent suit hands-on lessons with large diagrams. Pair every cue with a verb or shape for early readers.

Text on canvas 12.39:1 · Muted on canvas 6.58:1 · Button label on primary 7.14:1 · Border on canvas 3.75:1.

```css
:root[data-palette="rainforest"] {
  --primary: #006451;
  --secondary: #343D66;
  --accent: #9E245E;
  --background: #EFF9F3;
  --surface: #FFFFFF;
  --text: #12352E;
  --muted-text: #425E56;
  --border: #6B8479;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.47 × |  |  |  |  |  |  |  |  |  |
| A | 1.03 × | 1.43 × |  |  |  |  |  |  |  |  |
| BG | 6.63 T | 9.73 T | 6.80 T |  |  |  |  |  |  |  |
| SF | 7.14 T | 10.47 T | 7.32 T | 1.08 × |  |  |  |  |  |  |
| T | 1.87 × | 1.27 × | 1.82 × | 12.39 T | 13.34 T |  |  |  |  |  |
| M | 1.01 × | 1.48 × | 1.03 × | 6.58 T | 7.08 T | 1.88 × |  |  |  |  |
| B | 1.77 × | 2.59 × | 1.81 × | 3.75 U | 4.04 U | 3.30 U | 1.75 × |  |  |  |
| OK | 1.05 × | 1.40 × | 1.02 × | 6.97 T | 7.50 T | 1.78 × | 1.06 × | 1.86 × |  |  |
| W | 1.01 × | 1.45 × | 1.01 × | 6.73 T | 7.24 T | 1.84 × | 1.02 × | 1.79 × | 1.04 × |  |
| E | 1.06 × | 1.39 × | 1.03 × | 7.00 T | 7.54 T | 1.77 × | 1.06 × | 1.87 × | 1.01 × | 1.04 × |

## 11. Home services / trades

### Safe premium · Work Order

**Sturdy and clear.** Strong blue keeps a quote request visible against pale concrete. A copper detail relates to tools without using hazard yellow for decoration.

Text on canvas 13.96:1 · Muted on canvas 6.54:1 · Button label on primary 8.73:1 · Border on canvas 3.55:1.

```css
:root[data-palette="work-order"] {
  --primary: #154C85;
  --secondary: #344858;
  --accent: #9C3F0A;
  --background: #F4F6F7;
  --surface: #FFFFFF;
  --text: #172833;
  --muted-text: #475B67;
  --border: #748491;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.09 × |  |  |  |  |  |  |  |  |  |
| A | 1.30 × | 1.41 × |  |  |  |  |  |  |  |  |
| BG | 8.06 T | 8.75 T | 6.19 T |  |  |  |  |  |  |  |
| SF | 8.73 T | 9.49 T | 6.71 T | 1.08 × |  |  |  |  |  |  |
| T | 1.73 × | 1.60 × | 2.25 × | 13.96 T | 15.13 T |  |  |  |  |  |
| M | 1.23 × | 1.34 × | 1.06 × | 6.54 T | 7.09 T | 2.13 × |  |  |  |  |
| B | 2.27 × | 2.46 × | 1.74 × | 3.55 U | 3.85 U | 3.93 U | 1.84 × |  |  |  |
| OK | 1.16 × | 1.27 × | 1.12 × | 6.92 T | 7.50 T | 2.02 × | 1.06 × | 1.95 × |  |  |
| W | 1.21 × | 1.31 × | 1.08 × | 6.68 T | 7.24 T | 2.09 × | 1.02 × | 1.88 × | 1.04 × |  |
| E | 1.16 × | 1.26 × | 1.12 × | 6.95 T | 7.54 T | 2.01 × | 1.06 × | 1.96 × | 1.01 × | 1.04 × |

### Bold premium · Beacon

**High visibility.** For a mobile dispatch page, a bright yellow action on graphite reads quickly. Keep the cyan detail secondary and write urgency in words.

Text on canvas 16.21:1 · Muted on canvas 11.13:1 · Button label on primary 9.89:1 · Border on canvas 6.01:1.

```css
:root[data-palette="beacon"] {
  --primary: #FFDA5D;
  --secondary: #DCE5ED;
  --accent: #7BD6F5;
  --background: #171D21;
  --surface: #263037;
  --text: #F6FAFD;
  --muted-text: #C5D3DD;
  --border: #8A9CAA;
  --success: #83E2A7;
  --warning: #FFCD79;
  --error: #FFA5AA;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.07 × |  |  |  |  |  |  |  |  |  |
| A | 1.21 × | 1.29 × |  |  |  |  |  |  |  |  |
| BG | 12.51 T | 13.35 T | 10.35 T |  |  |  |  |  |  |  |
| SF | 9.89 T | 10.56 T | 8.19 T | 1.26 × |  |  |  |  |  |  |
| T | 1.30 × | 1.21 × | 1.57 × | 16.21 T | 12.82 T |  |  |  |  |  |
| M | 1.12 × | 1.20 × | 1.07 × | 11.13 T | 8.80 T | 1.46 × |  |  |  |  |
| B | 2.08 × | 2.22 × | 1.72 × | 6.01 T | 4.75 T | 2.70 × | 1.85 × |  |  |  |
| OK | 1.15 × | 1.23 × | 1.05 × | 10.86 T | 8.59 T | 1.49 × | 1.02 × | 1.81 × |  |  |
| W | 1.08 × | 1.16 × | 1.12 × | 11.56 T | 9.14 T | 1.40 × | 1.04 × | 1.92 × | 1.06 × |  |
| E | 1.38 × | 1.47 × | 1.14 × | 9.09 T | 7.19 T | 1.78 × | 1.22 × | 1.51 × | 1.20 × | 1.27 × |

## 12. Fashion / boutique

### Safe premium · Selvedge

**Minimal and editorial.** Soft black and ivory let cloth and silhouette set the mood. Restrict oxblood to the current collection marker.

Text on canvas 15.50:1 · Muted on canvas 6.31:1 · Button label on primary 15.06:1 · Border on canvas 3.58:1.

```css
:root[data-palette="selvedge"] {
  --primary: #292622;
  --secondary: #504B46;
  --accent: #833345;
  --background: #F9F7F2;
  --surface: #FFFFFF;
  --text: #211E1A;
  --muted-text: #625A53;
  --border: #898179;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.75 × |  |  |  |  |  |  |  |  |  |
| A | 1.81 × | 1.04 × |  |  |  |  |  |  |  |  |
| BG | 14.06 T | 8.05 T | 7.77 T |  |  |  |  |  |  |  |
| SF | 15.06 T | 8.62 T | 8.32 T | 1.07 × |  |  |  |  |  |  |
| T | 1.10 × | 1.93 × | 2.00 × | 15.50 T | 16.60 T |  |  |  |  |  |
| M | 2.23 × | 1.28 × | 1.23 × | 6.31 T | 6.76 T | 2.46 × |  |  |  |  |
| B | 3.93 U | 2.25 × | 2.17 × | 3.58 U | 3.83 U | 4.33 U | 1.76 × |  |  |  |
| OK | 2.01 × | 1.15 × | 1.11 × | 7.00 T | 7.50 T | 2.21 × | 1.11 × | 1.96 × |  |  |
| W | 2.08 × | 1.19 × | 1.15 × | 6.76 T | 7.24 T | 2.29 × | 1.07 × | 1.89 × | 1.04 × |  |
| E | 2.00 × | 1.14 × | 1.10 × | 7.04 T | 7.54 T | 2.20 × | 1.11 × | 1.97 × | 1.01 × | 1.04 × |

### Bold premium · Atelier Red

**Graphic and spare.** Choose one lacquer-red action beside monochrome lookbook frames. Cool ink text keeps size and fit information neutral.

Text on canvas 15.14:1 · Muted on canvas 6.60:1 · Button label on primary 7.87:1 · Border on canvas 3.61:1.

```css
:root[data-palette="atelier-red"] {
  --primary: #A2142A;
  --secondary: #2C3547;
  --accent: #244E93;
  --background: #F8F6F6;
  --surface: #FFFFFF;
  --text: #221F23;
  --muted-text: #5D565D;
  --border: #867F88;
  --success: #14613A;
  --warning: #804A05;
  --error: #A31D36;
}
```

| Pair | P | S | A | BG | SF | T | M | B | OK | W |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| S | 1.56 × |  |  |  |  |  |  |  |  |  |
| A | 1.03 × | 1.51 × |  |  |  |  |  |  |  |  |
| BG | 7.31 T | 11.42 T | 7.54 T |  |  |  |  |  |  |  |
| SF | 7.87 T | 12.30 T | 8.12 T | 1.08 × |  |  |  |  |  |  |
| T | 2.07 × | 1.33 × | 2.01 × | 15.14 T | 16.30 T |  |  |  |  |  |
| M | 1.11 × | 1.73 × | 1.14 × | 6.60 T | 7.11 T | 2.29 × |  |  |  |  |
| B | 2.02 × | 3.17 U | 2.09 × | 3.61 U | 3.89 U | 4.20 U | 1.83 × |  |  |  |
| OK | 1.05 × | 1.64 × | 1.08 × | 6.96 T | 7.50 T | 2.17 × | 1.05 × | 1.93 × |  |  |
| W | 1.09 × | 1.70 × | 1.12 × | 6.73 T | 7.24 T | 2.25 × | 1.02 × | 1.86 × | 1.04 × |  |
| E | 1.04 × | 1.63 × | 1.08 × | 7.00 T | 7.54 T | 2.16 × | 1.06 × | 1.94 × | 1.01 × | 1.04 × |
