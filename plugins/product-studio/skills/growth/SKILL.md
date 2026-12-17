---
name: growth
description: "Define acquisition, activation, retention, monetization and experiment metrics. Use during Product Studio planning, not implementation."
---
# Growth and go-to-market

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft growth` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check growth`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Start with the chosen positioning, segment, core loop and paywall. Define activation as a valuable action. Design funnel events and cohort windows; distinguish installations, active users, trials and paying accounts. Select two or three channels with test budget and pass/fail criteria; include organic and founder-led methods if suitable. Model retention from repeated value, not spam. Use opt-in messaging and easy opt-out; no fabricated urgency or review manipulation. Propose metric instrumentation and operational handoff, not actual outreach or ad spending.

## Required sections
- `funnel`: audience/channel, events, conversion denominators, windows and targets versus observed baseline.
- `channels`: prioritized channels with offer, audience fit, cost hypothesis, experiment and stop rule.
- `retention`: repeat-use loop, value triggers, consent, churn reasons and reactivation principles.
- `launch`: prelaunch, launch and postlaunch milestones, owners, resource limits and measurement.
