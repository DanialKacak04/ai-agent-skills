# Evidence-based reporting

Use this reference for technical audits, security reviews, root-cause analysis, performance testing, and reports that support an operational decision.

## Evidence labels

- **Verified:** directly supported by inspected source, configuration, command output, logs, monitoring, or a reproducible test. Cite a file path, item/key, command and timestamp, or test artifact.
- **Observed:** a measurement or event recorded under stated conditions; avoid implying it generalizes beyond the sample.
- **Assumption:** a working premise not yet verified; state its effect on the conclusion.
- **Interpretation:** what the evidence suggests; state confidence and plausible alternatives.
- **Recommendation:** proposed future action and expected outcome; do not present as implemented.
- **Unverified / unavailable:** evidence was absent, inaccessible, stale, or insufficient. Never encode missing data as zero or success.

## Reporting method

1. State purpose, scope, exclusions, affected environments, and evidence cutoff.
2. Record software/build versions, configuration source, workload, browser/tool versions, network path, cache state, and other conditions that materially affect comparison.
3. Preserve exact UTC timestamps for raw evidence. Also show the requested local timezone, named and offset (for example MYT, UTC+08:00). Do not infer an exact event time from sparse polling; give the observed interval.
4. Show units, sample counts, failures, timeouts, dropped work, and exclusions next to results. Define each metric and aggregation.
5. Use medians/percentiles only when sample size and sampling method support them. Name the sample size and avoid tail claims from small samples. Do not combine unmatched workloads.
6. Separate backend/server, network, and client/browser effects. Correlation is not proof of a specific function or cause.
7. Rank causes by severity and confidence; tie each to evidence and state what would verify it.
8. Preserve contrary or failed observations. Summarize large raw artifacts by relative path; do not replace or silently edit source evidence.

## Security and privacy

Do not include passwords, API keys/tokens, private keys, session cookies, personal data, or full secret-bearing configuration. Redact values while preserving the field name and enough context to understand the issue. Check screenshots, HAR files, logs, command history, metadata, and embedded links before sharing.
