# List View

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes List View.

Component type: `ectobox.display.listview`.

A scrolling list where every item is a view you design: a work order with its progress, an alarm with its priority, a
machine card with its OEE. The list draws only the items in sight, so thousands stay quick, and it handles what a list
of views needs: picking, swiping, reordering, loading more, live feeds and the empty, loading and failed states.

- **Any item, your view.** Each item's fields reach its view as params of the same name. Items can be as tall as their
  views need, and each can be a different height.
- **A list or a grid.** `layout: grid` puts the items in cards, as many across as fit. Group headings, with their counts,
  stay at the top while their items scroll under them.
- **Swipe actions.** Slide an item right to start it, left to hold it, with a mouse or a finger. Letting go past the mark
  runs the action.
- **Drag to reorder.** By a grip or by the whole item; the others move aside as it goes. The keys can move an item too.
- **Live feeds.** New alarms slide in at the top. If the operator has scrolled down, the alarm they are reading stays
  still and an "N new" pill waits at the top.
- **Load more.** Fetch the next items on reaching the end, with a Load more button, or page by page with a pager.
- **Every state.** Placeholders while loading, a message with Try again when loading failed, and your own words (and a
  button) when there is nothing to show.

<img width="852" height="385" alt="Two List Views: today's work orders under the heading Line 1 · Bottling, each with the operator's initials, the product and order number such as Pale Ale 24×330 WO-24101, 960 of 4,800 · due 10:30, a progress bar and a status pill (Running, Queued, On hold, Done); and live alarms, each with a coloured bar at the left, a title such as Capper 2 torque out of range, its tag path, a priority pill (High, Medium, Low) and 7 min ago" src="assets/ListView-1.png" />

## Install

List View comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with all of
Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **List View** appears in the component palette under the **Ectobox** category, as a
   list and as a grid.

## Quick start

1. Make the item's view, say `Orders/Item`, and declare an input param for each field it shows: `id`, `product`, `qty`,
   `done`, `due`, `status`. Give the view the height one item should have.
2. Drop a List View, set **`viewPath`** to that view, and bind **`items`** to a named query (its columns become the
   fields) or to a list of objects:

```json
{"id": "WO-24101", "line": "Line 1 · Bottling", "product": "Pale Ale 24×330", "qty": 4800, "done": 960, "due": "10:30", "status": "Running"}
```

3. Set **`keyField`** to the field that tells items apart (`id` here). It is what `selected` holds and what
   `scrollToItem` finds, and it lets an item's view move with it when the list is re-sorted or new items arrive.

Each item's view also receives `itemIndex` (its place on screen, 0 is first) and `itemSelected` (true or false), for a
view that draws itself differently when picked. `viewParams` passes the same values to every item, such as the line the
list shows; an item's own field of the same name wins.

```python
# onItemActivate: a double-click or Enter opens the order
system.perspective.navigate('/orders/{0}'.format(event.key))
```

### Grids and groups

`layout: grid` lays the items out as cards, as many across as fit at `minItemWidth` (220 px by default); they share the
width equally, and the arrow keys move in both directions. `groupField` gathers items under a heading per value (a line,
a shift), in the order of each group's first item.

<img width="909" height="485" alt="A List View as a grid of machine cards under the headings Line 1 · Bottling and Line 2 · Canning, each with a count of 4: Filler 1 Running, Line 1 · Bottling, 84% OEE, last 8 h; Capper 1 79%; Labeler 1 Idle 61%; Case Packer 1 88%; Depalletizer 2 Down 0%; Filler 2 82%; Seamer 2 Changeover 44%" src="assets/ListView-2.png" />

### Swipe actions

Turn on `swipe.right` and `swipe.left`. Sliding an item reveals the action behind it; letting go past 35 % of the item's
width (140 px at most) fires `onSwipe`, and short of that the item springs back.

| Property | What it does |
|---|---|
| `enabled` | Offer this action. |
| `label`, `icon`, `tone` | The words and icon behind the item, white on `green`, `amber`, `red`, `blue` or `gray`. |
| `action` | The name `onSwipe` receives (`start`, `hold`, `ack`); empty uses the label. |
| `removes` | The item slides away and the list closes the gap (shelve, dismiss). Remove it from `items` in `onSwipe`; it comes back if `items` changes and still holds it. |
| `onlyWhen` | A field that must be true for an item to offer the action (`canStart`); empty offers it on every item. |

```python
# onSwipe
if event.action == 'start':
	system.db.runNamedQuery('Orders/Start', {'id': event.key})
```

### Reordering

`reorder: handle` puts a grip at the start of each item; `reorder: item` drags the whole item (with a finger, rest on it
a moment first: moving straight away scrolls). `onReorder` hands over every item in the new order: save it, and the
list follows when `items` changes. Until then the list keeps the new order itself. `writeBack` writes the new order into
`items`; leave it off when `items` is bound, or the binding is overwritten. A grid doesn't reorder.

### Loading more

| `loadMore` | What happens |
|---|---|
| `scroll` | Near the end, `onLoadMore` fires and three placeholders show until `items` grows. Set `hasMore` false after the last. |
| `button` | A Load more button at the end fires `onLoadMore`. |
| `pages` | A pager under the list (51–100 of 2,000) sets `page` and fires `onPage`; bind `items` to `page`, `pageSize` and `total`. |
| `none` | `items` is all there is. |

### Live feeds

`newAtTop` is for alarms and events, where new items arrive at the top. At the top of the list they slide in. Scrolled
down, the item being read stays still and an "N new" pill waits at the top; a click on it goes up. It needs `keyField`,
since a new item is told from an old one by its key.

### Empty, loading and failed

`state: loading` shows placeholders until the items come (items already shown stay). `state: failed` shows `failed`'s
title, a line, and a Try again button. With `state: ready` and no items, the list shows `empty`'s icon, title and line,
and a button if `empty.action` has words. Both buttons fire `onStateAction` with the state.

### From a script

```python
# bring an order into sight; the arrow keys then start from it
self.getSibling('Orders').scrollToItem('WO-24116')
```

## Settings

| Property | What it does |
|---|---|
| `items` | The items, in order: a list of objects or a dataset. |
| `viewPath`, `viewParams` | The view drawn for each item, and params every item's view receives. |
| `keyField` | The field that tells items apart (default `id`). |
| `groupField` | The field items are grouped by, under headings with counts that stay at the top. |
| `layout`, `minItemWidth` | `list` or `grid`; a grid card's narrowest width in px. |
| `itemHeight` | 0 (default): each item as tall as its view needs. A number: every item exactly that tall. |
| `separators` | `lines` (one surface with thin dividers), `gaps` (plain space) or `cards` (each item framed, for a grid). |
| `density` | The space between items: `compact` (2 px, for a log), `normal` (6 px), `roomy` (10 px, for a touch screen). |
| `frame` | A border and background round the list. Off: the items sit on the page. |
| `selection`, `selected` | `none`, `single` or `multiple`; the picked items' keys, bindable both ways. |
| `look` | A picked item: `tint` (a light tint with a bar at the side), `solid` (filled with the accent while the list has the focus) or `ring` (an accent ring, for cards). With `solid`, colour the view's words `var(--ecto-lv-item-fg, var(--neutral-90))` and quieter ones `var(--ecto-lv-item-muted, var(--neutral-60))`, and they turn white on the fill. |
| `hover` | Items light up under the pointer. Turn it off when a click does nothing. |
| `swipe` | See Swipe actions. |
| `reorder`, `writeBack` | `off`, `handle` or `item`; see Reordering. |
| `loadMore`, `hasMore`, `page`, `pageSize`, `total` | See Loading more. |
| `state`, `empty`, `failed` | See Empty, loading and failed. |
| `newAtTop` | See Live feeds. |
| `motion`, `followSystemMotion` | How items move as the list changes: `spring`, `smooth` or `none`. Reduced motion in the operating system stills them unless `followSystemMotion` is off. |
| `enabled` | Off: the list still scrolls, but clicks, picks, swipes and reorders do nothing. |

## Events

| Event | When | Payload |
|---|---|---|
| `onItemClick` | An item is clicked or tapped | `key`, `item`, `index` |
| `onItemActivate` | A double-click on an item, or Enter on the active one | `key`, `item`, `index` |
| `onSelectionChange` | The person changed what is picked (not a binding) | `selected`, `previous` |
| `onSwipe` | A swipe let go past its mark | `action`, `side`, `key`, `item`, `index` |
| `onReorder` | An item moved to a new place | `oldIndex`, `newIndex`, `key`, `item`, `items` (all, in the new order), `how` (`drag`, `keys` or `cancel`) |
| `onLoadMore` | `scroll`: near the end; `button`: Load more | `count` |
| `onPage` | `pages`: the pager changed page (`page` is already set) | `page`, `previous` |
| `onStateAction` | The button under the empty or failed words | `state` |

`index` is the item's place on screen, 0 first; with groups, items are counted in the order the headings show them.

## Keyboard

The list is one Tab stop. Up and Down move between items (in a grid, Left and Right too), and Home and End go to the
first and last. Enter fires `onItemActivate`. Space picks the item, or with `selection: none` and reordering on, picks
it up: the arrows then move it, Space drops it and Escape puts it back. Alt+Up and Alt+Down move the item the keys are
on. Keys typed in a field inside an item's view stay with that field.

## See it working

Every example runs live on the [Public Demo Server](https://proveit.ectobox.com/data/perspective/client/ModuleDemos/listview),
each beside exactly how it is built:

| Page | Shows |
|---|---|
| Playground | Every look, density, separator, kind of loading and motion on five lists: work orders to swipe, live alarms arriving, machines as a grid, a run order to drag, and two thousand events fetched fifty at a time. Below them, the empty, loading and failed states. |
| Examples | Finding an order from a script (`scrollToItem`), and changing the run order with `onReorder`, each with how it's built. |
