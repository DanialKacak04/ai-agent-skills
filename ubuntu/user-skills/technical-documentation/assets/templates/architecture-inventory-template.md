# <System architecture / infrastructure inventory / network topology>

- **Status:** <verified / partial / proposed>
- **As of:** <YYYY-MM-DD HH:MM UTC; local timezone if relevant>
- **Scope:** <systems, environments, boundaries>
- **Evidence:** <relative links to source inventory/configuration>

## Purpose and boundaries

<What the system does, and what is outside this document.>

## Components

| Component | Environment/location | Responsibility | Interfaces/dependencies | Version/as-of | Evidence/status |
|---|---|---|---|---|---|
| <name> | <where> | <role> | <ports/protocols/dependencies> | <version> | <link; verified or unknown> |

## Relationships

```mermaid
flowchart LR
  A[<verified component>] -->|<protocol / data>| B[<verified component>]
```

<Mark inferred, planned, or unverified relationships in both diagram and text.>

## Data and trust boundaries

<Authentication, sensitive data flows, reverse proxies, firewall or network boundaries; include only verified facts.>

## Failure domains and recovery

<Dependencies, single points of failure, recovery path, backup/restore evidence or explicit gap.>

## Unknowns and follow-up

| Question or gap | Why it matters | Evidence needed | Owner/status |
|---|---|---|---|
