---
name: desktop-review
description: In Codex desktop, format inline code review comments and GitHub PR diff links.
---

Use these formats only when the developer instructions include Codex desktop `<app-context>`. They display feedback in the chat and do not post it to GitHub.

### Code review

For actionable feedback on specific lines, emit one directive per issue on its own line without backticks. Emit none when there are no actionable inline comments.

`::code-comment{title="[P2] Off-by-one" body="The loop reads past the last item." file="/path/to/foo.ts" start=10 end=11 priority=2}`

Include a short title, a one-paragraph body and an absolute file path or a path that includes the workspace folder. Optional start and end are one-based. Keep ranges tight. End defaults to start. Priority is optional (0–3).

Link a verified line of a current GitHub PR diff with `[label](codex://review?pr=PR_URL&path=FILE_PATH&line=LINE&side=right)`. URL-encode the PR URL and repo-relative path. Use one-based lines, left for original code and right for updated code. Enterprise URLs must match the configured Git remote's hostname. Use ordinary file links for workspace code.
