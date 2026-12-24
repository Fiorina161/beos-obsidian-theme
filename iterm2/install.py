#!/usr/bin/env python3
"""Install or update a "BeOS" iTerm2 profile.

It is an iTerm2 Dynamic Profile: it takes fonts, keys and everything else from
your "Default" profile and only replaces the colours. iTerm2 reloads it as soon
as the file changes.
"""
import json
import plistlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = Path.home() / "Library/Application Support/iTerm2/DynamicProfiles/beos.json"


def main():
    subprocess.run([sys.executable, HERE.parent / "build.py"], check=True)
    profile = {
        "Name": "BeOS",
        "Guid": "beos-theme-profile",  # must never change, or iTerm2 sees a new profile
        "Dynamic Profile Parent Name": "Default",
        "Use Separate Colors for Light and Dark Mode": True,
        "Use Tab Color": True,
        "Use Tab Color (Light)": True,
        "Use Tab Color (Dark)": True,
        **plistlib.loads((HERE / "BeOS.itermcolors").read_bytes()),
    }
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(json.dumps({"Profiles": [profile]}, indent=2) + "\n")
    print(f"Installed {TARGET}")
    print("Open it from the Profiles menu, or Settings → Profiles → BeOS → Other Actions… → Set as Default.")


if __name__ == "__main__":
    main()
