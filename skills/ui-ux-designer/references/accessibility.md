# Accessibility review

- Identify the target platform and the requested conformance target. For web criteria, use the applicable version and level of [WCAG](https://www.w3.org/TR/WCAG22/) and verify specific claims against the relevant criterion. In native interfaces use platform accessibility APIs and applicable requirements.
- Exercise the task with keyboard or equivalent input. Check order, visible and unobscured focus, access to controls, escape from transient UI, and focus return. Inspect accessible names, roles, states, grouping, and live updates in the available runtime.
- Measure contrast with the actual foreground and background, including relevant states. Check use of color, text resizing and reflow, target size and spacing, alternatives for gestures and motion, and whether error or status cues are perceivable.
- Prefer native semantics and verify the behavior before adding custom roles or interaction. Specify expected focus and announcement behavior for dialogs, validation errors, and asynchronous results.
- Give each finding a reproduction step, user impact, relevant criterion where established, and a retest. Screenshots can support visible observations and flag risks. Confirm semantics and interaction with running software. Automated checks cover only detectable rules. Report the sampled scope and evidence separately from any conformance conclusion.

## Scope and evidence

- In WCAG 2.2 web reviews, tie findings to the relevant perceivable, operable, understandable, or robust criterion and level. Examples at AA include text contrast, reflow, focus visibility and obstruction, and minimum target size with its exceptions. Verify the criterion and exceptions before reporting failure. Record platform-specific behavior separately.
- On a runnable surface, combine automated scans with manual keyboard or equivalent input, zoom or text scaling, reduced motion, accessible-name and role inspection, and task completion with an available screen reader. Score each check as observed pass, observed issue, or not tested, and record the environment. Use [rendered QA](validation.md) to capture comparable evidence.
