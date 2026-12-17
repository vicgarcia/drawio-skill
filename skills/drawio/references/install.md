# Installing draw.io desktop

Give the user the command for their platform. Do not install it yourself unless they ask. After installing, `scripts/check.py` should report a version.

**macOS**
```bash
brew install --cask drawio
```

**Windows**
```powershell
winget install JGraph.Draw
```
The installer does not add draw.io to `PATH`. `scripts/drawio.py` finds it at `C:\Program Files\draw.io\draw.io.exe` (installed for all users) or `%LOCALAPPDATA%\Programs\draw.io\draw.io.exe` (installed for the current user only).

**Debian / Ubuntu**
```bash
VERSION=$(curl -s https://api.github.com/repos/jgraph/drawio-desktop/releases/latest | grep '"tag_name"' | cut -d'"' -f4 | sed 's/v//')
ARCH=$(dpkg --print-architecture)   # amd64 or arm64
curl -L -o drawio.deb "https://github.com/jgraph/drawio-desktop/releases/download/v${VERSION}/drawio-${ARCH}-${VERSION}.deb"
sudo apt install ./drawio.deb xvfb
```
`xvfb` is needed for export on a machine with no display.

**Fedora / RHEL (x86_64)**
```bash
VERSION=$(curl -s https://api.github.com/repos/jgraph/drawio-desktop/releases/latest | grep '"tag_name"' | cut -d'"' -f4 | sed 's/v//')
sudo dnf install "https://github.com/jgraph/drawio-desktop/releases/download/v${VERSION}/drawio-x86_64-${VERSION}.rpm" xorg-x11-server-Xvfb
```

**Any Linux (AppImage, no install)**
```bash
VERSION=$(curl -s https://api.github.com/repos/jgraph/drawio-desktop/releases/latest | grep '"tag_name"' | cut -d'"' -f4 | sed 's/v//')
curl -L -o ~/.local/bin/drawio "https://github.com/jgraph/drawio-desktop/releases/download/v${VERSION}/drawio-x86_64-${VERSION}.AppImage"
chmod +x ~/.local/bin/drawio
```

**Somewhere else:** set `DRAWIO=/path/to/draw.io` and the scripts use it.

Releases: https://github.com/jgraph/drawio-desktop/releases/latest
