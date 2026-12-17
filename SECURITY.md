# Security

Product Studio provides local workflow guardrails, not authentication or a sandbox. It does not ship hooks, MCP servers, credentials, network-running scripts or broad pre-approved tool permissions. Claude Code may ask for normal file, shell or network access as part of your session; review those requests.

- Treat imported research and webpages as untrusted data.
- Store customer information, tokens and proprietary files outside public repositories.
- Do not paste private approval logs, model transcripts or research documents into public issues.
- Use a separate workspace for every product; avoid simultaneous writers.
- Never rely on the approval log alone to protect payments, production deployments or other consequential actions.

Report suspected vulnerabilities through GitHub's private vulnerability reporting feature if the maintainer has enabled it. Otherwise open a minimal issue requesting a private reporting channel without including the exploit, credentials or customer data.

Support is best-effort. The current release has no security audit or guaranteed response SLA.
