# AGENTS.md

This document provides operational context, technical constraints, verification protocols, and contribution rules for AI coding agents (such as GitHub Copilot, Claude Code, Cursor, Windsurf, Aider, Codex, and Antigravity) working in this repository.

## 1. Project Overview

`eml-tmLanguage` (`email.tmBundle`) is a `.tmLanguage` syntax package, editor bundle, and Sublime Text 3 Python 3.3 plugin for email message formats (`.eml`, `.msg`, `.mbx`, `.mbox`, `.mboxz`) targeting **Sublime Text 3** (primary) and **TextMate 2**.

### Key Components

- **`email.tmBundle/info.plist`**: Bundle metadata (name, UUID, description, maintainer contact).
- **`email.tmBundle/Syntaxes/email.YAML-tmLanguage`**: Human-editable YAML source for the `.tmLanguage` email grammar (`scopeName: text.eml`).
- **`email.tmBundle/Syntaxes/email.tmLanguage`**: Compiled XML property list (`.plist`) grammar consumed directly by Sublime Text 3 and TextMate 2 (generated via `scripts/build_grammar.py`).
- **`email.tmBundle/Preferences/*.tmPreferences`**: Comment toggling and `Goto Symbol` / symbol popup preferences compatible with Sublime Text 3 and TextMate 2.
- **`email_plugin.py`**, **`Default.sublime-commands`**, **`Context.sublime-menu`**: Python 3.3-compatible Sublime Text 3 plugin providing hover previews (Base64 images/text, Local + UTC timestamps), in-place decoders, and attachment export (ignored by TextMate 2).
- **`scripts/build_grammar.py`** & **`scripts/link_sublime.sh`**: Reproducible YAML → plist compiler (`--check` enforced in CI) and local dev symlink helper.
- **`tests/syntax_test_*.eml`** & **`tests/test_plugin.py`**: Sublime Text 3 (Build 3211) syntax test suite and Python unit/compatibility tests.
- **`tests/fixtures/emails/`**: Centralized raw email fixture corpus synced from the `emails/` directory of [`mariozaizar/emails`](https://github.com/mariozaizar/emails) release archives (updated via `.github/workflows/sync-fixtures.yml` or `./scripts/sync_fixtures.sh`) for visual verification and unit testing.

## 2. Technical Guidelines & Constraints for Agents

### Scope Naming
- Strictly follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) and [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions).
- Do not invent non-standard root scopes. All scopes attach under `text.eml` and standard selectors (`keyword.other.eml`, `constant.numeric.ip-address.*`, `comment.block.eml`, `markup.underline.link.*`, etc.).

### `.tmLanguage` Format, Grammar Sync & Python 3.3 Compatibility
- Always run `python3 scripts/build_grammar.py` after editing `email.tmBundle/Syntaxes/email.YAML-tmLanguage` so `email.tmLanguage` stays synchronized.
- Never use `.sublime-syntax` or Sublime Text 4-only grammar/preference keys (`push`, `pop`, `set`, `with_prototype`, `extends`, `version: 2`, `foldScopes`).
- Keep `email_plugin.py` strictly compatible with **Sublime Text 3's Python 3.3 runtime**: no f-strings, no `re.fullmatch`, no `b64decode(..., validate=True)`, no zero-argument `datetime.astimezone()`, no Python 3.4+ AST syntax.

### Regular Expressions & ReDoS Guardrails
- Avoid unbounded quantifier nesting (`(?:a+)+`) or ambiguous overlapping regex branches that can cause catastrophic backtracking.
- Keep capture groups explicit, and prefer non-capturing groups `(?:...)` unless captures are mapped to scope keys.

### Whitespace & Formatting
- **YAML / `.YAML-tmLanguage`**: Strictly 2-space indentation, no tabs.
- **XML plist (`.tmLanguage`, `.plist`, `.tmPreferences`)**: Tab indentation, valid XML 1.0 plist format.
- **Python (`email_plugin.py`, `scripts/*.py`, `tests/*.py`)**: Strictly 4-space indentation, PEP 8 compliant.
- **Line Endings**: Unix `LF` only (enforced by `.editorconfig` and `.gitattributes`).

## 3. Verification & Validation Commands

When modifying grammar definitions, preferences, plugin code, or workflow files, run:

```bash
python3 scripts/build_grammar.py --check
python3 -m py_compile email_plugin.py scripts/build_grammar.py
python3 -m unittest discover -s tests -p "test_*.py" -v
```
On macOS, also lint plists:
```bash
plutil -lint email.tmBundle/info.plist email.tmBundle/Syntaxes/email.tmLanguage email.tmBundle/Preferences/*.tmPreferences
```

## 4. Pull Request & Contribution Rules

- **AI Contribution Policy**: All AI-assisted contributions must follow [AI_POLICY.md](AI_POLICY.md) (human accountability, local verification, human communication, and no unattended bot submissions).
- **Branch Protection & Direct Pushes**: AI agents must **never** push commits directly to the default branch (`main`). All work must be developed on a dedicated feature or topic branch and submitted via a Pull Request.
- **No Self-Merging**: AI agents must **never** merge Pull Requests into the default branch (`main`). PR reviews, approvals, and merging are strictly reserved for human maintainers, as merging to the default branch automatically triggers `.github/workflows/release.yml` to tag and publish the release.
- **Focused Scope**: Keep changes focused on a single feature, scope fix, or enhancement.
- **Changelog & Full Release Preparation**:
  - AI agents **must** do all the work required to prepare a complete release in their PRs.
  - **Version Ceiling (`< v0.3.0`)**: This repository **must never** reach `>= v0.3.0` (`0.2.x` line only) because Sublime Text 4 took over at `v0.3.0+` via Package Control routing (`email.sublime-syntax`). Always increment the patch version (`0.2.x` → `0.2.x+1`) regardless of change scope.
  - Stage the proposed version directly in `CHANGELOG.md` with today's date in `YYYY-MM-DD`, document all added/changed/fixed items under standard subheadings with PR links, and update the comparison links at the bottom of `CHANGELOG.md`.
  - Keep these entries synchronized and accurate as the PR evolves across commits and reviews.
- **Security**: Never file public issues or PRs for security vulnerabilities or ReDoS exploits. Refer to `SECURITY.md` for private disclosure via GitHub Security Advisories.
