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
- [x] Discussions
- [x] Releases
- [ ] Packages
- [x] Dependabot
- [ ] Code Scanning
- [ ] Project Board

## Community and contribution guidance

Use [GitHub Discussions](https://github.com/1HazyOne707/github-showcase/discussions) for questions, ideas, announcements, and project-level conversation. The repository has Announcements, Q&A, Ideas, and General categories (along with Polls and Show and tell).

Use [GitHub Issues](https://github.com/1HazyOne707/github-showcase/issues) for actionable bug reports, reproducible defects, concrete feature requests, and work that needs tracking. If a discussion identifies a specific change, open an issue so it can be triaged and tracked.

## Releases

Releases use Semantic Versioning and curated entries in [`CHANGELOG.md`](CHANGELOG.md). Maintainers prepare a dated `X.Y.Z` changelog section, merge it to `main`, then push an annotated `vX.Y.Z` tag. The tag-triggered workflow validates that section and creates the GitHub Release; it does not create tags or publish from ordinary pushes. See [the release procedure](docs/releasing.md). No versioned release is published yet.

## Dependency updates

Dependabot checks GitHub Actions dependencies weekly on Mondays at 09:00 Pacific time. Related action updates are grouped into one pull request, with up to five open update pull requests at a time.

## Repository Structure

    .github/    workflows, issue templates, PR template
    docs/       GitHub Pages dashboard (live GitHub metrics, ontology graph)
    ontology/   structured project ontology models + schemas
    scripts/    automation (profile stats, ontology validation)

## Built From

- Android
- Termux
- Git
- GitHub CLI

## License

See LICENSE.
