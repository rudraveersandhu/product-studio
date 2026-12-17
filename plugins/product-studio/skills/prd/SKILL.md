---
name: prd
description: "Compile a coherent build-ready or conditional requirements document. Use during Product Studio planning, not implementation."
---
# PRD and development handoff

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft prd` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check prd`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Read all prior approved artifacts. Reconcile conflicting scope, tiers, feature IDs, terminology, API/security requirements and metrics. Never invent missing decisions or quietly expand scope. Present executive summary, non-goals, functional and non-functional requirements, acceptance criteria, edge cases, data/contracts, measurement plan, rollout, dependencies, risks and decision history. Provide a development handoff in ordered vertical slices with acceptance tests and explicit not-in-scope list. Cross-reference actual artifact IDs and sources; link hypotheses to planned tests. If G3 permits conditional planning, keep the PRD conditional and identify blockers to real implementation or launch. G4 approves the document only, not coding, deployment or external spending.

## Required sections
- `summary`: vision, target segment, positioning, evidence status and objectives.
- `requirements`: F-ID, user story, acceptance criteria, dependency, priority, screen/J-ID, owner and release.
- `experience`: journeys/screens/design system, key states, accessibility and entitlements.
- `business`: pricing, models, assumptions, metrics, launch and validation conditions.
- `implementation`: architecture, interfaces, testing, risks, milestones and dependencies.
- `traceability`: mapping from problem/evidence to features, screens, metrics, tests, approvals and unresolved decisions.
- `readiness`: ready, conditional, or not-ready; reasons, blockers and exact next actions.
