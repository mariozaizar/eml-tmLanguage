# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.6] - 2026-12-09

### Added

#### TextMate Bundle Release Artifacts
- Updated `.github/workflows/release.yml` to verify grammar sync and unit tests, package a ready-to-install `email.tmBundle-vX.Y.Z.zip` archive (excluding build-only `.YAML-tmLanguage` source) plus `SHA256SUMS.txt`, and attach both assets to each GitHub Release.

### Changed

#### TextMate 2 Installation & Release Documentation
- Updated `README.md`, `INSTALL.md`, and `RELEASE.md` to point TextMate 2 users directly to the pre-packaged `email.tmBundle-vX.Y.Z.zip` download and SHA-256 verification on GitHub Releases.

## [0.2.5] - 2026-12-09

### Added

#### Project TODO Checklist
- Added `TODO.md` tracking upcoming feature parity items for Sublime Text 3 and TextMate 2 ([#14](https://github.com/mariozaizar/eml-tmLanguage/pull/14)).

### Changed

#### Installation & Release Documentation Refresh
- Updated the Sublime Text 3 installation sections in `README.md` and `INSTALL.md` to lead with the step-by-step Package Control flow (keeping manual git clone and `./scripts/link_sublime.sh` details in `INSTALL.md`), and documented Package Control distribution and pre-release checks in `RELEASE.md` ([#14](https://github.com/mariozaizar/eml-tmLanguage/pull/14)).

## [0.2.4] - 2026-12-06

### Added

#### `.mbox` Support, MBOX Envelopes & First-Line Auto-Detection
- Added `mbox` to `fileTypes`, `firstLineMatch` (matching MBOX `From ` envelopes and standard RFC 5322 headers for extensionless Maildir/email files), and RFC 4155 `From <sender> <timestamp>` MBOX envelope highlighting with multi-message boundary resets (`tests/syntax_test_mbox.eml`) in `email.YAML-tmLanguage` / `email.tmLanguage` ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Expanded Embedded Language Routing
- Added embedded JSON highlighting (`application/json`, `text/json`, `*+json` → `source.json`), AMP HTML routing (`text/x-amp-html` → `text.html.basic`), and `application/x-patch` diff routing (`source.diff`) across root and multipart MIME parts with syntax test coverage ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Address Display Names & Null Bounce Paths
- Added unquoted display-name highlighting (`string.unquoted.display-name.eml`) before `<user@domain>` and empty bounce path highlighting (`Return-Path: <>` as `constant.language.null-sender.eml`) in headers ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Automated Email Fixtures Sync (`scripts/sync_fixtures.sh`, `.github/workflows/sync-fixtures.yml`)
- Syncs the categorized email fixture corpus from `mariozaizar/emails` release archives into `tests/fixtures/emails/` with SHA-256 checksum verification and opens Dependabot-style PRs weekly (or on demand) when fixture files change ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Encoded-Words Hover Preview (RFC 2047)
- Scoped RFC 2047 encoded-words as `meta.encoded-word.eml` and added `EmailViewListener.hover_encoded_word` in `email_plugin.py` to preview decoded Unicode text on hover (including folded multi-line headers and RFC 2231 `*lang` charset tags) ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Release Version Ceiling Guard (`< v0.3.0`)
- Added a `< v0.3.0` (`0.2.x`-only) version ceiling rule in `AGENTS.md`, `RELEASE.md`, and `.github/workflows/release.yml` so Sublime Text 3 releases never collide with Sublime Text 4 (`v0.3.0+`) Package Control routing ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

### Changed

#### RFC 5322 Header Grouping & ID Scoping
- Grouped header field name scopes into MIME & delivery headers (`keyword.other.eml`), authentication & security headers (`support.type.header.eml`, covering all `ARC-*` headers), custom `X-*` headers (`entity.other.attribute-name.header.eml`), and standard/generic headers (`entity.name.tag.header.eml`), scoped `<id@domain>` tokens in `In-Reply-To`, `References`, and `Content-ID` as `entity.name.label.eml`, and updated syntax test assertions across `tests/syntax_test_*.eml` ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Reply-Quoted Lines (`> ...`)
- Updated `#plaintext-blockquote` to highlight full reply-quoted lines (including nested `> >` quotes) as `markup.quote.eml comment.line.quote.eml` with `punctuation.definition.comment.eml` markers ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Compact Date Hover Preview
- Updated `EmailViewListener.hover_datetime` in `email_plugin.py` to display concise `Mon DD, YYYY HH:MM AM/PM` Local (with relative time, e.g., `6 days ago`) and UTC timestamps, including support for MBOX `asctime` envelope timestamps ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### Centralized Email Fixtures (`tests/fixtures/emails/`)
- Replaced locally maintained flat fixtures in `tests/fixtures/*.eml` with the categorized `emails/` corpus from `mariozaizar/emails@v1.0.0`, preserved raw line endings via `tests/fixtures/emails/** -text` in `.gitattributes`, and updated unit tests and developer documentation ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

#### README & Documentation Refresh
- Refreshed `README.md` structure and formatting (moved `Highlights` before `Screenshots`, converted `FAQ` and `References` to nested bullet lists, added `zed-email` under sibling packages), removed redundant `---` horizontal rules across Markdown docs, and removed backtick formatting around `bat` in `README.md` and `INSTALL.md` ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

### Removed

#### Obsolete `text/watch-html` Routing
- Removed `text/watch-html` from HTML MIME routing in `email.YAML-tmLanguage` / `email.tmLanguage` and `FEATURES.md` ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

### Fixed

#### Multi-Line Base64 Hover Previews & Image Format Fallback
- Updated `EmailViewListener.hover_base64` in `email_plugin.py` to expand across all contiguous body Base64 lines via `extract_base64_region` (fixing truncated/broken image previews caused by per-line `.tmLanguage` Base64 scoping), removed the stray space after `base64,` in inline `data:` image URIs, and added a clean MIME/size fallback popup for image formats Sublime Text 3 minihtml cannot render inline (`WebP`, `BMP`, `ICO`, `SVG`) ([#12](https://github.com/mariozaizar/eml-tmLanguage/pull/12)).

## [0.2.3] - 2026-12-02

### Changed

#### Grammar Display Name
- Simplified the syntax display name from `Email (TextMate)` to `Email` in `email.tmBundle/Syntaxes/email.YAML-tmLanguage`, `email.tmBundle/Syntaxes/email.tmLanguage`, and `INSTALL.md` to match `email.tmBundle/info.plist` ([#11](https://github.com/mariozaizar/eml-tmLanguage/pull/11)).

#### README Formatting
- Fixed bold markdown formatting on the Package Control link and removed the retired `TODO.md` link in `README.md` ([#11](https://github.com/mariozaizar/eml-tmLanguage/pull/11)).

### Removed

#### Completed Parity Tracker
- Removed `TODO.md` and its `.gitattributes` `export-ignore` entry ([#11](https://github.com/mariozaizar/eml-tmLanguage/pull/11)).

## [0.2.2] - 2026-12-02

### Added

#### Modernized `.tmLanguage` Grammar Parity (`email.tmBundle/Syntaxes/email.YAML-tmLanguage`, `email.tmLanguage`)
- Ported RFC 5322 header parsing (`meta.block.header.eml`) with uniform `keyword.other.eml` header scoping, `Subject:` (`markup.heading.eml`), `Message-ID:` (`entity.name.label.eml`), security/auth headers (`ARC-*`, `Authentication-Results`, `DKIM`/`DomainKey`/`Message-Signature`, `Received-SPF`), multi-line folded header continuations, `key=value` parameters, and unclosed-comment-safe parenthesized RFC 5322 comments ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).
- Ported structured `Received:` delivery trace highlighting (hop clauses, relay domains, transmission protocols, queue IDs, TLS tokens and comment parameters, relay IPs, and trailing timestamps) ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).
- Ported RFC 5322 timestamps, IPv4/IPv6 and `[IPv6:...]` address literals, email addresses (`mailto:` and `<user@domain>`), HTTP(S) URIs, and RFC 2047 `?Q?`/`?B?` encoded-words across all IANA charsets and RFC 2231 language tags with single-line boundary guards ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).
- Ported header-driven single-part and nested multipart MIME routing (RFC 2046 boundaries + epilogue isolation) with embedded highlighting for `text/html` (`text.html.basic`), `text/xml` (`text.xml`), `text/x-diff`/`text/x-patch` (`source.diff`), `text/calendar` (RFC 5545 iCal), and `message/rfc822` (attached `.eml`), plus Base64 text/image and Quoted-Printable blocks ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).
- Added regex code folding markers (`foldingStartMarker` / `foldingStopMarker`) compatible with both Sublime Text 3 and TextMate 2 ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).

#### Editor Preferences (`email.tmBundle/Preferences/*.tmPreferences`)
- Added `Comments.tmPreferences` (`> ` reply quoting and `( ... )` header comments) and the complete `Symbol List - *.tmPreferences` suite (`Headers`, `Message-ID`, `Parts`, `Implicit Parts`, `Attachments`, `Hide`) for `Goto Symbol` and TextMate's symbol popup ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).

#### Sublime Text 3 Python 3.3 Plugin (`email_plugin.py`, `Default.sublime-commands`, `Context.sublime-menu`)
- Ported hover previews (inline Base64 images with magic-byte MIME detection, decoded Base64 text preview, Local + UTC timestamps), in-place decoders (`Email: Decode Base64`, `Email: Decode Encoded-Words`, `Email: Decode Quoted-Printable`), and `Email: Export Attachment to File` with full Python 3.3 compatibility and conditional `Email` submenu visibility scoped to `text.eml` ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).

#### Build Tooling, Syntax Tests & CI (`scripts/build_grammar.py`, `scripts/link_sublime.sh`, `tests/syntax_test_*.eml`, `tests/test_plugin.py`)
- Added `scripts/build_grammar.py` (with `--check` drift enforcement) to reproducibly compile `email.YAML-tmLanguage` → `email.tmLanguage` and `scripts/link_sublime.sh` for local Sublime Text 3 / TextMate 2 development ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).
- Ported 8 syntax test suites executed on Sublime Text 3 (Build 3211) in GitHub Actions alongside 30 Python unit tests (including Python 3.3 AST compatibility checks) and expanded CodeQL to scan both `python` and `actions` ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).

### Changed

#### Root Scope & Bundle Metadata
- Aligned root grammar scope from `source.eml` to `text.eml`, removed stale `.sublime-syntax` (`push` / `with_prototype`) rules from `email.tmLanguage`, updated `email.tmBundle/info.plist` (name and description), and refreshed documentation (`README.md`, `FEATURES.md`, `CONTRIBUTING.md`, `INSTALL.md`, `AGENTS.md`, `TODO.md`) and demo screenshots (`.github/ST3-demo.png`, `.github/TM2-demo.png`) ([#10](https://github.com/mariozaizar/eml-tmLanguage/pull/10)).

## [0.2.1] - 2026-12-02

### Added

#### Repository Configuration & Hygiene
- Added `.editorconfig`, `.gitattributes`, and `.gitignore` enforcing UTF-8, Unix `LF` line endings, formatting rules for YAML/plist/Markdown/`.eml` files, and archive hygiene ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

#### GitHub Workflows & Automation
- Added `.github/workflows/release.yml` for automated Semantic Versioning tagging and GitHub Release publishing driven by `CHANGELOG.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- Added `.github/workflows/codeql-analysis.yml` for CodeQL scanning of GitHub Actions workflows ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- Added `.github/workflows/validate.yml` to validate XML plist (`info.plist`, `*.tmLanguage`, `*.tmPreferences`) and YAML grammar syntax in CI ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- Added `.github/dependabot.yml` for monthly grouped GitHub Actions updates ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

#### Documentation & Community Governance
- Added `FEATURES.md` documenting current Sublime Text 3 and TextMate 2 syntax highlighting capabilities and `TODO.md` tracking planned feature parity with `email.sublime-syntax` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).
- Added `CHANGELOG.md`, `RELEASE.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` (Contributor Covenant v2.1), `ACCESSIBILITY.md`, `AGENTS.md`, and `.github/copilot-instructions.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

#### Structured GitHub Issue Forms
- Replaced legacy Markdown issue templates with Sublime Text 3 & TextMate 2 YAML Issue Forms (`bug_report.yml`, `feature_request.yml`) and `config.yml` with Private Vulnerability Reporting links ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

#### Sanitized Test Fixtures (`tests/fixtures/*.eml`)
- Ported the complete suite of 17 sanitized `.eml` fixtures from `email.sublime-syntax` covering addresses, Base64/Quoted-Printable payloads, international charsets, folded subjects, `Received:` traces, nested/non-multipart MIME, code folding, and text/image attachments ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

### Changed

#### Documentation Refresh (Sublime Text 3 & TextMate 2)
- Modernized `README.md`, `INSTALL.md`, `CONTRIBUTING.md`, `LICENSE.md`, `.github/CODEOWNERS`, `.github/FUNDING.yml`, and `.github/PULL_REQUEST_TEMPLATE.md` to align with `email.sublime-syntax`, position Sublime Text 3 (primary) and TextMate 2 support clearly, update sibling links (`email.sublime-syntax` for Sublime Text 4 & bat, `language-eml` for Pulsar), and use relative `.github/` image paths ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

#### Asset & Fixture Reorganization
- Replaced legacy `demo/social.png` with a refreshed dark-mode 1280×640 banner at `.github/social.png` matching `email.sublime-syntax`, replaced legacy `demo/textmate.png` with updated `.github/ST3-demo.png` (Sublime Text 3.2.2) and `.github/TM2-demo.png` (TextMate 2.0.23) screenshots, and consolidated email fixtures under `tests/fixtures/` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

### Removed

#### Unused Directories & Legacy Files
- Pruned empty placeholder directories inside `email.tmBundle/` (`Commands`, `Macros`, `Preferences`, `Snippets`, `Support`, `Templates`), retired the legacy `demo/` folder, and removed the misplaced `.github/ISSUE_TEMPLATE/pull-request.md` ([#9](https://github.com/mariozaizar/eml-tmLanguage/pull/9)).

## [0.2.0] - 2020-09-29

### Changed

#### Bundle Restructure & Repository Split
- Split Sublime Text 4 (`email.sublime-syntax`) development into its dedicated repository and restructured this repository around `email.tmBundle` (`email.tmBundle/info.plist`, `email.tmBundle/Syntaxes/`) for `.tmLanguage` compatibility.

#### Documentation & Templates
- Added `INSTALL.md`, refreshed `README.md` and `CONTRIBUTING.md`, and added initial GitHub issue/PR templates, `CODEOWNERS`, and `FUNDING.yml`.

## [0.1.3] - 2016-09-12

### Changed

#### Tag-Based Releases
- Moved away from the legacy `Stable` branch to Git tags for package delivery.

#### Header Matching & Cleanup
- Expanded `X-*` header matching rules and removed legacy Package Control cleanup files.

## [0.1.2] - 2016-08-18

### Removed

#### Repository Media Cleanup
- Removed large legacy demo GIF/MOV and screenshot files from `.github/`.

## [0.1.1] - 2016-08-01

### Changed

#### Documentation
- Updated `README.md`.

## [0.1.0] - 2016-07-28

### Added

#### Initial Release
- Added `.tmLanguage` / `.YAML-tmLanguage` email syntax highlighting grammar (`eml-tmLanguage`) and initial documentation.

[Unreleased]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.6...HEAD
[0.2.6]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.5...v0.2.6
[0.2.5]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.4...v0.2.5
[0.2.4]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/mariozaizar/eml-tmLanguage/compare/e0909fc...v0.2.1
[0.2.0]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.3...e0909fc
[0.1.3]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/mariozaizar/eml-tmLanguage/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/mariozaizar/eml-tmLanguage/releases/tag/v0.1.0
