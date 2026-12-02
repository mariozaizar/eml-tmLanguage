# GitHub Copilot Instructions

These instructions guide GitHub Copilot (Workspace, IDE chat, code completion, and PR reviews) for `eml-tmLanguage` (`email.tmBundle`), targeting **Sublime Text 3** and **TextMate 2**.

For complete operational details, verification commands, and architectural constraints, refer to [AGENTS.md](../AGENTS.md).

---

## Key Conventions

1. **Scope Naming**:
   - Strictly follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) and [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions).
   - Use standard hierarchical scope selectors (e.g., `keyword.other.eml`, `constant.numeric.*`, `markup.underline.link.*`, `comment.block.eml`).
   - Never invent arbitrary top-level scope names.

2. **Grammar Synchronization & Format**:
   - `email.tmBundle/Syntaxes/email.YAML-tmLanguage` is the human-editable YAML source; `email.tmBundle/Syntaxes/email.tmLanguage` is the XML property list (`.plist`) grammar consumed directly by Sublime Text 3 and TextMate 2.
   - Keep both files synchronized whenever grammar rules change, and never introduce `.sublime-syntax` / Sublime Text 4-only keys (`push`, `pop`, `set`, `with_prototype`, `extends`, `version: 2`) into `.tmLanguage` grammars.

3. **Regex Safety**:
   - Prevent ReDoS by avoiding nested repetition operators (`(a+)+`) or unbounded overlapping alternatives.
   - Use non-capturing groups `(?:...)` unless captures are specifically mapped to scopes.

4. **Code Style & Formatting**:
   - YAML / `.YAML-tmLanguage` files: 2-space indentation, no tabs.
   - XML plist files (`.tmLanguage`, `.plist`, `.tmPreferences`): tab indentation, valid XML 1.0 plist format.
   - Always use Unix `LF` line endings.

5. **PR & Versioning Guidelines**:
   - Never push commits directly to the default branch (`master`/`main`) or attempt to merge PRs into the default branch; all work must be submitted through a branch PR, and merging is strictly reserved for human maintainers.
   - Perform end-to-end release preparation for every PR: determine the appropriate SemVer bump (Major, Minor, or Patch), stage the new version block in `CHANGELOG.md` with the current date (`YYYY-MM-DD`), and update comparison links.
   - Keep changelog entries and PR descriptions synchronized as the PR evolves.
   - Merging to `master` automatically tags and publishes the release via GitHub Actions.
