#!/usr/bin/env python3
"""Compile email.tmBundle/Syntaxes/email.YAML-tmLanguage to XML plist (.tmLanguage).

Usage:
    python3 scripts/build_grammar.py          # Compile YAML -> XML plist
    python3 scripts/build_grammar.py --check  # Verify .tmLanguage is up to date
"""

import json
import pathlib
import plistlib
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
YAML_PATH = REPO_ROOT / "email.tmBundle" / "Syntaxes" / "email.YAML-tmLanguage"
PLIST_PATH = REPO_ROOT / "email.tmBundle" / "Syntaxes" / "email.tmLanguage"


def load_yaml(path: pathlib.Path) -> dict:
    """Load a YAML file using PyYAML if installed, or Ruby's stdlib YAML."""
    try:
        import yaml  # type: ignore

        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
    except ImportError:
        result = subprocess.run(
            [
                "ruby",
                "--disable-gems",
                "-ryaml",
                "-rjson",
                "-e",
                "puts JSON.generate(YAML.safe_load(File.read(ARGV[0])))",
                str(path),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        data = json.loads(result.stdout)

    if not isinstance(data, dict):
        raise ValueError(f"{path} did not parse to a mapping")
    return data


def render_plist(data: dict) -> bytes:
    """Serialize grammar dict to deterministic XML 1.0 plist bytes (LF endings)."""
    raw = plistlib.dumps(data, fmt=plistlib.FMT_XML, sort_keys=True)
    return raw.replace(b"\r\n", b"\n")


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    data = load_yaml(YAML_PATH)
    rendered = render_plist(data)

    if check_only:
        if not PLIST_PATH.exists():
            print(f"ERROR: {PLIST_PATH} does not exist.", file=sys.stderr)
            return 1
        current = PLIST_PATH.read_bytes()
        if current != rendered:
            print(
                "ERROR: email.tmLanguage is out of sync with email.YAML-tmLanguage.\n"
                "Run: python3 scripts/build_grammar.py",
                file=sys.stderr,
            )
            return 1
        print("OK: email.tmLanguage is in sync with email.YAML-tmLanguage")
        return 0

    PLIST_PATH.write_bytes(rendered)
    print(f"Compiled {YAML_PATH.relative_to(REPO_ROOT)} -> {PLIST_PATH.relative_to(REPO_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
