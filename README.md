# GitHub Showcase

A living repository demonstrating modern GitHub features through real examples.

## Contents

- [Goal](#goal)
- [GitHub features demonstrated](#github-features-demonstrated)
- [Progress](#progress)
- [Community and contribution guidance](#community-and-contribution-guidance)
- [Container package](#container-package)
- [Releases](#releases)
- [Dependency updates](#dependency-updates)
- [Code scanning](#code-scanning)
- [Repository structure](#repository-structure)
- [Built from](#built-from)
- [License](#license)

## Stats

<!-- STATS:START -->
- **Merged external PRs:** 21
- **External repositories contributed to:** 5
<!-- STATS:END -->

### Recent merges

<!-- RECENT:START -->
- [SikamikanikoBG/homelab-monitor #392](https://github.com/SikamikanikoBG/homelab-monitor/pull/392): fix(mcp): migrate server to SDK 2.x (#379)
- [SikamikanikoBG/homelab-monitor #387](https://github.com/SikamikanikoBG/homelab-monitor/pull/387): fix(containers): keep fleet scope state in sync (#333)
- [SikamikanikoBG/homelab-monitor #390](https://github.com/SikamikanikoBG/homelab-monitor/pull/390): fix(events): persist alert firings in MCP history
- [SikamikanikoBG/homelab-monitor #391](https://github.com/SikamikanikoBG/homelab-monitor/pull/391): fix(probes): back off unreachable AI servers (#371)
- [SikamikanikoBG/homelab-monitor #348](https://github.com/SikamikanikoBG/homelab-monitor/pull/348): fix(fleet): expose GPU cards and containers in fleet payload
<!-- RECENT:END -->

## Goal

This repository serves two purposes:

1. Learn GitHub by building with GitHub.
2. Provide reusable templates, workflows, and examples for future projects.

## GitHub features demonstrated

| Feature | Example in this repository |
|---|---|
| GitHub Pages | [Live dashboard](https://1hazyone707.github.io/github-showcase/) built from [`docs/`](docs/) |
| GitHub Actions and CI | [CI workflow](.github/workflows/ci.yml), [ontology validation](.github/workflows/ontology.yml), and [profile stats automation](.github/workflows/profile-stats.yml) |
| Issue forms | [Bug report and feature request forms](.github/ISSUE_TEMPLATE/) |
| Pull request templates | [Pull request template](.github/pull_request_template.md) |
| GitHub Discussions | [Project discussions and categories](https://github.com/1HazyOne707/github-showcase/discussions) |
| GitHub Releases | [Release procedure](docs/releasing.md) and [release workflow](.github/workflows/release.yml) |
| GitHub Packages / GHCR | Public multi-architecture [dashboard container](#container-package) |
| Dependabot | [Dependency update configuration](.github/dependabot.yml) |
| Code scanning | [CodeQL workflow](.github/workflows/codeql.yml) |
| GitHub Projects | [Contributor work board](https://github.com/users/1HazyOne707/projects/3) with the workflow and contributor guidance |

## Progress

- [x] Repository created
- [x] GitHub Pages enabled
- [x] GitHub Actions (CI, ontology validation, profile-stats automation)
- [x] Issue Forms
- [x] Pull Request Template
- [x] Security Policy
- [x] Discussions
- [x] Releases
- [x] Packages
- [x] Dependabot
- [x] Code Scanning
- [x] Project Board

## Community and contribution guidance

Use [GitHub Discussions](https://github.com/1HazyOne707/github-showcase/discussions) for questions, ideas, announcements, and project-level conversation. The repository has Announcements, Q&A, Ideas, and General categories (along with Polls and Show and tell).

Use [GitHub Issues](https://github.com/1HazyOne707/github-showcase/issues) for actionable bug reports, reproducible defects, concrete feature requests, and work that needs tracking. If a discussion identifies a specific change, open an issue so it can be triaged and tracked.

## Container package

The dashboard can be served as a static Nginx container. The image is built from `docs/` and published to GitHub Container Registry as `ghcr.io/1hazyone707/github-showcase`.

Build and run locally:

```bash
docker build -t github-showcase:local .
docker run --rm -p 8080:80 github-showcase:local
```

Then open `http://localhost:8080`.

The image is published publicly to GitHub Container Registry and supports `linux/amd64` and `linux/arm64`:

```bash
docker pull ghcr.io/1hazyone707/github-showcase:latest
docker run --rm -p 8080:80 ghcr.io/1hazyone707/github-showcase:latest
```

The `latest` tag and immutable commit tag are published by the maintainer-triggered workflow; pushing a `vX.Y.Z` tag also publishes the version tag. Pull requests build and smoke-test the image without publishing. Publication uses the repository-scoped `GITHUB_TOKEN`; no long-lived registry credential is stored.

## Releases

Releases use Semantic Versioning and curated entries in [`CHANGELOG.md`](CHANGELOG.md). Maintainers prepare a dated `X.Y.Z` changelog section, merge it to `main`, then push an annotated `vX.Y.Z` tag. The tag-triggered workflow validates that section and creates the GitHub Release; it does not create tags or publish from ordinary pushes. See [the release procedure](docs/releasing.md). No versioned release is published yet.

## Dependency updates

Dependabot checks GitHub Actions and Docker base-image dependencies weekly on Mondays at 09:00 Pacific time. Updates are grouped by ecosystem, with up to five open update pull requests per ecosystem.

## Code scanning

CodeQL analyzes Python, JavaScript/TypeScript, and GitHub Actions on pull requests, pushes to `main`, and a weekly schedule (Monday 04:23 UTC). The dashboard JavaScript is kept in `docs/dashboard.js` so it is visible to the JavaScript extractor; dynamic card content is rendered with DOM text nodes rather than HTML strings, and CI also runs `node --check`. No source paths are excluded. Review findings under **Security → Code scanning**; verify the affected code and data flow, then create an issue or repair PR for confirmed findings. Dismiss an alert only with a specific documented reason.

## Repository Structure

    .github/    workflows, issue templates, PR template, Dependabot config, CodeQL
    Dockerfile  static dashboard container image
    docs/       GitHub Pages dashboard, JavaScript source, and data
    ontology/   structured project ontology models + schemas
    scripts/    automation (profile stats, ontology validation, release notes)

## Built From

- Android
- Termux
- Git
- GitHub CLI

## License

See LICENSE.
