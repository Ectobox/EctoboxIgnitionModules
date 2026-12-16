# Ectobox Perspective Component Suite

All of Ectobox's Perspective controls in **one module** for Ignition 8.3: one download, one install and one gateway
restart, instead of eight.

| In the suite | What it is | Docs |
|---|---|---|
| **Datagrid** and **Pivot Grid** | A data grid for real plant data: bound or gateway-paged rows, typed editing, calculated columns, trees, live tags, totals, Excel/CSV/PDF export, and a pivot grid. | [Datagrid.md](Datagrid.md) |
| **Breadcrumb** | Pick an asset by its place in the plant: up, sideways and down in one click, from your asset table or the tag tree, with status dots. | [Breadcrumb.md](Breadcrumb.md) |
| **Process Map** | Belts, pipes, silos, tanks, pumps, valves, instruments and machines with live states, laid out by how they connect, so one map fits a wall screen and a phone. | [ProcessMap.md](ProcessMap.md) |
| **Ribbon** | An Office-style command bar: tabs of grouped commands with Lucide icons that shrink to fit any screen, one event for every command, and state you can bind. | [Ribbon.md](Ribbon.md) |
| **Speed Dial** | One round button that opens into a few actions, flying out on springs in a line, an arc or a ring you pick with a press, flick and release; one event for every pick. | [SpeedDial.md](SpeedDial.md) |
| **Tabs** | A container that shows its contents a tab at a time, its tabs' contents binding to each other directly; labels never clipped, a More menu when they don't fit, counts, locks, close and drag, and a wizard with no strip. | [Tabs.md](Tabs.md) |
| **Stepper** | The steps of a task: where the user is, what is done and what has a problem; linear steps that open only when the ones before are done, a fold to "Step 2 of 5" when it doesn't fit, and with a Tabs, a wizard. | [Stepper.md](Stepper.md) |
| **Segmented Control** | One choice from a few, all in view, with a thumb that slides to the one picked; soft or solid in any tone, counts, icons only, and a touch size for panels. | [Segmented.md](Segmented.md) |
| **Chips** | Pick one, tick several, type your own list (checked, unique, up to a max, in the order you drag) or show a status; chips pop in, shrink away and close up on a spring. | [Chips.md](Chips.md) |
| **Search Select** | A search box that picks one value: every typed word must match the row (label, second line or hidden keywords), the best matches first; cards, groups and disabled rows; barcode scanners pick the row they name, even from another field; a search on the gateway for big lists. | [SearchSelect.md](SearchSelect.md) |
| **Dropdown** | Pick from a list, or type to filter: icons, groups, trailing state, disabled rows with a reason; status marks with how far each has got, a parent's rolled up from its children; a list that follows its parent; several at once; long lists stay quick; opens down or up on a spring, or as a sheet on a phone. | [Dropdown.md](Dropdown.md) |
| **Button** | Click, hold to confirm, click twice, toggle, jog while held, fire once; busy, progress (spinner, a line around the border, fill or a percentage) and a tick or a cross in the button itself, never changing width; the theme's colours or yours, five looks, four sizes. | [Button.md](Button.md) |
| **Text Field** | Masked input as .NET's MaskedTextBox did it (phone, SSN, ZIP, lot codes), checks with messages under the box, a floating label, icons and add-ons at either end, a Look up button or a select joined on, scans, the gateway asked as you type; sent on Enter or leaving, Esc puts it back. | [TextField.md](TextField.md) |
| **Number** | A setpoint box: its unit beside it, hard limits never sent past, soft limits that ask first, steppers big enough for a glove, busy then a tick or a cross while your script writes it. | [Number.md](Number.md) |
| **Slider** | A value on a scale, sent when you let go: limits the thumb can't pass (shaded), soft limits that ask first, the actual value beside the setpoint, an operator lock; one thumb, a range or alarm limits LL to HH; named stops, hours or a log scale; ticks, tooltips, - and + and a value box; across or upright, any colour. | [Slider.md](Slider.md) |
| **List Box** | A list to pick from that stays open: one row or many, with search, group headings that stay at the top, Select all and a limit; rows with an icon, a second line and a status at the right; or two linked lists, available and chosen, whose rows fly across, the chosen side in the order added, A to Z or by hand; tint, solid or mark looks, 10,000 rows smooth. | [ListBox.md](ListBox.md) |
| **List View** | A scrolling list where every item is a view you design (a work order, an alarm, a machine card), in rows or a grid of cards, grouped under headings that stay at the top; pick one or many, swipe an item for an action, drag to reorder, load more at the end or page by page, new items sliding in at the top of a live feed while the one being read stays still; placeholders, failed and empty states; thousands of items stay quick. | [ListView.md](ListView.md) |
| **Callout** | A message inside the page in a tone (info, good, warning, bad, neutral): an icon, a title and text with **bold** and `code`, actions that fire onAction, and an × that closes it (dismissed binds both ways). Soft, outline or edge, four sizes. | [Callout.md](Callout.md) |
| **Side Navigation** | An app's menu down the left that fits the screen: full, a rail of icons, or hidden behind your hamburger, by the window's width or the user's choice. Opens pages by URL and follows the URL for the current item; counts, number keys 1 to 9, sections and sub-items; a search, folding sections and a rail by section for menus with dozens of pages; built for a shell page. | [SideNavigation.md](SideNavigation.md) |
| **Stat Card** | One number that matters: a label, the number in its tone, a unit, a caption and an icon; the change against a previous value, green or red by which way is good; a sparkline; counts to a new value; clickable to filter a table. | [StatCard.md](StatCard.md) |
| **Chat** | A conversation on a screen: mine on the right, theirs with a face and a name, day lines and system lines in a tone; quick replies; photos from a phone or tablet camera, shrunk before they are sent; a New line after the last one read; a sent message waits, faded, until your script stores it (Not sent, with Retry). A touch size for gloves and tablets. | [Chat.md](Chat.md) |
| **Upload** | Files to the gateway, checked before they are sent and by content when they arrive: to a script in memory, to a folder, or a client's CSV or Excel file as rows the person checks before Import (problems by Excel row, columns matched by name). Drop, browse, paste cells from Excel, or take a photo. | [Upload.md](Upload.md) |
| **Help Requests** | An andon: a Help Call on each station (topic and detail tiles, a note, photos), a Help Queue for responders (take, on my way, I'm here, running again in, done, chat) and a Help Board for the wall, with a gateway service that routes each call to a team, escalates when nobody takes it, and keeps calls in your database and photos as files. Dormant until you give it a database; or route calls through your own system with `source` props. | [HelpRequests.md](HelpRequests.md) |
| **Badge** | A small status label or count (NEW, Paused, 12, 99+) or a status dot with words beside it that can pulse, alone, on its own icon, or on any component dropped into it; soft, solid or outline in any tone or your own colour, four sizes, clickable when asked. | [Badge.md](Badge.md) |
| **Avatar** | A person as a picture or initials in their own stable colour (never red or amber), with a status dot and a count; a machine or site as a rounded tile; the name beside it; a group that folds to +3. | [Avatar.md](Avatar.md) |
| **Alerts** | Toasts, message boxes and loading overlays, fired from any script. | [Alerts.md](Alerts.md) |
| **Charts** | Seventeen animated SVG charts, including an SPC control chart, a state timeline, a Sankey, a mind map, a timeline and a Pareto chart. | [Charts.md](Charts.md) |
| **Pareto Chart** | What causes most of it: reasons ranked largest first, the running total, and the few that make 80% coloured, with a sentence that says it; the tail folded into Other; click a bar to see its causes or what Other holds; last week's amounts as marks; bars that slide to their new places as the numbers change. Part of Charts. | [ParetoChart.md](ParetoChart.md) |
| **Diagrams** | Flowcharts, state, sequence and Gantt diagrams written as text, live from tags. | [Diagrams.md](Diagrams.md) |
| **Drag List** | A list the user reorders by dragging. | [DragList.md](DragList.md) |
| **Dropdown Button** | One button that opens a menu of actions. | [DropdownButton.md](DropdownButton.md) |
| **Schedule** | A drag-first equipment schedule / planner. | [Schedule.md](Schedule.md) |
| **Ecto Ignition Library** | `system.ectobox.rate`: debounce and throttle for scripts. `system.ectobox.excel`: read Excel workbooks and CSV files into Datasets, and write them. | [EctoboxIgnitionLibrary.md](EctoboxIgnitionLibrary.md) |

Every control works exactly as it did as a module of its own: the same components in the Designer palette, the same
properties and events, and the same `system.ectobox.*` script functions.

## Themes

The suite adds two Perspective themes to the gateway: **`ectobox-light`** and **`ectobox-dark`**. They build on
Ignition's own light and dark themes, so stock components follow them too. Both use the Inter typeface (Latin, SIL Open
Font License), served by the module, or the copy installed on the computer if there is one. The accent is Apple's blue,
#007AFF in light and #0A84FF in dark, with white text on it. Ignition's primary and secondary buttons get even padding
and a 32 px height.

Each tells the browser whether it is light or dark, so in `ectobox-dark` the browser's own parts (scrollbars, a plain
select's list, date pickers) are dark too.

To start every session in one, set `theme` in the project's Session Properties to `ectobox-light` or `ectobox-dark`.
To let users switch, bind a Dropdown's or Segmented Control's `value` both ways to `session.props.theme`.

## Muted text

Every control's quieter words (hints, captions, counts, empty text) use `--ecto-muted` when the theme sets it, and
Perspective's `--neutral-60` when it doesn't. A theme whose grey is too faint for small text sets it once:

```css
:root { --ecto-muted: #5a6573; }
```

To change one control only, set its own token (`--ecto-grid-muted`, `--ecto-tb-muted` and the rest) on its style or a style class.

## Status colours

Every control's status colours (badges, pills, chips, dots, tones, field errors) come from six variables. Unset, each
control uses its own colours, as before; a theme sets one variable and every control follows:

| Variable | Used for | When unset |
|---|---|---|
| `--ecto-tone-bad` | the `bad` tone, and field errors | `#e5484d` |
| `--ecto-tone-warning` | the `warning` tone | `#ffb224` |
| `--ecto-tone-good` | the `good` tone | `#30a46c` |
| `--ecto-tone-info` | the `info` tone | `#0090ff` |
| `--ecto-tone-accent` | the `accent` tone | the theme's `--callToAction` |
| `--ecto-tone-neutral` | the `neutral` tone | the theme's `--neutral-50` |

```css
:root { --ecto-tone-bad: var(--error); }   /* the Perspective theme's red */
:root { --ecto-tone-warning: #ad5f00; }     /* or any colour */
```

The Button, Datagrid, Breadcrumb and Process Map read these first, then the theme's `--error`, `--warning`, `--success`
and `--info`. The lighter and darker shades each control makes from a tone follow the new colour, and words on a solid
fill turn white when the fill is dark. Chart series, colour scales and the Speed Dial's palette are not statuses and
don't change.

## Icons

Every control that takes an icon takes `lucide/<name>` (the whole Lucide set, built in), any Ignition icon library
(`material/save`) or a picture's URL. Ignition's `material` library is an older Material set: newer names such as
`checklist` or `restart_alt` aren't in it. Pick the icon in the Designer's icon picker, or use `lucide/...`. A name a
library doesn't have leaves only that icon blank, and the browser's console names it; the control keeps working.

## Install

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the
   [Releases](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl) list.
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file, and
   accept the Ectobox certificate the first time.
3. Restart the gateway when it asks.

## Moving from the separate modules

If your gateway has any of the eight controls installed as separate modules, the suite replaces them. Your projects
need no changes.

1. On the gateway's **Modules** page, **Uninstall** each of these that you have:

   | Module | Module id |
   |---|---|
   | Ectobox Datagrid | `com.ectobox.datagrid` |
   | Ectobox Alerts | `com.ectobox.alerts` |
   | Ectobox Charts | `com.ectobox.charts` |
   | Ectobox Diagrams | `com.ectobox.diagrams` |
   | Drag List | `com.ectobox.draglist` |
   | Dropdown Button | `com.ectobox.dropdownbutton` |
   | Ectobox Schedule | `com.ectobox.schedule` |
   | Ecto Ignition Library | `com.ectobox.ignition.ectolib` |

2. Install the suite (above).
3. Restart the gateway **once**. The uninstalls and the install all take effect in that one restart.
4. Open the Designer: the controls are in the palette where they were.

**Things worth knowing**

- **Uninstall all eight before you restart.** A separate module left installed registers the same components as the
  suite, and whichever starts last is used, so the gateway could quietly keep running an older control. The suite
  checks at startup and logs a warning naming any module still installed, from the logger `EctoboxSuite.Gateway`.
- **Use the Modules page to uninstall, not the file system.** Deleting a `.modl` file by hand leaves the module on the
  gateway's list, and the gateway logs "The file for module ... is missing" at every start until you uninstall it on
  the Modules page.
- **Saved Datagrid layouts carry over.** Each user's column layout is kept in the gateway's internal database, and the
  suite reads it from the same place.
- **One startup line.** The suite logs `Ectobox Perspective Component Suite started: 31 controls.` instead of each
  control's own startup lines. If one control ever fails to start, the line names it and the others still run.
- **Pages reload once.** As after any module change, open Perspective sessions reconnect after the restart and pick up
  the new module.
- **Custom CSS keeps working.** Every control's CSS classes are unchanged. Only the address the browser loads each
  control's scripts from has moved, to `/res/ectobox/`; no project refers to it.

## Feedback

Found a problem with the suite, or a control that behaves differently than it did on its own? Please
[open an issue](https://github.com/Ectobox/EctoboxIgnitionModules/issues).
