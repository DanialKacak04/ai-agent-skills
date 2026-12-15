---
name: technical-documentation
description: Create, review, or maintain evidence-based technical documentation for software, infrastructure, security, operations, and project handover. Use when producing or updating engineering documentation; do not use as authorization to perform the underlying system change.
metadata:
  short-description: Evidence-based enterprise technical documentation
---

# Technical Documentation

Produce concise, maintainable documentation that lets engineers understand a system, complete a task safely, verify results, and resume work later. Apply the Diátaxis framework and docs-as-code practices without forcing every artifact into one template.

## Workflow

1. Inspect existing docs, repository conventions, and relevant source/configuration/log/test evidence. Update the best existing document; create a new one only when the information has a distinct purpose or audience.
2. Choose the document form by reader need. Read [document-selection.md](references/document-selection.md) when selecting or structuring a document type.
3. Ground claims in evidence. Read [evidence-and-reporting.md](references/evidence-and-reporting.md) for audits, benchmarks, incident analysis, or any document with findings.
4. For operational instructions, read [operations-and-change.md](references/operations-and-change.md). For architecture or ADRs, read [architecture-and-decisions.md](references/architecture-and-decisions.md). For postmortems, read [incident-postmortems.md](references/incident-postmortems.md).
5. Use only the relevant starter in [assets/templates/](assets/templates/), adapting or omitting sections that do not apply.
6. Validate Markdown, internal links, dates, units, version references, and consistency with source evidence using [docs-as-code.md](references/docs-as-code.md). Record blockers, unverified items, and concrete next actions.

## Required practice

- Distinguish verified facts, assumptions, recommendations, and unknowns. Never invent measurements, successful checks, commands, ownership, or timelines.
- Include affected system/environment and exact timestamp with timezone when operationally relevant. Keep raw evidence in its original timezone and state the presentation timezone.
- Redact secrets and personal data. A file path may identify a credential location; never copy credential contents into docs.
- Include prerequisites, expected results, risks, verification, and rollback when documenting a change procedure. Documentation never grants permission to execute it.
- Prefer clear headings, concrete verbs, units, relative links, and Mermaid diagrams when they materially clarify architecture or workflow.
- Keep project continuity concise: latest verified state, decisions, open tasks, blockers, and next safe action; link to detailed evidence instead of duplicating it.
