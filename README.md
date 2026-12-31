# Master-Ui-Ux-Design-Skill

**Premium UI/UX design for AI agents. No AI slop. Ever.**

Give Claude Code, Codex or Cursor a real brief. Get niche-specific colour choices, working interface code and a record of what the agent actually tested.

[Try the gallery](#component-gallery) · [Install](#60-second-quickstart) · [Browse 24 palettes](docs/colour-palettes.md) · [Copy a prompt](examples/prompts.md)

## The problem: AI slop

A clinic and a developer tool get the same purple gradient.  
Every sentence sits inside a rounded card with a shadow.  
The headline promises everything and explains nothing.  
A made-up customer quote does the work of a product demo.  
The form looks finished until somebody tries to submit it with a keyboard.

## What premium means here

| Principle | What changes on screen |
| --- | --- |
| Research the task first | A first-time patient sees what happens after a request. A returning operator sees the queue. |
| Give colour a job | One action colour, one accent and quiet surfaces. Show ratios before asking the user to choose. |
| Build a hierarchy | One type pairing, a 1.25 scale, a shared grid and eight spacing steps from 4 to 64px. |
| Make the difficult states work | Keep form entries after a mistake. Distinguish an empty list from a failed request. |
| Spend attention carefully | Use real evidence, a deliberate image crop and one clear next action. |
| Verify the result | Test 360, 768, 1024 and 1440px, keyboard paths, contrast, 44px targets and reduced motion. Report gaps. |

Read the [design research](docs/design-research.md), [typography guide](docs/typography.md) and [anti-slop checklist](docs/anti-slop.md).

## The palette engine

Twelve niches, two directions each. Every palette includes 11 CSS roles and all 55 pair ratios. GitHub may show colour previews beside inline hex codes. The offline gallery renders the actual swatches.

| Niche and direction | Primary | Secondary | Accent | Canvas | Text | Text / canvas |
| --- | --- | --- | --- | --- | --- | ---: |
| Dental · Quiet Harbour | `#075C59` | `#355365` | `#913E28` | `#F2F8F7` | `#152F33` | 13.15:1 |
| SaaS · Drafting Ink | `#075843` | `#304E4B` | `#A13C20` | `#F7F7F2` | `#152A25` | 14.06:1 |
| Jewellery · Assay | `#EAC987` | `#DBCDB8` | `#EAAE9A` | `#181714` | `#FBF6EB` | 16.63:1 |

The [palette guide](docs/colour-palettes.md) distinguishes normal text, large text or UI only, and failed combinations. It also explains when a bold alternative is worth choosing. Run `python3 scripts/check_palettes.py` to verify the published ratios and the gallery.

## Five skills

| Skill | Job | Say this |
| --- | --- | --- |
| [ui-ux-designer](skills/ui-ux-designer/SKILL.md) | Design a website or app flow end to end | “Design the first visit and booking flow for our dental clinic.” |
| [landing-page](skills/landing-page/SKILL.md) | Turn one offer into a decision | “Help independent printmakers compare our two plans and start a trial.” |
| [dashboard-ui](skills/dashboard-ui/SKILL.md) | Make data easy to inspect and act on | “Build a workshop queue with filters, sorting and a retry path.” |
| [design-audit](skills/design-audit/SKILL.md) | Score a screen and prioritise repairs | “Audit this checkout. Show the highest-impact fix in code.” |
| [brand-identity](skills/brand-identity/SKILL.md) | Set original mark direction, voice, type and colour | “Define a restrained identity for our jewellery collection.” |

## 60-second quickstart

1. Download and extract the repository, or clone it. Keep the folder in a stable location.
2. Open its root in your agent. Paste the request below. This works without a global install.
3. Answer the brief, choose a palette and ask for the working files and QA record.

> Read AGENTS.md. Use the landing-page skill to design a print workshop page for first-time printmakers. The goal is a workshop request. We have no brand assets yet. Show two measured palettes and wait for my choice. Label the demo content.

### Install for use across projects

Run the shell block from the repository root in Bash or Zsh. Set `dest` to one directory below. Linking the real folders keeps the shared docs, tokens and examples available. Leave the checkout in place.

| Agent | Set the destination |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `dest="$HOME/.claude/skills"` |
| [Codex](https://developers.openai.com/codex/skills/) | `dest="$HOME/.agents/skills"` for current personal discovery |
| Codex setups that scan the legacy location | `dest="$HOME/.codex/skills"` |
| [Cursor](https://cursor.com/docs/context/skills) | `dest="$HOME/.cursor/skills"` |

```bash
dest="$HOME/.claude/skills"  # Choose one destination from the table
names=(ui-ux-designer landing-page dashboard-ui design-audit brand-identity)
mkdir -p "$dest"
for name in "${names[@]}"; do
  if [ -f "$PWD/skills/$name/SKILL.md" ] && [ ! -e "$dest/$name" ] && [ ! -L "$dest/$name" ]; then
    ln -s "$PWD/skills/$name" "$dest/$name"
  else
    printf 'Skipped %s. Check the source and destination.\n' "$name"
  fi
done
```

**Single-skill install** — replace the `names` line with `names=(landing-page)`. Install once per agent discovery path to avoid duplicate names. Start a fresh session and ask it to read the selected skill and name both dental palettes. Expect Quiet Harbour and Cobalt Linen.

**Windows PowerShell** — run from the extracted root. This example links one skill into Codex. Change the destination or name as needed.

```powershell
$dest = Join-Path $HOME ".agents/skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$source = (Resolve-Path "./skills/landing-page").Path
New-Item -ItemType Junction -Path (Join-Path $dest "landing-page") -Target $source
```

**Cursor or another agent without skill discovery** — open the full folder in the workspace and reference [AGENTS.md](AGENTS.md) and the desired `SKILL.md` in chat. If the client limits access to the project, keep the full pack inside that project. A single copied instruction file loses its references.

## How a design session flows

1. **Research and options.** The agent checks the brief and relevant references. It explains two directions, or three when brand constraints warrant one.
2. **Choice.** You choose. The agent records the palette, measured contrast, type pairing and reason.
3. **Build.** It plans the 360px task first, writes the copy and ships working code for the relevant states.
4. **QA.** It runs the [checklist](docs/qa-checklist.md), fixes regressions and identifies anything it could not verify.

Follow a [clinic homepage](examples/clinic-homepage.md) or a [SaaS landing page](examples/saas-landing.md) from brief to implementation.

## Component gallery

Open [components/index.html](components/index.html) from the extracted folder in a modern browser. GitHub's file viewer shows the source. No server, package install, network or build step is needed. Pick a palette, copy its CSS and follow a tile.

[Buttons](components/buttons.html) · [Forms](components/forms.html) · [Cards](components/cards.html) · [Pricing](components/pricing.html) · [Hero](components/hero.html) · [Dashboard](components/dashboard.html) · [Shared tokens](components/tokens.css)

These are local HTML/CSS examples with small inline scripts for interaction. The forms, queue and plan review use labelled example content. They send no data and take no payments.

## FAQ

**Can I keep my existing brand colour?**  
Yes. Supply the value and its intended use. If it fails as a text or button colour, the agent should propose a measured companion and show where the original can stay.

**What if my niche is missing?**  
Ask for research on your audience, then compare two adjacent directions against your actual materials. Require fresh ratios for any new values.

**Can I use this in a React or mobile project?**  
Yes. Keep the semantic roles, behaviour, design decisions and QA tests. Translate the examples into the host project's native components.

**Does a passing palette prove WCAG compliance?**  
No. The calculator checks colour pairs. Actual states, semantics, zoom, keyboard use and assistive technology still need verification.

**Can the agent audit a screenshot?**  
Yes, with a limited score. It must identify unobservable behaviour such as focus order and avoid awarding points for untested checks.

## Roadmap

- Add right-to-left layouts and multilingual stress cases.
- Add accessible date selection and a multi-step booking example.
- Add automated browser regression checks for every study.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the evidence expected with a change and [CHANGELOG.md](CHANGELOG.md) for release history.

If this pack helped you catch a real interface problem, star the repository so other builders can find it.

[MIT](LICENSE) · Copyright (c) 2026 Sam Gouri
