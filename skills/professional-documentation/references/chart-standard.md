# Charts and analysis

Use a line chart for CPU, memory, storage use/latency, throughput, HTTP response time, request/error rate and availability over time. Use grouped zero-baseline bars for comparable benchmark categories. For capacity projections, distinguish the extrapolation visually and state the forecast model, period, assumptions and uncertainty. Use equivalent units, windows and measurement methods for comparisons.

Document title, labels, units, legend, time range, provenance, counts and relevant statistics. Inspect data collection coverage and explain gaps. For timestamps, supply offsets and specify the display timezone in the axis label. Do not infer percentiles from already averaged values. Separate missing from zero.

The CSV utility provides line and grouped bar charts, plus per-series count, missing count, mean, median and range. Missing values are rejected by default. If permitted explicitly, line series show gaps and the caption states missing counts. Configure the chart with the relevant unit and source rather than generating absent measurements.
