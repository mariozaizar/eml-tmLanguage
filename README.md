# eml-tmLanguage

**Email syntax highlighting for Sublime Text 3 and TextMate 2.**

![eml-tmLanguage preview](.github/social.png)

A `.tmLanguage` grammar (`email.tmBundle`) for raw `.eml`, `.msg`, `.mbx`, and `.mboxz` email files, focused on **[Sublime Text 3](https://www.sublimetext.com/3)** with full compatibility for **[TextMate 2](https://macromates.com/)**.

---

## Screenshots

### Sublime Text 3 *(3.2.2)*

![eml-tmLanguage demo in Sublime Text 3.2.2](.github/ST3-demo.png)

### TextMate 2 *(2.0.23)*

![eml-tmLanguage demo in TextMate 2.0.23](.github/TM2-demo.png)

---

## Highlights

- **Sublime Text 3 & TextMate 2 Native** — Uses the standard `.tmLanguage` XML property list grammar format with no Sublime Text 4 dependencies.
- **RFC & Extension Headers** — Highlights standard RFC email headers, `X-*` extension headers, and authentication headers (`*-Signature`, `Authentication-Results`, `DomainKey-Signature`, `Received-SPF`).
- **Addresses & MIME Delimiters** — Highlights email addresses (`user@domain`, `<user@domain>`) and MIME `boundary=` declarations.
- **Encoded Content** — Recognizes Quoted-Printable hex escapes (`=XX`), Base64 encoded-words, and Base64 payload lines.
- **Theme-Native** — Uses standard scopes so email files adapt naturally across light and dark Sublime Text 3 and TextMate 2 color schemes.

See **[FEATURES.md](FEATURES.md)** for full details on current support, and **[TODO.md](TODO.md)** for planned modernization and feature parity work.

---

## Installation

### Sublime Text 3

Clone this repository into your Sublime Text 3 `Packages` directory (macOS example):

```bash
git clone https://github.com/mariozaizar/eml-tmLanguage.git "$HOME/Library/Application Support/Sublime Text 3/Packages/Email"
```

### TextMate 2 (macOS)

1. Download or clone this repository.
2. Double-click `email.tmBundle` (or right-click and choose **Open With → TextMate**).
3. Click **Yes** when prompted to install the **Email (TextMate)** bundle.

For Linux/Windows Sublime Text 3 paths, local development symlinks, and verification steps, see **[INSTALL.md](INSTALL.md)**.

---

## FAQ

### Using Sublime Text 4 or `bat`?

Sublime Text 4 (Build 4143+) and `bat` are supported by the dedicated **[email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax)** repository (available on Package Control as **EML (E-Mail)**). `eml-tmLanguage` focuses on **Sublime Text 3** and **TextMate 2** via `.tmLanguage`.

### Why does this repository include both `.YAML-tmLanguage` and `.tmLanguage`?

`email.YAML-tmLanguage` is the human-readable YAML source format, while `email.tmLanguage` is the XML property list consumed directly by Sublime Text 3 and TextMate 2. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for details.

---

## Links

- **Documentation**: [FEATURES.md](FEATURES.md) · [INSTALL.md](INSTALL.md) · [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [TODO.md](TODO.md)
- **Community & Policies**: [ACCESSIBILITY.md](ACCESSIBILITY.md) · [SECURITY.md](SECURITY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [LICENSE.md](LICENSE.md)
- **Sibling Packages**: [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax) *(Sublime Text 4 & `bat`)* · [language-eml](https://github.com/mariozaizar/language-eml) *(Pulsar)*
- **Created by**: [@mariozaizar](https://about.me/mariozaizar)
