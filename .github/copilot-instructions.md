# GitHub Copilot Instructions

These instructions guide GitHub Copilot (Workspace, IDE chat, code completion, and PR reviews) for `eml-tmLanguage` (`email.tmBundle`), targeting **Sublime Text 3** (primary) and **TextMate 2**.

For complete operational details, verification commands, and architectural constraints, refer to [AGENTS.md](../AGENTS.md).

---

## Key Conventions

1. **Scope Naming**:
   - Strictly follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) and [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions).
   - Use standard hierarchical scope selectors under `text.eml` (e.g., `keyword.other.eml`, `constant.numeric.*`, `markup.underline.link.*`, `comment.block.eml`).

2. **Grammar Synchronization & ST3/TextMate Format**:
   - `email.tmBundle/Syntaxes/email.YAML-tmLanguage` is the human-editable source; recompile `email.tmBundle/Syntaxes/email.tmLanguage` with `python3 scripts/build_grammar.py` after any grammar edit.
   - Never introduce `.sublime-syntax` or Sublime Text 4-only keys (`push`, `pop`, `set`, `with_prototype`, `extends`, `version: 2`, `foldScopes`).

3. **Python 3.3 Plugin Compatibility**:
   - `email_plugin.py` targets Sublime Text 3's Python 3.3 runtime: avoid f-strings, `re.fullmatch`, `b64decode(..., validate=True)`, and zero-argument `datetime.astimezone()`.
   - Verify with `python3 -m py_compile email_plugin.py` and `python3 -m unittest discover -s tests -p "test_*.py" -v`.

4. **Regex Safety & Formatting**:
   - Prevent ReDoS by avoiding nested repetition operators (`(a+)+`) or unbounded overlapping alternatives.
   - YAML: 2-space indentation; Python: 4-space PEP 8; XML plists: tabs; Unix `LF` line endings everywhere.

5. **PR & Versioning Guidelines**:
   - Never push commits directly to the default branch (`master`/`main`) or attempt to merge PRs; merging is strictly reserved for human maintainers.
   - Stage the proposed version block in `CHANGELOG.md` with today's date (`YYYY-MM-DD`) and update comparison links; merging to `master` triggers automated GitHub Releases via `.github/workflows/release.yml`.
