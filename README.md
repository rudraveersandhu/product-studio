# Product Studio

<img src="plugins/product-studio/.claude-plugin/icon.png" alt="Product Studio logo" width="112" />

**Decide what to build before you write the code.**

Product Studio is an independent, open-source product planning plugin for Claude Code. It turns a raw product idea into a structured, evidence-aware blueprint: who it is for, why it matters, what to build, how to price it, how to design it, how to validate it, and how to prepare an implementation handoff.

**MIT licensed · 12 skills · 10 artifact stages · 4 human approval gates · Python standard library**

> **Early release (v1.1.1):** 18 local automated tests passed. The marketplace and plugin layouts have been checked against the published format. Live Claude Code installation and model behavior must still be smoke-tested. Product Studio does not claim that a plan is commercially validated.

## Why Product Studio?

AI tools can make building software much faster, but building the wrong thing faster is still a mistake. Product Studio gives developers, independent founders and product teams a repeatable planning process. It encourages alternative product directions, explicit trade-offs and evidence before implementation instead of starting with a feature dump.

## How it works

```mermaid
flowchart TD
    A[Founder input] --> D[Discovery and market research]
    D --> P[Positioning and product alternatives]
    P --> G1{G1: Product direction}
    G1 -->|Revise| P
    G1 -->|Approve or conditional| F[Features and MVP]
    F --> M[Monetization and UX]
    M --> G2{G2: Scope, business and experience}
    G2 -->|Revise| F
    G2 -->|Approve or conditional| V[Growth, validation and architecture]
    V --> G3{G3: Readiness}
    G3 -->|Revise| V
    G3 -->|Approve or conditional| R[Traceable PRD]
    R --> G4{G4: Accept handoff}
    G4 -->|Revise| R
    G4 -->|Approve or conditional| H[Planning blueprint and open blockers]
    G1 -.->|Stop| S[Pause safely]
    G2 -.->|Stop| S
    G3 -.->|Stop| S
    G4 -.->|Stop| S
```

Each stage writes paired Markdown and JSON artifacts to the product's own workspace. A local Python helper checks structure, prerequisite stages, dependencies and approval fingerprints. A change to upstream content requires downstream review and fresh approval; it does not silently update old decisions. Approval permits planning to continue, not actual implementation or external actions.

### See it in action

[![Product Studio local CLI walkthrough](docs/demo-cover.png)](docs/demo.mp4)

- [Short CLI demonstration (MP4)](docs/demo.mp4) — rendered from actual local CLI output; **not a recording of a live Claude Code session**.
- [Demo transcript and reproduction steps](docs/DEMO.md).
- [Fictional Weekly Planner case study](examples/weekly-planner-demo/README.md): ten paired stages, four demonstration-only conditional decisions, and calculable revenue scenarios.
- [Example PRD](examples/weekly-planner-demo/product-studio-workspace/10-prd.md).
- [Feature priorities](examples/weekly-planner-demo/product-studio-workspace/04-features.md) · [Monetization model](examples/weekly-planner-demo/product-studio-workspace/05-monetization.md) · [Validation plan](examples/weekly-planner-demo/product-studio-workspace/08-validation.md).

## Installation

**Requirements:** Claude Code with plugin and marketplace support, Python 3.9 or newer, and a local project directory. The local scripts use the standard library and do not need an API key or pip packages. Claude Code must have its usual access to a model; model usage and research tools are subject to your own account and permissions.

### Option A — install from the local marketplace

After extracting the release archive, open the outer `product-studio/` repository root in your terminal.

```bash
claude plugin validate .
claude plugin validate ./plugins/product-studio
claude plugin marketplace add "$(pwd)"
claude plugin install product-studio@product-studio-marketplace
```

Newer Claude Code versions support these commands directly in the shell. Restart Claude Code, or use the plugin reload command your version provides. From your **product's** directory, start Claude Code and enter:

```text
/product-studio:studio
```

### Option B — test without installing a marketplace

Keep the repo in a permanent location and load its inner plugin directory for one session:

```bash
cd /path/to/your/product-project
claude --plugin-dir /absolute/path/to/product-studio/plugins/product-studio
```

In Claude Code:

```text
/product-studio:studio I want to create a mobile planner for freelancers. Help me evaluate the problem, decide product positioning, prioritize features and explore sustainable revenue models.
```

The plugin does not start writing application code. It interviews you, runs the planning stages and pauses for explicit decisions at each gate.

### Option C — install from GitHub (once the maintainer publishes it)

After the repository is public, run these in Claude Code, replacing the placeholder with the actual publisher's GitHub username:

```text
/plugin marketplace add YOUR_GITHUB_USERNAME/product-studio
/plugin install product-studio@product-studio-marketplace
```

This project does not yet ship a verified public GitHub address. A repository owner should update this section after pushing and testing the installation. No upstream Founder Skill installation is required.

### Update or uninstall

For a registered marketplace installation, run `claude plugin marketplace update product-studio-marketplace` and then `claude plugin update product-studio@product-studio-marketplace`. To uninstall, run `claude plugin uninstall product-studio@product-studio-marketplace`; remove the marketplace with `claude plugin marketplace remove product-studio-marketplace` if no longer needed. A session-only plugin is not installed persistently. Back up your product-studio-workspace/ before any manual deletion. See the [CLI reference](https://code.claude.com/docs/en/plugins/cli-reference) for scope and version details.

## Skills

All names below are invoked using the `/product-studio:` namespace. Use the orchestrator for the complete process; specialists can be used individually when prior planning requirements are met.

| Skill | What it produces |
|---|---|
| `studio` | Orchestrator, project interviews, state management, checkpoint decisions |
| `discovery` | Customer problem, jobs-to-be-done, segments, constraints and goals |
| `market` | Alternatives, competitor comparison and evidence gaps |
| `positioning` | Product concepts, positioning statement, differentiation and trade-offs |
| `features` | Feature inventory, RICE inputs, MVP cut line, acceptance tests and roadmap |
| `monetization` | Revenue models, proposed pricing, packaging and monthly unit economics |
| `ux` | User journeys, screens, UI strategy, accessibility and prototype tasks |
| `growth` | Acquisition, activation, retention, launch and funnel metrics |
| `validation` | Hypotheses, research experiments, thresholds and real-vs-synthetic evidence |
| `architecture` | System/data/API design, non-functional requirements, AI controls and delivery |
| `prd` | Traceability, prioritized requirements and conditional build handoff |
| `founder-bridge` | Optional import of upstream Founder Skill findings |

### Tailored to digital products

- **Mobile:** platform constraints, offline and permission states, app-store billing verification, onboarding, screen flows and accessibility.
- **SaaS:** buyer versus user, multi-tenancy, role-based access, seats versus usage pricing, integrations and retention.
- **AI:** evaluate whether AI is needed, distinguish simulated feedback from real evidence, plan model evaluations and human approval, track inference costs, and design fallback/abstention behavior.

## Workspace and resume

Outputs are written into the product's own `product-studio-workspace/`, not the plugin's installation directory.

```text
product-studio-workspace/
├── brief.json
├── 01-discovery.{json,md}
├── 02-market.{json,md}
├── 03-positioning.{json,md}
├── 04-features.{json,md}
├── 05-monetization.{json,md}
├── 06-ux.{json,md}
├── 07-growth.{json,md}
├── 08-validation.{json,md}
├── 09-architecture.{json,md}
├── 10-prd.{json,md}
├── approvals.json
├── founder-imports/      (optional)
└── economics-*.json     (optional)
```

Return to the same project directory and run:

```text
/product-studio:studio Resume from the last checkpoint without overwriting approved decisions.
```

To revise a choice, tell the orchestrator which stage to revisit and why. The helper fingerprints content and prior approval decisions; existing dependent stages must be refreshed and reviewed rather than silently reused. Keep one writer per workspace. Back up work locally, but do not commit private results by default.

The [workspace protocol](plugins/product-studio/references/protocol.md) specifies the JSON contract, evidence categories and approval process.

### Check status manually

From your actual project directory (not the plugin repo), set the absolute plugin path and call the helper:

```bash
STUDIO=/absolute/path/to/product-studio/plugins/product-studio
python3 "$STUDIO/scripts/studio.py" status
```

A gate requires an explicit human confirmation plus the fingerprint of the reviewed artifacts. The helper cannot authenticate a person or verify that a confirmation is truthful; the orchestrator must wait for actual confirmation. Treat approvals as a workflow guardrail, not a security boundary.

## Financial modeling

The bundled monthly scenario calculator compares low, base and high cases using explicit inputs: active accounts, paid conversion, revenue per payer, refunds, fees, variable costs, fixed expenses and acquisition spend.

```bash
python3 plugins/product-studio/scripts/economics.py plugins/product-studio/examples/economics-input.json
```

Inputs are hypothetical unless supported by real evidence. Outputs include gross revenue, contribution, operating result and break-even active accounts. The simple model does not separately predict churn, taxes, capital expenses, financing or cash timing; adapt it for annual billing or marketplaces. Do not confuse projections with observed revenue.

## Optional Founder Skill integration

Product Studio is inspired in part by [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill), an independent MIT-licensed project focused on startup/business analysis. It is an optional companion, not a fork, and its code is not bundled.

To install that separate plugin in Claude Code:

```text
/plugin marketplace add Jakeschincariol/founder-skill
/plugin install founder-skill@founder-skill
```

Use its board, competitor, pricing or other commands according to its own docs. The original plugin usually writes reports in `founder/`. Product Studio can import relevant findings using:

```text
/product-studio:founder-bridge Import relevant existing founder/ reports for review.
```

Imports do not grant approval or turn simulated buyers into real data. Review original sources and calculations; source files and upstream commands may change independently of this project.

## Repository structure

```text
product-studio/
├── .claude-plugin/marketplace.json
├── plugins/product-studio/
│   ├── .claude-plugin/plugin.json
│   ├── skills/                    # 12 SKILL.md files
│   ├── references/                # workspace contract + workflow config
│   ├── scripts/                   # deterministic local utilities
│   └── examples/                  # generic prompts and starter data
├── examples/weekly-planner-demo/   # full fictional planning workspace
├── docs/                          # demo, verification, release checklist
├── tools/                         # example generator and optional demo renderer
├── tests/                         # local automated tests
└── .github/workflows/ci.yml
```

## Verification and contribution

From the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 plugins/product-studio/scripts/studio.py --root examples/weekly-planner-demo check prd
```

The repository has a GitHub Actions configuration for Linux (Python 3.9/3.11/3.12) and macOS (3.12). **CI is configured, not yet executed on GitHub.** Run [the Claude Code smoke test](docs/SMOKE_TEST.md) before the first public launch. Real customer experiments must be run separately and ethically before calling a product validated.

Please see [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md). Issues and pull requests are welcome after the repo is published. The [release checklist](docs/RELEASE_CHECKLIST.md) describes remaining maintainer actions.

## Limitations

- This is a prompt-based workflow with deterministic helpers, not a separately trained model, autonomous agent swarm, or guaranteed market validator.
- Claude may misunderstand instructions or evidence; local structure checks cannot verify facts, authenticate approvals or establish completeness of research.
- The demo is fictional and does not prove demand, traction or profitability.
- No real deployment, outreach, spending, app implementation, or customer-data collection is authorized by this workflow.
- Some features require web research or model-tool access; if unavailable, record evidence gaps.

## License and attribution

[MIT](LICENSE). Maintained independently by Rudraveer Singh Sandhu. This project uses AI-assisted authoring and is not affiliated with or endorsed by Anthropic or the Founder Skill maintainer.

Implementation references: [Claude Code plugins](https://code.claude.com/docs/en/plugins/create), [marketplace creation](https://code.claude.com/docs/en/plugins/create-marketplace), [marketplace manifest](https://code.claude.com/docs/en/plugins/marketplace-reference), [plugin manifest](https://code.claude.com/docs/en/plugins/manifest-reference).
