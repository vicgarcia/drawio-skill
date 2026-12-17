#!/usr/bin/env python3
"""Run the draw.io desktop CLI, wherever it is installed.

  drawio.py --where     print the binary's path
  drawio.py ARGS...     run draw.io with ARGS

Set DRAWIO to a binary to skip the search. On Linux with no display, runs
under xvfb-run when it is installed. The other scripts import this one.
"""
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

MISSING = "draw.io desktop not found; see references/install.md, or set DRAWIO=/path/to/binary"


def candidates():
    home = Path.home()
    paths = [
        Path("/Applications/draw.io.app/Contents/MacOS/draw.io"),
        home / "Applications/draw.io.app/Contents/MacOS/draw.io",
        Path("/opt/drawio/drawio"),
    ]
    # Windows: installed for all users, or for the current user only.
    for var in ("ProgramFiles", "ProgramW6432"):
        if os.environ.get(var):
            paths.append(Path(os.environ[var]) / "draw.io" / "draw.io.exe")
    if os.environ.get("LOCALAPPDATA"):
        paths.append(Path(os.environ["LOCALAPPDATA"]) / "Programs" / "draw.io" / "draw.io.exe")
    paths.append(Path("/mnt/c/Program Files/draw.io/draw.io.exe"))  # WSL
    return paths


def find():
    """The draw.io binary's path, or None."""
    if os.environ.get("DRAWIO"):
        return os.environ["DRAWIO"]
    for name in ("drawio", "draw.io"):
        found = shutil.which(name)
        if found:
            return found
    for path in candidates():
        if path.is_file() and os.access(str(path), os.X_OK):
            return str(path)
    return None


def command(args):
    """The command line that runs draw.io with args, or None if it is not installed."""
    binary = find()
    if not binary:
        return None
    cmd = [binary] + list(args)
    headless = not os.environ.get("DISPLAY") and not os.environ.get("WAYLAND_DISPLAY")
    if platform.system() == "Linux" and headless and shutil.which("xvfb-run"):
        cmd = ["xvfb-run", "-a"] + cmd
    return cmd


def run(args, **kwargs):
    """Run draw.io. Exits with 127 when it is not installed."""
    cmd = command(args)
    if cmd is None:
        print("drawio: " + MISSING, file=sys.stderr)
        sys.exit(127)
    try:
        return subprocess.run(cmd, **kwargs)
    except OSError as e:
        print("drawio: cannot run %s: %s" % (cmd[0], e.strerror or e), file=sys.stderr)
        sys.exit(127)


def main(argv):
    if argv[:1] == ["--where"]:
        binary = find()
        if not binary:
            print("drawio: " + MISSING, file=sys.stderr)
            return 127
        print(binary)
        return 0
    return run(argv).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
