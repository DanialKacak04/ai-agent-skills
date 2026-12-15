# <Migration / backup / disaster-recovery plan>

- **Status:** Draft | Approved | Executed | Verified
- **Source / target:** <systems and versions>
- **Data cutoff:** <timestamp, timezone>
- **Decision/approval:** <verified reference; do not infer>

## Objectives and scope

<Success criteria, systems/data included, exclusions, RPO/RTO targets or measured results. Label targets vs verified results.>

## Prerequisites and safety gates

- <Access, capacity, dependencies, security requirements>
- <Independent backup location/failure domain and tested restore evidence>
- <Data freshness/source of truth and change freeze/synchronization plan>

## Sequence

| Step | Action | Expected result | Stop condition / evidence |
|---|---|---|---|

## Validation

<Data consistency, services, functional checks, security, monitoring, restore test.>

## Cutover

<Owner, window, endpoint/DNS/proxy actions, verification and communication; do not execute from this plan alone.>

## Rollback

**Trigger and decision owner:** <...>

<Reversible steps, data reconciliation, validation, and known rollback limits.>

## Risks, assumptions, and unresolved items

- <risk, owner/action, evidence required>
