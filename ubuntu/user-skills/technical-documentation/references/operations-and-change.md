# Operational procedures and change documentation

Use for installation/deployment guides, SOPs, runbooks, troubleshooting, migration, backups, disaster recovery, and infrastructure/security changes.

## Procedure essentials

- State purpose, applicable systems/environments, impact, prerequisites, authorization boundary, and maintenance window if relevant.
- Distinguish read-only checks from changes. Do not imply that writing a runbook authorizes execution.
- Give commands with safe quoting, required privileges, target context, and expected output. Do not use placeholders that could be mistaken for real credentials or hosts.
- For risky steps, define pre-change backup/snapshot scope and location, integrity/restore evidence, stop conditions, validation, rollback trigger, and rollback procedure. Do not call a backup recoverable unless restore evidence supports it.
- Use explicit sequence, decision points, and failure branches. State what not to retry automatically where repetition may worsen impact.
- For security guidance, identify trust boundaries, exposure, identity, permissions, secrets handling, and residual risk. Do not prescribe weakening controls as a shortcut.
- For migration, cover source-of-truth, data freshness, freeze/sync strategy, DNS or endpoint transition, validation, rollback, and owner approvals. Never overwrite newer data with an older snapshot without explicit direction.
- For backup/DR, separate backup creation, retention, isolation, integrity checks, and tested restore. Report measured RPO/RTO separately from targets.

## Verification

Provide observable success criteria: service state, HTTP response/content, logs, monitoring freshness, checksum, query, or user workflow. Include expected values only when verified or defined as acceptance criteria. Record actual test timestamps, results, and deviations.
