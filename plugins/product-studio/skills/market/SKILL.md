---
name: market
description: "Map alternatives, unmet needs and credible demand signals. Use during Product Studio planning, not implementation."
---
# Market and customer research

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft market` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check market`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Research primary product pages, pricing, official store listings and dated reviews if tools are available. Compare 3–8 relevant alternatives; include free/manual/status quo. Separate first-party claims from review observations. Record review sample size/window rather than generalizing. Normalize currencies, plan limits, geography and taxes; mark unavailable. Estimate market size only from transparent sourced inputs; use bottom-up ranges if useful, never invent TAM. Draft non-leading interview questions and recruitment criteria. If browsing is unavailable, identify the exact gaps and research tasks. Optional Founder competitor/consumer output can inform hypotheses; AI personas are not actual buyers.

## Required sections
- `competitors`: direct, indirect, manual and do-nothing alternatives; segment, features, prices, platform, geography, checked date.
- `signals`: observable demand and pain signals, sample and selection limitations.
- `opportunities`: candidate underserved jobs and evidence against each.
- `research_gaps`: unverified claims, search limitations, interview questions and research plan.
