# Installation

`eml-tmLanguage` (`email.tmBundle`) targets [Sublime Text 3](https://www.sublimetext.com/3) and [TextMate 2](https://macromates.com/).

## Sublime Text 3

### Package Control (Recommended)

1. Open the Command Palette:
   - **macOS**: `Cmd+Shift+P`
   - **Windows / Linux**: `Ctrl+Shift+P`
2. Choose **Package Control: Install Package**.
3. Search for **EML (E-Mail)** and press `Enter`.

### Manual Installation (Git Clone)

Clone this repository directly into your Sublime Text 3 `Packages` directory:

#### macOS

```bash
git clone https://github.com/mariozaizar/eml-tmLanguage.git "$HOME/Library/Application Support/Sublime Text 3/Packages/Email"
```

#### Linux

```bash
git clone https://github.com/mariozaizar/eml-tmLanguage.git "$HOME/.config/sublime-text-3/Packages/Email"
```

#### Windows (Command Prompt)

```cmd
git clone https://github.com/mariozaizar/eml-tmLanguage.git "%APPDATA%\Sublime Text 3\Packages\Email"
```

*(For local development from a cloned repository, you can symlink it into Sublime Text 3 with `./scripts/link_sublime.sh`.)*

Once installed, open any `.eml`, `.msg`, `.mbx`, `.mbox`, or `.mboxz` file — Sublime Text 3 will automatically apply the grammar (or choose it manually via **View → Syntax → Email**).

## TextMate 2 (macOS)

### Double-Click Installation (Recommended)

Pre-packaged `email.tmBundle-vX.Y.Z.zip` archives and `SHA256SUMS.txt` checksums are attached to every release on **[GitHub Releases](https://github.com/mariozaizar/eml-tmLanguage/releases/latest)**:

1. Download `email.tmBundle-vX.Y.Z.zip` from the latest release (optionally verify it with `shasum -a 256 -c SHA256SUMS.txt`) and unzip it.
2. Double-click `email.tmBundle` in Finder, or right-click and select **Open With → TextMate**.
3. Click **Yes** when TextMate asks: *"Would you like to install the 'Email' bundle?"*
4. Confirm installation in **TextMate → Settings (or Preferences) → Bundles** and search for **Email**.
5. Open any `.eml`, `.msg`, `.mbx`, `.mbox`, or `.mboxz` file — TextMate will automatically select **Email** (or choose it manually from the language selector in the status bar).

### Manual Installation (Git Clone)

Clone the repository and symlink `email.tmBundle` into TextMate's `Bundles` directory:

```bash
git clone https://github.com/mariozaizar/eml-tmLanguage.git
mkdir -p "$HOME/Library/Application Support/TextMate/Bundles"
ln -s "$PWD/eml-tmLanguage/email.tmBundle" "$HOME/Library/Application Support/TextMate/Bundles/email.tmBundle"
```

## Looking for Sublime Text 4, bat, Pulsar, or Zed?

- **Sublime Text 4 & bat**: Install **[email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax)** (available on Package Control as **EML (E-Mail)**).
- **Pulsar**: Install **[language-eml](https://github.com/mariozaizar/language-eml)**.
- **Zed**: Install **[zed-email](https://github.com/mariozaizar/zed-email)**.
