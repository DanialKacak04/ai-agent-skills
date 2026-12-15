# Architecture documentation and ADRs

Use for system architecture, infrastructure/network topology, architectural explanations, and decisions with lasting consequences.

## Architecture documents

Describe system boundary and purpose, components, responsibilities, interfaces, dependencies, data/control flows, trust boundaries, deployment model, and failure domains. Use Mermaid for relationships, sequence, or workflow only when it improves clarity. Label inferred, optional, planned, and unverified edges. Include an as-of timestamp and link detailed inventories rather than duplicating them.

## Architecture Decision Record

Keep one decision per ADR. Use a stable identifier and status: proposed, accepted, superseded, or deprecated. Include:

1. Title and status/date.
2. Context and problem.
3. Decision drivers and constraints.
4. Options considered, including material alternatives.
5. Decision and scope.
6. Consequences, trade-offs, risks, and follow-up actions.
7. Evidence and links to superseded/superseding records.

Record who decided only when verified. Do not rewrite a historical ADR to hide a prior decision; supersede it with a new record. A recommendation is not an accepted decision.
