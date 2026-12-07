# Releasing

**Current state:** no version tags or GitHub Releases have been published for this repository. This document describes the process; it does not create a release.

## Versioning

Use [Semantic Versioning 2.0.0](https://semver.org/). While the project is below `1.0.0`, minor releases may still change behavior or interfaces. Use:

- **Patch** (`0.x.Y`) for backwards-compatible fixes and maintenance
- **Minor** (`0.X.0`) for a coherent feature set or notable capability addition
- **Major** (`X.0.0`) for breaking changes once the project reaches `1.0.0`
- Pre-release identifiers such as `0.2.0-rc.1` when a release candidate needs explicit testing

## Prepare a release

1. Merge the intended changes to `main` and review the user-visible changes since the previous release.
2. Move the releasable entries out of `## [Unreleased]` in `CHANGELOG.md` into a dated section using this exact heading format:

   ```markdown
   ## [0.1.0] - YYYY-MM-DD
   ```

3. Add a fresh `## [Unreleased]` section above the dated release. Keep the release notes concise and grouped under headings such as Added, Changed, Fixed, and Security.
4. Commit and merge the changelog update to `main`. The release workflow reads the changelog from the tag's commit, so the matching section must be present before tagging.
5. Create and push an annotated version tag from the updated `main` commit:

   ```bash
   git switch main
   git pull --ff-only origin main
   git tag -a v0.1.0 -m "Release v0.1.0"
   git push origin v0.1.0
   ```

   Replace `0.1.0` with the selected version.

## What automation does

Pushing a `v*` tag starts `.github/workflows/release.yml`. The workflow:

1. Runs the release-note extraction tests.
2. Validates the tag as Semantic Versioning and requires exactly one matching dated section in `CHANGELOG.md`.
3. Fails if the section is missing, duplicated, has an invalid date, or contains no notes.
4. Creates a GitHub Release using that section and `gh release create --verify-tag`.

The workflow does **not** choose a version, create or move a Git tag, edit `CHANGELOG.md`, or publish a release from an ordinary push to `main`. The tag is the maintainer's explicit publication action. If preparation fails, fix the changelog on `main` and prepare a new version tag; do not force-move a published tag.

## Verify a release

After the workflow succeeds, confirm the release appears under the repository's [Releases](https://github.com/1HazyOne707/github-showcase/releases) page and that its notes match the dated changelog section. Until a tag is pushed and the workflow succeeds, there is no published release to consume.
