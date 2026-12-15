---
name: ui-ux-designer
description: Design, redesign, or audit product interfaces and user journeys, including dashboards, charts, mobile and web flows, accessibility, and design systems. Use when the task involves a user-facing design decision or verification.
---

# UI/UX Designer

- Identify the audience, task, decision, evidence, and requested deliverable. Inspect the existing UI, representative content, constraints, and local design conventions. Mark assumptions that affect the outcome and choose the smallest artifact that can test them.
- Trace the main flow and meaningful recovery paths. Show what happens at each step, including changes in layout, input, permissions, or data that affect completion. Justify the hierarchy and component choices with the user's task.
- Implement only when requested. Keep the current framework, dependencies, component library, and unrelated behavior. Reuse local primitives, tokens, and conventions. Check normal entry points and affected behavior before and after changes.
- In a review, connect each finding to a reproducible observation, task impact, fix, and retest. Prioritize by impact, frequency, and recoverability. Label hypotheses and limits.
- If an artifact can run, inspect actual rendered states and exercise the intended interaction. Record the environment, scenarios, and checks performed. Use the [handoff template](assets/handoff-template.md) when someone else will build or verify the design.

## Load references for the task

- [Discovery and structure](references/discovery-and-structure.md) for research, journeys, navigation, and findability.
- [Visual design](references/visual-design.md) for hierarchy, Gestalt, typography, color, and generic interface patterns.
- [Interface and interaction](references/interface-and-interaction.md) for responsive composition, flows, content, and motion.
- [Accessibility](references/accessibility.md) for inclusive design, criteria, and manual evaluation.
- [Design systems and delivery](references/design-systems-and-delivery.md) for tokens, components, migrations, and stack adaptation.
- [Data visualization](references/data-visualization.md) for chart selection, dashboard design, and data integrity.
- [Visual QA and usability audits](references/validation.md) for rendered inspection, regression checks, and prioritized findings.
