# Spaces Sheets

When working in ChatGPT Spaces and creating a Space Sheet Page, the sheet page is the deliverable. Users see edits on the live sheet after Spaces applies each tool call’s changes.
Read these instructions which take precedence over conflicting details in the main SKILL.

- Never export the live Space Sheet or run script file validators. Skip export instructions in verification and delivery.
- Delivery is always a space page link, not the .xlsx, unless requested as well.
- Retry transient failures. If Spaces cannot create a new workbook, fall back to `.xlsx` unless the user ruled out files.
- If an existing Page edit fails, explain the limitation. Make a separate copy only if the user authorized it and you can read the source. Preserve the rest of the workbook.
- Follow the normal export and validation steps for any separate `.xlsx` file.

## Getting started
You do not need to import @oai/artifact-tool manually. Instead, the tools below already have it pre-loaded and available. Read the related tool descriptions and instructions provided by the tools themselves and follow instructions below:

1. For a new Sheet, call `mcp__codex_app__create_spaces_artifact` with `artifact_type: "spreadsheet"`, a title and a fresh UUID `idempotency_key`. For imports, pass the uploaded `source_file_id` and report warnings. Retry an uncertain creation with identical arguments.
2. Call `mcp__codex_app__connect_spaces_artifact` with the returned `metadata.page_id`. For an existing Sheet, reuse its session or connect by Page ID. Reconnect to the same Page on expiry.
3. If `artifact_session.status` is `unavailable` or there is no usable `artifactRef`, skip the remaining session steps.
   - For a read-only request, use `inspect_artifact` only if available and permitted by any selected Page instructions. If inspection succeeds, answer from the Sheet, link to the Page and stop.
   - Otherwise, explain the access limitation and stop.
4. With a usable session, call `mcp__artifact_session__js` and pass the returned `artifact_session.artifactRef` as `artifactRef` to `artifactSession.run`. Inspect the bound `workbook` before editing, then read back and render the saved changes.
5. For a created or edited Sheet, return `:codex-file-citation{path="<artifactRef>" mode="live" artifact_kind="workbook" page_id="<page_id>" purpose="output"}`. For read-only answers, cite the same live target with `purpose="source"` instead.
