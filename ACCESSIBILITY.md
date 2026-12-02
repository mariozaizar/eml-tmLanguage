# Accessibility

`eml-tmLanguage` is committed to providing an accessible, inclusive experience for all users and contributors, following [GitHub's accessibility best practices](https://accessibility.github.com/) and [WCAG 2.1](https://www.w3.org/TR/WCAG21/) principles wherever applicable to a TextMate language bundle.

---

## Accessibility in TextMate

- **Theme & High-Contrast Independence**: All syntax rules use standard TextMate scope names rather than hardcoded foreground or background colors. Your chosen light, dark, high-contrast, or color-vision-friendly TextMate theme always controls contrast and legibility.
- **No Motion or Flashing**: Syntax highlighting is entirely static, with no animations or auto-refreshing visual elements.
- **Keyboard-Accessible Scope Inspection**: You can inspect the exact scope at any position using TextMate's keyboard shortcut (`Ctrl+Shift+P`).

---

## Documentation Accessibility

- Repository documentation is written in clean, semantic Markdown with logical heading hierarchies (`#`, `##`, `###`) for screen readers and keyboard navigation.
- Screenshots and banner images include descriptive `alt` text.

---

## Known Limitations

- **Editor Host Accessibility**: VoiceOver support, focus management, keyboard navigation, and macOS accessibility APIs are controlled by TextMate itself rather than individual language bundles.

---

## Feedback & Reporting Accessibility Issues

If you encounter an accessibility barrier—such as unclear scope contrast, broken documentation structure, or missing alt text—please let us know:

- Open an issue using our [Bug report](https://github.com/mariozaizar/eml-tmLanguage/issues/new?template=bug_report.yml) or [Feature request](https://github.com/mariozaizar/eml-tmLanguage/issues/new?template=feature_request.yml) form.
- Include your macOS version, TextMate build, active theme, and any assistive technology you use so we can reproduce and address the issue accurately.
