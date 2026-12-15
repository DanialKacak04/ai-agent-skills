# Selecting a report structure

For comprehensive reports, select the relevant sections in the following order. Render the cover, document control, revision history, contents, figure/table lists, appendix index, numbered references, glossary, abbreviation list and subject index from their source fields. Include approval as a supplied record or leave it pending in document control. The current renderer places the contents before document control and abbreviations with the back matter.

1. Front matter for identity, revision and navigation.
2. Executive summary, introduction, objectives and scope.
3. System environment, architecture and methodology.
4. Findings, test results, data analysis and risk assessment.
5. Recommendations, implementation plan, verification and validation, and conclusion.
6. Appendices, references and term indexes.

| Requested document | Useful sections or template |
| --- | --- |
| Technical report, feasibility study, proposal | [Technical report](../assets/templates/technical-report/report.md). Add options, evaluation criteria, constraints, cost assumptions and decision required. |
| Engineering lab report | [Lab report](../assets/templates/lab-report/report.md). Include apparatus, method, uncertainty and comparison criteria. |
| Infrastructure audit, security or vulnerability assessment | [Infrastructure audit](../assets/templates/infrastructure-audit/report.md) or [security audit](../assets/templates/security-audit/report.md). State authorized scope, evidence, severity rationale and remediation verification. |
| System or network architecture, hardware or software inventory | Use context and boundaries, component/flow diagrams and inventories with version, role, owner, environment and source. |
| Deployment, installation, SOP, troubleshooting | [Runbook](../assets/templates/runbook/document.md). Include permissions, prechecks, expected output, stop conditions, rollback and recovery verification. |
| Incident report, root-cause analysis | [Incident](../assets/templates/incident-report/report.md). Preserve original incident timestamps. |
| Performance benchmark, capacity plan | [Benchmark](../assets/templates/benchmark-report/report.md). Include controlled variables, sample counts, statistics and projection assumptions. |
| Migration, backup, disaster recovery | [Migration](../assets/templates/migration-report/report.md). Include dependency order, cutover gates, rollback, restore tests and evidence for stated recovery objectives. |
| ADR | [ADR](../assets/templates/adr/document.md). Record a single significant decision. |
| Project handover, knowledge base | [Handover](../assets/templates/handover/document.md). Provide stable links to state, decisions and procedures. |
| UAT, test plan or results | Include acceptance criteria, cases, versions, environment, expected/observed outcomes, evidence and disposition. |
| Software/API documentation, README or changelog | Use task and reference pages as needed. Include setup, real examples, interfaces, expected responses, errors, and date/version-scoped changes. |
