# Source format

Use UTF-8 JSON. Start from [source.json](../assets/templates/technical-report/source.json). Formal document prose fields are single lines. A block of type `paragraph` represents one paragraph. Ordinary inline Markdown formatting is rendered as literal text in Word and PDF. The supported shared inline syntax is `[label](#stable-id)`.

| Field | Values |
| --- | --- |
| `metadata` | Title, ID, version, classification, status, created and updated ISO dates. Optional project, organization, author, reviewer, approver and timezone. |
| `page_total` | Optional boolean. Adds a total to the Arabic-numbered PDF footer. |
| `approvals` | Optional array of supplied approval records with role, name, decision, ISO date and record locator. |
| `sample` | Boolean. Set true for all synthetic reports. The cover and running identity identify the sample. |
| `revisions` | Array of version, date and change triples. |
| `evidence` | Objects with `id`, `title`, `source`, `locator` and ISO `timestamp` with UTC offset. Include version and exact locator details in the human-readable source or locator. |
| `sections` | Ordered objects with stable `id`, `title`, `blocks` and optional `level` from 1 to 4, `appendix` and `landscape`. Use appendix and landscape on level 1 headings. |
| `blocks` | Paragraph with `text`, finding with `text`, `state` and optional array `evidence`, table with `id`, `caption`, `columns` and `rows`, or figure with `id`, `caption`, `alt` and path `file`. |
| `glossary`, `abbreviations` | Arrays of term and meaning pairs. |
| `index` | Objects with `term` and array `targets` pointing to heading, table or figure IDs. |

Use lowercase stable IDs beginning with a letter, followed by lowercase letters, digits or hyphens. Reserve `cover`, `contents`, `control`, `figures`, `tables`, `appendices`, `references`, `abbreviations`, `glossary` and `subject-index` for generated sections. Use `verified`, `assumption`, `recommendation`, or `unverified` for findings. Supported document statuses are Draft, Under Review, Approved, Final and Archived. Approved requires a named approver supplied by the project.

Use relative PNG or JPEG paths within the source directory. For portability, retain vector masters outside the rendered document and embed a resolution-checked raster copy. Inspect every generated figure and accompanying media file for sensitive information. Reference locators are printed as provenance; package any shareable evidence requested by the recipient separately.

The project index inventory is a separate JSON array. Each entry contains `path` relative to the docs root, `title`, `description`, `status`, `updated` ISO date, optional `tags` and optional `related` paths that identify other inventory entries.
