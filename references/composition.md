# Composition and alignment

Harmony is what makes a screen feel expensive. It comes from a small number of edges, a steady rhythm, deliberate proportions and repetition. Most "this looks off" reactions trace back to one of the rules below. Check every mock-up and every built screen against them.

## Contents
- The nine rules
- Power Apps alignment traps
- Harmony audit (run on every mock-up and build)

## The nine rules

### 1. Few edges (keylines)
Everything in a region starts on the same left edge. Count the distinct left edges on a screen: aim for 3 or fewer (screen gutter, content inset, value column). Labels align with the input's border edge, not with the text inside it. Headings, body, lists and buttons in a card share one edge.

### 2. One spacing scale, used by proximity
Use only the 4-pt scale (4, 8, 12, 16, 24, 32, 48). Space inside a group is always smaller than space between groups, in steps: label to value 4, field to field 16, section to section 24-32, page margins 24 (16 on compact). If two things are equally far from everything, the eye can't group them.

### 3. Vertical rhythm on 4
Line heights and control heights are multiples of 4.

| Text size | Line height | | Control | Height |
|---|---|---|---|---|
| 12 | 16 | | Chip, compact row element | 32 |
| 14 | 20 | | Input | 40 |
| 16 | 24 | | Button, tap target | 44 (48 compact primary) |
| 20 | 28 | | List row (two lines) | 64 (72 if the primary line may wrap) |
| 24 | 32 | | App bar, bottom tab bar | 56 |
| 28 | 36 | | | |

Token names for all of these are in `house-style.md` (Sizes, Line heights).

### 4. Deliberate proportion
- List and detail on wide: list fixed at `sizeListPane` 380, detail fills (roughly 2:3 at 1366).
- On very wide screens (> 1440) cap content at ~1280 and centre it, so lines and rows don't stretch.
- Reading text: max ~70 characters per line (~640 px at 14).
- Hierarchy jumps should be visible: 28 / 20 / 16 / 14 / 12, never 15 next to 14.

### 5. Equalise neighbours
Items in a row share height: cards in a KPI strip, buttons in an action bar, badges in a group, chips in a filter row. Columns of label/value pairs share column widths across the whole screen, so values line up from one card to the next.

### 6. Symmetric padding
A container's padding is equal on all sides unless one side touches another element by design. Card padding 24 (16 compact) all round. A button's text sits in the optical centre.

### 7. Align on the right thing
- Text next to text: align baselines (or the first baseline), not boxes.
- Icon next to text: icon centred on the text's x-height; icons 16 inline, 20 in buttons, 24 standalone, always inside a 44 target.
- Numbers in a column: right-aligned so units and decimals line up; the column header right-aligned to match.
- Avatars and app mark: same size as the line block they sit beside (32 beside a 16/12 pair).

### 8. Repetition
The same component looks identical everywhere: same row height, same card radius, same badge style, same button height. Variety comes from content, never from styling drift between screens.

Gallery rows in Power Apps share one fixed height (`TemplateSize`), so budget it for the real content: if the primary line (a name or title) can run long, allow it two lines and use `sizeRowTall` for every row; the secondary line stays one line and truncates, with the full value in the detail. Never truncate the primary line.

### 9. Calm surfaces, one focal point
Each screen has one focal point (usually the signature element or the title + primary action). Everything else steps back: secondary text colour, no borders where spacing already groups, and only one large accent area in view (small accents such as the app mark, primary button and selection bar are fine).

## Power Apps alignment traps

These break alignment in built apps even when the mock-up is perfect. Specify the fix in the build spec.

| Trap | Effect | Fix |
|---|---|---|
| `ModernText` has its own `PaddingLeft/Right/Top/Bottom` | Text starts a few px inside its box, so it misaligns with inputs, buttons and edges | Set padding explicitly (usually 0 left/right) on text that must sit on a keyline; check defaults with `describe_control` |
| Gallery `TemplatePadding` | Adds space around every row, shifting rows off the list container's edges | `TemplatePadding: =0`; put spacing inside the row shell's padding |
| AutoLayout child not stretched | Narrow children align to their own width; left edges drift | Container `LayoutAlignItems.Stretch`, or child `AlignInContainer.Stretch` |
| Mixed padding values on sibling containers | Cards look slightly misaligned | All siblings use the same token (`spL`/`spXL`) |
| Label above an input with different horizontal inset | Label and input text don't share an edge | Label at the input's border edge; input text inset is the control's own padding, the same on every input |
| Button `Width` left to default | Uneven button widths in a row | `FillPortions` for equal shares, or one shared fixed width token |
| Fixed-height text that wraps | Clipped descenders, uneven rows | `AutoHeight: =true`, or height = lines x line height + padding |
| Icons from different sets or sizes | Visual noise | One icon set (Fluent via `ModernButton.Icon` / modern Icon), sizes 16/20/24 only |
| Badge widths sized to the sample | Badges of different lengths jitter in a column | Right-align the badge column; width budget for the longest value |

## Harmony audit

Run on the mock-up and again on a screenshot of the built app at 390 and 1366.

On a mock-up, first run `scripts/mockup-audit.js` in the browser pane (paste it into the JavaScript tool with the mock-up open). It must report no off-scale values, and its text left edges per frame should group into 3 or fewer keylines per region. Then switch on the kit's grid and controls overlays and check the rest by eye.

1. Count left edges per region. More than 3? Merge them.
2. Every gap is on the 4-pt scale; inner gaps are smaller than outer gaps.
3. Row items share height; label/value columns line up across cards.
4. One focal point; one large accent area in view.
5. Text sizes: no more than three in one region; no near-miss sizes.
6. Numbers right-aligned; badges and chips consistent height.
7. Nothing touches a container edge without padding; padding symmetric.
8. Squint test: blur your eyes (or view the screenshot at 25%). The structure (groups, focal point, path to the primary action) still reads.
