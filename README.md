# GitHub Showcase

A living repository demonstrating modern GitHub features through real examples.

## Stats

<!-- STATS:START -->
- **Merged external PRs:** 20
- **External repositories contributed to:** 5
<!-- STATS:END -->

### Recent merges

<!-- RECENT:START -->
- [SikamikanikoBG/homelab-monitor #387](https://github.com/SikamikanikoBG/homelab-monitor/pull/387): fix(containers): keep fleet scope state in sync (#333)
- [SikamikanikoBG/homelab-monitor #390](https://github.com/SikamikanikoBG/homelab-monitor/pull/390): fix(events): persist alert firings in MCP history
- [SikamikanikoBG/homelab-monitor #391](https://github.com/SikamikanikoBG/homelab-monitor/pull/391): fix(probes): back off unreachable AI servers (#371)
- [SikamikanikoBG/homelab-monitor #348](https://github.com/SikamikanikoBG/homelab-monitor/pull/348): fix(fleet): expose GPU cards and containers in fleet payload
- [SikamikanikoBG/homelab-monitor #236](https://github.com/SikamikanikoBG/homelab-monitor/pull/236): feat: make AI model registry fleet aware
<!-- RECENT:END -->

## Goal

This repository serves two purposes:

1. Learn GitHub by building with GitHub.
2. Provide reusable templates, workflows, and examples for future projects.

## Progress

- [x] Repository created
- [x] GitHub Pages enabled
- [x] GitHub Actions (CI, ontology validation, profile-stats automation)
- [x] Issue Forms
- [x] Pull Request Template
- [x] Security Policy
- [ ] Discussions
- [ ] Releases
- [ ] Packages
- [x] Dependabot
- [x] Code Scanning
- [ ] Project Board

## Dependency updates

Dependabot checks GitHub Actions dependencies weekly on Mondays at 09:00 Pacific time. Related action updates are grouped into one pull request, with up to five open update pull requests at a time.

## Code scanning

CodeQL analyzes Python, JavaScript/TypeScript, and GitHub Actions on pull requests, pushes to `main`, and a weekly schedule (Monday 04:23 UTC). The dashboard JavaScript is kept in `docs/dashboard.js` so it is visible to the JavaScript extractor; dynamic card content is rendered with DOM text nodes rather than HTML strings, and CI also runs `node --check`. No source paths are excluded. Review findings under **Security → Code scanning**; verify the affected code and data flow, then create an issue or repair PR for confirmed findings. Dismiss an alert only with a specific documented reason.

## Repository Structure

    .github/    workflows, issue templates, PR template
    docs/       GitHub Pages dashboard, JavaScript source, and data
    ontology/   structured project ontology models + schemas
    scripts/    automation (profile stats, ontology validation)

## Built From

- Android
- Termux
- Git
- GitHub CLI

## License

See LICENSE.
