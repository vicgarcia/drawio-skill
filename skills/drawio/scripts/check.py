#!/usr/bin/env python3
"""Report whether the tools this skill needs are available.
Exits 1 if draw.io desktop is missing or cannot export here."""
import os
import platform
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True  # keep __pycache__ out of the skill directory
import drawio  # noqa: E402


def main():
    status = 0
    print("python: %s (%s)" % (platform.python_version(), sys.executable))

    binary = drawio.find()
    if binary:
        try:
            out = subprocess.run(drawio.command(["--version"]), capture_output=True, encoding="utf-8", errors="replace", timeout=60).stdout
            version = out.strip().splitlines()[-1] if out.strip() else "unknown version"
        except (OSError, subprocess.TimeoutExpired):
            version = "unknown version"
        print("drawio: %s (%s)" % (version, binary))
    else:
        print("drawio: MISSING - install draw.io desktop, see references/install.md")
        status = 1

    if platform.system() == "Linux" and not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY"):
        if shutil.which("xvfb-run"):
            print("display: none, using xvfb-run")
        else:
            print("display: none and xvfb-run missing - exports will fail (apt install xvfb)")
            status = 1
    print("ready: draw.io can render here" if status == 0 else "not ready: fix the lines above")
    return status


if __name__ == "__main__":
    sys.exit(main())
