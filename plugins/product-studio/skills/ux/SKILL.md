---
name: ux
description: "Create information architecture, user flows, screen requirements and design language. Use during Product Studio planning, not implementation."
---
# UX and UI strategy

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft ux` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check ux`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Start with the approved core loop and monetization entitlements. Map onboarding to first value, repeat use, conversion, cancellation, recovery, support and deletion. Give each screen a stable ID, route and role; define loading, empty, error, offline, permissions and accessibility states as applicable. Offer 2 distinct visual directions, with semantic colors, type scale, spacing and reusable component requirements; avoid copying proprietary interfaces. Specify mobile thumb reach/safe areas/native patterns, SaaS responsive tables/keyboard workflows, AI uncertain answers/citations/feedback/escalation. Make information hierarchy and microcopy purposeful. Propose prototype scope; no production code or external design publishing.

## Required sections
- `journeys`: J-IDs, persona, trigger, steps, F-IDs, success, failure, recovery and handoff.
- `screens`: S-IDs, route/role, goal, content, interactions, states, F-IDs and accessibility.
- `design_system`: visual direction options, tokens, typography, spacing, components, accessible contrast and original assets.
- `prototype`: core flows to prototype, test tasks, usability criteria and design decision rationale.
