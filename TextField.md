# Text Field

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes Text Field and [Number](Number.md).

Component type: `ectobox.input.textfield`.

A text box that asks for input the way .NET's MaskedTextBox did: a phone number, an SSN, a ZIP or a lot code typed
into its places, checked as you go, and sent only when you mean it. A floating label, helper words and a message line
under it, icons and add-ons at either end, a button or a select joined on, and the gateway asked while you type.

- **Masks.** `(000) 000-0000`, `000-00-0000`, `>LL-0000-AA`, `>HH:HH:HH:HH:HH:HH`. Type, paste or delete anywhere: the
  mask keeps its places, pushes along when everything still fits, and refuses a letter where a digit goes, saying so.
  `value` holds the places only (5551234567); `formattedValue` what shows.
- **Checks with words.** Required, at least and at most so many characters, email, web address, IP, host, digits only
  or your own pattern, each with a message under the box. Errors wait until you leave the field (or until a Submit
  button sets `touched`), then follow your typing and go the moment it is right.
- **Sent when you mean it.** Enter or leaving the field sends it; Esc puts it back. A search box can send as you type
  instead. While a script writes it somewhere, the field shows busy, then a tick or a cross.
- **Icons, words, add-ons, a button, a select.** An icon or words at either end, grey blocks joined on (`https://`,
  `:8043`), a **Look up** button that shares the border, a select at the start (Line 1, Line 2); clear, copy and
  show-password buttons.
- **A floating label** in the box while it is empty and on its border once there is something, so a form needs no
  separate labels. Or above, beside, or none.
- **Scans.** A wedge barcode scanner replaces what is there and sends it; typing by hand is never taken for a scan.
  A script can hand it a scan too, from the Perspective app's camera or a test.
- **The gateway asked as you type.** Does this lot exist? The answer shows under the box, and an answer for an older
  value is never shown.
- Multi-line that grows, a character count near the limit, upper case as you type, an SSN that shows only its last 4
  once left, three looks and four sizes that line up with the Button and the Dropdown, light and dark themes.

<img width="608" height="395" alt="Masked fields with floating labels: Phone (555) 123-4567 with a phone icon, and under it value 5551234567 formattedValue (555) 123-4567; an SSN left showing only its last four, •••-••-6789; a ZIP code being typed, 5551 and then a short line under each place still to fill; Lot LT-4471-AB; MAC address 00:A0:C9:14:C8:29" src="assets/TextField-1.png" />

## Install

Text Field comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with all
of Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **Text Field** appears in the component palette under the **Ectobox** category five
   times: plain, a masked phone, an email, a search and multi-line. **Number** is beside it.

## Quick start

Bind `value` to a tag or a view property (both ways), or read it in **`onCommit`**, which fires once per send with
`how`: enter, leave, typing, scan or clear.

### A mask

| Property | Set to | What it does |
|---|---|---|
| `mask` | `(000) 000-0000` | The places: `0` a digit, `9` an optional digit, `L` a letter, `?` an optional letter, `A` a letter or digit, `a` an optional one, `H` a hex digit. `>` upper-cases what follows, `<` lower-cases, `\|` stops either; `\` makes the next character literal. |
| `maskGuide` | `typing` | When every place shows: while typing, `always`, or `never` (it fills in as you type). |
| `promptChar` | `_` | What an empty place shows. The default draws a short line under each place, so `(___) ___-____` can be counted. |
| `privacy` | true | Once left, only the last 4 show (•••-••-6789). `value` still holds it all. |

A mask with optional places at the end (`00000-9999`) is complete with none of them or all of them: a ZIP, or a ZIP+4.
An unfinished one says how many are left.

### Ask the gateway, or look it up

```python
# onCheck, with checkOnType on: answer with the value asked about.
# An answer for an older value is ignored.
lots = {'LT4471AB': ('ok', 'Line 2, 1,200 caps, today.'),
        'LT3302CX': ('warn', 'On hold for QA.')}
level, message = lots.get(event.value, ('error', 'No lot with that number.'))
self.props.check = {'value': event.value, 'level': level, 'message': message}
```

A mask is asked about only once it is complete. A `warn` answer shows in amber; an `error` answer means the field is
not `valid`.

For a **Look up** button joined to the field, set `buttonText` (and `buttonIcon`), and answer the same way from
`onButton`. Set `busy` while you look: the button spins and can't be pressed twice.

```python
# onButton
v = event.value
def Work():
    found = system.db.runNamedQuery('Orders/Find', {'order': v})
    if found.rowCount:
        a = ('ok', '{} caps on {}, due {}.'.format(found.getValueAt(0, 'Qty'),
             found.getValueAt(0, 'Line'), found.getValueAt(0, 'Due')))
    else:
        a = ('error', 'No order with that number.')
    self.props.check = {'value': v, 'level': a[0], 'message': a[1]}
    self.props.busy = False
self.props.busy = True
system.util.invokeAsynchronous(Work)
```

<img width="608" height="158" alt="A Work order field WO-12345 with a blue Look up button joined to its end, a green tick and the answer under it: Line 2, 1,200 caps, due 14:00. Under it a Stop reason field with a Line 3 select joined to its start and the words Jam at the capper" src="assets/TextField-2.png" />

### Scans

Turn on `scan`. A barcode scanner that types like a keyboard (a wedge) sends a fast burst of keys ending in Enter; the
field takes that burst as one scan, replaces what was there, fires `onScan` and sends it. Typing by hand, however
fast, is never taken for a scan.

A script can hand the field a scan as well, for the Perspective app's camera scanner, a test, or a demo:

```python
self.getSibling('Lot').scan('LT-4471-AB')
```

It is taken exactly as a scanner's: it replaces what is there, fires `onScan`, is sent, and is checked with the gateway
when `checkOnType` is on.

<img width="608" height="127" alt="A Lot field with a barcode icon showing LT-3302-CX in amber with a warning sign and On hold for QA. under it, and three buttons below: Scan LT-4471-AB, Scan LT-3302-CX, Scan LT-9999-ZZ" src="assets/TextField-3.png" />

### A form

Bind each field's `valid` to a view property and `touched` to one more. A Submit button sets `touched` true: every
message shows at once, and the script checks the `valid` values before it saves. Set `touched` false to start the form
over. A required field you only tabbed through doesn't complain until then.

## Settings

| Property | What it does |
|---|---|
| `label`, `labelPosition`, `labelWidth` | The field's name: `float` (in the box while empty, on its border after), `top`, `left` (with `labelWidth`, so a column of fields lines up) or `none` (a screen reader still says it). |
| `placeholder`, `helper` | Faint words in the empty box; words under it. A warning or an error takes the helper's place while it shows. |
| `messageLine` | Where the line under the box goes (the helper, messages, the count). `keep` (default): its room is always kept, so a message never moves what is below. `auto`: room only while it says something. `over`: it never takes room, so the field is just its box, for a toolbar or a tight row; what it says shows in a bubble under the box, over what follows (messages and results at once, the helper and the count while focused). |
| `required`, `requiredMessage` | Must not be empty, and what it says. |
| `minLength`, `maxLength`, `blockPastMax`, `countMode` | Length limits. Past `maxLength` a key is refused (the box nudges and says why), or with `blockPastMax` off it goes in and the field says how many too many. A count (42 / 50) shows `near` the limit, `always` or `never`. |
| `type` | `text`, `email`, `url` (http or https), `ip`, `host`, `digits` (digits only), `password` (hidden, with an eye to show it and a Caps Lock warning). |
| `pattern`, `patternMessage` | A regular expression the whole value must match, and what it says when it doesn't. |
| `case`, `trim` | `upper` or `lower` as you type; spaces at either end taken off when it is sent. |
| `multiline`, `minRows`, `maxRows` | Several lines, growing from `minRows` to `maxRows`, then scrolling. Enter is a new line; Ctrl+Enter sends. |
| `startIcon`, `startText`, `startAddon` | An icon, words, or a grey block joined to the start. |
| `endIcon`, `endText`, `endAddon` | The same at the end. |
| `buttonText`, `buttonIcon` | A button joined to the end; `onButton` when pressed. |
| `startOptions`, `startOption` | A select joined to the start: strings, or `{value, label}`. `startOption` is the one picked; bind it both ways. |
| `clearable`, `copyable` | An × that empties it (and sends the empty value); a copy button. |
| `readOnly`, `enabled`, `reason` | Read-only can be selected and copied (a dashed border says so). Disabled greys it; `reason` says why when it is pointed at. |
| `size`, `look` | `small` 29 px, `medium` 34, `large` 41, `touch` 48; `outline`, `soft` (filled) or `line` (a line under it). |
| `showErrors`, `touched` | When an error shows: on `leave`, while `typing`, or only once `touched` is true. |
| `commitOn`, `changeDelay` | `enter` (Enter or leaving), or `typing`: also sent `changeDelay` ms after the last key. |
| `leave` | Leaving a changed field: `commit` sends it, `keep` leaves it changed and not sent (a dot says so), `revert` puts it back. |
| `checkOnType`, `checkDelay`, `check` | `onCheck` fires `checkDelay` ms after the last key; your script answers in `check`. |
| `scan`, `scanGap` | A wedge scanner's burst replaces the field; `scanGap` is the most ms between its keys. |
| `busy`, `busyOnCommit`, `result`, `resultMessage`, `timeout` | Busy while a script writes the value; `result` `success` shows a tick for a moment, `error` a cross and `resultMessage`. Busy longer than `timeout` says No answer. |
| `valid`, `error`, `formattedValue` | Written by the field: whether it passes every rule, what is wrong now, and the value as it shows. |

## Events and functions

| Event | When | Payload |
|---|---|---|
| `onCommit` | The value was sent | `value`, `previous`, `how` (enter, leave, typing, scan or clear) |
| `onCheck` | `checkOnType`: `checkDelay` after the last key (a mask once complete) | `value` |
| `onScan` | A scan (a scanner's burst, or `scan()` from a script) | `value`, `text` (the scanner's keys exactly) |
| `onButton` | The joined button was pressed | `value` (what is typed, sent or not) |

| Function | What it does |
|---|---|
| `scan(text)` | Takes `text` as a scan: replaces what is there, fires `onScan`, sends it. |

## Keyboard

Enter sends it (Ctrl+Enter in a multi-line field); Esc puts back what was sent. In a mask, Backspace and Delete close
the gap when what follows still fits its places, and leave a gap when it doesn't (a letter can't slide into a digit's
place).
