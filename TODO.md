# TODO

Backlog for bringing `eml-tmLanguage` (`email.tmBundle`) to feature parity with [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax) for **Sublime Text 3** (primary) and **TextMate 2** using standard `.tmLanguage` and `.tmPreferences` capabilities.

---

## 1. Bundle Integrity & Build Tooling

- [ ] **Synchronize YAML & XML Plist Grammars**: Reconcile `email.tmBundle/Syntaxes/email.YAML-tmLanguage` and `email.tmBundle/Syntaxes/email.tmLanguage`, removing legacy `.sublime-syntax`-only `push` / `with_prototype` rules referencing `Packages/HTML/HTML.sublime-syntax` and `Packages/JavaScript/JavaScript.sublime-syntax` that break standard `.tmLanguage` parsing.
- [ ] **Clean Up `email.tmBundle/info.plist`**: Normalize bundle metadata description (referencing Sublime Text 3 and TextMate 2) and properly ROT13-encode `contactEmailRot13`.
- [ ] **Automated YAML → Plist Conversion & CI Drift Check**: Add a reproducible script to compile `email.YAML-tmLanguage` to `email.tmLanguage` (without requiring `PackageDev`) and verify in CI that both files stay in sync.
- [ ] **ReDoS Security Audit**: Audit and harden all grammar regexes against catastrophic backtracking (including replacing nested quantifiers such as `(.*)?-Signature`).

---

## 2. Scope Naming Alignment

- [ ] **Standardize Scope Hierarchy**: Align root scope (`text.eml` vs `source.eml`) and token scopes to the [Sublime Text Scope Naming Guidelines](https://www.sublimetext.com/docs/scope_naming.html) / [TextMate Language Grammar Naming Conventions](https://macromates.com/manual/en/language_grammars#naming_conventions) and `email.sublime-syntax` scope contract.
- [ ] **Uniform Header Scoping**: Harmonize standard headers (`From`, `To`, `Cc`, `Bcc`, `Date`, `Subject`, `Message-ID`), custom `X-*` headers, and authentication headers (`DKIM-Signature`, `DomainKey-Signature`, `Authentication-Results`, `Received-SPF`, `ARC-Seal`, `ARC-Message-Signature`, `ARC-Authentication-Results`) under `meta.mapping.key.header.eml` / `keyword.other.eml` instead of legacy `invalid`, `storage`, and `keyword.control`.
- [ ] **Semantic `Subject:` & `Message-ID:` Scopes**: Scope `Subject:` values as `markup.heading.eml` and `Message-ID:` identifiers (`<id@domain>`) as `entity.name.label.eml`.

---

## 3. Header & RFC 5322 Grammar Modernization

- [ ] **Header Section & Folded Multi-Line Headers**: Parse top-level and MIME part headers within `meta.block.header.eml`, properly supporting multi-line folded header continuations (`\n[ \t]+`).
- [ ] **RFC 5322 Header Comments**: Scope parenthesized header comments (`( ... )`) as `comment.block.eml` with guards preventing unclosed comments from leaking across headers.
- [ ] **Structured `Received:` Trace Headers (RFC 5321 §4.4 / RFC 5322 §3.6.7)**:
  - Highlight hop clause keywords (`from`, `by`, `via`, `with`, `id`, `for`, `tls`) with safe boundary lookarounds so hyphenated hostnames aren't falsely split.
  - Scope relay domains (`entity.name.domain.eml`), mail protocols (`SMTP`, `ESMTP`, `ESMTPS`, `ESMTPSA`, `LMTP`, `UTF8SMTP` as `constant.language.protocol.eml`), queue/transaction IDs (`constant.other.id.eml`), and TLS metadata (`version=`, `cipher=`, `bits=`, `helo=` as `constant.language.tls.eml`).
  - Highlight relay IPv4/IPv6 addresses inside parenthesized `Received:` comments and trailing `; <date-time>` timestamps.
- [ ] **RFC 5322 Timestamps**: Parse full email dates (optional weekday, day, month, year, `HH:MM[:SS]`, numeric/named timezone offsets, wrapped dates) as `constant.numeric.date-time.eml` with strict lookahead guards to avoid false positives on plain numbers.
- [ ] **IP Addresses & URIs**: Highlight IPv4 addresses, IPv6 addresses, bracketed `[IPv6:...]` literals (RFC 5321), and `http(s)` / `mailto` / generic URIs (`markup.underline.link.*`).

---

## 4. RFC 2047 International Text & Transfer Encodings

- [ ] **Quoted-Printable & Base64 Encoded-Words**: Support both `?Q?` and `?B?` encodings per RFC 2047, enforcing single-line boundaries so unclosed encoded-words do not leak onto subsequent lines.
- [ ] **Full IANA Charset & RFC 2231 Language Tag Support**: Expand charset matching beyond `utf-8` / `windows-1251` to all IANA token charsets (case-insensitive `ISO-8859-*`, `Windows-125*`, `GB2312`, `GBK`, `Shift_JIS`, `EUC-JP`, `Big5`, `KOI8-R`, `US-ASCII`, etc.) and language tags (`utf-8*en`).
- [ ] **Encoded-Words in `Subject:` & Folded Headers**: Ensure encoded-words and comments highlight cleanly inside `Subject:` and multi-line folded headers.
- [ ] **Transfer Encoding Values & Quoted-Printable Soft Breaks**: Scope `quoted-printable` and `base64` header values (`constant.language.eml`) and highlight Quoted-Printable soft line breaks (`=$`) alongside `=XX` escapes.

---

## 5. MIME Multipart & Embedded Languages

- [ ] **Header-Driven Single-Part & Multipart Routing**: Inspect top-level and part-level `Content-Type` and `Content-Transfer-Encoding` headers (in any order, case-insensitively) to accurately route both multipart and standalone non-multipart emails (HTML, XML, Base64 images, Quoted-Printable, plain text).
- [ ] **RFC 2046 Boundaries & Nested Multipart Containers**: Expand boundary character support (`bcharsnospace`, including Outlook and JavaMail dotted delimiters), handle nested `multipart/mixed` → `multipart/related` → `multipart/alternative` containers cleanly, handle empty/headerless parts, and isolate epilogues after closing `--boundary--` delimiters.
- [ ] **Embedded Language Highlighting** (via `.tmLanguage` `include` rules, compatible with both Sublime Text 3 and TextMate 2):
  - `text/html` → `text.html.basic`
  - `text/xml` / `application/xml` → `text.xml`
  - `message/rfc822` (attached/forwarded emails) → recursive email grammar
  - `text/calendar` (`.ics` calendar invites per RFC 5545: `BEGIN:VCALENDAR`, `BEGIN:VEVENT`, properties, parameters)
  - `text/x-diff` / `text/x-patch` → `source.diff`
- [ ] **Structured Base64 Blocks**: Scope Base64 text and image payloads (`meta.block.base64.eml`, `meta.block.base64.image.eml`).

---

## 6. Editor Ergonomics (Sublime Text 3 & TextMate 2)

- [ ] **Native Comment Toggling (`email.tmBundle/Preferences/Comments.tmPreferences`)**: Enable `Cmd+/` / `Ctrl+/` comment toggling for reply quoting (`> `) and RFC 5322 header comments (`( ... )`).
- [ ] **Code Folding (`foldingStartMarker` / `foldingStopMarker`)**: Add regex folding markers supported by both Sublime Text 3 and TextMate 2 for MIME multipart boundaries, Base64 blocks, and multi-line comments.
- [ ] **Symbol List Indexing (`email.tmBundle/Preferences/Symbol List - *.tmPreferences`)**: Index `Header Section`, `Message-ID`, `Multipart` containers, `Part` bodies, and named `Attachment` entries in Sublime Text 3's `Goto Symbol` (`Cmd+R` / `Ctrl+R`) and TextMate 2's symbol popup (`Cmd+Shift+T`), while hiding noisy embedded symbols.
- [ ] **Interactive Decoding & Export Utilities** *(Optional — ST3 Python 3.3 plugin and/or TextMate bundle commands)*:
  - Hover previews (Base64 text/images and Local + UTC timestamps in Sublime Text 3)
  - Decode Base64 selection/block in place
  - Decode RFC 2047 Encoded-Words in place
  - Decode Quoted-Printable in place
  - Export attachment to file

---

## 7. Automated Testing, Fixtures & Visuals

- [ ] **Automated Grammar Tests**: Add CI-run scope assertion tests (e.g., Sublime Text 3 Build 3211 syntax test runner and/or `vscode-tmgrammar-test` Oniguruma runner) covering headers, `Received:` traces, encoded-words, nested multipart, non-multipart routing, and embedded formats.
- [x] **Expanded Sanitized Fixtures (`tests/fixtures/*.eml`)**: Port sanitized test fixtures for addresses, international charsets, folded `Subject:` encoded-words, `Received:` traces, nested multipart, non-multipart HTML/image/plain/QP, Base64/QP decoding, and text attachments (`.eml`, `.ics`, `.diff`).
- [ ] **Refresh Demo & Social Imagery**: Update `.github/ST3-demo.png`, `.github/TM2-demo.png`, and `.github/social.png` after grammar modernization is complete.

---

## Out of Scope (Sublime Text 4 Specific)

The following features in `email.sublime-syntax` depend on Sublime Text 4 APIs and are intentionally not tracked here:

- Sublime Text 4 `version: 2` DFA syntax format and `extends:` companion syntax (`email_qp.sublime-syntax` for Quoted-Printable HTML inheritance).
- Sublime Text 4 scope-based folding (`foldScopes`) — Sublime Text 3 and TextMate 2 use regex `foldingStartMarker` / `foldingStopMarker` instead.
- Sublime Text 4 Python 3.8 plugin host (`.python-version`) and ST4-only plugin APIs.
- `bat` (`syntect`) `.sublime-syntax` integration (maintained in `email.sublime-syntax`).
