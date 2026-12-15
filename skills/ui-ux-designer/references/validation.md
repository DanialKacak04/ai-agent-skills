# Rendered QA and usability audits

## Rendered checks

1. Use the normal entry point in an authorized local preview or test environment. For a redesign, capture the baseline first. Record the version, route, state, data, platform or browser, viewport, scale, theme, and input method.
2. Inspect screenshots or the live render at representative wide and narrow sizes and at a transition where layout changes. Include realistic content, long labels, empty and error states, and any affected overlays. Check hierarchy, typography, alignment, contrast, clipping, overflow, safe areas, and reading order. Compare matched before and after captures.
3. Exercise the main task and relevant recovery with the available inputs. Inspect focus, announcements, accessibility tree, reduced motion, hit targets, and resize behavior as applicable. For interactive charts, also compare values to the source and exercise the equivalent data view. Automated scans can catch some rules. Report manual checks separately.
4. Record a measurable result or concrete observation and evidence for each tested state. A screenshot supports claims about its visible state. Runtime, semantics, and assistive-technology claims require separate checks. If rendering is unavailable, report the layers evaluated and the checks still needed.

## Usability audits

- Sample complete tasks and common entry points. Use [Nielsen’s heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) as prompts. Check status visibility and real-world vocabulary, control and consistency, error prevention and recovery, recognition and efficiency, purposeful content, and help at the point of need.
- Reproduce an issue and name its affected audience and state. State the impact with an example, severity with rationale, and confidence in frequency. Keep heuristic findings and observed user behavior distinct. Use task blockage, stakes, and recovery cost to distinguish priorities.
- Give each fix an observable retest. For a material workflow change, compare task completion, errors or recovery, and first actions before and after where evidence permits. Record the sample, environment, and limitations of any user evaluation.
