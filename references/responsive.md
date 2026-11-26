# Responsive: every screen works on a phone and a laptop

People open these apps on whatever is in their hand. Design every screen for both from the start; never "desktop now, phone later".

This file decides **what the layout becomes** at each width. The `references/LayoutGuide.md` in Microsoft's canvas-apps plugin ([power-platform-skills](https://github.com/microsoft/power-platform-skills)) owns **how to build it** (AutoLayout rules, gallery row shells, root scroll, reflow, text budgets). Don't restate those rules in a spec; point the builder to them.

## App settings (every app)

Settings > Display (Microsoft Learn: "Create responsive layouts in canvas apps"):
- Layout created as **Tablet** (phone layout doubles the coordinate system and breakpoints).
- **Scale to fit: Off.** Lock aspect ratio: Off. Lock orientation: Off.
- `App.MinScreenWidth = 320`, `App.MinScreenHeight = 480` so very narrow windows scroll instead of breaking.
- Leave each screen's `Width`/`Height` at their defaults (`Max(App.Width, App.MinScreenWidth)` etc.).

## Screen structure (every screen)

```
Screen
└ Root        vertical AutoLayout, fills the screen, does not scroll
  ├ AppBar    fixed sizeAppBar, FillPortions 0
  ├ Divider   1 high, clrDivider, FillPortions 0
  ├ Body      FillPortions 1, LayoutOverflowY Scroll: all content lives here
  └ ActionBar compact only (Visible: Parent.Width < bpCompact), fixed, FillPortions 0
     (or BottomTabBar, for apps with 2-4 destinations)
```

Everything sits inside one root, as the canvas-apps plugin's LayoutGuide requires, and content scrolls inside `Body` while the app bar and action bar stay put. The LayoutGuide's example puts scroll on the root itself; tell the builder explicitly that this structure replaces it.

## Three widths

| Name | Width | Typical device | Mock-up frame |
|---|---|---|---|
| Compact | < 640 (`bpCompact`) | Phone portrait | 390 x 844 |
| Medium | 640 - 1023 | Tablet, phone landscape, narrow window | 768 x 1024 (check only) |
| Wide | >= 1024 (`bpWide`) | Laptop, desktop | 1366 x 768 |

Mock-ups show compact and wide. Medium must work but is usually the wide layout with fewer columns, or the compact layout centred with a max width.

Decide layout from the **rendered space of the region**, written directly in layout properties, for example `LayoutDirection: =If(Parent.Width < bpCompact, LayoutDirection.Vertical, LayoutDirection.Horizontal)`. Never capture width in a variable in `OnVisible` (it doesn't update on resize). See LayoutGuide "Keep responsive layout out of state".

## What changes at each width

| Element | Wide | Compact |
|---|---|---|
| App bar | Mark + app name left; search (if global) centre-left; avatar right | Mark + app name + avatar; search moves into the list header |
| Navigation (2-5 destinations) | Left rail (icons + labels, 72-240 wide) or top tabs | Bottom tab bar, max 4 items, labels always shown; 5+ destinations means the app does too much or needs a "More" screen |
| List / detail | Side by side: list `sizeListPane` 380 wide, detail fills the rest | List fills the screen; selecting opens the detail full-screen with a visible back control |
| Primary action | Directly below the signature element, or at the top of the detail/form, left-aligned | Sticky action bar at the bottom of the root, inside the thumb zone, 48 high |
| Filter chips | One row, `sizeChip` 32 | Same chips wrapping (`LayoutWrap`), `sizeChipCompact` 44; never squeezed |
| Data table | Columns (modern Data grid, YAML name confirmed with `list_controls`, or a gallery with a column row) | Card rows: the 2-3 fields people scan by, the rest in the detail |
| KPI strip | 3-4 across | 2 x 2, wrapping |
| Forms | One column, max `maxForm` 640 wide; short related fields (start/end date) sit side by side only while the form region is at least `formPairMin` 560 wide | One column, full width; paired fields stack (the same 560 test, so it follows the region, not the device) |
| Dialog | Centred modal, ~480 wide | Bottom sheet, full width, `radL` top corners only |
| Side panel (filters, help) | Panel beside content | Full-screen sheet opened by a button |

## List / detail on compact: one screen or two

Default: **one screen, two panes.** On wide both panes show. On compact the list shows until a record is selected; then the detail pane shows instead, with a "Back to requests" button that clears the selection. Selection stays when the window is resized, and the same detail is shown at every width.

Use **two screens** instead when the detail is deep (tabs, sub-lists, its own actions) or must be a deep link. Cost of the one-screen pattern: the phone's hardware back button leaves the screen rather than returning to the list. State this trade-off in the spec.

## Touch and reach
- Every interactive control at least 44 x 44 (`tapMin`) on compact; primary actions on compact 48 high (`tapCompact`). On wide (mouse), buttons stay 44; secondary controls such as chips may be 32 (WCAG 2.2 AA minimum is 24).
- At least 8 between adjacent targets.
- Primary and frequent actions in the bottom third on compact; destructive actions never next to the primary button without spacing and a different appearance.
- No hover-only information. Tooltips are a bonus, never the only place something is said.

## Content that must survive narrowing
- Budget the longest real value, not the sample: long names, long localised labels, 7-digit amounts, "Implemented" not "New".
- Truncate only secondary text, with the full value available in the detail.
- Never hide a required field or action at any width.

## Widths to check before calling it done

320, 390, 768, 1024, 1366, 1920. In a browser: open the published app's play link and resize the window, or use browser device emulation. On a phone: open it in the Power Apps mobile app. The Studio canvas does not respond to sizing formulas, so Studio preview is not proof.
