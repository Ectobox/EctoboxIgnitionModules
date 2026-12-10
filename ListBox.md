# List Box

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes List Box.

Component type: `ectobox.input.listbox`.

A list to pick from that stays open: one row or many, with a search field, groups and Select all. Or two linked lists,
what is available and what is chosen, with rows that fly across between them.

- **Pick one or many.** A radio or a checkbox on each row; Shift picks a run, Ctrl+A picks everything shown, a letter
  jumps to a row. Or click as in a file list: a click picks one row, Ctrl adds one, Shift a run.
- **Rows that say something:** an icon, a second line (Bay 2, Krones Modulfill), and a short value at the right with a
  status dot (Running, Idle). A disabled row says why when it is pointed at.
- **Long lists stay easy:** a search field that appears from 12 rows (every word must match), group headings that stay
  at the top while their rows scroll, and only the rows in sight drawn, so 10,000 rows scroll smoothly.
- **A limit:** at most so many picks; the rest dim, and one more says so.
- **Two linked lists** (`layout: dual`): move rows with the arrow buttons, a double-click, Enter or a drag; they fly
  across and the rows left behind slide up. The chosen side keeps the order they were added, A to Z, or an order set by
  hand.
- **Three looks** for a picked row: a light tint with a bar, a solid fill (as a Mac's lists), or only the mark. Three
  marks: a checkbox, a tick at the right, or none. Four sizes, the largest for gloves and panel PCs.

<img width="1066" height="340" alt="Two List Boxes: Machines, picking several, with a search field, Select all, the heading Line 1 · Bottling and rows Rinser 1, Filler 1 and Labeler 1 ticked and tinted, each with an icon, a second line such as Bay 2 · Krones Modulfill and a green dot with Running at the right, Capper 1 Idle with an amber dot; Recipes, picking one, grouped Lager and Ale with a radio on each row and Pale Ale 5.4 picked" src="assets/ListBox-1.png" />

## Install

List Box comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with all of
Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **List Box** appears in the component palette under the **Ectobox** category three
   times: many, one, and two linked lists.

## Quick start

Put the rows in **`options`**: bind a named query whose columns are named as below, or write them from a script. Bind
**`value`** both ways, or read it in **`onChange`**.

```json
{"value": "F1", "label": "Filler 1", "description": "Bay 2 · Krones Modulfill", "icon": "lucide/droplets",
 "group": "Line 1 · Bottling", "trailing": "Running", "trailingTone": "good"}
```

| `selection` | `value` holds |
|---|---|
| `multiple` (default) | A list of the picked rows' values, in the list's order. `[]` is none. |
| `single` | The picked row's value, or null. The arrow keys move the choice itself, as a native list does. |

Values that match no row (the options were filtered to one line, say) are kept as they are, after the others, so
filtering the rows never drops a pick.

```python
# onChange: value is already set
if event.reason in ('click', 'toggle', 'range', 'all'):
	system.tag.writeBlocking(['[default]Line1/Selected'], [system.util.jsonEncode(event.value)])
```

### Two linked lists

Set **`layout: dual`**. The left side holds what is available, the right what is chosen, and `value` is the chosen
side's values in their order. Rows move with the arrow buttons between the sides, a double-click, Enter or a drag;
`max` limits how many may be chosen, and a move takes what fits.

| Property | Set to | What it does |
|---|---|---|
| `title`, `chosenTitle` | `Not assigned`, `Can run` | The two headings. |
| `order` | `added`, `alphabetical`, `manual` | The chosen side's order. `manual`: rows land where they are dropped, and the up and down buttons (or Alt+arrow) move the selected ones. |
| `motion` | `fly`, `fade`, `none` | How moved rows arrive. Reduced motion in the operating system turns it off (`followSystemMotion`). |
| `chosenEmptyText` | `Nothing assigned yet` | What the chosen side says while it is empty. |

On a narrow screen the two lists stack, with the buttons between them turned on their side.

<img width="1124" height="520" alt="A dual List Box: Not assigned on the left with 22 lines grouped Packaging and Brewhouse, each with an icon and a second line such as Needs the packaging course; four arrow buttons between the sides; Can run on the right with Bottling line 1, Canning line and Bright tanks" src="assets/ListBox-3.png" />

### Looks

`look` sets how a picked row shows: `tint` (a light wash of the accent with a bar at its left), `solid` (filled with the
accent and white words while the list has the focus, grey when it hasn't) or `mark` (only the mark says so, the label
turns bold). `mark` sets what each row carries: `checkbox`, `tick` (at the right end of a picked row) or `none`.

<img width="521" height="340" alt="The Machines list with look solid and mark tick: Rinser 1 and Labeler 1 filled blue with white words and a white tick at the right, Filler 1 grey under the pointer, Capper 1 plain" src="assets/ListBox-2.png" />

## Settings

| Property | What it does |
|---|---|
| `options` | The rows, in order: `value`, `label` (empty shows the value), `description` (a second line; when any row has one, every row is two lines tall), `icon` and its `tone`, `trailing` (short text at the right) and `trailingTone` (a coloured dot before it; the words stay muted), `group` (a heading the row sits under), `keywords` (hidden words the search finds it by: a list, or one text split by `;`, `,` or `\|`), `disabled` and `reason` (why, when pointed at). |
| `value` | See Quick start. A binding's change fires no `onChange`. |
| `layout`, `selection` | `list` or `dual`; `single` or `multiple` (both sides of a dual layout pick several). |
| `title`, `chosenTitle`, `header` | The headings; `header` off hides the heading line (title, count, Clear). |
| `noun` | What the rows are, in the plural: the search field says Search 10,000 tags. |
| `emptyText`, `chosenEmptyText` | What an empty list, and an empty chosen side, say. |
| `look`, `mark` | `tint`, `solid`, `mark`; `checkbox`, `tick`, `none`. |
| `click` | `toggles` (each click adds or drops a row) or `files` (a click picks only that row, Ctrl adds or drops one, Shift a run). |
| `search` | `auto` (a field from 12 rows), `always`, `never`. Without a field, a letter jumps to the row it starts. Every word typed must appear in the label, the second line, the group or a keyword. `highlight` marks the matched words. |
| `groups` | Group headings with their counts, staying at the top while their rows scroll. Off: one flat list. |
| `selectAll` | A Select all row with how many it would pick; while searching it picks only the rows shown. Hidden in a list with `max`. |
| `max` | At most this many picks (0: no limit). A line under the list says Pick up to 3; at the limit the other boxes dim and one more pick shakes the line. |
| `order`, `motion`, `followSystemMotion` | Dual: see Two linked lists. |
| `size` | Row height: `small` 28 px, `medium` 32, `large` 38, `touch` 48 (two-line rows 40, 46, 52, 62). |
| `monospace` | Labels in a fixed-width font, for codes and tag paths that line up. |
| `enabled` | Off: greyed; it scrolls and searches but nothing can be picked or moved. |

## Events

| Event | When | Payload |
|---|---|---|
| `onChange` | The person changed `value` (not a binding) | `value`, `previous`, `reason` (`click`, `toggle`, `range`, `key`, `type`, `all`, `none`, `clear`; dual: `assign`, `assignAll`, `remove`, `removeAll`, `drag`, `reorder`), `moved` (the values that changed or moved), `at` (dual with manual order: where they landed) |
| `onActivate` | A double-click on a row, or Enter with rows picked (layout list): open the machine, start the recipe | `value`, `values` |

## Keyboard

The list is one Tab stop. Up and Down move (Home, End, Page Up and Page Down too), Space picks or drops the row, Shift
with an arrow picks a run, Ctrl+A picks every row shown, a letter jumps to the row it starts (or types into the search
field), Escape clears the search, Enter fires `onActivate` (in a dual layout it moves the picked rows across). With
`selection: single` the arrows move the choice itself. With `order: manual`, Alt+Up and Alt+Down move the picked rows.

## See it working

Every example runs live on the [Public Demo Server](https://proveit.ectobox.com/data/perspective/client/ModuleDemos/listbox),
each beside exactly how it is built:

| Page | Shows |
|---|---|
| Playground | Every look, mark, click style, size, order and motion on four lists: machines grouped by line, a one-choice recipe list, two linked lists, and 10,000 tags. |
| Examples | A pick with a limit of three, two linked lists ordered by hand, and onActivate starting a recipe. |
