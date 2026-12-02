# AGENTS.md

This document provides operational context, technical constraints, verification protocols, and contribution rules for AI coding agents (such as GitHub Copilot, Claude Code, Cursor, Windsurf, Aider, Codex, and Antigravity) working in this repository.

---

## 1. Project Overview

`eml-tmLanguage` (`email.tmBundle`) is a `.tmLanguage` syntax package and bundle for email message formats (`.eml`, `.msg`, `.mbx`, `.mboxz`) targeting **Sublime Text 3** (primary) and **TextMate 2**.

### Key Components

- **`email.tmBundle/info.plist`**: Bundle metadata (name, UUID, description, maintainer contact).
- **`email.tmBundle/Syntaxes/email.YAML-tmLanguage`**: Human-editable YAML source for the `.tmLanguage` email grammar.
- **`email.tmBundle/Syntaxes/email.tmLanguage`**: Compiled XML property list (`.plist`) grammar consumed directly by Sublime Text 3 and TextMate 2.
- **`tests/fixtures/*.eml`**: Sanitized email fixtures used for visual verification in Sublime Text 3 and TextMate 2.
- **`TODO.md`**: Feature parity backlog tracking Sublime Text 3 & TextMate 2-compatible improvements ported from `email.sublime-syntax`.

---

## 2. Technical Guidelines & Constraints for Agents

### Scope Naming
- Strictly follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) and [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions).
- Do not invent non-standard root scopes. Attach scopes to standard selectors (e.g., `keyword.other.eml`, `constant.numeric.ip-address.*`, `comment.block.eml`, `markup.underline.link.*`).
- Color schemes and themes depend on standard hierarchical scope prefixes for proper rendering across dark and light modes.

### `.tmLanguage` Format & Grammar Sync
- Keep `email.tmBundle/Syntaxes/email.YAML-tmLanguage` and `email.tmBundle/Syntaxes/email.tmLanguage` synchronized whenever modifying grammar rules.
- Never use `.sublime-syntax` or Sublime Text 4-only grammar keys (`push`, `pop`, `set`, `with_prototype`, `extends`, `version: 2`) in `.tmLanguage` grammars. Use standard `.tmLanguage` `match`, `begin`/`end`, `captures`, `repository`, and `include` constructs compatible with Oniguruma in both Sublime Text 3 and TextMate 2.

### Regular Expressions & ReDoS Guardrails
- Avoid unbounded quantifier nesting (`(?:a+)+`) or ambiguous overlapping regex branches that can cause catastrophic backtracking.
- Keep capture groups explicit, and prefer non-capturing groups `(?:...)` unless captures are mapped to scope keys.

### Whitespace & Formatting
- **YAML / `.YAML-tmLanguage`**: Strictly 2-space indentation, no tabs.
- **XML plist (`.tmLanguage`, `.plist`, `.tmPreferences`)**: Tab indentation, valid XML 1.0 plist format.
- **Line Endings**: Unix `LF` only (enforced by `.editorconfig` and `.gitattributes`).

---

## 3. Verification & Validation Commands

When modifying bundle metadata, grammar definitions, or workflow files, run the following checks:

### 1. Validate XML Property Lists
```bash
python3 -c 'import plistlib; plistlib.load(open("email.tmBundle/info.plist", "rb")); plistlib.load(open("email.tmBundle/Syntaxes/email.tmLanguage", "rb")); print("OK")'
```
On macOS, you can also run:
```bash
plutil -lint email.tmBundle/info.plist email.tmBundle/Syntaxes/email.tmLanguage
```

### 2. Validate YAML Grammar Source
```bash
python3 -c 'import yaml; yaml.safe_load(open("email.tmBundle/Syntaxes/email.YAML-tmLanguage", "r", encoding="utf-8")); print("OK")'
```

---

## 4. Pull Request & Contribution Rules

- **Branch Protection & Direct Pushes**: AI agents must **never** push commits directly to the default branch (`master` or `main`). All work must be developed on a dedicated feature or topic branch and submitted via a Pull Request.
- **No Self-Merging**: AI agents must **never** merge Pull Requests into the default branch (`master` or `main`). PR reviews, approvals, and merging are strictly reserved for human maintainers, as merging to the default branch automatically triggers `.github/workflows/release.yml` to tag and publish the release.
- **Focused Scope**: Keep changes focused on a single feature, scope fix, or enhancement.
- **Changelog & Full Release Preparation**:
  - AI agents **must** do all the work required to prepare a complete release in their PRs.
  - Determine and propose the appropriate [Semantic Versioning](https://semver.org/) bump based on the scope of changes:
    - **Patch** (`0.2.x` -> `0.2.x+1`): Backwards-compatible bug fixes, test additions, documentation updates, or refactoring.
    - **Minor** (`0.2.x` -> `0.3.0`): Backwards-compatible new features, new header grammars, or new bundle/editor capabilities.
    - **Major** (`0.x.y` -> `1.0.0`): Breaking changes, root scope migrations, or major architectural milestones.
  - Stage the proposed version directly in `CHANGELOG.md` with today's date in `YYYY-MM-DD` (e.g., `## [0.2.1] - 2026-12-02`), document all added/changed/fixed items under standard subheadings, and update the comparison links at the bottom of `CHANGELOG.md`.
  - Keep these entries synchronized and accurate as the PR evolves across commits and reviews.
  - *Note*: Agents propose the version and stage the release notes; the maintainer reviews and merges the PR. Merging into `master` automatically triggers `.github/workflows/release.yml`, which tags the commit and publishes the GitHub Release.
- **Security**: Never file public issues or PRs for security vulnerabilities or ReDoS exploits. Refer to `SECURITY.md` for private disclosure via GitHub Security Advisories.
