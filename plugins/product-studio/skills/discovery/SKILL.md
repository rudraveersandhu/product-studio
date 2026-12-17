---
name: discovery
description: "Identify the problem, opportunity, target audience and constraints. Use during Product Studio planning, not implementation."
---
# Product discovery

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft discovery` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check discovery`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Interview the founder in small batches, asking what exists, what problem it solves, for whom, what triggers use, what alternatives exist, and what constraints apply. Separate the user's goals from your recommendations. Propose 2–3 candidate segments; define jobs as situation, motivation and desired outcome. Select no segment yet unless user already decided. Define a measurable outcome, not downloads alone. If existing code or designs exist, inspect only relevant files read-only; do not redesign or implement. Identify anti-goals and explicit exclusions.

## Required sections
- `problem`: problem, current workaround, frequency and cost or consequence.
- `segments`: candidate segments, jobs-to-be-done, buyer/user distinction and exclusion.
- `constraints`: platform, geography, budget, time, skills, privacy, accessibility, existing product constraints.
- `success`: north-star outcome, baseline if known, target and time window.
- `assumptions`: riskiest assumptions, consequence if wrong and proposed test.
