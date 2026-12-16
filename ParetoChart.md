# Pareto Chart

**⬇ [Download the Ectobox Perspective Component Suite](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl)**, which includes the Pareto Chart.

Component type: `ectobox.chart.pareto`.

What causes most of it: the reasons ranked largest first, the running total, and the few that make 80% coloured, with
a sentence that says it ("**5 of 14 reasons** make **85%** of the downtime"). Bind it to rows of a name and an amount.
The chart does the ranking, the running total and the Other bar, so the query only groups.

- **The chart does the arithmetic.** It ranks the rows, adds up rows of the same name, and folds the long tail into one
  **Other** bar, always last, so the running total ends at exactly 100% and nothing is quietly dropped.
- **The few that matter, coloured.** The bars that reach the threshold (80% unless you set another) are in the chart's
  first colour and the rest are grey. When no few make most of it (it takes all the bars, or more than half of five or
  more), it says so and colours nothing, rather than pretend a few matter most.
- **Drill in.** Click a bar to see its causes (`mapping.detailColumn`), or click Other to see what it holds. A breadcrumb
  leads back. `drill.path` says where the chart is, and you can bind it to open a level from outside.
- **Before and after.** Give it last week's amounts (`mapping.previousColumn`) and each bar carries a mark at its earlier
  amount; the tooltip says up or down by how much.
- **Live.** When the numbers change, the bars slide to their new places.
- **Fits a phone.** When columns get narrower than 52 px, or a name won't fit in two lines, the bars lie on their side,
  with the names and amounts in columns of their own.

<img width="900" height="491" alt="A Pareto chart of a week's unplanned downtime under the sentence 5 of 14 reasons make 85% of the downtime: blue columns for Jams 268, Changeover 181, Material shortage 117, Waiting for QA 58 and Sensor fault 41, grey columns for Label printer 33, Break ran over 27, Guard door open 21 and Other (6) 40, a mark across each at last week's amount, a running total line rising from 0 through each column's end to 100%, and a dashed line at 80%" src="assets/ParetoChart-1.png" />

## Install

The Pareto Chart comes in the **[Ectobox Perspective Component Suite](PerspectiveComponentSuite.md)**, one module with
all of Ectobox's Perspective controls.

1. Download **`Ectobox-Perspective-Component-Suite-8.3.modl`** from the [latest release](https://github.com/Ectobox/EctoboxIgnitionModules/releases/latest/download/Ectobox-Perspective-Component-Suite-8.3.modl).
2. In the gateway's web interface, open the **Modules** page → **Install or Upgrade a Module** → pick the file (accept
   the Ectobox certificate on first install), and restart the gateway when it asks.
3. Open a project in the Designer. **Pareto Chart** appears in the component palette under the **Ectobox** category,
   with a week of downtime in it.

## Quick start

1. Write a named query that groups. No `ORDER BY`, no `TOP`: the chart ranks and folds.

```sql
SELECT r.Description AS reason,
       SUM(e.DurationSeconds) / 60 AS minutes
FROM Plant.DowntimeEvents e
JOIN Plant.DowntimeReasons r ON r.ID = e.ReasonID
WHERE e.IsPlanned = 0
  AND e.StartTime >= :From AND e.StartTime < :To
GROUP BY r.Description
```

2. Drop a Pareto Chart and bind **`data`** to the query. It finds the columns by their usual names (`reason`, `name`,
   `category`... and `minutes`, `count`, `value`...), or set `mapping.nameColumn` and `mapping.valueColumn`.
3. Say what the bars are in the sentence: `summary.whole` "the downtime", `valueFormat.unit` "min".

### Drilling into causes

Return the level below as a column of its own, and name it in `mapping.detailColumn`. The chart adds up the rows by the
name column; a click on a bar shows that name's rows by the detail column, as a Pareto of their own.

```sql
SELECT r.Category AS category,
       r.Description AS reason,
       SUM(e.DurationSeconds) / 60 AS minutes
FROM ...
GROUP BY r.Category, r.Description
```

```json
"mapping": {"nameColumn": "category", "valueColumn": "minutes", "detailColumn": "reason"}
```

Other opens too: it shows the names it holds. The breadcrumb, Escape and Backspace go back.

<img width="884" height="488" alt="The chart opened into Jams, under the breadcrumb All reasons › Jams: Infeed jam 104, Label applicator 71, Capper 52, Discharge starwheel 28, Accumulation table 13, each with last week's mark, and a tooltip on Label applicator: 71 min, 26% of Jams · 65% so far, Last week 66 min, up 7.6%" src="assets/ParetoChart-2.png" />

Inside a bar the sentence and the tooltip speak of that bar: "26% of Jams".

`drill.path` holds the names clicked into, in order (the Other bar by its label). The chart writes it, and you can set it
or bind it: a Segmented Control can open a level. A name the data no longer has stops the path there, so a stale path
never shows an empty chart. Turn `drill.enabled` off and a click only fires `onBarClick`.

### The week before

Add the earlier amount as a column, by a usual name (`previous`, `prev`) or `mapping.previousColumn`. Each bar gets a
mark across it at its earlier amount, and the tooltip says "Week before 1,838 min, down 30%". Name the period in
`previous.label`.

### Events

```python
# onBarClick: show that reason's events in a table
self.getSibling('Events').props.data = system.db.runNamedQuery(
	'Downtime/EventsFor', {'reason': event.name})
```

| Event | Payload |
|---|---|
| `onBarClick` | `name`, `isOther`, `value`, `previous`, `share` (0 to 1), `cumulative` (the running total after it, 0 to 1), `rank` (1 = the largest), `few` (one of the few that make the threshold), `members` (for Other, the names it holds), `path` (the level it is on). |
| `onDrill` | `path` (where the chart now is; `[]` is the top) and `level`. |

## Settings

| Property | What it does |
|---|---|
| `data` | The rows: a dataset or a list of objects. Rows with the same name are added together. |
| `mapping` | `nameColumn`, `valueColumn`, `previousColumn`, `detailColumn`; blank ones are found by their usual names (the detail column never is). |
| `title` | Optional title. |
| `topN`, `otherLabel` | Bars before Other (8); 0 gives every name a bar. Other is only made when two or more would fold. |
| `threshold` | The cut in percent (80): the dashed line, and the few that reach it. |
| `highlight` | Colour the few and grey the rest. Nothing is coloured when it takes all the bars, or more than half of five or more, to reach the threshold. |
| `scale` | `whole`: one scale where 100% is the whole, so a bar's height is its share and the running total meets the first bar's corner. `fill`: the bars fill the height on a scale of their own, and the running total has its own 0–100% (the spreadsheet look). |
| `axes` | `percent`: one % axis, the amounts printed on the bars. `both`: amounts on one side, % on the other. |
| `orientation` | `auto`, `columns` or `bars` (on their side). |
| `labels` | Amounts on `all` bars, on the `few`, or `none` (the tooltip still has them). |
| `line` | The running total: `show`, `points` (`ends`: each point at a bar's end, starting from 0; `centers`: over each bar's middle), `curve` (`smooth`: a curve through every point that never overshoots one; `straight`: straight lines point to point) and `color` (blank is the text colour). |
| `colors` | `few` and `rest`; blank is the chart palette's first colour and a neutral grey. |
| `previous` | `show` the marks when the data has earlier amounts, and the period's `label`. |
| `summary` | The sentence: `show`, and its words, `item` ("reason"), `items` ("reasons") and `whole` ("the total"). |
| `legend` | `show` the key under the chart. |
| `valueFormat` | `decimals` and the `unit` written after amounts in the tooltip. |
| `drill` | `enabled`, and `path`. |
| `animation` | `enabled`: bars grow in and slide to new places. Off for viewers who ask for reduced motion, and in the Designer. |

## What it does with untidy data

| The data | The chart |
|---|---|
| A value that isn't a number (blank, null, "lots") | Left out, and a note under the chart counts it. Text that is a plain number ("7") counts. |
| A 0 | Left out, and counted in the note. |
| A negative value | Refused: "Can't rank "Rework credit": it is −6. A Pareto chart adds up parts of a whole, so no value can be below 0." |
| The same name twice | Added together. |
| A tie | The rows' own order. |
| One name | One bar and "Only one reason", no running total. |
| No rows, or every value 0 | "Nothing to rank yet", or "Nothing to rank: every reason is 0". |

## Theming

Set these in a theme to change every Pareto Chart: `--ecto-pareto-few`, `--ecto-pareto-rest`, `--ecto-pareto-line`,
`--ecto-pareto-previous`, and `--ecto-pareto-surface` (what the chart sits on; the amounts on the bars are ringed in it,
so the running total passing behind one never cuts through its digits).

## See it working

The [Public Demo](https://proveit.ectobox.com/data/perspective/client/ModuleDemos/charts/pareto) has a playground with every
setting as a knob, the plant's downtime and scrap from named queries, and the untidy data above.
