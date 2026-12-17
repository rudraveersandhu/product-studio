---
name: architecture
description: "Translate the approved scope into a feasible implementation blueprint. Use during Product Studio planning, not implementation."
---
# Technical architecture

Read `${CLAUDE_PLUGIN_ROOT}/references/protocol.md` and `${CLAUDE_PLUGIN_ROOT}/references/workflow.json` first. Use the project root selected in the current conversation (normally `${CLAUDE_PROJECT_DIR}`); keep outputs in its `product-studio-workspace/`. Do not write application code.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/studio.py" --root "PROJECT_ROOT" status` and follow prerequisite/gate checks. If the requested stage is blocked, show the blocker and return to the orchestrator. Run `draft architecture` with the same prefix to create missing templates only. Read previous stage artifacts and the brief. If revising an earlier stage, explain downstream invalidation and get confirmation before replacing its existing content.

Write the stage's JSON and Markdown pair; follow the protocol and required sections in workflow.json. Use structured claim records and grounded sources; make user choices, assumptions and unknowns explicit. Compare Markdown with JSON for consistency. Run `check architecture`; repair failures, then summarize recommendation, evidence gaps, unresolved decisions and next step. Stop before an approval gate. Only the orchestrator or human may record explicit human approvals.

## Work
Inspect existing repository if present, read-only. Choose architecture based on budget, team, risks and time; compare alternatives rather than defaulting to a favorite stack. Map features to domain modules and interfaces, auth roles, storage, API failure and migration. Mobile: offline/sync, secure storage, push, app permissions, OS support, store release. SaaS: tenancy/isolation, RBAC, billing/webhooks, accessibility, audit and backups. AI: model/provider abstraction, grounding/RAG where warranted, evaluation datasets, prompt injection defense, tool allowlists, human approval before consequential actions, PII minimization, latency and per-request costs. Include threat model and acceptance tests. Explicitly flag unknown regulatory obligations for verification. Do not create application code, infrastructure or secrets.

## Required sections
- `system`: architecture options, selected boundaries, components, stack rationale and diagrams in text.
- `data_api`: entities, permissions, lifecycle, API contracts, validation and integration boundaries.
- `nonfunctional`: security, privacy, accessibility, performance, reliability, observability, recovery and compliance checks.
- `delivery`: vertical slices, task dependencies, estimates/ranges, tests, spikes, migration and release criteria.
- `ai_controls`: if AI product: model selection, evaluation, guardrails, costs, data handling, fallback and human approvals; otherwise not applicable with reason.
