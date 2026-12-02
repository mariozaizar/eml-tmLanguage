# Features

`eml-tmLanguage` (`email.tmBundle`) provides `.tmLanguage` syntax highlighting for raw email files in **[Sublime Text 3](https://www.sublimetext.com/3)** and **[TextMate 2](https://macromates.com/)**.

---

## Supported File Extensions

Automatically activates (`Email (TextMate)`, root scope `source.eml`) for:

- `.eml`
- `.msg`
- `.mbx`
- `.mboxz`

---

## Current Syntax Highlighting

- **Standard Headers**: Highlights standard RFC header names (`From:`, `To:`, `Subject:`, `MIME-Version:`, `Content-Type:`, etc.).
- **Custom Extension Headers**: Distinguishes `X-*` headers (`X-Mailer:`, `X-Forwarded-For:`, etc.).
- **Authentication & Signature Headers**: Highlights `*-Signature:` (e.g., `DKIM-Signature:`), `Authentication-Results:`, `DomainKey-Signature:`, and `Received-SPF:`.
- **Email Addresses**: Highlights bare and angle-bracketed email addresses (`alice@example.com`, `<bob@example.com>`).
- **MIME Boundaries**: Highlights `boundary=` parameter values and `--boundary` / `--boundary--` delimiter lines.
- **Quoted-Printable Escapes**: Highlights `=XX` hexadecimal byte escapes.
- **Encoded-Words**: Recognizes Base64 RFC 2047 encoded-words (`=?utf-8?B?...?=`, `=?windows-1251?B?...?=`).
- **Base64 Payloads**: Highlights contiguous Base64-encoded body lines.
- **Theme-Friendly**: Uses standard scopes so highlighting follows your active light or dark Sublime Text 3 color scheme or TextMate 2 theme.

---

## Planned Features

For the backlog of grammar modernizations, RFC coverage, embedded MIME language support, and Sublime Text 3 / TextMate 2 ergonomics ported from [email.sublime-syntax](https://github.com/mariozaizar/email.sublime-syntax), see **[TODO.md](TODO.md)**.
