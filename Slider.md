# Slider

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes Slider.

Component type: `ectobox.input.slider`.

A value on a scale, for a plant floor: a setpoint that is sent when you let go (not at every pixel), limits it can't
pass, a soft limit that asks before sending, the actual value beside the setpoint, and an operator lock so a brush of a
sleeve changes nothing. One thumb, two (a range) or more (alarm limits); across or upright; any colour.

- **Sent when you let go.** Dragging shows the value; letting go sends it once. Esc mid-drag puts it back. Arrow keys
  step it, and a burst of keys sends once. Or send live while dragging, at most a few times a second.
- **Limits.** Hard limits are shaded and the thumb can't enter them. Past a soft limit it asks first: **Send** or **Put
  back**. Each thumb can have its own limits, and a thumb can be fixed.
- **The actual value.** Bind `pv` and a dark mark shows where the process is while you move the setpoint.
- **Ranges and more.** Two thumbs with a least gap between them, pushing each other along (and back, if you change
  your mind mid-drag) or stopping; four for LL, L, H and HH, each in its own colour with its caption.
- **Scales.** Numbers with a unit, hours as hh:mm, named stops (Off, Low, Medium, High), a logarithmic scale where 2
  is as easy to set as 2,000, a fill from zero for a bias.
- **Ticks, tooltips, - and +, a value box.** Labelled ticks that thin out when crowded; a tooltip while dragging (or
  always); - and + that repeat and speed up when held; a box to type an exact value.
- **An operator lock.** A padlock that must be tapped before it moves; it locks again by itself.
- **One colour.** `tone` (the theme's primary, success, warning...) or any `color`: the fill, the thumb's ring and the
  focus halo follow it. Four sizes that line up with the Button and the Number, five thumb shapes, three track
  thicknesses, colour bands, light and dark themes.

<img width="567" height="143" alt="A Slider for an oven setpoint dragged to 96.0 °C: minus and plus buttons at the ends and a value box; the scale below 20 and above 110 shaded with hatching, 90 to 110 striped amber; a dark mark at 65 for the actual temperature; under it the question Above 90 °C sets off the high alarm, with Send 96.0 °C and Put back buttons" src="assets/Slider-1.png" />

## Install

Slider comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with all of
Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **Slider** appears in the component palette under the **Ectobox** category five
   times: plain, a setpoint, a range, upright and alarm limits.

## Quick start

Bind `value` to a tag or a view property (both ways), or read it in **`onCommit`**, which fires once per send with
`how`: release, keys, buttons, typed, track, confirmed (after a soft limit asked) or live.

### A setpoint

| Property | Set to | What it does |
|---|---|---|
| `min`, `max`, `step` | `0`, `120`, `0.5` | The scale, and where a drag snaps. `largeStep` (Page Up, Shift + arrow) is ten steps unless set. |
| `unit` | `°C` | In the tooltip, the value box and for a screen reader. |
| `limitMin`, `limitMax` | `20`, `110` | Shaded; the thumb can't go there. |
| `softMax`, `softMaxMessage` | `90`, `Above 90 °C sets off the high alarm.` | Past it, sending asks: Send or Put back (Enter or Esc). |
| `pv` | bound to the process value | The actual value's mark. |
| `buttons`, `valueBox` | true | - and +, and a box to type an exact value. |
| `busyOnCommit` | true | A spinner from the send until your script sets `result`. |

```python
# onCommit: value is already set
def Work():
	system.tag.writeBlocking(['[default]Oven/SP'], [event.value])
	self.props.result = 'success'
system.util.invokeAsynchronous(Work)
```

### A range, or alarm limits

Put two or more numbers in **`values`** (and leave `value`): one thumb each, low to high. `gap` keeps them apart, and
`meet` says whether a thumb dragged into another pushes it (`push`) or stops (`stop`). `fill: between` colours the
range. `thumbs` sets each thumb: a screen reader's `label`, a `caption` (LL, H) shown beside it, its `color`, `fixed`,
and its own `min` and `max`.

<img width="567" height="233" alt="Two range sliders: a run window from 06:00 to 16:30 with its end thumb being dragged and a tooltip reading 16:30, ticks labelled 00:00 to 24:00 and two value boxes; a batch size from 10 kg (a fixed thumb, dashed, with a padlock) to 60 kg" src="assets/Slider-2.png" />

<img width="575" height="107" alt="Alarm limits: four thumbs on one track, LL and HH in red, L and H in amber, each with its caption above it; the track behind is red below LL and above HH and amber between LL and L and between H and HH" src="assets/Slider-3.png" />

### Named stops, hours, a log scale

`labels` (`["Off", "Low", "Medium", "High"]`) makes each name a stop; `value` is its index. `valueFormat: time` shows
and types hours as hh:mm (`6.5` is 06:30). `log` (with `min` above 0) gives each tenfold the same room; the arrows step
the second digit (250, 260) and Shift a tenfold.

<img width="346" height="352" alt="Three upright sliders: a tank level setpoint at 60% whose fill is green, with bands red at the bottom and amber at the top, plus and minus buttons and a value box; a fader with a bar thumb on a thick square track; a depth from 0 at the top to 100 at the bottom" src="assets/Slider-4.png" />

## Settings

| Property | What it does |
|---|---|
| `value`, `values` | One thumb's value; or two or more, one thumb each. Written when sent. |
| `label` | What a screen reader calls it (a range adds start and end). |
| `min`, `max`, `step`, `largeStep`, `snap`, `decimals` | The scale; `step` 0 has no steps. `snap` off lets a drag move freely (the keys still step). |
| `unit`, `valueFormat`, `showSign` | `number` or `time` (hours as hh:mm); a + before positive values. |
| `labels`, `log` | Named stops; a logarithmic scale. |
| `limitMin`, `limitMax` | No thumb goes past them; shaded. |
| `softMin`, `softMax`, `softMinMessage`, `softMaxMessage` | Striped in warning colour; sending past them asks first. |
| `thumbs`, `gap`, `meet` | Each thumb's label, caption, colour, fixed, min and max; the least gap; push or stop. |
| `fill`, `origin`, `fillStyle` | `start`, `origin` (from `origin`, for a bias), `between` or `none`; solid or a gradient. |
| `bands`, `bandFill` | Coloured stretches of the track (`from`, `to`, `color`); the fill takes the colour of the band it ends in. |
| `pv` | The actual value's mark. |
| `ticks`, `majorTicks`, `minorTicks`, `tickLabels` | Below, above, both or none (right and left when upright); labelled ticks every so much (0 chooses), small ones; the labels thin out when crowded, keeping the ends. |
| `tooltip` | While dragging (`drag`), also when pointed at or focused (`hover`), `always`, `never`. Two close thumbs share one. |
| `buttons`, `valueBox` | - and + at the ends (held, they repeat faster, then go large steps); a box per thumb to type in. |
| `orientation`, `reverse` | Across or upright; high at the left (or the top). |
| `lock`, `relock`, `locked` | An operator lock: tap the padlock to adjust; it locks again after `relock` seconds untouched. `locked` is written, and a script can set it. |
| `tone`, `color` | The accent: a theme colour, or any colour. |
| `thumbShape`, `track`, `trackEnds`, `size` | `circle`, `square`, `pill`, `bar`, `grip`; `thin`, `medium`, `thick`; round or square ends; `small` 29 px, `medium` 34, `large` 41, `touch` 48. |
| `sends`, `liveRate`, `trackClick` | `release` or `live` (at most `liveRate` writes a second while dragging); a click on the track jumps there or takes a large step toward it. |
| `readOnly`, `enabled`, `reason` | Read-only can be focused and read; disabled greys it and `reason` says why under it. |
| `busy`, `busyOnCommit`, `result`, `resultMessage`, `timeout` | Busy while a script writes it; `result` `success` shows a tick, `error` a cross and `resultMessage`. Busy longer than `timeout` says No answer. |

## Events

| Event | When | Payload |
|---|---|---|
| `onCommit` | A value was sent | `value` (the first thumb's), `values` (every thumb's), `previous`, `how` |

## Keyboard

Each thumb is a Tab stop. Arrows step it (Shift or Page Up/Down a large step); Home and End go to the thumb's own
limits; Enter sends a value past a soft limit; Esc puts back what was sent (mid-drag too). Hold Shift while dragging,
or drag a finger well away from the track, for fine control.
