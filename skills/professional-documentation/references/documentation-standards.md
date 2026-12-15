# Documentation standards

Establish the reader, purpose, decision or task, prerequisites, and expected next action. State the useful result first. Prefer active verbs, concrete nouns, explicit units, and consistent terminology. Define jargon once for clients, management or auditors. Keep implementation detail in the relevant sections or linked appendices.

| Reader need | Diátaxis form | Authoring rule |
| --- | --- | --- |
| Learn through a guided experience | Tutorial | Use a safe environment, a clear outcome and observable milestones. |
| Complete a job | How-to | Give prerequisites, ordered steps, checks and recovery instructions. |
| Look up supported behaviour | Reference | Use consistent names and describe inputs, outputs, limits, defaults and errors. |
| Understand the system | Explanation | Explain relationships, choices, context and consequences. |

Apply docs-as-code practices by using reviewed source changes, relative links, reproducible exports and a single authority for each finding. Maintain an ADR per significant decision, with status, decision drivers, options, decision, trade-offs and supersession links. For incidents, describe impact, timeline, mechanism and contributing conditions. Record actions with owners, dates and closure evidence when supplied. Treat analysis as blameless.

These practices are informed by [Diátaxis](https://diataxis.fr/), [Google Technical Writing](https://developers.google.com/tech-writing), [Architecture Decision Records](https://adr.github.io/) and [Google SRE postmortem culture](https://sre.google/sre-book/postmortem-culture/).
