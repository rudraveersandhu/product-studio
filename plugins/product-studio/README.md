# Product Studio plugin 1.1.1

<img src=".claude-plugin/icon.png" alt="Product Studio logo" width="112" />

This self-contained plugin may be loaded directly by Claude Code:

```bash
claude --plugin-dir /absolute/path/to/plugins/product-studio
```

From your actual product project, run `/product-studio:studio`. The plugin creates
a local product-studio-workspace/ and asks for human decisions before advancing
through four approval gates. Python 3.9+ and standard library only for bundled scripts.
No hooks, MCP servers or automatic external actions.

After the repository is published, install from a registered marketplace with

```text
/plugin install product-studio@product-studio-marketplace
```

See the outer repository README for marketplace installation, public demo,
contribution guidance and verified limitations. For a standalone plugin copy,
see references/protocol.md, references/workflow.json and examples/prompts.md.

License: MIT (see LICENSE). Live Claude Code smoke testing remains a release preflight item.
