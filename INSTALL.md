# Installation

`eml-tmLanguage` (`email.tmBundle`) is built for **[TextMate 2](https://macromates.com/)** on macOS.

---

## Double-Click Installation (Recommended)

1. Download the latest release archive (or clone this repository).
2. Double-click `email.tmBundle` in Finder, or right-click and select **Open With → TextMate**.
3. Click **Yes** when TextMate asks: *"Would you like to install the 'Email (TextMate)' bundle?"*
4. Confirm installation in **TextMate → Settings (or Preferences) → Bundles** and search for **Email**.
5. Open any `.eml`, `.msg`, `.mbx`, or `.mboxz` file — TextMate will automatically select **Email (TextMate)** (or choose it manually from the language selector in the status bar).

---

## Manual Installation (Git Clone)

Clone the repository and copy or symlink `email.tmBundle` into TextMate's `Bundles` directory:

```bash
git clone https://github.com/mariozaizar/eml-tmLanguage.git
mkdir -p "$HOME/Library/Application Support/TextMate/Bundles"
ln -s "$PWD/eml-tmLanguage/email.tmBundle" "$HOME/Library/Application Support/TextMate/Bundles/email.tmBundle"
```

*(Symlinking is recommended for local development so edits to `email.tmBundle` are picked up directly by TextMate.)*

---

## Looking for Sublime Text or `bat`?

- **Sublime Text 4 & `bat`**: Install **[email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax)** (available on Package Control as **EML (E-Mail)**).
- **Pulsar**: Install **[language-eml](https://github.com/mariozaizar/language-eml)**.
