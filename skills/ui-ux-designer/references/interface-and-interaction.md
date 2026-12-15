# Interface and interaction

- Make the next action discoverable through hierarchy, proximity, labels, and placement. Use real or representative content to judge emphasis and density. Reserve decorative visuals for cases where they add meaning or support the requested design direction.
- Define layout changes from content and task constraints. Specify ordering, wrapping, overflow, and sticky behavior at narrow and wide widths. Try long content and zoom. Preserve essential actions across sizes and use native platform conventions where relevant.
- For each important step, define its trigger, preconditions, visible response, recovery action, and next destination. Cover applicable initial, loading, empty, error, success, offline, restricted, and partial-data states.
- For forms and submissions, define when validation runs, where errors appear, what values persist, and how the interface handles retries or repeated actions. Make irreversible actions identifiable and use a confirmation or recovery path proportional to the consequence.
- Write labels with concrete verbs and recognizable objects. Errors should identify the affected field or action, describe what can be corrected, and explain how to proceed. Distinguish an empty result from missing permissions or failed data.
- Prototype at the fidelity needed for the decision. Use a sketch for hierarchy, a clickable path for navigation, and a small interactive sample for state, focus, or layout behavior. For visual checks, identify the actual artifact and viewport inspected.

## Responsive design and motion

- Introduce a layout transition where the content stops fitting. On narrow screens, preserve task order and define what wraps, stacks, scrolls, or moves to disclosure. Use the [layout blueprints](../assets/layout-blueprints.md) for flows or page structure. Account for safe areas, virtual keyboards, zoom or text scaling, localization, and both touch and pointer where applicable.
- Define motion by purpose: feedback, continuity, or orientation. Specify trigger, start and end states, duration or platform default, interruption, and reduced-motion behavior. Keep the final result and status usable with motion reduced or disabled. Avoid delays that block action and make transient feedback discoverable again when needed.
- Borrow adaptive layouts and motion patterns from [Material Design](https://m3.material.io/) and native conventions such as text scaling, safe areas, and navigation from [Apple HIG](https://developer.apple.com/design/human-interface-guidelines). Apply the principles that fit the product and target platform. Use the existing visual system.
