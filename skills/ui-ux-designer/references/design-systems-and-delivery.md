# Design systems and delivery

- Inventory similar patterns and current tokens before introducing a new variant. Keep distinct interactions distinct even if they look similar. Consolidate compatible uses around shared intent and document exceptions where the workflow requires them.
- Name semantic roles for color, type, spacing, and other values that vary across contexts. Specify aliases to base values and how roles resolve across themes. Check actual foreground and background pairs together. Avoid changing global token values to solve a one-off component issue.
- Specify the component's anatomy, allowed variants, states, content limits, layout behavior, and accessibility contract. Include behavior for combined states when precedence matters. Give a use example and a known misuse if they resolve ambiguity.
- For existing products, map old usage to the proposed design, preserve compatible behavior, and record migration risks, exceptions, and regression checks. Make breaking changes and their migration steps explicit.
- In handoff, link the source and identify version, scope, acceptance checks, unresolved dependencies, and owners where known. Separate design decisions from implementation suggestions. Verify with representative content, states, input methods, and viewport or device sizes once a runtime is available.

## Work within the existing stack

- Trace one affected screen from entry point to component, state, and data source. Identify theme ownership, breakpoints and metrics, build or preview command, and existing tests. Map design choices to current components and APIs. Add a scoped variant or compose primitives when the library lacks a fit. Treat a library, dependency, framework, or architecture change as a separate decision.
- For web, inspect computed layout, native semantics, and browser behavior. For native or cross-platform apps, use the project’s simulator, emulator, device, or preview and check platform scaling, safe areas, and navigation. For images or specs, identify the interactions that must later be tested in a runtime.
- Use [Atomic Design](https://atomicdesign.bradfrost.com/chapter-2/) to reason about primitives, compositions, templates, and concrete screen states. Match the repository’s actual boundaries and naming. Adapt [token roles](../assets/design-tokens.yaml) and [component patterns](../assets/component-patterns.md) for the handoff when the project needs a starting point.
