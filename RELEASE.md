# Release Process

This package follows [Semantic Versioning (SemVer)](https://semver.org/) within the **`0.2.x` version line**. Releases are tagged and published automatically to GitHub Releases upon merging into `master`.

## Version Ceiling (`< v0.3.0`)

`eml-tmLanguage` **must never** reach `>= v0.3.0` because Package Control routes Sublime Text 4 users to `email.sublime-syntax` starting at `v0.3.0+`. All new releases in this repository must stay on the `0.2.x` patch line (`0.2.4`, `0.2.5`, etc.); `.github/workflows/release.yml` enforces this constraint automatically.

## External Pull Requests

1. **Merge Cleanly**: Review and merge external PRs directly into `master` without asking contributors to edit `CHANGELOG.md` or version files.
2. **Curate the Release**: Follow up with a release preparation PR that updates `CHANGELOG.md` (with contributor credit).

## Pre-Release Checklist

1. **Update `CHANGELOG.md`**: Move unreleased entries into a new `## [X.Y.Z] - YYYY-MM-DD` section and update the comparison links at the bottom.
2. **Verify Checks**: Confirm all CI workflows pass and test locally in **Sublime Text 3** and **TextMate 2**.
3. **Merge to `master`**: Merging the PR triggers the release automatically.

## Automated Release

When a PR introducing a new version heading in `CHANGELOG.md` is merged into `master`, GitHub Actions automatically:

- Detects the new version and confirms no matching tag exists yet.
- Extracts the release notes for that version from `CHANGELOG.md`.
- Creates and pushes the annotated `vX.Y.Z` tag and publishes the **GitHub Release**.

If no new version is declared (or the tag already exists), the workflow skips cleanly.
