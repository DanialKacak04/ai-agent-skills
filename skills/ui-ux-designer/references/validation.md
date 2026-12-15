# Rendered QA and usability audits

## Rendered checks

1. Use the normal entry point in an authorized local preview or test environment. For a redesign, capture the baseline first. Record the version, route, state, data, platform or browser, viewport, scale, theme, and input method.
2. Inspect screenshots or the live render at representative phone, tablet, and desktop sizes and on both sides of affected layout transitions. On tablet, check portrait, landscape, and split view where supported. Verify navigation, overlays, scroll ownership, and targets with touch and available pointer or keyboard input. Include long labels and affected empty and error states. Check hierarchy, typography, alignment, contrast, clipping, overflow, safe areas, and reading order. Compare matched before and after captures.
3. Exercise the main task and relevant recovery with the available inputs. Inspect focus, announcements, accessibility tree, reduced motion, hit targets, and resize behavior as applicable. For interactive charts, also compare values to the source and exercise the equivalent data view. Automated scans can catch some rules. Report manual checks separately.
4. Record a measurable result or concrete observation and evidence for each tested state. A screenshot supports claims about its visible state. Runtime, semantics, and assistive-technology claims require separate checks. If rendering is unavailable, report the layers evaluated and the checks still needed.

## Rendering performance and motion

- Use a profiler or performance recording on representative hardware, or document emulated conditions. Measure first meaningful content and input-to-visible feedback for key clicks, taps, and keystrokes. Check slow loads, long tasks, and dropped frames during scroll or transitions. Record the environment, baseline or budget, and observed timing. Keep lab samples and real-user metrics distinct.
- Inspect late shifts as fonts, images, ads, or results arrive. Track which regions move and whether reading position, focused controls, or intended targets change. Reserve space or use a stable fallback and recheck the same load sequence.
- Check that each animation provides feedback, continuity, or orientation. Remove incidental loops and delays. With reduced motion and during rapid repeated input, verify that the interface acknowledges input promptly, allows interruption where appropriate, and reaches the correct final state. Measure delayed feedback separately from completion of asynchronous work.

## Usability audits

- Sample complete tasks and common entry points. Use [Nielsen’s heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) as prompts. Check status visibility and real-world vocabulary, control and consistency, error prevention and recovery, recognition and efficiency, purposeful content, and help at the point of need.
- Reproduce an issue and name its affected audience and state. State the impact with an example, severity with rationale, and confidence in frequency. Keep heuristic findings and observed user behavior distinct. Use task blockage, stakes, and recovery cost to distinguish priorities.
- Give each fix an observable retest. For a material workflow change, compare task completion, errors or recovery, and first actions before and after where evidence permits. Record the sample, environment, and limitations of any user evaluation.
