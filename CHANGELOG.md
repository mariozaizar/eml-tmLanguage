# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.1] - 2026-12-02

### Added
- **Repository Configuration & Hygiene**: Added `.editorconfig`, `.gitattributes`, and `.gitignore` enforcing UTF-8, Unix `LF` line endings, formatting rules for YAML/plist/Markdown/`.eml` files, and archive hygiene ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- **GitHub Workflows & Automation**:
  - Added `.github/workflows/release.yml` for automated Semantic Versioning tagging and GitHub Release publishing driven by `CHANGELOG.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
  - Added `.github/workflows/codeql-analysis.yml` for CodeQL scanning of GitHub Actions workflows ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
  - Added `.github/workflows/validate.yml` to validate XML plist (`info.plist`, `*.tmLanguage`, `*.tmPreferences`) and YAML grammar syntax in CI ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
  - Added `.github/dependabot.yml` for monthly grouped GitHub Actions updates ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- **Documentation & Community Governance**:
  - Added `FEATURES.md` documenting current Sublime Text 3 and TextMate 2 syntax highlighting capabilities and `TODO.md` tracking planned feature parity with `email.sublime-syntax` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
  - Added `CHANGELOG.md`, `RELEASE.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1), `ACCESSIBILITY.md`, `AGENTS.md`, and `.github/copilot-instructions.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- **Structured GitHub Issue Forms**: Replaced legacy Markdown issue templates with Sublime Text 3 & TextMate 2 YAML Issue Forms (`bug_report.yml`, `feature_request.yml`) and `config.yml` with Private Vulnerability Reporting links ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- **Sanitized Test Fixtures (`tests/fixtures/*.eml`)**: Ported the complete suite of 17 sanitized `.eml` fixtures from `email.sublime-syntax` covering addresses, Base64/Quoted-Printable payloads, international charsets, folded subjects, `Received:` traces, nested/non-multipart MIME, code folding, and text/image attachments ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

### Changed
- **Documentation Refresh (Sublime Text 3 & TextMate 2)**: Modernized `README.md`, `INSTALL.md`, `CONTRIBUTING.md`, `LICENSE.md`, `.github/CODEOWNERS`, `.github/FUNDING.yml`, and `.github/PULL_REQUEST_TEMPLATE.md` to align with `email.sublime-syntax`, position Sublime Text 3 (primary) and TextMate 2 support clearly, update sibling links (`email.sublime-syntax` for Sublime Text 4 & `bat`, `language-eml` for Pulsar), and use relative `.github/` image paths ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- **Asset & Fixture Reorganization**: Replaced legacy `demo/social.png` with a refreshed dark-mode 1280×640 banner at `.github/social.png` matching `email.sublime-syntax`, replaced legacy `demo/textmate.png` with updated `.github/ST3-demo.png` (Sublime Text 3.2.2) and `.github/TM2-demo.png` (TextMate 2.0.23) screenshots, and consolidated email fixtures under `tests/fixtures/` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

### Removed
- **Unused Directories & Legacy Files**: Pruned empty placeholder directories inside `email.tmBundle/` (`Commands`, `Macros`, `Preferences`, `Snippets`, `Support`, `Templates`), retired the legacy `demo/` folder, and removed the misplaced `.github/ISSUE_TEMPLATE/pull-request.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

## [0.2.0] - 2020-09-29

### Changed
- **Bundle Restructure & Repository Split**: Split Sublime Text 4 (`email.sublime-syntax`) development into its dedicated repository and restructured this repository around `email.tmBundle` (`email.tmBundle/info.plist`, `email.tmBundle/Syntaxes/`) for `.tmLanguage` compatibility.
- **Documentation & Templates**: Added `INSTALL.md`, refreshed `README.md` and `CONTRIBUTING.md`, and added initial GitHub issue/PR templates, `CODEOWNERS`, and `FUNDING.yml`.

## [0.1.3] - 2016-09-12

### Changed
- **Tag-Based Releases**: Moved away from the legacy `Stable` branch to Git tags for package delivery.
- **Header Matching & Cleanup**: Expanded `X-*` header matching rules and removed legacy Package Control cleanup files.

## [0.1.2] - 2016-08-18

### Removed
- **Repository Media Cleanup**: Removed large legacy demo GIF/MOV and screenshot files from `.github/`.

## [0.1.1] - 2016-08-01

### Changed
- **Documentation**: Updated `README.md`.

## [0.1.0] - 2016-07-28

### Added
- **Initial Release**: Added `.tmLanguage` / `.YAML-tmLanguage` email syntax highlighting grammar (`eml-tmLanguage`) and initial documentation.

[Unreleased]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.1...HEAD
[0.2.1]: https://github.com/mariozaizar/eml-tmLanguage/compare/e0909fc...v0.2.1
[0.2.0]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.3...e0909fc
[0.1.3]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/mariozaizar/eml-tmLanguage/releases/tag/v0.1.0
