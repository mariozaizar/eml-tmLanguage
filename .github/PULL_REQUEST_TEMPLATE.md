### Description of the Change

<!--
We must be able to understand the design of your change from this description. If we can't get a good idea of what the code will be doing from the description here, the pull request may be closed at the maintainers' discretion. Keep in mind that the maintainer reviewing this PR may not be familiar with or have worked with the code here recently, so please walk us through the concepts.
-->

### Tasks

<!-- Check off completed items and add any PR-specific tasks below -->

- [ ] Recompiled `email.tmBundle/Syntaxes/email.tmLanguage` via `python3 scripts/build_grammar.py` and verified `python3 scripts/build_grammar.py --check`
- [ ] Updated or added syntax test assertions in `tests/syntax_test_*.eml` (if modifying syntax rules)
- [ ] Ran `python3 -m py_compile email_plugin.py` and `python3 -m unittest discover -s tests -p "test_*.py" -v` (preserving Sublime Text 3 Python 3.3 compatibility)
- [ ] Verified scope names follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) / [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions)
- [ ] Checked visual rendering in Sublime Text 3 and/or TextMate 2 with `tests/fixtures/emails/`

### Benefits

<!-- What benefits will be realized by the code change? -->

1. Include screenshots (Before/After) if applicable.
2. Attach minimal sanitized `.eml` examples if possible.

### Possible Drawbacks

<!-- What are the possible side-effects or negative impacts of the code change? -->

### References

<!-- Enter any applicable Issues & external references here -->

-
