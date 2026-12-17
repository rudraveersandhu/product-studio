# Public release checklist — v1.1.1

## Completed in this package
- [x] Mint-and-navy Product Studio listing icon in the plugin manifest (square PNG, under 2 MB)
- [x] Independent plugin and marketplace manifest with documented relative source path
- [x] README, quickstart, install/uninstall guidance via official docs, repository structure and workflow diagram
- [x] Standard MIT license, author/owner metadata, upstream credit and contribution/security guidelines
- [x] CI configuration and expanded local unit/integration checks
- [x] Fictional end-to-end sample with ten paired artifacts, calculated scenarios and conditional example gates
- [x] Short walkthrough video rendered from real local CLI outputs (not a live Claude recording)
- [x] Source review for project-private prompts; public fixture contains no real customers, payments or product plans

## Maintainer actions before public launch
- [ ] Review copyright holder and marketplace owner name. They are set to Rudraveer Singh Sandhu. Only publish if correct and authorized.
- [ ] Review LICENSE, sample data, prompts, and any changes you made after receiving this package.
- [ ] Revalidate the icon-bearing v1.1.1 plugin (the maintainer reported both v1.1.0 manifests passed validation and all 12 skills were detected).
- [ ] Perform the [live Claude Code smoke test](SMOKE_TEST.md) including all skills, marketplace installation and resume. Update README after actual results.
- [ ] Test on one real product with the founder's consent; redact outputs before any case study and never publish generated workspaces with real private details.
- [ ] Choose a GitHub repository name/owner, create an empty public repository, and replace YOUR_GITHUB_USERNAME in the README's remote installation example with your actual public account.
- [ ] Optionally add actual repository/homepage URLs to the nested plugin.json and create a GitHub About description.
- [ ] Verify GitHub Actions passes after pushing. No remote workflow has run as part of package creation.
- [ ] Test remote marketplace installation with the actual repository URL from another local folder/account.
- [ ] If desired, record a real Claude Code screen capture after smoke testing; distinguish it from the bundled local CLI walkthrough.
- [ ] Create a v1.1.1 tag/release and attach the ZIP. Do not announce a validated market or functioning live plugin until you have relevant evidence.

## Publishing commands

From the outer extracted product-studio/ folder (review files first):

```bash
git init
git status --short
git add .
git diff --cached --stat
git commit -m "Release Product Studio v1.1.1"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/product-studio.git
git push -u origin main
```

Use a repository you own and replace the placeholder. After the live and CI checks pass, update docs, commit any fixes, then create a version tag and push:

```bash
git tag v1.1.1
git push origin v1.1.1
```

Create a GitHub release from that tag. A public GitHub repo is not the same as an official Anthropic marketplace listing; registration in the project's own marketplace is enough for users to install it.
