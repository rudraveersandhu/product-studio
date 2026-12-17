---
name: monetization
description: "Compare revenue models, pricing, packaging and financial drivers. Use during Product Studio planning, not implementation."
---
# Monetization and unit economics

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft monetization` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check monetization`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Compare subscription, credits/usage, one-time, commission or B2B licensing as applicable; reject unsuitable models. Map who pays and why they pay repeatedly. Distinguish revenue from gross profit, contribution and cash. Use the bundled economics script on user-provided or clearly hypothetical scenario inputs; never fill missing numerical inputs as facts. Model low/base/high, taxes and platform fees as applicable, refunds, payment processing, support, free-tier and AI inference/retrieval expenses. For B2B model seats/usage and sales/support costs; marketplace model GMV versus take-rate revenue. For mobile verify store billing rules by market and product type before asserting. For AI specify usage caps, cost controls, and heavy-user sensitivity. Avoid dark patterns. Draft actual willingness-to-pay tests; founder panel pricing is only a hypothesis.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/economics.py" "PROJECT_ROOT/product-studio-workspace/economics-input.json"` to calculate scenarios from the schema in `${CLAUDE_PLUGIN_ROOT}/examples/economics-input.json`. Save stdout as economics-output.json only after success; discuss model limitations and copy relevant assumptions and outputs into the monetization stage.

## Required sections
- `models`: at least 3 plausible models with buyer, value metric, price hypotheses, friction and risks.
- `packaging`: free vs paid entitlements, limits, upgrade triggers, cancellation/refund and pricing experiments.
- `economics`: currency, period, assumptions, scenario inputs and outputs, contribution, break-even and cash caveats.
- `recommendation`: preferred model, rationale, alternatives, margin risks and willingness-to-pay tests.
