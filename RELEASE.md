# Release Process

This package follows [Semantic Versioning (SemVer)](https://semver.org/) within the **`0.2.x` version line**. Releases are tagged and published automatically to GitHub Releases upon merging into `master` and distributed to Sublime Text 3 users via [Package Control](https://packagecontrol.io).

## Version Ceiling (`< v0.3.0`)

`eml-tmLanguage` **must never** reach `>= v0.3.0` because Package Control routes Sublime Text 4 users to `email.sublime-syntax` starting at `v0.3.0+`. All new releases in this repository must stay on the `0.2.x` patch line (`0.2.4`, `0.2.5`, etc.); `.github/workflows/release.yml` enforces this constraint automatically.

## External Pull Requests

1. **Merge Cleanly**: Review and merge external PRs directly into `master` without asking contributors to edit `CHANGELOG.md` or version files.
2. **Curate the Release**: Follow up with a release preparation PR that updates `CHANGELOG.md` (with contributor credit).

## Pre-Release Checklist

1. **Update `CHANGELOG.md`**: Move unreleased entries into a new `## [0.2.Z] - YYYY-MM-DD` section and update the comparison links at the bottom.
2. **Verify Checks**: Confirm `python3 scripts/build_grammar.py --check` and all CI workflows pass, and test locally in **Sublime Text 3** (`./scripts/link_sublime.sh`) and **TextMate 2**.
3. **Merge to `master`**: Merging the PR triggers the release automatically.

## Automated Release

When a PR introducing a new `0.2.x` version heading in `CHANGELOG.md` is merged into `master`, GitHub Actions automatically:

- Detects the new version, enforces the `< v0.3.0` ceiling, and confirms no matching tag exists yet.
- Verifies grammar synchronization (`scripts/build_grammar.py --check`) and runs the Python unit test suite.
- Packages `email.tmBundle-v0.2.Z.zip` (excluding build-only `.YAML-tmLanguage` source files) and generates `SHA256SUMS.txt`.
- Extracts the release notes for that version from `CHANGELOG.md`.
- Creates and pushes the annotated `v0.2.Z` tag and attaches `email.tmBundle-v0.2.Z.zip` + `SHA256SUMS.txt` to the **GitHub Release**.

If no new version is declared (or the tag already exists), the workflow skips cleanly.

## Package Control Distribution

Package Control automatically crawls the repository for new `0.2.x` SemVer tags (typically within 1–3 hours) and distributes the updated package to Sublime Text 3 users.
