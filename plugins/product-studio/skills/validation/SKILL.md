---
name: validation
description: "Convert assumptions into real-world research and go/no-go criteria. Use during Product Studio planning, not implementation."
---
# Product validation

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft validation` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check validation`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Rank assumptions about desirability, willingness to pay, feasibility and viability. Specify real customer interviews, clickable prototypes, landing page/fake-door with transparent expectations, manual pilot, price test and technical spikes as appropriate. Predefine pass/revise/stop criteria and timeboxes; explain sample limitations. Record real results only when supplied or observed; label unrun tests, synthetic personas and predictions. Include accessibility/usability tasks and AI reliability/security evaluations when applicable. Never contact people, collect personal data, deploy a test or spend money without explicit authorization. When real evidence is absent, recommend conditional readiness and block claims of validation.

## Required sections
- `hypotheses`: H-IDs, assumption, risk, linked feature/decision, test, sample and threshold.
- `experiments`: recruitment, method, tasks, measurement, cost/time, bias and consent.
- `results`: observed results with date/sample/source or explicit not-run status.
- `decision_rules`: pass, revise, stop conditions; unresolved risks and next evidence required.
