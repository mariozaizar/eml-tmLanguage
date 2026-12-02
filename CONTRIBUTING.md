# Contributing to eml-tmLanguage

Thank you for considering contributing to `eml-tmLanguage` (`email.tmBundle`)!

---

## Development Setup

### Sublime Text 3 (Primary)
Symlink or clone this repository into your Sublime Text 3 `Packages` directory so grammar edits reload immediately:
- **macOS**:
  ```bash
  ln -s "$PWD" "$HOME/Library/Application Support/Sublime Text 3/Packages/Email"
  ```
- **Linux**:
  ```bash
  ln -s "$PWD" "$HOME/.config/sublime-text-3/Packages/Email"
  ```
- **Windows**: Clone or junction this directory to `%APPDATA%\Sublime Text 3\Packages\Email`.

### TextMate 2 (macOS)
Symlink `email.tmBundle` into TextMate's `Bundles` directory:
```bash
mkdir -p "$HOME/Library/Application Support/TextMate/Bundles"
ln -s "$PWD/email.tmBundle" "$HOME/Library/Application Support/TextMate/Bundles/email.tmBundle"
```

---

## Editing & Compiling the Grammar

- **YAML source**: `email.tmBundle/Syntaxes/email.YAML-tmLanguage`
- **Compiled XML plist**: `email.tmBundle/Syntaxes/email.tmLanguage` (consumed directly by Sublime Text 3 and TextMate 2)

Whenever you update `email.YAML-tmLanguage`, regenerate `email.tmLanguage` so both files stay synchronized:

- Using Sublime Text's `PackageDev` package: open `email.YAML-tmLanguage` and run **Convert to Property List**.
- Or convert via a YAML-to-plist script (using Python's `yaml` and `plistlib`) and verify XML validity:
  ```bash
  plutil -lint email.tmBundle/info.plist email.tmBundle/Syntaxes/email.tmLanguage
  ```

---

## Testing & Verifying Changes

### 1. Validate Bundle & Grammar Files
Validate that all XML property list files and the YAML source parse cleanly:
```bash
python3 -c 'import plistlib; plistlib.load(open("email.tmBundle/info.plist", "rb")); plistlib.load(open("email.tmBundle/Syntaxes/email.tmLanguage", "rb")); print("OK")'
```

### 2. Visual Verification
Open sample emails in [tests/fixtures/](tests/fixtures/) (starting with [tests/fixtures/email.eml](tests/fixtures/email.eml)) in **Sublime Text 3** and **TextMate 2** to verify highlighting across headers, MIME boundaries, HTML, and Base64 payloads.

### 3. Inspecting Scopes
Place the cursor over any token in an email file and press:
- **Sublime Text 3 (macOS)**: <kbd>Cmd</kbd> + <kbd>Option</kbd> + <kbd>P</kbd>
- **Sublime Text 3 (Windows / Linux)**: <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd>
- **TextMate 2 (macOS)**: <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>P</kbd>

The status bar or tooltip displays the exact scope hierarchy at that position.

---

## Guidelines & Best Practices

- **Scope Naming**: Follow the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) and [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions) so color schemes render tokens consistently across light and dark modes.
- **Sublime Text 3 & TextMate 2 Compatibility**: Keep syntax rules compatible with the standard `.tmLanguage` Oniguruma format (do not introduce `.sublime-syntax` or Sublime Text 4-only keys such as `push`, `pop`, `set`, `with_prototype`, `extends`, or `version: 2`).
- **Regular Expressions**: Avoid unbounded quantifier nesting (`(a+)+`) or ambiguous overlapping branches to prevent catastrophic backtracking (ReDoS).

---

## Code of Conduct

This project adheres to the Contributor Covenant Code of Conduct. By participating, you are expected to uphold this code. Please review [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for details.

---

## Security Vulnerabilities

If you discover a potential security vulnerability, please do not open a public issue. Refer to our [Security Policy](SECURITY.md) for instructions on confidential disclosure.

---

## Submitting Pull Requests

1. Create a feature branch from `master`.
2. Keep PRs focused on a single change or fix.
3. Attach **before / after screenshots** illustrating any visual changes in highlighting.
4. Include minimal, sanitized `.eml` snippets in the PR description if introducing rules for new email headers or constructs.
5. Fill out the checklist in the [Pull Request Template](.github/PULL_REQUEST_TEMPLATE.md).

### Pull Request Lifecycle & Review Strategy

To keep contribution simple and welcoming for external contributors:
- **Focus purely on code & tests**: External contributors do not need to edit `CHANGELOG.md` or manage version tags in their PR.
- **Clean Merge**: Maintainers review and merge PRs directly into `master` as-is, preserving commit authorship and GitHub contribution credit.
- **Release Tracking**: Maintainers curate `CHANGELOG.md`, credits, and release versions following merge.

---

## Release Process

For versioning conventions, changelog management, and automated release details, see [RELEASE.md](RELEASE.md).

---

## References

- [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html)
- [TextMate Language Grammars Manual](https://macromates.com/manual/en/language_grammars)
- [TextMate Scope Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions)
- [RFC 5322: Internet Message Format](https://tools.ietf.org/html/rfc5322)
- [RFC 2045: MIME Part One](https://tools.ietf.org/html/rfc2045)
- [RFC 2047: MIME Message Header Extensions for Non-ASCII Text](https://tools.ietf.org/html/rfc2047)
