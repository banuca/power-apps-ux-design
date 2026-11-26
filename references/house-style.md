# House style

One design system for every canvas app. Each app changes only its accent and picks one signature element. Everything else stays the same, so people who know one app already know the next.

The character: calm, confident, quietly premium. A cool grey canvas, white surfaces, strong type hierarchy, generous spacing, and colour used for exactly two jobs: the primary action and meaning (status). Beauty comes from consistency and proportion, not decoration.

## Contents
- Colour tokens and the accent set
- Type ramp
- Spacing, radius, borders, elevation
- Motion
- Signature elements
- Components and the controls that build them
- Theme YAML (paste into Power Apps)
- App.Formulas token block
- Unproven points to confirm on first build

## Colour tokens

All pairs below were contrast-checked with `scripts/contrast.py` (WCAG 2.2: text 4.5:1, large text and UI parts 3:1). Re-run the script for any pair you add.

### Neutrals (identical in every app)

| Token | Hex | Use | Contrast |
|---|---|---|---|
| `clrCanvas` | `#F4F5F7` | Screen background behind surfaces | - |
| `clrSurface` | `#FFFFFF` | Cards, panels, list containers, app bar | - |
| `clrBorder` | `#D9DDE2` | Card and list-container borders | decorative |
| `clrDivider` | `#EBEDF0` | Row dividers inside a list | decorative |
| `clrInputBorder` | `#8C949E` | Input outlines (must be visible) | 3.07:1 on white |
| `clrText` | `#1B1F24` | Body text, headings, values | 16.6:1 |
| `clrTextSecondary` | `#5B6470` | Labels, metadata, supporting text | 6.0:1 white, 5.5:1 canvas |
| `clrTextTertiary` | `#6B7480` | Timestamps, hints. Never for anything needed to act | 4.7:1 white |

### Accent set (one per app)

| Accent | `clrAccent` | `clrAccentPressed` | `clrAccentTint` | Feel | White on accent | Accent on tint |
|---|---|---|---|---|---|---|
| Teal | `#0B6E79` | `#095861` | `#E7F0F2` | Calm, operational, default | 5.96 | 5.15 |
| Indigo | `#4338CA` | `#362DA2` | `#ECEBFA` | Thoughtful, strategy, knowledge | 7.90 | 6.71 |
| Berry | `#A21C5B` | `#821649` | `#F6E8EF` | Warm, people, events, comms | 7.36 | 6.21 |
| Plum | `#7A2E8E` | `#622572` | `#F2EAF4` | Considered, creative, learning, wellbeing | 8.05 | 6.84 |
| Ink | `#2E3A4B` | `#252E3C` | `#EAEBED` | Serious, executive, governance, legal | 11.52 | 9.66 |

Figures are from `scripts/contrast.py --house`. `clrOnAccent` is always `#FFFFFF`. Pressed = accent mixed 20% with black; tint = accent mixed 90% with white.

Choose the accent by the app's feel, and avoid giving two apps used by the same people the same accent.

Hue distance from the nearest status colour (status hues: green 140, amber 39, red 4, blue 214): Teal 28, Indigo 31, Berry 32, Plum 74 degrees. Ink shares Info's hue but at a third of its saturation, so it reads as near-neutral, not blue. Never add an accent within 25 degrees of a status hue unless it is that desaturated: a selected chip would look like a status badge (the retired Forest, Cobalt and Copper were 5-9 degrees away). Ink's tint is close to the canvas, so with Ink the selection bar and accent border carry the selected state.

### Status (identical in every app)

| Meaning | Text `clr…` | Tint `clr…Tint` | Contrast | Badge intent |
|---|---|---|---|---|
| Success | `#1F7A3D` | `#E8F5EC` | 4.78 | Positive |
| Warning | `#8A5A00` | `#FFF4DC` | 5.43 | Caution / Attention |
| Danger | `#B42318` | `#FDECEA` | 5.75 | Critical / Urgent |
| Info | `#1E5AA8` | `#E8F0FB` | 5.93 | Informative |

Status is always words plus colour ("Due in 2 days"), never colour alone.

### Colour rules
- One large accent area in view: the signature element. Small accents are fine alongside it: the app mark, the primary button, a selection bar, a progress fill.
- Selected states: list rows use the accent tint plus a 4 px accent bar on the leading edge; chips and grid cells (days, tiles) use the accent tint plus a 1 px accent border and accent text; tabs use `ModernTabList`'s own selected indicator.
- Never put body text on the accent except inside the signature element, and then only white.
- No literal hex in control properties. Every colour reads a token.

## Type ramp

Modern controls take `Size` in pixels (Microsoft's upgrade guide states Fluent v8 to modern converts points to pixels). Font comes from the theme; don't set `Font` per control.

| Token | Size | Weight | Use |
|---|---|---|---|
| `typeDisplay` | 28 (24 on compact) | Semibold | Signature element title, hero numbers |
| `typeTitle` | 20 | Semibold | Screen title (one per screen) |
| `typeSubtitle` | 16 | Semibold | Section headings, card titles |
| `typeBody` | 14 | Normal | Body, values, inputs, buttons |
| `typeBodyStrong` | 14 | Semibold | Row primary line, key values |
| `typeCaption` | 12 | Normal | Labels above values, metadata, badges |

Rules: at most three sizes visible in one region. Hierarchy comes from size + weight + colour (`clrText` vs `clrTextSecondary`), not from boxes. Left-align text; centre only short empty-state text. Numbers that are compared down a column align right.

## Spacing, radius, borders, elevation

**Spacing (4-pt):** `spXS 4`, `spS 8`, `spM 12`, `spL 16`, `spXL 24`, `spXXL 32`, `spXXXL 48`.
- Screen gutter: 16 compact, 24 medium and wide.
- Card and signature padding: 16 compact, 24 wide, equal on all sides. Gap between cards/sections: 16 compact, 24 wide.
- Label to value: 4. Between fields: 16. Between buttons: 8 compact, 12 wide.
- Group by proximity first; use a border only when proximity isn't enough.
- No value off this scale anywhere, including inside the mock-up.

**Sizes:**
| Token | Value | Use |
|---|---|---|
| `sizeAppBar` | 56 | App bar height |
| `sizeMark`, `sizeAvatar` | 32 | App mark tile, avatar in the app bar |
| `sizeChip` | 32 wide / 44 compact | Filter chip height |
| `sizeInput` | 40 | Every input, picker and dropdown (set `Height` explicitly; defaults differ, the date picker defaults to 32) |
| `tapMin` | 44 | Any interactive control on compact; buttons everywhere |
| `tapCompact` | 48 | Primary action on compact |
| `sizeRow` | 64 | Two-line list row (72 when the primary line may wrap to two lines) |
| `sizeListPane` | 380 | List pane width beside a detail on wide |
| `sizeBar` | 4 | Selection bar width |
| `maxForm` | 640 | Max width of a form column |
| `maxContent` | 1280 | Max content width on very wide screens |

**Line heights:** 12 to 16, 14 to 20, 16 to 24, 20 to 28, 24 to 32, 28 to 36 (`lineCaption`, `lineBody`, `lineSubtitle`, `lineTitle`, `lineDisplayCompact`, `lineDisplay`).

**Radius:** `radS 6` buttons and inputs, `radM 8` list containers and tiles, `radL 12` cards, panels and sheets, `radPill 999` chips and badges, circle for avatars.

**Borders:** 1 px. Cards and list containers `clrBorder`; row dividers `clrDivider`; inputs `clrInputBorder`.

**Elevation (three levels only):**
| Level | Treatment | Use |
|---|---|---|
| Flat | `clrSurface` + 1 px `clrBorder`, `DropShadow.None` | Default for cards and panels in the page |
| Raised | `DropShadow.Semilight` | Things floating above content: snackbar, sticky action bar on scroll |
| Overlay | `DropShadow.Regular` + scrim `RGBA(27,31,36,0.4)` | Dialogs and bottom sheets |

`DropShadow` values (Microsoft Learn): None, Light, Semilight, Regular, Semibold, Bold, ExtraBold. Never Semibold or heavier. Never stack shadows on flat in-page cards.

## Motion

Canvas apps have few motion tools; use them with intent.
- Drill into a record on compact: `Navigate(Screen, ScreenTransition.Cover)`; back: `ScreenTransition.UnCover`.
- Switching peer views (tabs): no transition, instant.
- Same-screen list/detail on wide: no transition; the detail updates in place.
- Confirmation: snackbar appears for ~4 s (Timer-driven), not a modal.
- No decorative animation. Spinner only after ~1 s of waiting.

## Signature elements

Each app gets exactly one. It uses the accent fill, appears on the screen where the main decision or task happens, and must do real work (carry the information needed to act). The primary action sits directly below it on a white surface, never inside the accent band.

| Element | What it is | Best for |
|---|---|---|
| Decision header | Accent band at the top of the detail: who, what, the one-line purpose, at `typeDisplay` in white | Approvals, reviews, case handling |
| Progress rail | A stepped rail showing where a request is in its lifecycle, current step in accent | Requests, onboarding, multi-stage processes |
| Hero metric strip | 2-4 big numbers with comparison ("12 overdue, down from 40") on an accent band | Dashboards, monitoring |
| Today band | Accent band with the single next thing to do and its due time | Personal task apps, field visits |
| Identity card | Accent card representing the person or asset being worked on | Directories, asset or member registers |

## Components and the controls that build them

Confirm control names, enum names and properties with `describe_control` before building; modern controls are still changing (for example ModernBadge colour is `Intent`/`BadgeIntent` in the current docs, but `ThemeColor`/`BadgeColor` in some versions).

| Component | Build with | Key settings |
|---|---|---|
| Screen root | `GroupContainer` AutoLayout, vertical, fills the screen, does not scroll | `Fill clrCanvas`. Children in order: app bar (fixed), body (scrolls), action bar (compact only, fixed). See `responsive.md` "Screen structure" |
| Body | `GroupContainer` AutoLayout, vertical, `FillPortions 1` | `LayoutOverflowY: =LayoutOverflow.Scroll`, padding = gutter; holds all content |
| App bar | `GroupContainer` AutoLayout, horizontal, `sizeAppBar` high, followed by a 1 px divider | `Fill clrSurface`; app mark (accent tile, 2-letter initials, `radM`, `sizeMark`) + app name `typeSubtitle` + `ModernAvatar` right. Divider = a 1-high `GroupContainer` filled `clrDivider` (container borders apply to all sides; unproven, see the end of this file) |
| Screen title block | `ModernText` x2 | Title `typeTitle` `clrText`; summary line `typeCaption` `clrTextSecondary` ("4 requests · 2 due this week") |
| Filter chips | Horizontal AutoLayout `GroupContainer` with `LayoutWrap: =true`, one `ModernText` per chip with `OnSelect` (keyboard-operable per Microsoft Learn) | `sizeChip` high, `radPill`, 1 px border; unselected `clrSurface` + `clrBorder` + `clrTextSecondary`; selected `clrAccentTint` + `clrAccent` border and text, Semibold; count in the label ("Laptops 14"). Not `ModernTabList` (it doesn't wrap) and not tinted `ModernButton` (Fluent appearances can ignore `Fill`) |
| In-screen view switch (2-4 views that fit one line) | `ModernTabList` | Its own selected indicator |
| List container + rows | `Gallery` (`TemplatePadding 0`) with one AutoLayout `GroupContainer` row shell | Container `radM` + `clrBorder`; rows `clrSurface`, `sizeRow`, divider `clrDivider`; selected row `clrAccentTint` + `sizeBar` accent bar |
| Table | Modern Data grid (confirm its YAML name with `list_controls`) | Header `typeCaption` Semibold `clrTextSecondary`; numbers right-aligned |
| Card | `ModernCard` (image or clickable) or AutoLayout `GroupContainer` (text-only) | `clrSurface`, `radL`, 1 px `clrBorder`, flat |
| Signature element | AutoLayout `GroupContainer` | `Fill clrAccent`; every text inside `Color clrOnAccent` |
| Label + value pair | `ModernText` x2 in a vertical container | Label `typeCaption` `clrTextSecondary`; value `typeBodyStrong` `clrText` |
| Status | `ModernBadge` | Tint appearance, circular, intent from status table; words always |
| Progress / budget | `ModernProgressBar` | Accent colour; value in words beside it |
| Primary action | `ModernButton` `ButtonAppearance.Primary` | `BasePaletteColor clrAccent`, `radS`, `tapMin` high (`tapCompact` on compact), verb label; on a white surface, never on the accent band |
| Secondary action | `ModernButton` `ButtonAppearance.Outline` | Same radius and height; accent text |
| Sticky action bar (compact) | AutoLayout `GroupContainer` at the bottom of the root | `clrSurface`, top border `clrDivider`; secondary `FillPortions 1`, primary `FillPortions 2` |
| Field | Vertical group: `ModernText` label + modern input | Label always visible; required marked "Required" in text, not only `*`; input `Height sizeInput`, `Appearance.Outline`, `BorderColor clrInputBorder` |
| Section heading | `ModernText` | `typeSubtitle` Semibold `clrText`, 24 above, 8 below |
| Bottom tab bar (compact) | Horizontal AutoLayout `GroupContainer` at the bottom of the root, one `ModernButton` Subtle per destination (max 4) | `clrSurface`, 1 px divider above, 56 high; current item `clrAccent` text + 4 px accent bar on top |
| Loading | Skeleton rows: `GroupContainer`s filled `clrDivider` in the shape of the content; spinner only after ~1 s | Never a blank screen |
| Snackbar | AutoLayout `GroupContainer`, Raised | `clrText` fill, white text, optional "Undo" `ModernButton` Subtle |

## Theme YAML

Paste via **Themes > Add a theme > Paste theme** (Microsoft Learn: "Use modern themes in canvas apps"). Replace the name and the two hex values with the chosen accent.

```yaml
Themes:
  House Teal:
    Font: "'Segoe UI', 'Segoe UI Web (West European)', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', sans-serif"
    BasePaletteColor: '#0B6E79'
    HueTorsion: 0
    Vibrancy: 0
    ColorOverrides:
      Base: '#0B6E79'
      Darker10: '#095861'
```

The font stack gives Segoe UI on Windows, San Francisco on iPhone and Mac, Roboto on Android. Don't use fonts that aren't installed on users' devices.

## App.Formulas token block

Paste into `App.Formulas`. Only the four accent lines change per app. Controls reference these names; they never hold literal colours or sizes.

```powerfx
// House style tokens: change only the accent block per app
clrAccent = ColorValue("#0B6E79");
clrAccentPressed = ColorValue("#095861");
clrAccentTint = ColorValue("#E7F0F2");
clrOnAccent = ColorValue("#FFFFFF");

clrCanvas = ColorValue("#F4F5F7");
clrSurface = ColorValue("#FFFFFF");
clrBorder = ColorValue("#D9DDE2");
clrDivider = ColorValue("#EBEDF0");
clrInputBorder = ColorValue("#8C949E");
clrText = ColorValue("#1B1F24");
clrTextSecondary = ColorValue("#5B6470");
clrTextTertiary = ColorValue("#6B7480");
clrScrim = RGBA(27, 31, 36, 0.4);

clrSuccess = ColorValue("#1F7A3D");
clrSuccessTint = ColorValue("#E8F5EC");
clrWarning = ColorValue("#8A5A00");
clrWarningTint = ColorValue("#FFF4DC");
clrDanger = ColorValue("#B42318");
clrDangerTint = ColorValue("#FDECEA");
clrInfo = ColorValue("#1E5AA8");
clrInfoTint = ColorValue("#E8F0FB");

typeDisplay = 28;
typeDisplayCompact = 24;
typeTitle = 20;
typeSubtitle = 16;
typeBody = 14;
typeCaption = 12;

spXS = 4; spS = 8; spM = 12; spL = 16; spXL = 24; spXXL = 32; spXXXL = 48;
radS = 6; radM = 8; radL = 12; radPill = 999;

lineCaption = 16; lineBody = 20; lineSubtitle = 24; lineTitle = 28; lineDisplayCompact = 32; lineDisplay = 36;

sizeAppBar = 56; sizeMark = 32; sizeAvatar = 32; sizeInput = 40; sizeRow = 64; sizeRowTall = 72;
sizeChip = 32; sizeChipCompact = 44; sizeListPane = 380; sizeBar = 4;
maxForm = 640; maxContent = 1280; formPairMin = 560;

bpCompact = 640;
bpWide = 1024;
tapMin = 44;
tapCompact = 48;
```

## Unproven points to confirm on first build

Mark these "unproven" in any build spec until a real app confirms them, then update this file.
- Modern control `Size` renders as CSS pixels. Microsoft Learn conflicts: the Text and Text input pages say points, the Card gallery page and the Fluent-to-modern upgrade guide say pixels. Check: a 14-size `ModernText` beside the mock-up at 100% zoom.
- `ModernText` with `Fill`, border, radius and `OnSelect` renders as a chip and shows a visible keyboard focus. Check in the running app with Tab.
- Container borders can't be set per side (so dividers are 1-high containers). Check: `describe_control` on `GroupContainer`.
- Pasting the theme YAML with `ColorOverrides.Base` puts the exact accent on Primary buttons. Check: a Primary `ModernButton` samples as the accent hex.
- `ModernBadge` colour property name (`Intent` vs `ThemeColor`) for the user's environment. Check: `describe_control`.
