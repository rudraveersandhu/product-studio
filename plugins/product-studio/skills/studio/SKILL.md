---
name: studio
description: "Run or resume the complete Product Studio discovery-to-PRD planning workflow for a mobile, SaaS or AI product, with evidence and human decisions."
disable-model-invocation: true
---
# Product Studio orchestrator

User input: $ARGUMENTS

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json`. Use the user's chosen existing project directory or `${CLAUDE_PROJECT_DIR}` by default. Never write to the plugin itself. Use `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "ABSOLUTE_PROJECT_ROOT" COMMAND` for state management. Run `init` only when needed (non-destructive) and `status` every session.

1. On a new project, interview the founder: what are they building or considering, for whom, why, where, mobile/SaaS/AI (may overlap), stage/current assets, budget/time and constraints? Ask no more than 4 questions at once. Do not require answers they do not know. Fill brief.json with actual answers or explicit unknowns. Show the brief and ask for correction if materially ambiguous.
2. Follow the stage order in workflow.json. Run the corresponding specialist by invoking its namespaced skill if available, or read that skill's SKILL.md at `${CLAUDE_PLUGIN_ROOT}/skills/<stage>/SKILL.md` and execute its instructions directly. Never assume a subagent was run. No parallel writes to the workspace. Reuse earlier results; distinguish hypotheses from evidence; no app code.
3. For each stage, run draft/check as described in the specialist. Summarize the result in plain language. Stop to clarify material contradictions instead of making foundational choices for the user. Proceed to the next stage only when check passes and no gate is pending. For a previously complete stage, do not rewrite without cause or request.
4. When status shows a gate pending, run gate G1/G2/G3/G4. Show the exact fingerprint, decisions under approval, recommendation, key risks and evidence gaps. Ask the human for explicit approval of this gate and its conditions. End the response and wait for the user's next turn. If they ask to revise, revise; if they stop, stop. Never interpret "continue" as approval.
5. Only after explicit confirmation for that gate, run `approve G1 --fingerprint CURRENT_HASH --decision approved --confirmation "VERBATIM HUMAN MESSAGE"` (or `--decision conditional --condition "OPEN BLOCKER"`; repeat condition as needed). Do not interpolate raw user text as shell code; safely quote literal arguments. User can also run the command manually. Verify status again. The human approval must concern the shown exact fingerprint; changed content requires a new approval. The CLI's structural checks do not establish factual validity.
6. Continue/resume at the first stale, missing or blocked stage. For optional external Founder Skill analyses use founder-bridge on explicit user request. Founder findings are supplemental and never automatically change the brief, decisions or approvals.
7. At G4, hand over the PRD and workspace inventory, decision log, readiness, remaining tests/risks and suggested next actions. If conditional approvals or missing evidence remain, show the conditions prominently. Do not build, deploy, contact users or spend money. A separate explicit implementation request is needed.

If the user asks for just one stage, use it subject to prerequisites; offer exploratory advice without official output if blocked. If the helper cannot run, report the problem and do not fake state/approval.
