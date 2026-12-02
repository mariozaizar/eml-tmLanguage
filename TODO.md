# TODO

Feature parity tracker for `eml-tmLanguage` (`email.tmBundle`) targeting **Sublime Text 3** (primary) and **TextMate 2** using standard `.tmLanguage`, `.tmPreferences`, and ST3 Python 3.3 plugin capabilities.

---

## Completed Parity Items

### 1. Bundle Integrity & Build Tooling
- [x] **Synchronize YAML & XML Plist Grammars**: Rebuilt `email.tmBundle/Syntaxes/email.YAML-tmLanguage` and compiled `email.tmBundle/Syntaxes/email.tmLanguage`, removing legacy `.sublime-syntax`-only `push` / `with_prototype` rules.
- [x] **Clean Up `email.tmBundle/info.plist`**: Updated bundle description for Sublime Text 3 & TextMate 2 and properly ROT13-encoded `contactEmailRot13`.
- [x] **Automated YAML → Plist Conversion & CI Drift Check**: Added `scripts/build_grammar.py` (`--check` enforced in CI and unit tests) and `scripts/link_sublime.sh`.
- [x] **ReDoS Security Audit**: Eliminated nested quantifiers (such as `(.*)?-Signature`) and validated all grammar regexes against Oniguruma.

### 2. Scope Naming Alignment
- [x] **Standardize Scope Hierarchy**: Aligned root scope to `text.eml` and standardized token scopes to the Sublime Text / TextMate naming guidelines and `email.sublime-syntax` scope contract.
- [x] **Uniform Header Scoping**: Harmonized standard, `X-*`, and authentication headers (`ARC-*`, `Authentication-Results`, `DKIM`/`DomainKey`/`Message-Signature`, `Received-SPF`) under `meta.mapping.key.header.eml` / `keyword.other.eml`.
- [x] **Semantic `Subject:` & `Message-ID:` Scopes**: Scoped `Subject:` values as `markup.heading.eml` and `Message-ID:` identifiers (`<id@domain>`) as `entity.name.label.eml`.

### 3. Header & RFC 5322 Grammar Modernization
- [x] **Header Section & Folded Multi-Line Headers**: Parsed top-level and MIME part headers within `meta.block.header.eml` with folded multi-line continuations.
- [x] **RFC 5322 Header Comments**: Scoped parenthesized header comments (`comment.block.eml`) with unclosed-comment recovery.
- [x] **Structured `Received:` Trace Headers (RFC 5321 §4.4 / RFC 5322 §3.6.7)**: Highlighted hop clauses, relay domains, transmission protocols, queue IDs, TLS tokens/comment parameters, relay IPs, and trailing timestamps.
- [x] **RFC 5322 Timestamps**: Parsed full email dates with punctuation/offset scoping and false-positive guards.
- [x] **IP Addresses & URIs**: Highlighted IPv4, IPv6, bracketed `[IPv6:...]` literals, email addresses (`mailto:` & `<user@domain>`), and HTTP(S) URIs.

### 4. RFC 2047 International Text & Transfer Encodings
- [x] **Quoted-Printable & Base64 Encoded-Words**: Supported both `?Q?` and `?B?` encodings with single-line boundary enforcement per RFC 2047 §5.
- [x] **Full IANA Charset & RFC 2231 Language Tag Support**: Expanded charset matching to all IANA token charsets and language tags (`utf-8*en`).
- [x] **Encoded-Words in `Subject:` & Folded Headers**: Highlighted encoded-words and comments inside `Subject:` and multi-line continuations.
- [x] **Transfer Encoding Values & Quoted-Printable Soft Breaks**: Scoped `quoted-printable` / `base64` values and highlighted `=XX` escapes and soft line breaks (`=$`).

### 5. MIME Multipart & Embedded Languages
- [x] **Header-Driven Single-Part & Multipart Routing**: Routed top-level and part-level `Content-Type` / `Content-Transfer-Encoding` in any order (HTML, XML, Base64 image, Quoted-Printable, plain text).
- [x] **RFC 2046 Boundaries & Nested Multipart Containers**: Supported full `bcharsnospace` boundaries, nested multipart containers, empty parts, and epilogue isolation.
- [x] **Embedded Language Highlighting**: Embedded `text.html.basic`, `text.xml`, `source.diff`, `text/calendar` (iCal), and `message/rfc822` (attached `.eml`).
- [x] **Structured Base64 Blocks**: Scoped `meta.block.base64.eml` and `meta.block.base64.image.eml` payloads.

### 6. Editor Ergonomics (Sublime Text 3 & TextMate 2)
- [x] **Native Comment Toggling (`email.tmBundle/Preferences/Comments.tmPreferences`)**: Enabled `Cmd+/` / `Ctrl+/` toggling for reply quoting (`> `) and header comments (`( ... )`).
- [x] **Code Folding (`foldingStartMarker` / `foldingStopMarker`)**: Added regex folding markers for MIME boundaries and multi-line comments.
- [x] **Symbol List Indexing (`email.tmBundle/Preferences/Symbol List - *.tmPreferences`)**: Indexed `Header Section`, `Message-ID`, `Multipart`, `Part`, implicit `Part: text/plain`, and named `Attachment` entries while hiding noisy embedded symbols.
- [x] **Sublime Text 3 Python 3.3 Plugin (`email_plugin.py`, `Default.sublime-commands`, `Context.sublime-menu`)**: Ported hover previews (Base64 images/text + Local/UTC timestamps), in-place decoders (`Decode Base64`, `Decode Encoded-Words`, `Decode Quoted-Printable`), and `Export Attachment to File`.

### 7. Automated Testing & Fixtures
- [x] **Automated Grammar & Plugin Tests**: Added 8 `tests/syntax_test_*.eml` suites executed on **Sublime Text 3 (Build 3211)** in CI alongside 30 Python unit tests (`tests/test_plugin.py`) including Python 3.3 AST compatibility enforcement.
- [x] **Expanded Sanitized Fixtures (`tests/fixtures/*.eml`)**: Ported all 17 sanitized test fixtures.

---

## Remaining Follow-Up

- [ ] **Refresh Demo Screenshots**: Update `.github/ST3-demo.png` and `.github/TM2-demo.png` to showcase the modernized highlighting and Sublime Text 3 hover previews/commands.
- [ ] **Optional TextMate 2 Bundle Commands (`email.tmBundle/Commands/`)**: Evaluate adding native TextMate 2 shell/Python bundle commands for in-place Base64/RFC 2047/QP decoding.

---

## Out of Scope (Sublime Text 4 Specific)

The following features in `email.sublime-syntax` depend on Sublime Text 4 APIs (`>= 4077` / `>= 4143`) and are intentionally not tracked here:

- Sublime Text 4 `version: 2` DFA syntax format and `extends:` companion syntax (`email_qp.sublime-syntax` for Quoted-Printable HTML inheritance).
- Sublime Text 4 scope-based folding (`foldScopes`, Build 4143+) — Sublime Text 3 and TextMate 2 use regex `foldingStartMarker` / `foldingStopMarker` instead.
- Sublime Text 4 Python 3.8 plugin host (`.python-version`) and ST4-only plugin APIs.
- `bat` (`syntect`) `.sublime-syntax` integration (maintained in `email.sublime-syntax`).
