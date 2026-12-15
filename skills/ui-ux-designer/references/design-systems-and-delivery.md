# Design systems and delivery

- Inventory similar patterns and current tokens before introducing a new variant. Keep distinct interactions distinct even if they look similar. Consolidate compatible uses around shared intent and document exceptions where the workflow requires them.
- Name semantic roles for color, type, spacing, and other values that vary across contexts. Specify aliases to base values and how roles resolve across themes. Check actual foreground and background pairs together. Avoid changing global token values to solve a one-off component issue.
- Specify the component's anatomy, allowed variants, states, content limits, layout behavior, and accessibility contract. Include behavior for combined states when precedence matters. Give a use example and a known misuse if they resolve ambiguity.
- For existing products, map old usage to the proposed design, preserve compatible behavior, and record migration risks, exceptions, and regression checks. Make breaking changes and their migration steps explicit.
- In handoff, link the source and identify version, scope, acceptance checks, unresolved dependencies, and owners where known. Separate design decisions from implementation suggestions. Verify with representative content, states, input methods, and viewport or device sizes once a runtime is available.
