---
name: positioning
description: "Choose among differentiated product concepts and articulate the offer. Use during Product Studio planning, not implementation."
---
# Positioning and value proposition

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft positioning` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check positioning`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Generate meaningfully different concepts, not just feature bundles. Compare pain intensity, access to audience, differentiation, repeat value, build/operating effort, trust and monetization feasibility. Treat ranks as judgment with uncertainty; do not present a numeric score as measured truth. Specify the beachhead and who is not served. Write positioning with a credible reason to believe; if lacking proof, state how to acquire it. Offer a clear recommendation and alternatives for G1. Optional Founder board/offer input is advisory, not a decision.

## Required sections
- `concepts`: at least 2 distinct product directions with target, promise, value mechanism, alternatives, risk and cost.
- `comparison`: decision criteria and trade-offs, including disconfirming evidence.
- `recommendation`: proposed direction, rationale, rejected alternatives, unresolved conditions.
- `positioning`: for whom, category, job, differentiated benefit, proof, message and anti-positioning.
