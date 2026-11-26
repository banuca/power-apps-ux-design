# Power Apps UX design

An agent skill for designing **Power Apps canvas apps that look stunning and feel effortless to use**, on a phone and on a laptop.

Instead of a fresh, random look for every app, it gives your agent one refined house style, strict alignment rules, and a real-size mock-up step, so every app is consistent and nothing gets built until you've seen and approved it.

![Mock-up kit: a travel-request approval app at laptop and phone size](docs/preview.png)

## What it does

- **Designs, redesigns and reviews** canvas app screens, journeys and themes.
- **One house style:** colour roles, five contrast-tested accents (one per app), type ramp, 4-pt spacing, sizes, radius and elevation, shipped as a paste-in theme YAML and an `App.Formulas` token block.
- **Harmonious alignment:** keylines, vertical rhythm, proportion and the Power Apps padding quirks that quietly break alignment, plus a harmony audit.
- **Phone and laptop, every screen:** what each part of a screen becomes at compact and wide widths, and a screen structure where content scrolls and actions stay in reach.
- **Mock-up before build:** an HTML kit whose sizes match Power Apps 1:1, with overlays that show the control behind each element and an 8 px grid with keylines.
- **Checks, not opinions:** a WCAG contrast checker for colours and accents, and an audit script that flags any spacing, type or line height off the scale.
- **Build spec:** control tree in build order, every value as a token, states, accessible labels and an explicit "unproven" list.

## Install

**Claude Code**

```bash
git clone https://github.com/banuca/power-apps-ux-design ~/.claude/skills/power-apps-ux-design
```

**claude.ai / Claude desktop**: download this repository as a .zip and upload it as a custom skill (Settings, Capabilities).

**Other agents**: `agents/openai.yaml` is included for tools that read the OpenAI skill format.

## Use

```
/power-apps-ux-design design a canvas app for booking meeting rooms
/power-apps-ux-design review this screen   (attach a screenshot)
/power-apps-ux-design redesign our expense claim form for phones
```

The skill works in this order: understand the job, design the flow, pick the accent and a signature element, show the mock-up at laptop and phone size, wait for approval, write the build spec, then verify against the real app.

## What's inside

| Path | Purpose |
|---|---|
| `SKILL.md` | Workflow, modes, non-negotiables, wording rules |
| `references/house-style.md` | Tokens, accents, type, spacing, signature elements, component-to-control map, theme YAML, `App.Formulas` |
| `references/composition.md` | Alignment and harmony rules, Power Apps alignment traps, harmony audit |
| `references/responsive.md` | App settings, screen structure, what changes at each width |
| `assets/mockup-kit.html` | Mock-up kit with accent switcher, controls overlay and grid overlay |
| `scripts/contrast.py` | `python scripts/contrast.py --house` or `--accent "#hex"`: exits 1 if any pair fails |
| `scripts/mockup-audit.js` | Paste into the browser console on a mock-up: off-scale values and keylines per frame |

## Works well with (optional)

- Microsoft's [power-platform-skills](https://github.com/microsoft/power-platform-skills) canvas-apps plugin, which can build the app from this skill's spec. The skill tells it to keep the house style.
- Any plain-language or UX-writing skill for UI copy. Built-in wording rules apply when none is installed.

## Honest limits

A mock-up proves the design, not the build. These are marked as unproven until confirmed on a real app:
- whether modern controls render `Size` exactly as CSS pixels (Microsoft's docs disagree);
- whether a pasted theme puts the exact accent on Primary buttons;
- a few control details (badge colour property, per-side container borders, text-as-chip focus ring).

## Licence

MIT
