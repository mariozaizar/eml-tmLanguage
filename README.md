# eml-tmLanguage

Feature-rich email support for [Sublime Text 3](https://www.sublimetext.com/3) and [TextMate 2](https://macromates.com/), built on **TextMate grammars** and open email standards.

![eml-tmLanguage preview](.github/social.png)

## Highlights

### Headers & Delivery Traces
- Highlights standard, authentication (`DKIM`, `SPF`, `ARC`), custom `X-*`, MIME, and multi-hop `Received:` headers with relay IPs, protocols, TLS details, and timestamps.

### Nested MIME & Embedded Formats
- Separates nested multipart sections and highlights embedded HTML (including AMP HTML), XML, JSON, `.ics` invites, `.diff`/`.patch` files, and attached `.eml` messages.

### Hover Previews *(Sublime Text 3)*
- Preview inline Base64 images, decoded Base64 text blocks, decoded RFC 2047 encoded-words, and Local + UTC timestamps on hover.

### In-Place Decode & Export *(Sublime Text 3)*
- Decode Base64, Encoded-Words, and Quoted-Printable right in place, or export binary and text attachments straight to disk.

### Quick Navigation & Editing
- Jump through message structure with `Goto Symbol`, search folders by `Message-ID`, toggle comments (`Cmd+/` / `Ctrl+/`), and fold MIME boundaries and comments.

### Theme-Native
- Uses standard `text.eml` scopes so emails adapt naturally across light and dark Sublime Text 3 and TextMate 2 color schemes.

See **[FEATURES.md](FEATURES.md)** for the complete feature guide and editor comparison.

## Screenshots

![eml-tmLanguage demo in Sublime Text 3](.github/ST3-demo.png)
![eml-tmLanguage demo in TextMate 2](.github/TM2-demo.png)

## Installation

### Sublime Text 3

1. Open the Command Palette:
   - **macOS**: `Cmd+Shift+P`
   - **Windows / Linux**: `Ctrl+Shift+P`
2. Choose **Package Control: Install Package**.
3. Search for **EML (E-Mail)** and press `Enter`.

### TextMate 2 (macOS)

1. Download `email.tmBundle-vX.Y.Z.zip` from the latest **[GitHub Release](https://github.com/mariozaizar/eml-tmLanguage/releases/latest)** and unzip it.
2. Double-click `email.tmBundle` (or right-click and choose **Open With → TextMate**).
3. Click **Yes** when prompted to install the **Email** bundle.

For manual git setup, local development symlinks (`./scripts/link_sublime.sh`), and verification steps, see **[INSTALL.md](INSTALL.md)**.

## FAQ

- **Why do Quoted-Printable HTML attributes like `style=3D"..."` have misaligned quote highlighting?**
  The `.tmLanguage` format cannot inject Quoted-Printable rules inside `text.html.basic`'s internal tag contexts, so HTML sees `=3D` as an unquoted value before `"`. In Sublime Text 3, run **Email: Decode Quoted-Printable** from the Command Palette or right-click menu to unwrap and decode the part in place for full HTML highlighting.
- **Using Sublime Text 4 or bat?**
  Sublime Text 4 (Build 4143+) and bat are supported by the dedicated [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax) repository (available on Package Control as **EML (E-Mail)**). `eml-tmLanguage` focuses on **Sublime Text 3** and **TextMate 2** via `.tmLanguage`.
- **Why does this repository include both `.YAML-tmLanguage` and `.tmLanguage`?**
  `email.YAML-tmLanguage` is the human-readable YAML source format, while `email.tmLanguage` is the compiled XML property list consumed directly by Sublime Text 3 and TextMate 2 (generated reproducibly with `python3 scripts/build_grammar.py`). See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## References

- **Package Control**:
  - [EML (E-Mail)](https://packagecontrol.io/packages/EML%20(E-Mail))
- **Documentation**:
  - [FEATURES.md](FEATURES.md)
  - [INSTALL.md](INSTALL.md)
  - [CHANGELOG.md](CHANGELOG.md)
  - [CONTRIBUTING.md](CONTRIBUTING.md)
- **Community & Policies**:
  - [ACCESSIBILITY.md](ACCESSIBILITY.md)
  - [SECURITY.md](SECURITY.md)
  - [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
  - [LICENSE.md](LICENSE.md)
- **Sibling Packages**:
  - [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax) *(Sublime Text 4 & bat)*
  - [language-eml](https://github.com/mariozaizar/language-eml) *(Pulsar & Atom)*
  - [zed-email](https://github.com/mariozaizar/zed-email) *(Zed)*
- **Created by**: [@mariozaizar](https://about.me/mariozaizar)
