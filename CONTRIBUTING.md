# Contributing

Thank you for helping improve Product Studio. Contributions to specialist skills, evidence standards, examples and workflow tests are welcome.

1. Open an issue describing a problem, proposed change and how to reproduce it. Avoid sharing private product plans, customer data, secrets or proprietary code.
2. Fork the repository, clone your fork and create a descriptive branch from main.
3. Keep skills focused, use the shared protocol and preserve existing stage IDs and gate behavior unless proposing a migration. Prefer a focused pull request over broad rewriting.
4. Use Python 3.9+ and the standard library for runtime helpers. No hidden network calls, hooks, bundled credentials or pre-approved tools.
5. Run `python3 -m unittest discover -s tests -v` from the repository root. If you have Claude Code, run `claude plugin validate .` and `claude plugin validate ./plugins/product-studio`; see docs/SMOKE_TEST.md for model-level tests.
6. Submit a PR describing changes, test results, known limitations and whether the sample outputs or manifests must be updated. Include screenshots only if useful; redact sensitive information.

## Design rules
- Human approvals must remain explicit. A simulated customer or AI-generated report is not market validation.
- Distinguish observed facts, sourced claims, inferences, hypotheses and unknowns.
- Keep deterministic guardrails testable. Do not describe prompt instructions or local hashes as security boundaries.
- Do not run external actions, write application code or spend money as part of the planning workflow.
- Keep changes compatible with Claude Code's documented plugin format.

By contributing, you agree to license your contributions under this project's MIT license. Confirm that you have the rights to submit them and identify any required attribution.
