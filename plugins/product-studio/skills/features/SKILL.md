---
name: features
description: "Define a traceable feature set, MVP and roadmap. Use during Product Studio planning, not implementation."
---
# Feature architecture and prioritization

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft features` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check features`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Build an inventory around jobs and user journeys. Each feature must identify the segment, problem, outcome metric, acceptance criteria (Given/When/Then), effort and dependencies. Use RICE = reach × impact × confidence / effort only when reach period and effort unit are comparable; confidence is 0–1, effort > 0. Mark unknown inputs as unknown, do not fabricate scores. Security, accessibility, compliance and core-loop necessities may override score with rationale. Use must/should/could/not-now and specify explicit exclusions. Define smallest valuable end-to-end experience, not a pile of screens. Identify dependencies and technical spikes; do not code.

## Required sections
- `features`: stable F-IDs, user story/job, outcome, evidence, dependencies, priority, effort, acceptance tests and exclusions.
- `scoring`: RICE inputs/time window, confidence basis, units, score or unknown; must-have exceptions.
- `mvp`: end-to-end core loop, included F-IDs, exclusions, cut line and release acceptance.
- `roadmap`: post-MVP bets, dependency order, release criteria and sequencing.
