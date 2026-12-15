# Data visualization and dashboards

Choose an encoding for the decision the reader must make.

| Decision | Default | Check |
| --- | --- | --- |
| Look up an exact value | KPI with period and comparator, or table | Include units, denominator, and missing-value labels |
| Compare or rank categories | Sorted horizontal bars or dot plot | Use a zero baseline for bars and meaningful order |
| Track change over time | Line chart or aligned small multiples | Use consistent time intervals, explicit gaps, and comparable scales |
| Understand distribution | Histogram or box plot | Document bins, sample size, or summary definitions |
| Inspect a relationship | Scatterplot | State sample, units, and limits on causal interpretation |
| Compare composition | Stacked bars or a table | Use 100% stacks for shares and show denominators, or use grouped bars for precise subgroup comparisons |
| Investigate location | Map when geography affects the decision | Use a rate for relative area comparison and expose exact values elsewhere |

### When another encoding fits

| Encoding | Use when | Misreading to prevent, access, and alternatives |
| --- | --- | --- |
| Area chart | Magnitude over time matters, or additive series form a meaningful total | Use a zero baseline for magnitude and keep gaps. Stacking hides individual trends above the baseline. Label series and offer exact values. Use lines or small multiples for trend comparison. |
| Pie or donut | A few distinct, nonnegative parts make up one meaningful whole | Show the denominator and label shares directly. Thin slices and similar angles are hard to compare. Use a sorted bar chart for precise comparisons and a table for exact values. |
| Heatmap | Patterns matter across a dense matrix, such as incidents by hour and weekday | Label both axes, the color scale, the aggregation, and missing cells. Use a sequential scale for magnitude or a diverging scale around a meaningful midpoint. Offer exact values in a table and expose cells without hover when interactive. Choose a table or small multiples for precise comparisons. |
| Gauge | A single bounded value has meaningful limits or thresholds | Show the value, unit, range, and target in text. Keep scales consistent between gauges and avoid color-only bands. Use a bullet chart for compact target comparison or a KPI with a comparator for exact lookup. |
| Status indicator | The reader needs to identify a discrete condition and act | Pair a named state and affected object with shape or icon and optional color. Distinguish stale, unknown, and healthy. Use a prioritized alert list for multiple active issues or a time series when history matters. |
| Network or relationship diagram | Dependencies, paths, or named connections are the task | Label edge meaning and direction. State what size and position represent, since visual proximity and centrality can imply unsupported importance. Provide a searchable relationship list or table with equivalent links. Use a tree for a hierarchy or an adjacency matrix for dense comparisons. |

- Define the metric, source, aggregation, period, timezone, unit, precision, freshness, and relevant filters. Distinguish missing, partial, delayed, and zero values. Do not connect missing intervals as observations. Label estimates and uncertainty where they affect decisions.
- Check plotted values and calculations against source rows. Name the denominator for rates and the baseline for change. Label percentage-point and relative-percent changes explicitly. Reconcile totals and compare equivalent periods, definitions, and populations. Keep enough precision for decisions while avoiding false precision.
- Start bars at zero. A line chart can use a narrower stated domain for comparison of variation. Prefer aligned panels to dual axes. If a log scale is necessary, label it and account for nonpositive values. Preserve comparable domains when readers compare panels. Avoid 3D and area distortion.
- Use stable series labels, readable scales, and direct labels where practical. Pair color with shape, line style, or text. Offer equivalent data as a usable table or summary, including unavailable values. Expose interactive values by keyboard and touch as well as pointer. Test contrast, reading order, disabled animation, and focus. See [W3C on complex images](https://www.w3.org/WAI/tutorials/images/complex/).
- For dashboards, start from the operator’s next decision. Surface active exceptions, scope, freshness, and the most actionable signals before secondary history. Provide a path from status to diagnosis or action. Use explicit labels for acknowledging alerts and distinguish acknowledgement from resolution.
- Define filter scope and default range, refresh behavior, loading, empty, partial, degraded, stale, and permission states. Preserve focus and user context on refresh. Check that aggregation and timestamps remain clear after changes and that trend, status, and exact values survive a narrow layout.
