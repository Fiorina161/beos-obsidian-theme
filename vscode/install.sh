#!/bin/sh
# Build the extension and install or update it in VS Code.
# Extra arguments are passed on to `code`.
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)

if ! command -v code >/dev/null 2>&1; then
    echo "The 'code' command is missing. In VS Code, run: Shell Command: Install 'code' command in PATH" >&2
    exit 1
fi

python3 "$root/build.py"
code --install-extension "$root/dist/beos-theme.vsix" --force "$@"
echo "Run 'Developer: Reload Window', then pick BeOS Light or BeOS Night."
