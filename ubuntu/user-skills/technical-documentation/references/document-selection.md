# Document selection and Diátaxis

Use the reader's goal to choose a form. A document can link to another form; avoid mixing tutorial, reference, explanation, and procedure into a single long file.

| Reader need | Diátaxis form | Typical engineering documents |
|---|---|---|
| Learn by completing a guided first task | Tutorial | First install, local development quickstart |
| Complete a known task | How-to | Installation/deployment guide, SOP, troubleshooting runbook, migration or restore procedure |
| Look up exact facts | Reference | README entry points, infrastructure inventory, network topology, configuration/API/port catalog, changelog |
| Understand why/how a system behaves | Explanation | System architecture, design rationale, ADR, incident analysis, performance findings |

Choose a focused artifact for: README/project overview; architecture; infrastructure inventory; network diagram; install/deploy; SOP/runbook; incident/postmortem/RCA; security audit; benchmark/performance report; migration; backup/disaster recovery; ADR; handover; changelog.

## Structure by document type

- **README:** purpose, scope, quick start, prerequisites, links to deeper docs, support/ownership only when verified.
- **Architecture/inventory/topology:** scope and as-of time; boundaries; components and relationships; interfaces, dependencies, data flows; trust boundaries; known unknowns. Use Mermaid when it improves comprehension. Mark inferred links.
- **Install/deploy/SOP/runbook:** when to use; impact; authorization/prerequisites; ordered steps; expected output; verification; failure handling; rollback; escalation.
- **Audit/benchmark/report:** objective/scope; systems and versions; methods and conditions; evidence; results; limitations; recommendations; owners/next steps when known.
- **Migration/backup/DR:** source and target; consistency point; prerequisites; data handling; sequence; validation; cutover/rollback; RPO/RTO only when verified or explicitly proposed; restore-test evidence.
- **Handover:** latest state, completed work, open items, blockers/approvals, evidence links, immediate next action.
- **Changelog:** dated, scoped, factual entries linked to issue/ADR/evidence; do not backfill unknown timestamps.

Do not force a long template onto a small change. Keep separate documents only when readers, lifecycle, or update cadence differ.
