#!/bin/bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PACKAGE_NAME="Email"

case "$(uname -s)" in
  Darwin*)
    ST3_DIR="$HOME/Library/Application Support/Sublime Text 3/Packages"
    TM2_DIR="$HOME/Library/Application Support/TextMate/Bundles"
    ;;
  Linux*)
    ST3_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/sublime-text-3/Packages"
    TM2_DIR=""
    ;;
  MINGW*|MSYS*|CYGWIN*)
    ST3_DIR="$APPDATA/Sublime Text 3/Packages"
    TM2_DIR=""
    ;;
  *)
    echo "Unknown operating system: $(uname -s)" >&2
    exit 1
    ;;
esac

echo "Linking package for Sublime Text 3: $ST3_DIR/$PACKAGE_NAME"
mkdir -p "$ST3_DIR"
ln -sfnv "$REPO_ROOT" "$ST3_DIR/$PACKAGE_NAME"

if [ -n "$TM2_DIR" ] && [ -d "$HOME/Library/Application Support/TextMate" ]; then
  echo "Linking bundle for TextMate 2: $TM2_DIR/email.tmBundle"
  mkdir -p "$TM2_DIR"
  ln -sfnv "$REPO_ROOT/email.tmBundle" "$TM2_DIR/email.tmBundle"
fi

echo "Done! Restart or open Sublime Text 3 (or TextMate 2) to use Email (.tmLanguage)."
