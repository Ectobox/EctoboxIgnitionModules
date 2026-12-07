# Number

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes Number and [Text Field](TextField.md).

Component type: `ectobox.input.number`.

A number box for a setpoint, a speed or a count, built so nothing reaches the PLC until you mean it. Its unit beside
it, hard limits that are never sent past, soft limits that ask first, steppers big enough for a glove, and busy, then a
tick or a cross, while your script writes it.

- **Sent when you mean it.** Arrow keys, the steppers and the wheel change the number in the box; Enter or leaving the
  field sends it, Esc puts back what was sent. A dot says when the box holds a change not sent yet.
- **Hard limits.** Below `min` or above `max` is refused, says the range, and is never sent. The steppers stop there.
- **Soft limits ask first.** Past `softMax` (the high alarm) or below `softMin`, it warns in amber and waits for
  Enter, then Enter again. Leaving the field never sends a value past a soft limit.
- **Only what fits can be typed.** Two decimals means a third is refused; a letter is refused; a paste that isn't a
  number (12.7 into a whole-number field) is refused whole, never turned into another number.
- **Its unit beside it** (°C, kg, cpm, %), or words before it ($); thousands grouped once you leave it (1,240.50).
- **Steppers.** Small chevrons at the end, or big − and + at either end for a touch panel; held, they repeat faster
  and stop at the limit.
- **It shows the write.** Busy the moment it is sent, then a tick for a moment, or a cross with the reason (The PLC
  refused it: Line 3 is in manual) until the next edit.
- The same floating label, helper words, message line, three looks and four sizes as the [Text Field](TextField.md),
  in light and dark themes.

<img width="608" height="88" alt="An Oven setpoint showing 98.0 °C with an amber dot and border: Above 95 °C, the high alarm. Press Enter again to send it, Esc to change it." src="assets/Number-1.png" />

## Install

Number comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with all of
Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **Number** appears in the component palette under the **Ectobox** category three
   times: plain, a setpoint and − and + for a touch panel.

## Quick start

Bind `value` to the tag both ways and you are done: it is written only when it is sent, and only inside the hard
limits. To show the write, turn on `busyOnCommit` and answer from `onCommit`:

```python
# onCommit, with busyOnCommit on: the field is busy already
def Work():
    quality = system.tag.writeBlocking(['[default]Line3/Oven/Setpoint'], [event.value])[0]
    if quality.isGood():
        self.props.result = 'success'
    else:
        self.props.resultMessage = 'The PLC refused it: {}'.format(quality)
        self.props.result = 'error'
        self.props.value = event.previous
system.util.invokeAsynchronous(Work)
```

| Property | Set to | What it does |
|---|---|---|
| `min`, `max` | 20, 120 | Outside them it is refused and never sent. |
| `softMax`, `softMaxMessage` | 95, `Above 95 °C, the high alarm.` | Past it, it asks first: Enter, then Enter again. |
| `step`, `decimals`, `unit` | 0.5, 1, `°C` | 72.5 °C; an arrow or a stepper moves 0.5, Shift ten times that. |
| `busyOnCommit` | true | Busy the moment it is sent, until your script sets `result`. |

<img width="608" height="410" alt="More numbers: a Line speed of 260 cpm with big − and + at either end; Rejects this hour, 3; a Unit cost of $ 1,240.50; a Fill target of 93.5 % in amber, Below 95%: QA signs off. Not sent: press Enter, then Enter again to send it; a Freezer offset of -2.0 °C" src="assets/Number-2.png" />

## Settings

| Property | What it does |
|---|---|
| `value` | The number, set when it is sent; null when empty. |
| `label`, `labelPosition`, `labelWidth`, `placeholder`, `helper` | As the [Text Field](TextField.md): a floating label (or top, left, none), faint words in the empty box, words under it. |
| `messageLine` | As the [Text Field](TextField.md): `keep` the line's room (default), `auto` (room only while it says something), or `over` (no room: the field is just its box, and what it says shows in a bubble under it, for a toolbar). |
| `required` | Must not be empty. |
| `min`, `max` | Hard limits: refused, never sent; the steppers stop there. |
| `softMin`, `softMax`, `softMinMessage`, `softMaxMessage` | Soft limits: a warning in amber, and Enter twice to send. |
| `step`, `decimals` | How much an arrow, a stepper or the wheel moves it (Shift, Page Up and Page Down: ten steps); decimal places typed and shown. |
| `unit`, `startText`, `startIcon` | Words after the number (°C), words or an icon before it ($). |
| `grouping` | Thousands separated (1,240.50) once you leave it. |
| `steppers` | `chevrons` (small, at the end), `ends` (big − and + at either end) or `none`. |
| `align` | `right` (numbers line up in a column) or `left`. |
| `wheel` | The mouse wheel steps it, only while it has focus, so scrolling a page never changes a value. |
| `readOnly`, `enabled`, `reason` | Read-only can be selected and copied; disabled greys it, and `reason` says why when it is pointed at. |
| `size`, `look` | `small` 29 px, `medium` 34, `large` 41, `touch` 48; `outline`, `soft` or `line`. |
| `showErrors`, `touched` | When an error shows: on `leave`, while `typing`, or only once `touched` is true. |
| `leave` | Leaving a changed field: `commit` sends it (a value past a soft limit waits for Enter twice), `keep` leaves it changed and not sent, `revert` puts it back. |
| `busy`, `busyOnCommit`, `result`, `resultMessage`, `timeout` | Busy while a script writes it; `result` `success` shows a tick, `error` a cross and `resultMessage`. Busy longer than `timeout` says No answer. |
| `valid`, `error` | Written by the field: whether it is inside the hard limits, and what is wrong now. |

## Events

| Event | When | Payload |
|---|---|---|
| `onCommit` | The value was sent: Enter (twice past a soft limit) or leaving the field | `value`, `previous`, `how` (enter or leave) |

## Keyboard

Up and Down step it; Shift with them, Page Up and Page Down step ten. Enter sends it (again, past a soft limit); Esc puts
back what was sent. The wheel steps it while it has focus.
