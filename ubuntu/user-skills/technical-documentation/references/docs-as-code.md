# Docs-as-code validation

Treat documentation as maintained project material: inspect repository conventions, edit the source document, preserve history, and review the diff before completion.

## Validation checklist

- Markdown headings are hierarchical; tables and fenced blocks render; code blocks state language when useful.
- Internal relative links resolve from the document's directory; anchors and filenames match. Use stable relative paths within the repository.
- Commands, paths, ports, versions, units, timestamps, environment names, and host references agree across related docs and source evidence.
- Status labels agree across the README, issue/task lists, handover, ADRs, and reports. Historical checkpoints are clearly marked historical when a newer state supersedes them.
- Recommendations are not described as deployed; failed, skipped, blocked, and unverified work is explicit.
- Sensitive values are redacted in text, code, screenshots, metadata, examples, and copied logs.
- Diagrams have useful labels and correspond to verified or explicitly inferred relationships.
- Remove stale boilerplate and empty sections. Avoid duplicate reports; link evidence rather than copying raw logs.

Use existing lint/link-check tools when available. Do not install tooling solely to validate a small document unless requested. A manual check is acceptable; state validation limitations instead of claiming automated checks ran.
