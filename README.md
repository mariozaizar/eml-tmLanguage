# Email.tmBundle

**Email syntax highlighting for TextMate 2.**

![Email.tmBundle preview](.github/social.png)

Syntax highlighting grammar (`eml-tmLanguage`) for raw `.eml`, `.msg`, `.mbx`, and `.mboxz` email files in [TextMate](https://macromates.com/).

---

## Screenshots

![Email.tmBundle demo in TextMate](.github/demo.png)

---

## Highlights

- **RFC & Extension Headers** — Highlights standard RFC email headers, `X-*` extension headers, and authentication headers (`*-Signature`, `Authentication-Results`, `DomainKey-Signature`, `Received-SPF`).
- **Addresses & MIME Delimiters** — Highlights email addresses (`user@domain`, `<user@domain>`) and MIME `boundary=` declarations.
- **Encoded Content** — Recognizes Quoted-Printable hex escapes (`=XX`), Base64 encoded-words, and Base64 payload lines.
- **Theme-Native** — Uses standard TextMate scopes so email files adapt naturally across light and dark themes.

See **[FEATURES.md](FEATURES.md)** for full details on current support, and **[TODO.md](TODO.md)** for planned modernization and feature parity work.

---

## Installation

1. Download or clone this repository.
2. Double-click `email.tmBundle` (or right-click and choose **Open With → TextMate**).
3. Click **Yes** when prompted to install the **Email (TextMate)** bundle.
4. Open any `.eml`, `.msg`, `.mbx`, or `.mboxz` file and confirm **Email (TextMate)** is active in the language menu.

For manual installation via `git clone` into TextMate's `Bundles` directory, see **[INSTALL.md](INSTALL.md)**.

---

## FAQ

### Looking for Sublime Text support?

Sublime Text support moved to the dedicated **[email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax)** repository (available via Package Control as **EML (E-Mail)**). This repository focuses exclusively on TextMate (`email.tmBundle` / `.tmLanguage`).

### Why does this bundle include both `.YAML-tmLanguage` and `.tmLanguage`?

`email.YAML-tmLanguage` is the human-readable YAML source format, while `email.tmLanguage` is the XML property list consumed directly by TextMate. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for details.

---

## Links

- **Documentation**: [FEATURES.md](FEATURES.md) · [INSTALL.md](INSTALL.md) · [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [TODO.md](TODO.md)
- **Community & Policies**: [ACCESSIBILITY.md](ACCESSIBILITY.md) · [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [LICENSE.md](LICENSE.md)
- **Sibling Packages**: [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax) *(Sublime Text 4 & `bat`)* · [language-eml](https://github.com/mariozaizar/language-eml) *(Pulsar)*
- **Created by**: [@mariozaizar](https://about.me/mariozaizar)
