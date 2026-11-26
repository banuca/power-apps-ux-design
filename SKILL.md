---
name: power-apps-ux-design
description: Design, redesign and review Power Apps canvas apps so they are visually stunning and a joy to use. Applies one house style (tokens, theme YAML, App.Formulas), a per-app accent and signature element, harmonious alignment, and layouts that work equally on phone and laptop, with a real-size HTML mock-up before anything is built. Use for any canvas app screen, journey, theme, layout, mock-up, visual polish, alignment or usability question, and before handing a build to the canvas-apps plugin. Not for model-driven forms or Power Pages.
---

# Power Apps UX design

Make canvas apps people enjoy opening: beautiful through consistency and proportion, effortless because the main task takes the fewest possible steps on any device.

## Works with (both optional)
- **humanized-software** skill, if installed: its principles, wording rules (`references/writing.md`) and review heuristics. Load it for UI copy and when two good options pull apart. Without it, apply the wording rules below.
- **canvas-apps plugin** from Microsoft's [power-platform-skills](https://github.com/microsoft/power-platform-skills), if installed (`/canvas-app`): does the building from this skill's approved spec. Its `DesignGuide.md` asks for a bold new look per app ("No design should be the same"); the house style overrides that. Say so in every brief: *"Use the house style in this spec exactly; do not choose a new aesthetic direction."* Its `LayoutGuide.md` owns layout mechanics; don't restate them. Without the plugin, the build spec is for a maker to follow in Power Apps Studio.

### Wording rules (when humanized-software isn't installed)
- Sentence case everywhere. Buttons start with a verb and say what happens ("Approve", "Save changes"), never "OK" or "Submit".
- Say it the way a helpful colleague would: plain words, no jargon, no "please", no exclamation marks.
- Errors say what happened and what to do next, next to the field concerned ("Return date is before departure. Pick 12 Jan or later.").
- Empty states invite the next action rather than apologise ("Nothing waiting for you. New requests appear here as soon as they're submitted.").
- Status is a word people use ("Due in 2 days"), not a code.

## References (load only what the step needs)
| File | When |
|---|---|
| `references/house-style.md` | Any visual decision: tokens, accents, type, spacing, signature elements, component-to-control map, theme YAML, App.Formulas |
| `references/composition.md` | Laying out any screen, and the harmony audit before showing a mock-up or accepting a build |
| `references/responsive.md` | Every screen (all apps are phone + laptop): app settings, what each element becomes at compact and wide |
| `assets/mockup-kit.html` | Building a mock-up. CSS tokens equal the Power Apps tokens 1:1; toggles show the controls behind each element and an 8 px grid with keylines |
| `scripts/contrast.py` | Any new colour pair or accent: `python -I scripts/contrast.py --accent "#hex"` or `--house` |
| `scripts/mockup-audit.js` | Every mock-up before showing it: reports spacing, type and line heights off the house scale, and the text keylines per frame |

## Modes
- **design**: a new app or screen.
- **redesign**: an existing screen or app. Keep its data bindings, permissions and logic unless asked to change them.
- **review**: critique a screenshot or app. Output ranked findings, then a mock-up of the fixed screen.

Infer the mode from the request.

## Workflow

### 1. Understand the job
- Answer three questions: what job the person is trying to get done and in what circumstance; the one thing they need on this screen; what a thoughtful, competent colleague would do for them here.
- Start from raw material, not descriptions: the existing app (`sync_canvas` or the `.pa.yaml`), a sample of real rows (longest names, biggest numbers, record counts), the workaround people use today, brand constraints.
- Separate evidence from assumptions and label assumptions. Ask only questions whose answer changes the design, with your recommendation.

### 2. Flow before pixels
- Write the top task as the fewest steps that complete it. Remove every step that the app could do itself (defaults, remembered choices, prefilled values).
- Draw the screen map as a simple diagram, not paragraphs.
- List the states for each screen: loading, empty, no matches, error, no permission, success.

### 3. Pick the accent and the signature element
One accent from the house set and one signature element from `house-style.md`, each with a one-line reason tied to the app's job. A new accent must pass `contrast.py --accent`.

### 4. Compose
Apply `house-style.md`, `composition.md` and `responsive.md`. Each screen has one focal point and one primary action, with a visible path from title to that action.

### 5. Mock-up, then wait
- Build from a copy of `assets/mockup-kit.html`. Use its components; when one is missing, build it in the copy from the same tokens (no off-scale values) and list it in your notes as a candidate for the kit.
- Mock every screen in the top task at wide 1366 x 768 and compact 390 x 844. A list/detail screen needs two compact frames (list, then detail). Add the most important non-default state (usually empty, no matches or error).
- Use real wording and realistic data, including the longest values.
- Before showing: run `scripts/mockup-audit.js` on the mock-up in the browser pane, then the rest of the harmony audit (`composition.md`), and `contrast.py` on any new colour pair. Fix everything they find first.
- Show it as a picture: an inline visual if the session supports one, otherwise write the HTML to the project folder and open it in the browser pane.
- Iterate until the user says build it. **Nothing is built from a description.**

### 6. Build spec
After approval, and only for screens that have an approved mock-up, write one spec (markdown file). If a canvas coauthoring session is connected, run `describe_control` for every control type the spec uses first, and use the property and enum names it returns; otherwise list every property name under "Unproven". The spec contains:
1. App settings (`responsive.md`).
2. Theme YAML and the `App.Formulas` token block with this app's accent (`house-style.md`).
3. For each screen: the control tree in build order, every colour/size/space as a token name (never a literal), the compact and wide behaviour of each region, the states, the `AccessibleLabel` for each interactive control, focus order, and the alignment fixes from `composition.md` "Power Apps alignment traps".
4. An "Unproven" list: anything checked only in the mock-up, plus the open items at the end of `house-style.md`.

If the canvas-apps plugin is installed, hand it to `/canvas-app` with the override sentence from "Works with"; otherwise give the spec to the maker.

### 7. Verify against the real app
- `compile_canvas` clean; Accessibility checker and App Checker with no errors (`get_accessibility_errors`, `get_appchecker_errors`).
- Screenshots of the running app at 390 and 1366, side by side with the mock-up. Any visible difference is either fixed or written down.
- Harmony audit on the screenshots.
- Walk the top task on a phone and a laptop.
- Report plainly what was verified and what was not, and where you looked.

## Review mode
For each finding give: what is wrong, the visible evidence, the rule it breaks (house style, composition, responsive, wording, or a humanized-software law if that skill is installed), and the fix in tokens and controls. Rank by impact on the main task, then on visual harmony. Then mock up the fixed screen.

## Non-negotiables
- One primary action per screen, with a verb label ("Approve", not "OK").
- Tokens only: no literal hex, font size or spacing in a control.
- Modern controls. Classic only where no modern equivalent exists (Gallery is fine with an AutoLayout row shell).
- Every screen works from 320 wide to 1920 wide and uses the screen structure in `responsive.md`: content scrolls, app bar and action bar stay fixed.
- Targets at least 44 px; primary action 48 px on compact, in the thumb zone.
- Status always in words, never colour alone.
- Wherever a fill is set, the text colour on it is set too.
- Input labels are always visible, never placeholder-only.
- One large accent area in view (the signature element); one signature element per app.
- Every spacing and size is on the house scale, in the mock-up as well as the build.
- UI copy follows the wording rules above (or humanized-software's, if installed): sentence case, verb-first buttons, errors say what happened and what to do.

## Honesty
A mock-up proves the design, not the build. Say "unproven" for anything not seen working in the real app, and keep the unproven list in the spec until each item is checked.
