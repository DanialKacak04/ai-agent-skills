# UI/UX Designer requirement traceability

This matrix maps the thirteen disciplines named in the correction brief. The earlier request available for comparison starts at section 14, so the original section titles, numbering, and any additional subrequirements remain unverified. The baseline is the first draft PR commit, `b76130b`.

**Complete** means the cited source gives actionable guidance for the listed discipline. **Partial** means the source touches the discipline but omits a requested part. **Missing** means the source lacks discipline-specific guidance. These are documentation coverage ratings. Runtime evidence is listed separately.

| Discipline | Baseline | Revised | Source and coverage |
| --- | --- | --- | --- |
| Design principles and Gestalt psychology | Missing | Complete | [Visual design](references/visual-design.md) covers hierarchy, grids, similarity, proximity, continuity, common region, and figure-ground. |
| User experience | Complete | Complete | [Discovery and structure](references/discovery-and-structure.md) covers research evidence, journeys, information architecture, and findability. [Validation](references/validation.md) adds observable audit criteria. |
| Visual design | Partial | Complete | [Visual design](references/visual-design.md) connects density and emphasis to real tasks and addresses generic generated interface patterns. |
| Typography and font pairing | Missing | Complete | [Visual design](references/visual-design.md) covers type roles, pairing, script coverage, fallback, and legibility checks. |
| Color theory and psychology | Partial | Complete | [Visual design](references/visual-design.md) covers palette roles, contextual associations, ordered color, contrast, and redundant status cues. |
| Design systems | Partial | Complete | [Design systems and delivery](references/design-systems-and-delivery.md) covers Atomic Design, migration, stack preservation, and reusable [tokens](assets/design-tokens.yaml) and [components](assets/component-patterns.md). |
| Responsive design | Partial | Complete | [Interface and interaction](references/interface-and-interaction.md) covers content-driven transitions, reading order, safe areas, input, and resizing. It links to [layout blueprints](assets/layout-blueprints.md). |
| Accessibility | Complete | Complete | [Accessibility](references/accessibility.md) covers WCAG, platform behavior, manual and automated checks, and scope limits. |
| Interaction and motion design | Partial | Complete | [Interface and interaction](references/interface-and-interaction.md) covers state, recovery, motion purpose and interruption, and reduced motion, with Material and Apple HIG references. |
| Data visualization | Missing | Complete | [Data visualization](references/data-visualization.md) covers chart selection, scale, units, baselines, missing values, and equivalent data access. |
| Dashboard design | Missing | Complete | [Data visualization](references/data-visualization.md) covers exceptions, freshness, drill-downs, filters, refresh, and degraded states. |
| Visual quality assurance | Partial | Complete | [Validation](references/validation.md) defines rendered evidence, state and viewport sampling, and matched before and after inspection. |
| Usability audits | Partial | Complete | [Validation](references/validation.md) applies Nielsen's heuristics to reproducible findings, severity, confidence, and retests. |

## Synthetic validation

One HTML fixture used six representative flows in headless Chromium. Nine screenshots were inspected at desktop and narrow widths. Assertions covered the specific behaviors below.

| Required scenario | Observed evidence | Remaining limits |
| --- | --- | --- |
| Enterprise infrastructure dashboard | Compared 1100 and 360 px captures. Checked percentage, unavailable data, and keyboard incident disclosure. | Live telemetry, refresh, and real incident response. |
| SaaS web application | Invalid email blocked submission. Valid input showed fixture success and disabled repeat activation. | Service-side permissions, delivery, and failure handling. |
| Mobile application | Checked the 360 px web layout, control height, and pickup confirmation. | Native runtime, hardware touch, platform scaling, and safe areas. |
| E-commerce website | Checked the 360 px layout and USD total for a changed quantity. Out-of-range input showed recovery guidance. | Payment, inventory, shipping rules, and locale coverage. |
| Existing interface redesign | Compared matched screenshots and verified the new reschedule action and retained help control. | Production regressions and observed user outcomes. |
| Accessibility audit | Scoped axe scan detected the seeded missing name and contrast issues. Both cleared after correction. Escape returned focus to the opener. | Screen-reader and other assistive-technology testing, and conformance. |

The skill-creator validator and local resource-link checks passed. The tests exercised one synthetic web fixture in WSL. Fixture sources, dependencies, logs, and screenshots are outside the repository.
