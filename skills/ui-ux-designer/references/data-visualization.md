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

- Define the metric, source, aggregation, period, timezone, unit, precision, freshness, and relevant filters. Distinguish missing, partial, delayed, and zero values. Do not connect missing intervals as observations. Label estimates and uncertainty where they affect decisions.
- Check plotted values and calculations against source rows. Name the denominator for rates and the baseline for change. Label percentage-point and relative-percent changes explicitly. Reconcile totals and compare equivalent periods, definitions, and populations. Keep enough precision for decisions while avoiding false precision.
- Start bars at zero. A line chart can use a narrower stated domain for comparison of variation. Prefer aligned panels to dual axes. If a log scale is necessary, label it and account for nonpositive values. Preserve comparable domains when readers compare panels. Avoid 3D and area distortion.
- Use stable series labels, readable scales, and direct labels where practical. Pair color with shape, line style, or text. Offer equivalent data as a usable table or summary, including unavailable values. Expose interactive values by keyboard and touch as well as pointer. Test contrast, reading order, disabled animation, and focus. See [W3C on complex images](https://www.w3.org/WAI/tutorials/images/complex/).
- For dashboards, start from the operator’s next decision. Surface active exceptions, scope, freshness, and the most actionable signals before secondary history. Provide a path from status to diagnosis or action. Use explicit labels for acknowledging alerts and distinguish acknowledgement from resolution.
- Define filter scope and default range, refresh behavior, loading, empty, partial, degraded, stale, and permission states. Preserve focus and user context on refresh. Check that aggregation and timestamps remain clear after changes and that trend, status, and exact values survive a narrow layout.
