# Component patterns

| Pattern | Parts and behavior | Accessibility and acceptance |
| --- | --- | --- |
| Filtered result list | Named filters, result count, applied-filter controls, separate zero-result and failed-load states | Reset only applied filters and keep focus predictable. Expose a changed count without repeating every row |
| Confirmation dialog | Title, consequence, safe exit, explicit action label, pending and failure states | Provide an accessible name and focus handling. Returning focus and preventing duplicate activation are testable |
| Status and alert | Plain-language status, time, affected object, next action | Pair color with text. Use an announcement appropriate to urgency and keep essential messages available |
| Data panel | Title, units and period, chart or table, freshness, optional drill-down | Provide equivalent values and operable controls through keyboard and touch. Retain context when data refreshes |

When adapting a pattern, specify its variants, state transitions, long-content behavior, and the shared component or token it uses.
