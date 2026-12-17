# Technical architecture

> Fictional demonstration only. Authored planning fixture, not generated through a live Claude session. No customer research or actual founder approval.

**Readiness: conditional.**

## System

### A-001 — Prototype local-first; only introduce an authenticated backend if sync or paid archive is validated.

*synthetic · confidence: low*

- **Options:** Local-only app; Managed authenticated backend; Custom service
- **Proposed stack:** Cross-platform mobile UI and local storage; backend choice deferred
- **Diagram:** UI → application service → local repository; optional future sync via authenticated API
- **Reason:** Avoid infrastructure before validating loop.
- **Source IDs:** DEMO

## Data api

### A-002 — Use WeekPlan, Priority and Review entities with versioned local writes.

*hypothesis · confidence: low*

- **Entities:** {"WeekPlan": ["week_start", "id", "version"], "Priority": ["id", "plan_id", "title", "completed"], "Review": ["id", "plan_id", "carryover_ids"]}
- **Permissions:** Local user only in prototype; future server validates ownership
- **Future api:** GET /weeks/{id}; PUT /weeks/{id} (idempotent, version checked)
- **Lifecycle:** Export and user-requested deletion; retention policy to verify

## Nonfunctional

### A-003 — Do not request calendar/contact permissions; support offline use and accessible interaction.

*hypothesis · confidence: low*

- **Threat:** Accidental disclosure in logs and sync misconfiguration
- **Security:** Minimize stored data; no secrets in repo
- **Accessibility:** Screen reader, large text, contrast review
- **Performance:** Proposed save <500ms locally on tested midrange device
- **Recovery:** Draft on failure, clear sync conflict if added
- **Compliance:** Verify current platform rules and privacy law before actual launch

## Delivery

### A-004 — Proposed sequence is prototype and validation, F-001, F-002, then a pricing spike; actual estimates unverified.

*synthetic · confidence: low*

- **Slices:** [{"id": "T-001", "feature": "F-001", "acceptance": "persist and reopen plan"}, {"id": "T-002", "feature": "F-002", "acceptance": "manual carryover only"}, {"id": "T-003", "feature": "F-003", "acceptance": "entitlement and cancellation tests only after H-003"}]
- **Estimates:** F-001 2-4 days; F-002 2-3 days; excludes research, testing and release
- **Release:** No actual implementation authorized.
- **Source IDs:** DEMO

## Ai controls

### A-005 — AI is deferred. If validated, use a bounded suggestion service with no external write tools.

*hypothesis · confidence: low*

- **Linked feature:** F-004
- **Evaluation:** 30 synthetic tasks plus real consented cases after approval
- **Guardrails:** No tools; Treat inputs as untrusted; Validate structured output; Require user acceptance; Abstain when uncertain
- **Data:** Minimal non-sensitive inputs; provider policy and consent to verify
- **Budget:** Per-request token and monthly caps; measure actual model costs
- **Fallback:** Manual plan editing

## Risks

Prototype-only architecture; costs, compliance and device testing unverified.
