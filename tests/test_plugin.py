import ast
import glob
import os
import plistlib
import re
import subprocess
import sys
import unittest
from datetime import datetime, timedelta, timezone

from email_plugin import (
    _to_local_datetime,
    decode_base64,
    decode_base64_to_bytes,
    decode_encoded_words,
    decode_quoted_printable,
    detect_image_mime,
    extract_attachment_filename,
    extract_charset,
    extract_quoted_printable_region,
    find_attachment_and_filename,
    find_base64_and_filename,
    format_relative_time,
    get_message_boundaries,
    get_mime_part_headers,
    is_attachment_mime_part,
    is_boundary_line,
    EmailDecodeBase64Command,
    EmailDecodeEncodedWordsCommand,
    EmailDecodeQuotedPrintableCommand,
    EmailExportAttachmentCommand,
    EmailExportBase64Command,
    EmailViewListener,
)


FIXTURES_ROOT = os.path.join(os.path.dirname(__file__), "fixtures", "emails")


class TestEmailPlugin(unittest.TestCase):

    def test_decode_quoted_printable(self):
        text = "Subject: Important: =?utf-8?q?Actualizaci=C3=B3n_del_sistema?= (urgent)"
        expected = "Subject: Important: Actualización del sistema (urgent)"
        self.assertEqual(decode_encoded_words(text), expected)

    def test_decode_base64_international(self):
        text = "Subject: Order confirmation =?utf-8?b?44GK55+l44KJ44Gb?="
        expected = "Subject: Order confirmation お知らせ"
        self.assertEqual(decode_encoded_words(text), expected)

    def test_decode_adjacent_encoded_words(self):
        text = "Subject: =?utf-8?b?UmVwb3J0IA==?= =?utf-8?q?Summary_2026?="
        expected = "Subject: Report Summary 2026"
        self.assertEqual(decode_encoded_words(text), expected)

    def test_decode_folded_multiline(self):
        text = "Subject: =?utf-8?b?UmVwb3J0IA==?=\n =?utf-8?q?Summary_2026?="
        expected = "Subject: Report Summary 2026"
        self.assertEqual(decode_encoded_words(text), expected)

    def test_decode_international_charsets(self):
        self.assertEqual(decode_encoded_words("Subject: =?GB2312?B?suLK1LGouOY=?="), "Subject: 测试报告")
        self.assertEqual(decode_encoded_words("Subject: =?Shift_JIS?B?k/qWe4zq?="), "Subject: 日本語")
        self.assertEqual(decode_encoded_words("Subject: =?KOI8-R?B?9OXz9A==?="), "Subject: ТЕСТ")
        self.assertEqual(decode_encoded_words("Subject: =?windows-1252?Q?caf=E9?="), "Subject: café")
        self.assertEqual(decode_encoded_words("Subject: =?US-ASCII?Q?Keith_Moore?="), "Subject: Keith Moore")

    def test_non_encoded_text_passthrough(self):
        text = "Subject: Regular Plain Text Subject"
        self.assertEqual(decode_encoded_words(text), text)

    def test_malformed_encoded_words(self):
        text = "Subject: =?invalid-syntax?="
        self.assertEqual(decode_encoded_words(text), text)

    def test_decode_base64_single_line(self):
        text = "VGhpcyBpcyBhIHRlc3Q="
        expected = "This is a test"
        self.assertEqual(decode_base64(text), expected)

    def test_decode_base64_multiline(self):
        text = (
            "PGh0bWw+CiAgPGhlYWQ+CiAgPC9oZWFkPgogIDxib2R5PgogICAgPHA+VGhpcyBpcy"
            "B0aGUg\nYm9keSBvZiB0aGUgbWVzc2FnZS48L3A+CiAgPC9ib2R5Pgo8L2h0bWw+Cg=="
        )
        expected = (
            "<html>\n  <head>\n  </head>\n  <body>\n    <p>This is the body"
            " of the message.</p>\n  </body>\n</html>\n"
        )
        self.assertEqual(decode_base64(text), expected)

    def test_decode_base64_unpadded(self):
        text = "VGhpcyBpcyBhIHRlc3Q"
        expected = "This is a test"
        self.assertEqual(decode_base64(text), expected)

    def test_decode_base64_non_base64_passthrough(self):
        text = "This is plain text with spaces and punctuation!"
        self.assertEqual(decode_base64(text), text)

    def test_decode_base64_binary_safeguard(self):
        png_b64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
        self.assertEqual(decode_base64(png_b64), png_b64)

    def test_decode_base64_to_bytes_binary(self):
        png_b64 = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII="
        raw = decode_base64_to_bytes(png_b64)
        self.assertTrue(raw.startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertEqual(len(raw), 68)

    def test_extract_attachment_filename(self):
        headers1 = (
            'Content-Type: application/pdf\n'
            'Content-Disposition: attachment; filename="document.pdf"\n'
        )
        self.assertEqual(extract_attachment_filename(headers1), "document.pdf")

        headers2 = 'Content-Type: image/png; name="logo.png"\n'
        self.assertEqual(extract_attachment_filename(headers2), "logo.png")

        headers3 = (
            'Content-Disposition: attachment; '
            'filename="=?utf-8?q?presupuesto=2Epdf?="\n'
        )
        self.assertEqual(extract_attachment_filename(headers3), "presupuesto.pdf")

        headers4 = 'Content-Type: application/pdf; name="invoice"\n'
        self.assertEqual(extract_attachment_filename(headers4), "invoice.pdf")

        headers5 = 'Content-Type: image/png\nContent-Disposition: attachment\n'
        self.assertEqual(extract_attachment_filename(headers5), "attachment.png")

        self.assertEqual(extract_attachment_filename("No filename here\n"), "attachment.bin")

    def test_attachment_mime_part_detection(self):
        body_headers = (
            '--part-boundary\n'
            'Content-Type: text/html; charset=utf-8\n'
            'Content-Transfer-Encoding: base64\n'
        )
        self.assertFalse(is_attachment_mime_part(body_headers))

        attach_headers = (
            '--part-boundary\n'
            'Content-Type: image/png; name="sample_logo.png"\n'
            'Content-Disposition: attachment; filename="sample_logo.png"\n'
            'Content-Transfer-Encoding: base64\n'
        )
        self.assertTrue(is_attachment_mime_part(attach_headers))

    def test_find_base64_and_filename_from_headers(self):
        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(keepends=True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def match_selector(self, pt, scope):
                return False

        sample_eml = (
            "--part-boundary\n"
            "Content-Type: image/png; name=\"sample_logo.png\"\n"
            "Content-Disposition: attachment; filename=\"sample_logo.png\"\n"
            "Content-Transfer-Encoding: base64\n"
            "\n"
            "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=\n"
            "--part-boundary--\n"
        )
        view = MockView(sample_eml)

        cursor_pt = sample_eml.index("Content-Disposition")
        raw_bytes, fn = find_base64_and_filename(view, MockRegion(cursor_pt, cursor_pt))
        self.assertIsNotNone(raw_bytes)
        self.assertEqual(fn, "sample_logo.png")
        self.assertTrue(raw_bytes.startswith(b'\x89PNG\r\n\x1a\n'))

        b64_pt = sample_eml.index("iVBORw0KGgo")
        raw_bytes, fn = find_base64_and_filename(view, MockRegion(b64_pt, b64_pt))
        self.assertIsNotNone(raw_bytes)
        self.assertEqual(fn, "sample_logo.png")
        self.assertTrue(raw_bytes.startswith(b'\x89PNG\r\n\x1a\n'))

    def test_find_base64_multiline_attachment_fixture(self):
        fixture_path = os.path.join(
            FIXTURES_ROOT, "attachments", "base64_attachment.eml"
        )
        with open(fixture_path, "r", encoding="utf-8") as f:
            eml_text = f.read()

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(keepends=True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def match_selector(self, pt, scope):
                return False

        view = MockView(eml_text)

        pt_header = eml_text.index("Content-Disposition: attachment")
        raw_bytes, fn = find_base64_and_filename(view, MockRegion(pt_header, pt_header))
        self.assertIsNotNone(raw_bytes)
        self.assertEqual(fn, "sample_icon_64x64.png")
        self.assertEqual(len(raw_bytes), 238)
        self.assertTrue(raw_bytes.startswith(b'\x89PNG\r\n\x1a\n'))

        pt_body = eml_text.index("kvTfLXIN/gn9LY3HgA")
        raw_bytes, fn = find_base64_and_filename(view, MockRegion(pt_body, pt_body))
        self.assertIsNotNone(raw_bytes)
        self.assertEqual(fn, "sample_icon_64x64.png")
        self.assertEqual(len(raw_bytes), 238)
        self.assertTrue(raw_bytes.startswith(b'\x89PNG\r\n\x1a\n'))

    def test_detect_image_mime(self):
        self.assertEqual(detect_image_mime(b'\x89PNG\r\n\x1a\n\x00\x00'), 'image/png')
        self.assertEqual(detect_image_mime(b'\xff\xd8\xff\xe0\x00\x10JFIF'), 'image/jpeg')
        self.assertEqual(detect_image_mime(b'GIF87a\x01\x00'), 'image/gif')
        self.assertEqual(detect_image_mime(b'GIF89a\x01\x00'), 'image/gif')
        self.assertEqual(detect_image_mime(b'RIFF\x20\x00\x00\x00WEBPVP8 '), 'image/webp')
        self.assertEqual(detect_image_mime(b'BM\x36\x00\x00\x00'), 'image/bmp')
        self.assertEqual(detect_image_mime(b'\x00\x00\x01\x00\x01\x00'), 'image/x-icon')

        svg_headers = 'Content-Type: image/svg+xml; name="logo.svg"\n'
        self.assertEqual(detect_image_mime(b'<svg></svg>', svg_headers), 'image/svg+xml')
        self.assertEqual(detect_image_mime(b'unknown-binary-data'), 'image/jpeg')

    def test_image_formats_fixture_mimes(self):
        fixture_path = os.path.join(
            FIXTURES_ROOT, "attachments", "image_formats.eml"
        )
        with open(fixture_path, "r", encoding="utf-8") as f:
            eml_text = f.read()

        parts_expected = [
            ("sample.png", "image/png"),
            ("sample.jpg", "image/jpeg"),
            ("sample.gif", "image/gif"),
            ("sample.webp", "image/webp"),
            ("sample.bmp", "image/bmp"),
        ]

        for filename, expected_mime in parts_expected:
            pt = eml_text.index('filename="{}"'.format(filename))
            sub = eml_text[pt:]
            b64_line = [
                l for l in sub.splitlines()
                if l.strip() and not l.startswith("Content-") and not l.startswith("--") and not l.startswith("filename")
            ][0].strip()
            raw = decode_base64_to_bytes(b64_line)
            detected = detect_image_mime(raw)
            self.assertEqual(detected, expected_mime, "Failed for {}".format(filename))

    def test_export_commands_inheritance_and_aliasing(self):
        self.assertTrue(issubclass(EmailExportBase64Command, EmailExportAttachmentCommand))
        self.assertIs(find_base64_and_filename, find_attachment_and_filename)

    def test_find_attachment_text_attachments_fixture(self):
        fixture_path = os.path.join(
            FIXTURES_ROOT, "attachments", "text_attachments.eml"
        )
        with open(fixture_path, "r", encoding="utf-8") as f:
            eml_text = f.read()

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(keepends=True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def match_selector(self, pt, scope):
                return False

        view = MockView(eml_text)

        pt_pre = eml_text.index("This fixture tests MIME payload routing")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_pre, pt_pre))
        self.assertIsNone(raw)
        self.assertIsNone(fn)

        pt_rfc_h = eml_text.index("Content-Type: message/rfc822")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_rfc_h, pt_rfc_h))
        self.assertIsNotNone(raw)
        self.assertEqual(fn, "forwarded_email.eml")
        self.assertTrue(raw.startswith(b"From: original-sender@example.com"))
        self.assertTrue(raw.rstrip().endswith(b"This is the body of the forwarded email message."))

        pt_rfc_b = eml_text.index("This is the body of the forwarded email message.")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_rfc_b, pt_rfc_b))
        self.assertIsNotNone(raw)
        self.assertEqual(fn, "forwarded_email.eml")

        pt_cal = eml_text.index("BEGIN:VCALENDAR")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_cal, pt_cal))
        self.assertIsNotNone(raw)
        self.assertEqual(fn, "invite.ics")
        self.assertTrue(raw.startswith(b"BEGIN:VCALENDAR"))
        self.assertTrue(raw.rstrip().endswith(b"END:VCALENDAR"))

        pt_diff = eml_text.index("diff --git a/email.sublime-syntax")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_diff, pt_diff))
        self.assertIsNotNone(raw)
        self.assertEqual(fn, "fix.patch")
        self.assertTrue(raw.startswith(b"diff --git a/email.sublime-syntax"))
        self.assertTrue(raw.endswith(b"+new_line"))

        pt_diff_line = eml_text.index("+new_line")
        raw, fn = find_attachment_and_filename(view, MockRegion(pt_diff_line, pt_diff_line))
        self.assertIsNotNone(raw)
        self.assertEqual(fn, "fix.patch")

        sel_text_rgn = MockRegion(pt_diff, pt_diff + 20)
        raw_sel, fn_sel = find_attachment_and_filename(view, sel_text_rgn)
        self.assertEqual(raw_sel, eml_text[pt_diff:pt_diff + 20].encode('utf-8'))
        self.assertEqual(fn_sel, "fix.patch")

    def test_nested_multipart_boundaries_and_extraction(self):
        fixture_path = os.path.join(
            FIXTURES_ROOT, "multipart", "nested_multipart.eml"
        )
        with open(fixture_path, "r", encoding="utf-8") as f:
            eml_text = f.read()

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(keepends=True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def match_selector(self, pt, scope):
                return False

        view = MockView(eml_text)

        boundaries = get_message_boundaries(view)
        self.assertEqual(
            boundaries,
            [
                "----=_NextPart_000_0001_01D6A7B2.3C4D5E60",
                "----=_Part_123456_7890123.1678901234567",
                "alt+boundary/2026",
            ],
        )

        self.assertTrue(is_boundary_line("------=_NextPart_000_0001_01D6A7B2.3C4D5E60", boundaries))
        self.assertTrue(is_boundary_line("--alt+boundary/2026--  ", boundaries))
        self.assertFalse(is_boundary_line("-- ", boundaries))
        self.assertFalse(is_boundary_line("--epilogue-marker-not-a-boundary", boundaries))
        self.assertTrue(is_boundary_line("------=_NextPart_000_0001_01D6A7B2.3C4D5E60", []))
        self.assertFalse(is_boundary_line("----", []))
        self.assertFalse(is_boundary_line("-- ", []))

        pt_img = eml_text.index("iVBORw0KGgo")
        img_headers = get_mime_part_headers(view, pt_img)
        self.assertIn("Content-Type: image/png; name=\"logo.png\"", img_headers)
        self.assertNotIn("multipart/alternative", img_headers)

        pt_att = eml_text.index("Content-Disposition: attachment")
        raw_att, fn_att = find_attachment_and_filename(view, MockRegion(pt_att, pt_att))
        self.assertEqual(fn_att, "summary.txt")
        self.assertEqual(raw_att, b"Release checklist complete.\n")

    def test_grammar_plist_and_yaml_sync(self):
        repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        build_script = os.path.join(repo_root, "scripts", "build_grammar.py")
        result = subprocess.run(
            [sys.executable, build_script, "--check"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)

        grammar_path = os.path.join(
            repo_root, "email.tmBundle", "Syntaxes", "email.tmLanguage"
        )
        with open(grammar_path, "rb") as f:
            grammar = plistlib.load(f)

        self.assertEqual(grammar["scopeName"], "text.eml")
        self.assertIn("foldingStartMarker", grammar)
        self.assertIn("foldingStopMarker", grammar)
        for ext in ("eml", "msg", "mbx", "mbox", "mboxz"):
            self.assertIn(ext, grammar["fileTypes"])
        self.assertIn("firstLineMatch", grammar)
        self.assertTrue(re.match(grammar["firstLineMatch"], "From sender@example.com Mon Dec 01 10:00:00 2026"))
        self.assertTrue(re.match(grammar["firstLineMatch"], "Return-Path: <bounce@example.com>"))
        self.assertIsNone(re.match(grammar["firstLineMatch"], "Hello world"))

        # Ensure Sublime Text 3 .tmLanguage loader compatibility:
        # - No nested patterns inside captures/beginCaptures/endCaptures
        # - Every begin rule must have an end key (ST3 does not support begin/while)
        # - Avoid end: (?!) which ST3's sregex pops at empty-line EOL
        def assert_st3_rules(node):
            if isinstance(node, dict):
                if "begin" in node:
                    self.assertIn(
                        "end",
                        node,
                        "ST3 .tmLanguage requires 'end' whenever 'begin' is present (no 'while' rules)",
                    )
                    self.assertNotIn(
                        "while",
                        node,
                        "ST3 .tmLanguage does not support 'while' rules",
                    )
                    self.assertNotEqual(
                        node["end"],
                        "(?!)",
                        "ST3 .tmLanguage should use '(?=not)possible' instead of '(?!)' for never-ending rules",
                    )
                for key in ("captures", "beginCaptures", "endCaptures"):
                    if key in node:
                        for cap_id, cap_val in node[key].items():
                            self.assertIsInstance(cap_val, dict)
                            self.assertNotIn(
                                "patterns",
                                cap_val,
                                "ST3 .tmLanguage does not support nested patterns in {}[{}]".format(key, cap_id),
                            )
                for val in node.values():
                    assert_st3_rules(val)
            elif isinstance(node, list):
                for item in node:
                    assert_st3_rules(item)

        assert_st3_rules(grammar)

    def test_preferences_plists_valid(self):
        prefs_dir = os.path.join(
            os.path.dirname(__file__), "..", "email.tmBundle", "Preferences"
        )

        # Comments.tmPreferences
        with open(os.path.join(prefs_dir, "Comments.tmPreferences"), "rb") as f:
            comments = plistlib.load(f)
        self.assertEqual(comments["scope"], "text.eml")

        # Folding.tmPreferences (ST4 foldScopes) must not exist in ST3/TM2 bundle
        self.assertFalse(os.path.exists(os.path.join(prefs_dir, "Folding.tmPreferences")))

        expected = {
            "Symbol List - Headers.tmPreferences": "meta.symbol.headers.eml",
            "Symbol List - Parts.tmPreferences": "meta.symbol.part.eml",
            "Symbol List - Implicit Parts.tmPreferences": "meta.symbol.part.implicit.eml",
            "Symbol List - Attachments.tmPreferences": "meta.symbol.attachment.eml",
        }
        for filename, expected_scope_token in expected.items():
            path = os.path.join(prefs_dir, filename)
            with open(path, "rb") as f:
                plist = plistlib.load(f)
            self.assertIn(expected_scope_token, plist["scope"])
            settings = plist["settings"]
            self.assertEqual(settings["showInSymbolList"], 1)
            self.assertEqual(settings["showInIndexedSymbolList"], 0)
            self.assertTrue(settings["symbolTransformation"].strip())

        hide_path = os.path.join(prefs_dir, "Symbol List - Hide.tmPreferences")
        with open(hide_path, "rb") as f:
            hide_plist = plistlib.load(f)
        self.assertIn("text.eml entity.name", hide_plist["scope"])
        self.assertEqual(hide_plist["settings"]["showInSymbolList"], 0)
        self.assertEqual(hide_plist["settings"]["showInIndexedSymbolList"], 0)

        mid_path = os.path.join(prefs_dir, "Symbol List - Message-ID.tmPreferences")
        with open(mid_path, "rb") as f:
            mid_plist = plistlib.load(f)
        self.assertIn("meta.symbol.message-id.eml", mid_plist["scope"])
        self.assertEqual(mid_plist["settings"]["showInSymbolList"], 1)
        self.assertEqual(mid_plist["settings"]["showInIndexedSymbolList"], 1)
        self.assertTrue(mid_plist["settings"]["symbolTransformation"].strip())

    def test_synced_fixtures_and_formats(self):
        expected_categories = {
            "attachments",
            "basic",
            "encodings",
            "formats",
            "headers",
            "multipart",
            "reports",
        }
        top_entries = {
            name for name in os.listdir(FIXTURES_ROOT) if not name.startswith(".")
        }
        self.assertTrue(
            expected_categories.issubset(top_entries),
            "Missing fixture categories: {}".format(expected_categories - top_entries),
        )
        for name in top_entries:
            self.assertTrue(
                os.path.isdir(os.path.join(FIXTURES_ROOT, name)),
                "Unexpected non-directory entry in tests/fixtures/emails/: {}".format(name),
            )

        fixture_files = []
        for category in sorted(top_entries):
            cat_dir = os.path.join(FIXTURES_ROOT, category)
            for fname in sorted(os.listdir(cat_dir)):
                if fname.startswith("."):
                    continue
                path = os.path.join(cat_dir, fname)
                self.assertTrue(os.path.isfile(path), "Expected file: {}".format(path))
                with open(path, "r", encoding="utf-8") as f:
                    self.assertTrue(f.read().strip(), "Empty fixture: {}/{}".format(category, fname))
                fixture_files.append(path)
        self.assertGreaterEqual(len(fixture_files), 30)

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def match_selector(self, pt, scope):
                return False

        msg_path = os.path.join(FIXTURES_ROOT, "formats", "rfc5322_message.msg")
        with open(msg_path, "r", encoding="utf-8") as f:
            msg_text = f.read()
        self.assertEqual(get_message_boundaries(MockView(msg_text)), ["----=_Part_MSG_20261202"])

        mbx_path = os.path.join(FIXTURES_ROOT, "formats", "mailbox_archive.mbx")
        with open(mbx_path, "r", encoding="utf-8") as f:
            mbx_text = f.read()
        self.assertEqual(get_message_boundaries(MockView(mbx_text)), ["mbx-reply-boundary-002"])

        mbox_path = os.path.join(FIXTURES_ROOT, "formats", "unix_mailbox.mbox")
        with open(mbox_path, "r", encoding="utf-8") as f:
            mbox_text = f.read()
        mbox_view = MockView(mbox_text)
        pt_csv = mbox_text.index("Content-Disposition: attachment")
        raw_csv, fn_csv = find_attachment_and_filename(mbox_view, MockRegion(pt_csv, pt_csv))
        self.assertEqual(fn_csv, "latency_summary.csv")
        self.assertTrue(raw_csv.startswith(b"timestamp,region,p99_ms\n"))

        mboxz_path = os.path.join(FIXTURES_ROOT, "formats", "mozilla_mailbox.mboxz")
        with open(mboxz_path, "r", encoding="utf-8") as f:
            mboxz_text = f.read()
        self.assertIn(
            "Subject: Weekly Digest — December 2026",
            decode_encoded_words(mboxz_text),
        )

    def test_python_33_compatibility_for_st3(self):
        """Ensure email_plugin.py stays compatible with Sublime Text 3's Python 3.3 runtime."""
        repo_root = os.path.join(os.path.dirname(__file__), "..")
        plugin_path = os.path.join(repo_root, "email_plugin.py")
        with open(plugin_path, "r", encoding="utf-8") as f:
            src = f.read()

        tree = ast.parse(src, filename="email_plugin.py")

        forbidden_nodes = tuple(
            getattr(ast, name)
            for name in ("JoinedStr", "FormattedValue", "NamedExpr", "AnnAssign", "AsyncFunctionDef", "Await", "Match")
            if hasattr(ast, name)
        )
        for node in ast.walk(tree):
            self.assertNotIsInstance(
                node,
                forbidden_nodes,
                "Python 3.4+ syntax node {} found at line {}".format(
                    type(node).__name__, getattr(node, "lineno", "?")
                ),
            )
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                self.assertNotEqual(
                    node.func.attr,
                    "fullmatch",
                    "re.fullmatch (Python 3.4+) used at line {}".format(node.lineno),
                )
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "b64decode":
                kw_names = [kw.arg for kw in node.keywords]
                self.assertNotIn("validate", kw_names, "b64decode(validate=...) requires Python 3.4+")

        # Verify local datetime helper & view listener syntax matching
        dt = datetime(2026, 12, 2, 12, 0, 0, tzinfo=timezone(timedelta(hours=-4)))
        local_dt = _to_local_datetime(dt)
        self.assertIsNotNone(local_dt.tzinfo)
        self.assertTrue(EmailViewListener.is_applicable({"syntax": "Packages/Email/email.tmBundle/Syntaxes/email.tmLanguage"}))
        self.assertFalse(EmailViewListener.is_applicable({"syntax": "Packages/Python/Python.sublime-syntax"}))

    def test_decode_quoted_printable_basic_and_soft_breaks(self):
        qp = (
            "Hello caf=C3=A9 =\n"
            "world (a =3D b) =E2=80=94 ready.=20"
        )
        self.assertEqual(
            decode_quoted_printable(qp),
            "Hello café world (a = b) — ready. ",
        )

    def test_decode_quoted_printable_charset_and_safeguards(self):
        self.assertEqual(
            decode_quoted_printable("caf=E9", charset="iso-8859-1"),
            "café",
        )
        plain = "a = b + c"
        self.assertEqual(decode_quoted_printable(plain), plain)
        nul_qp = "abc=00def"
        self.assertEqual(decode_quoted_printable(nul_qp), nul_qp)
        self.assertEqual(
            extract_charset('Content-Type: text/plain; charset="iso-8859-1"'),
            "iso-8859-1",
        )
        self.assertEqual(extract_charset("Content-Type: text/plain"), "utf-8")
        self.assertTrue(hasattr(EmailDecodeQuotedPrintableCommand, "run"))

    def test_quoted_printable_decode_fixture_76_char_cap_and_region(self):
        fixture_path = os.path.join(
            FIXTURES_ROOT, "encodings", "quoted_printable_decode.eml"
        )
        with open(fixture_path, "r", encoding="utf-8") as f:
            eml_text = f.read()

        mime_parts = eml_text.split("------=_Part_QP_76_Boundary")[1:3]
        self.assertEqual(len(mime_parts), 2)
        for part in mime_parts:
            body = part.split("\n\n", 1)[1].rstrip("\n")
            for line in body.splitlines():
                self.assertLessEqual(
                    len(line),
                    76,
                    "Quoted-Printable line exceeds 76 chars ({}): {!r}".format(len(line), line),
                )

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(keepends=True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

        view = MockView(eml_text)

        pt_plain = eml_text.index("caf=C3=A9")
        rgn_plain, cs_plain = extract_quoted_printable_region(
            view, MockRegion(pt_plain, pt_plain)
        )
        self.assertEqual(cs_plain, "utf-8")
        decoded_plain = decode_quoted_printable(view.substr(rgn_plain), cs_plain)
        self.assertIn("café review session — every line in this Quoted-Printable section is strictly wrapped at 76 characters per RFC 2045 §6.7", decoded_plain)
        self.assertIn("naïve, résumé, über, España, München, São Paulo, Zürich, and 日本語.", decoded_plain)
        self.assertIn("https://example.com/releases?version=1.0.0&format=full&lang=en&section=quoted-printable#highlights", decoded_plain)
        self.assertNotIn("------=_Part_QP_76_Boundary", decoded_plain)

        pt_html = eml_text.index("<html lang=3D")
        rgn_html, cs_html = extract_quoted_printable_region(
            view, MockRegion(pt_html, pt_html)
        )
        decoded_html = decode_quoted_printable(view.substr(rgn_html), cs_html)
        self.assertIn('<html lang="en">', decoded_html)
        self.assertIn("<strong>résumé</strong>, <strong>München</strong>, and <strong>日本語</strong>", decoded_html)
        self.assertIn('href="https://example.com/releases?version=1.0.0&amp;format=full&amp;theme=dark&amp;lang=en"', decoded_html)

        snippet = "Line one =\nwrapped with caf=C3=A9\nNext paragraph"
        snippet_view = MockView(snippet)
        pt_snip = snippet.index("wrapped")
        rgn_snip, _ = extract_quoted_printable_region(
            snippet_view, MockRegion(pt_snip, pt_snip)
        )
        self.assertEqual(
            decode_quoted_printable(snippet_view.substr(rgn_snip)),
            "Line one wrapped with café",
        )

    def test_commands_visible_and_enabled_conditionally(self):
        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text, scopes, cursor=0, sel_end=None):
                self._text = text
                self._scopes = scopes
                self._sel = [MockRegion(cursor, cursor if sel_end is None else sel_end)]

            def sel(self):
                return self._sel

            def match_selector(self, pt, selector):
                for part in selector.split(','):
                    token = part.strip()
                    if any(s.startswith(token) for s in self._scopes):
                        return True
                return False

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                if isinstance(pt, MockRegion):
                    pt = pt.b
                start = self._text.rfind('\n', 0, pt) + 1
                end = self._text.find('\n', pt)
                if end == -1:
                    end = len(self._text)
                return MockRegion(start, end)

            def size(self):
                return len(self._text)

        def make_cmd(cls, view):
            cmd = cls()
            cmd.view = view
            return cmd

        py_view = MockView("print('hello')", ["source.python"])
        for cls in (
            EmailDecodeBase64Command,
            EmailDecodeEncodedWordsCommand,
            EmailDecodeQuotedPrintableCommand,
            EmailExportAttachmentCommand,
        ):
            cmd = make_cmd(cls, py_view)
            self.assertFalse(cmd.is_visible())
            self.assertFalse(cmd.is_enabled())

        ew_view = MockView(
            "Subject: =?UTF-8?Q?Caf=C3=A9?=\n",
            ["text.eml", "meta.block.header.eml"],
            cursor=10,
        )
        self.assertTrue(make_cmd(EmailDecodeEncodedWordsCommand, ew_view).is_visible())
        self.assertTrue(make_cmd(EmailDecodeEncodedWordsCommand, ew_view).is_enabled())
        self.assertFalse(make_cmd(EmailDecodeBase64Command, ew_view).is_enabled())
        self.assertFalse(make_cmd(EmailExportAttachmentCommand, ew_view).is_enabled())

        b64_view = MockView(
            "SGVsbG8gd29ybGQ=\n",
            ["text.eml", "meta.block.base64.eml"],
            cursor=0,
        )
        self.assertTrue(make_cmd(EmailDecodeBase64Command, b64_view).is_enabled())
        self.assertTrue(make_cmd(EmailExportAttachmentCommand, b64_view).is_enabled())
        self.assertFalse(make_cmd(EmailDecodeEncodedWordsCommand, b64_view).is_enabled())

        qp_text = "Content-Transfer-Encoding: quoted-printable\n\nHello caf=C3=A9\n"
        qp_view = MockView(
            qp_text,
            ["text.eml", "meta.region.body.email"],
            cursor=qp_text.index("Hello"),
        )
        self.assertTrue(make_cmd(EmailDecodeQuotedPrintableCommand, qp_view).is_enabled())
        self.assertTrue(make_cmd(EmailExportAttachmentCommand, qp_view).is_enabled())
        self.assertFalse(make_cmd(EmailDecodeBase64Command, qp_view).is_enabled())

    def test_hover_base64_multiline_png_image(self):
        b64_lines = [
            "iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAMFBMVEUAAAARIzUiRmozaZ9EjNRV",
            "rwlm0j539XOIGKiZO92qXhK7gUfMpHzdx7Hu6ub/DRsmUWO5AAAAeUlEQVR42uWPyRHCQADDNuQG",
            "kvTfLXIN/gn9LY3HgAleMMMCK2ywwwEnvOEDX7jghgeGQPDv/0MzTtwgaMaJGwTNOHGDoBknbhA0",
            "48QNgmacuEHQjBM3CJpx4gZBM07cIGjGiRsEzThxg6AZJ24QNOPEDYJmnLhA8ANJYXgBUpDnOQAA",
            "AABJRU5ErkJggg==",
        ]
        eml_text = (
            "Content-Type: image/png; name=\"icon.png\"\n"
            "Content-Transfer-Encoding: base64\n"
            "\n"
            + "\n".join(b64_lines)
            + "\n"
        )

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

            def empty(self):
                return self.a == self.b

        class MockView:
            def __init__(self, text, body_start):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)
                self._body_start = body_start

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

            def extract_scope(self, pt):
                # Simulates .tmLanguage per-line scoping (returns only one line)
                return self.line(pt)

            def match_selector(self, pt, selector):
                in_b64 = pt >= self._body_start and bool(self.substr(self.line(pt)).strip())
                for part in selector.split(','):
                    token = part.strip()
                    if token in ('meta.block.base64', 'meta.block.base64.image') and in_b64:
                        return True
                return False

        listener = EmailViewListener.__new__(EmailViewListener)
        listener.view = MockView(eml_text, eml_text.index(b64_lines[0]))

        # Hover on the second line of the 5-line PNG block
        pt_line2 = eml_text.index(b64_lines[1]) + 5
        popup_html = listener.hover_base64(pt_line2)
        expected_src = "data:image/png;base64," + "".join(b64_lines)
        self.assertIn('<img src="{}" />'.format(expected_src), popup_html)

        # Hover on an unsupported minihtml format (WebP) shows clean info fallback
        webp_b64 = "UklGRiAAAABXRUJQVlA4TBQAAAAvIAAQAAAAAAAAAAAAAAAA"
        webp_eml = (
            "Content-Type: image/webp; name=\"sample.webp\"\n"
            "Content-Transfer-Encoding: base64\n"
            "\n"
            + webp_b64
            + "\n"
        )
        webp_view = MockView(webp_eml, webp_eml.index(webp_b64))
        listener.view = webp_view
        webp_html = listener.hover_base64(webp_eml.index(webp_b64))
        self.assertNotIn("<img ", webp_html)
        self.assertIn("image/webp preview is unsupported", webp_html)

    def test_format_relative_time_and_hover_datetime(self):
        now = datetime(2026, 12, 6, 17, 23, 0, tzinfo=timezone.utc)
        self.assertEqual(format_relative_time(now - timedelta(seconds=20), now), "just now")
        self.assertEqual(format_relative_time(now - timedelta(minutes=1), now), "1 minute ago")
        self.assertEqual(format_relative_time(now - timedelta(hours=3), now), "3 hours ago")
        self.assertEqual(format_relative_time(now - timedelta(days=6), now), "6 days ago")
        self.assertEqual(format_relative_time(now + timedelta(days=2), now), "in 2 days")

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

        class MockView:
            def __init__(self, text):
                self._text = text

            def extract_scope(self, pt):
                return MockRegion(0, len(self._text))

            def match_selector(self, pt, scope):
                return True

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

        listener = EmailViewListener.__new__(EmailViewListener)
        listener.view = MockView("Sun, 06 Dec 2026 09:23:00 -0800")
        popup_html = listener.hover_datetime(0)
        self.assertIn("Local", popup_html)
        self.assertIn("UTC", popup_html)
        self.assertIn("Dec 06, 2026 05:23 PM", popup_html)

        # Also parses MBOX asctime timestamps without timezone offset
        listener.view = MockView("Tue Dec  2 08:00:12 2026")
        mbox_html = listener.hover_datetime(0)
        self.assertIn("Dec 02, 2026 08:00 AM", mbox_html)

    def test_hover_encoded_word_folded_and_charsets(self):
        eml_text = (
            "Subject: =?utf-8?b?UmVwb3J0Xw==?=\n"
            " =?utf-8*en?q?2026_Caf=C3=A9?=\n"
            "From: =?Shift_JIS?B?k/qWe4zq?= <sender@example.com>\n"
        )

        class MockRegion:
            def __init__(self, a, b):
                self.a = a
                self.b = b

        class MockView:
            def __init__(self, text):
                self._text = text
                self._lines = []
                idx = 0
                for line in text.splitlines(True):
                    self._lines.append((idx, idx + len(line.rstrip('\r\n'))))
                    idx += len(line)

            def substr(self, rgn):
                return self._text[rgn.a:rgn.b]

            def line(self, pt):
                for a, b in self._lines:
                    if a <= pt <= b:
                        return MockRegion(a, b)
                return MockRegion(0, 0)

            def size(self):
                return len(self._text)

        listener = EmailViewListener.__new__(EmailViewListener)
        listener.view = MockView(eml_text)

        # Hover on the second (folded) line of Subject
        pt_folded = eml_text.index("Caf=C3=A9")
        subj_html = listener.hover_encoded_word(pt_folded)
        self.assertIn("Report_2026 Café", subj_html)

        # Hover on Shift_JIS encoded-word in From
        pt_sjis = eml_text.index("Shift_JIS")
        from_html = listener.hover_encoded_word(pt_sjis)
        self.assertIn("&lt;sender@example.com&gt;", from_html)
        self.assertNotIn("=?Shift_JIS?", from_html)


if __name__ == '__main__':
    unittest.main()
