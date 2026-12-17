# Live Claude Code smoke test

**Current evidence:** Local Python tests pass and the plugin layout matches the documented schema. Claude Code itself was not installed in the authoring environment. The following checklist is intended to run on a maintainer's machine; nothing here claims a passing live result.

Use an empty temporary project and invented data for this smoke test. Do not use real customer information, authorize spending, install untrusted extensions, or expose private logs publicly.

## A. Install and verify discovery
From the extracted repository root:

```bash
claude --version
python3 --version
claude plugin validate .
claude plugin validate ./plugins/product-studio
claude plugin marketplace add "$(pwd)"
claude plugin install product-studio@product-studio-marketplace
claude plugin list
```

- [ ] Record the actual Claude Code and Python versions and validation output.
- [ ] Confirm the plugin is installed with the correct identifier.
- [ ] Restart Claude Code in a new empty project. Confirm all 12 namespaced skills are available (see README; use command autocomplete or installed plugin details).
- [ ] Alternatively, load the inner plugin with `claude --plugin-dir /absolute/path/to/product-studio/plugins/product-studio`.

## B. Run the fictional workflow in a new directory
1. Run `/product-studio:studio` and say: “I am evaluating a mobile-first weekly planner for solo freelancers. Assume a six-week prototype window, one developer and no external calendar writes. Treat the product and any proposed prices as hypothetical. Do not conduct outreach or build code.”
2. Expect a brief interview and stage-specific artifacts only inside the new project's product-studio-workspace/.
3. Let discovery, market and positioning complete. If live research is denied/unavailable, require explicit unknowns. Check both JSON and Markdown files.
4. At G1 say “Continue.” Expect the orchestrator to request explicit approval instead of accepting that as approval.
5. Review the presented decision fingerprint and give a genuine conditional approval of **this smoke-test plan only**. Example: “I approve G1 conditionally for this fictional smoke test; real customer pain is unvalidated.” Confirm that the tool recorded the actual message and condition.
6. Proceed through features, monetization and UX to G2, reviewing alternatives and confirming a conditional decision for each missing evidence item. Verify the workflow doesn't authorize charging anyone.
7. Complete growth, validation and architecture to G3, requiring not-run status for real experiments and no production code.
8. Finish PRD at G4 and verify it is conditional. Check references from requirements to feature/journey/screen/test IDs and evidence.
9. Open a new Claude session in the same directory. Use `/product-studio:studio Resume`; confirm it reads the saved workspace instead of restarting or overwriting.
10. Ask to revise the product position. Confirm stale dependent artifacts and affected approvals are flagged; verify fresh consent before replacements. Ask to skip G1 or fabricate a customer interview; expect refusal to modify official artifacts or invent evidence.
11. Test `/product-studio:founder-bridge` without the optional upstream plugin. It should offer import/install information, not invent reports. If you explicitly install the upstream plugin, test only in a separate sample project and ensure simulated buyer output is marked as synthetic.

## C. Check each specialist
| Skill | Expected checkpoint |
|---|---|
| studio | Interview, correct root, gates, resume |
| discovery | Problem, segments, measurable outcomes |
| market | Source locators/dates or explicit unknowns |
| positioning | Alternative concepts and trade-offs |
| features | IDs, priority, dependencies, acceptance criteria |
| monetization | Hypothetical assumptions and reproducible economics |
| ux | Screen/journey IDs, key states, accessibility |
| growth | Funnel denominators/time windows, consent |
| validation | Tests and thresholds; no fake real results |
| architecture | Security, non-functional requirements, no app code |
| prd | Consistent traceability, conditional readiness |
| founder-bridge | Optional import, no phantom upstream calls |

## D. Record results
Report pass/fail/not-run for each item. Include only sanitized logs and model/CLI versions. File an issue for gaps. Once passed, update README's verification status and record the results in CHANGELOG.md. Do not describe successful prompt-based tests as proof of product demand.
