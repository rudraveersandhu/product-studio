# Feature architecture and prioritization

> Fictional demonstration only. Authored planning fixture, not generated through a live Claude session. No customer research or actual founder approval.

**Readiness: conditional.**

## Features

### F-001 — Create and edit a weekly plan in under three minutes.

*hypothesis · confidence: low*

- **Priority:** must
- **Story:** As a freelancer, I can define three weekly priorities.
- **Job:** Start the week with clarity
- **Outcome:** first_plan_saved
- **Evidence ids:** D-001; H-001
- **Dependencies:** None
- **Effort:** 2-4 developer days (estimate)
- **Acceptance:** Given an empty week, when I add a priority and save, then it appears on the selected week.; Given an existing plan, changes persist after reopening; duplicate submission does not create a second plan.
- **Exclusions:** Calendar sync
- **Release:** MVP

### F-002 — Complete a weekly review and carry unfinished tasks into the next week manually.

*hypothesis · confidence: low*

- **Priority:** must
- **Story:** As a freelancer, I can close my week and choose what carries forward.
- **Job:** Reflect and reset
- **Outcome:** weekly_review_completed
- **Evidence ids:** D-001; H-002
- **Dependencies:** F-001
- **Effort:** 2-3 developer days (estimate)
- **Acceptance:** Review records completed and unfinished items.; No unfinished item carries over without a deliberate selection.
- **Exclusions:** Automatic task scheduling
- **Release:** MVP

### F-003 — Try an optional paid archive of previous weekly plans.

*hypothesis · confidence: low*

- **Priority:** should
- **Story:** As a repeat user, I want access to a longer review history.
- **Job:** Reflect over time
- **Outcome:** paid_trial_started
- **Evidence ids:** H-003
- **Dependencies:** F-001; F-002
- **Effort:** 4-6 developer days plus billing validation (estimate)
- **Acceptance:** Free users can view the current and previous week.; Paid entitlement unlocks older plans; cancellation never deletes historical data.; No billing launch until the actual platform policy and entitlement tests pass.
- **Exclusions:** Advertising; AI credits
- **Release:** after price test

### F-004 — Offer optional AI suggestions without autonomous scheduling.

*hypothesis · confidence: low*

- **Priority:** not-now
- **Story:** As a user, I may ask for an alternative weekly structure.
- **Job:** Reduce planning friction
- **Outcome:** suggestion_accepted
- **Evidence ids:** H-004
- **Dependencies:** F-001; F-002; H-004
- **Effort:** unknown; technical spike required
- **Acceptance:** Suggestion is labeled AI-generated; user must review and accept/edit.; Untrusted text cannot trigger tools, billing or calendar writes.
- **Exclusions:** Autonomous actions; Calendar writes
- **Release:** post-MVP only

## Scoring

### R-001 — Do not publish RICE rankings without consistent reach, impact, confidence and effort data.

*unknown · confidence: low*

- **Formula:** reach × impact × confidence / effort
- **Reach window:** 30 days
- **Effort unit:** developer days
- **Values:** {"F-001": "unknown", "F-002": "unknown", "F-003": "unknown", "F-004": "unknown"}
- **Must exception:** F-001 and F-002 form the minimum end-to-end loop.

## Mvp

### R-002 — MVP = create weekly plan and perform review; price test is a follow-up.

*synthetic · confidence: low*

- **Included:** F-001; F-002
- **Excluded:** F-003; F-004; team accounts; calendar integration
- **Release acceptance:** Both core tasks work offline and satisfy feature acceptance tests; validation remains a pre-build condition.
- **Source IDs:** DEMO

## Roadmap

### R-003 — Prototype first; consider paid archive after price evidence and AI only once core retention succeeds.

*hypothesis · confidence: low*

- **Phases:** [{"phase": "prototype", "features": ["F-001", "F-002"]}, {"phase": "pricing test", "features": ["F-003"]}, {"phase": "technical spike", "features": ["F-004"]}]
- **Gate:** Pass H-001 and H-002 before expanding.

## Risks

Reach and effort are estimates; MVP value not established.
